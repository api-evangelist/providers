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
  type: BlogRSS
  url: https://nottipetfood.com/blogs/news.atom
- group: auth
  href: https://artifacts.apis.io/notti/security/notti-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/notti-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nottipetfood.com
- group: company
  title: ''
  type: Blog
  url: https://nottipetfood.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://nottipetfood.com/pages/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nottipetfood.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nottipetfood.com/policies/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/notti/terms/notti-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/notti-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/notti/privacy/notti-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/notti-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/notti/eligibility/notti-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/notti-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/notti/ai-preferences/notti-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/notti-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/notti/data-license/notti-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/notti-data-license.yml
created: '2026-07-17'
description: Notti (Notti Pet Food) is a Malaysian pet-nutrition startup selling premium slow-baked kibble, treats, and supplements for dogs (Wou Wou) and cats (Mau Mau) direct-to-consumer through a Shopify storefront. Formulations emphasise ">=80% fresh meat", low-temperature slow-baking to preserve nutrients, no meat meal or by-products, and AAFCO-compliant nutrition with no chemical preservatives. The company is seed-funded, has been covered by Malaysian business press (The Edge, The Star, Business Today, Free Malaysia Today), and is tracked here as a 500 Global portfolio company. Notti operates as a consumer e-commerce and retail brand and publishes no developer API, documentation, or technical integration surface.
image: https://nottipetfood.com/cdn/shop/files/Asset_1_2x_53387d4e-a003-4f23-a48b-d82939325abe.png
layout: provider
modified: '2026-10-06'
name: Notti
nav: Providers
network: true
overview: 'Notti is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pet Food, Pet Nutrition, Consumer Packaged Goods, and Direct to Consumer.


  Notti''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.5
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - malaysia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 12.5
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
screenshot: https://apis.io/screenshots/notti/notti-2026-08-07T185600.png
security:
- kind: domain-security
  name: Notti Domain Security
  slug: notti-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: notti
tags:
- Company
- Pet Food
- Pet Nutrition
- Consumer Packaged Goods
- Direct to Consumer
- E-Commerce
- Pets
- Malaysia
website: https://nottipetfood.com
---
