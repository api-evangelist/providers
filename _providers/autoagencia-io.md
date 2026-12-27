---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 67.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 76
  human_in_the_loop: 0
  name: AutoAgencia Agentic Access
  operation_count: 158
  slug: autoagencia-io-agentic-access
  summary_line: 158 operations · 76 acting
api_count: 1
apis:
- description: Remote Model Context Protocol server (HTTP JSON-RPC, sessionless) that lets Claude, ChatGPT, Codex and other assistants read and act on an AutoAgencia workspace. Sign-in is OAuth 2.0 with PKCE discove
  name: AutoAgencia MCP Server
  slug: autoagencia-mcp-server
- baseURL: https://autoagencia.io/api/public/zapier
  baseurl_source: declared
  description: Results, contacts, reconciliation and click protection.
  name: AutoAgencia Ad reports API
  slug: autoagencia-io-ad-reports-api
- baseURL: https://autoagencia.io/api/public/zapier
  baseurl_source: declared
  description: Budget, schedule, cities, advertised services, campaigns, approvals and page tests.
  name: AutoAgencia Ad settings API
  slug: autoagencia-io-ad-settings-api
- baseURL: https://autoagencia.io/api/public/zapier
  baseurl_source: declared
  description: What Rebeca and Ava know and how they serve.
  name: AutoAgencia AI assistants API
  slug: autoagencia-io-ai-assistants-api
- baseURL: https://autoagencia.io/api/public/zapier
  baseurl_source: declared
  description: AutoAgencia subscriptions and invoices.
  name: AutoAgencia Billing API
  slug: autoagencia-io-billing-api
- baseURL: https://autoagencia.io/api/public/zapier
  baseurl_source: declared
  description: Posts, articles, reviews, emails and online presence.
  name: AutoAgencia Content API
  slug: autoagencia-io-content-api
- baseURL: https://autoagencia.io/api/public/zapier
  baseurl_source: declared
  description: OmniLeadHub conversations (Rebeca).
  name: AutoAgencia Conversations API
  slug: autoagencia-io-conversations-api
- baseURL: https://autoagencia.io/api/public/zapier
  baseurl_source: declared
  description: Contacts, leads, pipelines, events and job status back to the card.
  name: AutoAgencia CRM API
  slug: autoagencia-io-crm-api
- baseURL: https://autoagencia.io/api/public/zapier
  baseurl_source: declared
  description: Email verification (AIMailCheck).
  name: AutoAgencia Email verification API
  slug: autoagencia-io-email-verification-api
- baseURL: https://autoagencia.io/api/public/zapier
  baseurl_source: declared
  description: Ideal customer, personas, plan, north star, numbers, tests and own metrics (Growth and ICP & Persona modules).
  name: AutoAgencia Growth & audience API
  slug: autoagencia-io-growth-audience-api
- baseURL: https://autoagencia.io/api/public/zapier
  baseurl_source: declared
  description: What waits for the owner and the overview across companies.
  name: AutoAgencia Inbox API
  slug: autoagencia-io-inbox-api
- baseURL: https://autoagencia.io/api/public/zapier
  baseurl_source: declared
  description: 'Brazilian tax invoices: NFS-e and NF-e.'
  name: AutoAgencia Invoices API
  slug: autoagencia-io-invoices-api
- baseURL: https://autoagencia.io/api/public/zapier
  baseurl_source: declared
  description: Your CRM stages sent to Meta (LeadAdsPilot).
  name: AutoAgencia Meta events API
  slug: autoagencia-io-meta-events-api
- baseURL: https://autoagencia.io/api/public/zapier
  baseurl_source: declared
  description: Registering and reversing real sales.
  name: AutoAgencia Sales API
  slug: autoagencia-io-sales-api
- baseURL: https://autoagencia.io/api/public/zapier
  baseurl_source: declared
  description: Support tickets.
  name: AutoAgencia Support API
  slug: autoagencia-io-support-api
- baseURL: https://autoagencia.io/api/public/zapier
  baseurl_source: declared
  description: Subscribing and removing webhooks.
  name: AutoAgencia Webhook subscriptions API
  slug: autoagencia-io-webhook-subscriptions-api
- baseURL: https://autoagencia.io/api/public/zapier
  baseurl_source: declared
  description: The connection and the workspaces it reaches; creating and deleting companies.
  name: AutoAgencia Workspace API
  slug: autoagencia-io-workspace-api
artifact_total: 32
asyncapis:
- description: ''
  name: Autoagencia Io Webhooks
  slug: autoagencia-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/autoagencia-io/agentic-access/autoagencia-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/autoagencia-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/autoagencia-io/rate-limits/autoagencia-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/autoagencia-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/autoagencia-io/plans/autoagencia-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/autoagencia-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/autoagencia-io/rules/autoagencia-io-rules.yml
  title: ''
  type: Spectral
  url: rules/autoagencia-io-rules.yml
- group: design
  href: https://artifacts.apis.io/autoagencia-io/json-ld/autoagencia-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/autoagencia-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/autoagencia-io/vocabulary/autoagencia-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/autoagencia-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/autoagencia-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/autoagencia-io/asyncapi/autoagencia-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/autoagencia-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/autoagencia-io/data-model/autoagencia-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/autoagencia-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/autoagencia-io/changelog/autoagencia-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/autoagencia-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/autoagencia-io/conventions/autoagencia-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/autoagencia-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/autoagencia-io/conventions/autoagencia-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/autoagencia-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/autoagencia-io/scopes/autoagencia-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/autoagencia-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/autoagencia-io/errors/autoagencia-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/autoagencia-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/autoagencia-io/conformance/autoagencia-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/autoagencia-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/autoagencia-io/llms/autoagencia-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autoagencia-io-llms.txt
- group: build
  href: https://artifacts.apis.io/autoagencia-io/mcp/autoagencia-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/autoagencia-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/autoagencia-io/mcp/autoagencia-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/autoagencia-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/autoagencia-io/well-known/autoagencia-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autoagencia-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/autoagencia-io/hosts/autoagencia-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/autoagencia-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/autoagencia-io/integrations/autoagencia-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/autoagencia-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/autoagencia-io/vendors/autoagencia-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/autoagencia-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/autoagencia-io/packages/autoagencia-io-packages.yml
  title: ''
  type: SDKs
  url: packages/autoagencia-io-packages.yml
- group: build
  href: https://artifacts.apis.io/autoagencia-io/packages/autoagencia-io-packages.yml
  title: ''
  type: Packages
  url: packages/autoagencia-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/autoagencia-io/authentication/autoagencia-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/autoagencia-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/autoagencia-io/security/autoagencia-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autoagencia-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://autoagencia.io/
- group: docs
  title: ''
  type: Documentation
  url: https://autoagencia.io/manual
- group: docs
  title: ''
  type: APIReference
  url: https://autoagencia.io/docs/api/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://autoagencia.io/desenvolvedores
- group: company
  title: ''
  type: Blog
  url: https://autoagencia.io/blog
- group: start
  title: ''
  type: Login
  url: https://autoagencia.io/login
- group: commercial
  title: ''
  type: Pricing
  url: https://autoagencia.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://autoagencia.io/privacidade
- group: commercial
  title: ''
  type: TermsOfService
  url: https://autoagencia.io/termos
- group: operate
  title: ''
  type: Support
  url: https://autoagencia.io/ajuda
- group: build
  title: ''
  type: Integrations
  url: https://autoagencia.io/integracoes
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://autoagencia.io/exclusao-dados
- group: other
  title: ''
  type: Subprocessors
  url: https://autoagencia.io/privacidade
created: '2026-12-24'
description: 'AutoAgencia (AutoAgency in English; a brand of UnboundSales Marketing & Sales Consulting) is a Brazilian SaaS platform, operating in Portuguese, English and Spanish, that gives small and mid-sized businesses and agencies teams of AI agents for marketing, customer service and sales: ad management on Google, Meta and TikTok, click-fraud protection, call and WhatsApp tracking, social publishing, CRM, invoicing (NFS-e/NF-e) and vertical business systems. It publishes a first-party HTTP API described by an OpenAPI 3.1 contract generated from its code, outbound webhooks for CRM and invoice events, a remote MCP server with OAuth sign-in for AI assistants, an n8n community node, and agent skills indexed at a well-known path.'
image: https://autoagencia.io/og-autoagencia.png
json_schemas:
- name: CrmEvent
  property_count: 15
  slug: autoagencia-io-crm-event
- name: Delivery
  property_count: 15
  slug: autoagencia-io-delivery
- name: FunnelPeriod
  property_count: 3
  slug: autoagencia-io-funnel-period
- name: InvoiceEvent
  property_count: 4
  slug: autoagencia-io-invoice-event
- name: Invoice
  property_count: 18
  slug: autoagencia-io-invoice
jsonld:
- class_count: 7
  name: Autoagencia Io Context
  property_count: 47
  slug: autoagencia-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at autoagencia.io requiring OAuth; 151 tools listed.
  name: AutoAgencia MCP
  slug: autoagencia-mcp
modified: '2026-12-24'
name: AutoAgencia
nav: Providers
network: true
overview: 'AutoAgencia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Ad reports API, Ad settings API, AI assistants API, and 14 more. Tagged areas include Company, Marketing Automation, AI Agents, CRM, and Advertising.


  The AutoAgencia catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  AutoAgencia''s developer surface includes changelog, authentication, documentation, API reference, engineering blog, pricing, support, and 32 more developer resources.'
plans:
- name: AutoAgencia Plans Pricing
  plan_count: 6
  slug: autoagencia-io-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: AutoAgencia Rate Limits
  slug: autoagencia-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: AutoAgencia API Rules
  rule_count: 75
  severity_counts:
    error: 69
    hint: 0
    info: 1
    warn: 5
  slug: autoagencia-io-rules
scopes:
- name: AutoAgencia Scopes
  scope_count: 27
  slug: autoagencia-io-scopes
  summary_line: 27 scopes
score:
  band: exemplar
  composite: 71.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.21
      facet: regulatory
      mean: 15.1
      score: 36.5
      weight: 0.15
    - against: peer mean
      contribution: 8.18
      facet: upsert
      mean: 7.06
      score: 88.9
      weight: 0.1
    base: 60.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.43
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 82.7
    developer_ergonomics: 58.1
    discoverability: 75.0
    operational_transparency: 40.5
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
    score: 36.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 88.9
security:
- kind: authentication
  name: AutoAgencia Authentication
  slug: autoagencia-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: AutoAgencia Domain Security
  slug: autoagencia-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: autoagencia-io
tags:
- Company
- Marketing Automation
- AI Agents
- CRM
- Advertising
- WhatsApp
- Invoicing
- Brazil
- MCP
- Software-as-a-Service
website: https://autoagencia.io/
---
