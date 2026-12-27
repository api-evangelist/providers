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
  href: https://artifacts.apis.io/firsty/security/firsty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firsty-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://firsty.app
- group: company
  title: ''
  type: About
  url: https://firsty.app/about-us
- group: commercial
  title: ''
  type: Pricing
  url: https://firsty.app/plans/classic
- group: operate
  title: ''
  type: Support
  url: https://firsty.app/help
- group: company
  title: ''
  type: Blog
  url: https://firsty.app/the-wanderer
- group: commercial
  title: ''
  type: TermsOfService
  url: https://firsty.app/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://firsty.app/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/firsty/terms/firsty-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/firsty-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/firsty/privacy/firsty-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/firsty-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/firsty/eligibility/firsty-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/firsty-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/firsty/ai-preferences/firsty-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/firsty-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/firsty/data-license/firsty-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/firsty-data-license.yml
created: '2026-07-17'
description: Firsty is an Amsterdam-based eSIM and mobile connectivity provider founded in 2023 that positions internet access as a basic human right. Its consumer app delivers free, ad-supported global data alongside affordable Classic (pay-per-GB) and Unlimited (daily/monthly) plans, plus international calling, across 170+ countries with automatic connection to the best available network and no physical SIM required. Firsty has surpassed one million users and lists partnerships with brands including Uber, Grab, Mastercard, KBC and Belfius. Backed by Speedinvest, it is a consumer travel-connectivity app with no public developer API or programmatic surface at this time.
image: https://firsty.app/press-kit
layout: provider
modified: '2026-07-19'
name: Firsty
nav: Providers
network: true
overview: 'Firsty is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, eSIM, Mobile, Connectivity, and Telecommunications.


  Firsty''s developer surface includes pricing, support, engineering blog, and 10 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.39
      facet: regulatory
      mean: 20.4
      score: 11.1
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.63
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
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/firsty/firsty-2026-07-25T214624.png
security:
- kind: domain-security
  name: Firsty Domain Security
  slug: firsty-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: firsty
tags:
- Company
- eSIM
- Mobile
- Connectivity
- Telecommunications
- Travel
- Roaming
- Data
- Consumer
website: https://firsty.app
---
