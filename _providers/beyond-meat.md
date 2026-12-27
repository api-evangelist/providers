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
  href: https://artifacts.apis.io/beyond-meat/security/beyond-meat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beyond-meat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.beyondmeat.com
- group: company
  title: ''
  type: Blog
  url: https://www.beyondmeat.com/en-US/newsroom/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.beyondmeat.com/en-US/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.beyondmeat.com/en-US/terms-of-use/
- group: other
  title: ''
  type: Products
  url: https://www.beyondmeat.com/en-US/products/
- group: learn
  title: ''
  type: Recipes
  url: https://www.beyondmeat.com/en-US/recipes/
- group: commercial
  href: https://artifacts.apis.io/beyond-meat/terms/beyond-meat-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beyond-meat-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beyond-meat/privacy/beyond-meat-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beyond-meat-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beyond-meat/eligibility/beyond-meat-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beyond-meat-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/beyond-meat/ai-preferences/beyond-meat-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/beyond-meat-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/beyond-meat/data-license/beyond-meat-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/beyond-meat-data-license.yml
created: '2026-07-17'
description: Beyond Meat, Inc. is a Los Angeles-based producer of plant-based meat substitutes founded in 2009 and publicly traded on Nasdaq (BYND). The company makes plant-protein versions of beef, pork, and poultry products, including the Beyond Burger, Beyond Sausage, Beyond Beef, and Beyond Chicken, distributed across grocery retail and foodservice channels worldwide. Beyond Meat operates as a consumer packaged-goods brand rather than a technology or developer-platform company; it publishes a marketing and e-commerce website, product and recipe catalogs, a newsroom, and an investor-relations presence, but does not offer a public developer API. This profile was surfaced as a portfolio company of Kleiner Perkins and Obvious Ventures and added to the API Evangelist network as a company record.
image: https://www.beyondmeat.com/en-US/icons/icon-512x512.png
layout: provider
modified: '2026-07-18'
name: Beyond Meat
nav: Providers
network: true
overview: 'Beyond Meat is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Food, Plant-Based, and Consumer Packaged Goods.


  Beyond Meat''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.0
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.0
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
screenshot: https://apis.io/screenshots/beyond-meat/beyond-meat-2026-07-25T202841.png
security:
- kind: domain-security
  name: Beyond Meat Domain Security
  slug: beyond-meat-domain-security
  summary_line: TLSv1.3 · DMARC
slug: beyond-meat
tags:
- Company
- Consumer
- Food
- Plant-Based
- Consumer Packaged Goods
- Sustainability
- Retail
- Food and Beverage
website: https://www.beyondmeat.com
---
