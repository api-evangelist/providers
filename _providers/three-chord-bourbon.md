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
  href: https://artifacts.apis.io/three-chord-bourbon/security/three-chord-bourbon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/three-chord-bourbon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://threechordbourbon.com/
- group: company
  title: ''
  type: About
  url: https://threechordbourbon.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://threechordbourbon.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://threechordbourbon.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://threechordbourbon.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://threechordbourbon.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/three-chord-bourbon/llms/three-chord-bourbon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/three-chord-bourbon-llms.txt
- group: commercial
  href: https://artifacts.apis.io/three-chord-bourbon/terms/three-chord-bourbon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/three-chord-bourbon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/three-chord-bourbon/eligibility/three-chord-bourbon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/three-chord-bourbon-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/three-chord-bourbon/ai-preferences/three-chord-bourbon-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/three-chord-bourbon-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/three-chord-bourbon/data-license/three-chord-bourbon-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/three-chord-bourbon-data-license.yml
coverage:
  checked: '2026-08-30'
  detail: Three Chord Bourbon, Inc. is a whiskey blending house selling bottled spirits through distributors and a WooCommerce/age-gated online store; every contract-discovery path returned a real 404 and the only machine-readable endpoint on the domain is the stock WordPress /wp-json/ index that ships with the CMS, not an API the company published.
  evidence:
  - status: 404
    url: https://threechordbourbon.com/openapi.json
  - status: 404
    url: https://threechordbourbon.com/.well-known/agent-card.json
  - status: 404
    url: https://threechordbourbon.com/.well-known/api-catalog
  - status: 404
    url: https://store.threechordbourbon.com/openapi.json
  - status: 307
    url: https://store.threechordbourbon.com/graphql
  - status: 200
    url: https://threechordbourbon.com/wp-json/
  reason: not-a-software-company
  state: none
created: '2026-08-30'
description: 'Three Chord Bourbon, Inc. is an American whiskey blending house founded in 2017 by Rock & Roll Hall of Fame guitarist, producer and songwriter Neil Giraldo, who serves as founder, creative director and chairman. The company blends straight bourbon whiskeys aged a minimum of four years using a proprietary process it calls "Perfectly Tuned Taste," and has extended the line into rye and cask-finished expressions including a pinot noir cask finish and the Amplify rye. Product is co-packed at Ugly Dog Distillery in Chelsea, Michigan, and the corporate office is in Clarence, New York. The brand sells through wholesale distribution and a direct-to-consumer online store at store.threechordbourbon.com. It is a consumer packaged goods company: it publishes no developer portal, no API documentation, no SDKs and no machine-readable API contract of any kind.'
image: https://threechordbourbon.com/wp-content/uploads/3Chord-record-logo-cream.svg
layout: provider
modified: '2026-08-30'
name: Three Chord Bourbon
nav: Providers
network: true
overview: 'Three Chord Bourbon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Packaged Goods, Food and Beverage, Alcoholic Beverages, and Whiskey.


  Three Chord Bourbon''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.75
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/three-chord-bourbon/three-chord-bourbon-2026-09-02T163618.png
security:
- kind: domain-security
  name: Three Chord Bourbon Domain Security
  slug: three-chord-bourbon-domain-security
  summary_line: TLSv1.3 · HSTS
slug: three-chord-bourbon
tags:
- Company
- Consumer Packaged Goods
- Food and Beverage
- Alcoholic Beverages
- Whiskey
- Bourbon
- Spirits
- Retail
- E-Commerce
- Direct to Consumer
website: https://threechordbourbon.com/
---
