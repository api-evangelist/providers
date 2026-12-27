---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
  href: https://artifacts.apis.io/memoric-io/hosts/memoric-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/memoric-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/memoric-io/security/memoric-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/memoric-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://memoric.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.memoric.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.memoric.io/privacy
coverage:
  checked: '2026-12-25'
  detail: 'www.memoric.io renders only a /login link and its robots.txt (Disallow: /) declares the site private and invite-only since 2026-10-30, so the Swagger UI and /openapi.json it still serves were honored as off-limits and not harvested; the MCP remote it registered at app.memoric.io/api/mcp no longer resolves in DNS.'
  evidence:
  - status: 200
    url: https://www.memoric.io/
  - status: 200
    url: https://www.memoric.io/robots.txt
  - status: 200
    url: https://www.memoric.io/docs
  reason: auth-required
  state: gated
created: '2026-12-25'
description: memoric (www.memoric.io) is a Korean-language, provenance-first knowledge database operated by an individual, describing itself in its MCP registry entry as a database for teams and agents in which every value carries sources, rules and coverage. It catalogues people, organizations, companies, elections and events with cited sources. Since 2026-10-30 the site has been private and invite-only.
image: https://www.memoric.io/og.png
layout: provider
modified: '2026-12-25'
name: memoric
nav: Providers
network: true
overview: memoric is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Knowledge Graph, Database, Provenance, and MCP.
random_paper: 9
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 13.3
      score: 10.7
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.83
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: memoric Domain Security
  slug: memoric-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: memoric-io
tags:
- Company
- Knowledge Graph
- Database
- Provenance
- MCP
- South Korea
- Open Data
website: https://memoric.io/
---
