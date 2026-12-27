---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 46
  human_in_the_loop: 4
  name: ClimateAI Agentic Access
  operation_count: 89
  slug: climateai-agentic-access
  summary_line: 89 operations · 46 acting · 4 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api-prod.climate.ai
  baseurl_source: declared
  description: ClimateAI authentication and routing gateway for platform services. Covers accounts, account configuration, users, roles, permissions, device API keys, products, platform labels, reports, transactiona
  name: ClimateAI Platform API
  slug: platform
- baseURL: https://api-prod.climate.ai/weather
  baseurl_source: declared
  description: account related operations
  name: ClimateAI Account API
  slug: climateai-account-api
- baseURL: https://api-prod.climate.ai/weather
  baseurl_source: declared
  description: account config related operations
  name: ClimateAI Account Config API
  slug: climateai-account-config-api
- baseURL: https://api-prod.climate.ai/weather
  baseurl_source: declared
  description: authentication related operations
  name: ClimateAI Auth API
  slug: climateai-auth-api
- baseURL: https://api-prod.climate.ai/weather
  baseurl_source: declared
  description: Modern endpoints (recommended). Faster grid-index lookups, blended multi-model forecasts, explicit downscaling control, and a compact, date-keyed response shape. All paths start with `/v2/`.
  name: ClimateAI Current (v2) API
  slug: climateai-current-v2-api
- baseURL: https://api-prod.climate.ai/weather
  baseurl_source: declared
  description: device api key related operations
  name: ClimateAI Device API
  slug: climateai-device-api
- baseURL: https://api-prod.climate.ai/weather
  baseurl_source: declared
  description: email sending operations
  name: ClimateAI Email API
  slug: climateai-email-api
- baseURL: https://api-prod.climate.ai/weather
  baseurl_source: declared
  description: Original endpoints. Stable and supported, but superseded by the Current (v2) endpoints where noted. Default response shape is the `{ meta, data }` envelope, where each `data` entry nests its per-varia
  name: ClimateAI Legacy (v1) API
  slug: climateai-legacy-v1-api
- baseURL: https://api-prod.climate.ai/weather
  baseurl_source: declared
  description: permission related operations
  name: ClimateAI Permission API
  slug: climateai-permission-api
- baseURL: https://api-prod.climate.ai/weather
  baseurl_source: declared
  description: platform label related operations
  name: ClimateAI Platform API
  slug: climateai-platform-api
- baseURL: https://api-prod.climate.ai/weather
  baseurl_source: declared
  description: product listing
  name: ClimateAI Product API
  slug: climateai-product-api
- baseURL: https://api-prod.climate.ai/weather
  baseurl_source: declared
  description: report related operations
  name: ClimateAI Report API
  slug: climateai-report-api
- baseURL: https://api-prod.climate.ai/weather
  baseurl_source: declared
  description: user role related operations
  name: ClimateAI Role API
  slug: climateai-role-api
- baseURL: https://api-prod.climate.ai/weather
  baseurl_source: declared
  description: routing and proxy operations
  name: ClimateAI Routing API
  slug: climateai-routing-api
- baseURL: https://api-prod.climate.ai/weather
  baseurl_source: declared
  description: user related operations
  name: ClimateAI User API
  slug: climateai-user-api
artifact_total: 36
collections:
- collection_type: open
  name: ClimateAI Platform Account API
  slug: open-climateai-account-api
- collection_type: open
  name: ClimateAI Platform Account Config API
  slug: open-climateai-account-config-api
- collection_type: open
  name: ClimateAI Platform Auth API
  slug: open-climateai-auth-api
- collection_type: open
  name: ClimateAI Weather Current (v2) Current (v2) API
  slug: open-climateai-current-v2-api
- collection_type: open
  name: ClimateAI Platform Device API
  slug: open-climateai-device-api
- collection_type: open
  name: ClimateAI Platform Email API
  slug: open-climateai-email-api
- collection_type: open
  name: ClimateAI Weather Legacy (v1) Legacy (v1) API
  slug: open-climateai-legacy-v1-api
- collection_type: open
  name: ClimateAI Platform Permission API
  slug: open-climateai-permission-api
- collection_type: open
  name: ClimateAI Platform API
  slug: open-climateai-platform-api
- collection_type: open
  name: ClimateAI Platform Product API
  slug: open-climateai-product-api
- collection_type: open
  name: ClimateAI Platform Report API
  slug: open-climateai-report-api
- collection_type: open
  name: ClimateAI Platform Role API
  slug: open-climateai-role-api
- collection_type: open
  name: ClimateAI Platform Routing API
  slug: open-climateai-routing-api
- collection_type: open
  name: ClimateAI Platform User API
  slug: open-climateai-user-api
common:
- group: other
  href: https://artifacts.apis.io/climateai/capabilities/climateai-capability-edges.yml
  title: ClimateAI Business Capability Map
  type: CapabilityMap
  url: capabilities/climateai-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://climate.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.climate.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.climate.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.climate.ai/climateai-weather-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.climate.ai/guide/getting-started
- group: company
  title: ''
  type: Blog
  url: https://climate.ai/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://climate.ai/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ClimateAI
- group: operate
  title: ''
  type: Support
  url: mailto:customersuccess@climate.ai
- group: start
  title: ''
  type: SignUp
  url: https://climate.ai/get-started/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://climate.ai/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://climate.ai/privacy-policy/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.climate.ai/guide/migration
- group: agent
  href: https://artifacts.apis.io/climateai/llms/climateai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/climateai-llms.txt
- group: auth
  href: https://artifacts.apis.io/climateai/authentication/climateai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/climateai-authentication.yml
- group: design
  href: https://artifacts.apis.io/climateai/conventions/climateai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/climateai-conventions.yml
- group: design
  href: https://artifacts.apis.io/climateai/errors/climateai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/climateai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/climateai/lifecycle/climateai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/climateai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/climateai/conformance/climateai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/climateai-conformance.yml
- group: design
  href: https://artifacts.apis.io/climateai/data-model/climateai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/climateai-data-model.yml
- group: design
  href: https://artifacts.apis.io/climateai/vocabulary/climateai-weather-variables.yml
  title: ''
  type: Vocabulary
  url: vocabulary/climateai-weather-variables.yml
- group: agent
  href: https://artifacts.apis.io/climateai/mcp/climateai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/climateai-mcp.yml
- group: build
  href: https://artifacts.apis.io/climateai/mcp/climateai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/climateai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/climateai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/climateai/agentic-access/climateai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/climateai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/climateai/security/climateai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/climateai-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/climateai/deprecation/climateai-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/climateai-deprecation-policy.yml
created: '2026-08-02'
description: ClimateAi (climate.ai) is a climate-intelligence company that turns global weather, climate and extreme-event modeling into decision-grade forecasts for agriculture, food and beverage, manufacturing, energy, finance, retail and federal/defense customers. Its ClimateLens products cover risk screening, monitoring and adaptation, and its developer surface is the LensConnect API — a REST weather and climate data API addressed by latitude and longitude that returns 30+ years of history (1995-present, ERA5-backed), a fixed 30-year climatology baseline, and AI-stitched probabilistic forecasts running from short-term through seasonal (~6 months) in a single continuous timeline, at ~25 km resolution with optional 1 km downscaling for select variables. A separate ClimateAI Platform gateway handles accounts, users, roles, permissions, device API keys and product routing.
image: https://climate.ai/wp-content/uploads/2022/09/Logo_orange_dark.png
layout: provider
modified: '2026-08-04'
name: ClimateAI
nav: Providers
network: true
overview: 'ClimateAI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Platform API, Account API, Account Config API, and 12 more. Tagged areas include Company, Weather, Climate, Climate Intelligence, and Forecasting.


  The ClimateAI catalog on APIs.io includes 1 Spectral governance ruleset.


  ClimateAI''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, authentication, and 21 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: ClimateAI API Rules
  rule_count: 48
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 4
  slug: climateai-rules
score:
  band: developing
  composite: 44.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 15.1
      score: 21.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.92
  coverage:
    artifact_dirs: 29
    catalog_earned: 46.5
    catalog_earned_first_party: 5.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 33.3
    contract_quality: 56.3
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 16.7
  previous_composite: 44.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/climateai/climateai-2026-08-07T163452.png
security:
- kind: authentication
  name: ClimateAI Authentication
  slug: climateai-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: ClimateAI Domain Security
  slug: climateai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Forecast weather and climate risk for a location
  slug: climateai-forecast-a-location
  url: https://artifacts.apis.io/climateai/skills/climateai-forecast-a-location.md
- name: Pull weather history and judge whether conditions are anomalous
  slug: climateai-history-and-anomaly
  url: https://artifacts.apis.io/climateai/skills/climateai-history-and-anomaly.md
- name: Get probabilistic tercile forecasts (legacy v1 only)
  slug: climateai-legacy-tercile-forecast
  url: https://artifacts.apis.io/climateai/skills/climateai-legacy-tercile-forecast.md
slug: climateai
tags:
- Company
- Weather
- Climate
- Climate Intelligence
- Forecasting
- Agriculture
- Data
- Supply Chain
- Risk Management
- Sustainability
website: https://climate.ai/
---
