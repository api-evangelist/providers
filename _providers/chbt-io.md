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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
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
  score: 53.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://app.chbt.io/api/v1
  baseurl_source: declared
  description: 'Narrow REST API for helpdesk systems: list a bot''s conversations, read message history, reply to the customer in the channel they wrote from (Telegram, MAX, VK, web widget), message a known contact by'
  name: ЧБТ Public API
  slug: chbt-public-api
- description: Remote streamable-HTTP MCP server that lets Claude, ChatGPT or Cursor read bot statistics, scenario funnels, leads, conversations and broadcasts, and draft scenario edits; replies to customers and ena
  name: ЧБТ MCP Server
  slug: chbt-mcp-server
artifact_total: 20
asyncapis:
- description: ''
  name: Chbt Io Webhooks
  slug: chbt-io-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/chbt-io/rate-limits/chbt-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chbt-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chbt-io/plans/chbt-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chbt-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/chbt-io/rules/chbt-io-rules.yml
  title: ''
  type: Spectral
  url: rules/chbt-io-rules.yml
- group: design
  href: https://artifacts.apis.io/chbt-io/json-ld/chbt-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chbt-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/chbt-io/vocabulary/chbt-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chbt-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/chbt-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/chbt-io/asyncapi/chbt-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/chbt-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/chbt-io/data-model/chbt-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chbt-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/chbt-io/changelog/chbt-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/chbt-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/chbt-io/conventions/chbt-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/chbt-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/chbt-io/conventions/chbt-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chbt-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/chbt-io/authentication/chbt-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chbt-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/chbt-io/scopes/chbt-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/chbt-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/chbt-io/lifecycle/chbt-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chbt-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chbt-io/errors/chbt-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chbt-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chbt-io/conformance/chbt-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chbt-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chbt-io/llms/chbt-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chbt-io-llms.txt
- group: build
  href: https://artifacts.apis.io/chbt-io/mcp/chbt-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/chbt-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/chbt-io/well-known/chbt-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chbt-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/chbt-io/hosts/chbt-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/chbt-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/chbt-io/integrations/chbt-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/chbt-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/chbt-io/security/chbt-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chbt-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chbt.io/
- group: docs
  title: ''
  type: Documentation
  url: https://chbt.io/help/api
- group: operate
  title: ''
  type: Support
  url: https://chbt.io/help
- group: company
  title: ''
  type: Blog
  url: https://chbt.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://chbt.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.chbt.io/register
- group: start
  title: ''
  type: Login
  url: https://app.chbt.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chbt.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chbt.io/privacy
- group: design
  title: ''
  type: Webhooks
  url: https://chbt.io/help/webhooks
- group: operate
  title: ''
  type: ChangeLog
  url: https://chbt.io/updates
- group: company
  title: ''
  type: About
  url: https://chbt.io/about
- group: build
  title: ''
  type: Integrations
  url: https://chbt.io/integrations
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://chbt.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://chbt.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://chbt.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://chbt.io/mcp
  - status: 401
    url: https://app.chbt.io/mcp
  - status: 200
    url: https://chbt.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'ЧБТ (chbt.io) is a Russian AI chatbot builder for Telegram, MAX, VKontakte and a website chat widget: one no-code scenario runs in every channel, conversations land in a shared operator inbox, and the product adds a CRM, broadcasts, an AI agent answering from a knowledge base and an AI seller that picks products from a catalog. Developers get a narrow public REST API for conversations, replies and operator presence (for helpdesk integrations), signed HMAC webhooks on conversation events, an inbound webhook scenario trigger, and a remote MCP server (OAuth or project token) published in the official MCP registry as io.chbt/chbt. Operated by ИП Морозов Артем Алексеевич (the Mobzio team).'
image: https://chbt.io/favicon.ico
json_schemas:
- name: GetConversationsIdMessagesResponse
  property_count: 1
  slug: chbt-io-get-conversations-id-messages-response
- name: GetConversationsResponse
  property_count: 1
  slug: chbt-io-get-conversations-response
- name: GetPresenceResponse
  property_count: 1
  slug: chbt-io-get-presence-response
- name: PostConversationsIdMessagesRequest
  property_count: 2
  slug: chbt-io-post-conversations-id-messages-request
- name: PostMessagesRequest
  property_count: 5
  slug: chbt-io-post-messages-request
- name: PostPresenceRequest
  property_count: 2
  slug: chbt-io-post-presence-request
jsonld:
- class_count: 12
  name: Chbt Io Context
  property_count: 11
  slug: chbt-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.chbt.io over streamable HTTP requiring OAuth; 19 tools listed.
  name: ЧБТ MCP server
  slug: io-chbt-chbt
- description: ''
  name: MCP Registry entry (io.chbt/chbt)
  slug: mcp-registry-entry-io-chbt-chbt
modified: '2026-12-24'
name: ЧБТ — чат-боты
nav: Providers
network: true
overview: 'ЧБТ — чат-боты is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including ЧБТ Public API, and 1 more. Tagged areas include Chatbots, Conversational AI, Messaging, Telegram, and Customer Service.


  The ЧБТ — чат-боты catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ЧБТ — чат-боты''s developer surface includes changelog, authentication, documentation, support, engineering blog, pricing, signup flow, and 31 more developer resources.'
plans:
- name: ЧБТ — чат-боты Plans Pricing
  plan_count: 3
  slug: chbt-io-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: ЧБТ — чат-боты Rate Limits
  slug: chbt-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: ЧБТ — чат-боты API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: chbt-io-rules
scopes:
- name: ЧБТ — чат-боты Scopes
  scope_count: 3
  slug: chbt-io-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 47.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.35
      facet: regulatory
      mean: 17.9
      score: 40.2
      weight: 0.15
    base: 43.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.21
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 34.2
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 40.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ЧБТ — чат-боты Authentication
  slug: chbt-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: ЧБТ — чат-боты Domain Security
  slug: chbt-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: chbt-io-helpdesk-reply
  slug: chbt-io-helpdesk-reply
  url: https://artifacts.apis.io/chbt-io/skills/chbt-io-helpdesk-reply.md
- name: chbt-io-notify-contact-by-phone
  slug: chbt-io-notify-contact-by-phone
  url: https://artifacts.apis.io/chbt-io/skills/chbt-io-notify-contact-by-phone.md
slug: chbt-io
tags:
- Chatbots
- Conversational AI
- Messaging
- Telegram
- Customer Service
- Help Desk
- MCP
- Webhook
- No-Code
- Russia
website: https://chbt.io/
---
