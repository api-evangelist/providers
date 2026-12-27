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
  href: https://artifacts.apis.io/airquality/security/airquality-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airquality-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://airquality.com.cn
created: '2026-07-17'
description: AirQuality (爱优特) is a Shanghai-based manufacturer of high-efficiency electrostatic air purification and disinfection products, including central air filtration systems, commercial kitchen exhaust (hood) cleaners, odor-elimination units, and smart air-quality detection systems for schools, hospitals, offices, shopping malls, and hotels. The company was surfaced as a portfolio company of Qiming and added to the API Evangelist network as a stub. It is a hardware/manufacturing business that publishes a consumer website and online shop but no public developer API, SDK, or documentation surface at this time, so most enrichment artifacts are not applicable.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/airquality.png
layout: provider
modified: '2026-07-17'
name: airquality
nav: Providers
network: true
overview: airquality is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Air Quality, Air Purification, Environmental, and Manufacturing.
random_paper: 13
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 15.1
      score: 1.9
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.84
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
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/airquality/airquality-2026-08-07T161128.png
security:
- kind: domain-security
  name: airquality Domain Security
  slug: airquality-domain-security
  summary_line: DMARC
slug: airquality
tags:
- Company
- Air Quality
- Air Purification
- Environmental
- Manufacturing
- Hardware
- IoT
- China
website: https://airquality.com.cn
---
