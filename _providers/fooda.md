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
  url: https://www.fooda.com
- group: company
  title: ''
  type: Blog
  url: https://www.fooda.com/blog
- group: operate
  title: ''
  type: Support
  url: https://foodacustomerhelp.atlassian.net/servicedesk/customer/portals
- group: start
  title: ''
  type: Login
  url: https://app.fooda.com/login
- group: start
  title: ''
  type: SignUp
  url: https://app.fooda.com/select_building
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fooda.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fooda.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/fooda/security/fooda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fooda-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/fooda/terms/fooda-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fooda-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fooda/privacy/fooda-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fooda-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fooda/eligibility/fooda-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fooda-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fooda/ai-preferences/fooda-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fooda-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fooda/data-license/fooda-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fooda-data-license.yml
created: '2026-07-17'
description: Fooda is a Chicago-based workplace food-service marketplace that brings meals from local, independent restaurants directly to corporate offices, hospitals, universities, retail locations, and distribution centers. Its technology-enabled platform runs restaurant popup dining events, employer-paid meal programs, contactless lunch delivery, event catering and boxed lunches, coffee, pantry, and micro-market services, plus full cafeteria replacement under the Orange by Fooda brand. Fooda works with 2,000+ restaurant partners and serves upwards of ten million meals per year, using AI predictive modeling and machine learning to match restaurants to locations and schedule thousands of events. Sibling brands include Foodsby and Fooda for Restaurants. Fooda is a 500 Global portfolio company. It publishes no public developer API or partner developer portal; this profile captures its public web presence and domain-security posture.
image: https://cdn.prod.website-files.com/67e1ba011ba9433457d0cd4f/69fdf2ad3135ee46147be99f_Fooda-Icon.png
layout: provider
modified: '2026-07-19'
name: FoodA
nav: Providers
network: true
overview: 'FoodA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, Food Service, Workplace, and Catering.


  FoodA''s developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.92
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.9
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
screenshot: https://apis.io/screenshots/fooda/fooda-2026-07-25T214916.png
security:
- kind: domain-security
  name: FoodA Domain Security
  slug: fooda-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fooda
tags:
- Company
- Food
- Food Service
- Workplace
- Catering
- Restaurant
- Corporate Dining
- Marketplace
website: https://www.fooda.com
---
