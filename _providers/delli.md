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
  url: https://delli.market/
- group: company
  title: ''
  type: About
  url: https://delli.market/pages/about-delli
- group: operate
  title: ''
  type: Support
  url: https://delli.market/pages/contact
- group: company
  title: ''
  type: Blog
  url: https://delli.market/blogs/news
- group: start
  title: ''
  type: SignUp
  url: https://delli.market/account/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://delli.market/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://delli.market/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/delli/well-known/delli-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/delli-well-known.yml
- group: auth
  href: https://artifacts.apis.io/delli/security/delli-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/delli-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/delli/llms/delli-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/delli-llms.txt
- group: commercial
  href: https://artifacts.apis.io/delli/terms/delli-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/delli-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/delli/privacy/delli-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/delli-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/delli/eligibility/delli-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/delli-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/delli/ai-preferences/delli-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/delli-ai-preferences.yml
created: '2026-07-17'
description: DELLI is a UK online marketplace for independent food and drink makers, founded in 2022 by Depop founder Simon Beckerman with co-founder Marie Petrovicka. Often described as "the Depop for food," DELLI curates niche and small-batch products — snacks, sauces and condiments, pantry staples, drinks, alcohol, sweets and lifestyle goods — from micro-bakers, picklers, olive-oil producers and drink makers, and sells them to consumers, in part through a drop-style release model. The platform has since evolved into an AI-powered companion for makers and retailers, adding tools that cut the operational overhead of running a small food business. DELLI is backed by Balderton Capital and HV Capital, the original investors in Depop. The storefront runs on Shopify; DELLI publishes no first-party developer API at this time.
image: https://www.delli.market/cdn/shop/files/DELLI_LOGO_f77d7743-fe15-439d-9fa8-3754d42462a6.svg?height=628&pad_color=ffffff&v=1764773785&width=1200
layout: provider
modified: '2026-07-18'
name: DELLI
nav: Providers
network: true
overview: 'DELLI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Food and Beverage, E-Commerce, and Consumer.


  DELLI''s developer surface includes support, engineering blog, signup flow, and 11 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.37
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/delli/delli-2026-08-07T164300.png
security:
- kind: domain-security
  name: DELLI Domain Security
  slug: delli-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: delli
tags:
- Company
- Marketplace
- Food and Beverage
- E-Commerce
- Consumer
- Independent Makers
- Food Tech
- Shopify
website: https://delli.market/
---
