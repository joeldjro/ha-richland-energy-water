# MyMeter Energy — City of Richland WA Fork

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub Release](https://img.shields.io/github/v/release/joeldjro/ha-richland-energy-water)](https://github.com/joeldjro/ha-richland-energy-water/releases)

> **This is a fork of [sidprax/ha-pseg](https://github.com/sidprax/ha-pseg)** that adds support for the **City of Richland, Washington** utility portal — including both **electricity and water** readings. A pull request to merge this work into the upstream integration is in progress.

Home Assistant integration for **MyMeter** (VertexOne) utility portals. This fork extends the original PSE&G integration to support the City of Richland's [MyMeter portal](https://myaccount.richlandwa.gov), which uses the same underlying platform but serves both electric smart meter readings and water usage (CCF) to Richland, WA residential and commercial customers.

---

## What's New in This Fork

| Feature | Status |
|---|---|
| City of Richland WA portal support | ✅ Added |
| Water consumption sensor (CCF) | ✅ Added |
| Water cost sensor ($/CCF) | ✅ Added |
| Water Long-Term Statistics (LTS) | ✅ Added |
| Water rate configuration option | ✅ Added |
| Portal-aware Pacific timezone support | ✅ Fixed |
| Per-portal electric rate defaults | ✅ Added |
| PSE&G NJ and Long Island portals | ✅ Preserved (no regression) |

---

## Supported Portals

| Portal | URL | Electric | Water | Gas | Auth |
|---|---|---|---|---|---|
| PSE&G New Jersey | [mysmartenergy.nj.pseg.com](https://mysmartenergy.nj.pseg.com) | ✅ | — | ✅ | Automated or Cookie |
| PSEG Long Island _(experimental)_ | [mysmartenergy.psegliny.com](https://mysmartenergy.psegliny.com) | ✅ | — | — | Cookie only |
| City of Richland WA _(experimental)_ | [myaccount.richlandwa.gov](https://myaccount.richlandwa.gov) | ✅ | ✅ | — | Cookie only |

> **Note:** Any portal marked _experimental_ relies on a manually exported browser cookie for authentication. The automated add-on is only supported for PSE&G New Jersey.

---

## Features

- **Daily Smart Meter Readings** — Electricity usage in kWh (`sensor.pseg_electricity_consumption`).
- **Daily Water Readings** _(Richland WA only)_ — Water usage in CCF (`sensor.pseg_water_consumption`).
- **Cost Tracking** — Estimated daily electric and water costs in USD (`sensor.pseg_electricity_cost`, `sensor.pseg_water_cost`).
- **Dynamic Rate Derivation** — Automatically derives your effective electric rate from the portal's 7-day rolling average cost/kWh. Override with a custom rate in Options.
- **Water Rate Configuration** — Set your water rate ($/CCF) in Options for cost estimates. Defaults to Richland's current combined rate.
- **Home Assistant Energy Dashboard** — Native Long-Term Statistics (LTS) for electricity and water.
- **Historical Backfill** — Action (`pseg.backfill_history`) to import up to 2 years of history into HA Energy statistics.
- **14-Day History** — Full 14-day daily usage + cost breakdown in entity attributes for custom Lovelace charts.
- **Outdoor Temperature** — Daily high/low/average from the portal (`sensor.pseg_outdoor_temperature`).
- **Manual Refresh** — Button entity (`button.pseg_refresh_data`) to trigger an on-demand fetch.
- **Lovelace Energy Card** — Bundled `pseg-energy-card` auto-registered as a frontend resource.
- **State Restoration** — Sensors survive restarts and remain available during reauth without going unavailable.

---

## Sensors

| Entity ID | Name | Unit | Notes |
|---|---|---|---|
| `sensor.pseg_electricity_consumption` | Electricity Consumption | kWh | Latest daily reading |
| `sensor.pseg_electricity_cost` | Electricity Cost | USD | Estimated or exact from portal |
| `sensor.pseg_water_consumption` | Water Consumption | CCF | Richland WA only |
| `sensor.pseg_water_cost` | Water Cost | USD | Richland WA only, estimated |
| `sensor.pseg_outdoor_temperature` | Outdoor Temperature | °F | From portal alongside readings |
| `sensor.pseg_latest_reading_date` | Latest Reading Date | — | Date of most recent data point |
| `sensor.pseg_next_update` | Next Update | timestamp | Scheduled next fetch |
| `sensor.pseg_connection_status` | Connection Status | — | connected / auth_required / error |
| `sensor.pseg_meter_id` | Meter ID | — | Meter label from portal |

> **Data lag:** The City of Richland portal typically shows readings with a 1–2 day delay (e.g. Monday's data may not appear until Wednesday). This is a portal limitation, not an integration issue.

---

## Installation

### Marketplace (Custom Repository)

Until this fork is merged into the upstream integration:

1. In Home Assistant, go to **Marketplace → Integrations → ⋮ → Custom Repositories**
2. Add: `https://github.com/joeldjro/ha-richland-energy-water`
3. Category: **Integration**
4. Click **Download** on "MyMeter Energy"
5. Restart Home Assistant

### Manual

1. Copy the `custom_components/pseg/` folder into your HA `config/custom_components/` directory
2. Restart Home Assistant

---

## Configuration

### Step 1 — Add the Integration

**Settings → Devices & Services → Add Integration → "MyMeter Energy"**

Select **City of Richland WA** as your portal, then choose **Browser Cookie** as the authentication method.

### Step 2 — Get Your Session Cookie

The Richland portal does not support automated sign-in, so you need to export your session cookie from a browser:

1. Sign in to [myaccount.richlandwa.gov](https://myaccount.richlandwa.gov) in your browser
2. Open **DevTools** (F12) → **Application** (Chrome) or **Storage** (Firefox) → **Cookies**
3. Find the domain `myaccount.richlandwa.gov`
4. Copy the full value of the `ASP.NET_SessionId` cookie (and `__RequestVerificationToken` if present)
5. Alternatively, use a browser extension like **EditThisCookie** or **Cookie-Editor** to export all cookies as a header string

> **Tip:** Paste the entire cookie header string (all cookies joined with `; `) into the integration setup. The integration stores it and refreshes its own session from there.

### Step 3 — Options

After setup, configure these options in **Settings → Devices & Services → MyMeter Energy → Configure**:

| Option | Description | Default |
|---|---|---|
| **Electricity Rate ($/kWh)** | Custom electric rate override. Leave blank to use the auto-derived 7-day average from the portal. | Auto (Richland ~$0.1085/kWh) |
| **Water Rate ($/CCF)** | Rate used to estimate water cost. Richland's residential combined rate. | $0.85/CCF |
| **Keep-Alive** | Ping the portal every few minutes to keep the session alive between fetches. | On |
| **Auth Server URL** | URL of the PSE&G companion add-on (PSE&G NJ only). Not used for Richland. | — |

---

## Energy Dashboard

The integration registers **Long-Term Statistics** automatically:

| Statistic ID | Measures | Unit |
|---|---|---|
| `pseg:electricity_consumption` | kWh consumed | kWh |
| `pseg:electricity_cost` | Electric cost | USD |
| `pseg:water_consumption` | ft³ consumed (1 CCF = 100 ft³) | ft³ |
| `pseg:water_cost` | Water cost | USD |

Add these to the **Energy Dashboard** under **Electricity Grid → Electricity imported** and **Water → Water consumed**.

> HA's Energy Dashboard expects water in **liters or gallons** natively — use the `pseg:water_consumption` statistic with a unit helper or the custom card for CCF-based tracking.

### Backfilling History

To import historical data (up to 2 years):

**Developer Tools → Actions → `pseg.backfill_history`**

---

## Relationship to Upstream

This fork is based on **[sidprax/ha-pseg](https://github.com/sidprax/ha-pseg)** (v1.2.1) and extends it to support any MyMeter portal that offers water service. The changes are designed to be backward-compatible with existing PSE&G NJ installs:

- The integration `domain` and component folder remain `pseg` — no migration needed
- Existing PSE&G NJ entity IDs (`sensor.pseg_*`) are unchanged
- Water sensors only appear for portals with a configured water service type (Richland WA currently)
- Portal timezone is now resolved per-portal (Pacific for Richland, Eastern for NJ/LI)

A pull request to upstream is in progress. Once merged, users of the official `ha-pseg` integration will gain City of Richland WA support through the standard HACS release.

---

## Known Limitations

- **Cookie expiry:** Browser cookies expire (typically 30–90 days). When the session expires, the `sensor.pseg_connection_status` sensor will show `auth_required` and HA will notify you to re-authenticate via **Settings → Devices & Services → MyMeter Energy → Reconfigure**.
- **Data lag:** Richland's portal posts readings 1–2 days after the meter date.
- **Water cost is estimated:** The portal does not return an exact water bill amount the way it does for electricity on some portals. Cost is calculated as `CCF × configured_rate`.
- **No gas support for Richland:** Richland's gas service (if applicable) is not available through the MyMeter portal.

---

## Reporting a Problem

1. Enable debug logging in `configuration.yaml`:
   ```yaml
   logger:
     logs:
       custom_components.pseg: debug
   ```
2. Download the diagnostics file: **Settings → Devices & Services → MyMeter Energy → ⋮ → Download Diagnostics** (cookies and passwords are automatically stripped)
3. Open an issue at [joeldjro/ha-richland-energy-water](https://github.com/joeldjro/ha-richland-energy-water/issues) with the diagnostics attached

---

## License

MIT — same as the upstream [sidprax/ha-pseg](https://github.com/sidprax/ha-pseg). See [LICENSE](LICENSE).

---

_Fork maintained by [@joeldjro](https://github.com/joeldjro). Based on [sidprax/ha-pseg](https://github.com/sidprax/ha-pseg). Pull request to upstream in progress._
