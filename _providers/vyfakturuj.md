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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API for automating invoice creation, customer management, and reporting.
  name: Vyfakturuj API
  slug: vyfakturuj-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/vyfakturuj/plans/vyfakturuj-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vyfakturuj-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/vyfakturuj/well-known/vyfakturuj-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vyfakturuj-app-security.txt
- group: agent
  href: https://artifacts.apis.io/vyfakturuj/well-known/vyfakturuj-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vyfakturuj-well-known.yml
- group: other
  href: https://artifacts.apis.io/vyfakturuj/hosts/vyfakturuj-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vyfakturuj-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://app.vyfakturuj.cz/account/login/?backlink=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJiYWNrbGluayI6IiIsInF1ZXJ5IjpbXX0.JJP4jEQh__isXwrwPpLTWVURTAsizJhEqTcapUo3JHU
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.vyfakturuj.cz/changelog/
- group: docs
  title: ''
  type: APIReference
  url: https://www.vyfakturuj.cz/reference/
- group: auth
  href: https://artifacts.apis.io/vyfakturuj/security/vyfakturuj-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vyfakturuj-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vyfakturuj.cz
- group: docs
  title: ''
  type: Documentation
  url: https://www.vyfakturuj.cz/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vyfakturuj.cz/cenik/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vyfakturuj.cz/obchodni-podminky/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vyfakturuj.cz/ochrana-osobnich-udaju/
- group: operate
  title: ''
  type: Support
  url: https://podpora.redbit.cz/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.vyfakturuj.cz
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Vyfakturuj provides a cloud‑based invoicing and billing platform for Czech small businesses and freelancers. Users can create, send and manage invoices online, track payments, and integrate with banking and accounting tools. The service offers a free tier and paid plans, mobile apps for Android, iOS and Huawei, and a public API for automating invoice creation, customer management, and reporting. Vyfakturuj emphasizes simplicity, speed, and compliance with Czech tax regulations, aiming to streamline financial administration for entrepreneurs.
image: https://www.vyfakturuj.cz/wp-content/uploads/2024/08/vyfakturuj-social-meta.webp
layout: provider
modified: '2026-11-28'
name: Vyfakturuj
nav: Providers
network: true
overview: 'Vyfakturuj is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Vyfakturuj''s developer surface includes changelog, API reference, documentation, pricing, support, and 9 more developer resources.'
plans:
- name: Vyfakturuj Plans Pricing
  plan_count: 4
  slug: vyfakturuj-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 24.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.45
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vyfakturuj Domain Security
  slug: vyfakturuj-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vyfakturuj
tags:
- Company
website: https://www.vyfakturuj.cz
---
