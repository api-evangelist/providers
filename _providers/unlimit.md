---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: Payments and payouts API documented at the Integration developer portal.
  name: Unlimit Payments API
  slug: unlimit-payments-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/unlimit/plans/unlimit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unlimit-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/unlimit/llms/unlimit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unlimit-llms.txt
- group: other
  href: https://artifacts.apis.io/unlimit/hosts/unlimit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unlimit-hosts.yml
- group: other
  href: https://artifacts.apis.io/unlimit/vendors/unlimit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unlimit-vendors.yml
- group: auth
  href: https://artifacts.apis.io/unlimit/security/unlimit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unlimit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.unlimit.com/
- group: docs
  title: ''
  type: Documentation
  url: https://integration.unlimit.com/doc-guides/8aeqt9fxje07g-overview
- group: docs
  title: ''
  type: APIReference
  url: https://integration.unlimit.com
- group: company
  title: ''
  type: Blog
  url: https://www.unlimit.com/blog
coverage:
  checked: '2026-11-26'
  detail: Documentation is served as a JavaScript SPA without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://integration.unlimit.com/api-reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-25'
description: Unlimit provides a global payments and payouts platform enabling businesses to operate across borders. Founded in 2009, Unlimit offers API-driven solutions for payment processing, card issuance, spend management, and BaaS, serving markets in EMEA, APAC, LATAM and Africa. Their vision is to eliminate financial borders for businesses worldwide, delivering scalable fintech services through a unified API platform.
image: https://cdn.unlimit.com/wp-content/uploads/2025/06/22234823/Unlimit-thumbnail.jpg
layout: provider
modified: '2026-11-25'
name: Unlimit
nav: Providers
network: true
overview: 'Unlimit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Payments, API Platform, Global, and BaaS.


  Unlimit''s developer surface includes documentation, API reference, engineering blog, and 6 more developer resources.'
plans:
- name: Unlimit Plans Pricing
  plan_count: 1
  slug: unlimit-plans-pricing
random_paper: 16
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.93
      facet: regulatory
      mean: 19.5
      score: 0.0
      weight: 0.15
    base: 13.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.71
  coverage:
    artifact_dirs: 8
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 19.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Unlimit Domain Security
  slug: unlimit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: unlimit
tags:
- Fintech
- Payments
- API Platform
- Global
- BaaS
website: https://www.unlimit.com/
---
