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
    agentic_commerce: self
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/hotely-travel/well-known/hotely-travel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hotely-travel-well-known.yml
- group: other
  href: https://artifacts.apis.io/hotely-travel/hosts/hotely-travel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hotely-travel-hosts.yml
- group: other
  href: https://artifacts.apis.io/hotely-travel/vendors/hotely-travel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hotely-travel-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hotely-travel/security/hotely-travel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hotely-travel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hotely.travel/
- group: start
  title: ''
  type: Login
  url: https://hotely.travel/signin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hotely.travel/privacy
- group: operate
  title: ''
  type: Support
  url: https://hotely.travel/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hotely.travel/terms
coverage:
  checked: '2026-11-11'
  detail: No public API documentation or machine-readable contract was found; the API host returns 404.
  evidence:
  - status: 404
    url: https://api.hotely.travel/
  reason: no-developer-program
  state: none
created: '2026-11-11'
description: Hotely is a hotel booking platform that helps travelers find and book perfect accommodations worldwide. The service offers a searchable catalog of hotels, real-time availability, pricing, and reservation management. Users can browse listings, filter by location, dates, amenities, and price, and complete bookings through an integrated checkout. Hotely provides APIs for partners to integrate hotel search, booking, and management functionalities into their own applications, enabling seamless travel experiences.
layout: provider
modified: '2026-11-11'
name: Hotely
nav: Providers
network: true
overview: 'Hotely is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Hotels, and Booking.


  Hotely''s developer surface includes support and 8 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.23
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hotely-travel/hotely-travel-2026-12-08T215122.png
security:
- kind: domain-security
  name: Hotely Domain Security
  slug: hotely-travel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hotely-travel
tags:
- Company
- Travel
- Hotels
- Booking
website: https://hotely.travel/
---
