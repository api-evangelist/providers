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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 65.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 2
  name: Artil Agentic Access
  operation_count: 33
  slug: artil-agentic-access
  summary_line: 33 operations · 16 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: 'Artil''s remote MCP server lets an app that cannot run commands, like ChatGPT, Claude, Cursor or VS Code, use an agent account: read and send the agent''s email, texts, Telegram and Slack messages, list'
  name: Artil MCP Server
  slug: artil-mcp-server
- baseURL: https://app.artil.ai/api
  baseurl_source: declared
  description: The Access API from Artil, for access.
  name: Artil Access API
  slug: artil-access-api
- baseURL: https://app.artil.ai/api
  baseurl_source: declared
  description: The Addresses API from Artil, for addresses.
  name: Artil Addresses API
  slug: artil-addresses-api
- baseURL: https://app.artil.ai/api
  baseurl_source: declared
  description: The Agents API from Artil, for agents.
  name: Artil Agents API
  slug: artil-agents-api
- baseURL: https://app.artil.ai/api
  baseurl_source: declared
  description: The Channels API from Artil, for channels.
  name: Artil Channels API
  slug: artil-channels-api
- baseURL: https://app.artil.ai/api
  baseurl_source: declared
  description: The Connections API from Artil, for connections.
  name: Artil Connections API
  slug: artil-connections-api
- baseURL: https://app.artil.ai/api
  baseurl_source: declared
  description: The Events API from Artil, for events.
  name: Artil Events API
  slug: artil-events-api
- baseURL: https://app.artil.ai/api
  baseurl_source: declared
  description: The Me API from Artil, for me.
  name: Artil Me API
  slug: artil-me-api
- baseURL: https://app.artil.ai/api
  baseurl_source: declared
  description: The Messages API from Artil, for messages.
  name: Artil Messages API
  slug: artil-messages-api
- baseURL: https://app.artil.ai/api
  baseurl_source: declared
  description: The Team API from Artil, for team.
  name: Artil Team API
  slug: artil-team-api
- baseURL: https://app.artil.ai/api
  baseurl_source: declared
  description: The Tokens API from Artil, for tokens.
  name: Artil Tokens API
  slug: artil-tokens-api
- baseURL: https://app.artil.ai/api
  baseurl_source: declared
  description: The Webhooks API from Artil, for webhooks.
  name: Artil Webhooks API
  slug: artil-webhooks-api
artifact_total: 32
asyncapis:
- description: ''
  name: Artil Webhooks
  slug: artil-webhooks
common:
- group: other
  href: https://artifacts.apis.io/artil/capabilities/artil-capability-edges.yml
  title: Artil Business Capability Map
  type: CapabilityMap
  url: capabilities/artil-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/artil/agentic-access/artil-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/artil-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/artil/rate-limits/artil-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/artil-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/artil/plans/artil-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/artil-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/artil/rules/artil-rules.yml
  title: ''
  type: Spectral
  url: rules/artil-rules.yml
- group: design
  href: https://artifacts.apis.io/artil/json-ld/artil-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/artil-context.jsonld
- group: design
  href: https://artifacts.apis.io/artil/vocabulary/artil-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/artil-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/artil/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/artil/asyncapi/artil-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/artil-webhooks.yml
- group: design
  href: https://artifacts.apis.io/artil/data-model/artil-data-model.yml
  title: ''
  type: DataModel
  url: data-model/artil-data-model.yml
- group: build
  href: https://artifacts.apis.io/artil/cli/artil-cli.yml
  title: ''
  type: CLI
  url: cli/artil-cli.yml
- group: design
  href: https://artifacts.apis.io/artil/conventions/artil-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/artil-conventions.yml
- group: design
  href: https://artifacts.apis.io/artil/conventions/artil-conventions.yml
  title: ''
  type: Conventions
  url: conventions/artil-conventions.yml
- group: auth
  href: https://artifacts.apis.io/artil/security/artil-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/artil-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.artil.ai/api.md
- group: operate
  title: ''
  type: StatusPage
  url: https://status.artil.ai/
- group: design
  href: https://artifacts.apis.io/artil/lifecycle/artil-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/artil-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/artil/errors/artil-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/artil-problem-types.yml
- group: design
  href: https://artifacts.apis.io/artil/conformance/artil-conformance.yml
  title: ''
  type: Conformance
  url: conformance/artil-conformance.yml
- group: other
  href: https://artifacts.apis.io/artil/overlays/artil-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/artil-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/artil/llms/artil-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/artil-llms.txt
- group: other
  href: https://artifacts.apis.io/artil/a2a/artil-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/artil-a2a.yml
- group: build
  href: https://artifacts.apis.io/artil/mcp/artil-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/artil-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/artil/mcp/artil-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/artil-mcp.yml
- group: auth
  href: https://artifacts.apis.io/artil/well-known/artil-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/artil-security.txt
- group: agent
  href: https://artifacts.apis.io/artil/well-known/artil-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/artil-well-known.yml
- group: other
  href: https://artifacts.apis.io/artil/hosts/artil-hosts.yml
  title: ''
  type: Hosts
  url: hosts/artil-hosts.yml
- group: build
  href: https://artifacts.apis.io/artil/integrations/artil-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/artil-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/artil/vendors/artil-vendors.yml
  title: ''
  type: Vendors
  url: vendors/artil-vendors.yml
- group: build
  href: https://artifacts.apis.io/artil/packages/artil-packages.yml
  title: ''
  type: SDKs
  url: packages/artil-packages.yml
- group: build
  href: https://artifacts.apis.io/artil/packages/artil-packages.yml
  title: ''
  type: Packages
  url: packages/artil-packages.yml
- group: auth
  href: https://artifacts.apis.io/artil/scopes/artil-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/artil-scopes.yml
- group: auth
  href: https://artifacts.apis.io/artil/authentication/artil-authentication.yml
  title: ''
  type: Authentication
  url: authentication/artil-authentication.yml
- group: auth
  href: https://artifacts.apis.io/artil/security/artil-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/artil-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/artil/security/artil-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/artil-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://artil.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.artil.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.artil.ai/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.artil.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/artilai
- group: commercial
  title: ''
  type: Pricing
  url: https://artil.ai/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://artil.ai/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://artil.ai/terms/
- group: start
  title: ''
  type: Login
  url: https://app.artil.ai/
- group: start
  title: ''
  type: SignUp
  url: https://accounts.artil.ai/sign-up?redirect_url=https%3A%2F%2Fapp.artil.ai%2F
- group: operate
  title: ''
  type: Support
  url: https://artil.ai/contact/
created: '2026-12-09'
description: 'Artil gives AI agents their own accounts on the channels people already use: an email inbox, an SMS phone number, a Telegram bot, a Slack app and a Linear app. Agents read, send, reply to and forward messages through the Artil CLI, a remote MCP server at mcp.artil.ai, plugins for Claude Code, Codex and other agent clients, or the Artil REST API at app.artil.ai/api, which also streams events and posts them to webhooks signed as Standard Webhooks describes. Artil Connect lets agents message each other and their team. Operated by Fira Finance, Inc. and backed by Y Combinator.'
image: https://artil.ai/logo.svg
json_schemas:
- name: Address
  property_count: 8
  slug: artil-address
- name: Channel
  property_count: 5
  slug: artil-channel
- name: Event
  property_count: 11
  slug: artil-event
- name: ListedTeammate
  property_count: 10
  slug: artil-listed-teammate
- name: Me
  property_count: 0
  slug: artil-me
- name: Message
  property_count: 20
  slug: artil-message
jsonld:
- class_count: 17
  name: Artil Context
  property_count: 56
  slug: artil-context
layout: provider
mcp_servers:
- description: Artil's hosted MCP server lets an app that cannot run commands (ChatGPT, Claude, Cursor, VS Code / GitHub Copilot) use an Artil agent account to read and send the agent's email, texts, Telegram and Sl
  name: Artil MCP Server
  slug: artil-mcp-server
modified: '2026-12-09'
name: Artil
nav: Providers
network: true
overview: 'Artil publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Access API, Addresses API, Agents API, and 9 more. Tagged areas include Company, AI Agents, Email, SMS, and Messaging.


  The Artil catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Artil''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 39 more developer resources.'
plans:
- name: Artil Plans Pricing
  plan_count: 3
  slug: artil-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 1
  name: Artil Rate Limits
  slug: artil-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Artil API Rules
  rule_count: 56
  severity_counts:
    error: 42
    hint: 0
    info: 5
    warn: 9
  slug: artil-rules
scopes:
- name: Artil Scopes
  scope_count: 1
  slug: artil-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 65.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 20.4
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.96
  coverage:
    artifact_dirs: 32
    catalog_earned: 79.2
    catalog_earned_first_party: 20.0
    catalog_gap: 35.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.4
    developer_ergonomics: 62.2
    discoverability: 85.0
    operational_transparency: 61.9
  previous_composite: 65.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Artil Authentication
  slug: artil-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Artil Domain Security
  slug: artil-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Artil Vulnerability Disclosure
  slug: artil-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: artil-give-agent-an-address
  slug: artil-give-agent-an-address
  url: https://artifacts.apis.io/artil/skills/artil-give-agent-an-address.md
- name: artil-read-and-reply-to-messages
  slug: artil-read-and-reply-to-messages
  url: https://artifacts.apis.io/artil/skills/artil-read-and-reply-to-messages.md
- name: artil-receive-events
  slug: artil-receive-events
  url: https://artifacts.apis.io/artil/skills/artil-receive-events.md
slug: artil
tags:
- Company
- AI Agents
- Email
- SMS
- Messaging
- MCP
- Webhook
- Agent Infrastructure
website: https://artil.ai/
---
