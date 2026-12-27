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
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.edviroenergy.com/rss.xml
- group: auth
  href: https://artifacts.apis.io/edviro/security/edviro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edviro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://edviroenergy.com
- group: company
  title: ''
  type: About
  url: https://edviroenergy.com/about
- group: operate
  title: ''
  type: FAQ
  url: https://edviroenergy.com/faq
created: '2026-07-17'
description: 'Edviro is an AI platform for building operations and energy optimization, aimed at facility managers and building operators of large commercial buildings. It pulls scattered building data - utility bills, smart meters, building management systems (BMS), submeters, sensors, and work-order platforms - into one place, then follows an Ingest, Detect, Act, and Verify workflow: it consolidates the data, catches energy waste and anomalies in real time, dispatches work orders and adjusts setpoints, and proves the resulting savings against meter data and utility bills. The platform also builds a digital twin of each building to simulate capital projects and forecast ROI before purchase, and produces audit-grade Measurement and Verification (M&V) reporting. Edviro is a Y Combinator (Summer 2026) company founded in 2025 and based in San Francisco.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/edviro.png
layout: provider
modified: '2026-10-06'
name: Edviro
nav: Providers
network: true
overview: 'Edviro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Building Operations, Facilities Management, and HVAC.


  Edviro''s developer surface includes FAQ and 4 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 13.2
      score: 3.5
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.09
  coverage:
    artifact_dirs: 6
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 3.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/edviro/edviro-2026-07-25T212910.png
security:
- kind: domain-security
  name: Edviro Domain Security
  slug: edviro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: edviro
tags:
- Company
- Energy
- Building Operations
- Facilities Management
- HVAC
- Energy Efficiency
- Sustainability
- Artificial Intelligence
- Deep Learning
- Building Automation
- Measurement and Verification
- B2B
website: https://edviroenergy.com
---
