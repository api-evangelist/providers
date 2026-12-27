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
  href: https://artifacts.apis.io/smilobaby/security/smilobaby-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smilobaby-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smilobaby.com
- group: operate
  title: ''
  type: Support
  url: https://www.smilobaby.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smilobaby.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.smilobaby.com/terms-of-use/
- group: commercial
  href: https://artifacts.apis.io/smilobaby/terms/smilobaby-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/smilobaby-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/smilobaby/privacy/smilobaby-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/smilobaby-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/smilobaby/eligibility/smilobaby-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/smilobaby-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/smilobaby/ai-preferences/smilobaby-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/smilobaby-ai-preferences.yml
created: '2026-07-17'
description: 'Smilo (Smilobaby) is a direct-to-consumer baby and toddler products brand founded in 2016 and based in Boston, backed by Norwest Venture Partners. Products are developed by doctors, scientists and engineers and sold direct via smilobaby.com, spanning bottle feeding, pacifiers and teethers, pregnancy and nursing, nursery, mealtime and bath. Its hero products are a pediatric-dentist-designed pacifier that supports a baby''s developing palate and a patented-nipple bottle with an extra-sensitive vent that simulates breastfeeding. This is a consumer e-commerce retail brand: it publishes no public developer API, developer portal, or OpenAPI, so the enrichment pass records identity and domain-security posture only.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/smilobaby.png
layout: provider
modified: '2026-07-21'
name: Smilobaby
nav: Providers
network: true
overview: 'Smilobaby is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Baby Products, Consumer, E-Commerce, and Retail.


  Smilobaby''s developer surface includes support and 8 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 10.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.88
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.9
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
screenshot: https://apis.io/screenshots/smilobaby/smilobaby-2026-09-02T155945.png
security:
- kind: domain-security
  name: Smilobaby Domain Security
  slug: smilobaby-domain-security
  summary_line: TLSv1.3 · DMARC
slug: smilobaby
tags:
- Company
- Baby Products
- Consumer
- E-Commerce
- Retail
- Parenting
- Direct to Consumer
website: https://smilobaby.com
---
