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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/makermargins-com/plans/makermargins-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/makermargins-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/makermargins-com/hosts/makermargins-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/makermargins-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/makermargins-com/vendors/makermargins-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/makermargins-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/makermargins-com/security/makermargins-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/makermargins-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://makermargins.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://makermargins.com/pricing-calculator/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://makermargins.com/
  reason: no-developer-program
  state: none
created: '2026-11-17'
description: Maker Margins provides free, browser‑based calculators that help handmade creators understand the true costs and profits of their products. The tools cover pricing, Etsy fees, shipping, discounts, and craft‑fair breakeven, offering transparent, offline calculations without accounts or data tracking. By reversing marketplace fee structures, they enable sellers to set prices that achieve target profits, improving financial decision‑making for small‑scale makers.
image: https://makermargins.com/og.png
layout: provider
modified: '2026-11-17'
name: Maker Margins
nav: Providers
network: true
overview: 'Maker Margins is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Pricing, Fees, Shipping, Craft Fair, and Handmade Sellers.


  Maker Margins'' developer surface includes pricing and 5 more developer resources.'
plans:
- name: Maker Margins Plans Pricing
  plan_count: 1
  slug: makermargins-com-plans-pricing
random_paper: 5
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 9.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.66
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/makermargins-com/makermargins-com-2026-12-08T225842.png
security:
- kind: domain-security
  name: Maker Margins Domain Security
  slug: makermargins-com-domain-security
  summary_line: TLSv1.3
slug: makermargins-com
tags:
- Pricing
- Fees
- Shipping
- Craft Fair
- Handmade Sellers
- Business Calculators
website: https://makermargins.com/
---
