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
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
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
  score: 43.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://api.picchat.com.br
  baseurl_source: declared
  description: 'REST API for any PicChat account: read tickets, messages, contacts, lists, campaigns, automations, channels, templates, AI assistants and knowledge bases (/v1), create or update contacts, and enroll c'
  name: PicChat Public API
  slug: picchat-public-api
- description: 'WhatsApp-as-infrastructure REST API for PicChat Infra (developer) accounts on top of Meta''s official Cloud API: send text, media, template and interactive messages, check message status, list channels'
  name: PicChat Infra API
  slug: picchat-infra-api
- description: Official remote MCP server (OAuth sign-in) that exposes a PicChat account to Claude, ChatGPT, Cursor, VS Code and Gemini CLI as tools, honoring the user's permission group; also distributed as the pic
  name: PicChat MCP Server
  slug: picchat-mcp-server
artifact_total: 19
common:
- group: operate
  href: https://artifacts.apis.io/picchat-io/rate-limits/picchat-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/picchat-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/picchat-io/plans/picchat-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/picchat-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/picchat-io/rules/picchat-io-rules.yml
  title: ''
  type: Spectral
  url: rules/picchat-io-rules.yml
- group: design
  href: https://artifacts.apis.io/picchat-io/json-ld/picchat-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/picchat-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/picchat-io/vocabulary/picchat-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/picchat-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/picchat-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/picchat-io/data-model/picchat-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/picchat-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/picchat-io/changelog/picchat-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/picchat-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/picchat-io/conventions/picchat-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/picchat-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/picchat-io/conventions/picchat-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/picchat-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/picchat-io/authentication/picchat-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/picchat-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/picchat-io/lifecycle/picchat-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/picchat-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/picchat-io/errors/picchat-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/picchat-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/picchat-io/errors/picchat-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/picchat-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/picchat-io/conformance/picchat-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/picchat-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/picchat-io/llms/picchat-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/picchat-io-llms.txt
- group: build
  href: https://artifacts.apis.io/picchat-io/mcp/picchat-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/picchat-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/picchat-io/mcp/picchat-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/picchat-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/picchat-io/well-known/picchat-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/picchat-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/picchat-io/hosts/picchat-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/picchat-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/picchat-io/integrations/picchat-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/picchat-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/picchat-io/vendors/picchat-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/picchat-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/picchat-io/packages/picchat-io-packages.yml
  title: ''
  type: SDKs
  url: packages/picchat-io-packages.yml
- group: build
  href: https://artifacts.apis.io/picchat-io/packages/picchat-io-packages.yml
  title: ''
  type: Packages
  url: packages/picchat-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/picchat-io/security/picchat-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/picchat-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://picchat.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.picchat.com.br/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.picchat.com.br/referencia
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.picchat.com.br/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://picchat.io/en/whatsapp-business-api
- group: company
  title: ''
  type: Blog
  url: https://blog.picchat.com.br
- group: commercial
  title: ''
  type: Pricing
  url: https://picchat.com.br/#precos
- group: start
  title: ''
  type: SignUp
  url: https://app.picchat.com.br/register
- group: start
  title: ''
  type: Login
  url: https://app.picchat.com.br
- group: commercial
  title: ''
  type: TermsOfService
  url: https://picchat.com.br/termos-de-uso
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://picchat.com.br/politica-de-privacidade
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.picchat.com.br/changelog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://picchat.io/en/politica-de-privacidade
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://mcp.picchat.io/mcp
  - status: 200
    url: https://picchat.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: PicChat (Picchat) is a Brazilian WhatsApp customer service and sales platform built on Meta's official WhatsApp Business Platform, and a Meta Business Partner. It offers a shared inbox with AI agents, campaigns, automations and a sales pipeline for small and mid-size teams, plus a public REST API and a remote MCP server so developers and AI agents can read account data, sync contacts, trigger message automations and, on Infra accounts, use WhatsApp as messaging infrastructure (messages, templates, channels, webhooks and credit balance).
image: https://picchat.com.br/pt/opengraph-image?df40ee1482aae6a7
json_schemas:
- name: GetV1AutomationsResponse
  property_count: 5
  slug: picchat-io-get-v1-automations-response
- name: GetV1ChannelsIdResponse
  property_count: 21
  slug: picchat-io-get-v1-channels-id-response
- name: GetV1MeResponse
  property_count: 17
  slug: picchat-io-get-v1-me-response
- name: GetV1MessagesResponse
  property_count: 5
  slug: picchat-io-get-v1-messages-response
- name: GetV1TicketsResponse
  property_count: 5
  slug: picchat-io-get-v1-tickets-response
- name: GetV1TicketsTicketidResponse
  property_count: 23
  slug: picchat-io-get-v1-tickets-ticketid-response
jsonld:
- class_count: 48
  name: Picchat Io Context
  property_count: 191
  slug: picchat-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.picchat.io over streamable HTTP requiring OAuth; 59 tools listed.
  name: PicChat MCP Server
  slug: picchat
modified: '2026-12-25'
name: PicChat
nav: Providers
network: true
overview: 'PicChat is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Public API, and 2 more. Tagged areas include Company, WhatsApp, Messaging, Customer Service, and MCP.


  The PicChat catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PicChat''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 31 more developer resources.'
plans:
- name: PicChat Plans Pricing
  plan_count: 3
  slug: picchat-io-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 1
  name: PicChat Rate Limits
  slug: picchat-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: PicChat API Rules
  rule_count: 48
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 4
  slug: picchat-io-rules
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 17.9
      score: 23.5
      weight: 0.15
    base: 48.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.29
  coverage:
    artifact_dirs: 26
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 30.1
    developer_ergonomics: 59.9
    discoverability: 80.0
    operational_transparency: 33.3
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
    jurisdictions:
    - jurisdiction: BR
      standard: lgpd
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PicChat Authentication
  slug: picchat-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PicChat Domain Security
  slug: picchat-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: picchat-infra-send-whatsapp
  slug: picchat-io-infra-send-whatsapp
  url: https://artifacts.apis.io/picchat-io/skills/picchat-io-infra-send-whatsapp.md
- name: picchat-read-conversations
  slug: picchat-io-read-conversations
  url: https://artifacts.apis.io/picchat-io/skills/picchat-io-read-conversations.md
- name: picchat-sync-contact-and-dispatch
  slug: picchat-io-sync-contact-and-dispatch
  url: https://artifacts.apis.io/picchat-io/skills/picchat-io-sync-contact-and-dispatch.md
slug: picchat-io
tags:
- Company
- WhatsApp
- Messaging
- Customer Service
- MCP
- Conversational AI
- CRM
- Brazil
website: https://picchat.io/
---
