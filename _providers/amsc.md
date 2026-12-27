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
  href: https://artifacts.apis.io/amsc/security/amsc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amsc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.amsc.com/
- group: operate
  title: ''
  type: Support
  url: https://www.amsc.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.amsc.com/about-us/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.amsc.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.amsc.com/tc
- group: other
  href: https://artifacts.apis.io/amsc/privacy/amsc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amsc-privacy-policy.yml
created: '2026-07-17'
description: American Superconductor Corporation (AMSC) is a power control systems company headquartered in Ayer, Massachusetts, and traded publicly on NASDAQ under the ticker AMSC. The company designs and delivers grid and power-electronics solutions across three specialties - power supply, power protection, and power innovation - serving the energy, renewables, utility, industrial, materials, and military sectors. Its offerings span grid capacity and resiliency systems, renewable generation integration, industrial process power control, and shipboard power protection for naval defense. AMSC is an early Battery Ventures portfolio investment. AMSC does not currently publish a public developer API, SDK, or developer portal; this profile captures the company's corporate identity and domain security posture within the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amsc.png
layout: provider
modified: '2026-07-17'
name: AMSC
nav: Providers
network: true
overview: 'AMSC is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Power Systems, Grid, and Renewables.


  AMSC''s developer surface includes support, engineering blog, and 5 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 10.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.87
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/amsc/amsc-2026-07-25T200140.png
security:
- kind: domain-security
  name: AMSC Domain Security
  slug: amsc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: amsc
tags:
- Company
- Energy
- Power Systems
- Grid
- Renewables
- Utilities
- Industrial
- Defense
website: https://www.amsc.com/
---
