---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 5.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Wash/sybil screening + the Real-Agent Index for Base agent wallets — is this wallet a real autonomous agent or a fake-volume sybil? Machine-payable via x402 (USDC on Base).
  name: AgentFlow API
  slug: agentflow-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/agentflow-watch/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/agentflow-watch/mcp/agentflow-watch-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentflow-watch-mcp.yml
- group: other
  href: https://artifacts.apis.io/agentflow-watch/hosts/agentflow-watch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentflow-watch-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentflow-watch/vendors/agentflow-watch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentflow-watch-vendors.yml
- group: auth
  href: https://artifacts.apis.io/agentflow-watch/security/agentflow-watch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentflow-watch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentflow.watch/
- group: docs
  title: ''
  type: APIReference
  url: https://agentflow.watch/openapi.json
- group: docs
  title: ''
  type: Documentation
  url: https://agentflow.watch/openapi.json
created: '2026-10-31'
description: AgentFlow provides a live map of AI‑agent money on the Base blockchain, labeling autonomous AI‑agent wallets and tracking their USDC flow in real time. The platform scores each Base wallet based on activity patterns, distinguishing genuine AI agents from MEV bots and market makers. Users can monitor wallets via a free dashboard and obtain API access to receive real‑time updates or webhook notifications when a wallet goes silent. The service offers a free tier with rate‑limited calls and a paid tier for unlimited, machine‑payable usage.
image: https://agentflow.watch/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at agentflow.watch.
  name: AgentFlow MCP Server
  slug: agentflow-watch-mcp-yml
modified: '2026-10-31'
name: AgentFlow
nav: Providers
network: true
overview: 'AgentFlow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Finance, Blockchain, Base, and USDC.


  AgentFlow''s developer surface includes API reference, documentation, and 6 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 11.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.09
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.1
  provenance:
    conformance: unknown
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agentflow-watch/agentflow-watch-2026-12-08T091635.png
security:
- kind: authentication
  name: AgentFlow Authentication
  slug: agentflow-watch-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AgentFlow Domain Security
  slug: agentflow-watch-domain-security
  summary_line: TLSv1.3
slug: agentflow-watch
tags:
- Artificial Intelligence
- Finance
- Blockchain
- Base
- USDC
- Monitoring
website: https://agentflow.watch/
---
