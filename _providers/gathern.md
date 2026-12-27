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
  url: https://gathern.co/en
- group: company
  title: ''
  type: Blog
  url: https://blog.gathern.co/
- group: operate
  title: ''
  type: HelpCenter
  url: https://gathern.co/en/faqs/customer
- group: start
  title: ''
  type: SignUp
  url: https://gathern.co/en/join
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gathern.co/en/page/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gathern.co/en/page/privacy
- group: auth
  href: https://artifacts.apis.io/gathern/security/gathern-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gathern-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/gathern/terms/gathern-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gathern-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gathern/privacy/gathern-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gathern-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gathern/eligibility/gathern-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gathern-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/gathern/data-license/gathern-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gathern-data-license.yml
created: '2026-07-17'
description: Gathern (جاذر) is the first licensed peer-to-peer vacation-rental marketplace in Saudi Arabia, founded in Riyadh in 2016 and licensed by the Saudi Ministry of Tourism. Through its iOS, Android, and web apps, travelers book short-term private accommodations directly from local hosts — chalets, apartments, villas, farms, resorts, rest houses (istrahat), camps, caravans, and rooms — across more than 200 cities and provinces in the Kingdom, including Riyadh, Jeddah, Taif, Al Khobar, Dammam, Mecca, Medina, and AlUla. The platform lists tens of thousands of units, has served more than five million users, and holds a leading share of the alternative-hospitality sector in Saudi Arabia. Backed by 500 Global, STV, Sanabil Investments (a Public Investment Fund subsidiary), and others, Gathern raised a $72M Series B and is preparing for a Tadawul listing. Gathern operates as a consumer marketplace app and does not currently publish a public developer API surface; this profile tracks its
  public web properties for the API Evangelist network.
image: https://gathern.co/images/rebranding/logo-main.webp
layout: provider
modified: '2026-07-19'
name: Gathern
nav: Providers
network: true
overview: 'Gathern is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Hospitality, Vacation Rentals, and Short-Term Rental.


  Gathern''s developer surface includes engineering blog, signup flow, and 9 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.36
  coverage:
    artifact_dirs: 11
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
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 14.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gathern/gathern-2026-07-25T215511.png
security:
- kind: domain-security
  name: Gathern Domain Security
  slug: gathern-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gathern
tags:
- Company
- Travel
- Hospitality
- Vacation Rentals
- Short-Term Rental
- Marketplace
- Booking
- Peer-to-Peer
- Saudi Arabia
website: https://gathern.co/en
---
