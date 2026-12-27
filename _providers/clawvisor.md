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
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: Clawvisor Agentic Access
  operation_count: 12
  slug: clawvisor-agentic-access
  summary_line: 12 operations · 8 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.clawvisor.com
  baseurl_source: declared
  description: Local magic-link session exchange.
  name: Clawvisor Auth API
  phrasing_intents:
  - id: authMagic
    intent: Exchange a magic token for a refresh token
    question: How do I turn a magic token into a refresh token for local-mode sessions?
  phrasing_ops: 1
  slug: clawvisor-auth-api
- baseURL: https://app.clawvisor.com
  baseurl_source: declared
  description: Discover the services and actions available to the agent.
  name: Clawvisor Catalog API
  phrasing_intents:
  - id: fetchCatalog
    intent: List the agent service catalog
    question: Which services and actions can my agent use?
  phrasing_ops: 1
  slug: clawvisor-catalog-api
- baseURL: https://app.clawvisor.com
  baseurl_source: declared
  description: Execute authorized actions on downstream services through the gateway.
  name: Clawvisor Gateway API
  phrasing_intents:
  - id: gatewayRequest
    intent: Run an action on a downstream service
    question: How does an agent send a message through my email without touching my credentials?
  - id: executeGatewayRequest
    intent: Execute a pending gateway request
    question: How does a user's approval turn a pending gateway request into an action?
  phrasing_ops: 2
  slug: clawvisor-gateway-api
- baseURL: https://app.clawvisor.com
  baseurl_source: declared
  description: Declare, approve, expand, and complete task scopes.
  name: Clawvisor Tasks API
  phrasing_intents:
  - id: createTask
    intent: Declare a task scope for the agent
    question: How do I ask the agent to act on my Gmail or Slack?
  - id: listTasks
    intent: List my pending and completed tasks
    question: Which agent tasks have I declared but not yet approved?
  - id: getTask
    intent: Check a task's state
    question: Has my agent task been approved yet?
  - id: expandTask
    intent: Add an action to an existing task
    question: How do I let the agent send a Slack message without a new task?
  - id: completeTask
    intent: Mark a task complete
    question: How do I tell Clawvisor the agent task is done?
  phrasing_ops: 5
  slug: clawvisor-tasks-api
- baseURL: https://app.clawvisor.com
  baseurl_source: declared
  description: Mint and revoke scoped agent tokens (admin-gated).
  name: Clawvisor Tokens API
  phrasing_intents:
  - id: createToken
    intent: Mint a scoped agent token
    question: How do I mint a long-lived scoped token for an agent?
  - id: listTokens
    intent: List agent tokens
    question: Which agent tokens have been minted?
  - id: revokeToken
    intent: Revoke an agent token
    question: How do I revoke an agent token?
  phrasing_ops: 3
  slug: clawvisor-tokens-api
arazzos:
- description: Declare a read-scoped task, wait for the user to approve it, list and read messages through the gateway under scope, then complete the task. Every operationId is verified against openapi/clawvisor-gat
  name: Clawvisor — approve-scope-and-triage
  slug: clawvisor-triage-inbox
artifact_total: 21
asyncapis:
- description: ''
  name: Clawvisor Callbacks Webhooks
  slug: clawvisor-callbacks-webhooks
collections:
- collection_type: open
  name: Clawvisor Gateway Auth API
  slug: open-clawvisor-auth-api
- collection_type: open
  name: Clawvisor Gateway Auth Catalog API
  slug: open-clawvisor-catalog-api
- collection_type: open
  name: Clawvisor Auth Gateway API
  slug: open-clawvisor-gateway-api
- collection_type: open
  name: Clawvisor Gateway Auth Tasks API
  slug: open-clawvisor-tasks-api
- collection_type: open
  name: Clawvisor Gateway Auth Tokens API
  slug: open-clawvisor-tokens-api
common:
- group: commercial
  href: https://artifacts.apis.io/clawvisor/plans/clawvisor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clawvisor-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.clawvisor.com/blog
- group: other
  href: https://artifacts.apis.io/clawvisor/capabilities/clawvisor-capability-edges.yml
  title: Clawvisor Business Capability Map
  type: CapabilityMap
  url: capabilities/clawvisor-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.clawvisor.com/
- group: other
  href: https://artifacts.apis.io/clawvisor/overlays/clawvisor-gateway-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clawvisor-gateway-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://clawvisor.com
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/clawvisor/clawvisor/tree/main/docs
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/clawvisor/clawvisor#agent-integration
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/clawvisor/clawvisor#get-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clawvisor
- group: operate
  title: ''
  type: Support
  url: https://github.com/clawvisor/clawvisor/issues
- group: commercial
  title: ''
  type: Pricing
  url: https://clawvisor.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.clawvisor.com/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clawvisor.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clawvisor.com/privacy
- group: agent
  href: https://artifacts.apis.io/clawvisor/mcp/clawvisor-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clawvisor-mcp.yml
- group: agent
  href: https://artifacts.apis.io/clawvisor/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/clawvisor/llms/clawvisor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clawvisor-llms.txt
- group: agent
  href: https://artifacts.apis.io/clawvisor/well-known/clawvisor-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clawvisor-well-known.yml
- group: auth
  href: https://artifacts.apis.io/clawvisor/authentication/clawvisor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clawvisor-authentication.yml
- group: design
  href: https://artifacts.apis.io/clawvisor/conventions/clawvisor-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clawvisor-conventions.yml
- group: design
  href: https://artifacts.apis.io/clawvisor/errors/clawvisor-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clawvisor-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clawvisor/lifecycle/clawvisor-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clawvisor-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clawvisor/conformance/clawvisor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clawvisor-conformance.yml
- group: design
  href: https://artifacts.apis.io/clawvisor/data-model/clawvisor-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clawvisor-data-model.yml
- group: design
  href: https://artifacts.apis.io/clawvisor/asyncapi/clawvisor-callbacks-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/clawvisor-callbacks-webhooks.yml
- group: build
  href: https://artifacts.apis.io/clawvisor/packages/clawvisor-packages.yml
  title: ''
  type: Packages
  url: packages/clawvisor-packages.yml
- group: build
  href: https://artifacts.apis.io/clawvisor/cli/clawvisor-cli.yml
  title: ''
  type: CLI
  url: cli/clawvisor-cli.yml
- group: auth
  href: https://artifacts.apis.io/clawvisor/security/clawvisor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clawvisor-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/clawvisor/agentic-access/clawvisor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clawvisor-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/clawvisor/terms/clawvisor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clawvisor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clawvisor/privacy/clawvisor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clawvisor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clawvisor/eligibility/clawvisor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clawvisor-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clawvisor/ai-preferences/clawvisor-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clawvisor-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/clawvisor/cowork-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/clawvisor/cowork-plugin
created: '2026-07-17'
description: 'Clawvisor is the authorization layer for AI agents — a Y Combinator (Spring 2026) security gateway that sits between an AI agent and the tools it acts on (Gmail, Calendar, Drive, Contacts, GitHub, Slack, Notion, Linear, Stripe, Twilio, iMessage). Agents never hold downstream credentials: they declare a task describing their purpose and the service/action pairs they need, the user approves that scope once, and Clawvisor enforces restrictions, task scope, and LLM intent verification on every request before injecting vaulted, short-lived credentials, executing through an adapter, and writing a full audit trail. It ships open-core as a self-hostable Go daemon with a CLI, web dashboard, TUI, and an OAuth 2.1 MCP server, plus an official Claude Code plugin. Agents integrate over a plain HTTP gateway or MCP — no SDK or agent-code changes required.'
finops:
- has_sources: true
  method: derived
  name: Clawvisor Finops
  primary_unit: calls
  service_category: ''
  slug: clawvisor-finops
  template: false
image: https://raw.githubusercontent.com/clawvisor/clawvisor/main/web/public/favicon.svg
layout: provider
mcp_servers:
- description: Clawvisor operates an official MCP (Model Context Protocol) server exposed at the `/mcp` path of the gateway, authenticated with OAuth 2.1 (authorization server https://app.clawvisor.com, RFC 8414 met
  name: Clawvisor MCP Server
  slug: clawvisor
modified: '2026-10-06'
name: Clawvisor
nav: Providers
network: true
overview: 'Clawvisor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Auth API, Catalog API, Gateway API, and 2 more. Tagged areas include AI Agents, Authorization, Security, Identity, and Access Control.


  The Clawvisor catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Clawvisor''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 29 more developer resources.'
plans:
- name: Clawvisor Plans Pricing
  plan_count: 9
  slug: clawvisor-plans-pricing
- name: Clawvisor Price Estimates
  plan_count: 0
  slug: clawvisor-price-estimates
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Clawvisor API Rules
  rule_count: 62
  severity_counts:
    error: 59
    hint: 0
    info: 2
    warn: 1
  slug: clawvisor-rules
score:
  band: strong
  composite: 55.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.41
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 31.8
    contract_quality: 57.0
    developer_ergonomics: 72.1
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 55.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/clawvisor/clawvisor-2026-07-25T205527.png
security:
- kind: authentication
  name: Clawvisor Authentication
  slug: clawvisor-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Clawvisor Domain Security
  slug: clawvisor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: clawvisor-triage-inbox
  slug: clawvisor-triage-inbox
  url: https://artifacts.apis.io/clawvisor/skills/clawvisor-triage-inbox.md
slug: clawvisor
tags:
- AI Agents
- Authorization
- Security
- Identity
- Access Control
- MCP
- Credential Management
- Governance
- Developer Tools
website: https://www.clawvisor.com/
---
