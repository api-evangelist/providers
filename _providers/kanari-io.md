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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API providing near real-time wildfire ignition data via satellite detection.
  name: Kanari API
  slug: api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/kanari-io/llms/kanari-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kanari-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/kanari-io/mcp/kanari-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kanari-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/kanari-io/hosts/kanari-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kanari-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/kanari-io/vendors/kanari-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kanari-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/kanari-io/security/kanari-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kanari-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kanari.io/
- group: docs
  title: ''
  type: Documentation
  url: https://kanari.io/en/api
- group: company
  title: ''
  type: About
  url: https://kanari.io/en/a-propos
coverage:
  checked: '2026-11-13'
  detail: API documentation page is a JavaScript‑rendered single‑page app with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://kanari.io/en/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-13'
description: Kanari is an independent information service that maps wildfire ignitions detected by satellite in near real time, anywhere in the world. Its mission is to make every fire start visible as early as possible, providing citizens, media and emergency services with timely data via a free public API.
image: https://kanari.io/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at kanari.io.
  name: Kanari MCP Server
  slug: kanari-io-mcp-yml
modified: '2026-11-13'
name: Kanari
nav: Providers
network: true
overview: 'Kanari is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wildfire, Satellite, Open Data, and Environmental.


  Kanari''s developer surface includes documentation and 7 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.67
      facet: regulatory
      mean: 13.3
      score: 2.2
      weight: 0.15
    base: 8.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.87
  coverage:
    artifact_dirs: 8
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
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.9
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/kanari-io/kanari-io-2026-12-08T222448.png
security:
- kind: domain-security
  name: Kanari Domain Security
  slug: kanari-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kanari-io
tags:
- Company
- Wildfire
- Satellite
- Open Data
- Environmental
website: https://kanari.io/
---
