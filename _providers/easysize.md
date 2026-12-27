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
- description: Client-side JavaScript library that embeds the EasySize "Fit Quiz" size-recommendation widget on a merchant storefront. Loaded via a script tag from the EasySize web app CDN, it exposes a global EasyS
  name: EasySize Fit Quiz JavaScript Library
  slug: easysize-fit-quiz-javascript-library
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://easysize.me
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.easysize.me
- group: docs
  title: ''
  type: Documentation
  url: https://developers.easysize.me
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.easysize.me/easysize_library/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.easysize.me
- group: operate
  title: ''
  type: Support
  url: https://help.easysize.me
- group: company
  title: ''
  type: Blog
  url: https://www.easysize.me/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.easysize.me/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.easysize.me/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.easysize.me/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://apps.shopify.com/fit-quiz
- group: operate
  title: ''
  type: StatusPage
  url: https://easysize.statuspage.io
- group: design
  href: https://artifacts.apis.io/easysize/lifecycle/easysize-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/easysize-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/easysize/llms/easysize-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/easysize-llms.txt
- group: agent
  href: https://artifacts.apis.io/easysize/well-known/easysize-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/easysize-well-known.yml
- group: auth
  href: https://artifacts.apis.io/easysize/security/easysize-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/easysize-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/easysize/terms/easysize-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/easysize-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/easysize/privacy/easysize-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/easysize-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/easysize/eligibility/easysize-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/easysize-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/easysize/data-license/easysize-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/easysize-data-license.yml
created: '2026-07-17'
description: EasySize is an AI-powered size-recommendation platform for fashion e-commerce, marketed as "Fit Quiz." It helps clothing, footwear, sportswear, and swimwear retailers reduce returns and increase conversion by giving shoppers a personalized size recommendation without asking them for body measurements. EasySize ships as a native Shopify app and as a JavaScript library ("web app") that merchants embed on non-Shopify storefronts; the library is configured with a merchant-specific shop_id and product context and renders an in-page Fit Quiz widget. Merchants wire order-tracking and return-tracking events back to EasySize so the recommendation algorithm can learn, and can capture emails and drive personalized flows through a Klaviyo integration. EasySize supports 11+ languages with auto-detection, multiple size formats (UK/EU/US/international/custom), unisex and gender-aware logic, and additional fit/width/length recommendations. The company was a portfolio company of 500 Global.
image: https://cdn.prod.website-files.com/61fd2ddef6278cfc29072ae9/61fd48610cc67c01afaecfd3_easysize-logo.svg
layout: provider
modified: '2026-07-18'
name: EasySize
nav: Providers
network: true
overview: 'EasySize is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fashion, E-Commerce, Size Recommendation, and FIT.


  EasySize''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, signup flow, and 14 more developer resources.'
random_paper: 37
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 29.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.21
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 28.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/easysize/easysize-2026-07-25T212723.png
security:
- kind: domain-security
  name: EasySize Domain Security
  slug: easysize-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: easysize
tags:
- Company
- Fashion
- E-Commerce
- Size Recommendation
- FIT
- Retail
- Shopify
- Personalization
- Widgets
- JavaScript
website: https://easysize.me
---
