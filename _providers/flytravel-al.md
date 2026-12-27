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
- description: API reference not publicly documented; no machine‑readable contract discovered.
  name: Fly Travel Albania API
  slug: fly-travel-albania-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/flytravel-al/llms/flytravel-al-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flytravel-al-llms.txt
- group: other
  href: https://artifacts.apis.io/flytravel-al/hosts/flytravel-al-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flytravel-al-hosts.yml
- group: other
  href: https://artifacts.apis.io/flytravel-al/vendors/flytravel-al-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flytravel-al-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://flytravel.al/login
- group: auth
  href: https://artifacts.apis.io/flytravel-al/security/flytravel-al-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flytravel-al-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flytravel.al/
- group: company
  title: ''
  type: About
  url: https://flytravel.al/about
- group: operate
  title: ''
  type: Contact
  url: https://flytravel.al/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flytravel.al/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flytravel.al/privacy
coverage:
  checked: '2026-11-08'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the API host or docs host.
  evidence:
  - status: unreachable
    url: https://api.flytravel.al/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Fly Travel Albania is a travel agency based in Albania offering hotel reservations, charter packages, and flight‑hotel combos for destinations across Europe and beyond. The platform provides an online booking experience in Albanian and English, featuring a wide selection of hotels, charter trips, and travel services, supported by 24/7 customer assistance and a growing portfolio of successful reservations.
image: https://flytravel.al/assets/img/og-default.jpg
layout: provider
modified: '2026-11-08'
name: Fly Travel Albania
nav: Providers
network: true
overview: Fly Travel Albania is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Booking, Albania, Hotels, and Flights.
random_paper: 35
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.31
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - albania
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 11.3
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
screenshot: https://apis.io/screenshots/flytravel-al/flytravel-al-2026-12-08T210245.png
security:
- kind: domain-security
  name: Fly Travel Albania Domain Security
  slug: flytravel-al-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: flytravel-al
tags:
- Travel
- Booking
- Albania
- Hotels
- Flights
website: https://flytravel.al/
---
