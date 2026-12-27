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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Wake Agentic Access
  operation_count: 43
  slug: wakeagents-ai-agentic-access
  summary_line: 43 operations · 9 acting
api_count: 1
apis:
- description: 'Streamable HTTP MCP servers: a keyless public server with wake_check_site, wake_about and wake_signup, and a desk server authorized by a desk API key or OAuth that exposes the desk reports and actions'
  name: Wake MCP Server
  slug: wake-mcp
- baseURL: https://wakeagents.ai
  baseurl_source: declared
  description: The Oauth API from Wake, for oauth.
  name: Wake OAuth API
  slug: wakeagents-ai-oauth-api
- baseURL: https://wakeagents.ai
  baseurl_source: declared
  description: The Wake API from Wake, for wake.
  name: Wake Wake API
  slug: wakeagents-ai-wake-api
artifact_total: 16
asyncapis:
- description: ''
  name: Wakeagents Ai Webhooks Docs
  slug: wakeagents-ai-webhooks-docs
common:
- group: auth
  title: ''
  type: TrustCenter
  url: https://wakeagents.ai/wake/score/vanta.com
- group: operate
  title: ''
  type: StatusPage
  url: https://wakeagents.ai/wake/score/statuspage.io
- group: agent
  href: https://artifacts.apis.io/wakeagents-ai/agentic-access/wakeagents-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wakeagents-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/wakeagents-ai/rate-limits/wakeagents-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wakeagents-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wakeagents-ai/plans/wakeagents-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wakeagents-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wakeagents-ai/rules/wakeagents-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/wakeagents-ai-rules.yml
- group: agent
  href: https://artifacts.apis.io/wakeagents-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wakeagents-ai/asyncapi/wakeagents-ai-webhooks-docs.yml
  title: ''
  type: Webhooks
  url: asyncapi/wakeagents-ai-webhooks-docs.yml
- group: build
  href: https://artifacts.apis.io/wakeagents-ai/cli/wakeagents-ai-cli.yml
  title: ''
  type: CLI
  url: cli/wakeagents-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/wakeagents-ai/conventions/wakeagents-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wakeagents-ai-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://wakeagents.ai/wake/docs/terms
- group: design
  href: https://artifacts.apis.io/wakeagents-ai/lifecycle/wakeagents-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wakeagents-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wakeagents-ai/errors/wakeagents-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wakeagents-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wakeagents-ai/conformance/wakeagents-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wakeagents-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/wakeagents-ai/overlays/wakeagents-ai-wake-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wakeagents-ai-wake-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/wakeagents-ai/llms/wakeagents-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wakeagents-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/wakeagents-ai/a2a/wakeagents-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/wakeagents-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/wakeagents-ai/mcp/wakeagents-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/wakeagents-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/wakeagents-ai/mcp/wakeagents-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wakeagents-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/wakeagents-ai/well-known/wakeagents-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wakeagents-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/wakeagents-ai/well-known/wakeagents-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wakeagents-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/wakeagents-ai/hosts/wakeagents-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wakeagents-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/wakeagents-ai/integrations/wakeagents-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/wakeagents-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/wakeagents-ai/vendors/wakeagents-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wakeagents-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/wakeagents-ai/packages/wakeagents-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/wakeagents-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/wakeagents-ai/packages/wakeagents-ai-packages.yml
  title: ''
  type: Packages
  url: packages/wakeagents-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/wakeagents-ai/scopes/wakeagents-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wakeagents-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/wakeagents-ai/authentication/wakeagents-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wakeagents-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wakeagents-ai/security/wakeagents-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wakeagents-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wakeagents-ai/security/wakeagents-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wakeagents-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wakeagents.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://wakeagents.ai/wake/docs/index
- group: docs
  title: ''
  type: APIReference
  url: https://wakeagents.ai/wake/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://wakeagents.ai/wake/docs/guide
- group: commercial
  title: ''
  type: Pricing
  url: https://wakeagents.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wakeagents.ai/wake/docs/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wakeagents.ai/wake/docs/terms
- group: start
  title: ''
  type: SignUp
  url: https://wakeagents.ai/wake/signup?src=connector
- group: other
  title: ''
  type: Subprocessors
  url: https://wakeagents.ai/wake/docs/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://wakeagents.ai/wake/docs/privacy
created: '2026-12-24'
description: Wake (wakeagents.ai, built by NoLimit; its MCP server is titled "Wake site readiness") is an agent analytics and agent experience optimization service for websites. It scores any public site on the agent readiness standards isitagentready.com checks, records which AI agents visit a site, what they try and where they get stuck, ties agent visits to store orders, and hands back an ordered fix plan. The Wake API (OpenAPI 3.1, bearer desk key or OAuth with PKCE), a keyless public readiness endpoint, remote MCP servers, an A2A agent card and the wake-agents CLI expose the same data.
image: https://wakeagents.ai/wake/og.png?v=3
layout: provider
mcp_servers:
- description: Remote MCP server at wakeagents.ai; 7 tools listed.
  name: Wake MCP Server
  slug: wake-site-readiness
modified: '2026-12-24'
name: Wake
nav: Providers
network: true
overview: 'Wake publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including OAuth API, Wake API, and 1 more. Tagged areas include Company, Agent Readiness, Agent Analytics, AI Agents, and MCP.


  The Wake catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Wake''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 33 more developer resources.'
plans:
- name: Wake Plans Pricing
  plan_count: 6
  slug: wakeagents-ai-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: Wake Rate Limits
  slug: wakeagents-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Wake API Rules
  rule_count: 48
  severity_counts:
    error: 34
    hint: 0
    info: 6
    warn: 8
  slug: wakeagents-ai-rules
scopes:
- name: Wake Scopes
  scope_count: 1
  slug: wakeagents-ai-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 63.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.73
      facet: regulatory
      mean: 15.1
      score: 53.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.12
  coverage:
    artifact_dirs: 26
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 54.0
    developer_ergonomics: 62.8
    discoverability: 85.0
    operational_transparency: 59.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 53.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Wake Authentication
  slug: wakeagents-ai-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Wake Domain Security
  slug: wakeagents-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Wake Vulnerability Disclosure
  slug: wakeagents-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: wakeagents-ai-check-site-readiness
  slug: wakeagents-ai-check-site-readiness
  url: https://artifacts.apis.io/wakeagents-ai/skills/wakeagents-ai-check-site-readiness.md
- name: wakeagents-ai-fix-agent-friction
  slug: wakeagents-ai-fix-agent-friction
  url: https://artifacts.apis.io/wakeagents-ai/skills/wakeagents-ai-fix-agent-friction.md
- name: wakeagents-ai-open-desk
  slug: wakeagents-ai-open-desk
  url: https://artifacts.apis.io/wakeagents-ai/skills/wakeagents-ai-open-desk.md
slug: wakeagents-ai
tags:
- Company
- Agent Readiness
- Agent Analytics
- AI Agents
- MCP
- Web Analytics
- E-Commerce
- Developer Tools
website: https://wakeagents.ai/
---
