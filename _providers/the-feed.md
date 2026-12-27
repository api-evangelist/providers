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
- group: auth
  href: https://artifacts.apis.io/the-feed/security/the-feed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-feed-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/the-feed/llms/the-feed-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-feed-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://thefeed.com/insider
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thefeed.com/page/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thefeed.com/page/terms
- group: company
  title: ''
  type: Website
  url: https://thefeed.com
- group: commercial
  href: https://artifacts.apis.io/the-feed/terms/the-feed-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/the-feed-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/the-feed/privacy/the-feed-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/the-feed-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/the-feed/eligibility/the-feed-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/the-feed-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/the-feed/ai-preferences/the-feed-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/the-feed-ai-preferences.yml
created: '2026-07-17'
description: The Feed is an online sports nutrition store for endurance athletes, stocking products from more than 300 brands across fuel, hydration, supplements, and recovery. Founded by Matt Johnson while managing a Tour de France cycling team, it sells gels, chews, and drink mixes as single servings so athletes can test products without committing to full boxes, offers AutoShip subscriptions and a Feed First membership, and is the official nutrition partner of USA Triathlon. The company builds personalized fueling plans around before/during/after-workout nutrition, tested with input from over 200,000 athletes. It is a consumer e-commerce brand (Shopify storefront) with no public developer API; its machine-readable surfaces are a published llms.txt and a Google Merchant product feed.
image: https://cdn.shopify.com/s/files/1/1515/2714/files/homepage_og_1200x630.png?v=1727115010
layout: provider
modified: '2026-07-21'
name: The Feed
nav: Providers
network: true
overview: 'The Feed is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Sports Nutrition, E-Commerce, and Endurance Sports.


  The Feed''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.14
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.1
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
screenshot: https://apis.io/screenshots/the-feed/the-feed-2026-09-02T163346.png
security:
- kind: domain-security
  name: The Feed Domain Security
  slug: the-feed-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: the-feed
tags:
- Company
- Consumer
- Sports Nutrition
- E-Commerce
- Endurance Sports
- Hydration
- Supplements
- Subscription
website: https://thefeed.com
---
