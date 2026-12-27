---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: documented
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 1
  name: Mensageiro Agentic Access
  operation_count: 85
  slug: mensageiro-ai-agentic-access
  summary_line: 85 operations · 41 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.mensageiro.ai
  baseurl_source: declared
  description: 'Speech to text: transcription and translation into English.'
  name: Mensageiro Audio API
  slug: mensageiro-ai-audio-api
- baseURL: https://api.mensageiro.ai
  baseurl_source: declared
  description: The account's available balance, read by any of its keys.
  name: Mensageiro Balance API
  slug: mensageiro-ai-balance-api
- baseURL: https://api.mensageiro.ai
  baseurl_source: declared
  description: 'Batch API: upload a JSONL file of requests, run it within 24 hours, download the answers.'
  name: Mensageiro Batch API
  slug: mensageiro-ai-batch-api
- baseURL: https://api.mensageiro.ai
  baseurl_source: declared
  description: Model requests in the OpenAI, Anthropic and Gemini wire formats.
  name: Mensageiro Chat API
  slug: mensageiro-ai-chat-api
- baseURL: https://api.mensageiro.ai
  baseurl_source: declared
  description: 'Log export: every request, host-free, to your own webhook, Langfuse or any OpenTelemetry (OTLP/HTTP) backend. An admin key or a console sign-in.'
  name: Mensageiro Exports API
  slug: mensageiro-ai-exports-api
- baseURL: https://api.mensageiro.ai
  baseurl_source: declared
  description: 'Opt-in checks on your own traffic: blocked patterns, prompt injection detection and a tool policy, per key or as the organization''s default.'
  name: Mensageiro Guardrails API
  slug: mensageiro-ai-guardrails-api
- baseURL: https://api.mensageiro.ai
  baseurl_source: declared
  description: 'Invoices: a PDF per credited top-up, numbered INV-<year>-<n> per organization, with the billing details the organization saved. An admin key or a console sign-in.'
  name: Mensageiro Invoices API
  slug: mensageiro-ai-invoices-api
- baseURL: https://api.mensageiro.ai
  baseurl_source: declared
  description: 'The key API: hand out keys that each carry their own prepaid budget, and manage them with an admin key.'
  name: Mensageiro Keys API
  slug: mensageiro-ai-keys-api
- baseURL: https://api.mensageiro.ai
  baseurl_source: declared
  description: 'The organization MCP gateway: your MCP servers behind one endpoint, on your API key.'
  name: Mensageiro MCP API
  slug: mensageiro-ai-mcp-api
- baseURL: https://api.mensageiro.ai
  baseurl_source: declared
  description: Images, video, speech and 3D.
  name: Mensageiro Media API
  slug: mensageiro-ai-media-api
- baseURL: https://api.mensageiro.ai
  baseurl_source: declared
  description: This document.
  name: Mensageiro Meta API
  slug: mensageiro-ai-meta-api
- baseURL: https://api.mensageiro.ai
  baseurl_source: declared
  description: What a key can call, and the public catalog with prices.
  name: Mensageiro Models API
  slug: mensageiro-ai-models-api
- baseURL: https://api.mensageiro.ai
  baseurl_source: declared
  description: 'Saved presets: a model, fallbacks, params, a system prompt and tools under one name, called as `model: "@preset/<name>"`.'
  name: Mensageiro Presets API
  slug: mensageiro-ai-presets-api
- baseURL: https://api.mensageiro.ai
  baseurl_source: declared
  description: Cost before sending.
  name: Mensageiro Pricing API
  slug: mensageiro-ai-pricing-api
- baseURL: https://api.mensageiro.ai
  baseurl_source: declared
  description: What a finished request cost, and the signed proof of it.
  name: Mensageiro Receipts API
  slug: mensageiro-ai-receipts-api
- baseURL: https://api.mensageiro.ai
  baseurl_source: declared
  description: 'Web search on its own: the chat tools'' web_search as one request, billed per search.'
  name: Mensageiro Search API
  slug: mensageiro-ai-search-api
- baseURL: https://api.mensageiro.ai
  baseurl_source: declared
  description: 'Session traces: requests grouped by the x-session-id they carried, and the usage log as CSV. An admin key or a console sign-in.'
  name: Mensageiro Sessions API
  slug: mensageiro-ai-sessions-api
- baseURL: https://api.mensageiro.ai
  baseurl_source: declared
  description: 'Sign in with Mensageiro: an app gets a key for its user through OAuth with PKCE.'
  name: Mensageiro Sign In API
  slug: mensageiro-ai-sign-in-api
- baseURL: https://api.mensageiro.ai
  baseurl_source: declared
  description: 'Public feeds: service status with 90 days of incidents, status emails by subscription, and the daily real-model check.'
  name: Mensageiro Status API
  slug: mensageiro-ai-status-api
- baseURL: https://api.mensageiro.ai
  baseurl_source: declared
  description: 'Account-event webhooks: balance.low, balance.empty, key.budget_reached, key.limit_reached, topup.credited, payment.failed, incident.opened and incident.resolved, signed to up to three HTTPS URLs.'
  name: Mensageiro Webhooks API
  slug: mensageiro-ai-webhooks-api
artifact_total: 37
common:
- group: other
  href: https://artifacts.apis.io/mensageiro-ai/capabilities/mensageiro-ai-capability-edges.yml
  title: Mensageiro Business Capability Map
  type: CapabilityMap
  url: capabilities/mensageiro-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mensageiro-ai/agentic-access/mensageiro-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mensageiro-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mensageiro-ai/plans/mensageiro-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mensageiro-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mensageiro-ai/rules/mensageiro-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/mensageiro-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/mensageiro-ai/json-ld/mensageiro-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mensageiro-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/mensageiro-ai/vocabulary/mensageiro-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mensageiro-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mensageiro-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mensageiro-ai/data-model/mensageiro-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mensageiro-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/mensageiro-ai/errors/mensageiro-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mensageiro-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mensageiro-ai/conformance/mensageiro-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mensageiro-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mensageiro-ai/llms/mensageiro-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mensageiro-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/mensageiro-ai/mcp/mensageiro-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mensageiro-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/mensageiro-ai/well-known/mensageiro-ai-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mensageiro-ai-app-security.txt
- group: agent
  href: https://artifacts.apis.io/mensageiro-ai/well-known/mensageiro-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mensageiro-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/mensageiro-ai/hosts/mensageiro-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mensageiro-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/mensageiro-ai/vendors/mensageiro-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mensageiro-ai-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://github.com/EvolutionAPI/evolution-api/blob/main/src/api/integrations/event/webhook/webhook.schema.ts
- group: start
  title: ''
  type: Sandbox
  url: https://app.mensageiro.ai/console
- group: auth
  href: https://artifacts.apis.io/mensageiro-ai/authentication/mensageiro-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mensageiro-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mensageiro-ai/security/mensageiro-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mensageiro-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mensageiro.ai
- group: docs
  title: ''
  type: Documentation
  url: https://mensageiro.ai/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mensageiro.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://mensageiro.ai/precos
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mensageiro.ai/termos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mensageiro.ai/privacidade
- group: operate
  title: ''
  type: Support
  url: https://mensageiro.ai/contato
created: '2026-11-16'
description: Mensageiro provides AI-powered WhatsApp customer service agents that operate 24/7, allowing businesses to automate conversations, capture orders, and hand off to human agents when needed. Users can create agents via a web console, connect their WhatsApp number through QR code, and customize responses. The platform offers segment-specific solutions for clinics, restaurants, real estate, e‑commerce, and more, with pricing plans and documentation available online.
image: https://mensageiro.ai/opengraph-image
json_schemas:
- name: Catalog
  property_count: 9
  slug: mensageiro-ai-catalog
- name: ChatCompletionRequest
  property_count: 13
  slug: mensageiro-ai-chat-completion-request
- name: KeyCreate
  property_count: 25
  slug: mensageiro-ai-key-create
- name: KeyPatch
  property_count: 23
  slug: mensageiro-ai-key-patch
- name: MessagesRequest
  property_count: 11
  slug: mensageiro-ai-messages-request
- name: StatusFeed
  property_count: 4
  slug: mensageiro-ai-status-feed
jsonld:
- class_count: 81
  name: Mensageiro Ai Context
  property_count: 261
  slug: mensageiro-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.mensageiro.ai requiring an API key.
  name: Mensageiro MCP Server
  slug: mensageiro-ai-mcp-yml
modified: '2026-11-16'
name: Mensageiro
nav: Providers
network: true
overview: 'Mensageiro publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Audio API, Balance API, Batch API, and 17 more. Tagged areas include WhatsApp and AI Chatbot.


  The Mensageiro catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mensageiro''s developer surface includes sandbox, authentication, documentation, pricing, support, and 22 more developer resources.'
plans:
- name: Mensageiro Plans Pricing
  plan_count: 4
  slug: mensageiro-ai-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Mensageiro API Rules
  rule_count: 68
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 17
  slug: mensageiro-ai-rules
score:
  band: developing
  composite: 51.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 48.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.74
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 67.7
    developer_ergonomics: 43.6
    discoverability: 76.7
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/mensageiro-ai/mensageiro-ai-2026-12-08T230738.png
security:
- kind: authentication
  name: Mensageiro Authentication
  slug: mensageiro-ai-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Mensageiro Domain Security
  slug: mensageiro-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: mensageiro-ai-batch-create-and-monitor
  slug: mensageiro-ai-batch-create-and-monitor
  url: https://artifacts.apis.io/mensageiro-ai/skills/mensageiro-ai-batch-create-and-monitor.md
- name: mensageiro-ai-manage-exports
  slug: mensageiro-ai-manage-exports
  url: https://artifacts.apis.io/mensageiro-ai/skills/mensageiro-ai-manage-exports.md
- name: mensageiro-ai-manage-webhooks
  slug: mensageiro-ai-manage-webhooks
  url: https://artifacts.apis.io/mensageiro-ai/skills/mensageiro-ai-manage-webhooks.md
- name: mensageiro-ai-register-mcp-server
  slug: mensageiro-ai-register-mcp-server
  url: https://artifacts.apis.io/mensageiro-ai/skills/mensageiro-ai-register-mcp-server.md
slug: mensageiro-ai
tags:
- WhatsApp
- AI Chatbot
website: https://mensageiro.ai
---
