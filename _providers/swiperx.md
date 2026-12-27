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
  url: https://www.swiperx.com
- group: company
  title: ''
  type: About
  url: https://www.swiperx.com/our-story/
- group: company
  title: ''
  type: Blog
  url: https://www.swiperx.com/news/
- group: operate
  title: ''
  type: Support
  url: https://www.swiperx.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.swiperx.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.swiperx.com/user-agreement
- group: auth
  href: https://artifacts.apis.io/swiperx/security/swiperx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swiperx-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/swiperx/well-known/swiperx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swiperx-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/swiperx/terms/swiperx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/swiperx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/swiperx/privacy/swiperx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/swiperx-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/swiperx/eligibility/swiperx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/swiperx-eligibility.yml
created: '2026-07-17'
description: SwipeRx (operated by mClinica Pte. Ltd., formerly mClinica Pharmacy Solutions) is the leading community and B2B commerce platform for pharmacies across Southeast Asia. Delivered as a mobile application, it connects a network of more than 300,000 pharmacy professionals and 50,000 retail pharmacies in Indonesia, the Philippines, Vietnam, Thailand and Cambodia. The platform combines professional networking, accredited continuing professional development (CPD) education, industry news, a drug directory, adverse-event reporting, and B2B medicine purchasing (the Belanja marketplace) into a single app that digitizes a historically fragmented pharmacy supply chain. SwipeRx publishes no public developer API, OpenAPI specification, SDK, or developer portal; its api.swiperxapp.com host is an undocumented private backend serving the mobile app.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/swiperx.png
layout: provider
modified: '2026-07-21'
name: SwipeRx
nav: Providers
network: true
overview: 'SwipeRx is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Pharmacy, B2B Commerce, and E-Commerce.


  SwipeRx''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.12
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/swiperx/swiperx-2026-09-02T161415.png
security:
- kind: domain-security
  name: SwipeRx Domain Security
  slug: swiperx-domain-security
  summary_line: TLSv1.3 · HSTS
slug: swiperx
tags:
- Company
- Healthcare
- Pharmacy
- B2B Commerce
- E-Commerce
- Southeast Asia
- Marketplace
- Digital Health
- Mobile
website: https://www.swiperx.com
---
