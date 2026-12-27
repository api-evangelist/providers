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
  href: https://artifacts.apis.io/borrowmydoggy/security/borrowmydoggy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/borrowmydoggy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://borrowmydoggy.com
- group: company
  title: ''
  type: Blog
  url: https://www.borrowmydoggy.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.borrowmydoggy.com/en
- group: commercial
  title: ''
  type: Pricing
  url: https://www.borrowmydoggy.com/membership
- group: start
  title: ''
  type: SignUp
  url: https://www.borrowmydoggy.com/signup
- group: start
  title: ''
  type: Login
  url: https://www.borrowmydoggy.com/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.borrowmydoggy.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.borrowmydoggy.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/borrowmydoggy/terms/borrowmydoggy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/borrowmydoggy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/borrowmydoggy/privacy/borrowmydoggy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/borrowmydoggy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/borrowmydoggy/eligibility/borrowmydoggy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/borrowmydoggy-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/borrowmydoggy/data-license/borrowmydoggy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/borrowmydoggy-data-license.yml
created: '2026-07-17'
description: BorrowMyDoggy is a UK-based platform that connects dog owners with trusted local borrowers for dog walking, sitting, boarding, and holiday care. Owners who cannot always be with their dog are matched with nearby dog lovers who want to spend time with a dog without the full-time commitment, so dogs get more walks, company, and care. Membership is free to join, with optional Premium tiers for owners and borrowers that unlock messaging, insurance cover, and a 24/7 vet line. The company operates a consumer web and mobile application built on Ruby on Rails; it does not currently publish a public developer API, SDKs, or developer documentation. This profile was surfaced as a portfolio company of 500 Global and enriched from public web surfaces.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/borrowmydoggy.png
layout: provider
modified: '2026-07-18'
name: BorrowMyDoggy
nav: Providers
network: true
overview: 'BorrowMyDoggy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pets, Dogs, Marketplace, and Consumer.


  BorrowMyDoggy''s developer surface includes engineering blog, support, pricing, signup flow, and 9 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 15.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.58
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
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
  previous_composite: 14.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/borrowmydoggy/borrowmydoggy-2026-07-25T203636.png
security:
- kind: domain-security
  name: BorrowMyDoggy Domain Security
  slug: borrowmydoggy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: borrowmydoggy
tags:
- Company
- Pets
- Dogs
- Marketplace
- Consumer
- Sharing Economy
- Community
- United Kingdom
website: https://borrowmydoggy.com
---
