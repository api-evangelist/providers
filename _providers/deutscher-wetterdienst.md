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
api_count: 1
apis:
- description: 'OGC-standard web services served from a GeoServer instance. Verified anonymously on 2026-08-20: a WMS 1.3.0 GetCapabilities document declaring 193 layers and a WFS 2.0.0 GetCapabilities document decla'
  name: Deutscher Wetterdienst OGC Web Services (WMS / WFS)
  slug: ogc-web-services
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/deutscher-wetterdienst/security/deutscher-wetterdienst-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deutscher-wetterdienst-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maps.dwd.de/
created: '2026-08-20'
description: Deutscher Wetterdienst (DWD) is Germany's national meteorological service, a federal agency under the Ministry for Digital and Transport, responsible for weather and climate services, warnings, and the national climate archive. Its geospatial surface is an OGC-standard GeoServer at maps.dwd.de serving forecast, radar, warning and climate layers to any WMS or WFS client without a key.
layout: provider
modified: '2026-08-20'
name: Deutscher Wetterdienst
nav: Providers
network: true
overview: Deutscher Wetterdienst is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Geospatial, OGC, WMS, WFS, and Open Access.
random_paper: 6
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.94
  coverage:
    artifact_dirs: 5
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/deutscher-wetterdienst/deutscher-wetterdienst-2026-09-02T145231.png
security:
- kind: domain-security
  name: Deutscher Wetterdienst Domain Security
  slug: deutscher-wetterdienst-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: deutscher-wetterdienst
tags:
- Geospatial
- OGC
- WMS
- WFS
- Open Access
- GIS
website: https://maps.dwd.de/
---
