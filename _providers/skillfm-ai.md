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
    cli: half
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
  score: 5.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Local stdio MCP server (npx -y @skillfm/mcp@latest) exposing SkillFM Beacon tools for AI health checkups, token usage and spend, cost-route suggestions, BYOK credential vault management, cleanup audit
  name: SkillFM Beacon MCP
  slug: skillfm-beacon-mcp
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/skillfm-ai/cli/skillfm-ai-cli.yml
  title: ''
  type: CLI
  url: cli/skillfm-ai-cli.yml
- group: agent
  href: https://artifacts.apis.io/skillfm-ai/mcp/skillfm-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/skillfm-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/skillfm-ai/hosts/skillfm-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/skillfm-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/skillfm-ai/vendors/skillfm-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/skillfm-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/skillfm-ai/packages/skillfm-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/skillfm-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/skillfm-ai/packages/skillfm-ai-packages.yml
  title: ''
  type: Packages
  url: packages/skillfm-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/skillfm-ai/security/skillfm-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skillfm-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skillfm.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/ericm1018/skillfm-mcp#readme
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ericm1018/skillfm-mcp
created: '2026-12-24'
description: SkillFM Beacon is an AI-operations layer for MCP-capable coding agents (Claude Code, Cursor, Cline, Claude Desktop, VS Code Copilot) from SkillFM (skillfm.ai). It is shipped as a local stdio MCP server and CLI on npm (@skillfm/mcp, delegating to the @skillfm/local runtime) that reports AI health checkups, token usage and LLM spend, suggests cost optimizations across OpenAI, Anthropic, DeepSeek and Qwen, keeps BYOK provider keys in a local vault, and runs read-only cleanup audits of stale worktrees, logs and bloated context. Activation uses an OAuth device flow through a sidecar bound to 127.0.0.1; no public REST API or hosted MCP endpoint is documented.
layout: provider
mcp_servers:
- description: AI health, token usage, LLM cost optimization, BYOK vault, and cleanup audits for MCP agents.
  name: SkillFM Beacon MCP Server
  slug: io-github-ericm1018-skillfm-ai-health-token-usage-byok-cost-cleanup
modified: '2026-12-24'
name: SkillFM Beacon
nav: Providers
network: true
overview: 'SkillFM Beacon is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, LLM Cost Optimization, and Token Usage.


  SkillFM Beacon''s developer surface includes CLI, documentation, and 8 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 11.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.81
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 53.3
    operational_transparency: 4.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SkillFM Beacon Domain Security
  slug: skillfm-ai-domain-security
  summary_line: TLSv1.3
slug: skillfm-ai
tags:
- Company
- MCP
- AI Agents
- LLM Cost Optimization
- Token Usage
- BYOK
- Developer Tools
- Observability
website: https://skillfm.ai/
---
