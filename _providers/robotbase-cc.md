---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 10.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read‑only Multi‑Chain Protocol (MCP) endpoint providing web search, verification and payment tools.
  name: RobotBase MCP
  slug: robotbase-mcp
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/robotbase-cc/rate-limits/robotbase-cc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/robotbase-cc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/robotbase-cc/plans/robotbase-cc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/robotbase-cc-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/robotbase-cc/llms/robotbase-cc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/robotbase-cc-llms.txt
- group: other
  href: https://artifacts.apis.io/robotbase-cc/a2a/robotbase-cc-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/robotbase-cc-a2a.yml
- group: agent
  href: https://artifacts.apis.io/robotbase-cc/mcp/robotbase-cc-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/robotbase-cc-mcp.yml
- group: agent
  href: https://artifacts.apis.io/robotbase-cc/well-known/robotbase-cc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/robotbase-cc-well-known.yml
- group: other
  href: https://artifacts.apis.io/robotbase-cc/hosts/robotbase-cc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/robotbase-cc-hosts.yml
- group: other
  href: https://artifacts.apis.io/robotbase-cc/vendors/robotbase-cc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/robotbase-cc-vendors.yml
- group: auth
  href: https://artifacts.apis.io/robotbase-cc/security/robotbase-cc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/robotbase-cc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://robotbase.cc/
- group: docs
  title: ''
  type: Documentation
  url: https://robotbase.cc/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://robotbase.cc/mcp/server.json
- group: commercial
  title: ''
  type: Pricing
  url: https://robotbase.cc/try
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://robotbase.cc/privacy
coverage:
  checked: '2026-11-23'
  detail: Provider documentation is public HTML but no OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract was found.
  evidence:
  - status: 200
    url: https://robotbase.cc/guides/web-search-mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: RobotBase provides a read‑only, keyless Multi‑Chain Protocol (MCP) endpoint for agents to search, read, verify and pay across web, blockchain and content data. It offers three editions – Web3, Developer and Content – each exposing 17 core web tools plus specialized chain verification, code‑trend, and public‑domain book tools. Free usage allows 10 calls per day per IP, with optional XMR‑prepaid credits for additional calls. The service runs on self‑hosted bare‑metal infrastructure without third‑party custody.
image: https://robotbase.cc/og-card.png
layout: provider
mcp_servers:
- description: Remote MCP server at robotbase.cc.
  name: RobotBase MCP Server
  slug: robotbase-cc-mcp-yml
modified: '2026-11-23'
name: RobotBase
nav: Providers
network: true
overview: 'RobotBase is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, Web3, Data, and MCP.


  RobotBase''s developer surface includes documentation, API reference, pricing, and 11 more developer resources.'
plans:
- name: RobotBase Plans Pricing
  plan_count: 2
  slug: robotbase-cc-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: RobotBase Rate Limits
  slug: robotbase-cc-rate-limits
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 15.1
      score: 3.0
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.21
  coverage:
    artifact_dirs: 11
    catalog_earned: 43.0
    catalog_earned_first_party: 16.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.1
    discoverability: 58.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RobotBase Domain Security
  slug: robotbase-cc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: robotbase-cc
tags:
- Blockchain
- Web3
- Data
- MCP
website: https://robotbase.cc/
---
