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
  url: https://www.firstclub.site/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.firstclub.site/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.firstclub.site/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.firstclub.site/news
- group: auth
  href: https://artifacts.apis.io/first-club/security/first-club-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/first-club-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/first-club/terms/first-club-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/first-club-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/first-club/privacy/first-club-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/first-club-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/first-club/eligibility/first-club-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/first-club-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/first-club/ai-preferences/first-club-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/first-club-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/first-club/data-license/first-club-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/first-club-data-license.yml
created: '2026-07-17'
description: FirstClub is a member-exclusive quick-commerce grocery platform operating in Bengaluru and Hyderabad, India, delivering curated, quality-inspected groceries in as little as 30 minutes from physical "ClubHouses" rather than traditional dark stores. The company targets India's top-tier consumers with only trusted, tasted, and tested products, screening out a published list of banned ingredients across categories including fruits and vegetables, dairy and eggs, bakery, staples, kids nutrition, packaged foods, snacks and beverages, health supplements, and cleaning essentials. FirstClub also offers a subscription model, "FirstClub Mornings." Founded by ex-Flipkart executive Ayyappan R, the company is backed by Accel and RTP Global. It surfaces here as an API Evangelist network profile; FirstClub is a consumer mobile-app business and currently publishes no public developer API, SDK, or API documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/first-club.png
layout: provider
modified: '2026-07-19'
name: First Club
nav: Providers
network: true
overview: 'First Club is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Grocery, Quick Commerce, E-Commerce, and Delivery.


  First Club''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.51
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 10.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/first-club/first-club-2026-07-25T214559.png
security:
- kind: domain-security
  name: First Club Domain Security
  slug: first-club-domain-security
  summary_line: TLSv1.3
slug: first-club
tags:
- Company
- Grocery
- Quick Commerce
- E-Commerce
- Delivery
- Consumer
- India
- Retail
website: https://www.firstclub.site/
---
