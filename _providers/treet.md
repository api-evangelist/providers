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
  href: https://artifacts.apis.io/treet/security/treet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/treet-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/treet/well-known/treet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/treet-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://treet.co/
- group: company
  title: ''
  type: Blog
  url: https://www.treet.co/blog
- group: build
  title: ''
  type: Integrations
  url: https://www.treet.co/integrations
- group: operate
  title: ''
  type: Support
  url: https://www.treet.co/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.treet.co/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.treet.co/legal
- group: other
  title: ''
  type: ShopifyApp
  url: https://apps.shopify.com/the-dibz
- group: other
  href: https://artifacts.apis.io/treet/privacy/treet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/treet-privacy-policy.yml
created: '2026-07-17'
description: 'Treet is a branded recommerce (resale) platform that lets e-commerce brands run their own secondhand marketplaces. Founded in 2021 by marketplace veterans Jake Disraeli and Sonia Yang (formerly of Indiegogo and Airbnb), Treet powers resale for 250+ global brands through four stackable programs: Peer-to-Peer (customers buy and sell from each other for cash or brand credit), Trade-In, Off-Price liquidation of excess inventory, and Returns rerouting. Treet integrates into a brand''s existing commerce stack — Shopify, Adobe Commerce, BigCommerce, WooCommerce and Salesforce Commerce, plus logistics (ShipHero, ShipBob), marketing/loyalty (Klaviyo, Yotpo, LoyaltyLion) and returns (Loop, Happy Returns) partners via its "Infinite Integrations" platform. Treet is an API consumer rather than an API producer: it publishes no public developer API, API documentation, developer portal, SDKs or webhooks of its own, and delivers to brands as a managed SaaS and Shopify app. Backed by Two Sigma
  Ventures and Techstars.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/treet.png
layout: provider
modified: '2026-07-21'
name: Treet
nav: Providers
network: true
overview: 'Treet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recommerce, Resale, E-Commerce, and Marketplace.


  Treet''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.4
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/treet/treet-2026-09-02T164219.png
security:
- kind: domain-security
  name: Treet Domain Security
  slug: treet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: treet
tags:
- Company
- Recommerce
- Resale
- E-Commerce
- Marketplace
- Sustainability
- Shopify
- Retail
website: https://treet.co/
---
