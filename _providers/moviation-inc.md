---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.moviationair.com'', ''status'': 301, ''note'': ''declared website redirects to https://vonaer.com/ — a different registrable domain (moviationair.com -> vonaer.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  url: https://www.moviationair.com
- group: auth
  href: https://artifacts.apis.io/moviation-inc/security/moviation-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moviation-inc-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vonaer.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vonaer.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://vonaer.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://vonaer.com/auth
- group: commercial
  title: ''
  type: Pricing
  url: https://vonaer.com/membership
- group: commercial
  href: https://artifacts.apis.io/moviation-inc/terms/moviation-inc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/moviation-inc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/moviation-inc/privacy/moviation-inc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/moviation-inc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/moviation-inc/eligibility/moviation-inc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/moviation-inc-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/moviation-inc/data-license/moviation-inc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/moviation-inc-data-license.yml
created: '2026-07-17'
description: Moviation, Inc. is a Seoul-based advanced air mobility and premium travel company founded in 2022 and backed by 500 Global. It operates Vonaer, an AI-powered luxury mobility platform that orchestrates on-demand travel across private aviation (jets and helicopters), luxury ground transportation (limousines), super yachts, and curated experiences, with planned expansion into electric vertical takeoff and landing (eVTOL) urban air mobility (UAM). Moviation currently runs air-taxi service with conventional helicopters and has partnered with hybrid-eVTOL developer Plana to build out an advanced air mobility (AAM) ecosystem in South Korea. The company reaches customers through the consumer Vonaer app and a concierge membership program; it publishes no public developer API, SDK, or documentation surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/moviation-inc.png
layout: provider
modified: '2026-07-20'
name: Moviation
nav: Providers
network: true
overview: 'Moviation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobility, Air Taxi, Urban Air Mobility, and eVTOL.


  Moviation''s developer surface includes support, signup flow, pricing, and 8 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.88
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 14.9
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
screenshot: https://apis.io/screenshots/moviation-inc/moviation-inc-2026-08-07T184358.png
security:
- kind: domain-security
  name: Moviation Domain Security
  slug: moviation-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: moviation-inc
tags:
- Company
- Mobility
- Air Taxi
- Urban Air Mobility
- eVTOL
- Aviation
- Luxury Travel
- Transportation
website: https://www.moviationair.com
---
