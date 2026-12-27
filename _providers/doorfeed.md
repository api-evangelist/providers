---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.doorfeed.com/blog
- group: company
  title: ''
  type: Website
  url: https://www.doorfeed.com
- group: start
  title: ''
  type: Login
  url: https://www.doorfeed.com/login
- group: operate
  title: ''
  type: Support
  url: https://www.doorfeed.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.doorfeed.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://doorfeed.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/doorfeed/well-known/doorfeed-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/doorfeed-well-known.yml
- group: auth
  href: https://artifacts.apis.io/doorfeed/well-known/doorfeed-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/doorfeed-security.txt
- group: auth
  href: https://artifacts.apis.io/doorfeed/security/doorfeed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doorfeed-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/doorfeed/security/doorfeed-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/doorfeed-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.doorfeed.com/security-policy
- group: commercial
  href: https://artifacts.apis.io/doorfeed/terms/doorfeed-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/doorfeed-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/doorfeed/privacy/doorfeed-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/doorfeed-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/doorfeed/eligibility/doorfeed-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/doorfeed-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/doorfeed/ai-preferences/doorfeed-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/doorfeed-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/doorfeed/data-license/doorfeed-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/doorfeed-data-license.yml
created: '2026-07-17'
description: DoorFeed is a technology-led residential real estate investment platform, founded in 2021 and headquartered in Paris, that helps institutional investors, funds, and family offices source and manage single-family rental portfolios at scale across the UK and France. The platform ingests roughly 150,000 new property listings and over 1,000,000 property images every day, structuring market data, comparable transactions, valuation signals, and energy-performance data into a single acquisition and asset-management workflow that takes investors from market screening to investment decision in minutes. DoorFeed is backed by HV Capital, Seedcamp, and Motive Partners. This profile was added to the API Evangelist network as a portfolio-company lead and enriched by the pipeline; DoorFeed publishes no public API or developer program at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/doorfeed.png
layout: provider
modified: '2026-10-06'
name: DoorFeed
nav: Providers
network: true
overview: 'DoorFeed is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, PropTech, Real Estate, and Investment.


  DoorFeed''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 15.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.82
  coverage:
    artifact_dirs: 10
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
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
    - united-kingdom-ireland
  previous_composite: 16.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/doorfeed/doorfeed-2026-07-25T212303.png
security:
- kind: domain-security
  name: DoorFeed Domain Security
  slug: doorfeed-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: DoorFeed Vulnerability Disclosure
  slug: doorfeed-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: doorfeed
tags:
- Company
- Fintech
- PropTech
- Real Estate
- Investment
- Residential
- Property Data
- France
- United Kingdom
website: https://www.doorfeed.com
---
