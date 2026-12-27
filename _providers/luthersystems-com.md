---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: near-conformant
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Model Context Protocol surface for AgentSearch in two deployments. Hosted: POST https://agentsearch.luthersystems.com/api/mcp, Streamable HTTP, protocol version 2025-06-18, serverInfo agentsearch 0.1.'
  name: AgentSearch MCP Server
  slug: agentsearch-mcp
- description: Agent2Agent surface for AgentSearch — an agent card at https://agentsearch.luthersystems.com/.well-known/agent-card.json (protocolVersion 0.3.0, version 0.1.0, provider Luther Systems, five skills wit
  name: AgentSearch A2A Agent
  slug: agentsearch-a2a-agent
- description: 'Hosted Model Context Protocol server for InsideOut, Luther Systems'' agentic cloud architect: POST https://app.luthersystems.com/v1/insideout-mcp, Streamable HTTP with SSE responses and an Mcp-Session-'
  name: InsideOut (Riley) MCP Server
  slug: insideout-mcp
- description: Agent2Agent surface for InsideOut — an agent card at https://insideout.luthersystems.com/.well-known/agent-card.json (protocolVersion 0.3, version 1.0.0, provider Luther Systems, one skill design-depl
  name: InsideOut A2A Agent
  slug: insideout-a2a-agent
- description: 'Buf-managed Protocol Buffers published at github.com/luthersystems/protos (module buf.build/luthersystems/protos) that define API contracts and shared messages across the Luther Enterprise platform: t'
  name: Luther Platform Protobuf Contracts
  slug: luther-platform-protobuf
- baseURL: https://agentsearch.luthersystems.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Agent API from Luther Systems — 1 operation(s) for agent.
  name: Luther Systems Agent API
  phrasing_intents:
  - id: getApiAgentByName
    intent: Get one agent profile
    question: How do I look up a single agent's profile by name?
  phrasing_ops: 1
  slug: luthersystems-com-agent-api
- baseURL: https://agentsearch.luthersystems.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Browse API from Luther Systems — 1 operation(s) for browse.
  name: Luther Systems Browse API
  phrasing_intents:
  - id: getApiBrowse
    intent: Browse the AgentSearch index
    question: Which AI agents and MCP servers are in the AgentSearch index?
  phrasing_ops: 1
  slug: luthersystems-com-browse-api
- baseURL: https://agentsearch.luthersystems.com
  baseurl_source: declared
  description: The Found Agent API from Luther Systems — 1 operation(s) for found agent.
  name: Luther Systems Found Agent API
  phrasing_intents:
  - id: postApiFoundAgent
    intent: Live-score an agent URL
    question: Can I get a live score for an agent URL that isn't in the index yet?
  phrasing_ops: 1
  slug: luthersystems-com-found-agent-api
- baseURL: https://agentsearch.luthersystems.com
  baseurl_source: declared
  description: The Search API from Luther Systems — 1 operation(s) for search.
  name: Luther Systems Search API
  phrasing_intents:
  - id: postApiSearch
    intent: Search the AI agent index
    question: Which AI agents best match my natural-language query?
  phrasing_ops: 1
  slug: luthersystems-com-search-api
- baseURL: https://agentsearch.luthersystems.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Stats API from Luther Systems — 1 operation(s) for stats.
  name: Luther Systems Stats API
  phrasing_intents:
  - id: getApiStats
    intent: Get index summary stats
    question: What are the overall stats for the AgentSearch index?
  phrasing_ops: 1
  slug: luthersystems-com-stats-api
- baseURL: https://agentsearch.luthersystems.com
  baseurl_source: declared
  conformant_ops: 0
  description: The .well Known API from Luther Systems — 1 operation(s) for .well known.
  name: Luther Systems .well Known API
  phrasing_intents:
  - id: getWellKnownAgentJson
    intent: Get the A2A agent card for AgentSearch
    question: What skills does AgentSearch advertise for its agents?
  phrasing_ops: 1
  slug: luthersystems-com-well-known-api
artifact_total: 23
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://agentsearch.luthersystems.com/.well-known/agent-card.json
- group: other
  href: https://artifacts.apis.io/luthersystems-com/overlays/luthersystems-com-agentsearch-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/luthersystems-com-agentsearch-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/luthersystems-com/skills/luthersystems-com-agentsearch-find-agent.md
  title: ''
  type: AgentSkill
  url: skills/luthersystems-com-agentsearch-find-agent.md
- group: company
  title: ''
  type: Website
  url: https://luthersystems.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.luthersystems.com/
- group: docs
  title: ''
  type: APIReference
  url: https://agentsearch.luthersystems.com/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/luthersystems/docs/blob/main/common-operation-script/quickstart/README.md
- group: operate
  title: ''
  type: Support
  url: https://www.luthersystems.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.luthersystems.com/insights
- group: other
  title: ''
  type: CaseStudies
  url: https://www.luthersystems.com/case-studies
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/luthersystems
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/luther-systems
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.luthersystems.com/privacy-policy
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.luthersystems.com/cookie-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.luthersystems.com/privacy-policy
- group: operate
  href: https://artifacts.apis.io/luthersystems-com/changelog/luthersystems-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/luthersystems-com-changelog.yml
- group: operate
  title: Luther Platform release notes (provider-hosted)
  type: ChangeLog
  url: https://github.com/luthersystems/docs/blob/main/release-notes.md
- group: auth
  title: ''
  type: Security
  url: https://github.com/luthersystems/insideout-agent-skills/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/luthersystems-com/security/luthersystems-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/luthersystems-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/luthersystems-com/security/luthersystems-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/luthersystems-com-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/luthersystems-com/well-known/luthersystems-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/luthersystems-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/luthersystems-com/a2a/luthersystems-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/luthersystems-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/luthersystems-com/mcp/luthersystems-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/luthersystems-com-mcp.yml
- group: build
  href: https://artifacts.apis.io/luthersystems-com/mcp/luthersystems-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/luthersystems-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/luthersystems-com/llms/luthersystems-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/luthersystems-com-llms.txt
- group: agent
  title: AgentSearch llms.txt (provider-hosted)
  type: LLMsTxt
  url: https://agentsearch.luthersystems.com/llms.txt
- group: agent
  title: InsideOut llms.txt (provider-hosted)
  type: LLMsTxt
  url: https://insideout.luthersystems.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/luthersystems-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  title: InsideOut SKILL.md (provider-published)
  type: AgentSkill
  url: https://github.com/luthersystems/insideout-agent-skills/blob/main/SKILL.md
- group: agent
  title: Substrate SKILL.md (provider-published)
  type: AgentSkill
  url: https://github.com/luthersystems/substrate-agent-skills/blob/main/SKILL.md
- group: other
  href: https://artifacts.apis.io/luthersystems-com/grpc/luthersystems-protos/pdfserv/v1/service.proto
  title: ''
  type: Protobuf
  url: grpc/luthersystems-protos/pdfserv/v1/service.proto
- group: build
  href: https://artifacts.apis.io/luthersystems-com/packages/luthersystems-com-packages.yml
  title: ''
  type: Packages
  url: packages/luthersystems-com-packages.yml
- group: build
  href: https://artifacts.apis.io/luthersystems-com/packages/luthersystems-com-packages.yml
  title: ''
  type: SDKs
  url: packages/luthersystems-com-packages.yml
- group: build
  href: https://artifacts.apis.io/luthersystems-com/cli/luthersystems-com-cli.yml
  title: ''
  type: CLI
  url: cli/luthersystems-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/luthersystems-com/authentication/luthersystems-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/luthersystems-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/luthersystems-com/conventions/luthersystems-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/luthersystems-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/luthersystems-com/errors/luthersystems-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/luthersystems-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/luthersystems-com/lifecycle/luthersystems-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/luthersystems-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/luthersystems-com/conformance/luthersystems-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/luthersystems-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/luthersystems-com/data-model/luthersystems-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/luthersystems-com-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/luthersystems-com/plans/luthersystems-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/luthersystems-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/luthersystems-com/rate-limits/luthersystems-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/luthersystems-com-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/luthersystems-com/regulatory/luthersystems-com-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/luthersystems-com-regulatory-posture.yml
- group: other
  href: https://artifacts.apis.io/luthersystems-com/privacy/luthersystems-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/luthersystems-com-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/luthersystems/insideout-terraform-presets
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/luthersystems/insideout-claude-code
created: '2026-09-19'
description: 'Luther Systems is a London- and Campbell, CA-based enterprise software company (Luther Systems Limited and Luther Systems US Incorporated) whose Luther Platform automates end-to-end enterprise processes — "Deep Process Automation" — for customers such as Allianz and DLA Piper''s TOKO, running business logic (ELPS "phyla") on the Substrate runtime over Hyperledger Fabric with ConnectorHub integrations, a shiroclient JSON-RPC gateway, LutherAuth identity and Buf-managed Protobuf contracts. Its public, agent-native surface is two products: AgentSearch (agentsearch.luthersystems.com) — a free, no-auth, daily-scored index of ~4,300 AI agents and MCP servers exposed as an OpenAPI 3.1 HTTP API, a hosted Streamable HTTP MCP server (5 tools) plus an npm stdio package, and an A2A 0.3.0 agent card with a live JSON-RPC endpoint — and InsideOut (Riley) — an agentic cloud architect that designs, prices, generates Terraform for, deploys and inspects AWS/GCP infrastructure through a hosted
  MCP server at app.luthersystems.com (24 tools, session-scoped, no keys for design), an A2A 0.3 card, provider-published Agent Skills, Claude Code / Kiro / Cursor plugins and a Docker image. The enterprise platform ships Go SDKs, the shirotester CLI (with a local MCP server), the mars infrastructure CLI and a public docs repository with dated release notes.'
finops:
- has_sources: true
  method: derived
  name: Luther Systems Finops
  primary_unit: ''
  service_category: ''
  slug: luthersystems-com-finops
  template: true
image: https://avatars.githubusercontent.com/u/20160060?v=4
layout: provider
mcp_servers:
- description: Luther Systems ships THREE provider-built MCP servers and documents each one itself. (1) AgentSearch — a hosted Streamable HTTP endpoint at https://agentsearch.luthersystems.com/api/mcp (protocol vers
  name: Luther Systems MCP Server
  slug: luthersystems-com-mcp-yml
- description: ''
  name: InsideOut hosted MCP endpoint (Streamable HTTP)
  slug: insideout-hosted-mcp-endpoint-streamable-http
modified: '2026-09-19'
name: Luther Systems
nav: Providers
network: true
overview: 'Luther Systems publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Agent API, Browse API, Found Agent API, and 8 more. Tagged areas include Agents, Agent Discovery, MCP, A2A, and Agent-Native.


  The Luther Systems catalog on APIs.io includes 1 Spectral governance ruleset.


  Luther Systems'' developer surface includes pricing, documentation, API reference, getting-started guide, support, engineering blog, changelog, and 39 more developer resources.'
plans:
- name: Luther Systems Plans Pricing
  plan_count: 1
  slug: luthersystems-com-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: Luther Systems Rate Limits
  slug: luthersystems-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Luther Systems API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: luthersystems-com-rules
score:
  band: developing
  composite: 52.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.53
      facet: regulatory
      mean: 16.6
      score: 26.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.77
  coverage:
    artifact_dirs: 36
    catalog_earned: 52.5
    catalog_earned_first_party: 16.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 31.8
    contract_quality: 54.6
    developer_ergonomics: 69.8
    discoverability: 66.7
    operational_transparency: 47.6
  previous_composite: 52.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 26.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/luthersystems-com/luthersystems-com-2026-10-11T110618.png
security:
- kind: authentication
  name: Luther Systems Authentication
  slug: luthersystems-com-authentication
  summary_line: 6 schemes
- kind: domain-security
  name: Luther Systems Domain Security
  slug: luthersystems-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Luther Systems Vulnerability Disclosure
  slug: luthersystems-com-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 3
skills:
- name: agentsearch-find-agent
  slug: luthersystems-com-agentsearch-find-agent
  url: https://artifacts.apis.io/luthersystems-com/skills/luthersystems-com-agentsearch-find-agent.md
- name: insideout
  slug: luthersystems-com-insideout-SKILL
  url: https://artifacts.apis.io/luthersystems-com/skills/luthersystems-com-insideout-SKILL.md
- name: substrate
  slug: luthersystems-com-substrate-SKILL
  url: https://artifacts.apis.io/luthersystems-com/skills/luthersystems-com-substrate-SKILL.md
slug: luthersystems-com
tags:
- Agents
- Agent Discovery
- MCP
- A2A
- Agent-Native
- Cloud Infrastructure
- Terraform
- Infrastructure as Code
- Process Automation
- Enterprise Automation
- Distributed Ledger
- Hyperledger Fabric
- Insurance
- Financial Services
- Open Source
website: https://luthersystems.com/
---
