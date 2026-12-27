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
- group: other
  href: https://artifacts.apis.io/diputaci-de-barcelona-oficina-t-cnica-de-cartografia-i-sig-local/hosts/diputaci-de-barcelona-oficina-t-cnica-de-cartografia-i-sig-local-hosts.yml
  title: ''
  type: Hosts
  url: hosts/diputaci-de-barcelona-oficina-t-cnica-de-cartografia-i-sig-local-hosts.yml
- group: auth
  href: https://artifacts.apis.io/diputaci-de-barcelona-oficina-t-cnica-de-cartografia-i-sig-local/security/diputaci-de-barcelona-oficina-t-cnica-de-cartografia-i-sig-local-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/diputaci-de-barcelona-oficina-t-cnica-de-cartografia-i-sig-local-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.diba.cat/
coverage:
  checked: '2026-10-26'
  detail: The provider's documentation site renders content via JavaScript, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://www.diba.cat/ca/inici
  - status: 301
    url: https://www.diba.cat/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-26'
description: The Diputació de Barcelona – Oficina Tècnica de Cartografia i SIG Local is the technical office of the Barcelona Provincial Council responsible for cartography, geographic information systems, and spatial data services. It supports the 311 municipalities of the province with mapping, land‑use data, and geospatial analysis tools, fostering local government transparency and citizen services through open data initiatives.
layout: provider
modified: '2026-10-26'
name: Diputació de Barcelona-Oficina Tècnica de Cartografia i Sig Local
nav: Providers
network: true
overview: Diputació de Barcelona-Oficina Tècnica de Cartografia i Sig Local is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government, GIS, Cartography, and Open Data.
random_paper: 19
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.67
      facet: regulatory
      mean: 13.3
      score: 2.2
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.8
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/diputaci-de-barcelona-oficina-t-cnica-de-cartografia-i-sig-local/diputaci-de-barcelona-oficina-t-cnica-de-cartografia-i-sig-local-2026-11-03T131008.png
security:
- kind: domain-security
  name: Diputació de Barcelona-Oficina Tècnica de Cartografia i Sig Local Domain Security
  slug: diputaci-de-barcelona-oficina-t-cnica-de-cartografia-i-sig-local-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: diputaci-de-barcelona-oficina-t-cnica-de-cartografia-i-sig-local
tags:
- Company
- Government
- GIS
- Cartography
- Open Data
website: https://www.diba.cat/
---
