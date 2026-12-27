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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 92
  human_in_the_loop: 3
  name: Upsolve AI Agentic Access
  operation_count: 158
  slug: upsolve-ai-agentic-access
  summary_line: 158 operations · 92 acting · 3 human-in-the-loop
api_count: 2
apis:
- description: Remote MCP server that exposes an Upsolve workspace to Claude, ChatGPT, Cursor and other MCP clients, documented at docs.upsolve.ai with the endpoint https://mcp.upsolve.ai/mcp.
  name: Upsolve MCP Server
  slug: upsolve-mcp-server
- baseURL: https://api.upsolve.ai
  baseurl_source: declared
  description: The Connection API from Upsolve AI, for connection.
  name: Upsolve AI Connection API
  slug: upsolve-ai-connection-api
- baseURL: https://api.upsolve.ai
  baseurl_source: declared
  description: The Projects API from Upsolve AI, for projects.
  name: Upsolve AI Projects API
  slug: upsolve-ai-projects-api
- baseURL: https://api.upsolve.ai
  baseurl_source: declared
  description: The Ucf API from Upsolve AI, for ucf.
  name: Upsolve AI Ucf API
  slug: upsolve-ai-ucf-api
- baseURL: https://api.upsolve.ai
  baseurl_source: declared
  description: The Workspaces API from Upsolve AI, for workspaces.
  name: Upsolve AI Workspaces API
  slug: upsolve-ai-workspaces-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/upsolve-ai/agentic-access/upsolve-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/upsolve-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/upsolve-ai/rate-limits/upsolve-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/upsolve-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/upsolve-ai/plans/upsolve-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/upsolve-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/upsolve-ai/rules/upsolve-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/upsolve-ai-rules.yml
- group: agent
  href: https://artifacts.apis.io/upsolve-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/upsolve-ai/components/upsolve-ai-components.yml
  title: ''
  type: Components
  url: components/upsolve-ai-components.yml
- group: build
  href: https://artifacts.apis.io/upsolve-ai/cli/upsolve-ai-cli.yml
  title: ''
  type: CLI
  url: cli/upsolve-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/upsolve-ai/conventions/upsolve-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/upsolve-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/upsolve-ai/conventions/upsolve-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/upsolve-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/upsolve-ai/sandbox/upsolve-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/upsolve-ai-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/upsolve-ai/lifecycle/upsolve-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/upsolve-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/upsolve-ai/lifecycle/upsolve-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/upsolve-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/upsolve-ai/errors/upsolve-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/upsolve-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/upsolve-ai/errors/upsolve-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/upsolve-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/upsolve-ai/conformance/upsolve-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/upsolve-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/upsolve-ai/overlays/upsolve-ai-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/upsolve-ai-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/upsolve-ai/llms/upsolve-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upsolve-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/upsolve-ai/a2a/upsolve-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/upsolve-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/upsolve-ai/mcp/upsolve-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/upsolve-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/upsolve-ai/mcp/upsolve-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/upsolve-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/upsolve-ai/well-known/upsolve-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/upsolve-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/upsolve-ai/hosts/upsolve-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/upsolve-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/upsolve-ai/integrations/upsolve-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/upsolve-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/upsolve-ai/vendors/upsolve-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/upsolve-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/upsolve-ai/packages/upsolve-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/upsolve-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/upsolve-ai/packages/upsolve-ai-packages.yml
  title: ''
  type: Packages
  url: packages/upsolve-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/upsolve-ai/authentication/upsolve-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/upsolve-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/upsolve-ai/security/upsolve-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upsolve-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://upsolve.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.upsolve.ai/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.upsolve.ai/api-reference/v2/migrate-from-v1
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.upsolve.ai/ai-agent-builder/setup-guide
- group: agent
  title: ''
  type: LLMSTxt
  url: https://docs.upsolve.ai/llms.txt
- group: operate
  title: ''
  type: Support
  url: https://support.upsolve.ai/
- group: company
  title: ''
  type: Blog
  url: https://upsolve.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://upsolve.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://ai-hub.upsolve.ai/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.upsolve.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://upsolve.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://upsolve.ai/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/upsolveai/
- group: other
  title: ''
  type: X
  url: https://x.com/upsolveAI
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Upsolve-AI
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/upsolve-ai
created: '2026-12-24'
description: Upsolve AI (Upsolve AI, Inc., a Y Combinator company) is a platform to build, deploy and evaluate grounded, governed data agents for analytics. Its Agent Context Studio provides the context layer for agentic analytics, connecting warehouses and dbt projects, embedding analytics agents in customer products with embed tokens, exposing workspaces as a remote MCP server for Claude, ChatGPT, Cursor and other clients, and offering Upsolve Local for running against your own PostgreSQL data.
image: https://framerusercontent.com/images/gdVTXO0oOEA558DtuGubsU6gKCg.png
layout: provider
mcp_servers:
- description: 'Upsolve publishes two remote MCP servers (Streamable HTTP, OAuth sign-in with an Upsolve account): the builder server "Upsolve" at https://mcp.upsolve.ai/mcp and the end-user server "Upsolve Analytics'
  name: Upsolve MCP Server
  slug: upsolve-mcp-server
modified: '2026-12-24'
name: Upsolve AI
nav: Providers
network: true
overview: 'Upsolve AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Connection API, Projects API, Ucf API, and 2 more. Tagged areas include Company, Analytics, Artificial Intelligence, AI Agents, and Embedded Analytics.


  The Upsolve AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Upsolve AI''s developer surface includes CLI, sandbox, authentication, documentation, API reference, getting-started guide, support, and 37 more developer resources.'
plans:
- name: Upsolve AI Plans Pricing
  plan_count: 4
  slug: upsolve-ai-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: Upsolve AI Rate Limits
  slug: upsolve-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Upsolve AI API Rules
  rule_count: 48
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 5
  slug: upsolve-ai-rules
score:
  band: strong
  composite: 57.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 15.1
      score: 24.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 54.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.75
  coverage:
    artifact_dirs: 26
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 55.1
    developer_ergonomics: 71.5
    discoverability: 75.0
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Upsolve AI Authentication
  slug: upsolve-ai-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Upsolve AI Domain Security
  slug: upsolve-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: build-a-canvas
  slug: upsolve-ai-build-a-canvas
  url: https://artifacts.apis.io/upsolve-ai/skills/upsolve-ai-build-a-canvas.md
- name: connect-a-database-and-create-a-workspace
  slug: upsolve-ai-connect-a-database-and-create-a-workspace
  url: https://artifacts.apis.io/upsolve-ai/skills/upsolve-ai-connect-a-database-and-create-a-workspace.md
- name: embed-analytics-for-a-user
  slug: upsolve-ai-embed-analytics-for-a-user
  url: https://artifacts.apis.io/upsolve-ai/skills/upsolve-ai-embed-analytics-for-a-user.md
- name: publish-and-deploy-a-workspace
  slug: upsolve-ai-publish-and-deploy-a-workspace
  url: https://artifacts.apis.io/upsolve-ai/skills/upsolve-ai-publish-and-deploy-a-workspace.md
- name: test-a-workspace-draft
  slug: upsolve-ai-test-a-workspace-draft
  url: https://artifacts.apis.io/upsolve-ai/skills/upsolve-ai-test-a-workspace-draft.md
slug: upsolve-ai
tags:
- Company
- Analytics
- Artificial Intelligence
- AI Agents
- Embedded Analytics
- Data
- MCP
website: https://upsolve.ai/
---
