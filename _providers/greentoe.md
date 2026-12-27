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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.greentoe.com/press
- group: auth
  href: https://artifacts.apis.io/greentoe/security/greentoe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greentoe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://greentoe.com
- group: operate
  title: ''
  type: Support
  url: https://www.greentoe.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.greentoe.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.greentoe.com/privacy
- group: commercial
  href: https://artifacts.apis.io/greentoe/terms/greentoe-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/greentoe-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/greentoe/privacy/greentoe-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/greentoe-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/greentoe/eligibility/greentoe-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/greentoe-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/greentoe/ai-preferences/greentoe-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/greentoe-ai-preferences.yml
created: '2026-07-17'
description: Greentoe is a name-your-price e-commerce marketplace where shoppers make an offer on brand-new electronics, cameras, TVs and home theater, appliances, baby gear, watches, and optics, and manufacturer-authorized retailers compete to fulfill the order at the buyer's price. Built to bring the negotiation model of big-ticket purchases online, Greentoe reports more than $100M saved by its customers, backs every order with manufacturer warranties and a 30-day return policy, and is backed by 500 Global and Y Combinator. Greentoe operates as a consumer-facing web application and does not currently publish a public developer API; this profile captures its public web and security surface for the API Evangelist network.
image: https://d3mv25xx38w2jn.cloudfront.net/greentoe_profile_big_1200x630.jpg
layout: provider
modified: '2026-10-06'
name: Greentoe
nav: Providers
network: true
overview: 'Greentoe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Retail, Marketplace, and Consumer.


  Greentoe''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.19
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/greentoe/greentoe-2026-07-25T220322.png
security:
- kind: domain-security
  name: Greentoe Domain Security
  slug: greentoe-domain-security
  summary_line: TLSv1.3 · DMARC
slug: greentoe
tags:
- Company
- E-Commerce
- Retail
- Marketplace
- Consumer
- Electronics
- Price Negotiation
- Shopping
website: https://greentoe.com
---
