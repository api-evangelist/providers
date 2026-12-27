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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/allsome-fulfillment/plans/allsome-fulfillment-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/allsome-fulfillment-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/allsome-fulfillment/hosts/allsome-fulfillment-hosts.yml
  title: ''
  type: Hosts
  url: hosts/allsome-fulfillment-hosts.yml
- group: build
  href: https://artifacts.apis.io/allsome-fulfillment/integrations/allsome-fulfillment-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/allsome-fulfillment-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/allsome-fulfillment/vendors/allsome-fulfillment-vendors.yml
  title: ''
  type: Vendors
  url: vendors/allsome-fulfillment-vendors.yml
- group: auth
  href: https://artifacts.apis.io/allsome-fulfillment/security/allsome-fulfillment-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allsome-fulfillment-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.allsome.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.allsome.io/my/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.allsome.io/register/seller
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.allsome.io/welcome/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.allsome.io/welcome/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/allsome
created: '2026-12-09'
description: AllSome (ALLSOME, INC., listed on LinkedIn as AllSome Fulfillment, Y Combinator W19) is an e-commerce fulfillment and logistics operator based in Subang Jaya, Selangor, Malaysia. It runs a TikTok-certified overseas warehouse in Malaysia with Selangor and Kuching warehouses, stores seller inventory, automates pick and pack, and ships paid orders from Shopee, Lazada, TikTok Shop, Shopify, WooCommerce and Shopline, including cash on delivery, same-day, returns and exchanges through physical outlets, plus a Ship from China / SEA Ready cross-border service. Its site says it offers an open API for integration alongside a dashboard for placing orders and bulk order upload.
image: https://www.allsome.io/media/shade-pro/image/allsome_neon_green_logo.png
layout: provider
modified: '2026-12-09'
name: AllSome
nav: Providers
network: true
overview: 'AllSome is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Fulfillment, Logistics, and Warehousing.


  AllSome''s developer surface includes pricing, signup flow, and 9 more developer resources.'
plans:
- name: AllSome Plans Pricing
  plan_count: 3
  slug: allsome-fulfillment-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: AllSome Rate Limits
  slug: allsome-fulfillment-rate-limits
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 17.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.22
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AllSome Domain Security
  slug: allsome-fulfillment-domain-security
  summary_line: TLSv1.3
slug: allsome-fulfillment
tags:
- Company
- E-Commerce
- Fulfillment
- Logistics
- Warehousing
- Shipping
- Malaysia
- Southeast Asia
website: https://www.allsome.io/
---
