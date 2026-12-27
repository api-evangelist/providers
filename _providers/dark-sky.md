---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  - '{''url'': ''https://darksky.net'', ''status'': 301, ''note'': ''declared website redirects to https://support.apple.com/en-us/102594 — a different registrable domain (darksky.net -> apple.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: true
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Dark Sky Agentic Access
  operation_count: 2
  slug: dark-sky-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://api.darksky.net
  baseurl_source: declared
  description: Current and forecast weather data for a given location
  name: Dark Sky Forecast API
  slug: dark-sky-forecast-api
- baseURL: https://api.darksky.net
  baseurl_source: declared
  description: Historical or future weather data for a specific point in time
  name: Dark Sky Time Machine API
  slug: dark-sky-time-machine-api
artifact_total: 15
collections:
- collection_type: open
  name: Dark Sky Forecast API
  slug: open-dark-sky-forecast-api
- collection_type: open
  name: Dark Sky Forecast Time Machine API
  slug: open-dark-sky-time-machine-api
common:
- group: agent
  href: https://artifacts.apis.io/dark-sky/agentic-access/dark-sky-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dark-sky-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dark-sky/security/dark-sky-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dark-sky-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dark-sky/authentication/dark-sky-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dark-sky-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://darksky.net
- group: docs
  title: ''
  type: Documentation
  url: https://darksky.net/dev/docs
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/darkskyapp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dark-sky
- group: company
  title: ''
  type: Blog
  url: https://blog.darksky.net
- group: commercial
  title: ''
  type: Pricing
  url: https://darksky.net/dev
- group: operate
  title: ''
  type: StatusPage
  url: https://darksky.net/dev/console
- group: other
  title: ''
  type: X
  url: https://x.com/darkskyapp
- group: commercial
  href: https://artifacts.apis.io/dark-sky/plans/dark-sky-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dark-sky-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dark-sky/rate-limits/dark-sky-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dark-sky-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dark-sky/finops/dark-sky-finops.yml
  title: ''
  type: FinOps
  url: finops/dark-sky-finops.yml
created: '2026-06-13'
description: Dark Sky is a hyperlocal weather forecast REST API (now part of Apple) that provided minute-by-minute precipitation forecasts, hourly weather conditions, and multi-day outlooks powered by machine-learning models. The API delivered real-time and historical weather data for any latitude and longitude worldwide, including current conditions, 60-minute minutely precipitation intensity, 48-hour hourly forecasts, and 7-day daily summaries. It was acquired by Apple in March 2020; new developer signups closed immediately, and the API was permanently shut down on March 31, 2023. Apple's WeatherKit REST API is the successor service.
examples:
- key_count: 10
  name: Forecast Response
  slug: forecast-response
- key_count: 8
  name: Time Machine Response
  slug: time-machine-response
finops:
- has_sources: false
  method: generated
  name: Dark Sky Finops
  primary_unit: ''
  service_category: ''
  slug: dark-sky-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dark-sky.png
json_schemas:
- name: Dark Sky Forecast Response
  property_count: 10
  slug: dark-sky-forecast-response
jsonld:
- class_count: 0
  name: Dark Sky Context
  property_count: 46
  slug: dark-sky-context
layout: provider
modified: '2026-06-13'
name: Dark Sky
nav: Providers
network: true
overview: 'Dark Sky publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Forecast API and Time Machine API. Tagged areas include Weather, Forecast, Hyperlocal, Precipitation, and Machine Learning.


  The Dark Sky catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dark Sky''s developer surface includes authentication, documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: Dark Sky Plans Pricing
  plan_count: 2
  slug: dark-sky-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: Dark Sky Rate Limits
  slug: dark-sky-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Dark Sky — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: dark-sky-jsonschema-spectral-rules
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.2
    catalog_earned_first_party: 0.0
    catalog_gap: 52.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/dark-sky/dark-sky-2026-06-20T175456.png
security:
- kind: authentication
  name: Dark Sky Authentication
  slug: dark-sky-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Dark Sky Domain Security
  slug: dark-sky-domain-security
  summary_line: TLSv1.3
slug: dark-sky
tags:
- Weather
- Forecast
- Hyperlocal
- Precipitation
- Machine Learning
- REST
- Apple
- Defunct
website: https://darksky.net
---
