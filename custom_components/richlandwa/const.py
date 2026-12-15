"""Constants for the MyMeter Energy integration (PSE&G, City of Richland WA, and other portals)."""

DOMAIN = "richlandwa"

CONF_USERNAME = "username"
CONF_PASSWORD = "password"
CONF_COOKIE = "cookie"
CONF_MFA_METHOD = "mfa_method"
CONF_MFA_CODE = "mfa_code"
CONF_AUTH_SERVER_URL = "auth_server_url"
CONF_ELECTRIC_RATE = "electric_rate"
CONF_WATER_RATE = "water_rate"
CONF_AUTH_TYPE = "auth_type"
CONF_KEEP_ALIVE = "keep_alive"
CONF_PORTAL_URL = "portal_url"

AUTH_TYPE_MYMETER = "mymeter"
AUTH_TYPE_OKTA = "okta"
AUTH_TYPE_COOKIE = "cookie"

DEFAULT_MFA_METHOD = "sms"
DEFAULT_SCAN_INTERVAL_HOURS = 4
# MyMeter sessions time out after about 10 minutes without requests; with pings
# every 10 minutes they still expired at random, every 4 minutes they stay alive.
# Each delay is picked at random within this range rather than on a fixed beat.
KEEPALIVE_MIN_SECONDS = 4 * 60
KEEPALIVE_MAX_SECONDS = 5 * 60
KEEPALIVE_RETRY_SECONDS = 60
DEFAULT_AUTH_SERVER_URL = "http://127.0.0.1:8000"
# MyMeter portals the integration can sign in to, by base URL. Entries created
# before portal selection have no portal stored and use the default (NJ).
PORTAL_URL_NJ = "https://mysmartenergy.nj.pseg.com"
PORTAL_URL_LI = "https://mysmartenergy.psegliny.com"
PORTAL_URL_RICHLAND = "https://myaccount.richlandwa.gov"
DEFAULT_PORTAL_URL = PORTAL_URL_NJ
PORTALS = {
    PORTAL_URL_NJ: "PSE&G New Jersey",
    PORTAL_URL_LI: "PSEG Long Island (experimental)",
    PORTAL_URL_RICHLAND: "City of Richland WA (experimental)",
}
# MyMeter keeps the selected service (electric, gas, or water) in the session, and the
# usage chart shows whichever one was viewed last, in the browser or by this integration.
# On portals whose accounts can have both services, the electric service must be selected
# before each electricity fetch and the water service before each water fetch.
# Portals without an entry here have only electric service and no selection is needed.
SERVICE_TYPE_ELECTRIC = 1
SERVICE_TYPE_WATER = 2
SERVICE_TYPE_GAS = 4
# Per-portal service-type map: keys are "electric", "gas", "water" where present.
# Portals with no entry have electric-only accounts (e.g. PSEG Long Island).
PORTAL_SERVICE_TYPES = {
    PORTAL_URL_NJ: {"electric": SERVICE_TYPE_ELECTRIC, "gas": SERVICE_TYPE_GAS},
    PORTAL_URL_RICHLAND: {"electric": SERVICE_TYPE_ELECTRIC, "water": SERVICE_TYPE_WATER},
}
# Default electricity rates ($/kWh). The user can override in the Options flow, or leave
# blank to let the integration use the portal's own rolling average when available.
# PSE&G NJ rate (~24.7 cents in 2024); Richland WA rate (~10.0c 2025 + 8.5% 2026 increase).
PORTAL_DEFAULT_ELECTRIC_RATES = {
    PORTAL_URL_NJ: 0.247,
    PORTAL_URL_LI: 0.247,
    PORTAL_URL_RICHLAND: 0.1085,
}
DEFAULT_ELECTRIC_RATE = 0.247
# Default water rate ($/CCF). Richland WA average residential combined rate.
DEFAULT_WATER_RATE = 0.85

MFA_METHOD_SMS = "sms"
MFA_METHOD_EMAIL = "email"

ATTR_METER = "meter"
ATTR_LATEST_DATE = "latest_date"
ATTR_PREVIOUS_DATE = "previous_date"
ATTR_PREVIOUS_KWH = "previous_kwh"
ATTR_PREVIOUS_CCF = "previous_ccf"
ATTR_PREVIOUS_COST = "previous_cost"
ATTR_LATEST_COST = "latest_cost"
ATTR_RATE_APPLIED = "rate_applied"
ATTR_RATE_SOURCE = "rate_source"
ATTR_RATE_7D_AVG = "rate_7d_avg"
ATTR_DAYS_USED_FOR_RATE = "days_used_for_rate"
ATTR_IS_EXACT_PORTAL_COST = "is_exact_portal_cost"
ATTR_HISTORY_14D = "history_14d"
ATTR_TEMPERATURE_HIGH = "temperature_high"
ATTR_TEMPERATURE_LOW = "temperature_low"
ATTR_TEMPERATURE_AVG = "temperature_avg"
