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
  href: https://artifacts.apis.io/skootar/security/skootar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skootar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skootar.com
- group: company
  title: ''
  type: Blog
  url: https://www.skootar.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.skootar.com/th/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.skootar.com/th/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.skootar.com/th/termsandconditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.skootar.com/th/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.skootar.com/th/faq
- group: agent
  href: https://artifacts.apis.io/skootar/llms/skootar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skootar-llms.txt
- group: commercial
  href: https://artifacts.apis.io/skootar/terms/skootar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/skootar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/skootar/privacy/skootar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/skootar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/skootar/eligibility/skootar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/skootar-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/skootar/data-license/skootar-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/skootar-data-license.yml
created: '2026-07-17'
description: Skootar is a Thai on-demand courier, messenger, and logistics platform serving Bangkok, its surrounding provinces, and Chonburi. It offers same-day document delivery, cheque and bill collection, parcel shipping, business food delivery, and on-demand pickup-truck and moving jobs across a fleet of motorcycles, cars, and trucks, all with real-time tracking. Orders can be placed 24/7 through the website, the mobile app, or an API intended for high-volume businesses to wire delivery ordering into their own back-office systems. Skootar reports more than 130,000 business customers, 26,000+ drivers, and 9.2 million+ completed deliveries over 12 years, and is backed by 500 Global. No public developer portal, OpenAPI specification, or SDK is published; API access is arranged through its business/enterprise channel.
image: https://www.skootar.com/nextImages/og/home/th.png
layout: provider
modified: '2026-07-21'
name: Skootar
nav: Providers
network: true
overview: 'Skootar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Delivery, Couriers, and Messenger.


  Skootar''s developer surface includes engineering blog, pricing, signup flow, support, and 9 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.9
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - thailand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 15.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/skootar/skootar-2026-09-02T155740.png
security:
- kind: domain-security
  name: Skootar Domain Security
  slug: skootar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: skootar
tags:
- Company
- Logistics
- Delivery
- Couriers
- Messenger
- Last Mile Delivery
- Transportation
- Thailand
website: https://skootar.com
---
