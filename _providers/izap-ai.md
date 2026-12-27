---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 50
  human_in_the_loop: 3
  name: iZap.ai Agentic Access
  operation_count: 77
  slug: izap-ai-agentic-access
  summary_line: 77 operations · 50 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.izap.ai
  baseurl_source: declared
  description: Personal access tokens for calling this API, plus introspection of the token presented on a request.
  name: iZap.ai API Tokens API
  slug: izap-ai-api-tokens-api
- baseURL: https://api.izap.ai
  baseurl_source: declared
  description: Reusable images belonging to the caller's business, referenced when composing messages.
  name: iZap.ai Business Library API
  slug: izap-ai-business-library-api
- baseURL: https://api.izap.ai
  baseurl_source: declared
  description: Create a business, read and update its profile, and manage its opening hours.
  name: iZap.ai Businesses API
  slug: izap-ai-businesses-api
- baseURL: https://api.izap.ai
  baseurl_source: declared
  description: Conversation lifecycle — list, create and delete chats, and control read, snooze, status and AI pause state.
  name: iZap.ai Chats API
  slug: izap-ai-chats-api
- baseURL: https://api.izap.ai
  baseurl_source: declared
  description: Create, import, list and update business contacts used by chats and template conversations.
  name: iZap.ai Contacts API
  slug: izap-ai-contacts-api
- baseURL: https://api.izap.ai
  baseurl_source: declared
  description: Product catalog menus a business publishes to its customers.
  name: iZap.ai Menus API
  slug: izap-ai-menus-api
- baseURL: https://api.izap.ai
  baseurl_source: declared
  description: Read a conversation's messages, send free-form or template replies, and upload attachments.
  name: iZap.ai Messages API
  slug: izap-ai-messages-api
- baseURL: https://api.izap.ai
  baseurl_source: declared
  description: Bulk template sends. A transmission is previewed into a draft, then confirmed or cancelled — confirming dispatches to real recipients.
  name: iZap.ai Transmissions API
  slug: izap-ai-transmissions-api
- baseURL: https://api.izap.ai
  baseurl_source: declared
  description: Register URLs that receive signed event deliveries when something happens in a business, rotate their signing secrets, and replay an individual delivery.
  name: iZap.ai Webhooks API
  slug: izap-ai-webhooks-api
- baseURL: https://api.izap.ai
  baseurl_source: declared
  description: 'Provision and inspect the WhatsApp Cloud API numbers attached to a business: registration, WABA details, per-number assistant binding and catalog sends.'
  name: iZap.ai Whatsapp Cloud API
  slug: izap-ai-whatsapp-cloud-api
- baseURL: https://api.izap.ai
  baseurl_source: declared
  description: 'Manage WhatsApp message templates: draft them locally, submit them to Meta for review and sync approval status back.'
  name: iZap.ai Whatsapp Templates API
  slug: izap-ai-whatsapp-templates-api
artifact_total: 23
asyncapis:
- description: ''
  name: Izap Ai Webhooks
  slug: izap-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/izap-ai/capabilities/izap-ai-capability-edges.yml
  title: iZap.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/izap-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/izap-ai/agentic-access/izap-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/izap-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/izap-ai/rules/izap-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/izap-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/izap-ai/json-ld/izap-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/izap-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/izap-ai/vocabulary/izap-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/izap-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/izap-ai/asyncapi/izap-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/izap-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/izap-ai/data-model/izap-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/izap-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/izap-ai/cli/izap-ai-cli.yml
  title: ''
  type: CLI
  url: cli/izap-ai-cli.yml
- group: auth
  href: https://artifacts.apis.io/izap-ai/authentication/izap-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/izap-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/izap-ai/errors/izap-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/izap-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/izap-ai/conformance/izap-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/izap-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/izap-ai/llms/izap-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/izap-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/izap-ai/a2a/izap-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/izap-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/izap-ai/well-known/izap-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/izap-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/izap-ai/hosts/izap-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/izap-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/izap-ai/vendors/izap-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/izap-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/izap-ai/packages/izap-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/izap-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/izap-ai/packages/izap-ai-packages.yml
  title: ''
  type: Packages
  url: packages/izap-ai-packages.yml
- group: start
  title: ''
  type: Login
  url: https://dash.izap.ai/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gogixweb
- group: start
  title: ''
  type: GettingStarted
  url: https://devs.izap.ai/en/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://devs.izap.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/izap-ai/security/izap-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/izap-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://izap.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.izap.ai/
- group: company
  title: ''
  type: Blog
  url: https://izap.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://izap.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://izap.ai/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://devs.izap.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://izap.ai/planos
- group: operate
  title: ''
  type: Support
  url: https://izap.ai/contato
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.izap.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.izap.ai/.well-known/skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://devs.izap.ai/mcp
  - status: null
    url: https://docs.izap.ai/mcp
  - status: 401
    url: https://izap.ai/mcp
  - status: 200
    url: https://izap.ai/
  reason: partner-login
  state: gated
created: '2026-11-12'
description: iZap.ai provides AI-powered WhatsApp automation for businesses, offering 24/7 customer service, appointment scheduling, and sales via the official WhatsApp API. The platform supports clinics, restaurants, real estate, e‑commerce and more, handling lead qualification, messaging, and booking automatically while complying with Brazil’s LGPD data protection law. Backed by Versari AI, iZap.ai integrates with ChatGPT and Claude, and offers a dashboard for managing contacts, plans, and analytics.
image: https://izap.ai/api/og/pt/home
json_schemas:
- name: CreateTransmissionPreviewIn
  property_count: 17
  slug: izap-ai-create-transmission-preview-in
- name: TransmissionPreviewOut
  property_count: 22
  slug: izap-ai-transmission-preview-out
- name: TransmissionStatusOut
  property_count: 19
  slug: izap-ai-transmission-status-out
- name: WhatsAppTemplateCreate
  property_count: 13
  slug: izap-ai-whats-app-template-create
- name: WhatsAppTemplateOut
  property_count: 22
  slug: izap-ai-whats-app-template-out
- name: WhatsAppTemplateUpdate
  property_count: 11
  slug: izap-ai-whats-app-template-update
jsonld:
- class_count: 117
  name: Izap Ai Context
  property_count: 271
  slug: izap-ai-context
layout: provider
modified: '2026-11-12'
name: iZap.ai
nav: Providers
network: true
overview: 'iZap.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including API Tokens API, Business Library API, Businesses API, and 8 more. Tagged areas include WhatsApp and Restaurant.


  The iZap.ai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  iZap.ai''s developer surface includes CLI, authentication, getting-started guide, API reference, documentation, engineering blog, pricing, and 26 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: iZap.ai API Rules
  rule_count: 69
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 8
  slug: izap-ai-rules
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.4
  coverage:
    artifact_dirs: 27
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 80.1
    developer_ergonomics: 78.4
    discoverability: 64.3
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/izap-ai/izap-ai-2026-12-08T221502.png
security:
- kind: authentication
  name: iZap.ai Authentication
  slug: izap-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: iZap.ai Domain Security
  slug: izap-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: izap-ai
tags:
- WhatsApp
- Restaurant
website: https://izap.ai/
---
