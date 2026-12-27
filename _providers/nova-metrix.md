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
  href: https://artifacts.apis.io/nova-metrix/security/nova-metrix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nova-metrix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.novavg.com/platforms/nova-metrix/
- group: company
  title: ''
  type: Website
  url: https://www.novavg.com/platforms/nova-instruments/
created: '2026-07-17'
description: Nova Metrix is a geotechnical, environmental, and materials-testing instrumentation company headquartered in Wakefield, Massachusetts and founded in 2009. It designs and manufactures sensors, instruments, monitoring software, and consumables for structural-health monitoring, construction, civil engineering, energy, and medical markets, operating in more than 90 countries. Nova Metrix is the parent of a family of specialist geotechnical and fiber-optic brands including Roctest, Sensornet, Sherborne Sensors, Soil Instruments, Westbay Instruments, DGSI, Waterloo Hydrogeologic, and Van Essen Instruments. It is backed by Battery Ventures, Commonwealth Capital, and Ascent Venture Partners. As of this enrichment pass Nova Metrix publishes no public developer API, developer portal, or machine-readable API artifacts; this profile carries verified company identity rather than an API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nova-metrix.png
layout: provider
modified: '2026-07-20'
name: Nova Metrix
nav: Providers
network: true
overview: Nova Metrix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Geotechnical, Instrumentation, Sensors, and Monitoring.
random_paper: 26
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.28
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nova-metrix/nova-metrix-2026-08-07T185601.png
security:
- kind: domain-security
  name: Nova Metrix Domain Security
  slug: nova-metrix-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nova-metrix
tags:
- Company
- Geotechnical
- Instrumentation
- Sensors
- Monitoring
- Structural Health
- Environmental
- Civil Engineering
website: https://www.novavg.com/platforms/nova-metrix/
---
