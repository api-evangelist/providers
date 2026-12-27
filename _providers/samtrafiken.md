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
- description: Realtime public transport APIs provided via Trafiklab platform.
  name: Trafiklab Realtime APIs
  slug: trafiklab-realtime-apis
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/samtrafiken/hosts/samtrafiken-hosts.yml
  title: ''
  type: Hosts
  url: hosts/samtrafiken-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://samtrafiken.se/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/samtrafiken
- group: auth
  href: https://artifacts.apis.io/samtrafiken/security/samtrafiken-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/samtrafiken-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://samtrafiken.se/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://samtrafiken.se/
  reason: no-developer-program
  state: none
created: '2026-10-15'
description: Samtrafiken i Sverige AB is a Swedish public transport collaboration platform that aggregates and distributes timetable, ticketing and service data from multiple operators. It provides open traffic data through its Trafiklab portal, enabling developers and innovators to build applications that improve sustainable travel. The organization also offers services like Resplus for combined travel solutions and supports operators with data management tools. Recent initiatives include the ARTUR project for automated schedule updates, reflecting its commitment to modernizing transport information.
image: https://samtrafiken.se/wp-content/uploads/2021/02/group-4.jpg
layout: provider
modified: '2026-10-15'
name: Samtrafiken
nav: Providers
network: true
overview: Samtrafiken is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Transport, Open Data, Sweden, and Collaboration.
random_paper: 13
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 13.3
      score: 3.3
      weight: 0.15
    base: 6.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.01
  coverage:
    artifact_dirs: 9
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
    discoverability: 58.9
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 5.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/samtrafiken/samtrafiken-2026-11-03T142707.png
security:
- kind: domain-security
  name: Samtrafiken Domain Security
  slug: samtrafiken-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: samtrafiken
tags:
- Company
- Transport
- Open Data
- Sweden
- Collaboration
website: https://samtrafiken.se/
---
