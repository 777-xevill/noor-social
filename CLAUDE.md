# Noor Social Autopilot: notes for Claude

Posts the Noor app's videos to Noor's own accounts, by itself, from GitHub Actions (every 15 min, PC can be off).
A copy of the Xedine bot (`E:\social-manager\xedine-social`), with its own accounts, queue, secrets and state.
Never put Xegency/Xedine tokens here, nor Noor tokens there.

## Accounts (owner Alex/Fuad gave Ashikur access on 2026-12-23)
| Platform | Account | Ashikur's access | How it posts |
|---|---|---|---|
| Facebook | Page "Noor" (Meta portfolio "Noor") | portfolio member, his FB "Araf Rahman Rafi" (Chrome Person 1) | Meta Graph API, Page token |
| Instagram | Noor's IG (not yet linked to the portfolio on 2026-12-23) | via the portfolio | Meta Graph API |
| YouTube | channel "Noor" | Manager (rifat@tigotek.net, Chrome Work profile) | Buffer (Google's API uploads private until audited) |
| TikTok | @getnoorapp | Business Center "Tigotek Technology" member (xestore777) | Buffer, needs a login as @getnoorapp |
| X | @getnoorapp | delegate Contributor on @777_xevill | Buffer, needs a login as @getnoorapp |
| LinkedIn | showcase page getnoorapp | page admin | off: page posting needs LinkedIn's Community Management API |

## Content
- 14 story films (~90 s, 9:16) from `E:\Editing\projects\2026-12-22-noor-stories`, re-encoded to ~30 MB in `content/media/`.
- `tools_make_posts.py` writes `content/posts/NN-slug.md` (queue mode, 12:00 and 20:00 Asia/Dhaka, file-name order).
- Rules: audience is strict Muslims. Text from the film scripts and their cited sources only; English hashtags.

## Run
`E:\social-manager\social-media\.venv\Scripts\python.exe -m bot <validate|plan|health|auth ...>` from this folder.
