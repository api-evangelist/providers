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
- description: API documentation is provided at the developer portal but no machine‑readable contract was found.
  name: EchoPay API
  slug: echopay-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/echopay/hosts/echopay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/echopay-hosts.yml
- group: other
  href: https://artifacts.apis.io/echopay/vendors/echopay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/echopay-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://console.echopay.io/login
- group: docs
  title: ''
  type: Documentation
  url: https://docs.echopay.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Echopay
- group: auth
  href: https://artifacts.apis.io/echopay/security/echopay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/echopay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.echopay.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.echopay.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.echopay.io/terms/
coverage:
  checked: '2026-12-01'
  detail: Docs are served as a JavaScript SPA with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.echopay.io/backend/api-spec
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-30'
description: EchoPay is a financial technology company focused on enabling cross‑border money movement for diaspora communities. The pre‑launch site describes a platform built for speed, security, and compliance‑first architecture, offering real‑time transfers, audit trails, and a flat‑fee structure. EchoPay aims to simplify sending money home without traditional banking hurdles, emphasizing encryption, biometric authentication, and a transparent compliance framework.
layout: provider
modified: '2026-11-30'
name: EchoPay
nav: Providers
network: true
overview: 'EchoPay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Payments, Cross-Border, Diaspora, and Real-Time.


  EchoPay''s developer surface includes documentation and 8 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.9
      facet: regulatory
      mean: 19.5
      score: 6.8
      weight: 0.15
    base: 13.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.48
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EchoPay Domain Security
  slug: echopay-domain-security
  summary_line: TLSv1.3 · DMARC
slug: echopay
tags:
- Fintech
- Payments
- Cross-Border
- Diaspora
- Real-Time
website: https://www.echopay.io/
---
