# Manual: Preferences and settings

File > Preferences... (Mod+,) opens one dialog with every setting, in sections. Changes apply at once; Done closes it.

## Appearance

| Setting | What it does |
| --- | --- |
| Theme | Twenty themes: FORM-DARK, Studio Dark, NodeMode Dark, Light, GitHub Dark, Midnight Blue, Forest, Ember, Violet Haze, Slate, Mono Ink, Sand (light), Deep Ocean, Rose Noir, Terminal Green, High Contrast, AMOLED Black (true black for OLED screens), Paper (light), Mist (light), Sage (light) |
| Accent and Accent strength | The highlight color and how strongly it shows |
| Interface size | Preset percentages or Custom. View > Interface Size also has Zoom In, Zoom Out and Actual Size |
| Language | 26 languages, English by default. The engine's messages and preset names are translated too. Choosing a language reloads the window at once |
| Show Home when formlit starts | On by default. Off, FormLit opens in the module you used last |
| Use the desktop's titlebar | Linux only: keep the desktop's own titlebar, with the menus in their own row under it. Shown only where it applies |
| Add to the applications menu (AppImage) | Linux AppImage only: adds FormLit to the desktop's applications menu |

On Windows and Linux FormLit draws its own titlebar with the menus, Minimise, Maximise and Close. On macOS every menu is in the system menu bar.

## Metadata

- **Automatically write changes into XMP**: write a sidecar after every change, so other programs see your ratings, keywords and edits.
- **Write metadata into JPEG, TIFF and DNG files instead of sidecars**.
- **Creator, Email, Website**: your details. They fill {creator}, {email} and {url} in copyright and licence text for metadata templates, New Shoot from Template and agents.

## Providers

The language model that drives the Assistant ([[Manual-AI-and-Agents]]).

1. Pick a **Provider**: OpenCode, OpenCode Go, Anthropic, OpenAI, xAI, Google, OpenRouter, Ollama or LM Studio, or Add Your Own... for any provider that speaks the OpenAI API (give it a Name).
2. Check the **Address** (editable for Ollama, LM Studio and your own).
3. Type a **Model**, or press List Models.
4. Paste a **Key** and press Save Key. The key goes to the system keychain, or to an encrypted file readable only by you where there is no keychain, and only ever to that provider's address. FormLit shows only its last four characters afterwards; Remove Key deletes it.
5. Tick **Turn on the Assistant**. It is off until you do.

## AI agents

- **Agent access**: Ask me (the default), Allowed or Blocked. This decides what happens when an outside agent (Claude through the plugin, `./formlit cli`, an MCP client) asks to change something. Reading never asks.
- **Seen**: the agents that have called since FormLit started.
- The address of FormLit's MCP endpoint, for people connecting their own client.

## Claude Code in formlit

Settings for the agents FormLit starts in its dock: **Starts in folder** (the agents' working folder), the program path for **Claude Code**, **Codex**, **Cursor**, **Antigravity**, **Grok Build**, **OpenCode** and **Ollama** (each found automatically when left empty), and **Start with message** (what Claude Code is told first; empty means it waits for you).

## Engine

What the running engine can do on this computer: its version, the platform, whether raw, HEIC, the AI runtime, PDF and FFmpeg are available, the data folder and the open catalog. On Android it lists the features that are not available there and why.

## AI Models

Masks, Remove, Super Resolution, depth and faces run on this computer with local models. Each model downloads once from its listed source, is checked against its published SHA-256, and stays in the models **Folder**. Browse... moves the installed models to another folder (an external drive works); Use Default moves them back. Press a model's button to install it.

## Where settings are kept

Preferences live in the engine's data folder (the Formlit folder in your home folder by default), so they survive a cleared browser cache. The panel layout, open panels and filmstrip size are kept by the window; Window > Workspace > Save Workspace... stores a layout in the preferences too.

## Related

[[User-Manual]] · [[Manual-AI-and-Agents]] · [[Troubleshooting]]
