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
- description: Bespoke MITA-built open-data portal (JS SPA) at portal.data.gov.mt / open.data.gov.mt. The catalog is DCAT-AP-compliant and harvested into data.europa.eu (~230+ datasets across sectors such as plannin
  name: Open Data Malta Portal
  slug: portal
- description: Malta's INSPIRE / geospatial stack exposing standard OGC services (GeoNetwork CSW, GeoServer WMS/WFS, ArcGIS). Distinct from the national open-data catalog.
  name: Malta Spatial Data Infrastructure (MSDI) geoportal
  slug: msdi
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/data-gov-mt/security/data-gov-mt-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/data-gov-mt-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/data-gov-mt/security/data-gov-mt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/data-gov-mt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://portal.data.gov.mt/
- group: other
  href: https://artifacts.apis.io/data-gov-mt/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-06-23'
description: data.gov.mt is the national government open-data portal for Malta, operated by MITA (Malta Information Technology Agency) as a bespoke "Shared Data Governance and Data Management Platform" with a JavaScript single-page-app front end (served at portal.data.gov.mt / open.data.gov.mt). It is DCAT-AP-compliant for EU harvesting (~230+ datasets) but exposes no publicly documented JSON catalog API. Malta's geospatial APIs are available separately via the MSDI geoportal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/data-gov-mt.png
layout: provider
modified: '2026-06-23'
name: data.gov.mt (Open Data Malta)
nav: Providers
network: true
overview: data.gov.mt (Open Data Malta) is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Open Data, Custom Platform, DCAT-AP, Government Data, and National Government.
random_paper: 17
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.17
      facet: regulatory
      mean: 13.3
      score: 12.2
      weight: 0.15
    base: 6.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.78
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
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - malta
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/data-gov-mt/data-gov-mt-2026-07-25T211239.png
security:
- kind: domain-security
  name: data.gov.mt (Open Data Malta) Domain Security
  slug: data-gov-mt-domain-security
  summary_line: TLSv1.3 · DNSSEC
- kind: vulnerability-disclosure
  name: data.gov.mt (Open Data Malta) Vulnerability Disclosure
  slug: data-gov-mt-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: data-gov-mt
tags:
- Open Data
- Custom Platform
- DCAT-AP
- Government Data
- National Government
- Malta
- Europe
website: https://portal.data.gov.mt/
---
