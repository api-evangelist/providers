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
    operation_distinctiveness: distinct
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
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Geocode Earth Agentic Access
  operation_count: 5
  slug: geocode-earth-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://api.geocode.earth/v1
  baseurl_source: declared
  description: The Forward API from Geocode Earth — 3 operation(s) for forward.
  name: Geocode Earth Forward API
  slug: geocode-earth-forward-api
- baseURL: https://api.geocode.earth/v1
  baseurl_source: declared
  description: The Place API from Geocode Earth — 1 operation(s) for place.
  name: Geocode Earth Place API
  slug: geocode-earth-place-api
- baseURL: https://api.geocode.earth/v1
  baseurl_source: declared
  description: The Reverse API from Geocode Earth — 1 operation(s) for reverse.
  name: Geocode Earth Reverse API
  slug: geocode-earth-reverse-api
artifact_total: 14
collections:
- collection_type: open
  name: Geocode Earth Forward API
  slug: open-geocode-earth-forward-api
- collection_type: open
  name: Geocode Earth Forward Place API
  slug: open-geocode-earth-place-api
- collection_type: open
  name: Geocode Earth Forward Reverse API
  slug: open-geocode-earth-reverse-api
- collection_type: open
  name: Geocode Earth API
  slug: open-geocode-earth
common:
- group: company
  title: ''
  type: Blog
  url: https://geocode.earth/blog/
- group: agent
  href: https://artifacts.apis.io/geocode-earth/agentic-access/geocode-earth-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/geocode-earth-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/geocode-earth/security/geocode-earth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geocode-earth-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/geocode-earth/authentication/geocode-earth-authentication.yml
  title: ''
  type: Authentication
  url: authentication/geocode-earth-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pelias
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/geocode-earth
- group: company
  title: ''
  type: Website
  url: https://geocode.earth/
- group: docs
  title: ''
  type: Documentation
  url: https://geocode.earth/docs/
- group: commercial
  href: https://artifacts.apis.io/geocode-earth/plans/geocode-earth-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/geocode-earth-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/geocode-earth/rate-limits/geocode-earth-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/geocode-earth-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/geocode-earth/finops/geocode-earth-finops.yml
  title: ''
  type: FinOps
  url: finops/geocode-earth-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://geocode.earth/feed.xml
created: '2026-06-21'
description: Geocode Earth is a hosted geocoding and address autocomplete API built by the team that maintains Pelias, the open-source geocoder. It provides forward (search), autocomplete, reverse, and structured geocoding plus place lookup over fully open data (OpenStreetMap, OpenAddresses, Who's on First, and Geonames), with results that can be stored without restrictive licensing.
finops:
- has_sources: true
  method: generated
  name: Geocode Earth Finops
  primary_unit: ''
  service_category: Maps and Location Services
  slug: geocode-earth-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/geocode-earth.png
layout: provider
modified: '2026-10-06'
name: Geocode Earth
nav: Providers
network: true
overview: 'Geocode Earth publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Forward API, Place API, and Reverse API. Tagged areas include Geocoding, Address Autocomplete, Reverse Geocoding, Mapping, and Pelias.


  The Geocode Earth catalog on APIs.io includes 1 Spectral governance ruleset.


  Geocode Earth''s developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: Geocode Earth Plans Pricing
  plan_count: 5
  slug: geocode-earth-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 4
  name: Geocode Earth Rate Limits
  slug: geocode-earth-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Geocode Earth API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: geocode-earth-rules
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 13.3
      score: 8.9
      weight: 0.15
    base: 31.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.01
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 57.3
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 31.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/geocode-earth/geocode-earth-2026-07-25T215637.png
security:
- kind: authentication
  name: Geocode Earth Authentication
  slug: geocode-earth-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Geocode Earth Domain Security
  slug: geocode-earth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: geocode-earth
tags:
- Geocoding
- Address Autocomplete
- Reverse Geocoding
- Mapping
- Pelias
- Open Data
website: https://geocode.earth/
---
