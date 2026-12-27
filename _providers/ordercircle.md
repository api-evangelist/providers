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
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://ordercircle.com
- group: commercial
  title: ''
  type: Pricing
  url: https://ordercircle.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://ordercircle.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://ordercircle.com/contact-us/
- group: start
  title: ''
  type: SignUp
  url: https://app.v2.ordercircle.com/signup/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ordercircle.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ordercircle.com/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://ordercircle.com/integrations
- group: agent
  href: https://artifacts.apis.io/ordercircle/llms/ordercircle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ordercircle-llms.txt
- group: auth
  href: https://artifacts.apis.io/ordercircle/security/ordercircle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ordercircle-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ordercircle/terms/ordercircle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ordercircle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ordercircle/privacy/ordercircle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ordercircle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ordercircle/eligibility/ordercircle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ordercircle-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ordercircle/ai-preferences/ordercircle-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ordercircle-ai-preferences.yml
created: '2026-07-17'
description: OrderCircle is a B2B wholesale order management software platform, founded in 2015 in San Francisco, that gives fast-growing brands one system to automate wholesale orders, track inventory in real time, generate invoices, and run a self-service B2B eCommerce portal for their buyers. It targets wholesale operations in apparel, coffee, jewelry, food and beverage, hemp, vape, and CBD, and connects to existing tools through pre-built integrations with Shopify, WooCommerce, QuickBooks, Xero, ShipStation, Stripe, Square, PayPal PayFlow, and Authorize.Net. OrderCircle does not currently publish a public developer API, developer portal, or API documentation; its programmatic surface is limited to its packaged third-party integrations. This profile was seeded as a 500 Global portfolio lead and enriched from the company's public web presence.
image: https://cdn.prod.website-files.com/6847ff9ebc5f3be44889660e/68481ce30b520382420a997e_Logo.png
layout: provider
modified: '2026-07-20'
name: OrderCircle
nav: Providers
network: true
overview: 'OrderCircle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, B2B, Wholesale, E-Commerce, and Order Management.


  OrderCircle''s developer surface includes pricing, engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 19.5
      score: 7.8
      weight: 0.15
    base: 14.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.85
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ordercircle/ordercircle-2026-08-07T190904.png
security:
- kind: domain-security
  name: OrderCircle Domain Security
  slug: ordercircle-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ordercircle
tags:
- Company
- B2B
- Wholesale
- E-Commerce
- Order Management
- Inventory
- Invoicing
- Payments
website: https://ordercircle.com
---
