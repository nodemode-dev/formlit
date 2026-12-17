# Manual: the Assistant, agents and extensions

FormLit can be driven in plain words, by a language model you choose (the Assistant), by coding agents in its dock, and by Claude through the FormLit plugin. Every change any of them makes is an ordinary command, so Edit > Undo takes it back.

## The Assistant

Window > Assistant... opens a small conversation window. Ask, for example, "show only picks", and press Ask. The model you chose in Preferences, Providers runs FormLit's menu commands for you, the same ones the menus show, one after another, up to eight rounds per request.

- It is off until you tick Turn on the Assistant in Preferences, Providers ([[Manual-Settings]]). Until then the window says so and offers Open Preferences.
- It cannot open the terminal or the agents, start itself again, delete photos from disk, delete rejected photos, or create or open catalogs.

## The dock

Window > Show Terminal (Mod+J) opens the dock at the bottom of the window. It holds tabs:

| Tab | What it is |
| --- | --- |
| Terminal | A real shell. Window > New Terminal opens another |
| Claude Code | Your own Claude Code with FormLit's tools already attached (Window > Claude Code, Shift+Mod+J) |
| Chat | Claude answering in the window, with FormLit's tools (Help > Chat with Claude, Alt+Mod+J). Its bar shows token use and can hand the conversation to a Claude Code tab or bring one back |
| Codex, Cursor, Antigravity, Grok Build, OpenCode, Ollama | The other agents, when installed. A missing one has an Install button that runs its maker's installer in a tab, with the command shown |

The Ask line under the dock sends a request with the selected photos to Claude Code, starting it if needed. Install Claude Code from claude.com/claude-code and run `claude` once in any terminal to sign in; FormLit finds it on its own or uses the path in Preferences.

The dock's terminal and agent tabs are desktop features. On Android, agents run in Termux instead ([[Manual-Android]]).

## Claude through the FormLit plugin

1. In the Claude desktop app open Customize, Plugins (or run /plugin in Claude Code) and add the formlit plugin from the Form marketplace.
2. Keep FormLit open.
3. Ask Claude: "cull yesterday's shoot", "give these a warm film look", "export the picks for a client".

The first time an agent asks to change something, FormLit asks you in its own window: "Allow an agent calling itself ... to use formlit?", with the tool and its arguments (secret values show only their length). Answer **Deny**, **Allow once** or **Always allow this tool** (until FormLit restarts). Reading tools never ask. A call that names files outside the folders agents may use asks every time. Agents can never delete photos or folders, or open or create catalogs, unless you start FormLit with that allowed, and even then the window asks each time.

Preferences, AI agents sets Agent access to Ask me, Allowed or Blocked, and lists who has called. Help > AI Agents... opens it.

Claude chat on the web or on a phone cannot reach apps on your computer; the plugin works in the Claude desktop app and in Claude Code.

## Other agents

Codex, Cursor, Antigravity, Grok Build and OpenCode can use FormLit's tools too. From the FormLit source folder, `./formlit agents install` registers FormLit with them for your user account (developers: see [[Agents-and-MCP]]).

## Extensions

Extensions add features without changing FormLit: small web pages in a safe frame that work on the catalog through FormLit's own commands.

- **Extensions menu**: each command an extension adds (as Name: Title), then Extensions Panel, Reload Extensions and Manage in FormPortal.
- **Extensions panel**: each extension's name, version, source (Catalogue, File or Development), what it may do, and its state (Ready, Needs Permission, or Refused with the reason). Close Extensions returns to the module's panels.
- **Permissions**: the first time a version runs, FormLit asks, listing what it wants (read and change the catalog and selection, open files you choose, save files where you choose). Allow is remembered for that version; Not Now refuses this time only. Extensions cannot delete files, switch catalogs, use the terminal or reach the internet through FormLit.
- Install extensions with FormPortal, or make one with form.ext ([[Extensions]]).

## Related

[[User-Manual]] · [[Manual-Settings]] · [[Agents-and-MCP]] · [[Extensions]]
