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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-20'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/endurosat/security/endurosat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/endurosat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.endurosat.com
- group: company
  title: ''
  type: Blog
  url: https://www.endurosat.com/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/endurosat
- group: operate
  title: ''
  type: Support
  url: https://www.endurosat.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.endurosat.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.endurosat.com/legal/
- group: commercial
  href: https://artifacts.apis.io/endurosat/terms/endurosat-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/endurosat-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/endurosat/eligibility/endurosat-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/endurosat-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/endurosat/ai-preferences/endurosat-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/endurosat-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/endurosat/data-license/endurosat-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/endurosat-data-license.yml
created: '2026-07-17'
description: EnduroSat is a Sofia, Bulgaria-based satellite manufacturer and space service provider working to make space universally accessible by lowering the cost and complexity of accessing space data. The company builds CubeSat and SmallSat platforms (FRAME Max, FRAME L, FRAME S buses and 8U/12U/16U CubeSats), avionics and communication modules (X-Band SDR, S-Band and UHF transceivers, EPS power modules, solar panels, and antennas), and delivers end-to-end Space Service, SpaceOps, and SpaceDev offerings that take customers from idea to orbit in roughly six months. EnduroSat has deployed 100+ satellites with 3,500+ modules in operation, downlinked 500+ TB of data, and serves ~450 customers including NASA, ESA, and IBM Space. It maintains an open-source GitHub organization publishing Cubesat Space Protocol (CSP) implementations and NextGen ground-station and onboard API frameworks. Backed by Founders Fund and GV.
image: https://www.endurosat.com/wp-content/uploads/2025/01/3-We-covered-it-all-Satellite-assembly.webp
layout: provider
modified: '2026-07-19'
name: EnduroSat
nav: Providers
network: true
overview: 'EnduroSat is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aerospace, Space, Satellite, and Cube Sat.


  EnduroSat''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.56
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - bulgaria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/endurosat/endurosat-2026-10-11T185119.png
security:
- kind: domain-security
  name: EnduroSat Domain Security
  slug: endurosat-domain-security
  summary_line: TLSv1.3 · DMARC
slug: endurosat
tags:
- Company
- Aerospace
- Space
- Satellite
- Cube Sat
- Small Sat
- Nanosatellites
- Ground Station
- Space Hardware
website: https://www.endurosat.com
---
