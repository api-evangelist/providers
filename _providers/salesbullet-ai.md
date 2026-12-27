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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 1
  name: SalesBullet Agentic Access
  operation_count: 39
  slug: salesbullet-ai-agentic-access
  summary_line: 39 operations · 23 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: A remote Model Context Protocol server at https://salesbullet.ai/mcp that lets an AI assistant count, search and export leads, build lists, create and start email campaigns, answer replies in the Mast
  name: SalesBullet MCP Server
  slug: salesbullet-mcp
- description: 'A remote MCP server at https://verifier.salesbullet.ai/mcp, listed in the official MCP Registry as ai.salesbullet.verifier/email-verifier, exposing email verification tools (verify one address, start '
  name: SalesBullet Email Verifier MCP Server
  slug: email-verifier-mcp
- baseURL: https://verifier.salesbullet.ai/
  baseurl_source: declared
  description: The Bulk API from SalesBullet, for bulk.
  name: SalesBullet Bulk API
  slug: salesbullet-ai-bulk-api
- baseURL: https://salesbullet.ai/
  baseurl_source: declared
  description: The Campaigns API from SalesBullet, for campaigns.
  name: SalesBullet Campaigns API
  slug: salesbullet-ai-campaigns-api
- baseURL: https://salesbullet.ai/
  baseurl_source: declared
  description: The Contacts API from SalesBullet, for contacts.
  name: SalesBullet Contacts API
  slug: salesbullet-ai-contacts-api
- baseURL: https://salesbullet.ai/
  baseurl_source: declared
  description: The Do-not-contact list API from SalesBullet, for do-not-contact list.
  name: SalesBullet Do-not-contact list API
  slug: salesbullet-ai-do-not-contact-list-api
- baseURL: https://salesbullet.ai/
  baseurl_source: declared
  description: The Leads API from SalesBullet, for leads.
  name: SalesBullet Leads API
  slug: salesbullet-ai-leads-api
- baseURL: https://salesbullet.ai/
  baseurl_source: declared
  description: The LinkedIn posts API from SalesBullet, for linkedin posts.
  name: SalesBullet LinkedIn posts API
  slug: salesbullet-ai-linkedin-posts-api
- baseURL: https://salesbullet.ai/
  baseurl_source: declared
  description: The Lists API from SalesBullet, for lists.
  name: SalesBullet Lists API
  slug: salesbullet-ai-lists-api
- baseURL: https://verifier.salesbullet.ai/
  baseurl_source: declared
  description: The Verify API from SalesBullet, for verify.
  name: SalesBullet Verify API
  slug: salesbullet-ai-verify-api
- baseURL: https://salesbullet.ai/
  baseurl_source: declared
  description: The Webhook subscriptions API from SalesBullet, for webhook subscriptions.
  name: SalesBullet Webhook subscriptions API
  slug: salesbullet-ai-webhook-subscriptions-api
- baseURL: https://salesbullet.ai/
  baseurl_source: declared
  description: The Account API from SalesBullet, for account.
  name: SalesBullet Account API
  slug: salesbullet-ai-account-api
artifact_total: 33
asyncapis:
- description: ''
  name: Salesbullet Ai Webhooks
  slug: salesbullet-ai-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/salesbullet-ai/mcp/salesbullet-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/salesbullet-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/salesbullet-ai/agentic-access/salesbullet-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/salesbullet-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/salesbullet-ai/rate-limits/salesbullet-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/salesbullet-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/salesbullet-ai/plans/salesbullet-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/salesbullet-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/salesbullet-ai/rules/salesbullet-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/salesbullet-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/salesbullet-ai/json-ld/salesbullet-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/salesbullet-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/salesbullet-ai/vocabulary/salesbullet-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/salesbullet-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/salesbullet-ai/asyncapi/salesbullet-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/salesbullet-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/salesbullet-ai/data-model/salesbullet-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/salesbullet-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/salesbullet-ai/conventions/salesbullet-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/salesbullet-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/salesbullet-ai/lifecycle/salesbullet-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/salesbullet-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/salesbullet-ai/errors/salesbullet-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/salesbullet-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/salesbullet-ai/conformance/salesbullet-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/salesbullet-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/salesbullet-ai/overlays/salesbullet-ai-email-verifier-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/salesbullet-ai-email-verifier-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/salesbullet-ai/llms/salesbullet-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/salesbullet-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/salesbullet-ai/mcp/salesbullet-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/salesbullet-ai-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/salesbullet-ai/hosts/salesbullet-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/salesbullet-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/salesbullet-ai/integrations/salesbullet-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/salesbullet-ai-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/salesbullet-ai/authentication/salesbullet-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/salesbullet-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/salesbullet-ai/security/salesbullet-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salesbullet-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://salesbullet.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://salesbullet.ai/Help/account/api-and-mcp
- group: docs
  title: ''
  type: APIReference
  url: https://salesbullet.ai/api/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://salesbullet.ai/Help/getting-started
- group: operate
  title: ''
  type: Support
  url: https://salesbullet.ai/Help
- group: commercial
  title: ''
  type: Pricing
  url: https://salesbullet.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://salesbullet.ai/Account/Register
- group: start
  title: ''
  type: Login
  url: https://salesbullet.ai/Account/Login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://salesbullet.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://salesbullet.ai/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://salesbullet.ai/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://salesbullet.ai/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://salesbullet.ai/dpa
created: '2026-12-24'
description: SalesBullet (SalesBullet.ai, operated by HiperSoft Radenko Zec S.P., Banja Luka, Bosnia and Herzegovina) is a B2B sales platform combining a lead database of B2B contacts with verified emails, an email and LinkedIn campaign sender, a MasterInbox with AI reply labels, AI avatar videos and CRM sync. It publishes a REST API (OpenAPI 3.1), signed webhooks and a remote MCP server keyed by an X-API-Key header, and runs a separate SalesBullet Email Verifier product at verifier.salesbullet.ai with its own email verification API, webhooks and MCP server.
image: https://salesbullet.ai/img/presenters/rachel-social.jpg
json_schemas:
- name: AccountDto
  property_count: 7
  slug: salesbullet-ai-account-dto
- name: AccountResponse
  property_count: 9
  slug: salesbullet-ai-account-response
- name: BulkAccepted
  property_count: 3
  slug: salesbullet-ai-bulk-accepted
- name: BulkInfo
  property_count: 16
  slug: salesbullet-ai-bulk-info
- name: BulkPage
  property_count: 6
  slug: salesbullet-ai-bulk-page
- name: BulkRequest
  property_count: 4
  slug: salesbullet-ai-bulk-request
- name: CampaignStatsDto
  property_count: 11
  slug: salesbullet-ai-campaign-stats-dto
- name: ExportInfo
  property_count: 11
  slug: salesbullet-ai-export-info
- name: LeadsCount
  property_count: 5
  slug: salesbullet-ai-leads-count
- name: LinkedInPostDto
  property_count: 9
  slug: salesbullet-ai-linked-in-post-dto
- name: LinkedInPostRequest
  property_count: 6
  slug: salesbullet-ai-linked-in-post-request
- name: VerifyResult
  property_count: 15
  slug: salesbullet-ai-verify-result
jsonld:
- class_count: 55
  name: Salesbullet Ai Context
  property_count: 158
  slug: salesbullet-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at salesbullet.ai over streamable HTTP requiring an API key.
  name: SalesBullet MCP Server
  slug: ai-salesbullet-salesbullet
modified: '2026-12-24'
name: SalesBullet
nav: Providers
network: true
overview: 'SalesBullet publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Bulk API, Campaigns API, Contacts API, and 9 more. Tagged areas include Company, Sales, Lead Generation, Email Verification, and Email Outreach.


  The SalesBullet catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SalesBullet''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, signup flow, and 26 more developer resources.'
plans:
- name: SalesBullet Plans Pricing
  plan_count: 2
  slug: salesbullet-ai-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 5
  name: SalesBullet Rate Limits
  slug: salesbullet-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: SalesBullet API Rules
  rule_count: 45
  severity_counts:
    error: 36
    hint: 0
    info: 3
    warn: 6
  slug: salesbullet-ai-rules
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.19
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 73.7
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 35.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 80.0
      total: 10
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SalesBullet Authentication
  slug: salesbullet-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SalesBullet Domain Security
  slug: salesbullet-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: salesbullet-ai
tags:
- Company
- Sales
- Lead Generation
- Email Verification
- Email Outreach
- B2B Data
- MCP
- Webhook
website: https://salesbullet.ai/
---
