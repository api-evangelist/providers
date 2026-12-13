---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 0
common:
- group: company
  title: ''
  type: Website
  url: https://thndr.app
- group: operate
  title: ''
  type: Support
  url: https://support.thndr.app/
- group: company
  title: ''
  type: Blog
  url: https://thndr.app/blogpost
- group: start
  title: ''
  type: Login
  url: https://web.thndr.app/account-access
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thndr.app/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thndr.app/wp-content/uploads/2025/03/Thndr-Terms-Conditions-V1.2.pdf
- group: commercial
  href: https://artifacts.apis.io/thndr/terms/thndr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thndr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thndr/privacy/thndr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/thndr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/thndr/eligibility/thndr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/thndr-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/thndr/ai-preferences/thndr-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/thndr-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/thndr/data-license/thndr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/thndr-data-license.yml
created: '2026-07-17'
description: Thndr is an Egyptian investment and brokerage mobile app that lets retail users open a regulated brokerage account and invest in Egyptian Exchange (EGX) stocks, US equities, mutual funds, ETFs, and IPOs from their phone. Founded in 2019 and headquartered in Cairo, Thndr is licensed by Egypt's Financial Regulatory Authority (FRA) and registered with the Egyptian Exchange as a brokerage, positioning itself as a low-cost, mobile-first gateway to the capital markets across Egypt and the wider MENA region. The company raised a $20M Series A in 2022 led by Tiger Global with participation from Prosus Ventures and others, and has been recognized among Forbes Middle East's top fintech companies. Thndr's product surface is a consumer investing app (iOS, Android, and a web account-access portal) with an educational Learn hub and a customer support center; as of this profile it publishes no public developer program, API documentation, or machine-readable API artifacts.
image: https://thndr.app/wp-content/uploads/2024/01/cropped-Thndr-Flag-black-192x192.png
layout: provider
modified: '2026-07-21'
name: Thndr
nav: Providers
network: true
overview: 'Thndr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Investing, Brokerage, and Stock Trading.


  Thndr''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 20.6
      score: 13.0
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.6
  coverage:
    artifact_dirs: 9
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
    - egypt
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - north-africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: never_enriched
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 13.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/thndr/thndr-2026-09-02T163549.png
slug: thndr
tags:
- Company
- Fintech
- Investing
- Brokerage
- Stock Trading
- Wealth Management
- Personal Finance
- Financial Services
- Egypt
- MENA
- Mobile App
website: https://thndr.app
---
