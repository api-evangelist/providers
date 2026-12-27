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
  type: Website
  url: https://portofmokha.com
- group: company
  title: ''
  type: Blog
  url: https://portofmokha.com/blogs/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://portofmokha.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://portofmokha.com/policies/privacy-policy
- group: auth
  href: https://artifacts.apis.io/port-of-mokha/security/port-of-mokha-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/port-of-mokha-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/port-of-mokha/terms/port-of-mokha-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/port-of-mokha-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/port-of-mokha/privacy/port-of-mokha-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/port-of-mokha-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/port-of-mokha/eligibility/port-of-mokha-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/port-of-mokha-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/port-of-mokha/ai-preferences/port-of-mokha-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/port-of-mokha-ai-preferences.yml
created: '2026-07-17'
description: Port of Mokha is a specialty coffee company founded by Mokhtar Alkhanshali that sources rare, high-scoring single-origin coffee from Yemen and brings it to the international specialty market. Known for record-setting Coffee Review scores and curated offerings such as the Timeless Mokha Blend and The Yemen Trilogy, it also runs a wholesale program and publishes brewing guides. The business operates as a direct-to-consumer Shopify storefront; it exposes no public API, developer portal, or technical documentation. This API Evangelist profile was surfaced as a 500 Global portfolio company and enriched as a retail (non-API) company record.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/port-of-mokha.png
layout: provider
modified: '2026-07-20'
name: Port of Mokha
nav: Providers
network: true
overview: 'Port of Mokha is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Coffee, Specialty Coffee, Food and Beverage, and E-Commerce.


  Port of Mokha''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 4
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
    artifact_dirs: 10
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
    - yemen
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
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
screenshot: https://apis.io/screenshots/port-of-mokha/port-of-mokha-2026-09-02T151758.png
security:
- kind: domain-security
  name: Port of Mokha Domain Security
  slug: port-of-mokha-domain-security
  summary_line: TLSv1.3 · HSTS
slug: port-of-mokha
tags:
- Company
- Coffee
- Specialty Coffee
- Food and Beverage
- E-Commerce
- Retail
- Shopify
- Yemen
website: https://portofmokha.com
---
