<!-- header:begin (generated from project metadata) -->
<h1 align="center">
  <img src="https://raw.githubusercontent.com/seb5594/hass-ubpet_cat_litter_hub-integration/main/custom_components/ubpet_cat_litter_hub/brand/logo@2x.png" alt="Cat Litter Hub – UPET / UBPet / AIRROBO / Robotail / Meowant" width="160" height="160">
  <br>
  Cat Litter Hub – UPET / UBPet / AIRROBO / Robotail / Meowant
</h1>

<p align="center">
  <a href="https://my.home-assistant.io/redirect/hacs_repository/?owner=schedion&amp;repository=hass-ubpet_cat_litter_hub-integration&amp;category=integration"><img src="https://img.shields.io/static/v1?label=HACS%20%C2%B7%20Marketplace&amp;message=Add%20integration&amp;color=41BDF5&amp;logo=homeassistantcommunitystore&amp;logoColor=white&amp;style=for-the-badge" alt="HACS · Marketplace" height="28"></a>
  <a href="https://github.com/schedion/hass-ubpet_cat_litter_hub-integration/actions/workflows/compat.yml"><img src="https://img.shields.io/static/v1?label=home%20assistant&amp;message=%E2%89%A5%202023.6.0&amp;color=1877A5&amp;style=for-the-badge" alt="home assistant" height="28"></a><br>
  <a href="https://github.com/schedion/hass-ubpet_cat_litter_hub-integration/releases/latest"><img src="https://img.shields.io/github/v/release/schedion/hass-ubpet_cat_litter_hub-integration?color=1877A5&amp;style=for-the-badge" alt="latest integration release" height="28"></a>
  <a href="https://github.com/schedion/hass-ubpet_cat_litter_hub-integration/releases"><img src="https://img.shields.io/github/downloads/schedion/hass-ubpet_cat_litter_hub-integration/latest/total?label=downloads&amp;color=1877A5&amp;style=for-the-badge" alt="downloads" height="28"></a><br>
  <a href="https://github.com/schedion/hass-ubpet_cat_litter_hub-integration/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/schedion/hass-ubpet_cat_litter_hub-integration/ci.yml?branch=release%2Ffurrytail-activity-fix&amp;label=checks&amp;style=flat" alt="checks" height="20"></a>
  <a href="https://github.com/schedion/hass-ubpet_cat_litter_hub-integration/issues"><img src="https://img.shields.io/github/issues/schedion/hass-ubpet_cat_litter_hub-integration?label=issues&amp;style=flat" alt="issues" height="20"></a><br>
  <a href="https://paypal.me/seb5594"><img src="https://img.shields.io/static/v1?label=Support&amp;message=PayPal&amp;color=0070BA&amp;logo=paypal&amp;logoColor=white&amp;style=for-the-badge" alt="PayPal" height="24"></a>
  <a href="https://buymeacoffee.com/seb5594"><img src="https://raw.githubusercontent.com/seb5594/Home-Assistant-Apps/473dc258f963096745aac327df54950eb9b59066/.github/assets/support-beer.svg" alt="Buy me a beer" height="24"></a><br>
  <a href="https://github.com/schedion/hass-ubpet_cat_litter_hub-integration#license"><img src="https://img.shields.io/github/license/schedion/hass-ubpet_cat_litter_hub-integration?label=license&amp;style=flat" alt="license" height="20"></a>
</p>
<!-- header:end -->

<p align="center"><b>🇬🇧 English</b> · <a href="README.de.md">🇩🇪 Deutsch</a></p>

A Home Assistant integration for smart cat litter boxes that share the UBPet / AIRROBO cloud API: **UPET, UBPet, AIR PET, AIRROBO, Robotail and Meowant**. Several accounts, providers and account regions run side by side in one integration, each with its own connection.

[Install](#installation) · [Choose the right app and region](#setting-up-an-account) · [App keys explained](docs/APP_KEYS.md) · [Legacy FurryTail setup](docs/FURRYTAIL_LEGACY.md) · [Troubleshooting](#troubleshooting) · [Dashboard cards](#dashboard-cards)

**Upstream hardware test:** the upstream maintainer reported a successful UBPet C20 test on [`v2026.11.03.2`](https://github.com/seb5594/hass-ubpet_cat_litter_hub-integration/releases/tag/v2026.11.03.2). Automated compatibility checks use simulated cloud traffic. Fork-specific behavior may need separate device testing; see [TESTING.md](docs/TESTING.md).

## What it does

- **Provider and region per account.** The region is an explicit choice. The Home Assistant country and time zone only provide the pre-selection and show what it was derived from (`EU · DE`, `NA · America/Chicago`).
- **One persistent, encrypted MQTT connection per account** for status messages and commands; no local broker needed. REST sync every three minutes (60–3600 s configurable), plus after visit and configuration messages, with at most four parallel requests per account.
- **Status and diagnostics:** box status, weight, waste bin, odour block, firmware, online, cover, drum, scale, camera, light, cat presence. Hardware-dependent entities are only created if the device reports them.
- **Visit history** with durably stored deduplication and up to 10,000 visits per cat. Derived from it: visits and time in the box over 24 hours, **visits and cleans today**, last clean, **cleans since bin reset** (a substitute if the vendor counter gets stuck), cat that used the box last, weight at the last visit and weight change.
- **Control:** automatic cleaning including delay, child lock, shake mode, foreign object detection, bin warning, do-not-disturb and light schedule, empty-bin reminder (time, presets and individual weekdays). Reset the bin and the odour block. Cleaning, smoothing and rake are only enabled when the device allows it; a box that reports "running" while idle stays operable.
- **Scheduled cleans** as a sensor (number of active ones, times as attribute).
- **Events** `ubpet_visit`, `ubpet_box_event` and `ubpet_presence` for automations; known event numbers carry a readable `event_name`.
- **New devices and cats** are discovered while running. Cats with the same cloud ID in different accounts stay separate.
- **Languages:** UI, entity names, states and error messages follow the Home Assistant language automatically: German, English, French, Spanish, Italian, Dutch, Polish, Portuguese (PT/BR), Russian, Ukrainian, Czech, Swedish, Danish, Norwegian, Finnish, Turkish, Japanese, Korean, Chinese (simplified/traditional). If a language is missing, English is shown.
- **Downloadable diagnostics** with credentials, device and pet identifiers redacted.

**Urine/stool are estimates based on the visit duration.** The entities and the adjustable duration threshold are kept but explicitly labelled "estimated"; the API does not confirm a kind of excretion.

## Installation

Known app profiles are selected automatically from the provider and region. Most users only enter their account details. If you need a custom profile, read [App IDs and signing keys](docs/APP_KEYS.md) before entering values. The repository also documents the [origin and licensing scope of bundled app data](docs/APP_SCHLUESSEL.md).

Home Assistant Core **2023.6.0 or newer**, see [hacs.json](hacs.json). The state of the versions actually tested is described in [TESTING.md](docs/TESTING.md).

1. Search for **Cat Litter Hub** in HACS (Home Assistant 2026.10 and older) or in
   **Settings → Marketplace** (2026.11 and newer), or use the *HACS · Marketplace* badge above.
   To install this fork, add `https://github.com/schedion/hass-ubpet_cat_litter_hub-integration`
   as a custom repository (category **Integration**). For upstream, use
   `https://github.com/seb5594/hass-ubpet_cat_litter_hub-integration` instead.
2. Download **Cat Litter Hub** and restart Home Assistant.
3. Under **Settings → Devices & services → Add integration**, search for **Cat Litter Hub** (the brands UPET, UBPet, AIRROBO, Robotail and Meowant find the entry as well).

### Installing the `schedion` test fork

Use this only if you want to test changes from the `schedion` fork. In HACS or Marketplace, add `https://github.com/schedion/hass-ubpet_cat_litter_hub-integration` as a custom repository with category **Integration**, then install or update **Cat Litter Hub**. Check the [latest fork release](https://github.com/schedion/hass-ubpet_cat_litter_hub-integration/releases/latest) for the current version. Restart Home Assistant after installing an update.

The fork and the upstream integration use the same Home Assistant domain. Keep only one installed copy of Cat Litter Hub at a time; adding both repositories to HACS does not make the integrations safe to run side by side.

### Switching from the UPET integration or a fork

The domain is now `ubpet_cat_litter_hub`. This lets the integration be installed next to the original (CrazzyBerg) and the forks without the two getting in each other's way. Existing entries of the old `ubpet` domain can be adopted, **keeping** entity IDs, devices, visit history, duration thresholds and options:

1. Create a Home Assistant backup.
2. Remove the folder `custom_components/ubpet` (the old integration must no longer run), install Cat Litter Hub, restart Home Assistant.
3. **Add integration → Cat Litter Hub → Adopt the existing UPET setup.** Repeat for every old entry. The emptied old entry disappears by itself afterwards.

The former standalone `robotail` domain is not rewritten automatically; create a new Cat Litter Hub entry with the provider **Robotail** instead. Note: box status and cat position now return keys (`standby`, `running`, `paused`; `inside`, `away`) instead of English texts so that they can be translated. Please adjust automations that compare against the old texts.

## Setting up an account

1. Select the **app of the account**. The print on the litter box is not decisive.
2. Enter the **server region of the account** and the country used at registration. The pre-selection is a suggestion; the region in the app is what counts.
3. Enter your account and password.
4. For another provider or account, choose **Add entry** again.

| Choice | Backend | Notes |
| --- | --- | --- |
| UPET / UBPet | EU, North America, Japan/Korea, Russia | Regional endpoints; North America has a different app ID |
| AIR PET / AIRROBO | Same regional Airrobo endpoints | Own app profile; do not derive it from the hardware brand |
| Robotail | Regional Airrobo endpoint with the Robotail app ID | EU described in the source fork; other regions without hardware confirmation |
| Meowant | `apis.airrobo-home.com` | Fixed NA/global backend host; still enter the account country |
| AIR PET on `ubtrobot.com` | EU, North America, global, China | Experimental: known alternative hosts, no general account confirmation yet |

The integration **does not try credentials on different servers automatically**: a wrong region gives the same answer as a wrong password, and every failed attempt counts. If the login fails, first compare app, account region and account country. After a clear password rejection, further automatic login attempts of that client are stopped.

On the **selected server**, the first login does try the other known app profiles, but only while the server answers "no such account" or "app not accepted". Regional app variants keep their accounts under their own app ID; any password rejection ends the search immediately. Accounts registered with a **phone number** are additionally tried with the international dialing code (`86` instead of `CN`) and the number without a typed `+86` prefix, as the mainland China app does.

**Regional app variants without a bundled profile** (for example UPET-NA, UPET-ASIA or AIR宠物) can be entered by hand in the account form using **App ID**, **Server URL** and **App signing key**. These fields are available directly; Home Assistant removed the user-profile Advanced Mode toggle in 2026.6. The optional **Custom app area code** field allows apps that omit `areaCode` to leave it blank; bundled profiles continue using the selected country automatically. A known app ID keeps its predefined key, so pairing it with another server only needs the URL. The error message tells apart an unknown account, a rejected app profile and a rejected password.

Other UBTECH products on the same account (such as a robot vacuum) are recognised because the litter box service refuses them, and they are left out. They appear under `other_devices` in the diagnostics. Connection or server errors never hide a litter box.

The vendor partly allows only one session per account. When another login takes the session over, the integration backs off with a growing delay and also pauses REST logins. A separate account shared by the owner can help; some settings still require owner rights.

## Troubleshooting

| What you see | What to check |
| --- | --- |
| The server says the account is unknown | Confirm the app used to create the account and its server region. A correct country does not compensate for the wrong app or region. |
| Some optional sensors show `unknown` | The cloud API may omit that field or history may not contain a matching event. A button entity showing `unknown` while idle is normal. |
| Visit activity stays empty for a legacy FurryTail account | Update to the latest `schedion` test fork release, restart Home Assistant, and allow the next refresh. If it remains empty, download integration diagnostics and check that identifiers are redacted before sharing them. |
| Login works but controls are unavailable | Check that MQTT is enabled in the integration options and that the device is online. |

For a legacy FurryTail account, follow the [dedicated setup notes](docs/FURRYTAIL_LEGACY.md). They describe one working U.S. account and do not publish its app signing key.

## Dashboard cards

Two cards are registered automatically when the integration loads; no resource has to be added and no file copied. They appear in the card picker as **Cat Litter Hub – Litter box** and **Cat Litter Hub – Cat** and have a visual editor. Entities are found through the device, so renaming entities does not break a card, and all texts follow your language.

```yaml
type: custom:ubpet-litter-box-card
device_id: <litter box device>      # chosen in the editor
name: Cat litter box                # optional
image: /local/litter-box.png        # optional picture
sections: [status, presence, bin, chips, actions, stats]   # order and visibility
chips: [online, deodorant, child_lock, auto_clean_delay, problems]
actions: [clean, flatten, reset_bin, request_state]
stats: [cleans_today, last_clean, last_used_by]
```

```yaml
type: custom:ubpet-cat-card
device_id: <cat device>
show_picture: true
stats: [cat_last_visit_duration, visits_split, cat_last_poo, cat_last_pee]
```

Available `actions`: `clean`, `pause_clean`, `resume_clean`, `flatten`, `pause_flatten`, `resume_flatten`, `rake_up`, `rake_down`, `reset_bin`, `reset_deodorant`, `request_state`, `rest_request` (reset actions ask for confirmation; buttons the device currently does not allow are greyed out). Available `stats` for the litter box: `visits_today`, `cleans_today`, `last_clean`, `last_visit`, `last_used_by`, `cleans_since_bin_reset`, `remaining_bin_uses`, `scheduled_cleans`, `firmware_version`; for a cat: `cat_last_visit_duration`, `visits_split`, `cat_visits_24h`, `cat_visits_today`, `cat_last_visit`, `cat_last_poo`, `cat_last_pee`, `cat_pee_visits_24h`, `cat_poo_visits_24h`, `cat_duration_24h`, `cat_average_duration_24h`, `cat_maximum_duration_24h`, `cat_last_visit_weight`, `cat_weight_change`. Selected values that the device does not provide are skipped.

## Data quality and resources

24-hour and daily values refer to the imported vendor records. The attribute `history_complete_24h` and the diagnostic sensor **History fetch limit reached** show possible gaps. A long outage with more records than the fetch limit cannot be reconstructed completely without confirmed pagination. Historical import data is not written retroactively into the recorder. "Today" follows the Home Assistant time zone.

The options control the REST interval (60–3600 seconds), the fetch limit (20–200 records per device and stream) and MQTT. With MQTT disabled, REST sensors stay available; device commands are then unavailable.

Failures of optional endpoints do not replace existing values with zeros. Missing HTTP endpoints are not requested again for an hour. Routine messages are logged at debug level; connection problems are reported once per state change. Frequently changing timestamp diagnostic sensors are disabled by default on new installations.

## Development and sources

- [Device test for C20 and Robotail](docs/TESTING.md)
- [Legacy FurryTail account setup](docs/FURRYTAIL_LEGACY.md)
- [Architecture, new brands and translations](docs/DEVELOPMENT.md)
- [Forks, branches, issues and open findings](docs/SOURCES.md)
- [Version scheme and workflow](docs/WORKFLOW.md)
- [Changelog](CHANGELOG.md)

The starting point is [CrazzyBerg/upet-hass](https://github.com/CrazzyBerg/upet-hass). Important protocol and bug findings come from [PnnnG](https://github.com/PnnnG/upet-hass-multi-region), [Robotail](https://github.com/hermeneanc/robotail-hass), [pfgcoder](https://github.com/pfgcoder/meowant-hass), [bojanrajkovic](https://github.com/bojanrajkovic/upet-hass) and the other forks listed in the sources overview.

## Name and discoverability

**Cat Litter Hub** is the independent integration name, `ubpet_cat_litter_hub` the technical domain. UBPet is UBTECH's brand that carries the "upet/ubpet" word stem; AIRROBO (`airrobo-home.com`) is the shared platform that the manufacturers of other brands run on as well. That is why "ubpet" is in the repository name, while the other brands are in the description, topics, HACS name and this README. No ownership relation to Robotail or Meowant is derived from that. Sources: [UBPet](https://www.ubpet.com/pages/about-us), [AIRROBO](https://air-robo.com/pages/about-airrobo).

Recommended GitHub description:

> Home Assistant / HACS integration for smart cat litter boxes that use the UBPet / AIRROBO cloud: UPET, UBPet, AIR PET, AIRROBO, Robotail and Meowant. Multi-account, multi-region, 20 languages, MQTT push and visit statistics.

Recommended topics:

`home-assistant` · `hacs` · `custom-integration` · `cat-litter` · `litter-box` · `smart-litter-box` · `ubpet` · `upet` · `airrobo` · `air-pet` · `robotail` · `meowant` · `mqtt` · `multi-account` · `multi-region`

## Origin and license status

The earlier blanket MIT statement for `2026.11.09.1` was not supported for remaining upstream-derived code. The `2026.11.19.1` candidate replaces the implementations identified in the HACS review and records the installable distribution. The [MIT License](LICENSE) covers the project implementation and original artwork in this source snapshot; it does not retroactively relicense older archives. [PROVENANCE.md](docs/PROVENANCE.md) describes the rewrite and its review limits. The upstream HACS submission remains a draft; this fork publishes test releases for custom-repository installs and is not the upstream listing.

<!-- support:begin -->
## Say thanks ☕

This fork builds on the work of the upstream maintainer, [seb5594](https://github.com/seb5594). If you would like to support the upstream project, you can use the links below.

[![PayPal](https://img.shields.io/static/v1?label=Support&message=PayPal&color=0070BA&logo=paypal&logoColor=white&style=for-the-badge)](https://paypal.me/seb5594) [![Buy me a beer](https://raw.githubusercontent.com/seb5594/Home-Assistant-Apps/473dc258f963096745aac327df54950eb9b59066/.github/assets/support-beer.svg)](https://buymeacoffee.com/seb5594)
<!-- support:end -->

<!-- license:begin (generated from the license file) -->
## License

[![license](https://img.shields.io/static/v1?label=license&message=MIT&color=5B6770&style=flat)](LICENSE)

Published under the [MIT License](LICENSE).
<!-- license:end -->
