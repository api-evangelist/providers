---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.3
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 30
  human_in_the_loop: 0
  name: Arcade.dev Agentic Access
  operation_count: 56
  slug: arcade-dev-agentic-access
  summary_line: 56 operations · 30 acting
api_count: 10
apis:
- baseURL: https://api.arcade.dev
  baseurl_source: spec
  description: The Authorization API from arcade-dev — 4 operation(s) for authorization.
  name: arcade-dev Authorization API
  slug: arcade-dev-authorization-api
- baseURL: https://api.arcade.dev
  baseurl_source: spec
  description: The Gateways API from arcade-dev — 3 operation(s) for gateways.
  name: arcade-dev Gateways API
  slug: arcade-dev-gateways-api
- baseURL: https://api.arcade.dev
  baseurl_source: spec
  description: The Hooks API from arcade-dev — 3 operation(s) for hooks.
  name: arcade-dev Hooks API
  slug: arcade-dev-hooks-api
- baseURL: https://api.arcade.dev
  baseurl_source: spec
  description: The LLM API from arcade-dev — 1 operation(s) for llm.
  name: arcade-dev LLM API
  slug: arcade-dev-llm-api
- baseURL: https://api.arcade.dev
  baseurl_source: spec
  conformant_ops: 2
  description: The Operations API from arcade-dev — 3 operation(s) for operations.
  name: arcade-dev Operations API
  slug: arcade-dev-operations-api
- baseURL: https://api.arcade.dev
  baseurl_source: spec
  description: The Plugins API from arcade-dev — 2 operation(s) for plugins.
  name: arcade-dev Plugins API
  slug: arcade-dev-plugins-api
- baseURL: https://api.arcade.dev
  baseurl_source: declared
  description: The Admin API from Arcade.dev, for admin.
  name: Arcade.dev Admin API
  slug: arcade-dev-admin-api
- baseURL: https://api.arcade.dev
  baseurl_source: declared
  description: Discover tools, inspect their authorization requirements, and execute them by name.
  name: Arcade.dev Tools API
  slug: arcade-dev-tools-api
artifact_total: 91
collections:
- collection_type: postman
  name: Arcade Admin API
  slug: postman-arcade-dev-admin-api
- collection_type: postman
  name: Arcade Admin Authorization API
  slug: postman-arcade-dev-authorization-api
- collection_type: postman
  name: Arcade Admin Gateways API
  slug: postman-arcade-dev-gateways-api
- collection_type: postman
  name: Arcade Admin Hooks API
  slug: postman-arcade-dev-hooks-api
- collection_type: postman
  name: Arcade Admin LLM API
  slug: postman-arcade-dev-llm-api
- collection_type: postman
  name: Arcade Admin Operations API
  slug: postman-arcade-dev-operations-api
- collection_type: postman
  name: Arcade Admin Plugins API
  slug: postman-arcade-dev-plugins-api
- collection_type: postman
  name: Arcade Admin Tools API
  slug: postman-arcade-dev-tools-api
- collection_type: open
  name: Arcade Admin API
  slug: open-arcade-admin-api
- collection_type: open
  name: Arcade Authorization API
  slug: open-arcade-auth-api
- collection_type: open
  name: Arcade Admin API
  slug: open-arcade-dev-admin-api
- collection_type: open
  name: Arcade Admin Authorization API
  slug: open-arcade-dev-authorization-api
- collection_type: open
  name: Arcade Admin Gateways API
  slug: open-arcade-dev-gateways-api
- collection_type: open
  name: Arcade Admin Hooks API
  slug: open-arcade-dev-hooks-api
- collection_type: open
  name: Arcade Admin LLM API
  slug: open-arcade-dev-llm-api
- collection_type: open
  name: Arcade Admin Operations API
  slug: open-arcade-dev-operations-api
- collection_type: open
  name: Arcade Admin Plugins API
  slug: open-arcade-dev-plugins-api
- collection_type: open
  name: Arcade Admin Tools API
  slug: open-arcade-dev-tools-api
- collection_type: open
  name: Arcade Gateways API
  slug: open-arcade-gateways-api
- collection_type: open
  name: Arcade Hooks API
  slug: open-arcade-hooks-api
- collection_type: open
  name: Arcade LLM API
  slug: open-arcade-llm-api
- collection_type: open
  name: Arcade Operations API
  slug: open-arcade-operations-api
- collection_type: open
  name: Arcade Plugins API
  slug: open-arcade-plugins-api
- collection_type: open
  name: Arcade Tools API
  slug: open-arcade-tools-api
- collection_type: open
  name: Arcade Workers API
  slug: open-arcade-workers-api
common:
- group: agent
  href: https://artifacts.apis.io/arcade-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/arcade-dev/cli/arcade-dev-cli.yml
  title: ''
  type: CLI
  url: cli/arcade-dev-cli.yml
- group: agent
  href: https://artifacts.apis.io/arcade-dev/mcp/arcade-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/arcade-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/arcade-dev/well-known/arcade-dev-arcade-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arcade-dev-arcade-security.txt
- group: design
  href: https://artifacts.apis.io/arcade-dev/rules/arcade-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/arcade-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/arcade-dev/rules/arcade-dev-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/arcade-dev-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/arcade-dev/data-model/arcade-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arcade-dev-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.arcade.dev/en/resources/security-research-program
- group: design
  href: https://artifacts.apis.io/arcade-dev/errors/arcade-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/arcade-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/arcade-dev/conformance/arcade-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arcade-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/arcade-dev/llms/arcade-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arcade-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/arcade-dev/a2a/arcade-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/arcade-dev-a2a.yml
- group: auth
  href: https://artifacts.apis.io/arcade-dev/well-known/arcade-dev-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arcade-dev-www-security.txt
- group: auth
  href: https://artifacts.apis.io/arcade-dev/well-known/arcade-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arcade-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/arcade-dev/well-known/arcade-dev-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arcade-dev-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/arcade-dev/well-known/arcade-dev-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arcade-dev-app-security.txt
- group: auth
  href: https://artifacts.apis.io/arcade-dev/well-known/arcade-dev-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arcade-dev-api-security.txt
- group: agent
  href: https://artifacts.apis.io/arcade-dev/well-known/arcade-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arcade-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/arcade-dev/hosts/arcade-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arcade-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/arcade-dev/integrations/arcade-dev-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/arcade-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/arcade-dev/vendors/arcade-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arcade-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arcade.dev/terms-of-service/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.arcade.dev/
- group: start
  title: ''
  type: Sandbox
  url: https://api.arcade.dev/dashboard/playground/chat
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arcade.dev/privacy-policy
- group: docs
  title: ''
  type: APIReference
  url: https://www.arcade.dev/developers/
- group: auth
  href: https://artifacts.apis.io/arcade-dev/scopes/arcade-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/arcade-dev-scopes.yml
- group: auth
  href: https://artifacts.apis.io/arcade-dev/security/arcade-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/arcade-dev-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/arcade-dev/capabilities/arcade-dev-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/arcade-dev-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.arcade.dev/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/arcade-dev/overview
- group: agent
  href: https://artifacts.apis.io/arcade-dev/agentic-access/arcade-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arcade-dev-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/arcade-dev/security/arcade-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arcade-dev-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/arcade-dev/authentication/arcade-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arcade-dev-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://arcade.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arcade.dev
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.arcade.dev/home
- group: start
  title: ''
  type: Signup
  url: https://api.arcade.dev/dashboard/auth/login
- group: commercial
  title: ''
  type: Pricing
  url: https://arcade.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://arcade.dev/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.arcade.dev/home/release-notes
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ArcadeAI
- group: build
  title: ''
  type: SDKs
  url: https://github.com/ArcadeAI/arcade-py
- group: build
  title: ''
  type: SDKs
  url: https://github.com/ArcadeAI/arcade-js
- group: build
  title: ''
  type: SDKs
  url: https://github.com/ArcadeAI/arcade-go
- group: build
  title: ''
  type: SDKs
  url: https://github.com/ArcadeAI/arcade-java
- group: build
  title: ''
  type: SDKs
  url: https://github.com/ArcadeAI/arcade-dotnet
- group: build
  title: ''
  type: SDKs
  url: https://github.com/ArcadeAI/arcade-mcp
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/ArcadeAI/agent-templates
- group: build
  title: ''
  type: Tools
  url: https://github.com/ArcadeAI/blueprint-mcp
- group: build
  title: ''
  type: Tools
  url: https://github.com/ArcadeAI/agent-library
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/ArcadeAI/safeword
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/ArcadeAI/docs
- group: docs
  title: ''
  type: Documentation
  url: https://modelcontextprotocol.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arcade.dev/references/api
- group: build
  title: ''
  type: SDKs
  url: https://docs.arcade.dev/home/install/cli
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arcade.dev/home/auth-providers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arcade.dev/home/tools
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arcade.dev/home/build-tools
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arcade.dev/guides/mcp-gateways
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arcade.dev/guides/audit-logs
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arcade.dev/guides/contextual-access
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arcade.dev/guides/deployment
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arcade.dev/home/security
- group: docs
  title: ''
  type: Documentation
  url: https://arcade.dev/registry
- group: operate
  title: ''
  type: Forums
  url: https://discord.gg/arcadedev
- group: other
  title: ''
  type: X
  url: https://x.com/TryArcade
- group: commercial
  href: https://artifacts.apis.io/arcade-dev/plans/arcade-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arcade-dev-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/arcade-dev/rate-limits/arcade-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arcade-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/arcade-dev/finops/arcade-dev-finops.yml
  title: ''
  type: FinOps
  url: finops/arcade-dev-finops.yml
- group: design
  href: https://artifacts.apis.io/arcade-dev/rules/arcade-dev-rules.yml
  title: ''
  type: SpectralRules
  url: rules/arcade-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/arcade-dev/json-ld/arcade-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/arcade-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/arcade-dev/vocabulary/arcade-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arcade-dev-vocabulary.yml
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/arcadeai/arcade-dev-skills
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/arcadeai/arcade-mcp
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/arcadeai/safeword
created: '2026-05-25'
description: Arcade.dev (formerly Arcade AI) is the MCP runtime for production AI agents — a platform that lets agents safely take real-world actions across SaaS apps with per-user authorization, governed tool execution, and audit logging. The Arcade Engine exposes a Tools API for listing / authorizing / executing agent tools, an Authorization API that brokers OAuth and API-key grants across 40+ providers, an OpenAI-compatible LLM endpoint, Workers and MCP Gateways for routing, Hooks for governance, and an Admin API for control-plane configuration. Arcade ships with 7,000+ pre-built integrations across Google, Microsoft, Slack, GitHub, Salesforce, HubSpot, and more, plus an MCP server framework (arcade-mcp) and SDKs in Python, TypeScript, Go, Java/Kotlin, and .NET. Available as Arcade Cloud, VPC, on-prem, or air-gapped.
examples:
- key_count: 2
  name: Arcade Admin Secrets Set Example
  slug: arcade-admin-secrets-set-example
- key_count: 2
  name: Arcade Auth Authorize Example
  slug: arcade-auth-authorize-example
- key_count: 3
  name: Arcade Auth Status Example
  slug: arcade-auth-status-example
- key_count: 4
  name: Arcade Gateways Create Example
  slug: arcade-gateways-create-example
- key_count: 4
  name: Arcade Hooks Create Example
  slug: arcade-hooks-create-example
- key_count: 5
  name: Arcade Llm Chat Completions Example
  slug: arcade-llm-chat-completions-example
- key_count: 1
  name: Arcade Operations Health Example
  slug: arcade-operations-health-example
- key_count: 3
  name: Arcade Tools Authorize Example
  slug: arcade-tools-authorize-example
- key_count: 4
  name: Arcade Tools Execute Example
  slug: arcade-tools-execute-example
- key_count: 2
  name: Arcade Tools List Example
  slug: arcade-tools-list-example
- key_count: 3
  name: Arcade Workers Create Example
  slug: arcade-workers-create-example
features:
- MCP runtime engine for secure, multi-user AI agent tool calling
- 7,000+ pre-built tool integrations across SaaS apps
- Agent-optimized toolkits for Gmail, Google Calendar, Google Drive, Slack, Microsoft 365, Salesforce, HubSpot, GitHub, Jira, Asana, LinkedIn, Stripe, MongoDB, Postgres, and more
- User-scoped authorization (not service accounts) — agents act as the end-user with OAuth and API-key tokens managed by Arcade
- 40+ auth providers including Google, Microsoft, Slack, GitHub, Salesforce, HubSpot
- OpenAI-compatible chat completions endpoint with attached tools
- Self-hosted workers for executing tools inside the customer perimeter
- MCP gateways scoped per organization and project for MCP-client routing
- Audit logs and tool-execution hooks for SIEM and governance pipelines
- Tool authorization, tool execution, scheduled tools, formatted tools, and tool requirement inspection APIs
- Python (arcadepy), TypeScript (arcadejs), Go, Java/Kotlin, and .NET SDKs
- arcade-mcp MCP Server Framework and Tool Development library for custom toolkits
- Integrations with AG2, CrewAI, Google ADK, LangChain (Python / TypeScript), Mastra, OpenAI Agents, Spring AI, TanStack AI, and Vercel AI SDK
- 'Supported MCP clients: Cursor, Claude Desktop, Claude Code, VS Code, Microsoft Copilot Studio, GitHub Copilot'
- Cloud, VPC, on-premises, and air-gapped deployment options
- Usage-based pricing — Hobby free, Growth $25/mo plus overage, Enterprise custom
- Arcade Registry (Beta) for publishing, sharing, and monetizing agentic tools
- SSO/SAML, RBAC, and tenant isolation on Enterprise
finops:
- has_sources: true
  method: derived
  name: Arcade.dev Finops
  primary_unit: platform fee
  service_category: ''
  slug: arcade-dev-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/arcade-dev.png
json_schemas:
- name: Arcade Authorization
  property_count: 12
  slug: arcade-authorization
- name: schemas.AuthProviderCreateRequest
  property_count: 7
  slug: arcade-dev-schemas-auth-provider-create-request
- name: schemas.AuthProviderPatchRequest
  property_count: 6
  slug: arcade-dev-schemas-auth-provider-patch-request
- name: schemas.AuthProviderResponse
  property_count: 9
  slug: arcade-dev-schemas-auth-provider-response
- name: schemas.CreateWorkerRequest
  property_count: 5
  slug: arcade-dev-schemas-create-worker-request
- name: schemas.WorkerAuthorizeResponse
  property_count: 6
  slug: arcade-dev-schemas-worker-authorize-response
- name: schemas.WorkerResponse
  property_count: 8
  slug: arcade-dev-schemas-worker-response
- name: Arcade Hook
  property_count: 9
  slug: arcade-hook
- name: Arcade Tool Execution
  property_count: 10
  slug: arcade-tool-execution
- name: Arcade Tool
  property_count: 8
  slug: arcade-tool
- name: Arcade Worker
  property_count: 6
  slug: arcade-worker
json_structures:
- name: Arcade Authorization Structure
  property_count: 0
  slug: arcade-authorization-structure
- name: Arcade Tool Structure
  property_count: 0
  slug: arcade-tool-structure
- name: Arcade Worker Structure
  property_count: 0
  slug: arcade-worker-structure
jsonld:
- class_count: 34
  name: Arcade Dev Context
  property_count: 10
  slug: arcade-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.arcade.dev.
  name: Arcade.dev MCP Server
  slug: arcade-dev-mcp-yml
modified: '2026-09-16'
name: Arcade.dev
nav: Providers
network: true
overview: 'Arcade.dev publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including arcade-dev Authorization API, arcade-dev Gateways API, arcade-dev Hooks API, and 5 more. Tagged areas include Authorization, LLM, Plugins, Agents, and MCP.


  The Arcade.dev catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Arcade.dev''s developer surface includes CLI, sandbox, API reference, authentication, developer portal, documentation, getting-started guide, and 69 more developer resources.'
plans:
- name: Arcade.dev Plans Pricing
  plan_count: 3
  slug: arcade-dev-plans-pricing
- name: Arcade.dev Price Estimates
  plan_count: 0
  slug: arcade-dev-price-estimates
random_paper: 20
rate_limits:
- limit_count: 0
  name: Arcade.dev Rate Limits
  slug: arcade-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Arcade.dev — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: arcade-dev-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Arcade.dev API Rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 4
  slug: arcade-dev-rules
scopes:
- name: Arcade.dev Scopes
  scope_count: 3
  slug: arcade-dev-scopes
  summary_line: 3 scopes · authorizationCode/clientCredentials
score:
  band: exemplar
  composite: 76.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.33
      facet: regulatory
      mean: 15.1
      score: 37.3
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 68.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.98
  coverage:
    artifact_dirs: 42
    catalog_earned: 79.0
    catalog_earned_first_party: 12.0
    catalog_gap: 36.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 18.3
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 83.1
    developer_ergonomics: 91.3
    discoverability: 81.7
    operational_transparency: 28.6
  previous_composite: 57.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 87.5
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: rising
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/arcade-dev/arcade-dev-2026-06-20T172356.png
security:
- kind: authentication
  name: Arcade.dev Authentication
  slug: arcade-dev-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Arcade.dev Domain Security
  slug: arcade-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Arcade.dev Vulnerability Disclosure
  slug: arcade-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: arcade-dev-create-and-list-gateways
  slug: arcade-dev-create-and-list-gateways
- name: arcade-dev-create-and-retrieve-hook
  slug: arcade-dev-create-and-retrieve-hook
slug: arcade-dev
tags:
- Authorization
- LLM
- Plugins
- Agents
- MCP
- AI Agents
- Authentication
- Tool Calling
- Agent Infrastructure
- Integration
website: https://www.arcade.dev/
---
