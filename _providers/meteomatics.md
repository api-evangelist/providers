---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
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
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 44.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Meteomatics Agentic Access
  operation_count: 7
  slug: meteomatics-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://api.meteomatics.com
  baseurl_source: declared
  description: Obtain OAuth2 bearer tokens
  name: Meteomatics Authentication API
  slug: meteomatics-authentication-api
- baseURL: https://api.meteomatics.com
  baseurl_source: declared
  description: Account usage statistics
  name: Meteomatics User API
  slug: meteomatics-user-api
- baseURL: https://api.meteomatics.com
  baseurl_source: declared
  description: Query weather parameters for point, grid, multi-location, and route requests
  name: Meteomatics Weather Data API
  slug: meteomatics-weather-data-api
artifact_total: 17
collections:
- collection_type: open
  name: Meteomatics Weather Authentication API
  slug: open-meteomatics-authentication-api
- collection_type: open
  name: Meteomatics Weather Authentication User API
  slug: open-meteomatics-user-api
- collection_type: open
  name: Meteomatics Weather Authentication Weather Data API
  slug: open-meteomatics-weather-data-api
common:
- group: agent
  href: https://artifacts.apis.io/meteomatics/agentic-access/meteomatics-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/meteomatics-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/meteomatics/security/meteomatics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meteomatics-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/meteomatics/authentication/meteomatics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/meteomatics-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.meteomatics.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.meteomatics.com/en/api/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/meteomatics
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/meteomatics
- group: company
  title: ''
  type: Blog
  url: https://www.meteomatics.com/en/tech-blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.meteomatics.com/en/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://sanes.co
- group: other
  title: ''
  type: X
  url: https://twitter.com/meteomatics
- group: commercial
  href: https://artifacts.apis.io/meteomatics/plans/meteomatics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/meteomatics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/meteomatics/rate-limits/meteomatics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/meteomatics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/meteomatics/finops/meteomatics-finops.yml
  title: ''
  type: FinOps
  url: finops/meteomatics-finops.yml
- group: commercial
  title: ''
  type: ServiceLevelAgreement
  url: https://www.meteomatics.com/en/service-level-agreement/
- group: design
  href: https://artifacts.apis.io/meteomatics/vocabulary/meteomatics-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/meteomatics-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/meteomatics/json-ld/meteomatics-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/meteomatics-context.jsonld
created: '2026-06-12'
description: Meteomatics is a Swiss weather technology company offering a REST and WebSocket Weather API that provides hyperlocal forecasts, historical weather data back to 1940, climate scenarios to 2100, marine conditions, and environmental parameters at up to 1km native resolution. The API exposes over 1,800 weather parameters across global, regional, oceanic, and AI-based models, supporting point, multi-location, route, and polygon queries with output in JSON, CSV, XML, PNG, GeoTIFF, and NetCDF formats.
examples:
- key_count: 3
  name: Meteomatics Point Query Example
  slug: meteomatics-point-query-example
finops:
- has_sources: false
  method: generated
  name: Meteomatics Finops
  primary_unit: ''
  service_category: ''
  slug: meteomatics-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/meteomatics.png
json_schemas:
- name: Meteomatics Weather API Response
  property_count: 5
  slug: meteomatics-weather-response
jsonld:
- class_count: 16
  name: Meteomatics Context
  property_count: 25
  slug: meteomatics-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.meteomatics.com over HTTP; 9 tools listed.
  name: Meteomatics MCP Server
  slug: meteomatics
modified: '2026-06-12'
name: Meteomatics
nav: Providers
network: true
overview: 'Meteomatics publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Authentication API, User API, and Weather Data API. Tagged areas include Weather, Forecast, Climate, Historical Weather, and Marine.


  The Meteomatics catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Meteomatics'' developer surface includes authentication, documentation, GitHub presence, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Meteomatics Plans Pricing
  plan_count: 4
  slug: meteomatics-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Meteomatics Rate Limits
  slug: meteomatics-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Meteomatics — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: meteomatics-jsonschema-spectral-rules
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 38.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.63
  coverage:
    artifact_dirs: 21
    catalog_earned: 64.2
    catalog_earned_first_party: 0.0
    catalog_gap: 50.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 23.5
    contract_quality: 73.1
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 38.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/meteomatics/meteomatics-2026-06-20T185254.png
security:
- kind: authentication
  name: Meteomatics Authentication
  slug: meteomatics-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Meteomatics Domain Security
  slug: meteomatics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: meteomatics
tags:
- Weather
- Forecast
- Climate
- Historical Weather
- Marine
- Environmental Data
- Hyperlocal
- Meteorology
- Time Series
- Geospatial
website: https://www.meteomatics.com
---
