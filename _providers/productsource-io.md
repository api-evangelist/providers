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
- description: Real-time product data API providing pricing, images, descriptions, availability across 450+ retailers.
  name: ProductSource API
  slug: productsource-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/productsource-io/plans/productsource-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/productsource-io-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/productsource-io/hosts/productsource-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/productsource-io-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://productsource.io/pricing.html
- group: auth
  href: https://artifacts.apis.io/productsource-io/security/productsource-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/productsource-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://productsource.io/
coverage:
  checked: '2026-11-22'
  detail: Docs page loads via JavaScript and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://productsource.io/docs.html
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-21'
description: ProductSource provides a unified product data API aggregating information from over 463 retailers, including pricing, images, detailed descriptions, availability, and marketplace sell data. Users can query by UPC or keyword to receive real‑time price comparisons, stock status, and profit margins, with free tier access offering 500 lookups per month. The service targets developers building shopping assistants, price‑tracking tools, and e‑commerce integrations, offering both REST and MCP interfaces.
layout: provider
modified: '2026-11-21'
name: ProductSource
nav: Providers
network: true
overview: 'ProductSource is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Data API, Retail, Pricing, and Product Information.


  ProductSource''s developer surface includes pricing and 4 more developer resources.'
plans:
- name: ProductSource Plans Pricing
  plan_count: 5
  slug: productsource-io-plans-pricing
random_paper: 7
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 12.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.06
  coverage:
    artifact_dirs: 7
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ProductSource Domain Security
  slug: productsource-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: productsource-io
tags:
- E-Commerce
- Data API
- Retail
- Pricing
- Product Information
website: https://productsource.io/
---
