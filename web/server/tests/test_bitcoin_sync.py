"""Keeping wallets current (requirements S1.6.2): which source a read asks, a Bitcoin node's
watch-only wallet, the rounds a read extends the gap by, and how the hourly read stops or fails."""

import base64
import datetime as dt
import threading
import types
from decimal import Decimal as D

import pytest
from conftest import make_user, sign_in
from edits import remove, saved, wallet
from sqlalchemy import select
from test_accounts import new_account

from moolakata import settings
from moolakata.bitcoin import sources, sync
from moolakata.store.entities.accounts import Account, Transaction
from moolakata.store.entities.prices import Price, TypedPrice
from moolakata.store.repos import ledger as repo
from moolakata.store.repos import secrets as secret_repo

ZPUB = (
    "zpub6rFR7y4Q2AijBEqTUquhVz398htDFrtymD9xYYfG1m4wAcvPhXNfE3EfH1r1ADqtfSdVCToUG868Rv"
    "UUkgDKf31mGDtKsAYz2oz2AGutZYs"
)
FIRST = "bc1qcr8te4kr609gcawutmrza0j4xv80jy8z306fyu"  # receive 0
LONE = "1BvBMSEYstWetqTFn5Au4m4GFg7xJaNVN2"  # an address typed alone
T1 = dt.datetime(2026, 3, 2, 15, tzinfo=dt.UTC)


def _source(server, kind: str) -> None:
    with server.db.tx(unscoped="test: Settings › Bitcoin saved") as s:
        settings.put(s, "bitcoinSource", kind, None)


@pytest.fixture
def jane(server):
    _source(server, "esplora")
    make_user(server, "jane")
    return sign_in(server, "jane")


def _wallet(c, text: str = ZPUB, gap: int | None = None) -> str:
    w = new_account(c, name="Cold storage", type="crypto-wallet")
    saved(wallet(c, w["id"], text, gap))
    return w["id"]


def test_the_stub_is_dev_modes_and_any_other_source_is_made_from_its_settings(server):
    _source(server, "stub")
    with server.db.read(unscoped="test") as s, pytest.raises(sources.SourceError) as e:
        sync.source(server, s)
    # The wallet shows a read's failure in its own words (S1.6.2.5).
    assert str(e.value) == "The stub source is dev mode's: choose an explorer or a node."
    _source(server, "esplora")
    with server.db.read(unscoped="test") as s:
        assert isinstance(sync.source(server, s), sources.Esplora)


def _node_settings(server) -> None:
    """Settings › Bitcoin naming a node, its RPC user and its password, sealed (S16.7)."""
    with server.db.tx(unscoped="test: Settings › Bitcoin saved") as s:
        for key, value in {
            "bitcoinSource": "bitcoinNode",
            "bitcoinNodeHost": "192.168.1.20",
            "bitcoinNodePort": 8332,
            "bitcoinNodeTls": False,
            "bitcoinRpcUser": "rpc-user",
        }.items():
            settings.put(s, key, value, None)
        secret_repo.put(s, server.keys.secrets, *sync.PASSWORD, "rpc-pass", None)


def test_a_node_is_asked_with_every_setting_and_its_password_unsealed(server):
    _node_settings(server)
    with server.db.read(unscoped="test") as s:
        assert sync.config(s, server.keys.secrets) == sources.Config(
            kind="bitcoinNode",
            host="192.168.1.20",
            port=8332,
            tls=False,
            rpcUser="rpc-user",
            password="rpc-pass",
        )
        node = sync.source(server, s)
    assert isinstance(node, sources.BitcoinNode) and node.url == "http://192.168.1.20:8332"
    sent = base64.b64decode(node.client.headers["Authorization"].removeprefix("Basic "))
    assert sent == b"rpc-user:rpc-pass", "the password unsealed with the server's key"


def test_the_source_is_reachable_only_once_a_live_wallet_exists(server, jane):
    """The egress guard opens the node's host for a wallet (S13.5), read without the secrets
    key, so a sealed password is never opened for it."""
    _node_settings(server)

    def opened():
        with server.db.read(unscoped="test") as s:
            return sync.hosts(s)

    assert opened() == ([], []), "no account"
    new_account(jane)
    assert opened() == ([], []), "an account, but no wallet"
    w = _wallet(jane)
    assert opened() == (["192.168.1.20"], ["192.168.1.20"])
    record = jane.get(f"/ui/api/accounts/{w}").json()
    assert remove(jane, "Acct", record, confirm=True).status_code == 200
    assert opened() == ([], []), "its wallet deleted"


def test_no_wallet_is_read_now_until_settings_bitcoin_is_saved(server, jane):
    w = _wallet(jane)
    with server.db.tx(unscoped="test") as s:
        s.delete(settings.row_of(s, "bitcoinSource"))
    with pytest.raises(sources.SourceError) as e:
        sync.sync_account(server, w)
    # A read's failure is shown in its own words (S1.6.2.5).
    assert str(e.value) == "no wallet is read until an admin saves Settings › Bitcoin"


class Node(sources.BitcoinNode):
    """A Bitcoin node's watch-only wallet, as its RPC answers: what was imported, and its
    history, with an address that received but no transaction this read lists."""

    def __init__(self):
        self.imported: list[tuple[str, list]] = []
        self.read: list[str] = []

    def wallet(self, name, wanted):
        self.imported.append((name, wanted))

    def history_of(self, name):
        self.read.append(name)
        return [sources.Tx("a" * 64, T1, 50_000, 0, {FIRST})], {LONE}


def test_a_bitcoin_node_is_given_each_keys_descriptors_and_its_history_read(
    server, jane, monkeypatch
):
    w = _wallet(jane, f"{ZPUB}\n{LONE}")
    node = Node()
    monkeypatch.setattr(sync, "source", lambda srv, s: node)
    assert sync.sync_account(server, w) == 1
    (name, wanted), *_ = node.imported
    with server.db.tx(unscoped="test") as s:
        assert name == s.get(Account, w).bitcoinNodeWallet, (
            "the wallet's name kept with the account"
        )
    assert set(node.read) == {name}, "each round reads that wallet's history"
    assert (f"addr({LONE})", None) in wanted
    ranged = [d for d, top in wanted if top is not None]
    assert len(ranged) == 2 and all(top == 19 for d, top in wanted if top is not None), (
        "a key's two chains, ranged to the highest index derived"
    )
    v = jane.get(f"/ui/api/accounts/{w}/wallet").json()
    assert v["used"] == 2, "the one the transaction touched and the one the node says received"


class Growing:
    """An explorer that finds the last address asked for used, every time: the wallet's gap
    never closes."""

    def __init__(self):
        self.asked = 0

    def history(self, addresses):
        self.asked += 1
        return [sources.Tx(f"{self.asked:064x}", None, 1, 0, {addresses[-1]})]


def test_a_read_extends_the_gap_at_most_ten_rounds(server, jane, monkeypatch):
    w = _wallet(jane, gap=1)  # one address more a round, so the rounds are quick
    src = Growing()
    monkeypatch.setattr(sync, "source", lambda srv, s: src)
    assert sync.sync_account(server, w) == 0, "nothing confirmed"
    assert src.asked == sync.ROUNDS


def test_the_hourly_read_stops_when_the_server_does(server, jane, monkeypatch):
    _wallet(jane)
    read = []
    monkeypatch.setattr(sync, "sync_account", lambda srv, a: read.append(a))
    stop = threading.Event()
    stop.set()
    assert sync.sync_all(server, types.SimpleNamespace(stop=stop)) is None
    assert read == []


def test_a_changed_node_certificate_is_kept_for_an_admin_and_reported(server, jane, monkeypatch):
    _wallet(jane)
    sha = "ab" * 32

    def changed(srv, account_id):
        raise sources.CertificateChanged("the node's certificate changed", sha)

    monkeypatch.setattr(sync, "sync_account", changed)
    with pytest.raises(sources.SourceError, match="certificate changed"):
        sync.sync_all(server)
    with server.db.read(unscoped="test") as s:
        assert settings.get(s, "bitcoinNodeCertOffered") == sha


def test_a_fee_valued_later_moves_its_own_wallets_cash_only(server, jane):
    """Two of the owner's wallets both spend in one transaction: each fee is valued on its own
    wallet once bitcoin has a price (S1.6.2.6), its cash beside it."""
    from moolakata.prices import refresh

    refresh.install()
    one = new_account(jane, name="One", type="crypto-wallet")["id"]
    two = new_account(jane, name="Two", type="crypto-wallet")["id"]
    with server.db.tx(unscoped="test: a read, before a price") as s:
        sync.record(s, one, [sources.Tx("f" * 64, T1, -11_000, 1_000)])
        sync.record(s, two, [sources.Tx("f" * 64, T1, -2_000, 2_000)])
    with server.db.tx(unscoped="test: a price, and the next read") as s:
        btc = repo.instrument(s, "BTC", "Bitcoin", "crypto")
        s.add(Price(instrumentId=btc.id, date=T1.date(), close=D("100000"), source="test"))
        s.flush()
        assert sync.revalue_fees(s, two) == 1
        assert sync.revalue_fees(s, one) == 1
    with server.db.read(unscoped="test") as s:
        cash = {t.accountId: t.amount for t in s.scalars(
            select(Transaction).where(Transaction.kind == "fee"))}  # fmt: skip
    assert cash == {one: D("-1.00"), two: D("-2.00")}


class Explorer:
    """An explorer whose answer is the same whatever is asked."""

    def __init__(self, *txs: sources.Tx):
        self.txs = list(txs)

    def history(self, addresses):
        return self.txs


def test_each_address_counts_the_transactions_that_touched_it(server, jane, monkeypatch):
    """An address's count is of the read's transactions that touched it, each once; one none
    touched counts none (S1.6.2)."""
    w = _wallet(jane)
    view = jane.get(f"/ui/api/accounts/{w}/wallet").json()
    second = next(r["address"] for r in view["addresses"] if (r["chain"], r["index"]) == (0, 1))
    both = sources.Tx("a" * 64, None, 70_000, 0, {FIRST, second})
    monkeypatch.setattr(
        sync, "source", lambda srv, s: Explorer(both, sources.Tx("b" * 64, None, 1, 0, {FIRST}))
    )
    assert sync.sync_account(server, w) == 0, "nothing confirmed"
    counts = {
        r["address"]: r["txCount"]
        for r in jane.get(f"/ui/api/accounts/{w}/wallet").json()["addresses"]
    }
    assert len(counts) > 2
    assert counts == {**dict.fromkeys(counts, 0), FIRST: 2, second: 1}


def test_a_read_proposes_the_coins_moved_between_the_owners_wallets(server, jane, monkeypatch):
    """S1.7.1: coins that left one of the owner's wallets and arrived in another are proposed
    as a pair once the second is read."""
    hot = new_account(jane, name="Hot wallet", type="crypto-wallet")["id"]
    cold = _wallet(jane)
    with server.db.tx(unscoped="test: the hot wallet read") as s:
        sync.record(s, hot, [sources.Tx("a" * 64, T1, -(10_000_000 + 1_000), 1_000, {LONE})])
    monkeypatch.setattr(
        sync, "source", lambda srv, s: Explorer(sources.Tx("a" * 64, T1, 10_000_000, 0, {FIRST}))
    )
    assert sync.sync_account(server, cold) == 1
    [pair] = jane.get("/ui/api/transfers/bitcoin").json()["items"]
    assert (pair["fromAccount"], pair["toAccount"], pair["sats"]) == (
        "Hot wallet",
        "Cold storage",
        10_000_000,
    )


@pytest.mark.parametrize(
    ("priced", "confirmed", "asked"),
    [
        (None, T1, ["prices"]),  # the first coins held, and no price yet
        (("BTC", "Bitcoin", "crypto"), T1, []),  # bitcoin has its price already
        (None, None, []),  # nothing recorded: no coins to price
        (("ETH", "Ethereum", "crypto"), T1, ["prices"]),  # another coin's price isn't bitcoin's
        # A fund listed as BTC isn't the coin: a coin and a share may share a ticker (S2.1).
        (("BTC", "Grayscale Bitcoin Mini Trust", "etf"), T1, ["prices"]),
    ],
)
def test_the_first_coins_recorded_ask_for_bitcoins_price_history(
    server, jane, monkeypatch, priced, confirmed, asked
):
    """S4.4: a read that records coins while bitcoin has no stored price yet runs the price
    task now, rather than leaving the coins unvalued until its daily run."""
    w = _wallet(jane)
    if priced is not None:
        with server.db.tx(unscoped="test: a price stored") as s:
            inst = repo.instrument(s, *priced)
            s.add(Price(instrumentId=inst.id, date=T1.date(), close=D("100000"), source="test"))
    ran = []
    monkeypatch.setattr(server.tasks, "run_now", lambda name, *a: ran.append(name) or True)
    monkeypatch.setattr(
        sync, "source", lambda srv, s: Explorer(sources.Tx("a" * 64, confirmed, 50_000, 0, {FIRST}))
    )
    assert sync.sync_account(server, w) == (0 if confirmed is None else 1)
    assert ran == asked


def test_a_fee_is_valued_at_the_price_its_owner_typed(server, jane):
    """A network fee's sats are sold at the day's price for the wallet's owner (S8.19), a
    price they typed among them (S4.10)."""
    me = jane.get("/ui/api/session").json()["user"]["id"]
    w = new_account(jane, name="Hot wallet", type="crypto-wallet")["id"]
    with server.db.tx(unscoped="test: a typed price, then a read") as s:
        btc = repo.instrument(s, "BTC", "Bitcoin", "crypto")
        s.add(TypedPrice(instrumentId=btc.id, userId=me, date=T1.date(), close=D("90000")))
        s.flush()
        sync.record(s, w, [sources.Tx("f" * 64, T1, -11_000, 1_000)])
    with server.db.read(unscoped="test") as s:
        fee = {
            t.kind: (t.amount, t.price)
            for t in s.scalars(
                select(Transaction).where(
                    Transaction.accountId == w, Transaction.fitId.like("btcfee%")
                )
            )
        }
    assert fee == {"sell": (D("0.90"), D("90000")), "fee": (D("-0.90"), None)}
