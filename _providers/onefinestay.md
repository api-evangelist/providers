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
  type: Blog
  url: https://www.onefinestay.com/404
- group: company
  title: ''
  type: BlogRSS
  url: https://www.onefinestay.com/blog.rss
- group: auth
  href: https://artifacts.apis.io/onefinestay/security/onefinestay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onefinestay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.onefinestay.com
- group: company
  title: ''
  type: Blog
  url: https://www.onefinestay.com/journal
- group: operate
  title: ''
  type: Support
  url: https://www.onefinestay.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onefinestay.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onefinestay.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/onefinestay
- group: auth
  href: https://artifacts.apis.io/onefinestay/well-known/onefinestay-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/onefinestay-security.txt
- group: agent
  href: https://artifacts.apis.io/onefinestay/well-known/onefinestay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onefinestay-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/onefinestay/terms/onefinestay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/onefinestay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/onefinestay/eligibility/onefinestay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/onefinestay-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/onefinestay/data-license/onefinestay-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/onefinestay-data-license.yml
created: '2026-07-17'
description: Onefinestay is a British luxury hospitality company founded in 2009 that curates and manages a portfolio of upmarket private homes, villas, apartments and chalets for short-term and extended vacation rentals, pairing hand-picked properties with hotel-grade concierge service. AccorHotels acquired Onefinestay in 2016 for around $168 million; in 2025 Exclusive Resorts took a controlling operational stake while Accor retained a majority interest. Onefinestay operates as a consumer travel brand with a booking website and a technical/engineering organization on GitHub, but it publishes no public developer API, OpenAPI specification, SDK program, or developer portal. This profile is maintained as a network company record.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/onefinestay.png
layout: provider
modified: '2026-10-06'
name: Onefinestay
nav: Providers
network: true
overview: 'Onefinestay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hospitality, Travel, Vacation Rentals, and Luxury.


  Onefinestay''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 13.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.36
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 13.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/onefinestay/onefinestay-2026-08-07T190311.png
security:
- kind: domain-security
  name: Onefinestay Domain Security
  slug: onefinestay-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: onefinestay
tags:
- Company
- Hospitality
- Travel
- Vacation Rentals
- Luxury
- Accommodation
- Real Estate
website: https://www.onefinestay.com
---
