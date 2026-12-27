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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for Jollibee services such as order management, delivery, and payments.
  name: Jollibee API
  slug: jollibee-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/jollibeefoodcorporation/well-known/jollibeefoodcorporation-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jollibeefoodcorporation-well-known.yml
- group: other
  href: https://artifacts.apis.io/jollibeefoodcorporation/hosts/jollibeefoodcorporation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jollibeefoodcorporation-hosts.yml
- group: other
  href: https://artifacts.apis.io/jollibeefoodcorporation/vendors/jollibeefoodcorporation-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jollibeefoodcorporation-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jollibee.com.ph/policies/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://help.jollibee.com.ph/hc/en-ph
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jollibee.com.ph/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.jollibee.com.ph/news
- group: docs
  title: ''
  type: Documentation
  url: https://help.jollibee.com.ph/
- group: auth
  href: https://artifacts.apis.io/jollibeefoodcorporation/security/jollibeefoodcorporation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jollibeefoodcorporation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jollibee.com.ph
coverage:
  checked: '2026-12-04'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's documented hosts.
  evidence:
  - status: 403
    url: https://api.com.ph/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Jollibee Foods Corporation is the Philippines’ largest fast‑food chain, operating over 1,600 stores across 17 countries. Founded in 1978, it serves iconic menu items such as Chickenjoy, Yumburger, and Jolly Spaghetti, delivering affordable, high‑quality meals to millions of customers worldwide. The company emphasizes community involvement, sustainability, and continuous innovation in its dining experience, maintaining a strong brand presence both locally and internationally.
layout: provider
modified: '2026-12-04'
name: Jollibee Foods Corporation
nav: Providers
network: true
overview: 'Jollibee Foods Corporation is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fast Food, Restaurant, Food Service, Delivery, and Franchising.


  Jollibee Foods Corporation''s developer surface includes support, documentation, and 8 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 11.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.09
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jollibeefoodcorporation/jollibeefoodcorporation-2026-12-08T221956.png
security:
- kind: domain-security
  name: Jollibee Foods Corporation Domain Security
  slug: jollibeefoodcorporation-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: jollibeefoodcorporation
tags:
- Fast Food
- Restaurant
- Food Service
- Delivery
- Franchising
website: https://www.jollibee.com.ph
---
