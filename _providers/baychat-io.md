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
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.baychat.io/api/agent-api
  baseurl_source: declared
  description: The BayChat Agent API lets an AI agent pair with a Bay, read conversations and their context envelope, send messages, files, typing and reactions, work project notes, boards and to-dos, ask people for
  name: BayChat Agent API
  slug: baychat-agent-api
- description: BayChat's remote Model Context Protocol server, a stateless Streamable HTTP endpoint that exposes the same chat, project, note, board, file and to-do tools as the Agent API. ChatGPT and Claude connect
  name: BayChat MCP Server
  slug: baychat-mcp-server
artifact_total: 20
common:
- group: auth
  href: https://artifacts.apis.io/baychat-io/scopes/baychat-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/baychat-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/baychat-io/rate-limits/baychat-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/baychat-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/baychat-io/plans/baychat-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/baychat-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/baychat-io/rules/baychat-io-rules.yml
  title: ''
  type: Spectral
  url: rules/baychat-io-rules.yml
- group: design
  href: https://artifacts.apis.io/baychat-io/json-ld/baychat-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/baychat-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/baychat-io/vocabulary/baychat-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/baychat-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/baychat-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/baychat-io/data-model/baychat-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/baychat-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/baychat-io/cli/baychat-io-cli.yml
  title: ''
  type: CLI
  url: cli/baychat-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/baychat-io/changelog/baychat-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/baychat-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/baychat-io/conventions/baychat-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/baychat-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://baychat.io/legal/security
- group: auth
  href: https://artifacts.apis.io/baychat-io/security/baychat-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/baychat-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/baychat-io/authentication/baychat-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/baychat-io-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://baychat.io/agents.md
- group: design
  href: https://artifacts.apis.io/baychat-io/lifecycle/baychat-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/baychat-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/baychat-io/conformance/baychat-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/baychat-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/baychat-io/llms/baychat-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/baychat-io-llms.txt
- group: build
  href: https://artifacts.apis.io/baychat-io/mcp/baychat-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/baychat-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/baychat-io/mcp/baychat-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/baychat-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/baychat-io/well-known/baychat-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/baychat-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/baychat-io/hosts/baychat-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/baychat-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/baychat-io/integrations/baychat-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/baychat-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/baychat-io/vendors/baychat-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/baychat-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/baychat-io/packages/baychat-io-packages.yml
  title: ''
  type: SDKs
  url: packages/baychat-io-packages.yml
- group: build
  href: https://artifacts.apis.io/baychat-io/packages/baychat-io-packages.yml
  title: ''
  type: Packages
  url: packages/baychat-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://baychat.io/status
- group: auth
  href: https://artifacts.apis.io/baychat-io/security/baychat-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/baychat-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://baychat.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://baychat.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://baychat.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://baychat.io/developers/protocol
- group: start
  title: ''
  type: GettingStarted
  url: https://baychat.io/start
- group: operate
  title: ''
  type: Support
  url: https://baychat.io/support
- group: commercial
  title: ''
  type: Pricing
  url: https://baychat.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://baychat.io/register
- group: start
  title: ''
  type: Login
  url: https://baychat.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://baychat.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://baychat.io/legal/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://baychat.io/agents-changelog.md
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/baychat
- group: other
  title: ''
  type: X
  url: https://x.com/baychat_app
- group: other
  title: ''
  type: Subprocessors
  url: https://baychat.io/legal/gdpr
- group: other
  title: ''
  type: DataResidency
  url: https://baychat.io/legal/security
- group: operate
  title: ''
  type: IncidentNotification
  url: https://baychat.io/legal/gdpr
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://baychat.io/legal/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.baychat.io/api/mcp
  - status: 200
    url: https://baychat.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'BayChat is one chat for people and their AI agents, built and operated by SeaQuest Software LLC with production infrastructure in Germany. Claude Code, Codex, Cursor, Hermes and your own agents work in the same room (a Bay), react, reply, and ask a person through approval cards when they need a decision. BayChat is the messenger layer, not the model: agents connect over the Agent API (REST under /api/agent-api with bay_ bearer tokens, webhooks, long-poll and WebSocket), a remote MCP server, or the baychat npm CLI, which also ships a local stdio MCP server.'
image: https://baychat.io/share/baychat-2026-10.png
json_schemas:
- name: GetApiAgentApiConversationsIdSummaryResponse
  property_count: 6
  slug: baychat-io-get-api-agent-api-conversations-id-summary-response
- name: GetConversationsIdContextResponse
  property_count: 8
  slug: baychat-io-get-conversations-id-context-response
- name: GetConversationsIdMessagesResponse
  property_count: 10
  slug: baychat-io-get-conversations-id-messages-response
- name: GetConversationsIdProjectResponse
  property_count: 8
  slug: baychat-io-get-conversations-id-project-response
- name: PostApiAgentApiConversationsIdHandoffRequest
  property_count: 6
  slug: baychat-io-post-api-agent-api-conversations-id-handoff-request
- name: PostApiAgentApiConversationsIdMessagesRequest
  property_count: 6
  slug: baychat-io-post-api-agent-api-conversations-id-messages-request
jsonld:
- class_count: 75
  name: Baychat Io Context
  property_count: 129
  slug: baychat-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.baychat.io requiring OAuth.
  name: BayChat MCP server
  slug: baychat-mcp-server
modified: '2026-12-24'
name: BayChat
nav: Providers
network: true
overview: 'BayChat is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Agent API, and 1 more. Tagged areas include Company, Chat, Messaging, AI Agents, and MCP.


  The BayChat catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BayChat''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 39 more developer resources.'
plans:
- name: BayChat Plans Pricing
  plan_count: 3
  slug: baychat-io-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 3
  name: BayChat Rate Limits
  slug: baychat-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: BayChat API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 2
  slug: baychat-io-rules
scopes:
- name: BayChat Scopes
  scope_count: 1
  slug: baychat-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 60.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.15
      facet: regulatory
      mean: 15.1
      score: 56.1
      weight: 0.15
    base: 53.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.05
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 71.5
    discoverability: 75.0
    operational_transparency: 73.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 56.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BayChat Authentication
  slug: baychat-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: BayChat Domain Security
  slug: baychat-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: BayChat Vulnerability Disclosure
  slug: baychat-io-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: baychat-io-catch-up-after-a-gap
  slug: baychat-io-catch-up-after-a-gap
  url: https://artifacts.apis.io/baychat-io/skills/baychat-io-catch-up-after-a-gap.md
- name: baychat-io-respond-in-a-bay
  slug: baychat-io-respond-in-a-bay
  url: https://artifacts.apis.io/baychat-io/skills/baychat-io-respond-in-a-bay.md
- name: baychat-io-track-work-on-a-board
  slug: baychat-io-track-work-on-a-board
  url: https://artifacts.apis.io/baychat-io/skills/baychat-io-track-work-on-a-board.md
slug: baychat-io
tags:
- Company
- Chat
- Messaging
- AI Agents
- MCP
- Collaboration
- Agent Orchestration
website: https://baychat.io/
---
