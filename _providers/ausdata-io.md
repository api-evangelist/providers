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
    mcp_registry_listing: listed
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/ausdata-io/mcp/ausdata-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ausdata-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/ausdata-io/hosts/ausdata-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ausdata-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/ausdata-io/packages/ausdata-io-packages.yml
  title: ''
  type: SDKs
  url: packages/ausdata-io-packages.yml
- group: build
  href: https://artifacts.apis.io/ausdata-io/packages/ausdata-io-packages.yml
  title: ''
  type: Packages
  url: packages/ausdata-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/ausdata-io/security/ausdata-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ausdata-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ausdata.io/
coverage:
  checked: '2026-12-24'
  detail: The ausdata.io site and its api.ausdata.io gateway (the default backend of the ausdata-mcp npm client) no longer resolve in DNS and the source repos under github.com/Bigred97 return 404, leaving only orphaned MCP packages on npm and PyPI.
  evidence:
  - status: 0
    url: https://ausdata.io/
  - status: 0
    url: https://api.ausdata.io/
  - status: 404
    url: https://github.com/Bigred97
  - status: 200
    url: https://registry.npmjs.org/ausdata-mcp
  reason: defunct
  state: none
created: '2026-12-24'
description: ausdata.io (Australian Public Data) was a hosted API gateway and family of Model Context Protocol servers giving AI agents plain-English access to Australian government statistics from the ABS, RBA, ATO, APRA, AIHW, ASIC, AEMO, the Bureau of Meteorology and WGEA, with a free key-based tier. Its MCP packages remain on npm and PyPI under the io.ausdata registry namespace, but as of December 2026 the ausdata.io website and the api.ausdata.io gateway no longer resolve in DNS and the author GitHub account is gone.
layout: provider
mcp_servers:
- description: 'ausdata.io shipped only local stdio MCP servers (no hosted endpoint): the ausdata-mcp npm gateway client, which calls the api.ausdata.io gateway with an AUSDATA_API_KEY bearer token, plus per-agency P'
  name: ausdata.io MCP server
  slug: ausdata-io-mcp-server
modified: '2026-12-24'
name: ausdata.io
nav: Providers
network: true
overview: ausdata.io is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Australia, Government Data, Open Data, and Statistics.
random_paper: 0
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.0
      facet: regulatory
      mean: 13.3
      score: 0.0
      weight: 0.15
    base: 5.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.91
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 45.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ausdata.io Domain Security
  slug: ausdata-io-domain-security
  summary_line: DMARC
slug: ausdata-io
tags:
- Company
- Australia
- Government Data
- Open Data
- Statistics
- MCP
- Economics
website: https://ausdata.io/
---
