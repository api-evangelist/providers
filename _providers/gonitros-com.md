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
- description: API referenced on the public site, hosted at https://api.gonitros.com
  name: GoNitro API
  slug: gonitro-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/gonitros-com/hosts/gonitros-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gonitros-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gonitros-com/vendors/gonitros-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gonitros-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gonitros-com/security/gonitros-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gonitros-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gonitros.com
coverage:
  checked: '2026-10-21'
  detail: The developer site appears to be a JavaScript‑rendered portal with no machine‑readable OpenAPI spec.
  evidence:
  - status: 404
    url: https://api.gonitros.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-21'
description: GoNitro provides a Shopify‑based e‑commerce platform offering digital products and services. Its public site https://gonitros.com shows an Arabic‑language storefront with product listings, a shopping cart, and references to an API at https://api.gonitros.com. The company is backed by 500‑global and appears in venture‑portfolio data.
layout: provider
modified: '2026-10-21'
name: GoNitro
nav: Providers
network: true
overview: GoNitro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Shopify, and Digital Products.
random_paper: 9
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.59
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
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
  previous_composite: 3.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gonitros-com/gonitros-com-2026-11-03T132923.png
security:
- kind: domain-security
  name: GoNitro Domain Security
  slug: gonitros-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gonitros-com
tags:
- Company
- E-Commerce
- Shopify
- Digital Products
website: https://gonitros.com
---
