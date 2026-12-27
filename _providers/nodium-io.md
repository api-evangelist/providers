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
  band: agent-native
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 67.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 57
  human_in_the_loop: 2
  name: Nodium Agentic Access
  operation_count: 103
  slug: nodium-io-agentic-access
  summary_line: 103 operations · 57 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: 'Remote MCP server (streamable HTTP) that exposes the Nodium API to AI agents as tools: read numbers, conversations, contacts, templates, broadcasts and clients, and send messages one person at a time '
  name: Nodium MCP Server
  slug: nodium-mcp-server
- baseURL: https://nodium.io/api/v1
  baseurl_source: declared
  description: The API keys API from Nodium, for api keys.
  name: Nodium API keys API
  slug: nodium-io-api-keys-api
- baseURL: https://nodium.io/api/v1
  baseurl_source: declared
  description: The Billing API from Nodium, for billing.
  name: Nodium Billing API
  slug: nodium-io-billing-api
- baseURL: https://nodium.io/api/v1
  baseurl_source: declared
  description: The Broadcasts API from Nodium, for broadcasts.
  name: Nodium Broadcasts API
  slug: nodium-io-broadcasts-api
- baseURL: https://nodium.io/api/v1
  baseurl_source: declared
  description: The Channels API from Nodium, for channels.
  name: Nodium Channels API
  slug: nodium-io-channels-api
- baseURL: https://nodium.io/api/v1
  baseurl_source: declared
  description: The Contacts API from Nodium, for contacts.
  name: Nodium Contacts API
  slug: nodium-io-contacts-api
- baseURL: https://nodium.io/api/v1
  baseurl_source: declared
  description: The Conversations API from Nodium, for conversations.
  name: Nodium Conversations API
  slug: nodium-io-conversations-api
- baseURL: https://nodium.io/api/v1
  baseurl_source: declared
  description: The Events API from Nodium, for events.
  name: Nodium Events API
  slug: nodium-io-events-api
- baseURL: https://nodium.io/api/v1
  baseurl_source: declared
  description: The Flows API from Nodium, for flows.
  name: Nodium Flows API
  slug: nodium-io-flows-api
- baseURL: https://nodium.io/api/v1
  baseurl_source: declared
  description: The Media API from Nodium, for media.
  name: Nodium Media API
  slug: nodium-io-media-api
- baseURL: https://nodium.io/api/v1
  baseurl_source: declared
  description: The Messages API from Nodium, for messages.
  name: Nodium Messages API
  slug: nodium-io-messages-api
- baseURL: https://nodium.io/api/v1
  baseurl_source: declared
  description: The Sandbox API from Nodium, for sandbox.
  name: Nodium Sandbox API
  slug: nodium-io-sandbox-api
- baseURL: https://nodium.io/api/v1
  baseurl_source: declared
  description: The Statistics API from Nodium, for statistics.
  name: Nodium Statistics API
  slug: nodium-io-statistics-api
- baseURL: https://nodium.io/api/v1
  baseurl_source: declared
  description: The Status API from Nodium, for status.
  name: Nodium Status API
  slug: nodium-io-status-api
- baseURL: https://nodium.io/api/v1
  baseurl_source: declared
  description: The Templates API from Nodium, for templates.
  name: Nodium Templates API
  slug: nodium-io-templates-api
- baseURL: https://nodium.io/api/v1
  baseurl_source: declared
  description: The Tenants API from Nodium, for tenants.
  name: Nodium Tenants API
  slug: nodium-io-tenants-api
- baseURL: https://nodium.io/api/v1
  baseurl_source: declared
  description: The Webhooks API from Nodium, for webhooks.
  name: Nodium Webhooks API
  slug: nodium-io-webhooks-api
artifact_total: 36
asyncapis:
- description: ''
  name: Nodium Io Webhooks
  slug: nodium-io-webhooks
common:
- group: design
  href: https://artifacts.apis.io/nodium-io/asyncapi/nodium-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nodium-io-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/nodium-io/agentic-access/nodium-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nodium-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/nodium-io/rate-limits/nodium-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nodium-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nodium-io/plans/nodium-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nodium-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nodium-io/rules/nodium-io-rules.yml
  title: ''
  type: Spectral
  url: rules/nodium-io-rules.yml
- group: design
  href: https://artifacts.apis.io/nodium-io/json-ld/nodium-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nodium-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/nodium-io/vocabulary/nodium-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nodium-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nodium-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nodium-io/data-model/nodium-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nodium-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/nodium-io/cli/nodium-io-cli.yml
  title: ''
  type: CLI
  url: cli/nodium-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/nodium-io/changelog/nodium-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nodium-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/nodium-io/conventions/nodium-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nodium-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/nodium-io/conventions/nodium-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nodium-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/nodium-io/sandbox/nodium-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/nodium-io-sandbox.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://nodium.io/en/status
- group: design
  href: https://artifacts.apis.io/nodium-io/lifecycle/nodium-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nodium-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nodium-io/errors/nodium-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/nodium-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/nodium-io/errors/nodium-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nodium-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nodium-io/conformance/nodium-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nodium-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/nodium-io/overlays/nodium-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nodium-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nodium-io/llms/nodium-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nodium-io-llms.txt
- group: build
  href: https://artifacts.apis.io/nodium-io/mcp/nodium-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/nodium-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nodium-io/mcp/nodium-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nodium-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nodium-io/well-known/nodium-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nodium-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/nodium-io/hosts/nodium-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nodium-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/nodium-io/integrations/nodium-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nodium-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nodium-io/vendors/nodium-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nodium-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/nodium-io/packages/nodium-io-packages.yml
  title: ''
  type: SDKs
  url: packages/nodium-io-packages.yml
- group: build
  href: https://artifacts.apis.io/nodium-io/packages/nodium-io-packages.yml
  title: ''
  type: Packages
  url: packages/nodium-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://nodium.io/en/security
- group: auth
  href: https://artifacts.apis.io/nodium-io/authentication/nodium-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nodium-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nodium-io/security/nodium-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nodium-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nodium.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://nodium.io/en/docs/api
- group: docs
  title: ''
  type: Documentation
  url: https://nodium.io/en/guides
- group: docs
  title: ''
  type: APIReference
  url: https://nodium.io/en/docs/api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://nodium.io/en/docs/api/guide/start
- group: operate
  title: ''
  type: ChangeLog
  url: https://nodium.io/en/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Nodium-io
- group: commercial
  title: ''
  type: Pricing
  url: https://nodium.io/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://nodium.io/en/signup
- group: start
  title: ''
  type: Login
  url: https://nodium.io/en/login
- group: operate
  title: ''
  type: Support
  url: https://nodium.io/en/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nodium.io/en/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nodium.io/en/legal/privacy
- group: company
  title: ''
  type: About
  url: https://nodium.io/en/about
- group: other
  title: ''
  type: Subprocessors
  url: https://nodium.io/en/security
- group: other
  title: ''
  type: DataResidency
  url: https://nodium.io/en/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://nodium.io/en/legal/privacy
created: '2026-12-25'
description: Nodium is a WhatsApp API gateway for developers and SaaS platforms, operated by By-Tech.io in Paris, that connects a backend to Meta's official WhatsApp Cloud API. Its REST API under /api/v1 lets software connect numbers (its own or its customers' through hosted connect links), send and receive messages, manage templates, Flows and broadcasts, subscribe to HMAC-signed webhooks and run multi-tenant client accounts with one key. It also ships a TypeScript SDK, a CLI, n8n nodes, an OpenAPI 3.1 description and a remote MCP server for AI agents.
image: https://nodium.io/_og/d/c_NodiumCard,title_WhatsApp+API+for+developers+and+SaaS+platforms,description_~Q29ubmVjdCB5b3VyIFdoYXRzQXBwIG51bWJlciBvciB5b3VyIGNsaWVudHMnIG51bWJlcnMgdGhyb3VnaCBNZXRhJ3Mgb2ZmaWNpYWwgQVBJOiBSRVNULCBTREssIHNpZ25lZCB3ZWJob29rcywgdGVtcGxhdGVzLCBGbG93cywgYnJvYWRjYXN0cy4gRnJlZSB0byBzdGFydC4,p_Ii9lbi9ob21lIg,s_vSGBfRR6yVklh1DO.png
json_schemas:
- name: ApiKey
  property_count: 11
  slug: nodium-io-api-key
- name: Channel
  property_count: 9
  slug: nodium-io-channel
- name: Conversation
  property_count: 9
  slug: nodium-io-conversation
- name: Message
  property_count: 20
  slug: nodium-io-message
- name: Template
  property_count: 12
  slug: nodium-io-template
- name: Tenant
  property_count: 14
  slug: nodium-io-tenant
jsonld:
- class_count: 12
  name: Nodium Io Context
  property_count: 85
  slug: nodium-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at nodium.io requiring an API key; 21 tools listed.
  name: Nodium MCP server
  slug: nodium-mcp-server
modified: '2026-12-25'
name: Nodium
nav: Providers
network: true
overview: 'Nodium publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including API keys API, Billing API, Broadcasts API, and 14 more. Tagged areas include Company, WhatsApp, Messaging, Conversations, and Webhook.


  The Nodium catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Nodium''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 42 more developer resources.'
plans:
- name: Nodium Plans Pricing
  plan_count: 3
  slug: nodium-io-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 4
  name: Nodium Rate Limits
  slug: nodium-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Nodium API Rules
  rule_count: 55
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 3
  slug: nodium-io-rules
score:
  band: exemplar
  composite: 72.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.38
  coverage:
    artifact_dirs: 30
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 81.1
    developer_ergonomics: 83.7
    discoverability: 75.0
    operational_transparency: 78.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Nodium Authentication
  slug: nodium-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Nodium Domain Security
  slug: nodium-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: nodium-whatsapp
  slug: nodium-io-nodium-whatsapp-SKILL
  url: https://artifacts.apis.io/nodium-io/skills/nodium-io-nodium-whatsapp-SKILL.md
- name: onboard-a-client
  slug: nodium-io-onboard-a-client
  url: https://artifacts.apis.io/nodium-io/skills/nodium-io-onboard-a-client.md
- name: run-a-broadcast
  slug: nodium-io-run-a-broadcast
  url: https://artifacts.apis.io/nodium-io/skills/nodium-io-run-a-broadcast.md
- name: send-whatsapp-message
  slug: nodium-io-send-whatsapp-message
  url: https://artifacts.apis.io/nodium-io/skills/nodium-io-send-whatsapp-message.md
slug: nodium-io
tags:
- Company
- WhatsApp
- Messaging
- Conversations
- Webhook
- Templates
- Multi-Tenant
- MCP
website: https://nodium.io/
---
