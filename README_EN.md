<p align="center">
  <img src="Metin2-Launcher-GUI.Logo.png" alt="MT2009 Singleplayer PLUS" width="420">
</p>

<h1 align="center">MT2009 PLUS</h1>

<p align="center">
  <b>Your own singleplayer server with a living world of bots – on your PC or a VPS.</b>
</p>

<p align="center">
  <a href="README.md">Polski</a> · <b>English</b> · <a href="README_TR.md">Türkçe</a>
</p>

<p align="center">
  <a href="https://metin2sp.pl/"><img src="https://img.shields.io/badge/WWW-metin2sp.pl-C8102E?style=for-the-badge" alt="Website metin2sp.pl"></a>
  <a href="https://metin2sp.pl/wiki/en/"><img src="https://img.shields.io/badge/Wiki-guides_and_systems-2E7D32?style=for-the-badge" alt="Wiki"></a>
  <a href="https://metin2sp.pl/discord"><img src="https://img.shields.io/badge/Discord-join-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Discord"></a>
  <a href="https://buycoffee.to/mt2009plus"><img src="https://img.shields.io/badge/Support_the_project-buy_me_a_coffee-1E88E5?style=for-the-badge" alt="Support the project"></a>
</p>

---

## Contents

- [What MT2009 PLUS is](#what-mt2009-plus-is)
- [Highlights](#highlights)
- [Languages](#languages)
- [Requirements](#requirements)
- [Quick install](#quick-install)
- [Updates](#updates)
- [Panels and ItemShop](#panels-and-itemshop)
- [Yohara – alpha version in development](#yohara--alpha-version-in-development)
- [FAQ](#faq)
- [Links](#links)
- [Support](#support)
- [Credits](#credits)
- [Licence](#licence)

---

## What MT2009 PLUS is

MT2009 PLUS is a **singleplayer** server you run yourself: on your own computer
(Windows + Docker Desktop) or on a Linux VPS. The world is populated by
**bots – real characters driven by the server**. They level up, form parties,
clear dungeons, upgrade their gear, sell at stalls, found guilds, fight wars
and talk in chat. You play alone, yet the world feels like a busy server.

I started from a base release with bots (the upstream PlayerBots project, MIT
licence) and keep building on it: new maps, dungeons, systems, items, web
panels, a launcher, a client patcher and a long list of bot improvements.
One launcher installs everything, and it keeps itself up to date.

> [!IMPORTANT]
> This repository holds the launcher, the panels, the Linux port, scripts and
> my modifications. **It contains no game files.** For a first install you need
> the **full package (server + client)** from Discord:
> **[metin2sp.pl/discord](https://metin2sp.pl/discord)**. The **Releases** tab
> only carries update packages (`metin2-*-update-*.zip`) that the launcher
> downloads by itself – they cannot be used for a first install.

---

## Highlights

### Bots that actually play

- **Every class, all three kingdoms** – bots fight solo and in parties, use
  skills, buffs and potions, and hunt Metin stones and bosses.
- **Their own progression** – they level in stages, buy and upgrade gear,
  reroll bonuses, and collect belts, talismans, pets and mounts.
- **Dungeons, expeditions and raids** – bots clear dungeons as parties and
  organise boss expeditions and raids.
- **Economy** – bot stalls and offline shops, prices that follow supply and
  sales, bot-to-bot and bot-to-player trade, an Auction House.
- **Social life** – guilds and guild wars, duels, chat and conversations with
  bots, personalities, server "legends", weekly rankings with titles.
- **Companion** – your own bot that follows you, leads the party, fishes and
  goes shopping.
- Up to **2,500 bots** at once; set the number with a slider in the launcher
  or in the panel.

More: [Bots: how they work](https://metin2sp.pl/wiki/en/bots/) ·
[Playing with bots](https://metin2sp.pl/wiki/en/playing-with-bots/)

### World, maps and dungeons

- **Arezzo module** – new maps and dungeons, level 90 maps, Snakefield and the
  Land of Giants, the Enchanted Forest, the Ruins of Atlantis.
- **Dungeons**: Zodiac Temple, Ochao Temple, Razador and Nemere, the Blue
  Dragon, Devil's Catacomb, Grotto of Exile V2 and more.
- **Channels CH1–CH4**, a teleport map, a skull above bosses, an in-game drop
  wiki.

More: [Dungeons](https://metin2sp.pl/wiki/en/dungeons/) ·
[Arezzo](https://metin2sp.pl/wiki/en/arezzo/)

### Systems and items

- **Over 3,200 new items**: costumes, hairstyles, weapon skins, sashes, mounts
  and pets (including pets that pick up loot for you).
- **Dragon Stone Alchemy**, **Seon-Hae (6th and 7th bonus)**, belts, elements
  and talismans, gem jewellery, **Monster Cards**, the Ritual of Awakening,
  horse up to level 30.
- **Battle Pass**, an event calendar and manager, **minigames** (Rummy,
  Yut Nori, Catch the King and others), Wheel of Fortune, Halloween, treasure
  hunt.
- **Bonus switcher**, costume bonuses and sets, costume hiding, item stacking,
  a trash bin, a collector's storage.

More: [Alchemy](https://metin2sp.pl/wiki/en/dragon-stone-alchemy/) ·
[Seon-Hae](https://metin2sp.pl/wiki/en/seon-hae/) ·
[Costumes](https://metin2sp.pl/wiki/en/costumes/) ·
[Pets](https://metin2sp.pl/wiki/en/pets/) ·
[Battle Pass](https://metin2sp.pl/wiki/en/battle-pass/) ·
[Minigames](https://metin2sp.pl/wiki/en/minigames/) ·
[Monster Cards](https://metin2sp.pl/wiki/en/monster-cards/)

### Trade and comfort

- **Offline shops**, the **Auction House**, a General Store and a shop search.
- **Auto Hunt** (the **K** key) with a pickup filter, potions and skills.
- **ItemShop** in the game and in the browser, bonus codes, Dragon Coins
  granted from the panel.
- Custom key bindings, an events window, a monster drop preview.

More: [Auto Hunt](https://metin2sp.pl/wiki/en/auto-hunt/) ·
[Offline shops](https://metin2sp.pl/wiki/en/offline-shops/) ·
[Auction House](https://metin2sp.pl/wiki/en/auction-house/) ·
[ItemShop](https://metin2sp.pl/wiki/en/itemshop/)

### A server you fully control

- **Windows launcher** – install, start, updates, bot count, world backup,
  database access and pushing the server to a VPS, all with buttons.
- **Two web panels** – rates, events, bots, players, ItemShop, logs and a
  **Database Editor** (items, monsters, drops, quests, crafting) so you never
  have to edit files by hand.
- **MT2009-Patcher** – updates the client and fetches the item data you
  changed in your own server's Database Editor.
- **COOP** – invite friends into your world; all they need is the client.
- **World backup** with one button; updates never touch the database.

More: [Launcher](https://metin2sp.pl/wiki/en/launcher/) ·
[Web panels](https://metin2sp.pl/wiki/en/web-panels/) ·
[Database](https://metin2sp.pl/wiki/en/database/) ·
[COOP](https://metin2sp.pl/wiki/en/coop/) ·
[World backup](https://metin2sp.pl/wiki/en/world-backup/)

Full history: [CHANGELOG.md](CHANGELOG.md) (in Polish) ·
[2.x updates on the wiki](https://metin2sp.pl/wiki/en/updates-2x/)

---

## Languages

Since **2.44.0** the game runs in **13 languages** – Polish plus 12 translations:

| | | | |
|---|---|---|---|
| Polski (PL) | English (EN) | Deutsch (DE) | Türkçe (TR) |
| Română (RO) | Español (ES) | Italiano (IT) | Français (FR) |
| Português (PT) | Čeština (CZ) | Magyar (HU) | Ελληνικά (GR) |
| العربية (AR) | | | |

- **Each player picks their own language** in the client: the **"Language"**
  button on the login screen, Settings (Language) or Game Options (Esc). The
  new language applies after the client restarts, and the server remembers it
  for your character.
- **The `/lang` command** – `/lang en`, `/lang de`, `/lang tr`… switches the
  language of server texts for your character; `/lang` alone shows the current
  language and the list, `/lang default` returns to the server's language.
- You need server **2.44.0** and client **2.0.72** (MT2009-Patcher fetches it
  for you).
- Translated: client windows, server messages, **quests and NPC dialogue**,
  item and monster names, **what the bots say**, the **web panels** and the
  **ItemShop**.
- The server's default language is set in the launcher, the panel or `.env`
  (`M2_DEFAULT_LANGUAGE`, `pl` by default).
- Player chat, whispers, guild chat and party chat are not translated.

More: [Game languages](https://metin2sp.pl/wiki/en/game-languages/)

---

## Requirements

| | Windows (play at home) | Linux / VPS |
|---|---|---|
| System | Windows 10 or 11, 64-bit | Debian or Ubuntu, x86_64 |
| CPU | Intel / AMD with virtualisation enabled (VT-x / SVM) | Intel / AMD (ARM is not supported) |
| RAM | 8 GB (4 GB with fewer bots) | 8 GB (4 GB with a swap file) |
| Disk | 60–80 GB free | 60–80 GB |
| Software | [Docker Desktop](https://www.docker.com/products/docker-desktop/) | Docker (the installer sets it up) |

More: [System requirements](https://metin2sp.pl/wiki/en/system-requirements/)

---

## Quick install

Prefer a step-by-step walkthrough? See the
**[setup guide](https://metin2sp.pl/wiki/en/setup-guide/)**.

### Windows – launcher

1. Install and start **[Docker Desktop](https://www.docker.com/products/docker-desktop/)**.
   Wait for the green *Engine running*.
2. Download the **full MT2009 PLUS package** from Discord
   ([metin2sp.pl/discord](https://metin2sp.pl/discord)) and unpack it into a new,
   empty folder such as `C:\MT2009Plus\` (no spaces or special characters is
   safest).
3. Run **`Metin2-Launcher-GUI.bat`** from the server folder.
4. Click **1. ZAINSTALUJ / PRZYGOTUJ** (install / prepare), then **2. GRAJ**
   (play). The first start takes anywhere from ten minutes to the better part
   of an hour: Docker builds the server and creates the database with the bots.
5. Create an account on the registration page
   (`http://127.0.0.1:7788/register`) and log in.

The server listens on `127.0.0.1` only – nothing is exposed to the internet.
Database and panel passwords are generated on the first start and kept in
`linux-port\docker\.env`, on your machine only.

More: [Installation (Windows)](https://metin2sp.pl/wiki/en/installation-windows/) ·
[Troubleshooting](https://metin2sp.pl/wiki/en/troubleshooting/)

### Linux / VPS

On a fresh VPS (as root) two commands are enough – the installer downloads the
full server package, brings it to the latest version, installs Docker and
builds the server:

```sh
wget -O instaluj-vps.sh https://metin2sp.pl/wiki/pobierz/instaluj-vps.sh
sh instaluj-vps.sh
```

Other routes:

- **From the Windows launcher** – the **SERWER NA VPS** button uploads the
  server folder over SSH and installs it on the VPS.
- **By hand** – upload the server folder and run
  `sudo sh linux-port/tools/vps-install.sh` (`status`, `update`, `passwords`
  and `logs` are further commands of the same script).

On a VPS the panels are reachable locally only – open them through an SSH tunnel.

More: [Installing on Linux / VPS](https://metin2sp.pl/wiki/en/linux-vps/)

---

## Updates

Updates come **from this repository**. Do not use installers or updaters from
other projects – they would overwrite the modifications.

| What | Windows | Linux / VPS |
|---|---|---|
| Server | the launcher checks on start; **SPRAWDŹ AKTUALIZACJE** button | `sudo sh linux-port/tools/update.sh run` or `vps-install.sh update` |
| Client | **MT2009-Patcher** (**AKTUALIZUJ KLIENTA** button) | — |
| Changelog | [CHANGELOG.md](CHANGELOG.md), the panels, [wiki](https://metin2sp.pl/wiki/en/updates-2x/) | `update.sh check` shows the versions |

- An update **never touches the database** – accounts, characters and bots
  stay. `.env` stays too. The launcher backs up every replaced file to `backups`.
- Every package is verified with SHA-256; if GitHub is unreachable, the
  launcher and the patcher fall back to a mirror.
- Server and client are versioned separately ([VERSION](VERSION) and
  [CLIENT_VERSION](CLIENT_VERSION)).

More: [Updates](https://metin2sp.pl/wiki/en/updates/)

---

## Panels and ItemShop

Once the server is up, these open in your browser:

| Address | What it is |
|---|---|
| `http://127.0.0.1:7790` | **Advanced panel (Seban)** – live map, profiles and rankings, economy, bots, events, Battle Pass, ItemShop, the **Database Editor**, server settings (`.env`), logs |
| `http://127.0.0.1:7788` | **Classic panel** – rates, players, bot map (`/map`), account registration (`/register`), updates |
| `http://127.0.0.1:7791` | **ItemShop** in the browser – the same one that opens in the game |

- The panels are reachable from your computer only; the launcher shows the
  password (**OTWÓRZ PANEL WWW**).
- Since 2.44.0 the panels and the ItemShop have a language selector
  (13 languages).
- MariaDB is available locally (`127.0.0.1:3306`); the **DANE DO BAZY
  (NAVICAT)** button shows host, port and passwords.

More: [Web panels](https://metin2sp.pl/wiki/en/web-panels/) ·
[ItemShop](https://metin2sp.pl/wiki/en/itemshop/) ·
[Database](https://metin2sp.pl/wiki/en/database/) ·
[GM commands](https://metin2sp.pl/wiki/en/gm/)

---

## Yohara – alpha version in development

<p align="center">
  <img src="Metin2-Launcher-GUI.Background.png" alt="MT2009 PLUS Yohara" width="100%">
</p>

**Yohara** is the **3.x** line of MT2009 PLUS, developed alongside 2.x: a new
continent, the Champion Level, more than a dozen new dungeons, gear up to +15
and dozens of new systems – and the bots use all of it right next to you.

> [!WARNING]
> Yohara is in **alpha** (releases carry a `-test` suffix). It ships often,
> changes fast and may have bugs. It is a **separate edition**: its own server
> package, its own client and its own patcher (`MT2009-Yohara-Patcher.exe`).
> This repository (the `main` branch) is the stable 2.x line.

### What Yohara adds

**World and character growth**

- **A new continent**: Cape Dragon Fire, the New Continent Port and nine Yohara
  maps from level 120, plus three more maps from level 90.
- **Champion Level** (up to 30) after level 120, **Sung Ma Will** and
  **Precision** – new stats the Yohara maps demand.
- **Kingdom of the Elements** (9 elemental areas) and the Plateau of Nature's
  Power.
- **World Boss** every 2 hours, with a damage ranking and seasons.
- A 9th skill for every path, ripostes and boosters, skill colours.

**Dungeons**

- **Ship Defence (Hydra)**, Meley's Lair, Balathor's Crypt (for guilds), Gnoll
  Caves, Serpent Temple, North Wind Depths (Alastor), Enigma Temple.
- **Sung Mahi Tower** – 50 floors solo, with seasons and a ranking.
- **Awakened dungeons** and **Time Rifts**, the Colosseum Arena (1v1, 3v3 and
  5v5 PvP).

**Gear and systems**

- Serpent and Dark Dragon gear **+0…+15**, equipment sets, jade jewellery,
  Sung Ma Gloves, Will Talismans, the Aura Robe, transmutation.
- **Seon-Hae (6th and 7th bonus)** with the full bonus pool, weapon element
  enchanting, **Forging Runes**, Gaya stones, the Energy System.
- Inventory v2 with 4 equipment pages, an Extra Inventory, an in-game
  encyclopedia, an NPC locator, a new crafting window.
- A new pet system (evolutions, skills), horse up to level 40, Buffi.
- Guilds up to level 40, guild lands in Dongan, guild shrines.

**Companions, shop and events**

- **Mercenaries** – your own squad of characters that you create, equip and
  lead into battle, dungeons included.
- **ItemShop V3** – quick purchase, **Tombola** (a daily lottery), Flash
  Auction, today's offers.
- **YOHARA+** – an account membership with ranks, daily buffs and its own
  missions.
- A new **Battle Pass**, the Blood Ritual and Soul Roulette, the Wheel of
  Fortune, new events.

**Bots and server**

- Bots take on the Hydra, become Champions, build resistances for each map's
  element, run the Yohara dungeons, shop in ItemShop V3 and play the Tombola.
- **Multilingual** – 13 languages in the client, the server, the panels and
  the ItemShop (this is where the 2.44.0 translations came from).
- A new MT2009 Yohara panel (menu in 9 groups, search, a page for players),
  a supporters' hub with character transfer between servers, automatic
  updates and – as an experimental option – playing in the browser.

### How to play Yohara

- **On your own server** – Yohara is available to supporters of the project
  (any amount). After supporting you get the Supporter role on Discord and a
  **supporter code**. A server on 2.43.0 or newer moves to Yohara with a single
  launcher button, **AKTUALIZUJ DO YOHARY** (on a VPS:
  `sudo sh linux-port/tools/vps-install.sh yohara YOUR-CODE`). The launcher
  backs up the database first; characters, items, guilds and bots are kept.
- **Without installing anything** – the YOHARA community server is open to
  everyone: **[sv.metin2sp.pl](https://sv.metin2sp.pl/)**.

More: [Yohara guide](https://metin2sp.pl/wiki/en/yohara/) ·
[Yohara news](https://metin2sp.pl/wiki/en/news/) ·
[Yohara maps](https://metin2sp.pl/wiki/en/yohara-maps/) ·
[Champion Level](https://metin2sp.pl/wiki/en/champion-level/) ·
[Ship Defence](https://metin2sp.pl/wiki/en/ship-defence/) ·
[Kingdom of the Elements](https://metin2sp.pl/wiki/en/kingdom-of-the-elements/) ·
[Mercenaries](https://metin2sp.pl/wiki/en/mercenaries/) ·
[Tombola](https://metin2sp.pl/wiki/en/tombola/) ·
[YOHARA+](https://metin2sp.pl/wiki/en/yohara-plus/) ·
[Forging Runes](https://metin2sp.pl/wiki/en/forging-runes/) ·
[Bots on the new continent](https://metin2sp.pl/wiki/en/bots-new-continent/)

---

## FAQ

**Is this an online game?**
No. The server runs on your machine and listens on `127.0.0.1` by default.
Bots take the place of other players. To play with friends, use
[COOP](https://metin2sp.pl/wiki/en/coop/) or put the server on a VPS.

**Where do I download the game?**
The full package (server + client) is on Discord:
[metin2sp.pl/discord](https://metin2sp.pl/discord). The packages under Releases
are updates only.

**How do I create an account?**
With the server running, open `http://127.0.0.1:7788/register` and enter a
username, a password and a 7-digit character deletion code.

**How do I change the number of bots?**
In the launcher with the **LICZBA BOTÓW** button; on a VPS in the panel or in
`.env` (`PLAYERBOT_AUTOSPAWN_COUNT`). More bots need more RAM and CPU.

**How do I switch the game language?**
In the client: the "Language" button on the login screen or Game Options; in
the game you can also type `/lang`. You need server 2.44.0 and client 2.0.72 –
see [Languages](#languages).

**Will an update delete my characters?**
No. Updates leave the database and `.env` alone. Before a big change you can
also make a [world backup](https://metin2sp.pl/wiki/en/world-backup/).

**Docker says virtualisation was not detected. What now?**
Enable virtualisation in BIOS/UEFI and the Windows features – step by step in
[Troubleshooting](https://metin2sp.pl/wiki/en/troubleshooting/).

**Can I move from 2.x to Yohara without losing my world?**
Yes – **AKTUALIZUJ DO YOHARY** keeps characters, items, guilds and bots and
saves a database backup first. See
[the Yohara section](#yohara--alpha-version-in-development).

**Where do I report a bug?**
On [Discord](https://metin2sp.pl/discord), in the bugs channel – ideally with
the log bundle from the launcher.

More questions and answers: [FAQ on the wiki](https://metin2sp.pl/wiki/en/faq/)

---

## Links

| | |
|---|---|
| Project website | **[metin2sp.pl](https://metin2sp.pl/)** |
| Wiki | **[metin2sp.pl/wiki/en](https://metin2sp.pl/wiki/en/)** ([Polski](https://metin2sp.pl/wiki/)) |
| Discord | **[metin2sp.pl/discord](https://metin2sp.pl/discord)** |
| Changelog | [CHANGELOG.md](CHANGELOG.md) · [What's new](https://metin2sp.pl/wiki/en/whats-new/) |
| YOHARA community server | [sv.metin2sp.pl](https://sv.metin2sp.pl/) |

**Wiki pages you will need most**

- Getting started: [Setup guide](https://metin2sp.pl/wiki/en/setup-guide/) ·
  [Installation (Windows)](https://metin2sp.pl/wiki/en/installation-windows/) ·
  [Linux / VPS](https://metin2sp.pl/wiki/en/linux-vps/) ·
  [Requirements](https://metin2sp.pl/wiki/en/system-requirements/) ·
  [Launcher](https://metin2sp.pl/wiki/en/launcher/)
- Server: [Updates](https://metin2sp.pl/wiki/en/updates/) ·
  [Web panels](https://metin2sp.pl/wiki/en/web-panels/) ·
  [Database](https://metin2sp.pl/wiki/en/database/) ·
  [World backup](https://metin2sp.pl/wiki/en/world-backup/) ·
  [GM commands](https://metin2sp.pl/wiki/en/gm/)
- Game: [Bots](https://metin2sp.pl/wiki/en/bots/) ·
  [Dungeons](https://metin2sp.pl/wiki/en/dungeons/) ·
  [ItemShop](https://metin2sp.pl/wiki/en/itemshop/) ·
  [Events](https://metin2sp.pl/wiki/en/events/) ·
  [Game languages](https://metin2sp.pl/wiki/en/game-languages/) ·
  [FAQ](https://metin2sp.pl/wiki/en/faq/) ·
  [Troubleshooting](https://metin2sp.pl/wiki/en/troubleshooting/)

**Documentation in this repository**

- [docs/INSTALL_EN.md](docs/INSTALL_EN.md) – manual installation.
- [docs/DEVELOPMENT_EN.md](docs/DEVELOPMENT_EN.md) – building and debugging.
- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) – how the bots are built.
- [UNINSTALL.md](UNINSTALL.md) – removing the server.
- [CONTRIBUTING.md](CONTRIBUTING.md) – how to contribute.
- [MODS_PL.md](MODS_PL.md), [SERWER_PL.md](SERWER_PL.md),
  [AKTUALIZACJE_MOD.md](AKTUALIZACJE_MOD.md) – Polish notes on the mod pack,
  the server files and the update mechanism.

---

## Support

I build MT2009 PLUS in my spare time and share it for free. If you enjoy it
and want to help it grow, you can buy me a coffee:

**[buycoffee.to/mt2009plus](https://buycoffee.to/mt2009plus)**

Supporters get the Supporter role on Discord and a code that unlocks Yohara on
their own server. Bug reports and ideas on
[Discord](https://metin2sp.pl/discord) help just as much.

---

## Credits

MT2009 PLUS is built on the upstream PlayerBots project (MIT licence). All
further changes are added by **ZAXEP/SIZOWSKI**.

Special thanks to the co-authors:

- **Digi Rasta** – the Ritual of Awakening and awakened weapons, spirit stones
  up to +9, horse up to level 30, Monster Cards and fix packs.
- **Vekirion** – drop wiki, key bindings, alchemy upgrading, repeatable Battle
  Pass missions.
- **blaki** – the improved Auto Hunt system.
- **BestStudio** – the Battle Pass system used in Yohara (with the author's
  consent).

---

## Licence

MT2009 PLUS is open source under **CC BY-NC-SA 4.0**
(Attribution – NonCommercial – ShareAlike), see [LICENSE](LICENSE). You may
copy, share and modify the pack as long as you credit the authors, do not make
money from it and share your version under the same licence. Older parts are
under MIT: [LICENSE-MIT.txt](LICENSE-MIT.txt).

The game server code, the game data and the client belong neither to the
authors of the base project nor to me – read [NOTICE.md](NOTICE.md) before
sharing anything further.
