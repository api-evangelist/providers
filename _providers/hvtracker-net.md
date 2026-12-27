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
    well_known_catalog: true
  schema_version: '0.2'
  score: 6.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides access to the HVTracker registry data feeds and query endpoints.
  name: HVTracker API
  slug: hvtracker-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/hvtracker-net/llms/hvtracker-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hvtracker-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/hvtracker-net/mcp/hvtracker-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hvtracker-net-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hvtracker-net/well-known/hvtracker-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hvtracker-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/hvtracker-net/hosts/hvtracker-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hvtracker-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/hvtracker-net/vendors/hvtracker-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hvtracker-net-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://hvtracker.net/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://hvtracker.net/changelog/
- group: company
  title: ''
  type: Blog
  url: https://hvtracker.net/blog/
- group: auth
  href: https://artifacts.apis.io/hvtracker-net/security/hvtracker-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hvtracker-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hvtracker.net/
- group: docs
  title: ''
  type: Documentation
  url: https://hvtracker.net/spec/
- group: docs
  title: ''
  type: APIReference
  url: https://hvtracker.net/spec/
- group: other
  title: ''
  type: Data
  url: https://hvtracker.net/data/
- group: operate
  title: ''
  type: Roadmap
  url: https://hvtracker.net/roadmap/
- group: other
  title: ''
  type: Submit
  url: https://hvtracker.net/submit/
coverage:
  checked: '2026-11-12'
  detail: Provider documentation lists data feeds but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://hvtracker.net/spec/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: HVTracker is an independent AI trust registry that scores and grades open‑source AI agent projects using public, checkable signals such as supply‑chain safety, provenance, transparency, maintenance and adoption. It provides evidence‑weighted trust scores for 1387 agents, publishes data feeds, and offers an API for developers to query the registry.
image: https://hvtracker.net/og-v2.png
layout: provider
mcp_servers:
- description: Remote MCP server at hvtracker.net.
  name: HVTracker MCP Server
  slug: hvtracker-net-mcp-yml
modified: '2026-11-11'
name: HVTracker
nav: Providers
network: true
overview: 'HVTracker is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Trust, Registry, Open Source, and Data.


  HVTracker''s developer surface includes changelog, engineering blog, documentation, API reference, and 11 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 14.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.03
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.7
    operational_transparency: 19.0
  previous_composite: 13.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hvtracker-net/hvtracker-net-2026-12-08T215536.png
security:
- kind: domain-security
  name: HVTracker Domain Security
  slug: hvtracker-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hvtracker-net
tags:
- Artificial Intelligence
- Trust
- Registry
- Open Source
- Data
website: https://hvtracker.net/
---
