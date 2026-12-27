---
access_model:
  confidence: medium
  label: Paid plans, API on Enterprise
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Samu Agentic Access
  operation_count: 10
  slug: samu-agentic-access
  summary_line: 10 operations · 2 acting
api_count: 1
apis:
- description: Hosted, remote MCP server that connects Samu to Claude, ChatGPT and other AI agents, published as a Pro-plan feature. The endpoint answers MCP JSON-RPC over HTTP POST at https://api.samu.ai/mcp and is
  name: Samu MCP Server
  slug: samu-mcp-server
- baseURL: https://api.samu.ai
  baseurl_source: declared
  description: The Meetings API from Samu — 4 operation(s) for meetings.
  name: Samu Meetings API
  phrasing_intents:
  - id: postApiMeeting
    intent: Create a meeting from a call
    question: How do I create a meeting from a call I already had?
  - id: putApiMeetingById
    intent: Update a meeting
    question: Can I change the date or host of an existing meeting?
  - id: getApiMeetingById
    intent: Get a meeting
    question: What are the details of one meeting?
  - id: getApiMeetingByIdTranscription
    intent: Get a meeting's transcription
    question: Can I read the transcription of a meeting?
  - id: getApiMeetings
    intent: List meetings in a date range
    question: Which meetings happened between two dates?
  phrasing_ops: 5
  slug: samu-meetings-api
- baseURL: https://api.samu.ai
  baseurl_source: declared
  description: Conversaciones (threads/messages/interactions) de WhatsApp y otros providers
  name: Samu Threads API
  phrasing_intents:
  - id: getApiChatThreads
    intent: List chat threads
    question: Which chat threads have I been in?
  - id: getApiChatThreadsByThreadId
    intent: Get a chat thread
    question: What are the details of one chat thread?
  - id: getApiChatThreadsByThreadIdMessages
    intent: List messages in a thread
    question: What messages are in a chat thread?
  - id: getApiChatThreadsByThreadIdInteractions
    intent: List daily interactions of a thread
    question: What daily summaries and extractors exist for a thread?
  phrasing_ops: 4
  slug: samu-threads-api
- baseURL: https://api.samu.ai
  baseurl_source: declared
  description: The Usuarios API from Samu — 1 operation(s) for usuarios.
  name: Samu Usuarios API
  phrasing_intents:
  - id: getApiUsers
    intent: List users for my account
    question: Who are the users on my Samu account?
  phrasing_ops: 1
  slug: samu-usuarios-api
artifact_total: 18
collections:
- collection_type: open
  name: API Samu
  slug: open-samu
common:
- group: company
  title: ''
  type: Blog
  url: https://www.samu.ai/blog
- group: company
  title: ''
  type: Website
  url: https://samu.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://samu.ai/precios
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://samu.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://samu.ai/terminos-y-condiciones
- group: start
  title: ''
  type: Login
  url: https://dashboard.samu.ai
- group: start
  title: ''
  type: SignUp
  url: https://samu.ai/solicitar-una-demo
- group: company
  title: ''
  type: Blog
  url: https://primerareunion.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.samu.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.samu.ai/docs
- group: operate
  title: ''
  type: StatusPage
  url: https://status.samu.ai/
- group: auth
  title: ''
  type: Security
  url: https://samu.ai/politica-de-seguridad-y-manejo-de-informacion
- group: auth
  title: ''
  type: Compliance
  url: https://samu.ai/politica-de-seguridad-y-manejo-de-informacion
- group: agent
  href: https://artifacts.apis.io/samu/llms/samu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/samu-llms.txt
- group: agent
  href: https://artifacts.apis.io/samu/well-known/samu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/samu-well-known.yml
- group: auth
  href: https://artifacts.apis.io/samu/security/samu-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/samu-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/samu/authentication/samu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/samu-authentication.yml
- group: auth
  href: https://artifacts.apis.io/samu/scopes/samu-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/samu-scopes.yml
- group: design
  href: https://artifacts.apis.io/samu/conventions/samu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/samu-conventions.yml
- group: design
  href: https://artifacts.apis.io/samu/conformance/samu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/samu-conformance.yml
- group: design
  href: https://artifacts.apis.io/samu/errors/samu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/samu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/samu/lifecycle/samu-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/samu-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/samu/data-model/samu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/samu-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/samu/plans/samu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/samu-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/samu/rate-limits/samu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/samu-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/samu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/samu/agentic-access/samu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/samu-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/samu/overlays/samu-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/samu-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/samu/security/samu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/samu-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/samu/terms/samu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/samu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/samu/privacy/samu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/samu-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/samu/eligibility/samu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/samu-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/samu/data-license/samu-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/samu-data-license.yml
created: '2026-07-17'
description: Samu (samu.ai) is an AI-powered conversation-intelligence and sales-analytics platform built for sales managers and revenue leaders across Latin America. It automatically records and transcribes customer interactions across WhatsApp, phone calls, video calls, Microsoft Teams, and Google Meet, then analyzes them to surface actionable coaching insights. Features include an AI "Samu Score" that evaluates call quality against customizable criteria, custom data extractors (e.g. competitor mentions or company size), analysis using SPICED, BANT, and SANDLER sales frameworks, and auto-generated CRM notes, tasks, and meeting summaries. Samu integrates bidirectionally with HubSpot, Pipedrive, Salesforce, and other CRMs, and emphasizes high-accuracy Spanish-language transcription. Samu publishes a REST API (OpenAPI 3.0.0, "API Samu") at api.samu.ai covering users, meetings, transcriptions and WhatsApp/chat threads, authenticated with an account apiKey header, plus an OAuth-protected hosted
  MCP server at api.samu.ai/mcp that connects Samu to Claude, ChatGPT and other AI agents. API access is sold on the Enterprise plan and MCP on the Pro plan. Samu is backed by 500 Global.
finops:
- has_sources: true
  method: derived
  name: Samu Finops
  primary_unit: subscription
  service_category: ''
  slug: samu-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/samu.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.samu.ai over HTTP requiring OAuth.
  name: Samu MCP Server
  slug: samu
modified: '2026-10-06'
name: Samu
nav: Providers
network: true
overview: 'Samu publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Meetings API, Threads API, Usuarios API, and 1 more. Tagged areas include Company, Artificial Intelligence, Sales, Sales Intelligence, and Conversation Intelligence.


  The Samu catalog on APIs.io includes 1 Spectral governance ruleset.


  Samu''s developer surface includes engineering blog, pricing, signup flow, documentation, API reference, authentication, and 27 more developer resources.'
plans:
- name: Samu Plans Pricing
  plan_count: 3
  slug: samu-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Samu Rate Limits
  slug: samu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Samu API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: samu-rules
scopes:
- name: Samu Scopes
  scope_count: 1
  slug: samu-scopes
  summary_line: 1 scope · authorizationCode/refreshToken
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.99
      facet: regulatory
      mean: 15.1
      score: 41.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.16
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 31.8
    contract_quality: 50.2
    developer_ergonomics: 32.0
    discoverability: 75.0
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 53.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/samu/samu-2026-08-17T081719.png
security:
- kind: authentication
  name: Samu Authentication
  slug: samu-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Samu Domain Security
  slug: samu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Samu Vulnerability Disclosure
  slug: samu-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 3
skills:
- name: Export a date range of Samu meetings
  slug: samu-export-meetings
  url: https://artifacts.apis.io/samu/skills/samu-export-meetings.md
- name: Ingest an externally recorded call into Samu
  slug: samu-ingest-external-call
  url: https://artifacts.apis.io/samu/skills/samu-ingest-external-call.md
- name: Read Samu WhatsApp and chat conversation threads
  slug: samu-read-chat-threads
  url: https://artifacts.apis.io/samu/skills/samu-read-chat-threads.md
slug: samu
tags:
- Company
- Artificial Intelligence
- Sales
- Sales Intelligence
- Conversation Intelligence
- CRM
- Call Recording
- Analytics
- Latin America
- Transcription
- WhatsApp
- MCP
- Agent-Native
website: https://samu.ai
---
