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
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.parsons.com:443/terms-of-service/
- group: company
  title: ''
  type: Newsroom
  url: https://www.parsons.com:443/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://www.parsons.com:443/leadership
- group: other
  href: https://artifacts.apis.io/ogsystems-com/hosts/ogsystems-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ogsystems-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ogsystems-com/vendors/ogsystems-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ogsystems-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ogsystems-com/security/ogsystems-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ogsystems-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ogsystems.com/
coverage:
  checked: '2026-12-23'
  detail: 'OGSystems was acquired by Parsons Corporation: www.ogsystems.com 302-redirects to www.parsons.com, whose acquisitions page lists OGSystems, and no OGSystems API, docs host or contract exists on either host.'
  evidence:
  - status: 302
    url: https://www.ogsystems.com/
  - status: 200
    url: https://www.parsons.com/acquisitions/
  reason: defunct
  state: none
created: '2026-12-23'
description: OGSystems was a Chantilly, Virginia-area defense and intelligence technology company, backed by General Catalyst, that provided advanced technologies in geospatial intelligence, big data analytics, and insider and counterintelligence threat detection. It was acquired by Parsons Corporation, which lists OGSystems on its acquisitions page; ogsystems.com now redirects to parsons.com and the company no longer operates an independent web presence or developer program.
image: https://www.parsons.com/wp-content/uploads/2020/02/parsons-logo-for-social.png
layout: provider
modified: '2026-12-23'
name: OGSystems
nav: Providers
network: true
overview: OGSystems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Geospatial Intelligence, Defense, Intelligence, and Big Data Analytics.
random_paper: 10
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 6.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.67
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OGSystems Domain Security
  slug: ogsystems-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ogsystems-com
tags:
- Company
- Geospatial Intelligence
- Defense
- Intelligence
- Big Data Analytics
- Acquired
website: https://www.ogsystems.com/
---
