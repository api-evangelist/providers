---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Nissan North America Developer PortalStart Building Apps Today.
  name: Nissan
  slug: nissan
artifact_total: 5
common:
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nissan-motor-corporation
- group: start
  title: Get Started | Nissan Developer Portal
  type: GettingStarted
  url: https://developer.na.nissancloud.com/get-started
- group: operate
  title: FAQ | Nissan Developer Portal
  type: FAQ
  url: https://developer.na.nissancloud.com/faq
- group: start
  title: nissan-nna-prod-nissandeveloperportal
  type: Login
  url: https://developer.na.nissancloud.com/accounts/login
- group: start
  title: nissan-nna-prod-nissandeveloperportal
  type: Signup
  url: https://developer.na.nissancloud.com/accounts/create
- group: commercial
  title: Terms and Conditions | Nissan Developer Portal
  type: TermsOfService
  url: https://developer.na.nissancloud.com/terms
- group: auth
  title: Get Started | Nissan Developer Portal
  type: Authentication
  url: https://developer.na.nissancloud.com/get-started#access-keys
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.na.nissancloud.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/nissan/security/nissan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nissan-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://usa.nissannews.com/en-US/rss
created: '2025-02-08'
description: Nissan is a multinational automaker that designs, manufactures, and sells a wide range of vehicles, including cars, trucks, and SUVs. They are known for their innovative technology and commitment to sustainability, with a focus on producing electric and hybrid vehicles. In addition to their automotive business, Nissan also invests in research and development to create new products and services that cater to the changing needs of consumers.
finops:
- has_sources: false
  method: generated
  name: Nissan Finops
  primary_unit: request
  service_category: API
  slug: nissan-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nissan.png
layout: provider
modified: '2026-04-28'
name: Nissan
nav: Providers
network: true
overview: 'Nissan is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Automobiles, Cars, and Vehicles.


  Nissan''s developer surface includes getting-started guide, FAQ, signup flow, authentication, engineering blog, and 5 more developer resources.'
plans:
- name: Nissan Plans Pricing
  plan_count: 3
  slug: nissan-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 5
  name: Nissan Rate Limits
  slug: nissan-rate-limits
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 15.1
      score: 9.3
      weight: 0.15
    base: 18.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.67
  coverage:
    artifact_dirs: 8
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 17.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nissan/nissan-2026-06-20T190331.png
security:
- kind: domain-security
  name: Nissan Domain Security
  slug: nissan-domain-security
  summary_line: TLSv1.2
slug: nissan
tags:
- Automobiles
- Cars
- Vehicles
---
