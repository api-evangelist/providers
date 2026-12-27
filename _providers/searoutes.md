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
  band: agent-aware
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Searoutes Agentic Access
  operation_count: 32
  slug: searoutes-agentic-access
  summary_line: 32 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.searoutes.com
  baseurl_source: declared
  description: Multimodal CO2e emission calculations (sea, road, rail, air, inland water).
  name: Searoutes CO2 Emissions API
  slug: searoutes-co2-emissions-api
- baseURL: https://api.searoutes.com
  baseurl_source: declared
  description: Ports, airports, places, areas, postal codes, and nearest points.
  name: Searoutes Geocoding API
  slug: searoutes-geocoding-api
- baseURL: https://api.searoutes.com
  baseurl_source: declared
  description: Sea routes, distances, durations, and voyage plans.
  name: Searoutes Ocean Routing API
  slug: searoutes-ocean-routing-api
- baseURL: https://api.searoutes.com
  baseurl_source: declared
  description: Carrier and liner-service lookup.
  name: Searoutes Search API
  slug: searoutes-search-api
- baseURL: https://api.searoutes.com
  baseurl_source: declared
  description: AIS vessel positions, ETAs, arrivals, traces, and time series.
  name: Searoutes Vessel API
  slug: searoutes-vessel-api
- baseURL: https://api.searoutes.com
  baseurl_source: declared
  description: Historical, real-time, and forecasted weather.
  name: Searoutes Weather API
  slug: searoutes-weather-api
artifact_total: 20
collections:
- collection_type: open
  name: Searoutes CO2 Emissions API
  slug: open-searoutes-co2-emissions-api
- collection_type: open
  name: Searoutes CO2 Emissions Geocoding API
  slug: open-searoutes-geocoding-api
- collection_type: open
  name: Searoutes CO2 Emissions Ocean Routing API
  slug: open-searoutes-ocean-routing-api
- collection_type: open
  name: Searoutes CO2 Emissions Search API
  slug: open-searoutes-search-api
- collection_type: open
  name: Searoutes CO2 Emissions Vessel API
  slug: open-searoutes-vessel-api
- collection_type: open
  name: Searoutes CO2 Emissions Weather API
  slug: open-searoutes-weather-api
- collection_type: open
  name: Searoutes API
  slug: open-searoutes
common:
- group: other
  href: https://artifacts.apis.io/searoutes/capabilities/searoutes-capability-edges.yml
  title: Searoutes Business Capability Map
  type: CapabilityMap
  url: capabilities/searoutes-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/searoutes/agentic-access/searoutes-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/searoutes-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/searoutes/security/searoutes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/searoutes-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/searoutes/authentication/searoutes-authentication.yml
  title: ''
  type: Authentication
  url: authentication/searoutes-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/searoutes
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/searoutes
- group: company
  title: ''
  type: Website
  url: https://searoutes.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.searoutes.com/reference/introduction
- group: commercial
  href: https://artifacts.apis.io/searoutes/plans/searoutes-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/searoutes-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/searoutes/rate-limits/searoutes-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/searoutes-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/searoutes/finops/searoutes-finops.yml
  title: ''
  type: FinOps
  url: finops/searoutes-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://searoutes.com/blog/feed/
created: '2026-07-03'
description: Searoutes is a maritime routing and carbon-emissions API platform for logistics, freight forwarding, and supply-chain teams. Its REST APIs compute point-to-point, port-to-point, and port-to-port sea routes with distances and durations (including SECA, HRA, and ice-area avoidance), geocode ports, airports, and places, calculate multimodal CO2e emissions (sea, road, rail, air, inland waterway) using a GLEC-accredited methodology, track vessels via AIS (positions, ETAs, traces, arrivals), look up carriers and services, and return historical, real-time, and forecasted weather along routes. All APIs are served from https://api.searoutes.com and authenticated with an x-api-key header.
finops:
- has_sources: true
  method: generated
  name: Searoutes Finops
  primary_unit: ''
  service_category: Maritime and Logistics
  slug: searoutes-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/searoutes.png
layout: provider
modified: '2026-07-03'
name: Searoutes
nav: Providers
network: true
overview: 'Searoutes publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including CO2 Emissions API, Geocoding API, Ocean Routing API, and 3 more. Tagged areas include Maritime, Sea Routing, Ocean Freight, CO2 Emissions, and Carbon Accounting.


  The Searoutes catalog on APIs.io includes 1 Spectral governance ruleset.


  Searoutes'' developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Searoutes Plans Pricing
  plan_count: 5
  slug: searoutes-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: Searoutes Rate Limits
  slug: searoutes-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Searoutes API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: searoutes-rules
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.87
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 49.3
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 27.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/searoutes/searoutes-2026-09-02T154638.png
security:
- kind: authentication
  name: Searoutes Authentication
  slug: searoutes-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Searoutes Domain Security
  slug: searoutes-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: searoutes
tags:
- Maritime
- Sea Routing
- Ocean Freight
- CO2 Emissions
- Carbon Accounting
- Vessel Tracking
- AIS
- Geocoding
- Logistics
- Supply Chain
website: https://searoutes.com
---
