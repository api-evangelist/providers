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
- group: company
  title: ''
  type: Website
  url: https://www.littlefreddie.com
- group: company
  title: ''
  type: Blog
  url: https://www.littlefreddie.com/parenting-hub
- group: operate
  title: ''
  type: Support
  url: https://www.littlefreddie.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.littlefreddie.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.littlefreddie.com/legal/terms-and-conditions
- group: auth
  href: https://artifacts.apis.io/little-freddie/security/little-freddie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/little-freddie-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/little-freddie/terms/little-freddie-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/little-freddie-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/little-freddie/privacy/little-freddie-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/little-freddie-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/little-freddie/eligibility/little-freddie-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/little-freddie-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/little-freddie/ai-preferences/little-freddie-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/little-freddie-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/little-freddie/data-license/little-freddie-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/little-freddie-data-license.yml
created: '2026-07-17'
description: Little Freddie (Sunny Fields Enterprise Ltd) is a UK-based organic baby and toddler food brand producing nutritious weaning products for infants from six months, developed with a paediatric dietitian to meet UK and EU baby-food guidelines. Its ranges include Greek-style yoghurts, Simply Fruit purees, Full of Veg meals, dairy-free alternatives, home-style meals and omega-3 "Good for Brains" options, sold through major UK retailers including Tesco, Sainsbury's, Asda, Morrisons, Co-op, Ocado, Booths and Spar. The company also runs a Parenting Hub with weaning, nutrition and parenting content. Surfaced as a portfolio company of Hillhouse; this profile currently exposes no public developer API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/little-freddie.png
layout: provider
modified: '2026-07-20'
name: Little Freddie
nav: Providers
network: true
overview: 'Little Freddie is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Baby Food, Organic Food, and Food and Beverage.


  Little Freddie''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.94
  coverage:
    artifact_dirs: 9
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 11.9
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
screenshot: https://apis.io/screenshots/little-freddie/little-freddie-2026-07-25T225343.png
security:
- kind: domain-security
  name: Little Freddie Domain Security
  slug: little-freddie-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: little-freddie
tags:
- Company
- Consumer
- Baby Food
- Organic Food
- Food and Beverage
- Consumer Packaged Goods
- Retail
- Parenting
website: https://www.littlefreddie.com
---
