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
    event_surface_described: documented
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
  score: 1.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://payform.me
- group: start
  title: ''
  type: Login
  url: https://app.payform.me/
- group: start
  title: ''
  type: SignUp
  url: https://payform.me/create
- group: commercial
  title: ''
  type: Pricing
  url: https://payform.me/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://payform.me/tutorials/
- group: company
  title: ''
  type: Blog
  url: https://payform.me/blog/
- group: operate
  title: ''
  type: Support
  url: https://payform.me/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://payform.me/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://payform.me/privacy-policy/
- group: build
  title: ''
  type: Integrations
  url: https://payform.me/integrations/
- group: design
  title: ''
  type: Webhooks
  url: https://payform.me/integrations/
- group: auth
  href: https://artifacts.apis.io/payform/security/payform-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payform-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/payform/llms/payform-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/payform-llms.txt
- group: commercial
  href: https://artifacts.apis.io/payform/terms/payform-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/payform-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/payform/privacy/payform-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/payform-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/payform/eligibility/payform-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/payform-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/payform/data-license/payform-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/payform-data-license.yml
created: '2026-07-17'
description: PayForm is a no-code payment form builder that lets creators and small businesses accept one-time and recurring credit-card payments without writing code. Users design customizable checkout forms with flexible fields, run recurring billing with trial periods and setup fees, and deliver digital content such as e-books, videos, and music through a members-only area. It supports 50+ currencies and 30+ languages, connects to the Stripe and PayPal payment gateways, and provides a subscriber self-service portal, Zapier automation to 2,000+ apps, and webhooks for custom integrations. Payform is a portfolio company of 500 Global.
image: https://payform.me/wp-content/themes/payform-new/assets/images/logo.svg
layout: provider
modified: '2026-07-20'
name: Payform
nav: Providers
network: true
overview: 'Payform is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Payment Forms, No-Code, and Recurring Billing.


  Payform''s developer surface includes signup flow, pricing, documentation, engineering blog, support, and 12 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 19.5
      score: 7.8
      weight: 0.15
    base: 19.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.75
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 7.1
  previous_composite: 17.7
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
screenshot: https://apis.io/screenshots/payform/payform-2026-08-07T191633.png
security:
- kind: domain-security
  name: Payform Domain Security
  slug: payform-domain-security
  summary_line: TLSv1.3
slug: payform
tags:
- Company
- Payments
- Payment Forms
- No-Code
- Recurring Billing
- Subscription
- Checkout
- Digital Content
- Software-as-a-Service
website: https://payform.me
---
