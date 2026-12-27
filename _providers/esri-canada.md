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
- group: auth
  title: ''
  type: Compliance
  url: https://www.esri.ca/en-ca/about/trust
- group: other
  href: https://artifacts.apis.io/esri-canada/hosts/esri-canada-hosts.yml
  title: ''
  type: Hosts
  url: hosts/esri-canada-hosts.yml
- group: other
  href: https://artifacts.apis.io/esri-canada/vendors/esri-canada-vendors.yml
  title: ''
  type: Vendors
  url: vendors/esri-canada-vendors.yml
- group: auth
  href: https://artifacts.apis.io/esri-canada/security/esri-canada-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/esri-canada-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/esri-canada/security/esri-canada-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/esri-canada-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.esri.ca
- group: other
  href: https://artifacts.apis.io/esri-canada/compliance/esri-canada-compliance.yml
  title: ''
  type: Attestations
  url: compliance/esri-canada-compliance.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: http://www.esri.ca
  reason: no-developer-program
  state: none
created: '2026-10-23'
description: Esri Canada develops and sells ArcGIS, a geographic information system (GIS) platform that provides mapping, spatial analytics, and location intelligence solutions. It serves organizations across sectors such as government, utilities, law enforcement, and infrastructure planning, enabling them to integrate field and office data for operational and strategic decision‑making.
image: https://www.esri.ca/content/dam/distributor-restricted/esri-ca/gnav-tsow-frame.svg
layout: provider
modified: '2026-10-23'
name: Esri Canada
nav: Providers
network: true
overview: Esri Canada is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include GIS, Mapping, Location Intelligence, Spatial Analytics, and Cloud Services.
random_paper: 0
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.97
      facet: regulatory
      mean: 13.2
      score: 6.7
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.25
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/esri-canada/esri-canada-2026-11-03T131625.png
security:
- kind: domain-security
  name: Esri Canada Domain Security
  slug: esri-canada-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Esri Canada Trust Center
  slug: esri-canada-trust-center
  summary_line: ISO 27001, ISO 27017, ISO 27018
slug: esri-canada
tags:
- GIS
- Mapping
- Location Intelligence
- Spatial Analytics
- Cloud Services
- Government
- Utilities
- Law Enforcement
website: http://www.esri.ca
---
