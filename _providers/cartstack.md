---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for CartStack's platform covering JavaScript and Server Side APIs.
  name: CartStack API
  slug: cartstack-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/cartstack/plans/cartstack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cartstack-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/cartstack/llms/cartstack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cartstack-llms.txt
- group: agent
  href: https://artifacts.apis.io/cartstack/well-known/cartstack-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cartstack-well-known.yml
- group: other
  href: https://artifacts.apis.io/cartstack/hosts/cartstack-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cartstack-hosts.yml
- group: other
  href: https://artifacts.apis.io/cartstack/vendors/cartstack-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cartstack-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cartstack.com/
- group: start
  title: ''
  type: Login
  url: https://admin.cartstack.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://help.cartstack.com/category/19-getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://help.cartstack.com/
- group: auth
  href: https://artifacts.apis.io/cartstack/security/cartstack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cartstack-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cartstack.com/
- group: company
  title: ''
  type: Blog
  url: https://www.cartstack.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cartstack.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cartstack.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cartstack.com/legal/privacy
coverage:
  checked: '2026-11-16'
  detail: API documentation pages are rendered via JavaScript and contain no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://help.cartstack.com/collection/15-api-docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: CartStack provides an abandoned cart and booking recovery platform helping ecommerce, hospitality, and ticketing businesses reclaim lost revenue. Founded in 2013, the Minneapolis‑based team offers a suite of tools—Recover, Retain, Reveal—to identify anonymous visitors, engage them via email, SMS, push, and on‑site messages, and turn abandoned carts into sales. Their solution integrates with major e‑commerce platforms and focuses on increasing customer profitability.
image: https://www.cartstack.com/images/og/home.webp
layout: provider
modified: '2026-11-16'
name: CartStack
nav: Providers
network: true
overview: 'CartStack is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Cart Recovery, Software-as-a-Service, and Minneapolis.


  CartStack''s developer surface includes getting-started guide, documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: CartStack Plans Pricing
  plan_count: 2
  slug: cartstack-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 23.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.6
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CartStack Domain Security
  slug: cartstack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cartstack
tags:
- Company
- E-Commerce
- Cart Recovery
- Software-as-a-Service
- Minneapolis
website: https://www.cartstack.com/
---
