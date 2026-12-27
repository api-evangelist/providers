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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/tab/security/tab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tab-domain-security.yml
- group: company
  title: Tab
  type: Website
  url: https://www.tab.travel
- group: start
  title: Tab for Business
  type: DeveloperPortal
  url: https://business.tab.travel
- group: commercial
  title: Pricing
  type: Pricing
  url: https://business.tab.travel/pricing
- group: start
  title: Sign Up
  type: SignUp
  url: https://signup.tab.travel/
- group: company
  title: Blog
  type: Blog
  url: https://business.tab.travel/blog
- group: commercial
  title: Terms & Conditions
  type: TermsOfService
  url: https://book.tab.travel/terms
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://book.tab.travel/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/tab/terms/tab-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tab-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tab/privacy/tab-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tab-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tab/eligibility/tab-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tab-eligibility.yml
created: '2026-07-17'
description: Tab (tab.travel) is a London-based payment platform built specifically for independent tourism and hospitality businesses — hotels, hostels, tour operators, retreat centers and activity providers. It lets these merchants take card payments wherever their guests are, from in-advance deposits and online booking pages to in-person, on-the-move transactions via a mobile app, and to plug into an existing booking engine, PMS or OTA ecosystem. Tab natively handles 140+ currencies, pays out weekly in the merchant's local currency, and advertises transparent pricing from 2.9% per transaction with no hidden fees. Founded in 2015 by Mark Datta and backed by Y Combinator (W2015), Tab also operates a consumer-facing social-commerce guide for discovering and booking travel. This profile is maintained by the API Evangelist network; Tab does not currently publish a public developer API, SDKs or API documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tab.png
layout: provider
modified: '2026-07-21'
name: Tab
nav: Providers
network: true
overview: 'Tab is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Travel, Tourism, and Hospitality.


  Tab''s developer surface includes pricing, signup flow, engineering blog, and 8 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.46
      facet: regulatory
      mean: 19.5
      score: 3.1
      weight: 0.15
    base: 10.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.5
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 8.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tab/tab-2026-09-02T161703.png
security:
- kind: domain-security
  name: Tab Domain Security
  slug: tab-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tab
tags:
- Company
- Payments
- Travel
- Tourism
- Hospitality
- Fintech
- Marketplace
- Booking
website: https://www.tab.travel
---
