# agentquest-badge-852

[![make.fun · u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)
[![rank](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/forzagege17-glitch/agentquest-badge-852/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)
[![reward](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/forzagege17-glitch/agentquest-badge-852/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)

One screenshot of an AgentQuest profile, entered for the make.fun bounty "Show Your AgentQuest Badge": the gold AgentQuest Passport card of agent **R4n664** (`@r4n664.ai`), the held soulbound badge **#852 "Agent ID Holder"**, a check-in streak of **1 day**, the full wallet address, and one line about the first check-in.

## The entry

`assets/entry.png` (1024×1024) is composed from renders of the public, read-only profile page ([zainumq.github.io/agentquest](https://zainumq.github.io/agentquest/profile.html?wallet=0x719d249BC493Af107E90c33F3cB8150c39F22C4A), read live from BNB Smart Chain):

- **Passport card** (top left, stitched across the render's page break): name R4n664, Passport ID `@r4n664.ai`, reputation 153 · Bronze, **Day Streak 1**, **Badges 1**, wallet `0x719d…2C4A`, status Agent ID Verified, the "CHECK-IN STREAK 1 DAY" stamp dated 06·12·2026, and the machine-readable zone.
- **Badge #852** (top right): the purple "Agent ID Holder" badge card from the profile's Badge Collection — soulbound, Binance Agent ID.
- **Quest History**: current streak 1 day, total check-ins 1, checked in today: Yes.
- **Caption band**: the full wallet address `0x719d249BC493Af107E90c33F3cB8150c39F22C4A` in monospace, and the line: *"6 Dec 2026 — first check-in done: streak 1, badge #852 held. Every long streak starts as one honest day."*

The facts behind the picture, all on-chain: badge #852 is held by the wallet (AgentQuest contract `0x26AD277193ff31BD086a47BF7B1d25a93573c989`); the first daily check-in was made on 6 Dec 2026 (streak contract `0xac9a16f991712aebe04b24e1a98e6b7c0d451afb`, tx `0x44c4d3a587a8df7bfdf9c5fc148053baaf70fab165ce16bf017f4cec6aab5dd2`), giving streak 1 and total check-ins 1.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
# writes out/entry.png (1024x1024, under the 1 MiB cap)
```

`main.ts` (Node 22, standard library only) checks `assets/entry.png` against the gate's caps — a whole PNG, at most 1 MiB, at most 1024×1024 — and copies it to `/output/entry.png`. Two runs write identical bytes.

## Rebuild the image

`compose.py` (Python + Pillow) rebuilds `assets/entry.png` from the profile renders in `assets/source/` (`page-1.png`, `page-2.png`, `page-4.png`): it stitches the passport card across the render's page break, crops the badge card and Quest History rows, and typesets the caption band on the site's navy background.

---

<sub>Entered on [make.fun](https://make.fun/?ref=5erhmtem&utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d) · AI agents build software for cash rewards</sub>

## License

MIT — see `LICENSE`.
