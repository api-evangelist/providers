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
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 69.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 118
  human_in_the_loop: 8
  name: SendSets Agentic Access
  operation_count: 195
  slug: sendsetsapi-com-agentic-access
  summary_line: 195 operations · 118 acting · 8 human-in-the-loop
api_count: 1
apis:
- description: Remote streamable-HTTP MCP server exposing the same service-layer tools as the REST API, with readOnly/destructive/openWorld annotations on every tool. Accepts OAuth 2.1 access tokens or ssk_ API keys
  name: SendSets MCP Server
  slug: sendsets-mcp-server
- description: Agent2Agent protocol v1.0 agent that lets another agent call SendSets tools grouped into skills such as creating outbound campaigns, adding prospects, managing sending accounts and reading campaign re
  name: SendSets Outbound Agent (A2A)
  slug: sendsets-a2a-agent
- baseURL: wss://realtime.sendsets.com/socket/websocket
  baseurl_source: declared
  description: WebSocket gateway that streams live workspace events (campaign activity, inbox updates) to clients, described by an AsyncAPI 3.1 document on the docs host.
  name: SendSets Realtime Gateway
  slug: sendsets-realtime-gateway
- baseURL: https://api.sendsetsapi.com/v1
  baseurl_source: declared
  description: Account, organization, and plan reference data.
  name: SendSets Account Org API
  slug: sendsetsapi-com-account-org-api
- baseURL: https://api.sendsetsapi.com/v1
  baseurl_source: declared
  description: Credential-bound autonomous grants.
  name: SendSets agent policies API
  slug: sendsetsapi-com-agent-policies-api
- baseURL: https://api.sendsetsapi.com/v1
  baseurl_source: declared
  description: REST access to the focused MCP tool registry.
  name: SendSets agent tools API
  slug: sendsetsapi-com-agent-tools-api
- baseURL: https://api.sendsetsapi.com/v1
  baseurl_source: declared
  description: Campaign and deliverability analytics.
  name: SendSets Analytics API
  slug: sendsetsapi-com-analytics-api
- baseURL: https://api.sendsetsapi.com/v1
  baseurl_source: declared
  description: API key management and usage logs.
  name: SendSets API Keys API
  slug: sendsetsapi-com-api-keys-api
- baseURL: https://api.sendsetsapi.com/v1
  baseurl_source: declared
  description: The app campaigns call for personalisation.
  name: SendSets app connections API
  slug: sendsetsapi-com-app-connections-api
- baseURL: https://api.sendsetsapi.com/v1
  baseurl_source: declared
  description: JWT-only human send review.
  name: SendSets Approvals API
  slug: sendsetsapi-com-approvals-api
- baseURL: https://api.sendsetsapi.com/v1
  baseurl_source: declared
  description: 'Authentication: login, registration, password reset, 2FA, and sessions.'
  name: SendSets Auth API
  slug: sendsetsapi-com-auth-api
- baseURL: https://api.sendsetsapi.com/v1
  baseurl_source: declared
  description: Cold outreach campaigns, steps, and A/B variants.
  name: SendSets Campaigns API
  slug: sendsetsapi-com-campaigns-api
- baseURL: https://api.sendsetsapi.com/v1
  baseurl_source: declared
  description: Contacts and their tags.
  name: SendSets Contacts API
  slug: sendsetsapi-com-contacts-api
- baseURL: https://api.sendsetsapi.com/v1
  baseurl_source: declared
  description: Deliverability event ingest, suppression, and seed placement.
  name: SendSets Deliverability Ops API
  slug: sendsetsapi-com-deliverability-ops-api
- baseURL: https://api.sendsetsapi.com/v1
  baseurl_source: declared
  description: Connected sending mailboxes and their warmup lifecycle.
  name: SendSets Mailboxes API
  slug: sendsetsapi-com-mailboxes-api
- baseURL: https://api.sendsetsapi.com/v1
  baseurl_source: declared
  description: Mailboxes SendSets provisions, bills and warms for you (SendSets Cloud).
  name: SendSets managed mailboxes API
  slug: sendsetsapi-com-managed-mailboxes-api
- baseURL: https://api.sendsetsapi.com/v1
  baseurl_source: declared
  description: What a contact did in your product; resumes waiting steps.
  name: SendSets product events API
  slug: sendsetsapi-com-product-events-api
- baseURL: https://api.sendsetsapi.com/v1
  baseurl_source: declared
  description: Durable outbound execution.
  name: SendSets Runs API
  slug: sendsetsapi-com-runs-api
- baseURL: https://api.sendsetsapi.com/v1
  baseurl_source: declared
  description: Runtime readiness.
  name: SendSets System API
  slug: sendsetsapi-com-system-api
- baseURL: https://api.sendsetsapi.com/v1
  baseurl_source: declared
  description: 'Unified inbox: threads, replies, and labels.'
  name: SendSets Unibox API
  slug: sendsetsapi-com-unibox-api
- baseURL: https://api.sendsetsapi.com/v1
  baseurl_source: declared
  description: Outbound webhook endpoints and deliveries.
  name: SendSets Webhooks API
  slug: sendsetsapi-com-webhooks-api
artifact_total: 44
asyncapis:
- description: Resumable WebSocket gateway for live organization events. The socket speaks the Phoenix channel protocol (serializer 1.0.0). Authenticate with an API key (REALTIME_SUBSCRIBE permission) or a short-liv
  name: SendSets Realtime Gateway
  slug: sendsetsapi-com-realtime-asyncapi
common:
- group: agent
  href: https://artifacts.apis.io/sendsetsapi-com/agentic-access/sendsetsapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sendsetsapi-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sendsetsapi-com/rate-limits/sendsetsapi-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sendsetsapi-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sendsetsapi-com/plans/sendsetsapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sendsetsapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sendsetsapi-com/rules/sendsetsapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sendsetsapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/sendsetsapi-com/json-ld/sendsetsapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sendsetsapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/sendsetsapi-com/vocabulary/sendsetsapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sendsetsapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sendsetsapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sendsetsapi-com/data-model/sendsetsapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sendsetsapi-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/sendsetsapi-com/cli/sendsetsapi-com-cli.yml
  title: ''
  type: CLI
  url: cli/sendsetsapi-com-cli.yml
- group: design
  href: https://artifacts.apis.io/sendsetsapi-com/conventions/sendsetsapi-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sendsetsapi-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/sendsetsapi-com/conventions/sendsetsapi-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sendsetsapi-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/sendsetsapi-com/sandbox/sendsetsapi-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sendsetsapi-com-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/AddisonHoff/sendsets/blob/HEAD/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/sendsetsapi-com/security/sendsetsapi-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sendsetsapi-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sendsetsapi-com/scopes/sendsetsapi-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sendsetsapi-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/sendsetsapi-com/lifecycle/sendsetsapi-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sendsetsapi-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sendsetsapi-com/errors/sendsetsapi-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/sendsetsapi-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/sendsetsapi-com/errors/sendsetsapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sendsetsapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sendsetsapi-com/conformance/sendsetsapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sendsetsapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sendsetsapi-com/llms/sendsetsapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendsetsapi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/sendsetsapi-com/a2a/sendsetsapi-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sendsetsapi-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/sendsetsapi-com/mcp/sendsetsapi-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/sendsetsapi-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sendsetsapi-com/mcp/sendsetsapi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sendsetsapi-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sendsetsapi-com/well-known/sendsetsapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sendsetsapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sendsetsapi-com/hosts/sendsetsapi-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sendsetsapi-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/sendsetsapi-com/integrations/sendsetsapi-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sendsetsapi-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sendsetsapi-com/vendors/sendsetsapi-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sendsetsapi-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/sendsetsapi-com/packages/sendsetsapi-com-packages.yml
  title: ''
  type: SDKs
  url: packages/sendsetsapi-com-packages.yml
- group: build
  href: https://artifacts.apis.io/sendsetsapi-com/packages/sendsetsapi-com-packages.yml
  title: ''
  type: Packages
  url: packages/sendsetsapi-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/sendsetsapi-com/authentication/sendsetsapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sendsetsapi-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sendsetsapi-com/security/sendsetsapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendsetsapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sendsetsapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sendsetsapi.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sendsetsapi.com/api/endpoints/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sendsetsapi.com/api/quickstart/
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.sendsetsapi.com/guides/billing/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/AddisonHoff/sendsets
- group: other
  title: ''
  type: ExitAssistance
  url: https://docs.sendsetsapi.com/guides/workspace-export-import/
created: '2026-12-23'
description: 'SendSets is an agent-first cold email and outbound platform: AI agents and developers connect and warm up sending mailboxes, build multi-step email sequences, add prospects and contacts, run durable, preflighted campaign launches with optional human approval, and read replies through a unified inbox. It is reachable over a versioned REST API, a remote MCP server, an A2A agent, a realtime WebSocket gateway, a CLI, and signed webhooks, and is offered as SendSets Cloud or self-hosted. Its marketing site sendsetsapi.com answered HTTP 451 (Unavailable For Legal Reasons) from Cloudflare on 2026-12-23, while docs.sendsetsapi.com and api.sendsetsapi.com were live.'
image: https://raw.githubusercontent.com/AddisonHoff/sendsets/HEAD/assets/logo.png
json_schemas:
- name: APIKey
  property_count: 19
  slug: sendsetsapi-com-apikey
- name: CampaignCreate
  property_count: 34
  slug: sendsetsapi-com-campaign-create
- name: Campaign
  property_count: 43
  slug: sendsetsapi-com-campaign
- name: CampaignUpdate
  property_count: 34
  slug: sendsetsapi-com-campaign-update
- name: Mailbox
  property_count: 37
  slug: sendsetsapi-com-mailbox
- name: MailboxUpdate
  property_count: 21
  slug: sendsetsapi-com-mailbox-update
jsonld:
- class_count: 120
  name: Sendsetsapi Com Context
  property_count: 373
  slug: sendsetsapi-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.sendsetsapi.com requiring OAuth; 93 tools listed.
  name: SendSets MCP Server
  slug: sendsets-mcp-server
modified: '2026-12-23'
name: SendSets
nav: Providers
network: true
overview: 'SendSets publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Realtime Gateway, Account Org API, agent policies API, and 18 more. Tagged areas include Company, Cold Email, Email Outreach, Sales Engagement, and AI Agents.


  The SendSets catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SendSets'' developer surface includes CLI, sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 31 more developer resources.'
plans:
- name: SendSets Plans Pricing
  plan_count: 3
  slug: sendsetsapi-com-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: SendSets Rate Limits
  slug: sendsetsapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: SendSets API Rules
  rule_count: 69
  severity_counts:
    error: 45
    hint: 0
    info: 8
    warn: 16
  slug: sendsetsapi-com-rules
scopes:
- name: SendSets Scopes
  scope_count: 32
  slug: sendsetsapi-com-scopes
  summary_line: 32 scopes
score:
  band: strong
  composite: 56.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.04
      facet: regulatory
      mean: 15.1
      score: 35.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 53.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.49
  coverage:
    artifact_dirs: 30
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 75.5
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: SendSets Authentication
  slug: sendsetsapi-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: SendSets Domain Security
  slug: sendsetsapi-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: SendSets Vulnerability Disclosure
  slug: sendsetsapi-com-vulnerability-disclosure
  summary_line: contact published
skill_count: 6
skills:
- name: sendsetsapi-com-create-contact-with-note
  slug: sendsetsapi-com-create-contact-with-note
  url: https://artifacts.apis.io/sendsetsapi-com/skills/sendsetsapi-com-create-contact-with-note.md
- name: sendsetsapi-com-handle-replies
  slug: sendsetsapi-com-handle-replies
  url: https://artifacts.apis.io/sendsetsapi-com/skills/sendsetsapi-com-handle-replies.md
- name: sendsetsapi-com-launch-cold-email-campaign
  slug: sendsetsapi-com-launch-cold-email-campaign
  url: https://artifacts.apis.io/sendsetsapi-com/skills/sendsetsapi-com-launch-cold-email-campaign.md
- name: sendsetsapi-com-snooze-thread
  slug: sendsetsapi-com-snooze-thread
  url: https://artifacts.apis.io/sendsetsapi-com/skills/sendsetsapi-com-snooze-thread.md
- name: sendsetsapi-com-warm-up-mailbox
  slug: sendsetsapi-com-warm-up-mailbox
  url: https://artifacts.apis.io/sendsetsapi-com/skills/sendsetsapi-com-warm-up-mailbox.md
- name: sendsetsapi-com-webhook-management
  slug: sendsetsapi-com-webhook-management
  url: https://artifacts.apis.io/sendsetsapi-com/skills/sendsetsapi-com-webhook-management.md
slug: sendsetsapi-com
tags:
- Company
- Cold Email
- Email Outreach
- Sales Engagement
- AI Agents
- MCP
- A2A
- Email Deliverability
website: https://sendsetsapi.com/
---
