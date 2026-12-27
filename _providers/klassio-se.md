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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/klassio-se/llms/klassio-se-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/klassio-se-llms.txt
- group: agent
  href: https://artifacts.apis.io/klassio-se/mcp/klassio-se-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/klassio-se-mcp.yml
- group: agent
  href: https://artifacts.apis.io/klassio-se/well-known/klassio-se-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/klassio-se-well-known.yml
- group: other
  href: https://artifacts.apis.io/klassio-se/hosts/klassio-se-hosts.yml
  title: ''
  type: Hosts
  url: hosts/klassio-se-hosts.yml
- group: other
  href: https://artifacts.apis.io/klassio-se/vendors/klassio-se-vendors.yml
  title: ''
  type: Vendors
  url: vendors/klassio-se-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://klassio.se/login
- group: auth
  href: https://artifacts.apis.io/klassio-se/security/klassio-se-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/klassio-se-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://klassio.se/
coverage:
  checked: '2026-11-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found; MCP endpoint returned 406 Not Acceptable.
  evidence:
  - status: 406
    url: https://klassio.se/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Klassio provides tariff classification (CN/HS), EUDR scope detection, and MFN duty lookups for EU importers. Users can describe products in free text or enter a KN code to receive accurate customs information sourced from open data, helping businesses comply with EU import regulations.
image: https://klassio.se/og/landing-sv.png
layout: provider
mcp_servers:
- description: Remote MCP server at klassio.se.
  name: Klassio MCP Server
  slug: klassio-se-mcp-yml
modified: '2026-11-13'
name: Klassio
nav: Providers
network: true
overview: Klassio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Tariffs, Customs, EUDR, Import, and Classification.
random_paper: 19
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 7.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.02
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/klassio-se/klassio-se-2026-12-08T222954.png
security:
- kind: domain-security
  name: Klassio Domain Security
  slug: klassio-se-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: klassio-se
tags:
- Tariffs
- Customs
- EUDR
- Import
- Classification
website: https://klassio.se/
---
