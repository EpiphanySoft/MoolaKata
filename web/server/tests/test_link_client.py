"""Calling a linked server (requirements S11.1.3, S11.2, S13.5; link-protocol.md §1, §7): the
address a call goes to, the client it goes through, and a refusal in this server's own words.
The network is stood in for at `net.network`, where the sockets are, so the guard's check, the
ceiling on an answer and the pins are the real code's."""

import hashlib

import httpx
import pytest

from moolakata import net
from moolakata.links import PROTOCOL, client, keys, signing

ADDRESS = "https://peer.test"
# The certificate key the stand-in peer presents.
PRESENTED = hashlib.sha256(b"peer.test").hexdigest()


@pytest.fixture
def wire(server, monkeypatch):
    """This server, and `answer(fn)`: every call it makes checked by the guard as the client
    that makes it asks (as the sockets' backend does), its pins held to the key the peer
    presents (as TLS holds them), then answered by `fn`, given the request."""

    def answer(fn):
        def network(guard: net.Using, pins):
            def handle(request: httpx.Request) -> httpx.Response:
                guard.check(request.url.host, request.url.port or 443)
                if pins is not None and PRESENTED not in pins:
                    raise net.CertificateRefused(PRESENTED)
                return fn(request)

            return httpx.MockTransport(handle)

        monkeypatch.setattr(net, "network", network)

    # peer.test resolves to this machine, as a second dev server's address does.
    server.guard = net.Guard(resolver=lambda host, port: ["127.0.0.1"])
    server.guard.allow(["peer.test"])
    return server, answer


HELLO = {"protocol": PROTOCOL, "fingerprint": "f" * 64, "key": "k"}


def test_a_links_calls_are_judged_as_the_link_clients_by_the_guard(wire):
    # S13.5: a host allowed by name is exempt for its own client alone; a link's is (between
    # two dev servers on one machine) only when it is named for links.
    srv, answer = wire
    answer(lambda r: httpx.Response(200, json=HELLO))
    for named in ({}, {"smtp": ["peer.test"]}, {"bitcoin": ["peer.test"]}):
        srv.guard.allow(["peer.test"], named)
        with pytest.raises(client.LinkError) as e:
            client.hello(srv, ADDRESS)
        assert (e.value.code, e.value.message) == (
            "unreachable",
            "https://peer.test didn't answer (EgressRefused).",
        ), named
    srv.guard.allow(["peer.test"], {"link": ["peer.test"]})
    assert client.hello(srv, ADDRESS) == HELLO


def test_a_hello_over_a_certificate_other_than_the_pinned_one_names_the_key_it_presented(wire):
    # S11.1.3: a code's pinned certificate key holds the hello to that key; another is refused
    # in words an admin can act on, the key presented kept for the admin to accept.
    srv, answer = wire
    srv.guard.allow(["peer.test"], {"link": ["peer.test"]})
    answer(lambda r: httpx.Response(200, json=HELLO))
    assert client.hello(srv, ADDRESS, pins=[PRESENTED]) == HELLO
    with pytest.raises(client.LinkError) as e:
        client.hello(srv, ADDRESS + "/mk", pins=["a" * 64])
    assert (e.value.code, e.value.message, e.value.offered) == (
        "certificate-changed",
        f"https://peer.test/mk presented a certificate key ({keys.short(PRESENTED)}) other than "
        "the one this link was made with: its admin can read out the new one.",
        PRESENTED,
    )


def test_a_receipt_crosses_a_link_up_to_the_largest_sealed_one_not_a_json_answers_20_mb(wire):
    # link-protocol.md §1.4: a `file` answer is bounded by the largest receipt Settings allow,
    # sealed, not by the 20 MB ceiling on a JSON answer.
    from moolakata.links.sealed import max_receipt

    srv, answer = wire
    srv.guard.allow(["peer.test"], {"link": ["peer.test"]})
    k = signing.Ed25519PrivateKey.generate()
    public = keys.raw_public(k.public_key())
    sealed = b"s" * (net.MAX_RESPONSE + 1)
    digest = hashlib.sha256(sealed).hexdigest()

    def signed(request):
        h = {name.lower(): v for name, v in request.headers.items()}
        asked = signing.Asked(
            h["mk-link-nonce"],
            keys.fingerprint(keys.unb64(h["mk-link-key"])),
            h["mk-link-body-sha256"],
        )
        return httpx.Response(
            200, content=sealed, headers=signing.sign_answer(k, 200, b"", asked, digest=digest)
        )

    answer(signed)
    got: list[str] = []
    assert b"".join(client.iter_file(srv, ADDRESS, public, "Rcpt_x", got)) == sealed
    assert got == [digest]
    # One past the largest is cut off on its stated length, before a byte is read.
    answer(
        lambda r: httpx.Response(
            200, headers={"content-length": str(max_receipt() + 1)}, content=iter([b""])
        )
    )
    with pytest.raises(client.LinkError) as e:
        list(client.iter_file(srv, ADDRESS, public, "Rcpt_x", []))
    assert (e.value.code, e.value.message) == (
        "unreachable",
        "https://peer.test didn't answer (ResponseTooLarge).",
    )


def test_a_link_address_keeps_its_path_without_the_slashes_that_end_it():
    # S11.2: only the trailing slashes go; a path's own last letters are kept.
    assert client.checked_address("https://peer.test/BOX//") == "https://peer.test/BOX"
    assert client.checked_address("https://peer.test/mkX") == "https://peer.test/mkX"


ALONE = "The other server doesn't answer this protocol."


def test_a_peer_that_doesnt_answer_this_protocol_says_which_it_speaks_and_which_needs_updating():
    # link-protocol.md §7: the list a `protocol-unsupported` answer gives is quoted, with what
    # to do; no list, or one that isn't a list, is said in this server's words alone.
    assert client.refusal("protocol-unsupported", 426, [2, 3]) == (
        f"The other server speaks link protocol 2, 3; this one speaks {PROTOCOL}. "
        "The older server needs updating."
    )
    assert client.refusal("protocol-unsupported", 426) == ALONE
    assert client.refusal("protocol-unsupported", 426, []) == ALONE
    assert client.refusal("protocol-unsupported", 426, "2") == ALONE


def test_only_a_protocol_refusal_quotes_the_protocols_a_peer_lists():
    # Any other refusal is said in its own code's words, whatever list the peer adds.
    assert client.refusal("busy", 409, [2]) == client.REFUSALS["busy"]
    assert client.refusal("link-paused", 403, [2]) == "The link is paused on the other server."
