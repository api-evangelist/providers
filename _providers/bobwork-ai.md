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
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: BobWork Agentic Access
  operation_count: 31
  slug: bobwork-ai-agentic-access
  summary_line: 31 operations · 13 acting
api_count: 2
apis:
- baseURL: https://chat.bobwork.ai/api/sendra/v1
  baseurl_source: declared
  description: The Account API from BobWork, for account.
  name: BobWork Account API
  slug: bobwork-ai-account-api
- baseURL: https://chat.bobwork.ai/api/sendra/v1
  baseurl_source: declared
  description: The API information API from BobWork, for api information.
  name: BobWork API information API
  slug: bobwork-ai-api-information-api
- baseURL: https://chat.bobwork.ai/api/sendra/v1
  baseurl_source: declared
  description: The Brands API from BobWork, for brands.
  name: BobWork Brands API
  slug: bobwork-ai-brands-api
- baseURL: https://chat.bobwork.ai/api/sendra/v1
  baseurl_source: declared
  description: The Channels API from BobWork, for channels.
  name: BobWork Channels API
  slug: bobwork-ai-channels-api
- baseURL: https://chat.bobwork.ai/api/sendra/v1
  baseurl_source: declared
  description: The Contacts API from BobWork, for contacts.
  name: BobWork Contacts API
  slug: bobwork-ai-contacts-api
- baseURL: https://chat.bobwork.ai/api/sendra/v1
  baseurl_source: declared
  description: The Content API from BobWork, for content.
  name: BobWork Content API
  slug: bobwork-ai-content-api
- baseURL: https://chat.bobwork.ai/api/sendra/v1
  baseurl_source: declared
  description: The Me API from BobWork, for me.
  name: BobWork Me API
  slug: bobwork-ai-me-api
- baseURL: https://chat.bobwork.ai/api/sendra/v1
  baseurl_source: declared
  description: The Messages API from BobWork, for messages.
  name: BobWork Messages API
  slug: bobwork-ai-messages-api
- baseURL: https://chat.bobwork.ai/api/sendra/v1
  baseurl_source: declared
  description: The Numbers API from BobWork, for numbers.
  name: BobWork Numbers API
  slug: bobwork-ai-numbers-api
- baseURL: https://chat.bobwork.ai/api/sendra/v1
  baseurl_source: declared
  description: The Reels API from BobWork, for reels.
  name: BobWork Reels API
  slug: bobwork-ai-reels-api
- baseURL: https://chat.bobwork.ai/api/sendra/v1
  baseurl_source: declared
  description: The Sandbox tools API from BobWork, for sandbox tools.
  name: BobWork Sandbox tools API
  slug: bobwork-ai-sandbox-tools-api
- baseURL: https://chat.bobwork.ai/api/sendra/v1
  baseurl_source: declared
  description: The Schedule API from BobWork, for schedule.
  name: BobWork Schedule API
  slug: bobwork-ai-schedule-api
- baseURL: https://chat.bobwork.ai/api/sendra/v1
  baseurl_source: declared
  description: The Templates API from BobWork, for templates.
  name: BobWork Templates API
  slug: bobwork-ai-templates-api
- baseURL: https://chat.bobwork.ai/api/sendra/v1
  baseurl_source: declared
  description: The Uploads API from BobWork, for uploads.
  name: BobWork Uploads API
  slug: bobwork-ai-uploads-api
- baseURL: https://chat.bobwork.ai/api/sendra/v1
  baseurl_source: declared
  description: The Webhook settings API from BobWork, for webhook settings.
  name: BobWork Webhook settings API
  slug: bobwork-ai-webhook-settings-api
artifact_total: 37
asyncapis:
- description: ''
  name: Bobwork Ai Webhooks
  slug: bobwork-ai-webhooks
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://chat.bobwork.ai/api/sendra/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://studio.bobwork.ai/api/mcp
- group: agent
  href: https://artifacts.apis.io/bobwork-ai/agentic-access/bobwork-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bobwork-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/bobwork-ai/rate-limits/bobwork-ai-studio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bobwork-ai-studio-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/bobwork-ai/rate-limits/bobwork-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bobwork-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bobwork-ai/plans/bobwork-ai-studio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bobwork-ai-studio-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/bobwork-ai/plans/bobwork-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bobwork-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bobwork-ai/rules/bobwork-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/bobwork-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/bobwork-ai/json-ld/bobwork-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bobwork-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/bobwork-ai/vocabulary/bobwork-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bobwork-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bobwork-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bobwork-ai/asyncapi/bobwork-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bobwork-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/bobwork-ai/data-model/bobwork-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bobwork-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/bobwork-ai/conventions/bobwork-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bobwork-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/bobwork-ai/conventions/bobwork-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bobwork-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/bobwork-ai/sandbox/bobwork-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bobwork-ai-sandbox.yml
- group: design
  href: https://artifacts.apis.io/bobwork-ai/lifecycle/bobwork-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bobwork-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bobwork-ai/errors/bobwork-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/bobwork-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/bobwork-ai/errors/bobwork-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bobwork-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bobwork-ai/conformance/bobwork-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bobwork-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bobwork-ai/llms/bobwork-ai-studio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bobwork-ai-studio-llms.txt
- group: agent
  href: https://artifacts.apis.io/bobwork-ai/llms/bobwork-ai-sendra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bobwork-ai-sendra-llms.txt
- group: agent
  href: https://artifacts.apis.io/bobwork-ai/llms/bobwork-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bobwork-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/bobwork-ai/mcp/bobwork-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/bobwork-ai-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/bobwork-ai/hosts/bobwork-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bobwork-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/bobwork-ai/integrations/bobwork-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/bobwork-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bobwork-ai/vendors/bobwork-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/bobwork-ai-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://bobwork.ai/sendra/docs
- group: auth
  href: https://artifacts.apis.io/bobwork-ai/authentication/bobwork-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bobwork-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bobwork-ai/security/bobwork-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bobwork-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bobwork.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.bobwork.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://bobwork.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://bobwork.ai/help/quick-start
- group: operate
  title: ''
  type: Support
  url: https://bobwork.ai/help
- group: company
  title: ''
  type: Blog
  url: https://bobwork.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://bobwork.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.bobwork.ai/signup
- group: start
  title: ''
  type: Login
  url: https://app.bobwork.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bobwork.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bobwork.ai/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://bobwork.ai/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://bobwork.ai/privacy
created: '2026-12-24'
description: 'BobWork (operated by BobOffice, LLC) builds AI agents that answer customer messages on WhatsApp, Instagram, Messenger and web chat, and ships two developer surfaces: Sendra, a self-serve WhatsApp API for official WhatsApp Business numbers on Meta''s WhatsApp Cloud API with signed webhooks, a sandbox and a remote MCP server; and Studio by BobWork, a REST API and MCP server for reviewing, approving and scheduling AI-generated social content.'
image: https://bobwork.ai/og-image.png
json_schemas:
- name: BrandChannels
  property_count: 3
  slug: bobwork-ai-brand-channels
- name: BrandDetail
  property_count: 7
  slug: bobwork-ai-brand-detail
- name: Content
  property_count: 15
  slug: bobwork-ai-content
- name: PlatformResult
  property_count: 5
  slug: bobwork-ai-platform-result
- name: Slot
  property_count: 11
  slug: bobwork-ai-slot
- name: Workspace
  property_count: 5
  slug: bobwork-ai-workspace
jsonld:
- class_count: 7
  name: Bobwork Ai Context
  property_count: 35
  slug: bobwork-ai-context
layout: provider
mcp_servers:
- description: ''
  name: BobWork MCP Server
  slug: mcp
- description: ''
  name: BobWork MCP Server
  slug: mcp-2
modified: '2026-12-24'
name: BobWork
nav: Providers
network: true
overview: 'BobWork publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Account API, API information API, Brands API, and 12 more. Tagged areas include Company, WhatsApp, Messaging, Conversational AI, and AI Agents.


  The BobWork catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  BobWork''s developer surface includes sandbox, API reference, authentication, documentation, getting-started guide, support, engineering blog, and 36 more developer resources.'
plans:
- name: BobWork Plans Pricing
  plan_count: 4
  slug: bobwork-ai-plans-pricing
- name: BobWork Studio Plans Pricing
  plan_count: 4
  slug: bobwork-ai-studio-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 3
  name: BobWork Rate Limits
  slug: bobwork-ai-rate-limits
- limit_count: 1
  name: BobWork Studio Rate Limits
  slug: bobwork-ai-studio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: BobWork API Rules
  rule_count: 47
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 5
  slug: bobwork-ai-rules
score:
  band: strong
  composite: 59.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.4
      facet: regulatory
      mean: 17.9
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.64
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 75.7
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 35.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 53.3
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: BobWork Authentication
  slug: bobwork-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: BobWork Domain Security
  slug: bobwork-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: receive-whatsapp-webhooks
  slug: bobwork-ai-receive-whatsapp-webhooks
  url: https://artifacts.apis.io/bobwork-ai/skills/bobwork-ai-receive-whatsapp-webhooks.md
- name: review-and-schedule-content
  slug: bobwork-ai-review-and-schedule-content
  url: https://artifacts.apis.io/bobwork-ai/skills/bobwork-ai-review-and-schedule-content.md
- name: send-whatsapp-message
  slug: bobwork-ai-send-whatsapp-message
  url: https://artifacts.apis.io/bobwork-ai/skills/bobwork-ai-send-whatsapp-message.md
- name: test-whatsapp-in-sandbox
  slug: bobwork-ai-test-in-sandbox
  url: https://artifacts.apis.io/bobwork-ai/skills/bobwork-ai-test-in-sandbox.md
slug: bobwork-ai
tags:
- Company
- WhatsApp
- Messaging
- Conversational AI
- AI Agents
- MCP
- Webhook
- Social Media
- Content Generation
website: https://bobwork.ai/
---
