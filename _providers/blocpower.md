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
  href: https://artifacts.apis.io/blocpower/security/blocpower-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blocpower-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.blocpower.io/
- group: company
  title: ''
  type: About
  url: https://www.blocpower.io/about-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blocpower.io/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.blocpower.io/contact-us
- group: company
  title: ''
  type: Careers
  url: https://www.blocpower.io/careers
- group: other
  href: https://artifacts.apis.io/blocpower/privacy/blocpower-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blocpower-privacy-policy.yml
created: '2026-07-17'
description: BlocPower is a Brooklyn-based climate technology and building decarbonization company, founded in 2014 as a Public Benefit Corporation, that makes urban buildings smarter, greener, and healthier with a focus on historically underserved communities. It combines deep building-science expertise with accessible financing to deliver energy-efficiency retrofits and electrification measures such as heat pumps, pairing construction management with clean-energy upgrades. As of late 2023 BlocPower reported more than 1,200 completed measures across 1,100+ buildings nationwide, thousands of metric tons of CO2e reduced, and hundreds of local job placements, earning recognition from the White House, EPA, and TIME. BlocPower is a portfolio company of a16z and is tracked in the API Evangelist network; it publishes no public developer API, developer portal, SDKs, or GitHub organization at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blocpower.png
layout: provider
modified: '2026-07-18'
name: BlocPower
nav: Providers
network: true
overview: 'BlocPower is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Climate Tech, Building Decarbonization, Energy Efficiency, and Electrification.


  BlocPower''s developer surface includes support and 6 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.23
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blocpower/blocpower-2026-07-25T203350.png
security:
- kind: domain-security
  name: BlocPower Domain Security
  slug: blocpower-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blocpower
tags:
- Company
- Climate Tech
- Building Decarbonization
- Energy Efficiency
- Electrification
- Clean Energy
- Sustainability
- Public Benefit Corporation
website: https://www.blocpower.io/
---
