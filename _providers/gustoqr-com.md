---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Menus, orders and tables API for GustoQR.
  name: GustoQR API
  slug: api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/gustoqr-com/plans/gustoqr-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gustoqr-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gustoqr-com/errors/gustoqr-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gustoqr-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gustoqr-com/conformance/gustoqr-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gustoqr-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gustoqr-com/llms/gustoqr-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gustoqr-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/gustoqr-com/well-known/gustoqr-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gustoqr-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gustoqr-com/hosts/gustoqr-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gustoqr-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gustoqr-com/vendors/gustoqr-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gustoqr-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.gustoqr.com/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gustoqr.com/privacy/
- group: start
  title: ''
  type: Login
  url: https://www.gustoqr.com/login
- group: auth
  href: https://artifacts.apis.io/gustoqr-com/authentication/gustoqr-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gustoqr-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gustoqr-com/security/gustoqr-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gustoqr-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gustoqr.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.gustoqr.com/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://www.gustoqr.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.gustoqr.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.gustoqr.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gustoqr.com/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.gustoqr.com/v1/openapi.json
  - status: 401
    url: https://api.gustoqr.com/mcp
  - status: 200
    url: https://www.gustoqr.com
  reason: partner-login
  state: gated
created: '2026-11-13'
description: GustoQR provides a free digital menu platform that lets restaurants, cafes, bars, hotels and other venues create QR‑code menus instantly. Users can upload PDFs or photos, have AI import items, translate menus into 18+ languages, and manage pricing in multiple currencies. The service includes a waiter‑call feature, POS integration, analytics, and optional AI‑driven menu assistance, all hosted on the cloud with no app required for guests.
layout: provider
modified: '2026-11-13'
name: GustoQR
nav: Providers
network: true
overview: 'GustoQR is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include QR, Digital Menu, Restaurant Tech, Artificial Intelligence, and Multilingual.


  GustoQR''s developer surface includes support, authentication, documentation, API reference, getting-started guide, engineering blog, and 12 more developer resources.'
plans:
- name: GustoQR Plans Pricing
  plan_count: 2
  slug: gustoqr-com-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 25.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.09
  coverage:
    artifact_dirs: 15
    catalog_earned: 43.0
    catalog_earned_first_party: 8.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.1
  provenance:
    conformance: derived
    mcp: derived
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
screenshot: https://apis.io/screenshots/gustoqr-com/gustoqr-com-2026-12-08T213622.png
security:
- kind: authentication
  name: GustoQR Authentication
  slug: gustoqr-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: GustoQR Domain Security
  slug: gustoqr-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: gustoqr-com
tags:
- QR
- Digital Menu
- Restaurant Tech
- Artificial Intelligence
- Multilingual
website: https://www.gustoqr.com
---
