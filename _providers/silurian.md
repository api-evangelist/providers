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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Silurian AI Agentic Access
  operation_count: 15
  slug: silurian-agentic-access
  summary_line: 15 operations · 1 acting
api_count: 2
apis:
- baseURL: https://earth.weather.silurian.ai/api/v1
  baseurl_source: declared
  description: The cyclones API from Silurian AI, for cyclones.
  name: Silurian AI Cyclones API
  slug: silurian-cyclones-api
- baseURL: https://earth.weather.silurian.ai/api/v1
  baseurl_source: declared
  description: The Forecast API from Silurian AI, for forecast.
  name: Silurian AI Forecast API
  slug: silurian-forecast-api
- baseURL: https://earth.weather.silurian.ai/api/v1
  baseurl_source: declared
  description: The Health API from Silurian AI, for health.
  name: Silurian AI Health API
  slug: silurian-health-api
- baseURL: https://earth.weather.silurian.ai/api/v1
  baseurl_source: declared
  description: The Past API from Silurian AI, for past.
  name: Silurian AI Past API
  slug: silurian-past-api
- baseURL: https://earth.weather.silurian.ai/api/v1
  baseurl_source: declared
  description: The Portfolios API from Silurian AI, for portfolios.
  name: Silurian AI Portfolios API
  slug: silurian-portfolios-api
- baseURL: https://earth.weather.silurian.ai/api/v1
  baseurl_source: declared
  description: The Silurian API² API from Silurian AI, for silurian api².
  name: Silurian AI Silurian API² API
  slug: silurian-silurian-api-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/silurian/agentic-access/silurian-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/silurian-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/silurian/rules/silurian-rules.yml
  title: ''
  type: Spectral
  url: rules/silurian-rules.yml
- group: design
  href: https://artifacts.apis.io/silurian/json-ld/silurian-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/silurian-context.jsonld
- group: design
  href: https://artifacts.apis.io/silurian/vocabulary/silurian-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/silurian-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/silurian/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/silurian/data-model/silurian-data-model.yml
  title: ''
  type: DataModel
  url: data-model/silurian-data-model.yml
- group: design
  href: https://artifacts.apis.io/silurian/conventions/silurian-conventions.yml
  title: ''
  type: Conventions
  url: conventions/silurian-conventions.yml
- group: design
  href: https://artifacts.apis.io/silurian/lifecycle/silurian-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/silurian-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/silurian/errors/silurian-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/silurian-problem-types.yml
- group: design
  href: https://artifacts.apis.io/silurian/conformance/silurian-conformance.yml
  title: ''
  type: Conformance
  url: conformance/silurian-conformance.yml
- group: auth
  href: https://artifacts.apis.io/silurian/well-known/silurian-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/silurian-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/silurian/well-known/silurian-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/silurian-well-known.yml
- group: other
  href: https://artifacts.apis.io/silurian/hosts/silurian-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/silurian-hosts.yml
- group: other
  href: https://artifacts.apis.io/silurian/vendors/silurian-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/silurian-vendors.yml
- group: build
  href: https://artifacts.apis.io/silurian/packages/silurian-packages.yml
  title: ''
  type: SDKs
  url: packages/silurian-packages.yml
- group: build
  href: https://artifacts.apis.io/silurian/packages/silurian-packages.yml
  title: ''
  type: Packages
  url: packages/silurian-packages.yml
- group: auth
  href: https://artifacts.apis.io/silurian/authentication/silurian-authentication.yml
  title: ''
  type: Authentication
  url: authentication/silurian-authentication.yml
- group: auth
  href: https://artifacts.apis.io/silurian/security/silurian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/silurian-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://silurian.ai/
- group: company
  title: ''
  type: Blog
  url: https://silurian.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://silurian.ai/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/silurian-ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.silurian.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://earth.weather.silurian.ai/api/v1/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://earth.weather.silurian.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.silurian.ai/get-started/welcome
- group: start
  title: ''
  type: SignUp
  url: https://auth.silurian.ai/
- group: operate
  title: ''
  type: Contact
  url: https://silurian.ai/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/silurianai/
- group: other
  title: ''
  type: X
  url: https://x.com/SilurianAI
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://silurian.ai/legal/privacy-policy
created: '2026-12-23'
description: Silurian AI is a Y Combinator-backed (S24) Earth-system AI company, founded by the team behind Microsoft's Aurora foundation model, that builds GFT (Generative Forecasting Transformer), a foundation model for weather. Its earth.weather Weather Intelligence API serves hourly and daily point forecasts (current and past runs), portfolio-level forecasts, observations and scorecards for customer asset locations, and tropical cyclone forecast tracks and cones, authenticated with an X-API-KEY header and wrapped by official Python and TypeScript SDKs. It also builds tailored foundation models on customer asset and infrastructure data for energy and government.
image: https://silurian.ai/images/favicon-64.png
json_schemas:
- name: CycloneForecastResponse
  property_count: 8
  slug: silurian-cyclone-forecast-response
- name: DailyWeatherResponse
  property_count: 8
  slug: silurian-daily-weather-response
- name: HourlyWeatherResponse
  property_count: 8
  slug: silurian-hourly-weather-response
- name: Scorecard
  property_count: 11
  slug: silurian-scorecard-model
- name: TimeSeriesFeatureCollection
  property_count: 3
  slug: silurian-time-series-feature-collection-model
- name: VectorMetric
  property_count: 12
  slug: silurian-vector-metric
jsonld:
- class_count: 38
  name: Silurian Context
  property_count: 113
  slug: silurian-context
layout: provider
modified: '2026-12-23'
name: Silurian AI
nav: Providers
network: true
overview: 'Silurian AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Cyclones API, Forecast API, Health API, and 3 more. Tagged areas include Company, Weather, Forecasting, Artificial Intelligence, and Foundation Models.


  The Silurian AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Silurian AI''s developer surface includes authentication, engineering blog, documentation, API reference, getting-started guide, signup flow, and 25 more developer resources.'
plans:
- name: Silurian AI Plans Pricing
  plan_count: 0
  slug: silurian-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Silurian AI Rate Limits
  slug: silurian-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Silurian AI API Rules
  rule_count: 57
  severity_counts:
    error: 45
    hint: 0
    info: 6
    warn: 6
  slug: silurian-rules
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.92
      facet: regulatory
      mean: 13.2
      score: 19.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.71
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 73.5
    developer_ergonomics: 59.9
    discoverability: 78.3
    operational_transparency: 14.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Silurian AI Authentication
  slug: silurian-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Silurian AI Domain Security
  slug: silurian-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: silurian-get-portfolio-data
  slug: silurian-get-portfolio-data
  url: https://artifacts.apis.io/silurian/skills/silurian-get-portfolio-data.md
- name: silurian-point-weather-forecast
  slug: silurian-point-weather-forecast
  url: https://artifacts.apis.io/silurian/skills/silurian-point-weather-forecast.md
- name: silurian-track-tropical-cyclones
  slug: silurian-track-tropical-cyclones
  url: https://artifacts.apis.io/silurian/skills/silurian-track-tropical-cyclones.md
slug: silurian
tags:
- Company
- Weather
- Forecasting
- Artificial Intelligence
- Foundation Models
- Climate
- Energy
- Tropical Cyclones
website: https://silurian.ai/
---
