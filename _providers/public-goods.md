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
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://publicgoods.com
- group: operate
  title: ''
  type: Support
  url: https://publicgoods.com/pages/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://publicgoods.com/pages/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://publicgoods.com/pages/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://publicgoods.com/pages/privacy-policy
- group: auth
  href: https://artifacts.apis.io/public-goods/security/public-goods-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/public-goods-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/public-goods/terms/public-goods-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/public-goods-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/public-goods/privacy/public-goods-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/public-goods-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/public-goods/eligibility/public-goods-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/public-goods-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/public-goods/ai-preferences/public-goods-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/public-goods-ai-preferences.yml
created: '2026-07-17'
description: Public Goods is a direct-to-consumer e-commerce retailer selling household essentials, personal care, and home products under its own private label, with an emphasis on natural formulations, simplified ingredient lists, minimalist packaging, and sustainable sourcing. The company operates a membership model (an annual fee unlocking member pricing, free shipping, and store credit) and a wholesale channel. It was surfaced as a portfolio company of 500 Global and added to the API Evangelist network. As a consumer retail brand it publishes no developer API, SDK, or technical documentation surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/public-goods.png
layout: provider
modified: '2026-07-20'
name: Public Goods
nav: Providers
network: true
overview: 'Public Goods is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Retail, Consumer Goods, and Household.


  Public Goods'' developer surface includes support and 9 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.78
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/public-goods/public-goods-2026-09-02T152313.png
security:
- kind: domain-security
  name: Public Goods Domain Security
  slug: public-goods-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: public-goods
tags:
- Company
- E-Commerce
- Retail
- Consumer Goods
- Household
- Personal Care
- Sustainability
- Direct to Consumer
website: https://publicgoods.com
---
