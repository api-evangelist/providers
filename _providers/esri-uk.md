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
- group: agent
  href: https://artifacts.apis.io/esri-uk/well-known/esri-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/esri-uk-well-known.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.esriuk.com/
- group: other
  href: https://artifacts.apis.io/esri-uk/hosts/esri-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/esri-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/esri-uk/vendors/esri-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/esri-uk-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://resource.esriuk.com/news/
- group: company
  title: ''
  type: Blog
  url: https://resource.esriuk.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://resource.esriuk.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EsriUK
- group: auth
  href: https://artifacts.apis.io/esri-uk/security/esri-uk-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/esri-uk-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/esri-uk/security/esri-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/esri-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.esriuk.com
coverage:
  checked: '2026-10-23'
  detail: Developer portal at https://developers.arcgis.com returns HTML pages rendered by JavaScript, with no machine‑readable OpenAPI spec discovered.
  evidence:
  - status: 200
    url: https://developers.arcgis.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-23'
description: Esri UK provides GIS software and spatial data analytics technology, helping organisations across the UK make data‑driven decisions. Their solutions power business intelligence, government operations and a wide range of mapping applications, delivering powerful location‑based insights and visualisations.
image: https://www.esriuk.com/en-gb/about/events/sc/2026/presentations
layout: provider
modified: '2026-10-23'
name: Esri UK
nav: Providers
network: true
overview: 'Esri UK is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include GIS, Mapping, Spatial Analytics, Enterprise Software, and United Kingdom.


  Esri UK''s developer surface includes engineering blog, documentation, and 9 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 10.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.44
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/esri-uk/esri-uk-2026-11-03T131628.png
security:
- kind: domain-security
  name: Esri UK Domain Security
  slug: esri-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Esri UK Trust Center
  slug: esri-uk-trust-center
  summary_line: ISO 27001, GDPR
slug: esri-uk
tags:
- GIS
- Mapping
- Spatial Analytics
- Enterprise Software
- United Kingdom
website: https://www.esriuk.com
---
