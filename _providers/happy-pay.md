---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
- description: Merchant API for checkout integrations on custom (non-Shopify, non-WooCommerce) stacks. Happy Pay's merchants page says "Custom stack? Our API handles that too", and its docs host publishes a "Merchan
  name: Happy Pay Merchant API
  slug: merchant-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/happy-pay/plans/happy-pay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/happy-pay-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/happy-pay/components/happy-pay-components.yml
  title: ''
  type: Components
  url: components/happy-pay-components.yml
- group: other
  href: https://artifacts.apis.io/happy-pay/hosts/happy-pay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/happy-pay-hosts.yml
- group: build
  href: https://artifacts.apis.io/happy-pay/integrations/happy-pay-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/happy-pay-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/happy-pay/vendors/happy-pay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/happy-pay-vendors.yml
- group: build
  href: https://artifacts.apis.io/happy-pay/packages/happy-pay-packages.yml
  title: ''
  type: SDKs
  url: packages/happy-pay-packages.yml
- group: build
  href: https://artifacts.apis.io/happy-pay/packages/happy-pay-packages.yml
  title: ''
  type: Packages
  url: packages/happy-pay-packages.yml
- group: auth
  href: https://artifacts.apis.io/happy-pay/security/happy-pay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/happy-pay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.happypay.co.za/
created: '2026-12-16'
description: 'Happy Pay is a Cape Town, South Africa fintech offering buy now, pay later (BNPL) at checkout: shoppers split purchases into interest-free, deposit-free instalments over two pay periods, with costs shifted to merchants and brands through an ad-subsidised payments network. Merchants reach it through payment partners such as Peach Payments and Ozow. Its seed round was led by Partech (March 2026, reported by TechCentral).'
layout: provider
modified: '2026-12-16'
name: Happy Pay
nav: Providers
network: true
overview: Happy Pay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Buy Now Pay Later, and Consumer Credit.
plans:
- name: Happy Pay Plans Pricing
  plan_count: 1
  slug: happy-pay-plans-pricing
random_paper: 1
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.55
      facet: regulatory
      mean: 19.5
      score: 2.5
      weight: 0.15
    base: 12.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.47
  coverage:
    artifact_dirs: 10
    catalog_earned: 38.0
    catalog_earned_first_party: 8.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.7
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-africa
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Happy Pay Domain Security
  slug: happy-pay-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: happy-pay
tags:
- Company
- Fintech
- Payments
- Buy Now Pay Later
- Consumer Credit
- South Africa
- Ecommerce Checkout
website: https://www.happypay.co.za/
---
