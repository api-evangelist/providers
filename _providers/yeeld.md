---
access_model:
  confidence: high
  label: Contact Sales
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - docs
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Real-time surcharge calculation API. The caller sends a base transaction amount and payment-method details (card brand and type) and receives the permitted surcharge amount, evaluated against U.S. sta
  name: Yeeld Surcharging API
  slug: yeeld
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/yeeld/plans/yeeld-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yeeld-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/yeeld/rate-limits/yeeld-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/yeeld-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/yeeld/finops/yeeld-finops.yml
  title: ''
  type: FinOps
  url: finops/yeeld-finops.yml
- group: company
  title: ''
  type: Website
  url: https://theyeeld.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.theyeeld.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.theyeeld.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.theyeeld.com/getting-started/overview
- group: operate
  title: ''
  type: Support
  url: https://theyeeld.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://theyeeld.com/products/yeeld-surcharging-for-stripe
- group: start
  title: ''
  type: SignUp
  url: https://theyeeld.com/yeeld-pay-signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://theyeeld.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://theyeeld.com/legal/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://theyeeld.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://theyeeld.com/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/theyeeld
- group: auth
  href: https://artifacts.apis.io/yeeld/security/yeeld-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yeeld-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/yeeld/llms/yeeld-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yeeld-llms.txt
- group: build
  href: https://artifacts.apis.io/yeeld/packages/yeeld-packages.yml
  title: ''
  type: Packages
  url: packages/yeeld-packages.yml
- group: design
  href: https://artifacts.apis.io/yeeld/components/yeeld-components.yml
  title: ''
  type: Components
  url: components/yeeld-components.yml
- group: commercial
  href: https://artifacts.apis.io/yeeld/terms/yeeld-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/yeeld-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/yeeld/privacy/yeeld-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/yeeld-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/yeeld/eligibility/yeeld-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/yeeld-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/yeeld/data-license/yeeld-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/yeeld-data-license.yml
created: '2025-02-21'
description: 'Yeeld builds credit-card surcharging infrastructure for merchants and platforms across the United States and Canada, and provides payments consulting and development services. The Yeeld Surcharging API is a real-time rules engine: a caller passes a transaction amount and payment-method details, and Yeeld returns the surcharge that jurisdictional law and Visa, Mastercard, American Express and Discover rules permit, or zero where surcharging is prohibited. Yeeld also ships a Stripe App Marketplace app for Stripe Checkout and Payment Links, and YeeldPay, a no-code branded hosted checkout. Founded by ex-Stripe staff and headquartered in Chicago, Illinois.'
finops:
- has_sources: false
  method: generated
  name: Yeeld Finops
  primary_unit: request
  service_category: API
  slug: yeeld-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/yeeld.png
layout: provider
modified: '2026-08-28'
name: Yeeld
nav: Providers
network: true
overview: 'Yeeld is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Surcharging, Credit Cards, Compliance, and Stripe.


  Yeeld''s developer surface includes documentation, getting-started guide, support, pricing, signup flow, engineering blog, and 17 more developer resources.'
plans:
- name: Yeeld Plans Pricing
  plan_count: 0
  slug: yeeld-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Yeeld Rate Limits
  slug: yeeld-rate-limits
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.55
      facet: regulatory
      mean: 19.5
      score: 23.2
      weight: 0.15
    base: 29.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.29
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 30.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 23.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/yeeld/yeeld-2026-06-20T201737.png
security:
- kind: authentication
  name: Yeeld Authentication
  slug: yeeld-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Yeeld Domain Security
  slug: yeeld-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: yeeld
tags:
- Payments
- Surcharging
- Credit Cards
- Compliance
- Stripe
- Checkout
- Fintech
- Payment Consulting
website: https://theyeeld.com/
---
