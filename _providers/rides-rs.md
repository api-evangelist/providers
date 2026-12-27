---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Rides.rs provides a ride‑booking API documented at the developer portal.
  name: Rides API
  slug: rides-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/rides-rs/llms/rides-rs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rides-rs-llms.txt
- group: agent
  href: https://artifacts.apis.io/rides-rs/well-known/rides-rs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rides-rs-well-known.yml
- group: other
  href: https://artifacts.apis.io/rides-rs/hosts/rides-rs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rides-rs-hosts.yml
- group: other
  href: https://artifacts.apis.io/rides-rs/vendors/rides-rs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rides-rs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rides-rs/security/rides-rs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rides-rs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rides.rs/
- group: docs
  title: ''
  type: Documentation
  url: https://rides.rs/en/
- group: company
  title: ''
  type: About
  url: https://rides.rs/en/o-nama
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rides.rs/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rides.rs/en/terms
- group: company
  title: ''
  type: Blog
  url: https://rides.rs/en/blog
coverage:
  checked: '2026-11-23'
  detail: Documentation is public but no OpenAPI, AsyncAPI, GraphQL, or MCP spec is available beyond the MCP endpoint which requires POST.
  evidence:
  - status: 405
    url: https://rides.rs/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Rides.rs is a Serbian platform offering door‑to‑door airport transfer and intercity rides between Novi Sad and Belgrade. It connects passengers with licensed transport partners, providing fixed‑price bookings, 24/7 support, free cancellation up to 24 hours, and multiple payment options. The service emphasizes safety, reliability, and transparent pricing.
image: https://rides.rs/images/stranice/pocetna/og-1200x630.jpg?v=20260925
layout: provider
modified: '2026-11-23'
name: Rides.rs
nav: Providers
network: true
overview: 'Rides.rs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Transportation, Airport Transfer, Serbia, Intercity Rides, and Booking Platform.


  Rides.rs'' developer surface includes documentation, engineering blog, and 9 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.56
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - serbia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rides.rs Domain Security
  slug: rides-rs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rides-rs
tags:
- Transportation
- Airport Transfer
- Serbia
- Intercity Rides
- Booking Platform
website: https://rides.rs/
---
