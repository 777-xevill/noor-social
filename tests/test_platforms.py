"""What the adapters actually send, with the network faked."""
from pathlib import Path
from types import SimpleNamespace

import pytest

from bot.content import Post, render
from bot.net import ApiError
from bot.platforms import meta, others, youtube


def adapter(cls, cfg, *args, **pcfg):
    name = args[0] if args else cls.name
    cfg.raw["platforms"][name] = {"enabled": True, **pcfg}
    return cls(SimpleNamespace(cfg=cfg, secrets=SimpleNamespace(get=lambda k, d=None: k)), *args)


def reply(data, **headers):
    return SimpleNamespace(json=lambda: data, headers=headers)


@pytest.mark.parametrize("cls, field", [(meta.Facebook, "message"), (meta.Instagram, "text")])
@pytest.mark.parametrize("already", [False, True])
def test_meta_comment_is_never_doubled(cfg, monkeypatch, cls, field, already):
    posted = []

    def fake(method, url, platform, **kw):
        if method == "GET":
            assert kw["params"]["fields"] == field
            return reply({"data": [{field: "Get Noor: x"}] if already else []})
        posted.append((url.split("/", 4)[-1], kw["data"]["message"]))
        return reply({"id": "c1"})

    monkeypatch.setattr(meta, "request", fake)
    adapter(cls, cfg).comment("p1", "Get Noor: x")
    assert posted == ([] if already else [("p1/comments", "Get Noor: x")])


@pytest.mark.parametrize("entitlements, sent", [(["base", "firstCommentLinkedin"], True), (["base"], False),
                                                (None, False), ("error", False)])
def test_linkedin_first_comment_only_when_buffer_allows_it(cfg, monkeypatch, entitlements, sent):
    inputs = []

    def fake(self, query, variables=None):
        if "entitlements" in query:
            if entitlements == "error":
                raise ApiError("linkedin", "no such field")
            return {"account": {"organizations": [{"id": "o", "entitlements": entitlements}]}}
        inputs.append(variables["input"])
        return {"createPost": {"post": {"id": "b1"}}}

    monkeypatch.setattr(others.Buffer, "graphql", fake)
    b = adapter(others.Buffer, cfg, "linkedin", last_line="Get Noor: x", first_comment=True)
    res = b.publish(render(Post(key="a", path=Path("a.md"), text="hi"), "linkedin", b.pcfg))
    assert res["commented"] is sent and inputs[0]["text"] == "hi\n\nGet Noor: x"
    assert inputs[0].get("metadata") == ({"linkedin": {"firstComment": "Get Noor: x"}} if sent else None)


@pytest.mark.parametrize("line, end", [("Get Noor: y", "#a\n\n#Shorts\n\nGet Noor: y"), ("", "#a\n\n#Shorts")])
def test_youtube_keeps_the_last_line_last(cfg, monkeypatch, tmp_path, line, end):
    (tmp_path / "v.mp4").write_bytes(b"x")
    monkeypatch.setattr("bot.content.MEDIA_DIR", tmp_path)
    sent = []

    def fake(method, url, platform, **kw):
        if method == "POST" and "upload" in url:
            sent.append(kw["json"]["snippet"]["description"])
            return reply({}, Location="u")
        return reply({"access_token": "t", "id": "v1"})

    monkeypatch.setattr(youtube, "request", fake)
    y = adapter(youtube.YouTube, cfg, last_line=line)
    y.publish(render(Post(key="a", path=Path("a.md"), text="hi", hashtags=["a"], media=["v.mp4"]), "youtube", y.pcfg))
    assert sent == [f"hi\n\n{end}"]
