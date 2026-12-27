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
api_count: 2
apis:
- description: 'OGC-standard web services served from a GeoServer instance. Verified anonymously on 2026-08-20: a WMS 1.3.0 GetCapabilities document declaring 39 layers and a WFS 2.0.0 GetCapabilities document declar'
  name: GeoSolutions OGC Web Services (WMS / WFS)
  slug: ogc-web-services
- description: 'A modern OGC API - Features endpoint alongside the classic OGC web services. Verified anonymously on 2026-08-20: /collections?f=json returned HTTP 200 with 53 collections. OGC API - Features is the Op'
  name: GeoSolutions OGC API - Features
  slug: ogc-api-features
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/geosolutions/security/geosolutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geosolutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maps.geo-solutions.it/
created: '2026-08-20'
description: GeoSolutions is an Italian company and one of the principal maintainers of the open-source geospatial server stack — GeoServer, GeoNetwork, MapStore and GeoNode. It sells enterprise support, deployment and custom development around those projects. Its public demonstration server is a reference OGC deployment, serving classic OGC web services alongside a modern OGC API - Features endpoint.
layout: provider
modified: '2026-08-20'
name: GeoSolutions
nav: Providers
network: true
overview: GeoSolutions is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Geospatial, OGC, WMS, WFS, and Open Access.
random_paper: 3
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 7.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.64
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 5.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/geosolutions/geosolutions-2026-09-02T145703.png
security:
- kind: domain-security
  name: GeoSolutions Domain Security
  slug: geosolutions-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: geosolutions
tags:
- Geospatial
- OGC
- WMS
- WFS
- Open Access
- GIS
website: https://maps.geo-solutions.it/
---
