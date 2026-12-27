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
  href: https://artifacts.apis.io/carswitch/security/carswitch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carswitch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://carswitch.com
- group: company
  title: ''
  type: About
  url: https://carswitch.com/about
- group: company
  title: ''
  type: Blog
  url: https://carswitch.com/newsroom
- group: commercial
  title: ''
  type: TermsOfService
  url: https://carswitch.com/termsandconditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://carswitch.com/privacypolicy
- group: commercial
  href: https://artifacts.apis.io/carswitch/terms/carswitch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/carswitch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/carswitch/privacy/carswitch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carswitch-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/carswitch/eligibility/carswitch-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/carswitch-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/carswitch/data-license/carswitch-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/carswitch-data-license.yml
created: '2026-07-17'
description: 'CarSwitch is a tech-enabled used-car marketplace founded in Dubai in 2016 that facilitates buying and selling of pre-owned vehicles across the United Arab Emirates (Dubai, Abu Dhabi and nationwide) and Saudi Arabia. Rather than a traditional classifieds site, CarSwitch operates as a fully managed service: every car undergoes a 200-point inspection before listing, sellers get an end-to-end managed selling service (professional photography, listing, negotiation and RTA transfer handling), and buyers get price transparency, a free online car-valuation tool and installment financing through banking partners such as Emirates NBD, FAB, ADCB, ADIB, DIB and Emirates Islamic. The company has inspected 130,000+ vehicles and facilitated over $500 million in sales. CarSwitch was surfaced as a portfolio company of 500 Global and added to the API Evangelist network; it is a consumer marketplace with no public developer API program.'
image: https://d1esl34bhh6pms.cloudfront.net/static/images/og-image.webp
layout: provider
modified: '2026-07-18'
name: CarSwitch
nav: Providers
network: true
overview: 'CarSwitch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Used Cars, Marketplace, and Automotive Marketplace.


  CarSwitch''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.97
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 11.0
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
screenshot: https://apis.io/screenshots/carswitch/carswitch-2026-10-11T184121.png
security:
- kind: domain-security
  name: CarSwitch Domain Security
  slug: carswitch-domain-security
  summary_line: TLSv1.3 · DMARC
slug: carswitch
tags:
- Company
- Automotive
- Used Cars
- Marketplace
- Automotive Marketplace
- E-Commerce
- Car Financing
- Vehicle Inspection
- United Arab Emirates
- Saudi Arabia
website: https://carswitch.com
---
