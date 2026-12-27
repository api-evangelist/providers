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
    agent_skills: false
    agentic_access: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: API for CMD+K platform
  name: CMD+K API
  slug: cmd-k-api
- description: The Cmdk API from CMD+K — 1 operation(s) for cmdk.
  name: CMD+K Cmdk API
  phrasing_intents:
  - id: post_cmdk_verify_user
    intent: Verify a user's login attempt
    question: How does my server verify a user's CmdK login attempt?
  phrasing_ops: 1
  slug: commandplusk-cmdk-api
- description: The Models API from CMD+K — 1 operation(s) for models.
  name: CMD+K Models API
  phrasing_intents:
  - id: get_v1_models
    intent: List available AI models
    question: Which AI models can I run inference on?
  phrasing_ops: 1
  slug: commandplusk-models-api
- description: The Public API from CMD+K — 3 operation(s) for public.
  name: CMD+K Public API
  phrasing_intents:
  - id: post_api_public_partner_widget_widgetid
    intent: Get a partner widget
    question: How do I fetch a partner's widget by its ID?
  - id: post_api_public_v1_chat_completions
    intent: Send a chat completion request
    question: Can I send a chat request with my own messages and get a streamed reply?
  - id: post_api_public_widget_verify
    intent: Verify a widget embed key
    question: How do I check that a widget embed key is valid?
  phrasing_ops: 3
  slug: commandplusk-public-api
artifact_total: 18
common:
- group: docs
  title: ''
  type: APIReference
  url: https://commandplusk.com/docs/reference/security
- group: commercial
  href: https://artifacts.apis.io/commandplusk/plans/commandplusk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/commandplusk-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/commandplusk/rules/commandplusk-rules.yml
  title: ''
  type: Spectral
  url: rules/commandplusk-rules.yml
- group: design
  href: https://artifacts.apis.io/commandplusk/json-ld/commandplusk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/commandplusk-context.jsonld
- group: design
  href: https://artifacts.apis.io/commandplusk/vocabulary/commandplusk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/commandplusk-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/commandplusk/data-model/commandplusk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/commandplusk-data-model.yml
- group: operate
  href: https://artifacts.apis.io/commandplusk/changelog/commandplusk-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/commandplusk-changelog.yml
- group: auth
  href: https://artifacts.apis.io/commandplusk/authentication/commandplusk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/commandplusk-authentication.yml
- group: design
  href: https://artifacts.apis.io/commandplusk/conformance/commandplusk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/commandplusk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/commandplusk/llms/commandplusk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/commandplusk-llms.txt
- group: agent
  href: https://artifacts.apis.io/commandplusk/mcp/commandplusk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/commandplusk-mcp.yml
- group: agent
  href: https://artifacts.apis.io/commandplusk/well-known/commandplusk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/commandplusk-well-known.yml
- group: other
  href: https://artifacts.apis.io/commandplusk/hosts/commandplusk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/commandplusk-hosts.yml
- group: other
  href: https://artifacts.apis.io/commandplusk/vendors/commandplusk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/commandplusk-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://commandplusk.com/trust
- group: operate
  title: ''
  type: ChangeLog
  url: https://commandplusk.com/changelog
- group: auth
  href: https://artifacts.apis.io/commandplusk/security/commandplusk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commandplusk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://commandplusk.com/
- group: docs
  title: ''
  type: Documentation
  url: https://commandplusk.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://commandplusk.com/docs/get-started/quickstart
- group: operate
  title: ''
  type: Support
  url: https://commandplusk.com/status
- group: company
  title: ''
  type: Blog
  url: https://commandplusk.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://commandplusk.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://commandplusk.com/auth?mode=signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://commandplusk.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://commandplusk.com/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/organization/commandplusk
- group: commercial
  href: https://artifacts.apis.io/commandplusk/terms/commandplusk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/commandplusk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/commandplusk/privacy/commandplusk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/commandplusk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/commandplusk/eligibility/commandplusk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/commandplusk-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/commandplusk/ai-preferences/commandplusk-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/commandplusk-ai-preferences.yml
coverage:
  checked: '2026-10-16'
  detail: No OpenAPI or other machine‑readable contract found on api.commandplusk.com despite probing common spec endpoints.
  evidence:
  - status: 0
    url: https://api.commandplusk.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-16'
description: CMD+K provides an in‑product AI assistant platform that lets software products embed a conversational agent capable of answering user queries from documentation with citations and performing actions on behalf of the user via hosted MCP (Model‑Control‑Plane) servers. It supports OpenAPI and GraphQL specifications, offers OAuth 2.1 authentication, integrates with tools like GitHub, Slack, and Stripe, and includes features such as whitelabeling, usage attribution, and metered billing. Pricing starts at $29 per month with prepaid credits, and a free trial is available.
finops:
- has_sources: true
  method: derived
  name: CMD+K Finops
  primary_unit: subscription
  service_category: ''
  slug: commandplusk-finops
  template: false
image: https://commandplusk.com/og-image.png
json_schemas:
- name: PostApiPublicPartnerWidgetWidgetidRequest
  property_count: 2
  slug: commandplusk-post-api-public-partner-widget-widgetid-request
- name: PostApiPublicV1ChatCompletionsRequest
  property_count: 3
  slug: commandplusk-post-api-public-v1-chat-completions-request
- name: PostApiPublicWidgetVerifyRequest
  property_count: 2
  slug: commandplusk-post-api-public-widget-verify-request
- name: PostApiPublicWidgetVerifyResponse
  property_count: 2
  slug: commandplusk-post-api-public-widget-verify-response
- name: PostCmdkVerifyUserRequest
  property_count: 7
  slug: commandplusk-post-cmdk-verify-user-request
- name: PostCmdkVerifyUserResponse
  property_count: 7
  slug: commandplusk-post-cmdk-verify-user-response
jsonld:
- class_count: 6
  name: Commandplusk Context
  property_count: 20
  slug: commandplusk-context
layout: provider
mcp_servers:
- description: Remote MCP server at commandplusk.com requiring OAuth.
  name: CMD+K MCP Server
  slug: commandplusk-mcp-yml
modified: '2026-10-16'
name: CMD+K
nav: Providers
network: true
overview: 'CMD+K is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Cmdk API, Models API, Public API, and 1 more. Tagged areas include Artificial Intelligence, Assistant, Platform, Software-as-a-Service, and Developers.


  The CMD+K catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CMD+K''s developer surface includes API reference, changelog, authentication, documentation, getting-started guide, support, engineering blog, and 24 more developer resources.'
plans:
- name: CMD+K Plans Pricing
  plan_count: 3
  slug: commandplusk-plans-pricing
- name: CMD+K Price Estimates
  plan_count: 0
  slug: commandplusk-price-estimates
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: CMD+K API Rules
  rule_count: 11
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 0
  slug: commandplusk-rules
score:
  band: developing
  composite: 48.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.48
  coverage:
    artifact_dirs: 28
    catalog_earned: 75.0
    catalog_earned_first_party: 12.0
    catalog_gap: 40.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 33.3
    contract_quality: 28.5
    developer_ergonomics: 48.8
    discoverability: 81.7
    operational_transparency: 14.3
  previous_composite: 48.5
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/commandplusk/commandplusk-2026-11-03T124923.png
security:
- kind: authentication
  name: CMD+K Authentication
  slug: commandplusk-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: CMD+K Domain Security
  slug: commandplusk-domain-security
  summary_line: TLSv1.3 · DMARC
slug: commandplusk
tags:
- Artificial Intelligence
- Assistant
- Platform
- Software-as-a-Service
- Developers
website: https://commandplusk.com/
---
