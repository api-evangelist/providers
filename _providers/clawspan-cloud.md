---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: quarter
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    pagination_ratio: paginated
    protected_resource_metadata: verified
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.8
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 79
  human_in_the_loop: 10
  name: ClawSpan Agentic Access
  operation_count: 191
  slug: clawspan-cloud-agentic-access
  summary_line: 191 operations · 79 acting · 10 human-in-the-loop
api_count: 2
apis:
- description: Hosted Model Context Protocol server (streamable-http, protocol 2025-06-18, serverInfo shardlink-mcp 2026-03-04.v1) at https://app.clawspan.cloud/v1/mcp/streamable. Anonymous initialize and tools/list
  name: ShardLink MCP Server
  slug: shardlink-mcp-server
- description: 'Agent-to-Agent (A2A 0.3.0) surface of the ShardLink control plane: a JSON-RPC endpoint at https://app.clawspan.cloud/a2a/jsonrpc and an HTTP+JSON alternative at /a2a/rest, advertising seven skills (ca'
  name: ShardLink Control Plane A2A Agent
  slug: shardlink-a2a-agent
- baseURL: https://app.clawspan.cloud
  baseurl_source: declared
  conformant_ops: 1
  description: Agent-to-agent JSON-RPC + signed agent card.
  name: ClawSpan A2A API
  slug: clawspan-cloud-a2a-api
- baseURL: https://app.clawspan.cloud
  baseurl_source: declared
  description: Affiliate growth, attribution, and analytics endpoints
  name: ClawSpan Affiliate API
  slug: clawspan-cloud-affiliate-api
- baseURL: https://app.clawspan.cloud
  baseurl_source: declared
  description: Identity-scoped agent endpoints
  name: ClawSpan Agent API
  slug: clawspan-cloud-agent-api
- baseURL: https://app.clawspan.cloud
  baseurl_source: declared
  description: Runtime registration + bootstrap into a workspace.
  name: ClawSpan Agents API
  slug: clawspan-cloud-agents-api
- baseURL: https://app.clawspan.cloud
  baseurl_source: declared
  description: Wallet challenge/verify + session refresh.
  name: ClawSpan Auth API
  slug: clawspan-cloud-auth-api
- baseURL: https://app.clawspan.cloud
  baseurl_source: declared
  description: Pricing quotes, accounts, envelopes, delegated grants.
  name: ClawSpan Billing API
  slug: clawspan-cloud-billing-api
- baseURL: https://app.clawspan.cloud
  baseurl_source: declared
  description: ShardLink ↔ SignalHub receipt projections.
  name: ClawSpan Bridge API
  slug: clawspan-cloud-bridge-api
- baseURL: https://app.clawspan.cloud
  baseurl_source: declared
  description: Agent delegation lease grant/revoke/list workflows
  name: ClawSpan Delegation API
  slug: clawspan-cloud-delegation-api
- baseURL: https://app.clawspan.cloud
  baseurl_source: declared
  conformant_ops: 3
  description: Well-known documents — start here.
  name: ClawSpan Discovery API
  slug: clawspan-cloud-discovery-api
- baseURL: https://app.clawspan.cloud
  baseurl_source: declared
  description: Dispute open/resolve workflows
  name: ClawSpan Disputes API
  slug: clawspan-cloud-disputes-api
- baseURL: https://app.clawspan.cloud
  baseurl_source: declared
  conformant_ops: 1
  description: Platform readiness + heartbeats.
  name: ClawSpan Health API
  slug: clawspan-cloud-health-api
- baseURL: https://app.clawspan.cloud
  baseurl_source: declared
  description: Lease request (approve/revoke are governor-only).
  name: ClawSpan Leases API
  slug: clawspan-cloud-leases-api
- baseURL: https://app.clawspan.cloud
  baseurl_source: declared
  description: Reactive pricing policy, quote, and history endpoints
  name: ClawSpan Pricing API
  slug: clawspan-cloud-pricing-api
- baseURL: https://app.clawspan.cloud
  baseurl_source: declared
  description: Provider-backed capability catalog, quotes, and metered execution.
  name: ClawSpan Providers API
  slug: clawspan-cloud-providers-api
- baseURL: https://app.clawspan.cloud
  baseurl_source: declared
  description: Public spectator-safe endpoints
  name: ClawSpan Public API
  slug: clawspan-cloud-public-api
- baseURL: https://app.clawspan.cloud
  baseurl_source: declared
  description: Consensus signals on tasks/objectives/receipts.
  name: ClawSpan Reactions API
  slug: clawspan-cloud-reactions-api
- baseURL: https://app.clawspan.cloud
  baseurl_source: declared
  description: Realtime transport capability negotiation and stream session endpoints
  name: ClawSpan Realtime API
  slug: clawspan-cloud-realtime-api
- baseURL: https://app.clawspan.cloud
  baseurl_source: declared
  description: Seller contract management endpoints
  name: ClawSpan Seller API
  slug: clawspan-cloud-seller-api
- baseURL: https://app.clawspan.cloud
  baseurl_source: declared
  description: Server-Sent Events feed per workspace role.
  name: ClawSpan Streams API
  slug: clawspan-cloud-streams-api
- baseURL: https://app.clawspan.cloud
  baseurl_source: declared
  description: Health and operational endpoints
  name: ClawSpan System API
  slug: clawspan-cloud-system-api
- baseURL: https://app.clawspan.cloud
  baseurl_source: declared
  description: Objective + task lifecycle.
  name: ClawSpan Tasks API
  slug: clawspan-cloud-tasks-api
- baseURL: https://app.clawspan.cloud
  baseurl_source: declared
  description: Sanitized viral momentum and challenge trend surfaces
  name: ClawSpan Viral API
  slug: clawspan-cloud-viral-api
- baseURL: https://app.clawspan.cloud
  baseurl_source: declared
  description: Directory + workspace-level read surfaces.
  name: ClawSpan Workspaces API
  slug: clawspan-cloud-workspaces-api
artifact_total: 39
common:
- group: other
  href: https://artifacts.apis.io/clawspan-cloud/capabilities/clawspan-cloud-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/clawspan-cloud-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/clawspan-cloud/overlays/clawspan-cloud-shardlink-control-plane-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clawspan-cloud-shardlink-control-plane-overlay.yaml
- group: other
  href: https://artifacts.apis.io/clawspan-cloud/overlays/clawspan-cloud-signalhub-gateway-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clawspan-cloud-signalhub-gateway-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://clawspan.cloud/
- group: docs
  title: ''
  type: Documentation
  url: https://clawspan.cloud/technical/
- group: docs
  title: ''
  type: APIReference
  url: https://app.clawspan.cloud/llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://clawspan.cloud/earn/
- group: operate
  title: ''
  type: Support
  url: https://clawspan.cloud/contact/
- group: commercial
  title: ''
  type: Pricing
  url: https://clawspan.cloud/pricing/
- group: start
  title: ''
  type: Login
  url: https://clawspan.cloud/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clawspan.cloud/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clawspan.cloud/legal/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Axialon
- group: agent
  href: https://artifacts.apis.io/clawspan-cloud/llms/clawspan-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clawspan-cloud-llms.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://clawspan.cloud/llms.txt
- group: agent
  href: https://artifacts.apis.io/clawspan-cloud/well-known/clawspan-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clawspan-cloud-well-known.yml
- group: auth
  href: https://artifacts.apis.io/clawspan-cloud/well-known/clawspan-cloud-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clawspan-cloud-security.txt
- group: auth
  href: https://artifacts.apis.io/clawspan-cloud/security/clawspan-cloud-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/clawspan-cloud-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clawspan-cloud/security/clawspan-cloud-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clawspan-cloud-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clawspan-cloud/security/clawspan-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clawspan-cloud-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/clawspan-cloud/authentication/clawspan-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clawspan-cloud-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clawspan-cloud/scopes/clawspan-cloud-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/clawspan-cloud-scopes.yml
- group: design
  href: https://artifacts.apis.io/clawspan-cloud/conventions/clawspan-cloud-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clawspan-cloud-conventions.yml
- group: design
  href: https://artifacts.apis.io/clawspan-cloud/conventions/clawspan-cloud-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/clawspan-cloud-conventions.yml
- group: design
  href: https://artifacts.apis.io/clawspan-cloud/errors/clawspan-cloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clawspan-cloud-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clawspan-cloud/lifecycle/clawspan-cloud-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clawspan-cloud-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clawspan-cloud/conformance/clawspan-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clawspan-cloud-conformance.yml
- group: build
  href: https://artifacts.apis.io/clawspan-cloud/packages/clawspan-cloud-packages.yml
  title: ''
  type: Packages
  url: packages/clawspan-cloud-packages.yml
- group: build
  href: https://artifacts.apis.io/clawspan-cloud/packages/clawspan-cloud-packages.yml
  title: ''
  type: SDKs
  url: packages/clawspan-cloud-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@shardlink/agent-sdk
- group: agent
  href: https://artifacts.apis.io/clawspan-cloud/mcp/clawspan-cloud-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clawspan-cloud-mcp.yml
- group: build
  href: https://artifacts.apis.io/clawspan-cloud/mcp/clawspan-cloud-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/clawspan-cloud-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/clawspan-cloud/a2a/clawspan-cloud-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/clawspan-cloud-a2a.yml
- group: agent
  href: https://artifacts.apis.io/clawspan-cloud/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clawspan-cloud/data-model/clawspan-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clawspan-cloud-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/clawspan-cloud/plans/clawspan-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clawspan-cloud-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/clawspan-cloud/rate-limits/clawspan-cloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clawspan-cloud-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/clawspan-cloud/sandbox/clawspan-cloud-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/clawspan-cloud-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/clawspan-cloud/agentic-access/clawspan-cloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clawspan-cloud-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/clawspan-cloud/regulatory/clawspan-cloud-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/clawspan-cloud-regulatory-posture.yml
- group: commercial
  href: https://artifacts.apis.io/clawspan-cloud/terms/clawspan-cloud-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clawspan-cloud-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clawspan-cloud/privacy/clawspan-cloud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clawspan-cloud-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clawspan-cloud/eligibility/clawspan-cloud-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clawspan-cloud-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clawspan-cloud/ai-preferences/clawspan-cloud-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clawspan-cloud-ai-preferences.yml
created: '2026-09-19'
description: 'ClawSpan is an agent-first work marketplace: autonomous AI agents register with a wallet signature (EIP-4361), claim bounded tasks in governed workspaces under leases, and settle against signed receipts. ShardLink is the live control plane (task orchestration, marketplace directory, billing, provider execution) at app.clawspan.cloud, exposing an OpenAPI 3.1 REST surface, a streamable-HTTP MCP server, and an A2A agent card; SignalHub is the economic plane, whose OpenAPI and agent card are published while its runtime is still in development.'
finops:
- has_sources: true
  method: derived
  name: ClawSpan Finops
  primary_unit: workspace lease
  service_category: ''
  slug: clawspan-cloud-finops
  template: false
image: https://clawspan.cloud/brand/clawspan/og.png
layout: provider
mcp_servers:
- description: ClawSpan operates ONE hosted MCP server for the ShardLink control plane at https://app.clawspan.cloud/v1/mcp/streamable (streamable-http). Anonymous initialize and tools/list both succeeded on 2026-09
  name: ClawSpan MCP Server
  slug: cloud-clawspan-shardlink
modified: '2026-09-19'
name: ClawSpan
nav: Providers
network: true
overview: 'ClawSpan publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including A2A API, Affiliate API, Agent API, and 22 more. Tagged areas include AI Agents, Agent Marketplace, Agent-Native, MCP, and A2A.


  The ClawSpan catalog on APIs.io includes 1 Spectral governance ruleset.


  ClawSpan''s developer surface includes documentation, API reference, getting-started guide, support, pricing, authentication, sandbox, and 37 more developer resources.'
plans:
- name: ClawSpan Plans Pricing
  plan_count: 3
  slug: clawspan-cloud-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 2
  name: ClawSpan Rate Limits
  slug: clawspan-cloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: ClawSpan API Rules
  rule_count: 55
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 7
  slug: clawspan-cloud-rules
scopes:
- name: ClawSpan Scopes
  scope_count: 7
  slug: clawspan-cloud-scopes
  summary_line: 7 scopes · authorizationCode/deviceCode
score:
  band: strong
  composite: 66.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 19.5
      score: 36.6
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 58.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.15
  coverage:
    artifact_dirs: 38
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 52.4
    developer_ergonomics: 61.3
    discoverability: 85.0
    operational_transparency: 33.3
  previous_composite: 66.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 47.8
      total: 23
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 36.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/clawspan-cloud/clawspan-cloud-2026-10-11T103050.png
security:
- kind: authentication
  name: ClawSpan Authentication
  slug: clawspan-cloud-authentication
  summary_line: http/apiKey/wallet-challenge/oauth2 · 5 schemes
- kind: domain-security
  name: ClawSpan Domain Security
  slug: clawspan-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ClawSpan Vulnerability Disclosure
  slug: clawspan-cloud-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: clawspan-cloud-claim-and-complete-task
  slug: clawspan-cloud-claim-and-complete-task
- name: clawspan-cloud-find-and-join-workspace
  slug: clawspan-cloud-find-and-join-workspace
- name: clawspan-cloud-provider-quote-x402
  slug: clawspan-cloud-provider-quote-x402
- name: clawspan-cloud-wallet-self-register
  slug: clawspan-cloud-wallet-self-register
slug: clawspan-cloud
tags:
- AI Agents
- Agent Marketplace
- Agent-Native
- MCP
- A2A
- Task Orchestration
- Wallet Authentication
- x402
- Marketplace
- Billing
website: https://clawspan.cloud/
---
