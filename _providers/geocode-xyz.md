---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides worldwide forward/reverse geocoding, batch geocoding and geoparsing
  name: Geocode.xyz
  slug: geocodexyz
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/geocode-xyz/plans/geocode-xyz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/geocode-xyz-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/geocode-xyz/hosts/geocode-xyz-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/geocode-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/geocode-xyz/vendors/geocode-xyz-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/geocode-xyz-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://geocode.xyz/pricing
- group: start
  title: ''
  type: Login
  url: https://geocode.xyz/login
- group: company
  title: ''
  type: Blog
  url: https://geocode.xyz/blog/
- group: auth
  href: https://artifacts.apis.io/geocode-xyz/security/geocode-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geocode-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://geocode.xyz/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
coverage:
  checked: '2026-12-19'
  detail: API documentation page returns HTML but no OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract.
  evidence:
  - status: 200
    url: https://geocode.xyz/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-28'
description: Geocode.xyz offers a comprehensive geocoding service that supports worldwide forward and reverse geocoding, batch processing of large datasets, and advanced geoparsing capabilities. Users can convert addresses to latitude and longitude, retrieve location details from coordinates, and extract geographic information from free‑form text, all via a simple HTTP API with generous rate limits and flexible output formats. The platform is designed for developers, analysts, and businesses needing reliable location data at scale.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/geocode-xyz.png
layout: provider
modified: '2026-10-06'
name: Geocode.xyz
nav: Providers
network: true
overview: 'Geocode.xyz is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Geocoding, Public APIs, Location Data, Mapping, and Developer Tools.


  Geocode.xyz''s developer surface includes pricing, engineering blog, and 7 more developer resources.'
plans:
- name: Geocode.xyz Plans Pricing
  plan_count: 3
  slug: geocode-xyz-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 16.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.04
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.7
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 4.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/geocode-xyz/geocode-xyz-2026-06-20T181745.png
security:
- kind: domain-security
  name: Geocode.xyz Domain Security
  slug: geocode-xyz-domain-security
  summary_line: TLSv1.3 · DMARC
slug: geocode-xyz
tags:
- Geocoding
- Public APIs
- Location Data
- Mapping
- Developer Tools
website: https://geocode.xyz/
---
