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
- description: 'Product and price data API marketed by Pricerunner for retailers and businesses: product search, competitor analysis, market trend identification, price history and automatic price matching across rou'
  name: Pricerunner API
  slug: pricerunner-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.pricerunner.com/blog
- group: company
  title: ''
  type: Website
  url: https://www.pricerunner.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.pricerunner.com/register/api
- group: start
  title: ''
  type: SignUp
  url: https://www.pricerunner.com/register/merchant
- group: operate
  title: ''
  type: Support
  url: https://www.pricerunner.com/info/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pricerunner.com/info/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pricerunner.com/info/terms
- group: auth
  href: https://artifacts.apis.io/pricerunner/security/pricerunner-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pricerunner-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/pricerunner/terms/pricerunner-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pricerunner-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pricerunner/privacy/pricerunner-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pricerunner-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pricerunner/eligibility/pricerunner-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pricerunner-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pricerunner/ai-preferences/pricerunner-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pricerunner-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pricerunner/data-license/pricerunner-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pricerunner-data-license.yml
created: '2026-07-17'
description: Pricerunner is a product price-comparison platform founded in 1999 and owned by Klarna since 2022 (operated by Klarna Technologies AB). It helps shoppers compare prices and products across thousands of retailers in 13 countries (Sweden, Denmark, the UK, Norway, USA, Germany, Austria, Finland, France, Ireland, Italy, the Netherlands and Spain). Pricerunner markets a product-and-price-data API for retailers and businesses covering product search, competitor analysis, price history and automatic price matching across roughly 126 million daily-updated prices, but access is gated behind a sales contact form, with no public developer documentation, OpenAPI specification, or self-serve onboarding published.
image: https://owp.klarna.com/images/assets/library/illustrations/b2b/signup/pr-emblem.png
layout: provider
modified: '2026-10-06'
name: Pricerunner
nav: Providers
network: true
overview: 'Pricerunner is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Price Comparison, E-Commerce, and Shopping.


  Pricerunner''s developer surface includes engineering blog, signup flow, support, and 10 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 17.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.01
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 17.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pricerunner/pricerunner-2026-10-11T192220.png
security:
- kind: domain-security
  name: Pricerunner Domain Security
  slug: pricerunner-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pricerunner
tags:
- Company
- Consumer
- Price Comparison
- E-Commerce
- Shopping
- Product Data
- Retail
- Klarna
website: https://www.pricerunner.com
---
