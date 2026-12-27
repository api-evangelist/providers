---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: Terse Agentic Access
  operation_count: 32
  slug: terse-agentic-access
  summary_line: 32 operations · 10 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Hosted remote MCP server that lets Claude Code, Codex, Cursor and other coding agents list projects, describe deployments, list actors, run read-only SQL against actor databases, read logs and request
  name: Terse MCP Server
  slug: terse-mcp-server
- baseURL: https://api.useterse.ai
  baseurl_source: declared
  description: The Access API from Terse, for access.
  name: Terse Access API
  slug: terse-access-api
- baseURL: https://api.useterse.ai
  baseurl_source: declared
  description: The Actors API from Terse, for actors.
  name: Terse Actors API
  slug: terse-actors-api
- baseURL: https://api.useterse.ai
  baseurl_source: declared
  description: The Deployments API from Terse, for deployments.
  name: Terse Deployments API
  slug: terse-deployments-api
- baseURL: https://api.useterse.ai
  baseurl_source: declared
  description: The Discovery API from Terse, for discovery.
  name: Terse Discovery API
  slug: terse-discovery-api
- baseURL: https://api.useterse.ai
  baseurl_source: declared
  description: The Observability API from Terse, for observability.
  name: Terse Observability API
  slug: terse-observability-api
- baseURL: https://api.useterse.ai
  baseurl_source: declared
  description: The Sessions API from Terse, for sessions.
  name: Terse Sessions API
  slug: terse-sessions-api
- baseURL: https://api.useterse.ai
  baseurl_source: declared
  description: The WebSockets API from Terse, for websockets.
  name: Terse WebSockets API
  slug: terse-websockets-api
artifact_total: 28
common:
- group: auth
  href: https://artifacts.apis.io/terse/scopes/terse-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/terse-scopes.yml
- group: agent
  href: https://artifacts.apis.io/terse/agentic-access/terse-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/terse-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/terse/rate-limits/terse-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/terse-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/terse/plans/terse-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/terse-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/terse/rules/terse-rules.yml
  title: ''
  type: Spectral
  url: rules/terse-rules.yml
- group: design
  href: https://artifacts.apis.io/terse/json-ld/terse-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/terse-context.jsonld
- group: design
  href: https://artifacts.apis.io/terse/vocabulary/terse-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/terse-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/terse/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/terse/data-model/terse-data-model.yml
  title: ''
  type: DataModel
  url: data-model/terse-data-model.yml
- group: build
  href: https://artifacts.apis.io/terse/cli/terse-cli.yml
  title: ''
  type: CLI
  url: cli/terse-cli.yml
- group: operate
  href: https://artifacts.apis.io/terse/changelog/terse-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/terse-changelog.yml
- group: design
  href: https://artifacts.apis.io/terse/conventions/terse-conventions.yml
  title: ''
  type: Conventions
  url: conventions/terse-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/TerseAI/durable-actors/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/terse/security/terse-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/terse-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/terse/lifecycle/terse-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/terse-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/terse/lifecycle/terse-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/terse-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/terse/errors/terse-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/terse-problem-types.yml
- group: design
  href: https://artifacts.apis.io/terse/conformance/terse-conformance.yml
  title: ''
  type: Conformance
  url: conformance/terse-conformance.yml
- group: agent
  href: https://artifacts.apis.io/terse/llms/terse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/terse-llms.txt
- group: other
  href: https://artifacts.apis.io/terse/a2a/terse-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/terse-a2a.yml
- group: build
  href: https://artifacts.apis.io/terse/mcp/terse-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/terse-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/terse/mcp/terse-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/terse-mcp.yml
- group: agent
  href: https://artifacts.apis.io/terse/well-known/terse-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/terse-well-known.yml
- group: other
  href: https://artifacts.apis.io/terse/hosts/terse-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/terse-hosts.yml
- group: build
  href: https://artifacts.apis.io/terse/integrations/terse-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/terse-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/terse/vendors/terse-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/terse-vendors.yml
- group: build
  href: https://artifacts.apis.io/terse/packages/terse-packages.yml
  title: ''
  type: SDKs
  url: packages/terse-packages.yml
- group: build
  href: https://artifacts.apis.io/terse/packages/terse-packages.yml
  title: ''
  type: Packages
  url: packages/terse-packages.yml
- group: auth
  href: https://artifacts.apis.io/terse/authentication/terse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/terse-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.useterse.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.useterse.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.useterse.ai/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.useterse.ai/reference/typescript-sdk
- group: company
  title: ''
  type: Blog
  url: https://www.useterse.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TerseAI
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/TerseAI/durable-actors
- group: commercial
  title: ''
  type: Pricing
  url: https://www.useterse.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.useterse.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.useterse.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.useterse.ai/terms
- group: start
  title: ''
  type: Login
  url: https://app.useterse.ai
- group: start
  title: ''
  type: Console
  url: https://app.useterse.ai
- group: auth
  href: https://artifacts.apis.io/terse/security/terse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terse-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.useterse.ai/privacy
created: '2026-12-24'
description: 'Terse is a New York-based, Y Combinator-backed company that runs Terse Cloud, the managed hosted service for the open source, MIT-licensed Durable Actors project: serverless stateful actors for AI agents, chat and multiplayer collaboration. Each actor gets persisted fields, its own SQLite database, built-in WebSockets and alarms, and is built in TypeScript, deployed with the terse CLI, invoked over an HTTP API, and inspected by coding agents through a hosted remote MCP server. Compute is billed per second of requested CPU and memory.'
image: https://www.useterse.ai/og-image-v6.png
json_schemas:
- name: ActorSocketEffect
  property_count: 13
  slug: terse-actor-socket-effect
- name: Deployment
  property_count: 6
  slug: terse-deployment
- name: Inventory
  property_count: 3
  slug: terse-inventory
- name: PublicActorContract
  property_count: 3
  slug: terse-public-actor-contract
- name: ResourceUsage
  property_count: 4
  slug: terse-resource-usage
- name: SocketSession
  property_count: 12
  slug: terse-socket-session
jsonld:
- class_count: 40
  name: Terse Context
  property_count: 119
  slug: terse-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.useterse.ai requiring OAuth; 12 tools listed.
  name: Terse MCP Server
  slug: terse-mcp-server
modified: '2026-12-24'
name: Terse
nav: Providers
network: true
overview: 'Terse publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Access API, Actors API, Deployments API, and 5 more. Tagged areas include Company, Durable Actors, Serverless, Stateful Computing, and AI Agents.


  The Terse catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Terse''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, API reference, engineering blog, and 37 more developer resources.'
plans:
- name: Terse Plans Pricing
  plan_count: 1
  slug: terse-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 8
  name: Terse Rate Limits
  slug: terse-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Terse API Rules
  rule_count: 54
  severity_counts:
    error: 39
    hint: 0
    info: 5
    warn: 10
  slug: terse-rules
scopes:
- name: Terse Scopes
  scope_count: 4
  slug: terse-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 64.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.65
      facet: regulatory
      mean: 15.1
      score: 46.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.62
  coverage:
    artifact_dirs: 30
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 64.8
    developer_ergonomics: 76.7
    discoverability: 75.0
    operational_transparency: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 46.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Terse Authentication
  slug: terse-authentication
  summary_line: apiKey/http/oauth2 · 6 schemes
- kind: domain-security
  name: Terse Domain Security
  slug: terse-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Terse Vulnerability Disclosure
  slug: terse-vulnerability-disclosure
  summary_line: contact published
skill_count: 4
skills:
- name: durable-actors-quickstart
  slug: durable-actors-quickstart
  url: https://artifacts.apis.io/terse/skills/durable-actors-quickstart.md
- name: terse-deploy-and-configure
  slug: terse-deploy-and-configure
  url: https://artifacts.apis.io/terse/skills/terse-deploy-and-configure.md
- name: terse-invoke-actor
  slug: terse-invoke-actor
  url: https://artifacts.apis.io/terse/skills/terse-invoke-actor.md
- name: terse-observe-actors
  slug: terse-observe-actors
  url: https://artifacts.apis.io/terse/skills/terse-observe-actors.md
slug: terse
tags:
- Company
- Durable Actors
- Serverless
- Stateful Computing
- AI Agents
- WebSocket
- Multiplayer
- Developer Tools
- MCP
- Open Source
website: https://www.useterse.ai/
---
