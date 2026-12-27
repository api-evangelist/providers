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
  url: https://telgani.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.telgani.com/en/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.telgani.com/en/terms
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/us/app/telgani-rent-a-car/id1377706766
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=com.telgani
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/telgani
- group: auth
  href: https://artifacts.apis.io/telgani/security/telgani-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/telgani-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/telgani/terms/telgani-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/telgani-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/telgani/privacy/telgani-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/telgani-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/telgani/eligibility/telgani-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/telgani-eligibility.yml
created: '2026-07-17'
description: Telgani is an app-based car rental aggregator founded in 2018 and headquartered in Riyadh, Saudi Arabia. Its consumer iOS and Android apps let users compare prices and book cars from more than 50 partner rental companies with over 500 branches across the Kingdom, offering doorstep delivery, airport pickup, and daily, monthly, or yearly rentals. Backed by 500 Global, Impact46, and Elm, Telgani has raised roughly $8.5M across a seed round, a 2021 pre-Series A, and a 2023 Series A. Telgani operates as a consumer mobile marketplace and does not publish a public developer API program; this profile captures its public web properties (homepage, privacy policy, terms of service) and its domain security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/telgani.png
layout: provider
modified: '2026-07-21'
name: Telgani
nav: Providers
network: true
overview: Telgani is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Car Rental, Mobility, Marketplace, and Travel.
random_paper: 20
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 10.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.37
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 9.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/telgani/telgani-2026-09-02T162739.png
security:
- kind: domain-security
  name: Telgani Domain Security
  slug: telgani-domain-security
  summary_line: TLSv1.3 · DMARC
slug: telgani
tags:
- Company
- Car Rental
- Mobility
- Marketplace
- Travel
- Transportation
- Saudi Arabia
- Consumer App
website: https://telgani.com
---
