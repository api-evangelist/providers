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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: KivoHub Agentic Access
  operation_count: 20
  slug: kivohub-ai-agentic-access
  summary_line: 20 operations · 8 acting
api_count: 1
apis:
- description: Free, read-only remote MCP server over a base of Brazilian federal laws and court precedents (súmulas and themes of the STF, STJ and TST), returning the official text with the official source link and
  name: KivoHub Pesquisa de Leis MCP Server
  slug: pesquisa-de-leis-mcp
- description: 'Remote Streamable HTTP MCP server that lets Claude, Codex and Cursor read, search, summarize, organize and reply to a WhatsApp account connected by QR code (unofficial) or the official API. OAuth 2.1 '
  name: KivoHub WhatsApp MCP Server
  slug: whatsapp-mcp
- description: 'Authenticated remote MCP connector for managing the AI assistants of a KivoHub account from Claude: list assistants and their configuration, validate and simulate changes without applying them, review'
  name: KivoHub MCP Connector for Claude
  slug: assistants-mcp
- baseURL: https://wa.kivohub.ai
  baseurl_source: declared
  description: The health-controller API from KivoHub, for health-controller.
  name: KivoHub Health Controller API
  slug: kivohub-ai-health-controller-api
- baseURL: https://wa.kivohub.ai
  baseurl_source: declared
  description: The media-controller API from KivoHub, for media-controller.
  name: KivoHub Media Controller API
  slug: kivohub-ai-media-controller-api
- baseURL: https://wa.kivohub.ai
  baseurl_source: declared
  description: Envio e histórico de mensagens
  name: KivoHub Mensagens API
  slug: kivohub-ai-mensagens-api
- baseURL: https://wa.kivohub.ai
  baseurl_source: declared
  description: Números de WhatsApp do tenant
  name: KivoHub Números API
  slug: kivohub-ai-numeros-api
- baseURL: https://wa.kivohub.ai
  baseurl_source: declared
  description: Criação e gestão de templates HSM
  name: KivoHub Templates API
  slug: kivohub-ai-templates-api
- baseURL: https://wa.kivohub.ai
  baseurl_source: declared
  description: Configuração de webhooks de eventos
  name: KivoHub Webhooks API
  slug: kivohub-ai-webhooks-api
artifact_total: 32
common:
- group: build
  href: https://artifacts.apis.io/kivohub-ai/integrations/kivohub-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/kivohub-ai-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/kivohub-ai/agentic-access/kivohub-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kivohub-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/kivohub-ai/rate-limits/kivohub-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kivohub-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kivohub-ai/plans/kivohub-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kivohub-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kivohub-ai/rules/kivohub-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/kivohub-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/kivohub-ai/json-ld/kivohub-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kivohub-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/kivohub-ai/vocabulary/kivohub-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kivohub-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kivohub-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kivohub-ai/data-model/kivohub-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kivohub-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/kivohub-ai/conventions/kivohub-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kivohub-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/kivohub-ai/conventions/kivohub-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kivohub-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/kivohub-ai/scopes/kivohub-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kivohub-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/kivohub-ai/conformance/kivohub-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kivohub-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kivohub-ai/llms/kivohub-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kivohub-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/kivohub-ai/mcp/kivohub-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/kivohub-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/kivohub-ai/mcp/kivohub-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kivohub-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kivohub-ai/well-known/kivohub-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kivohub-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/kivohub-ai/hosts/kivohub-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kivohub-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/kivohub-ai/vendors/kivohub-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kivohub-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/kivohub-ai/authentication/kivohub-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kivohub-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://kivohub.ai/
- group: auth
  href: https://artifacts.apis.io/kivohub-ai/security/kivohub-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kivohub-ai-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://wa.kivohub.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://wa.kivohub.ai/swagger-ui/index.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://kivohub.ai/api-whatsapp
- group: company
  title: ''
  type: Blog
  url: https://kivohub.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://kivohub.ai/precos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kivohub.ai/privacidade
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kivohub.ai/termos
- group: start
  title: ''
  type: Login
  url: https://app.kivohub.ai/auth/login
- group: start
  title: ''
  type: SignUp
  url: https://app.kivohub.ai/auth/register
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/KivoHub
- group: operate
  title: ''
  type: Support
  url: https://kivohub.ai/faq
- group: company
  title: ''
  type: About
  url: https://kivohub.ai/sobre
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://kivohub.ai/privacidade
created: '2026-12-24'
description: 'KivoHub (KivoHub.ai, operated by Thiago Santos Soluções Digitais Ltda, CNPJ 41.364.591/0001-63) is a Brazilian SaaS platform for building AI agents for WhatsApp that answer, qualify leads and schedule appointments for small businesses such as law firms, clinics and real estate agencies. For developers it runs the KivoHub WhatsApp API, a credit-billed REST API over the official WhatsApp Business Platform for sending messages and managing numbers, templates and webhooks, plus remote MCP servers: a free, unauthenticated Brazilian federal legislation and court precedent search server (Pesquisa de Leis), a WhatsApp MCP server for Claude, Codex and Cursor, and an account connector for managing KivoHub assistants from Claude.'
image: https://kivohub.ai/opengraph-image?5b5e8b1b86b4ad48
json_schemas:
- name: CreateTemplateRequest
  property_count: 5
  slug: kivohub-ai-create-template-request
- name: PageMapStringObject
  property_count: 3
  slug: kivohub-ai-page-map-string-object
- name: SendRequest
  property_count: 12
  slug: kivohub-ai-send-request
- name: SendResponse
  property_count: 5
  slug: kivohub-ai-send-response
- name: TemplateDTO
  property_count: 9
  slug: kivohub-ai-template-dto
jsonld:
- class_count: 5
  name: Kivohub Ai Context
  property_count: 23
  slug: kivohub-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at leis.kivohub.ai over streamable HTTP; 3 tools listed.
  name: KivoHub MCP Server
  slug: kivo-legislation
modified: '2026-12-24'
name: KivoHub
nav: Providers
network: true
overview: 'KivoHub publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Health Controller API, Media Controller API, Mensagens API, and 6 more. Tagged areas include Company, WhatsApp, Messaging, AI Agents, and MCP.


  The KivoHub catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  KivoHub''s developer surface includes authentication, documentation, API reference, engineering blog, pricing, signup flow, support, and 28 more developer resources.'
plans:
- name: KivoHub Plans Pricing
  plan_count: 4
  slug: kivohub-ai-plans-pricing
- name: KivoHub Whatsapp Api Plans
  plan_count: 4
  slug: kivohub-ai-whatsapp-api-plans
random_paper: 7
rate_limits:
- limit_count: 4
  name: KivoHub Rate Limits
  slug: kivohub-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: KivoHub API Rules
  rule_count: 53
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 2
  slug: kivohub-ai-rules
scopes:
- name: KivoHub Scopes
  scope_count: 7
  slug: kivohub-ai-scopes
  summary_line: 7 scopes
score:
  band: strong
  composite: 58.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 17.9
      score: 33.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.76
  coverage:
    artifact_dirs: 23
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 74.7
    developer_ergonomics: 52.9
    discoverability: 85.0
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: KivoHub Authentication
  slug: kivohub-ai-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: KivoHub Domain Security
  slug: kivohub-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 8
skills:
- name: manage-webhooks
  slug: kivohub-ai-manage-webhooks
  url: https://artifacts.apis.io/kivohub-ai/skills/kivohub-ai-manage-webhooks.md
- name: pesquisa-de-leis
  slug: kivohub-ai-pesquisa-de-leis
  url: https://artifacts.apis.io/kivohub-ai/skills/kivohub-ai-pesquisa-de-leis.md
- name: send-whatsapp-message
  slug: kivohub-ai-send-whatsapp-message
  url: https://artifacts.apis.io/kivohub-ai/skills/kivohub-ai-send-whatsapp-message.md
- name: wa-briefing
  slug: kivohub-ai-wa-briefing
  url: https://artifacts.apis.io/kivohub-ai/skills/kivohub-ai-wa-briefing.md
- name: wa-group-digest
  slug: kivohub-ai-wa-group-digest
  url: https://artifacts.apis.io/kivohub-ai/skills/kivohub-ai-wa-group-digest.md
- name: wa-report
  slug: kivohub-ai-wa-report
  url: https://artifacts.apis.io/kivohub-ai/skills/kivohub-ai-wa-report.md
- name: wa-safe-send
  slug: kivohub-ai-wa-safe-send
  url: https://artifacts.apis.io/kivohub-ai/skills/kivohub-ai-wa-safe-send.md
- name: wa-triage
  slug: kivohub-ai-wa-triage
  url: https://artifacts.apis.io/kivohub-ai/skills/kivohub-ai-wa-triage.md
slug: kivohub-ai
tags:
- Company
- WhatsApp
- Messaging
- AI Agents
- MCP
- Legal Research
- Brazil
- Customer Service
- Chatbots
- Legislation
website: https://kivohub.ai/
---
