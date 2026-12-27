---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.baseoperationsenterprise.com/
  baseurl_source: declared
  description: The Analytics API from Base Operations — 2 operation(s) for analytics.
  name: Base Operations Analytics API
  phrasing_intents:
  - id: PublicAnalyticsController_getForecast_v1
    intent: Forecast threats in a location
    question: How many threats is a location forecast to see over the next year?
  - id: PublicAnalyticsController_getRadiusForecast_v1
    intent: Forecast threat trends around a coordinate
    question: How is the threat level trending around a specific coordinate over the coming months?
  phrasing_ops: 2
  slug: base-operations-analytics-api
- baseURL: https://api.baseoperationsenterprise.com/
  baseurl_source: declared
  description: The Base Score API from Base Operations — 9 operation(s) for base score.
  name: Base Operations Base Score API
  phrasing_intents:
  - id: PublicBaseScoreController_getThreatScoreLocation_v1
    intent: Get the BaseScore for a city
    question: What is the BaseScore for a city by its location id?
  - id: PublicBaseScoreController_getThreatScoreRadius_v1
    intent: Get the BaseScore for a radius around a point
    question: What is the BaseScore within a radius of a latitude and longitude?
  - id: PublicBaseScoreController_getThreatScoreHexes_v1
    intent: Get the BaseScore for a hex
    question: What is the BaseScore for a hex by its id?
  - id: PublicBaseScoreController_getSavedLocationsRadiusThreatScore_v1
    intent: Get the BaseScore for a saved location's radius
    question: What is the BaseScore within a radius of a saved location?
  - id: PublicBaseScoreController_getSavedLocationsLocationThreatScore_v1
    intent: Get the city BaseScore for a saved location
    question: What is the overall city-level BaseScore for one of my saved locations?
  - id: PublicBaseScoreController_getSavedLocationsRadiusCategories_v1
    intent: Get a saved location's BaseScore category breakdown
    question: How is the BaseScore distributed by category within a saved location's radius?
  - id: PublicBaseScoreController_getScoreCategoriesByLocation_v1
    intent: Get BaseScore category breakdown for a city
    question: How is the BaseScore distributed by category for a city?
  - id: PublicBaseScoreController_getScoreCategoriesByRadius_v1
    intent: Get BaseScore category breakdown for a radius
    question: How is the BaseScore distributed by category within a radius of a point?
  phrasing_ops: 9
  slug: base-operations-base-score-api
- baseURL: https://api.baseoperationsenterprise.com/
  baseurl_source: declared
  description: The Change Detection API from Base Operations — 13 operation(s) for change detection.
  name: Base Operations Change Detection API
  phrasing_intents:
  - id: PublicChangeController_getLocationPriorYear_v1
    intent: Compare a location's events year-over-year
    question: How has event volume changed in a city compared with the same period last year?
  - id: PublicChangeController_getRadiusPriorYear_v1
    intent: Compare events within a radius year over year
    question: How has crime changed within a radius of a point compared with last year?
  - id: PublicChangeController_getPriorYear_v1
    intent: Compare a saved location's events year over year
    question: How has a saved location changed compared with the same period last year?
  - id: PublicChangeController_getLocationPriorPeriod_v1
    intent: Compare a location's events period over period
    question: How has event volume changed in a city compared with the previous period?
  - id: PublicChangeController_getRadiusPriorPeriod_v1
    intent: Compare events within a radius period over period
    question: How has crime changed within a radius of a point compared with the previous period?
  - id: PublicChangeController_getPriorPeriod_v1
    intent: Compare events in a saved location by period
    question: Did crime volume go up or down this month compared with last month in a saved location?
  - id: PublicChangeController_getLocationThreatCategoryContribution_v1
    intent: Break down a location's change by category
    question: Which threat categories drive the change in a city?
  - id: PublicChangeController_getRadiusThreatCategoryContribution_v1
    intent: Break down events within a radius by category
    question: Which threat categories drive the change within a radius of a point?
  phrasing_ops: 13
  slug: base-operations-change-detection-api
- baseURL: https://api.baseoperationsenterprise.com/
  baseurl_source: declared
  description: The Key Takeaways API from Base Operations — 4 operation(s) for key takeaways.
  name: Base Operations Key Takeaways API
  phrasing_intents:
  - id: PublicKeyTakeawaysController_getKeyTakeawaysEventSummary_v1
    intent: Summarize events at a location
    question: What is the high-level summary of events at one location?
  - id: PublicKeyTakeawaysController_getKeyTakeawaysRadiusEventSummary_v1
    intent: Summarize events in a radius
    question: What high-level events are happening within a given radius?
  - id: PublicKeyTakeawaysController_getKeyTakeawaysEventChange_v1
    intent: Compare events at a location over time
    question: How have events at a location changed over a period?
  - id: PublicKeyTakeawaysController_getKeyTakeawaysRadiusEventChange_v1
    intent: Compare event change in a radius
    question: How have events changed in a radius over a date range?
  phrasing_ops: 4
  slug: base-operations-key-takeaways-api
- baseURL: https://api.baseoperationsenterprise.com/
  baseurl_source: declared
  description: The Public Charts API from Base Operations — 4 operation(s) for public charts.
  name: Base Operations Public Charts API
  phrasing_intents:
  - id: PublicChartsController_getAverageDayOfWeek_v1
    intent: Get average daily foot traffic by day of week
    question: Which days of the week see the most foot traffic at a location?
  - id: PublicChartsController_getAverageTimeOfDay_v1
    intent: Get average hourly foot traffic
    question: What time of day is busiest for foot traffic?
  - id: PublicChartsController_getAverageMonthly_v1
    intent: Get average monthly foot traffic
    question: How has foot traffic changed month by month?
  - id: PublicChartsController_getEventBreakdown_v1
    intent: Break down foot traffic by category and time of day
    question: Which categories drive foot traffic at different times of day?
  phrasing_ops: 4
  slug: base-operations-public-charts-api
- baseURL: https://api.baseoperationsenterprise.com/
  baseurl_source: declared
  description: The Radius Charts API from Base Operations — 9 operation(s) for radius charts.
  name: Base Operations Radius Charts API
  phrasing_intents:
  - id: PublicRadiusChartsController_getRadiusMonthlyTimeSeries_v1
    intent: Count threats per month within a radius
    question: How many threats happened each month within a radius of a location?
  - id: PublicRadiusChartsController_getRadiusRollingAverageTimeSeries_v1
    intent: Get a 30-day rolling average of threats
    question: What is the 30-day rolling average of threats within a radius?
  - id: PublicRadiusChartsController_getRadiusMonthlyHistorical_v1
    intent: Compare this month's threats to past years
    question: How does this month's threat count compare to the same month in previous years?
  - id: PublicRadiusChartsController_getEventBreakdown_v1
    intent: Break down threats by category and time of day
    question: Which threat categories happen most at certain times of day?
  - id: PublicRadiusChartsController_getThreatCategoryTrend_v1
    intent: Trend threat categories over time
    question: Which threat categories are trending up or down over time?
  - id: PublicRadiusChartsController_getSourceCategoryTrend_v1
    intent: Trend source categories over time
    question: Which threat sources are trending up or down over time?
  - id: PublicRadiusChartsController_getRadiusHistoricalMonthly_v1
    intent: Compare monthly averages within a radius
    question: How has activity changed from this month compared with previous years within a radius?
  - id: PublicRadiusChartsController_getRadiusAverageDayOfWeek_v1
    intent: Average threats by day of the week
    question: Which day of the week has the highest average threat count?
  phrasing_ops: 9
  slug: base-operations-radius-charts-api
- baseURL: https://api.baseoperationsenterprise.com/
  baseurl_source: declared
  description: The Saved Location Charts API from Base Operations — 10 operation(s) for saved location charts.
  name: Base Operations Saved Location Charts API
  phrasing_intents:
  - id: PublicSavedLocationChartsController_getMonthlyTimeSeries_v1
    intent: Get a saved location's monthly threat trend
    question: How has the number of threats changed month by month at a saved location?
  - id: PublicSavedLocationChartsController_getRollingAverageTimeSeries_v1
    intent: Get a saved location's 30-day rolling average
    question: What is the 30-day rolling average of threats at a saved location?
  - id: PublicSavedLocationChartsController_getMonthlyHistorical_v1
    intent: Compare a saved location's monthly trend to past years
    question: How does a saved location's threat trend compare to the same months in previous years?
  - id: PublicSavedLocationChartsController_getAverageDayOfWeek_v1
    intent: Get a saved location's average threat by day of week
    question: On which day of the week does a saved location see the most threats?
  - id: PublicSavedLocationChartsController_getAverageTimeOfDay_v1
    intent: Get a saved location's average threat by time of day
    question: What time of day does a saved location see the most threats?
  - id: PublicSavedLocationChartsController_getSeverityScoreTrend_v1
    intent: Get a saved location's district severity score trend
    question: How has the relative severity of a saved location's district changed over time?
  - id: PublicSavedLocationChartsController_getThreatQuintiles_v1
    intent: Get a saved location's threat quintile by category
    question: In which threat quintile is a saved location's district for each threat category?
  - id: PublicSavedLocationChartsController_getThreatCategoryTrend_v1
    intent: Get a saved location's threat category trend
    question: Which threat categories are most common at a saved location over time?
  phrasing_ops: 10
  slug: base-operations-saved-location-charts-api
- baseURL: https://api.baseoperationsenterprise.com/
  baseurl_source: declared
  description: The Saved Location Radius Charts API from Base Operations — 6 operation(s) for saved location radius charts.
  name: Base Operations Saved Location Radius Charts API
  phrasing_intents:
  - id: PublicSavedLocationRadiusChartsController_getRadiusMonthlyTimeSeries_v1
    intent: Chart threats per month within a radius
    question: How many threats happened each month within a radius of a saved location?
  - id: PublicSavedLocationRadiusChartsController_getRadiusRollingAverageTimeSeries_v1
    intent: Chart a 30-day rolling average within a radius
    question: What is the 30-day rolling average of threats within a radius of a saved location?
  - id: PublicSavedLocationRadiusChartsController_getRadiusMonthlyHistorical_v1
    intent: Compare a saved location's threat trend to past years
    question: How does a saved location's threat trend compare to the same months in past years?
  - id: PublicSavedLocationRadiusChartsController_getEventBreakdown_v1
    intent: Break down threat events by category and time of day
    question: Which threat categories and times of day occur most within a radius of a saved location?
  - id: PublicSavedLocationRadiusChartsController_getThreatCategoryTrend_v1
    intent: Chart threat category counts over time
    question: Which threat categories are trending up or down over time within a radius?
  - id: PublicSavedLocationRadiusChartsController_getSourceCategoryTrend_v1
    intent: Chart source category counts over time
    question: Which source categories are trending over time within a radius?
  phrasing_ops: 6
  slug: base-operations-saved-location-radius-charts-api
- baseURL: https://api.baseoperationsenterprise.com/
  baseurl_source: declared
  description: The Saved Locations API from Base Operations — 4 operation(s) for saved locations.
  name: Base Operations Saved Locations API
  phrasing_intents:
  - id: PublicSavedLocationsController_create_v1
    intent: Create a saved location
    question: How do I save a new location with a name and coordinates?
  - id: PublicSavedLocationsController_findAll_v1
    intent: List saved locations
    question: Which saved locations have I stored?
  - id: PublicSavedLocationsController_getSavedLocationTags_v1
    intent: List saved location tags
    question: What tags have I used on my saved locations?
  - id: PublicSavedLocationsController_getSavedLocationReport_v1
    intent: Report on saved locations
    question: How many saved locations are within a radius of a point?
  - id: PublicSavedLocationsController_findOne_v1
    intent: Get a saved location
    question: What are the coordinates and address of one saved location?
  - id: PublicSavedLocationsController_update_v1
    intent: Update a saved location
    question: How do I change the name and coordinates of a saved location?
  - id: PublicSavedLocationsController_remove_v1
    intent: Delete a saved location
    question: How do I remove a saved location?
  phrasing_ops: 7
  slug: base-operations-saved-locations-api
- baseURL: https://api.baseoperationsenterprise.com/
  baseurl_source: declared
  description: The Source Categories API from Base Operations — 2 operation(s) for source categories.
  name: Base Operations Source Categories API
  phrasing_intents:
  - id: PublicSourceCategoriesController_findAll_v1
    intent: List public source categories
    question: Which source categories can my app use for payments?
  - id: PublicSourceCategoriesController_findOne_v1
    intent: Get a public source category
    question: How do I look up one source category by ID?
  phrasing_ops: 2
  slug: base-operations-source-categories-api
- baseURL: https://api.baseoperationsenterprise.com/
  baseurl_source: declared
  description: The Threat Categories API from Base Operations — 2 operation(s) for threat categories.
  name: Base Operations Threat Categories API
  phrasing_intents:
  - id: PublicThreatCategoriesController_getCategories_v1
    intent: List threat categories
    question: What threat categories are available for filtering threat data?
  - id: PublicThreatCategoriesController_findOne_v1
    intent: Look up one threat category
    question: What does a specific threat category ID mean?
  phrasing_ops: 2
  slug: base-operations-threat-categories-api
- baseURL: https://api.baseoperationsenterprise.com/
  baseurl_source: declared
  description: The Threats API from Base Operations — 6 operation(s) for threats.
  name: Base Operations Threats API
  phrasing_intents:
  - id: PublicThreatsController_getThreats_v1
    intent: List threats in a location
    question: What crime and unrest threats are reported in a city or neighborhood?
  - id: PublicThreatsController_getThreatSummary_v1
    intent: Summarize threats per category
    question: How many threats fall into each category in a location?
  - id: PublicThreatsController_getRadiusThreats_v1
    intent: List threats within a radius of a point
    question: What threats are reported within a radius of a latitude and longitude?
  - id: PublicThreatsController_getRadiusThreatSummary_v1
    intent: Count threats per category within a radius
    question: How many threats per category are there within a radius of a point?
  - id: PublicThreatsController_getSavedLocationThreatSummary_v1
    intent: Summarize threats for a saved location
    question: How many threats per category are in a saved location?
  - id: PublicThreatsController_getSaveLocationRadiusThreatSummary_v1
    intent: Count threats near a saved location within a radius
    question: How many threats exist within a radius of a saved location?
  phrasing_ops: 6
  slug: base-operations-threats-api
artifact_total: 33
collections:
- collection_type: open
  name: Customer API - Base Operations Analytics API
  slug: open-base-operations-analytics-api
- collection_type: open
  name: Customer API - Base Operations Analytics Base Score API
  slug: open-base-operations-base-score-api
- collection_type: open
  name: Customer API - Base Operations Analytics Change Detection API
  slug: open-base-operations-change-detection-api
- collection_type: open
  name: Customer API - Base Operations Analytics Key Takeaways API
  slug: open-base-operations-key-takeaways-api
- collection_type: open
  name: Customer API - Base Operations Analytics Public Charts API
  slug: open-base-operations-public-charts-api
- collection_type: open
  name: Customer API - Base Operations Analytics Radius Charts API
  slug: open-base-operations-radius-charts-api
- collection_type: open
  name: Customer API - Base Operations Analytics Saved Location Charts API
  slug: open-base-operations-saved-location-charts-api
- collection_type: open
  name: Customer API - Base Operations Analytics Saved Location Radius Charts API
  slug: open-base-operations-saved-location-radius-charts-api
- collection_type: open
  name: Customer API - Base Operations Analytics Saved Locations API
  slug: open-base-operations-saved-locations-api
- collection_type: open
  name: Customer API - Base Operations Analytics Source Categories API
  slug: open-base-operations-source-categories-api
- collection_type: open
  name: Customer API - Base Operations Analytics Threat Categories API
  slug: open-base-operations-threat-categories-api
- collection_type: open
  name: Customer API - Base Operations Analytics Threats API
  slug: open-base-operations-threats-api
common:
- group: commercial
  href: https://artifacts.apis.io/base-operations/plans/base-operations-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/base-operations-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/base-operations/capabilities/base-operations-capability-edges.yml
  title: Base Operations Business Capability Map
  type: CapabilityMap
  url: capabilities/base-operations-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.baseoperations.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.baseoperationsenterprise.com/public
- group: docs
  title: ''
  type: Documentation
  url: https://api.baseoperationsenterprise.com/public
- group: docs
  title: ''
  type: APIReference
  url: https://api.baseoperationsenterprise.com/public
- group: commercial
  title: ''
  type: Pricing
  url: https://www.baseoperations.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.baseoperations.com/demo
- group: start
  title: ''
  type: Login
  url: https://www.baseoperationsenterprise.com/
- group: operate
  title: ''
  type: Support
  url: mailto:support@baseoperations.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.baseoperations.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.baseoperations.com/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.drata.com/trust/2945944b-fdb8-4878-b807-03eea4229b8d
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/baseoperations
- group: company
  title: ''
  type: Blog
  url: https://www.baseoperations.com/resources
- group: auth
  href: https://artifacts.apis.io/base-operations/authentication/base-operations-authentication.yml
  title: ''
  type: Authentication
  url: authentication/base-operations-authentication.yml
- group: design
  href: https://artifacts.apis.io/base-operations/errors/base-operations-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/base-operations-problem-types.yml
- group: design
  href: https://artifacts.apis.io/base-operations/conventions/base-operations-conventions.yml
  title: ''
  type: Conventions
  url: conventions/base-operations-conventions.yml
- group: design
  href: https://artifacts.apis.io/base-operations/lifecycle/base-operations-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/base-operations-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/base-operations/data-model/base-operations-data-model.yml
  title: ''
  type: DataModel
  url: data-model/base-operations-data-model.yml
- group: design
  href: https://artifacts.apis.io/base-operations/conformance/base-operations-conformance.yml
  title: ''
  type: Conformance
  url: conformance/base-operations-conformance.yml
- group: other
  href: https://artifacts.apis.io/base-operations/overlays/base-operations-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/base-operations-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/base-operations/mcp/base-operations-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/base-operations-mcp.yml
- group: agent
  href: https://artifacts.apis.io/base-operations/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/base-operations/security/base-operations-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/base-operations-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/base-operations/llms/base-operations-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/base-operations-llms.txt
- group: commercial
  href: https://artifacts.apis.io/base-operations/terms/base-operations-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/base-operations-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/base-operations/privacy/base-operations-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/base-operations-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/base-operations/eligibility/base-operations-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/base-operations-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/base-operations/ai-preferences/base-operations-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/base-operations-ai-preferences.yml
created: '2026-07-17'
description: Base Operations provides street-level threat intelligence for corporate, government, and law-enforcement security teams. Its platform validates crime, violence, unrest, and sUAS-incursion data from 25,000+ OSINT sources across 5,000+ global cities (99% of the US) and distills it into BaseScore, a transparent 0-100 risk metric comparable at country, city, district, and sub-mile (0.1 mile) granularity. The Customer API exposes BaseScore ratings, threat summaries, time-series trends, forecasting, change analysis, and saved locations over a REST interface authenticated with an X-API-KEY header, returning JSON so teams can integrate standardized risk scores directly into their own risk models, travel-security, event-security, and site-selection workflows.
finops:
- has_sources: true
  method: derived
  name: Base Operations Finops
  primary_unit: ''
  service_category: ''
  slug: base-operations-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/base-operations.png
layout: provider
modified: '2026-07-18'
name: Base Operations
nav: Providers
network: true
overview: 'Base Operations publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Analytics API, Base Score API, Change Detection API, and 9 more. Tagged areas include Company, Threat Intelligence, Security, Risk Management, and Physical Security.


  The Base Operations catalog on APIs.io includes 1 Spectral governance ruleset.


  Base Operations'' developer surface includes documentation, API reference, pricing, signup flow, support, engineering blog, authentication, and 23 more developer resources.'
plans:
- name: Base Operations Plans Pricing
  plan_count: 3
  slug: base-operations-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Base Operations API Rules
  rule_count: 53
  severity_counts:
    error: 45
    hint: 0
    info: 3
    warn: 5
  slug: base-operations-rules
score:
  band: developing
  composite: 50.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.2
  coverage:
    artifact_dirs: 31
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 56.1
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 50.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/base-operations/base-operations-2026-07-25T202413.png
security:
- kind: authentication
  name: Base Operations Authentication
  slug: base-operations-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Base Operations Domain Security
  slug: base-operations-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Base Operations Trust Center
  slug: base-operations-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: Forecast and trend a location's threats
  slug: base-operations-forecast-and-trends
  url: https://artifacts.apis.io/base-operations/skills/base-operations-forecast-and-trends.md
- name: Monitor a portfolio of saved locations
  slug: base-operations-monitor-portfolio
  url: https://artifacts.apis.io/base-operations/skills/base-operations-monitor-portfolio.md
- name: Score a location's street-level risk
  slug: base-operations-score-a-location
  url: https://artifacts.apis.io/base-operations/skills/base-operations-score-a-location.md
slug: base-operations
tags:
- Company
- Threat Intelligence
- Security
- Risk Management
- Physical Security
- Crime
- Geospatial
- Public Safety
- Risk Scoring
website: https://www.baseoperations.com/
---
