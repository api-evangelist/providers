---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    cli: na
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
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 57.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 190
  human_in_the_loop: 4
  name: Linnex Agentic Access
  operation_count: 379
  slug: linnex-io-agentic-access
  summary_line: 379 operations · 190 acting · 4 human-in-the-loop
api_count: 10
apis:
- description: Remote streamable-HTTP MCP server for Linnex Wiki, Sync, Flows and Linnex Memory, protected by OAuth 2.1 with PKCE and dynamic client registration (scopes mcp:read and mcp:propose). Writes are propose
  name: Linnex MCP Server
  slug: mcp-server
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The a2a-push API from Linnex, for a2a-push.
  name: Linnex A2a Push API
  slug: linnex-io-a2a-push-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The account-deletion API from Linnex, for account-deletion.
  name: Linnex Account Deletion API
  slug: linnex-io-account-deletion-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The api-keys API from Linnex, for api-keys.
  name: Linnex API Keys API
  slug: linnex-io-api-keys-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The authz-explorer API from Linnex, for authz-explorer.
  name: Linnex Authz Explorer API
  slug: linnex-io-authz-explorer-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The billing API from Linnex, for billing.
  name: Linnex Billing API
  slug: linnex-io-billing-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The company-storages API from Linnex, for company-storages.
  name: Linnex Company Storages API
  slug: linnex-io-company-storages-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The customer-auth API from Linnex, for customer-auth.
  name: Linnex Customer Auth API
  slug: linnex-io-customer-auth-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The dashboard API from Linnex, for dashboard.
  name: Linnex Dashboard API
  slug: linnex-io-dashboard-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The design-system API from Linnex, for design-system.
  name: Linnex Design System API
  slug: linnex-io-design-system-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The desktop-auth API from Linnex, for desktop-auth.
  name: Linnex Desktop Auth API
  slug: linnex-io-desktop-auth-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The embed_configs API from Linnex, for embed_configs.
  name: Linnex Embed Configs API
  slug: linnex-io-embed-configs-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The files API from Linnex, for files.
  name: Linnex Files API
  slug: linnex-io-files-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The Flow Embed Page API from Linnex, for flow embed page.
  name: Linnex Flow Embed Page API
  slug: linnex-io-flow-embed-page-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The Flow Preview API from Linnex, for flow preview.
  name: Linnex Flow Preview API
  slug: linnex-io-flow-preview-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The Flow Session Share API from Linnex, for flow session share.
  name: Linnex Flow Session Share API
  slug: linnex-io-flow-session-share-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The Frontend API from Linnex, for frontend.
  name: Linnex Frontend API
  slug: linnex-io-frontend-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The inference-models API from Linnex, for inference-models.
  name: Linnex Inference Models API
  slug: linnex-io-inference-models-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The invites API from Linnex, for invites.
  name: Linnex Invites API
  slug: linnex-io-invites-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The L API from Linnex, for l.
  name: Linnex L API
  slug: linnex-io-l-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The lead-requests API from Linnex, for lead-requests.
  name: Linnex Lead Requests API
  slug: linnex-io-lead-requests-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The leads API from Linnex, for leads.
  name: Linnex Leads API
  slug: linnex-io-leads-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: Public API endpoints for llm-proxy
  name: Linnex Llm Proxy API
  slug: linnex-io-llm-proxy-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The mail API from Linnex, for mail.
  name: Linnex Mail API
  slug: linnex-io-mail-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The MCP OAuth API from Linnex, for mcp oauth.
  name: Linnex MCP OAuth API
  slug: linnex-io-mcp-oauth-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The namespaces API from Linnex, for namespaces.
  name: Linnex Namespaces API
  slug: linnex-io-namespaces-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: Public API endpoints for networkle
  name: Linnex Networkle API
  slug: linnex-io-networkle-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The payments-webhook API from Linnex, for payments-webhook.
  name: Linnex Payments Webhook API
  slug: linnex-io-payments-webhook-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The payments-webhook-root API from Linnex, for payments-webhook-root.
  name: Linnex Payments Webhook Root API
  slug: linnex-io-payments-webhook-root-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The platform-billing API from Linnex, for platform-billing.
  name: Linnex Platform Billing API
  slug: linnex-io-platform-billing-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The platform-brand API from Linnex, for platform-brand.
  name: Linnex Platform Brand API
  slug: linnex-io-platform-brand-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The platform-tracing API from Linnex, for platform-tracing.
  name: Linnex Platform Tracing API
  slug: linnex-io-platform-tracing-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The public_docs_assistant API from Linnex, for public_docs_assistant.
  name: Linnex Public Docs Assistant API
  slug: linnex-io-public-docs-assistant-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The public_embed_page API from Linnex, for public_embed_page.
  name: Linnex Public Embed Page API
  slug: linnex-io-public-embed-page-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The public_landing API from Linnex, for public_landing.
  name: Linnex Public Landing API
  slug: linnex-io-public-landing-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The public_search API from Linnex, for public_search.
  name: Linnex Public Search API
  slug: linnex-io-public-search-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The public-site API from Linnex, for public-site.
  name: Linnex Public Site API
  slug: linnex-io-public-site-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The realtime-command API from Linnex, for realtime-command.
  name: Linnex Realtime Command API
  slug: linnex-io-realtime-command-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The Secrets API from Linnex, for secrets.
  name: Linnex Secrets API
  slug: linnex-io-secrets-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The Secrets Service API from Linnex, for secrets service.
  name: Linnex Secrets Service API
  slug: linnex-io-secrets-service-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The services API from Linnex, for services.
  name: Linnex Services API
  slug: linnex-io-services-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The settings API from Linnex, for settings.
  name: Linnex Settings API
  slug: linnex-io-settings-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The websocket API from Linnex, for websocket.
  name: Linnex WebSocket API
  slug: linnex-io-websocket-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The Auth API from Linnex, for auth.
  name: Linnex Auth API
  slug: linnex-io-auth-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The Calendar API from Linnex, for calendar.
  name: Linnex Calendar API
  slug: linnex-io-calendar-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The Companies API from Linnex, for companies.
  name: Linnex Companies API
  slug: linnex-io-companies-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The Health API from Linnex, for health.
  name: Linnex Health API
  slug: linnex-io-health-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The I18n API from Linnex, for i18n.
  name: Linnex I18n API
  slug: linnex-io-i18n-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The Integrations API from Linnex, for integrations.
  name: Linnex Integrations API
  slug: linnex-io-integrations-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The Manifest.json API from Linnex, for manifest.json.
  name: Linnex Manifest.json API
  slug: linnex-io-manifest-json-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The Offline.html API from Linnex, for offline.html.
  name: Linnex Offline.html API
  slug: linnex-io-offline-html-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The Platform API from Linnex, for platform.
  name: Linnex Platform API
  slug: linnex-io-platform-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The Public API from Linnex, for public.
  name: Linnex Public API
  slug: linnex-io-public-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The Push API from Linnex, for push.
  name: Linnex Push API
  slug: linnex-io-push-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The Sw.js API from Linnex, for sw.js.
  name: Linnex Sw.js API
  slug: linnex-io-sw-js-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The Team API from Linnex, for team.
  name: Linnex Team API
  slug: linnex-io-team-api
- baseURL: https://linnex.io
  baseurl_source: declared
  description: The .well Known API from Linnex, for .well known.
  name: Linnex .well Known API
  slug: linnex-io-well-known-api
artifact_total: 99
asyncapis:
- description: ''
  name: Linnex Io Webhooks
  slug: linnex-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/linnex-io/agentic-access/linnex-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/linnex-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/linnex-io/rules/linnex-io-rules.yml
  title: ''
  type: Spectral
  url: rules/linnex-io-rules.yml
- group: design
  href: https://artifacts.apis.io/linnex-io/json-ld/linnex-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/linnex-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/linnex-io/vocabulary/linnex-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/linnex-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/linnex-io/asyncapi/linnex-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/linnex-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/linnex-io/conformance/linnex-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/linnex-io-conformance.yml
- group: operate
  href: https://artifacts.apis.io/linnex-io/rate-limits/linnex-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/linnex-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/linnex-io/plans/linnex-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linnex-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/linnex-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/linnex-io/data-model/linnex-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/linnex-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/linnex-io/changelog/linnex-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/linnex-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/linnex-io/conventions/linnex-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/linnex-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/linnex-io/conventions/linnex-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/linnex-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/linnex-io/authentication/linnex-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/linnex-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/linnex-io/scopes/linnex-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/linnex-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/linnex-io/errors/linnex-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/linnex-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/linnex-io/errors/linnex-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/linnex-io-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/linnex-io/llms/linnex-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linnex-io-llms.txt
- group: build
  href: https://artifacts.apis.io/linnex-io/mcp/linnex-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/linnex-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/linnex-io/mcp/linnex-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/linnex-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/linnex-io/well-known/linnex-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/linnex-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/linnex-io/hosts/linnex-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/linnex-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/linnex-io/integrations/linnex-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/linnex-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/linnex-io/packages/linnex-io-packages.yml
  title: ''
  type: SDKs
  url: packages/linnex-io-packages.yml
- group: build
  href: https://artifacts.apis.io/linnex-io/packages/linnex-io-packages.yml
  title: ''
  type: Packages
  url: packages/linnex-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/linnex-io/security/linnex-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linnex-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://linnex.io/
- group: docs
  title: ''
  type: Documentation
  url: https://linnex.io/documentation/en/
- group: docs
  title: ''
  type: APIReference
  url: https://linnex.io/documentation/en/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://linnex.io/documentation/en/quickstart/
- group: operate
  title: ''
  type: Support
  url: https://linnex.io/support
- group: company
  title: ''
  type: Blog
  url: https://linnex.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://linnex.io/blog/feed.xml
- group: operate
  title: ''
  type: Roadmap
  url: https://linnex.io/roadmap
- group: commercial
  title: ''
  type: TermsOfService
  url: https://linnex.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://linnex.io/policy
- group: company
  title: ''
  type: About
  url: https://linnex.io/about
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/zamb124/linnex-plugins
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://linnex.io/en/policy
- group: other
  title: ''
  type: DataResidency
  url: https://linnex.io/en/policy
created: '2026-12-25'
description: Linnex is a Russian business automation platform built around AI flows and LLM agents, sold as cloud, hybrid or on-premise. Its products include Tasks, Stock (WMS), Linnex Desktop, AI Studio (an agent builder), the Linnex AI Router LLM proxy, Linnex Memory and the NetWorkle knowledge graph, Sync chat, Documents, Geo, Wiki and Shop. Developers reach it through an A2A JSON-RPC API for published agent workflows, a NetWorkle/Memory HTTP API, a company Secrets/variables service, a remote MCP server with OAuth, and agent plugins for Claude Code, Codex, Cursor, Copilot and Gemini.
image: https://linnex.io/static/core/assets/service_logos/frontend_logo.svg
json_schemas:
- name: AIProvidersCapabilityUpdate
  property_count: 14
  slug: linnex-io-aiproviders-capability-update
- name: CalendarConnectIntegrationRequest
  property_count: 12
  slug: linnex-io-calendar-connect-integration-request
- name: CalendarEvent
  property_count: 25
  slug: linnex-io-calendar-event
- name: CalendarUpsertRequest
  property_count: 18
  slug: linnex-io-calendar-upsert-request
- name: CompanyCreated
  property_count: 4
  slug: linnex-io-company-created
- name: CompanySlugCheckResult
  property_count: 2
  slug: linnex-io-company-slug-check-result
- name: CookieConsentCreateBody
  property_count: 5
  slug: linnex-io-cookie-consent-create-body
- name: CookieConsentRecord
  property_count: 12
  slug: linnex-io-cookie-consent-record
- name: CreateEmbedConfigRequest
  property_count: 22
  slug: linnex-io-create-embed-config-request
- name: EmbedConfig
  property_count: 31
  slug: linnex-io-embed-config
- name: EntityCreate
  property_count: 14
  slug: linnex-io-entity-create
- name: EntityResponse
  property_count: 26
  slug: linnex-io-entity-response
- name: FlowInterfaceResponse
  property_count: 9
  slug: linnex-io-flow-interface-response
- name: JsonValue
  property_count: 0
  slug: linnex-io-json-value
- name: MemoryRecallRequest
  property_count: 8
  slug: linnex-io-memory-recall-request
- name: Namespace
  property_count: 11
  slug: linnex-io-namespace
- name: NetworkleMemoryReflectArgs
  property_count: 5
  slug: linnex-io-networkle-memory-reflect-args
- name: OnlyOfficeLlmProxyEnvelope
  property_count: 4
  slug: linnex-io-only-office-llm-proxy-envelope
- name: OpenAIChatCompletionsRequest
  property_count: 13
  slug: linnex-io-open-aichat-completions-request
- name: OpenAIImagesGenerationsRequest
  property_count: 5
  slug: linnex-io-open-aiimages-generations-request
- name: OpenAIModelsResponse
  property_count: 2
  slug: linnex-io-open-aimodels-response
- name: PlatformVariable
  property_count: 14
  slug: linnex-io-platform-variable
- name: RelationshipCreate
  property_count: 7
  slug: linnex-io-relationship-create
- name: Relationship
  property_count: 11
  slug: linnex-io-relationship
- name: SystemAccessGranted
  property_count: 3
  slug: linnex-io-system-access-granted
- name: SystemAccessRevoked
  property_count: 3
  slug: linnex-io-system-access-revoked
- name: UpdateEmbedConfigRequest
  property_count: 23
  slug: linnex-io-update-embed-config-request
- name: UserUpdate
  property_count: 9
  slug: linnex-io-user-update
- name: VariableWriteRequest
  property_count: 9
  slug: linnex-io-variable-write-request
jsonld:
- class_count: 120
  name: Linnex Io Context
  property_count: 280
  slug: linnex-io-context
layout: provider
mcp_servers:
- description: 'Remote MCP server for Linnex Wiki, Sync, Flows and Linnex Memory. Registry description: "Read a Linnex Wiki page and draft a reply in Sync. Review the message before it goes out." Writes with proposal'
  name: Linnex MCP Server
  slug: linnex-mcp-server
modified: '2026-12-25'
name: Linnex
nav: Providers
network: true
overview: 'Linnex publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 57 APIs, including A2a Push API, Account Deletion API, API Keys API, and 54 more. Tagged areas include Company, Business Automation, AI Agents, A2A, and MCP.


  The Linnex catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Linnex''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 33 more developer resources.'
plans:
- name: Linnex Plans Pricing
  plan_count: 2
  slug: linnex-io-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 3
  name: Linnex Rate Limits
  slug: linnex-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Linnex API Rules
  rule_count: 50
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 14
  slug: linnex-io-rules
scopes:
- name: Linnex Scopes
  scope_count: 6
  slug: linnex-io-scopes
  summary_line: 6 scopes
score:
  band: strong
  composite: 59.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.04
      facet: regulatory
      mean: 15.1
      score: 35.4
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 50.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.31
  coverage:
    artifact_dirs: 27
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 58.6
    developer_ergonomics: 55.2
    discoverability: 80.0
    operational_transparency: 59.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 17
      marker_coverage: 100.0
      total: 56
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
    score: 61.1
security:
- kind: authentication
  name: Linnex Authentication
  slug: linnex-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Linnex Domain Security
  slug: linnex-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: a2a-agent-message
  slug: linnex-io-a2a-agent-message
  url: https://artifacts.apis.io/linnex-io/skills/linnex-io-a2a-agent-message.md
- name: agent-memory-retain-recall
  slug: linnex-io-agent-memory-retain-recall
  url: https://artifacts.apis.io/linnex-io/skills/linnex-io-agent-memory-retain-recall.md
- name: knowledge-graph-entities
  slug: linnex-io-knowledge-graph-entities
  url: https://artifacts.apis.io/linnex-io/skills/linnex-io-knowledge-graph-entities.md
slug: linnex-io
tags:
- Company
- Business Automation
- AI Agents
- A2A
- MCP
- Knowledge Graph
- Agent Memory
- LLM Gateway
- Warehouse Management
website: https://linnex.io/
---
