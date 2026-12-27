---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: asterwise-com Agentic Access
  operation_count: 144
  slug: asterwise-com-agentic-access
  summary_line: 144 operations · 16 acting
api_count: 1
apis:
- baseURL: https://api.asterwise.com
  baseurl_source: declared
  description: Advanced Vedic calculations — divisional charts, ashtakavarga, shadbala, gochar, yogini dasha, ashtottari dasha.
  name: asterwise-com Advanced API
  phrasing_intents:
  - id: ashtakavarga_v1_astro_ashtakavarga_post
    intent: Compute Ashtakavarga for a birth chart
    question: How do I get the Ashtakavarga bindu table for a chart?
  - id: ashtottari_dasha_v1_astro_ashtottari_post
    intent: Compute Ashtottari Dasha periods
    question: Can I get the Ashtottari Dasha for a chart where Rahu is in a Kendra?
  - id: get_vedic_events_v1_astro_events_post
    intent: List Vedic events over a date range
    question: What happens to a chart over the next 31 days?
  - id: get_vedic_daily_factors_v1_astro_daily_factors_post
    intent: Get Vedic daily factors for a day
    question: What are the classical factors for a person on a given day?
  - id: get_tarabala_v1_astro_tarabala_post
    intent: Get Tarabala and Chandrabala for a date range
    question: When does the Moon change nakshatra and sign over a date range?
  - id: divisional_charts_v1_astro_divisional_post
    intent: Compute divisional charts (Varga)
    question: What do the divisional charts reveal about wealth, career and dharma?
  - id: get_strength_report_v1_astro_strength_post
    intent: Build a composite planetary strength report
    question: How strong are the planets in a chart when I combine shadbala, divisional charts and Ashtakavarga?
  - id: get_transits_v1_astro_transits_post
    intent: Scan planetary transits over a date range
    question: When do planets ingress signs or station retrograde over a date range?
  phrasing_ops: 9
  slug: asterwise-com-advanced-api
- baseURL: https://api.asterwise.com
  baseurl_source: declared
  description: The Astro API from asterwise-com — 4 operation(s) for astro.
  name: asterwise-com Astro API
  phrasing_intents:
  - id: get_panchanga_query_v1_astro_panchanga_get
    intent: Get the Panchanga for a day
    question: What are the tithi, nakshatra and yoga for a given date?
  - id: get_choghadiya_query_v1_astro_panchanga_choghadiya_get
    intent: Get Choghadiya for a day
    question: Which hours of the day are considered auspicious or inauspicious?
  - id: get_hora_query_v1_astro_panchanga_hora_get
    intent: Get planetary hours for a day
    question: Which planet rules each hour of the day?
  - id: get_rahu_kaal_query_v1_astro_panchanga_rahu_kaal_get
    intent: Get Rahu Kaal for a day
    question: When is Rahu Kaal on a given day?
  phrasing_ops: 4
  slug: asterwise-com-astro-api
- baseURL: https://api.asterwise.com
  baseurl_source: declared
  description: Core Vedic astrology calculations — natal charts, panchanga, dasha, doshas, yogas, matchmaking, sade sati.
  name: asterwise-com Astrology API
  phrasing_intents:
  - id: get_atmakaraka_v1_astro_atmakaraka_post
    intent: Compute Jaimini Charakarakas
    question: Which planet is the Atmakaraka in a chart?
  - id: get_chart_v1_astro_chart_post
    intent: Generate a Kundali chart as SVG
    question: Can I get a Vedic chart as a scalable SVG?
  - id: get_natal_chart_v1_astro_natal_post
    intent: Calculate a Vedic natal chart
    question: What are the planet positions and house placements in a Vedic natal chart?
  - id: panchanga_v1_astro_panchanga_post
    intent: Get the daily Panchanga
    question: What are the tithi, nakshatra and yoga for a given day?
  - id: get_choghadiya_v1_astro_panchanga_choghadiya_post
    intent: Get Choghadiya periods for a day
    question: Which Choghadiya periods are auspicious for starting an activity?
  - id: get_hora_v1_astro_panchanga_hora_post
    intent: Get planetary hours for a day
    question: Which planet rules each unequal planetary hour of the day?
  - id: get_rahu_kaal_v1_astro_panchanga_rahu_kaal_post
    intent: Get Rahu Kaal and inauspicious periods
    question: When are Rahu Kaal, Gulika Kaal and Yamaganda Kaal on a date?
  - id: get_panchanga_calendar_v1_astro_panchanga_calendar_get
    intent: Get a monthly Panchanga calendar
    question: What is the Panchanga for every day of a month?
  phrasing_ops: 38
  slug: asterwise-com-astrology-api
- baseURL: https://api.asterwise.com
  baseurl_source: declared
  description: The Crystals API from asterwise-com — 5 operation(s) for crystals.
  name: asterwise-com Crystals API
  phrasing_intents:
  - id: get_crystals_v1_crystals_get
    intent: List all crystals
    question: Which crystals are in the database?
  - id: get_by_planet_v1_crystals_by_planet__planet__get
    intent: List crystals for a Vedic planet
    question: Which crystals are ruled by Venus?
  - id: get_recommendations_v1_crystals_recommend_post
    intent: Recommend crystals by sign, chakra or keyword
    question: What crystals go with my zodiac sign?
  - id: get_natal_recommendations_v1_crystals_recommend_natal_post
    intent: Recommend crystals from a natal chart
    question: Which crystals does my natal chart recommend?
  - id: get_crystal_v1_crystals__name__get
    intent: Look up a single crystal
    question: What are the properties of amethyst?
  phrasing_ops: 5
  slug: asterwise-com-crystals-api
- baseURL: https://api.asterwise.com
  baseurl_source: declared
  description: The Dreams API from asterwise-com — 2 operation(s) for dreams.
  name: asterwise-com Dreams API
  phrasing_intents:
  - id: get_symbols_v1_dreams_symbols_get
    intent: Browse the dream symbol database
    question: What does a snake mean in a dream according to both Jungian and Vedic traditions?
  - id: get_symbol_v1_dreams_symbol__name__get
    intent: Interpret a single dream symbol
    question: What does it mean to dream of teeth falling out in Vedic and Western dream traditions?
  phrasing_ops: 2
  slug: asterwise-com-dreams-api
- baseURL: https://api.asterwise.com
  baseurl_source: declared
  description: Daily, weekly, monthly, and yearly horoscopes by moon sign.
  name: asterwise-com Horoscope API
  phrasing_intents:
  - id: get_daily_horoscope_v1_horoscope_daily__moon_sign__get
    intent: Get today's daily horoscope for a Moon sign
    question: What does today's horoscope say for my Moon sign?
  - id: get_weekly_horoscope_v1_horoscope_weekly__moon_sign__get
    intent: Get this week's weekly horoscope for a Moon sign
    question: What does this week's horoscope predict for my Moon sign?
  - id: get_monthly_horoscope_v1_horoscope_monthly__moon_sign__get
    intent: Get this month's monthly horoscope for a Moon sign
    question: What does the monthly horoscope say for my Moon sign?
  - id: get_yearly_horoscope_v1_horoscope_yearly__moon_sign__get
    intent: Get this year's yearly horoscope for a Moon sign
    question: What does the yearly horoscope predict for my Moon sign?
  phrasing_ops: 4
  slug: asterwise-com-horoscope-api
- baseURL: https://api.asterwise.com
  baseurl_source: declared
  description: The keys API from asterwise-com — 1 operation(s) for keys.
  name: asterwise-com Keys API
  phrasing_intents:
  - id: get_my_usage_v1_keys_me_usage_get
    intent: Check my account's API usage
    question: How many API calls has my account used this month?
  phrasing_ops: 1
  slug: asterwise-com-keys-api
- baseURL: https://api.asterwise.com
  baseurl_source: declared
  description: Krishnamurti Paddhati — sub-lords, cuspal significations, KP chart, ruling planets.
  name: asterwise-com KP API
  phrasing_intents:
  - id: get_kp_chart_v1_astro_kp_chart_post
    intent: Compute a Krishnamurti Paddhati natal chart
    question: How do I get KP house positions and nakshatra lords for a birth chart?
  - id: get_kp_significators_v1_astro_kp_significators_post
    intent: Get KP house significators
    question: Which planets rule each house in a Krishnamurti Paddhati chart?
  - id: get_kp_ruling_planets_v1_astro_kp_ruling_planets_post
    intent: Find KP ruling planets at a moment
    question: Which planets rule the KP chart at a given date and time?
  phrasing_ops: 3
  slug: asterwise-com-kp-api
- baseURL: https://api.asterwise.com
  baseurl_source: declared
  description: Lal Kitab annual charts and planetary debt remedies.
  name: asterwise-com Lal Kitab API
  phrasing_intents:
  - id: get_lal_kitab_chart_v1_astro_lal_kitab_chart_post
    intent: Get a Lal Kitab chart
    question: Which Lal Kitab house is each planet in for a given birth time?
  - id: get_lal_kitab_remedies_v1_astro_lal_kitab_remedies_post
    intent: List Lal Kitab remedies
    question: What remedies does Lal Kitab suggest for planets with doubtful effects?
  phrasing_ops: 2
  slug: asterwise-com-lal-kitab-api
- baseURL: https://api.asterwise.com
  baseurl_source: declared
  description: Numerology calculations — life path, expression, soul urge, personal year, compatibility.
  name: asterwise-com Numerology API
  phrasing_intents:
  - id: get_numerology_profile_v1_numerology_profile_post
    intent: Build a full numerology profile
    question: How do I get a complete numerology profile from a person's name and birth date?
  - id: get_numerology_compatibility_v1_numerology_compatibility_post
    intent: Score numerology compatibility between two people
    question: How compatible are two people numerologically?
  - id: post_life_path_number_v1_numerology_life_path_post
    intent: Calculate a life path number
    question: What is my life path number?
  - id: get_life_path_number_v1_numerology_life_path_get
    intent: Get a life path number (deprecated GET)
    question: Is there still a deprecated GET endpoint for a life path number?
  - id: get_personal_year_number_v1_numerology_personal_year_get
    intent: Get a personal year number (deprecated GET)
    question: Is there still a deprecated GET endpoint for a personal year number?
  - id: post_personal_year_number_v1_numerology_personal_year_post
    intent: Calculate a personal year number
    question: What theme and opportunities does my personal year number hold?
  - id: get_business_name_v1_numerology_business_name_get
    intent: Score a business name numerologically (deprecated GET)
    question: Is there still a deprecated GET endpoint for business name numerology?
  - id: post_business_name_v1_numerology_business_name_post
    intent: Score a business name numerologically
    question: What is the Pythagorean Expression number of a business name?
  phrasing_ops: 29
  slug: asterwise-com-numerology-api
- baseURL: https://api.asterwise.com
  baseurl_source: declared
  description: Prashna (horary) astrology — chart cast for the moment of a question.
  name: asterwise-com Prashna API
  phrasing_intents:
  - id: get_prashna_v1_astro_prashna_post
    intent: Answer a horary question
    question: What will happen to my business deal if I ask a horary question right now?
  phrasing_ops: 1
  slug: asterwise-com-prashna-api
- baseURL: https://api.asterwise.com
  baseurl_source: declared
  description: The Tarot API from asterwise-com — 9 operation(s) for tarot.
  name: asterwise-com Tarot API
  phrasing_intents:
  - id: list_all_cards_v1_tarot_cards_get
    intent: List all 78 Rider-Waite-Smith tarot cards
    question: What are the full names and meanings of all 78 tarot cards?
  - id: get_single_card_v1_tarot_cards__card_id__get
    intent: Get one tarot card by slug ID
    question: What does the Ace of Wands card mean when upright and reversed?
  - id: list_major_arcana_v1_tarot_major_arcana_get
    intent: List the 22 Major Arcana cards
    question: What are the archetypal life themes of the Major Arcana?
  - id: list_cards_by_suit_v1_tarot_suits__suit__get
    intent: List tarot cards in one suit
    question: What are the 14 cards in the Cups suit?
  - id: get_daily_card_v1_tarot_card_of_the_day_get
    intent: Get today's card of the day
    question: Which tarot card is the card of the day?
  - id: draw_v1_tarot_draw_post
    intent: Draw random tarot cards
    question: Can I draw three random cards from the deck?
  - id: three_card_v1_tarot_spread_three_card_post
    intent: Do a past-present-future spread
    question: What led up to my current situation, what is it now, and where is it going?
  - id: celtic_cross_v1_tarot_spread_celtic_cross_post
    intent: Do a Celtic Cross spread
    question: What is my challenge, root and possible outcome in a Celtic Cross spread?
  phrasing_ops: 9
  slug: asterwise-com-tarot-api
- baseURL: https://api.asterwise.com
  baseurl_source: declared
  description: Geocoding and timezone helpers.
  name: asterwise-com Utilities API
  phrasing_intents:
  - id: geocode_v1_utils_geocode_get
    intent: Geocode a place name to coordinates and timezone
    question: How do I get the coordinates and timezone for a city like Mumbai?
  - id: timezone_from_coordinates_v1_utils_timezone_get
    intent: Find the IANA timezone for coordinates
    question: Which timezone covers a given latitude and longitude?
  phrasing_ops: 2
  slug: asterwise-com-utilities-api
- baseURL: https://api.asterwise.com
  baseurl_source: declared
  description: The Vedic Reference API from asterwise-com — 2 operation(s) for vedic reference.
  name: asterwise-com Vedic Reference API
  phrasing_intents:
  - id: get_reference_charts_v1_astro_reference_charts_get
    intent: Get test charts for astro calculation verification
    question: Can I check my natal calculation math against known reference values?
  - id: get_vedic_significations_v1_astro_significations_get
    intent: List what each house and planet signifies
    question: What does each house and planet mean in Brihat Parashara Hora Shastra?
  phrasing_ops: 2
  slug: asterwise-com-vedic-reference-api
- baseURL: https://api.asterwise.com
  baseurl_source: declared
  description: The Western API from asterwise-com — 7 operation(s) for western.
  name: asterwise-com Western API
  phrasing_intents:
  - id: get_planetary_hours_query_v1_western_planetary_hours_get
    intent: Get planetary hours for a date
    question: Which planets rule each hour of a given day?
  - id: get_void_of_course_query_v1_western_moon_void_of_course_get
    intent: Find void-of-course Moon days
    question: When is the Moon void-of-course in a date range?
  - id: get_daily_western_horoscope_v1_western_horoscope_daily__sun_sign__get
    intent: Get today's Western daily horoscope
    question: What does today's Western horoscope say for Aries?
  - id: get_weekly_western_horoscope_v1_western_horoscope_weekly__sun_sign__get
    intent: Get this week's Western weekly horoscope
    question: What does this week's Western horoscope predict for Leo?
  - id: get_monthly_western_horoscope_v1_western_horoscope_monthly__sun_sign__get
    intent: Get this month's Western monthly horoscope
    question: What does this month's Western horoscope say for Virgo?
  - id: get_yearly_western_horoscope_v1_western_horoscope_yearly__sun_sign__get
    intent: Get this year's Western yearly horoscope
    question: What does this year's Western horoscope predict for Scorpio?
  - id: compute_biorhythm_endpoint_v1_western_biorhythm_post
    intent: Compute biorhythm cycles
    question: What are my physical, emotional and intellectual biorhythm cycles today?
  phrasing_ops: 7
  slug: asterwise-com-western-api
- baseURL: https://api.asterwise.com
  baseurl_source: declared
  description: The Western Astrology API from asterwise-com — 25 operation(s) for western astrology.
  name: asterwise-com Western Astrology API
  phrasing_intents:
  - id: get_western_natal_chart_v1_western_natal_post
    intent: Calculate a Western natal chart
    question: How do I get a complete Western natal chart with houses and aspects?
  - id: get_moon_phase_v1_western_moon_phase_get
    intent: Get the Western lunar phase for a date
    question: What phase was the Moon in on a given date?
  - id: get_moon_calendar_v1_western_moon_calendar_get
    intent: Get a Western lunar phase calendar
    question: What were the Moon phases for every day of a month?
  - id: get_western_aspects_v1_western_aspects_post
    intent: Calculate aspects between planetary positions
    question: Which planets are in aspect to each other in a given chart?
  - id: get_daily_transits_v1_western_transits_daily_post
    intent: Get daily Western transits
    question: Which planets are transiting my natal chart each day?
  - id: get_weekly_transits_v1_western_transits_weekly_post
    intent: Get a 7-day Western transit window
    question: What transits happen over the next week?
  - id: get_monthly_transits_v1_western_transits_monthly_post
    intent: Get a 30-day Western transit window
    question: What transits happen over the next month?
  - id: get_western_horary_v1_western_horary_post
    intent: Calculate a Western horary chart
    question: How do I read a horary chart for a yes-or-no question?
  phrasing_ops: 26
  slug: asterwise-com-western-astrology-api
artifact_total: 84
common:
- group: other
  href: https://artifacts.apis.io/asterwise-com/capabilities/asterwise-com-capability-edges.yml
  title: asterwise-com Business Capability Map
  type: CapabilityMap
  url: capabilities/asterwise-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/asterwise-com/agentic-access/asterwise-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/asterwise-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/asterwise-com/rate-limits/asterwise-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/asterwise-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/asterwise-com/plans/asterwise-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/asterwise-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/asterwise-com/rules/asterwise-com-rules.yml
  title: ''
  type: Spectral
  url: rules/asterwise-com-rules.yml
- group: design
  href: https://artifacts.apis.io/asterwise-com/json-ld/asterwise-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/asterwise-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/asterwise-com/vocabulary/asterwise-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/asterwise-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/asterwise-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/asterwise-com/data-model/asterwise-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/asterwise-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/asterwise-com/changelog/asterwise-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/asterwise-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/asterwise-com/authentication/asterwise-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/asterwise-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/asterwise-com/lifecycle/asterwise-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/asterwise-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/asterwise-com/lifecycle/asterwise-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/asterwise-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/asterwise-com/errors/asterwise-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/asterwise-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/asterwise-com/conformance/asterwise-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/asterwise-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/asterwise-com/llms/asterwise-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/asterwise-com-llms.txt
- group: build
  href: https://artifacts.apis.io/asterwise-com/mcp/asterwise-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/asterwise-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/asterwise-com/mcp/asterwise-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/asterwise-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/asterwise-com/well-known/asterwise-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/asterwise-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/asterwise-com/hosts/asterwise-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/asterwise-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/asterwise-com/vendors/asterwise-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/asterwise-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/asterwise-com/packages/asterwise-com-packages.yml
  title: ''
  type: SDKs
  url: packages/asterwise-com-packages.yml
- group: build
  href: https://artifacts.apis.io/asterwise-com/packages/asterwise-com-packages.yml
  title: ''
  type: Packages
  url: packages/asterwise-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://asterwise.com/terms/
- group: auth
  title: ''
  type: Security
  url: https://asterwise.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://asterwise.com/privacy/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.asterwise.com/quickstart/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.asterwise.com&quot;</span
- group: auth
  href: https://artifacts.apis.io/asterwise-com/security/asterwise-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/asterwise-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/asterwise-com/security/asterwise-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asterwise-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://asterwise.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.asterwise.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://asterwise.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://asterwise.com/blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.asterwise.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.asterwise.com/
- group: operate
  title: ''
  type: Support
  url: mailto:support@asterwise.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/asterwise
- group: agent
  title: ''
  type: MCP
  url: https://mcp.asterwise.com/
- group: commercial
  href: https://artifacts.apis.io/asterwise-com/terms/asterwise-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/asterwise-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/asterwise-com/privacy/asterwise-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/asterwise-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/asterwise-com/eligibility/asterwise-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/asterwise-com-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://asterwise.com/.well-known/agent-skills/index.json
created: '2026-10-30'
description: Asterwise is an astrology and divination REST API for developers, offering 129 endpoints covering Vedic and Western astrology, numerology, tarot, crystals, dream symbols, and horoscopes. It provides a free sandbox tier with 500 calls per month, and paid plans starting at $10/month. The service includes an MCP tool server, official SDKs for Python and TypeScript, and publishes accuracy data and detailed documentation.
finops:
- has_sources: true
  method: derived
  name: asterwise-com Finops
  primary_unit: ''
  service_category: ''
  slug: asterwise-com-finops
  template: true
image: https://asterwise.com/public/og-image.png
json_schemas:
- name: ApiResponse[CardOfDayResponse]
  property_count: 3
  slug: asterwise-com-api-response-card-of-day-response
- name: ApiResponse[ChoghadiyaResponse]
  property_count: 3
  slug: asterwise-com-api-response-choghadiya-response
- name: ApiResponse[CrystalListResponse]
  property_count: 3
  slug: asterwise-com-api-response-crystal-list-response
- name: ApiResponse[CrystalRecommendResponse]
  property_count: 3
  slug: asterwise-com-api-response-crystal-recommend-response
- name: ApiResponse[CrystalsByPlanetResponse]
  property_count: 3
  slug: asterwise-com-api-response-crystals-by-planet-response
- name: ApiResponse[DreamSymbolListResponse]
  property_count: 3
  slug: asterwise-com-api-response-dream-symbol-list-response
- name: ApiResponse[DreamSymbol]
  property_count: 3
  slug: asterwise-com-api-response-dream-symbol
- name: ApiResponse[GeocodeResponse]
  property_count: 3
  slug: asterwise-com-api-response-geocode-response
- name: ApiResponse[HoraResponse]
  property_count: 3
  slug: asterwise-com-api-response-hora-response
- name: ApiResponse[HoroscopeData]
  property_count: 3
  slug: asterwise-com-api-response-horoscope-data
- name: ApiResponse[KPChartResponse]
  property_count: 3
  slug: asterwise-com-api-response-kpchart-response
- name: ApiResponse[KPRulingPlanetsResponse]
  property_count: 3
  slug: asterwise-com-api-response-kpruling-planets-response
- name: ApiResponse[KPSignificatorsResponse]
  property_count: 3
  slug: asterwise-com-api-response-kpsignificators-response
- name: ApiResponse[LalKitabChartResponse]
  property_count: 3
  slug: asterwise-com-api-response-lal-kitab-chart-response
- name: ApiResponse[LalKitabRemediesResponse]
  property_count: 3
  slug: asterwise-com-api-response-lal-kitab-remedies-response
- name: ApiResponse[list[TarotCardSchema]]
  property_count: 3
  slug: asterwise-com-api-response-list-tarot-card-schema
- name: ApiResponse[MyUsageResponse]
  property_count: 3
  slug: asterwise-com-api-response-my-usage-response
- name: ApiResponse[NatalCrystalResponse]
  property_count: 3
  slug: asterwise-com-api-response-natal-crystal-response
- name: ApiResponse[PanchangaResponse]
  property_count: 3
  slug: asterwise-com-api-response-panchanga-response
- name: ApiResponse[PlanetaryHoursResponse]
  property_count: 3
  slug: asterwise-com-api-response-planetary-hours-response
- name: ApiResponse[PrashnaResponse]
  property_count: 3
  slug: asterwise-com-api-response-prashna-response
- name: ApiResponse[RahuKaalResponse]
  property_count: 3
  slug: asterwise-com-api-response-rahu-kaal-response
- name: ApiResponse[ReferenceChartsResponse]
  property_count: 3
  slug: asterwise-com-api-response-reference-charts-response
- name: ApiResponse[SignificationsResponse]
  property_count: 3
  slug: asterwise-com-api-response-significations-response
- name: ApiResponse[SpreadResponse]
  property_count: 3
  slug: asterwise-com-api-response-spread-response
- name: ApiResponse[TarotCardSchema]
  property_count: 3
  slug: asterwise-com-api-response-tarot-card-schema
- name: ApiResponse[TimezoneResponse]
  property_count: 3
  slug: asterwise-com-api-response-timezone-response
- name: ApiResponse[Union[BiorhythmSingleDayResponse, BiorhythmRangeResponse]]
  property_count: 3
  slug: asterwise-com-api-response-union-biorhythm-single-day-response-biorhythm-range-response
- name: ApiResponse[VoidOfCourseResponse]
  property_count: 3
  slug: asterwise-com-api-response-void-of-course-response
- name: ApiResponse[WesternHoroscopeData]
  property_count: 3
  slug: asterwise-com-api-response-western-horoscope-data
- name: ApiResponse[CompatibilityResponse]
  property_count: 3
  slug: asterwise-com-app-api-response-api-response-compatibility-response-2
- name: BiorhythmRequest
  property_count: 3
  slug: asterwise-com-biorhythm-request
- name: ChartRequest
  property_count: 16
  slug: asterwise-com-chart-request
- name: CrystalRecommendRequest
  property_count: 4
  slug: asterwise-com-crystal-recommend-request
- name: KPBirthRequest
  property_count: 9
  slug: asterwise-com-kpbirth-request
- name: KPRulingPlanetsRequest
  property_count: 5
  slug: asterwise-com-kpruling-planets-request
- name: LalKitabRequest
  property_count: 9
  slug: asterwise-com-lal-kitab-request
- name: LuckyNumbersRequest
  property_count: 3
  slug: asterwise-com-lucky-numbers-request
- name: MobileNumberRequest
  property_count: 2
  slug: asterwise-com-mobile-number-request
- name: NatalCrystalRequest
  property_count: 9
  slug: asterwise-com-natal-crystal-request
- name: NumerologyRequest
  property_count: 3
  slug: asterwise-com-numerology-request
- name: PersonalCycleRequest
  property_count: 4
  slug: asterwise-com-personal-cycle-request
- name: PersonalYearPostRequest
  property_count: 3
  slug: asterwise-com-personal-year-post-request
- name: PrashnaRequest
  property_count: 7
  slug: asterwise-com-prashna-request
- name: SpreadRequest
  property_count: 2
  slug: asterwise-com-spread-request
- name: VedicDailyFactorsRequest
  property_count: 14
  slug: asterwise-com-vedic-daily-factors-request
- name: VedicEventsRequest
  property_count: 14
  slug: asterwise-com-vedic-events-request
- name: WesternDailyFactorsRequest
  property_count: 15
  slug: asterwise-com-western-daily-factors-request
- name: WesternEventsRequest
  property_count: 13
  slug: asterwise-com-western-events-request
- name: WesternTransitRequest
  property_count: 13
  slug: asterwise-com-western-transit-request
- name: YesNoRequest
  property_count: 2
  slug: asterwise-com-yes-no-request
jsonld:
- class_count: 120
  name: Asterwise Com Context
  property_count: 38
  slug: asterwise-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.asterwise.com requiring an API key.
  name: asterwise-com MCP Server
  slug: asterwise-com-mcp-yml
modified: '2026-10-30'
name: asterwise-com
nav: Providers
network: true
overview: 'asterwise-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Advanced API, Astro API, Astrology API, and 13 more. Tagged areas include Company, Astrology, Vedic, Numerology, and Tarot.


  The asterwise-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  asterwise-com''s developer surface includes changelog, authentication, getting-started guide, documentation, pricing, engineering blog, API reference, and 36 more developer resources.'
plans:
- name: asterwise-com Plans Pricing
  plan_count: 5
  slug: asterwise-com-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 8
  name: asterwise-com Rate Limits
  slug: asterwise-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: asterwise-com API Rules
  rule_count: 19
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 2
  slug: asterwise-com-rules
score:
  band: exemplar
  composite: 67.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.45
  coverage:
    artifact_dirs: 44
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.4
    developer_ergonomics: 64.4
    discoverability: 85.0
    operational_transparency: 76.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 67.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/asterwise-com/asterwise-com-2026-11-03T121225.png
security:
- kind: authentication
  name: asterwise-com Authentication
  slug: asterwise-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: asterwise-com Domain Security
  slug: asterwise-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: asterwise-com Vulnerability Disclosure
  slug: asterwise-com-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 7
skills:
- name: crystals
  slug: asterwise-com-crystals
  url: https://artifacts.apis.io/asterwise-com/skills/asterwise-com-crystals.md
- name: dream-symbols
  slug: asterwise-com-dream-symbols
  url: https://artifacts.apis.io/asterwise-com/skills/asterwise-com-dream-symbols.md
- name: horoscopes
  slug: asterwise-com-horoscopes
  url: https://artifacts.apis.io/asterwise-com/skills/asterwise-com-horoscopes.md
- name: numerology
  slug: asterwise-com-numerology
  url: https://artifacts.apis.io/asterwise-com/skills/asterwise-com-numerology.md
- name: tarot
  slug: asterwise-com-tarot
  url: https://artifacts.apis.io/asterwise-com/skills/asterwise-com-tarot.md
- name: vedic-astrology
  slug: asterwise-com-vedic-astrology
  url: https://artifacts.apis.io/asterwise-com/skills/asterwise-com-vedic-astrology.md
- name: western-astrology
  slug: asterwise-com-western-astrology
  url: https://artifacts.apis.io/asterwise-com/skills/asterwise-com-western-astrology.md
slug: asterwise-com
tags:
- Company
- Astrology
- Vedic
- Numerology
- Tarot
website: https://asterwise.com/
---
