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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.gridware.io/
- group: company
  title: ''
  type: About
  url: https://www.gridware.io/about-gridware
- group: company
  title: ''
  type: Blog
  url: https://www.gridware.io/news
- group: operate
  title: ''
  type: Support
  url: https://www.gridware.io/contact
- group: company
  title: ''
  type: Careers
  url: https://www.gridware.io/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gridware.io/privacy-notice
- group: auth
  href: https://artifacts.apis.io/gridware/security/gridware-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gridware-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.gridware.io/
- group: auth
  href: https://artifacts.apis.io/gridware/security/gridware-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gridware-domain-security.yml
- group: other
  href: https://artifacts.apis.io/gridware/privacy/gridware-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gridware-privacy-policy.yml
created: '2026-07-17'
description: Gridware builds grid intelligence technology for electric utilities. Its Active Grid Response (AGR) platform pairs pole-mounted GridScope sensors with analytics to bring real-time visibility into the physical, electrical, and environmental condition of every span of the distribution grid, closing the "Hazard Awareness Delay" between when a fault or hazard occurs and when a utility detects it. Gridware supports fault prevention, faster power restoration, wildfire and hazard response, and grid asset management. Headquartered in San Francisco with an Applied Research Complex in Richmond, California, the company is backed by True Ventures. Gridware does not currently publish a public developer API, SDKs, or API documentation; this profile captures its public identity, trust/compliance posture, and domain security.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gridware.png
layout: provider
modified: '2026-07-19'
name: Gridware
nav: Providers
network: true
overview: 'Gridware is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Climate, Energy, Smart Grid, and Electric Utilities.


  Gridware''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 13.2
      score: 9.8
      weight: 0.15
    base: 11.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.81
  coverage:
    artifact_dirs: 7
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
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gridware/gridware-2026-07-25T220329.png
security:
- kind: domain-security
  name: Gridware Domain Security
  slug: gridware-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Gridware Trust Center
  slug: gridware-trust-center
  summary_line: SOC 2 Type 1, SOC 2 Type 2
slug: gridware
tags:
- Company
- Climate
- Energy
- Smart Grid
- Electric Utilities
- Grid Monitoring
- IoT
- Sensors
- Wildfire Prevention
website: https://www.gridware.io/
---
