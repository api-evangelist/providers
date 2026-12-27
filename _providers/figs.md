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
  href: https://artifacts.apis.io/figs/security/figs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/figs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wearfigs.com
- group: operate
  title: FIGS Help Center
  type: Support
  url: https://help.wearfigs.com/hc/en-us
- group: company
  title: FIGS Newsroom
  type: Blog
  url: https://www.wearfigs.com/pages/newsroom
- group: start
  title: ''
  type: Login
  url: https://www.wearfigs.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wearfigs.com/pages/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wearfigs.com/pages/privacy
- group: agent
  href: https://artifacts.apis.io/figs/llms/figs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/figs-llms.txt
- group: commercial
  href: https://artifacts.apis.io/figs/terms/figs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/figs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/figs/privacy/figs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/figs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/figs/eligibility/figs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/figs-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/figs/data-license/figs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/figs-data-license.yml
created: '2026-07-17'
description: 'FIGS, Inc. (NYSE: FIGS) is a founder-led, direct-to-consumer healthcare apparel and lifestyle brand founded in 2013 by Heather Hasson and Trina Spear and headquartered in Santa Monica, California. FIGS designs and sells premium scrubwear and non-scrubwear offerings — lab coats, underscrubs, outerwear, footwear, compression socks, loungewear, and accessories — directly to healthcare professionals through its Shopify-based online store at wearfigs.com. FIGS is a consumer e-commerce and retail brand with a customer help center and investor-relations presence; it publishes no public developer API, SDKs, or developer portal.'
image: https://cdn.shopify.com/s/files/1/0139/8942/files/figs_logo_64x64_1.png
layout: provider
modified: '2026-07-19'
name: FIGS
nav: Providers
network: true
overview: 'FIGS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Apparel, Medical, and E-Commerce.


  FIGS''s developer surface includes support, engineering blog, and 10 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.51
  coverage:
    artifact_dirs: 12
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/figs/figs-2026-07-25T214441.png
security:
- kind: domain-security
  name: FIGS Domain Security
  slug: figs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: figs
tags:
- Company
- Healthcare
- Apparel
- Medical
- E-Commerce
- Direct to Consumer
- Retail
- Consumer Goods
website: https://wearfigs.com
---
