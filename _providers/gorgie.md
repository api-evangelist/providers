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
  url: https://getgorgie.com/
- group: operate
  title: ''
  type: Support
  url: https://getgorgie.com/pages/faqs
- group: commercial
  title: ''
  type: Pricing
  url: https://getgorgie.com/collections/shop-all
- group: start
  title: ''
  type: SignUp
  url: https://getgorgie.com/account/register
- group: start
  title: ''
  type: Login
  url: https://getgorgie.com/account/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getgorgie.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getgorgie.com/policies/terms-of-service
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/getgorgie/
- group: auth
  href: https://artifacts.apis.io/gorgie/security/gorgie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gorgie-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/gorgie/terms/gorgie-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gorgie-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gorgie/privacy/gorgie-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gorgie-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gorgie/eligibility/gorgie-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gorgie-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gorgie/ai-preferences/gorgie-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gorgie-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gorgie/data-license/gorgie-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gorgie-data-license.yml
created: '2026-07-17'
description: GORGIE is a direct-to-consumer beverage brand making a sparkling, zero-sugar energy drink with functional benefits from green tea, natural flavors, Biotin, B Vitamins, and L-Theanine — only 5 calories, no preservatives. Built by a women-led team on a mission to make wellness fun, GORGIE sells its variety of flavors through a Shopify-powered online store at getgorgie.com and on retail shelves including Target, supported by a store locator, wholesale program, and an Instagram/TikTok community. It was surfaced as a portfolio company of ggv-capital and added to the API Evangelist network. As a consumer packaged goods brand it exposes an ecommerce storefront and customer-account surface rather than a public developer API.
image: https://getgorgie.com/cdn/shop/files/Social_Sharing.png?v=1672370132
layout: provider
modified: '2026-07-19'
name: GORGIE
nav: Providers
network: true
overview: 'GORGIE is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Consumer Packaged Goods, Energy Drink, and Beverages.


  GORGIE''s developer surface includes support, pricing, signup flow, and 11 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 16.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.94
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gorgie/gorgie-2026-08-07T165808.png
security:
- kind: domain-security
  name: GORGIE Domain Security
  slug: gorgie-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gorgie
tags:
- Company
- Consumer
- Consumer Packaged Goods
- Energy Drink
- Beverages
- Wellness
- E-Commerce
- Direct to Consumer
website: https://getgorgie.com/
---
