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
- group: auth
  href: https://artifacts.apis.io/in-your-shoe/security/in-your-shoe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/in-your-shoe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inyourshoe.com
- group: company
  title: ''
  type: About
  url: https://inyourshoe.com/pages/about-us
- group: company
  title: ''
  type: Blog
  url: https://inyourshoe.com/blogs/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inyourshoe.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inyourshoe.com/policies/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/in-your-shoe/terms/in-your-shoe-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/in-your-shoe-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/in-your-shoe/privacy/in-your-shoe-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/in-your-shoe-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/in-your-shoe/eligibility/in-your-shoe-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/in-your-shoe-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/in-your-shoe/ai-preferences/in-your-shoe-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/in-your-shoe-ai-preferences.yml
created: '2026-07-17'
description: In Your Shoe is an Egyptian streetwear and apparel brand, founded in 2018 and based in Cairo, Egypt, that designs and sells playful, statement-driven ready-to-wear pieces — oversized and boxy tees, shirts, jeans, jorts, loungewear, kids' lines, and accessories — letting Millennials and Gen-Z express themselves through high-quality, self-expressive fashion. The company sells direct-to-consumer through a Shopify storefront and is backed by 500 Global and the Misk 500 MENA Accelerator. It publishes no first-party developer API, SDK, or documentation surface; this profile captures its identity and public web properties for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/in-your-shoe.png
layout: provider
modified: '2026-07-19'
name: In Your Shoe
nav: Providers
network: true
overview: 'In Your Shoe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Apparel, Streetwear, Fashion, and E-Commerce.


  In Your Shoe''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 39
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - egypt
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - north-africa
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
screenshot: https://apis.io/screenshots/in-your-shoe/in-your-shoe-2026-08-07T170650.png
security:
- kind: domain-security
  name: In Your Shoe Domain Security
  slug: in-your-shoe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: in-your-shoe
tags:
- Company
- Apparel
- Streetwear
- Fashion
- E-Commerce
- Retail
- Direct to Consumer
- Consumer Goods
- Egypt
website: https://inyourshoe.com
---
