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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/pxl8-io/llms/pxl8-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pxl8-io-llms.txt
- group: other
  href: https://artifacts.apis.io/pxl8-io/hosts/pxl8-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pxl8-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/pxl8-io/vendors/pxl8-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pxl8-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pxl8.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pxl8.io/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://pxl8.io/press
- group: auth
  href: https://artifacts.apis.io/pxl8-io/security/pxl8-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pxl8-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pxl8.io/
coverage:
  checked: '2026-11-22'
  detail: Provider's API documentation is only available via a JavaScript‑rendered Swagger UI with no downloadable OpenAPI spec.
  evidence:
  - status: 200
    url: https://api.pxl8.io/swagger.html?service=blockchain
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: PXL8 Technology, Inc. operates the HYPD platform, a live event engagement app for combat sports, enabling fans to discover, support, and monetize emerging athletes. The company provides a suite of digital services including content hosting, subscription management, and in‑app rewards, while complying with privacy and KYC regulations. Based in Delaware, United States, PXL8 aims to empower athletes to build lasting brands and monetize their audiences through a unified platform.
image: https://pxl8.io/api/og/home
layout: provider
modified: '2026-11-22'
name: PXL8 Technology, Inc.
nav: Providers
network: true
overview: PXL8 Technology, Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Sports, Live Events, Fan Engagement, Subscription, and Digital Media.
random_paper: 17
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.12
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PXL8 Technology, Inc. Domain Security
  slug: pxl8-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: pxl8-io
tags:
- Sports
- Live Events
- Fan Engagement
- Subscription
- Digital Media
- Platform
website: https://pxl8.io/
---
