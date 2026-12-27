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
- description: Shipping API documented at Zineps developer docs
  name: Zineps Shipping API
  slug: zineps-shipping-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/zineps-com/plans/zineps-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zineps-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/zineps-com/hosts/zineps-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zineps-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/zineps-com/vendors/zineps-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zineps-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zineps.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zineps.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.zineps.com/newsroom
- group: start
  title: ''
  type: Login
  url: https://app.zineps.com/Account/login
- group: company
  title: ''
  type: Blog
  url: https://www.zineps.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Zineps
- group: auth
  href: https://artifacts.apis.io/zineps-com/security/zineps-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zineps-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zineps.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.zineps.com/en/knowledge-base/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.zineps.com/en/knowledge-base/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.zineps.com/en
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zineps.com/en/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.zineps.com/en/knowledge-base/helpcenter
coverage:
  checked: '2026-11-29'
  detail: Documentation page loads content via JavaScript without exposing a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.zineps.com/en/knowledge-base/api-docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: Zineps provides a shipping platform for e‑commerce brands, offering logistics, label generation, returns handling, and AI‑driven shipping intelligence. The service connects merchants with 3PLs and carriers via APIs, MCP and partner OS, enabling automated label creation, tracking, and analytics. Zineps also offers a knowledge base, pricing plans, and integration guides for popular e‑commerce platforms.
image: https://www.zineps.com/zineps-background.jpg
layout: provider
modified: '2026-11-29'
name: Zineps
nav: Providers
network: true
overview: 'Zineps is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Shipping, E-Commerce, Logistics, Artificial Intelligence, and Returns.


  Zineps'' developer surface includes engineering blog, documentation, API reference, getting-started guide, pricing, support, and 10 more developer resources.'
plans:
- name: Zineps Plans Pricing
  plan_count: 5
  slug: zineps-com-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 26.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.64
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zineps Domain Security
  slug: zineps-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zineps-com
tags:
- Shipping
- E-Commerce
- Logistics
- Artificial Intelligence
- Returns
- Multi-Carrier
- International Shipping
website: https://zineps.com/
---
