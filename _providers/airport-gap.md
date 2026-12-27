---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Airport Gap Agentic Access
  operation_count: 10
  slug: airport-gap-agentic-access
  summary_line: 10 operations · 5 acting
api_count: 1
apis:
- baseURL: https://airportgap.com/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: Retrieve airport information by IATA code or browse the full database.
  name: Airport Gap Airports API
  slug: airport-gap-airports-api
- baseURL: https://airportgap.com/api/v1
  baseurl_source: declared
  description: Calculate great-circle distances between two airports.
  name: Airport Gap Distance API
  slug: airport-gap-distance-api
- baseURL: https://airportgap.com/api/v1
  baseurl_source: declared
  description: Manage saved favorite airports (authenticated users only).
  name: Airport Gap Favorites API
  slug: airport-gap-favorites-api
- baseURL: https://airportgap.com/api/v1
  baseurl_source: declared
  description: Generate Bearer tokens for authenticated access.
  name: Airport Gap Tokens API
  slug: airport-gap-tokens-api
artifact_total: 24
collections:
- collection_type: open
  name: Airport Gap REST Airports API
  slug: open-airport-gap-airports-api
- collection_type: open
  name: Airport Gap REST Airports Distance API
  slug: open-airport-gap-distance-api
- collection_type: open
  name: Airport Gap REST Airports Favorites API
  slug: open-airport-gap-favorites-api
- collection_type: open
  name: Airport Gap REST Airports Tokens API
  slug: open-airport-gap-tokens-api
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/dennmart/airport_gap/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/dennmart/airport_gap/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/airport-gap/agentic-access/airport-gap-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/airport-gap-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/airport-gap/security/airport-gap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airport-gap-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/airport-gap/authentication/airport-gap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/airport-gap-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://airportgap.com
- group: docs
  title: ''
  type: Documentation
  url: https://airportgap.com/docs
- group: start
  title: ''
  type: Signup
  url: https://airportgap.com/tokens/new
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/dennmart/airport_gap
- group: commercial
  href: https://artifacts.apis.io/airport-gap/plans/airport-gap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/airport-gap-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/airport-gap/rate-limits/airport-gap-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/airport-gap-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/airport-gap/finops/airport-gap-finops.yml
  title: ''
  type: FinOps
  url: finops/airport-gap-finops.yml
created: '2026-06-13'
description: Airport Gap is a RESTful API designed to help developers practice API automation testing. It provides access to a database of worldwide airports including ICAO/IATA codes, location coordinates, elevation, and country information. The API also supports calculating distances between airports in miles, kilometers, and nautical miles, and allows authenticated users to save and manage favorite airports. Data is sourced from OpenFlights.org under the Open Database License (ODbL 1.0).
examples:
- key_count: 3
  name: Delete Favorites Clear All
  slug: delete-favorites-clear-all
- key_count: 3
  name: Get Airport Jfk
  slug: get-airport-jfk
- key_count: 3
  name: Post Airports Distance
  slug: post-airports-distance
- key_count: 3
  name: Post Favorites
  slug: post-favorites
- key_count: 3
  name: Post Tokens
  slug: post-tokens
finops:
- has_sources: true
  method: generated
  name: Airport Gap Finops
  primary_unit: ''
  service_category: Developer Tools
  slug: airport-gap-finops
  template: false
image: https://airportgap.com/favicon.ico
json_schemas:
- name: Airport
  property_count: 3
  slug: airport
- name: AirportDistance
  property_count: 3
  slug: distance
- name: Favorite
  property_count: 3
  slug: favorite
jsonld:
- class_count: 2
  name: Airport Gap Context
  property_count: 17
  slug: airport-gap-context
layout: provider
modified: '2026-06-13'
name: Airport Gap
nav: Providers
network: true
overview: 'Airport Gap publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Airports API, Distance API, Favorites API, and 1 more. Tagged areas include Airports, Aviation, Transportation, IATA, and ICAO.


  The Airport Gap catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Airport Gap''s developer surface includes authentication, documentation, signup flow, and 9 more developer resources.'
plans:
- name: Airport Gap Plans Pricing
  plan_count: 1
  slug: airport-gap-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: Airport Gap Rate Limits
  slug: airport-gap-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Airport Gap — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: airport-gap-jsonschema-spectral-rules
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: base
      contribution: -3.36
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.97
  coverage:
    artifact_dirs: 17
    catalog_earned: 52.3
    catalog_earned_first_party: 0.0
    catalog_gap: 62.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 69.7
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 9.5
  open_source:
    applies: true
    score: 0.0
  previous_composite: 29.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/airport-gap/airport-gap-2026-06-20T171424.png
security:
- kind: authentication
  name: Airport Gap Authentication
  slug: airport-gap-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Airport Gap Domain Security
  slug: airport-gap-domain-security
  summary_line: TLSv1.3 · HSTS
slug: airport-gap
tags:
- Airports
- Aviation
- Transportation
- IATA
- ICAO
- Distance Calculation
- Geolocation
website: https://airportgap.com
---
