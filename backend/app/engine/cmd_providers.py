"""Language model providers and the Assistant (contract C2), window only: keys are set and cleared only from formlit's
window, never returned (the last four characters at most), and no agent reaches these commands (WINDOW_GROUPS)."""

from app.engine.commands import CommandError, command
from app.services import providers

SYSTEM = ("You are the Assistant inside formlit, a photo library and raw developer on this computer. You act only by calling "
          "run_command with one of the command ids you were given; each call does what the menu item of that name does in "
          "the window. Call a command only when the person asked for that action. Answer in a few plain sentences.")
OFF = "The Assistant is off. Turn it on in Preferences, Providers."


def _view() -> dict:
    data = providers.load()
    from app.core import keys
    try:
        keys.adopt()
        where = keys.where()
    except keys.SecretsError as exc:
        where = str(exc)
    return {"providers": data, "assistant": providers.assistant(), "keys": providers.key_views(data),
            "presets": [p.id for p in providers.PRESETS], "where": where}


def _fail(exc: providers.ProviderError, status: int = 400) -> CommandError:
    return CommandError(str(exc), status)


@command("providers.get", "Providers", mutates=False, description="The language model providers, which one is active, whether each has a key and where keys are kept. The window only.")
def providers_get() -> dict:
    return _view()


@command("providers.set", "Save Providers", {"providers": {"type": "object"}, "assistantEnabled": {"type": "boolean"}}, mutates=False,
         description="Saves the provider list and the active provider, and turns the Assistant on or off. The window only.")
def providers_set(providers: dict | None = None, assistantEnabled: bool | None = None) -> dict:
    from app.services import providers as store
    try:
        store.save(store.normalised(providers) if providers is not None else None, assistantEnabled)
    except store.ProviderError as exc:
        raise _fail(exc) from None
    return _view()


@command("providers.setKey", "Set Provider Key", {"id": {"type": "string"}, "key": {"type": "string"}}, mutates=False,
         description="Keeps a provider's key in the system keychain, or the encrypted key file where there is none. The window only.")
def providers_set_key(id: str, key: str) -> dict:
    try:
        kept = providers.key_set(id, key)
    except providers.ProviderError as exc:
        raise _fail(exc) from None
    return {"kept": kept, **_view()}


@command("providers.clearKey", "Remove Provider Key", {"id": {"type": "string"}}, mutates=False, description="Removes a provider's key. The window only.")
def providers_clear_key(id: str) -> dict:
    try:
        providers.key_clear(id)
    except providers.ProviderError as exc:
        raise _fail(exc) from None
    return _view()


@command("providers.models", "List Models", {"id": {"type": "string"}}, mutates=False, description="Asks a provider which models it offers. The window only.")
def providers_models(id: str) -> dict:
    p = providers.find(providers.load(), id)
    if p is None:
        raise CommandError("No such provider", 404)
    try:
        return {"models": providers.models(p)}
    except providers.ProviderError as exc:
        raise _fail(exc, 502) from None


def _enabled() -> None:
    if not providers.assistant()["enabled"]:
        raise CommandError(OFF, 409)


def _tools(tools: list) -> list[dict]:
    out = []
    for t in tools[:8]:
        if not isinstance(t, dict) or not isinstance(t.get("schema"), dict):
            raise CommandError("Each tool needs a name, a description and a schema")
        out.append({"name": str(t.get("name") or "")[:64], "description": str(t.get("description") or "")[:16000], "schema": t["schema"]})
    return out


@command("assistant.ask", "Ask the Assistant", {"question": {"type": "string"}, "tools": {"type": "array"}}, mutates=False,
         description="Starts a conversation with the active provider; it answers with text and the window commands it wants run. The window only.")
def assistant_ask(question: str, tools: list | None = None) -> dict:
    _enabled()
    question = question.strip()[:8000]
    if not question:
        raise CommandError("Ask something first")
    try:
        tid, text, calls = providers.begin(question, SYSTEM, _tools(tools or []))
    except providers.ProviderError as exc:
        raise _fail(exc, 502) from None
    return {"id": tid, "text": text, "calls": calls}


@command("assistant.answer", "Answer the Assistant", {"id": {"type": "string"}, "results": {"type": "object"}}, mutates=False,
         description="Gives the Assistant what its commands did and takes its next turn. The window only.")
def assistant_answer(id: str, results: dict) -> dict:
    _enabled()
    try:
        text, calls = providers.resume(id, {str(k): str(v) for k, v in results.items()})
    except providers.ProviderError as exc:
        raise _fail(exc, 502) from None
    return {"id": id, "text": text, "calls": calls}


@command("assistant.end", "End the Conversation", {"id": {"type": "string"}}, mutates=False, description="Forgets an Assistant conversation. The window only.")
def assistant_end(id: str) -> dict:
    providers.end(id)
    return {"ok": True}
