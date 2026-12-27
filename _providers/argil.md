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
  band: agent-native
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
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Argil Agentic Access
  operation_count: 20
  slug: argil-agentic-access
  summary_line: 20 operations · 11 acting
api_count: 2
apis:
- baseURL: https://api.argil.ai/v1
  baseurl_source: declared
  description: Upload and manage B-roll and media assets.
  name: Argil Assets API
  slug: argil-assets-api
- baseURL: https://api.argil.ai/v1
  baseurl_source: declared
  description: Create and list avatars and digital twins.
  name: Argil Avatars API
  slug: argil-avatars-api
- baseURL: https://api.argil.ai/v1
  baseurl_source: declared
  description: Create, render, and manage avatar videos.
  name: Argil Videos API
  slug: argil-videos-api
- baseURL: https://api.argil.ai/v1
  baseurl_source: declared
  description: Clone, list, and sync voices.
  name: Argil Voices API
  slug: argil-voices-api
- baseURL: https://api.argil.ai/v1
  baseurl_source: declared
  description: Register and manage render-event webhooks.
  name: Argil Webhooks API
  slug: argil-webhooks-api
- baseURL: https://api.argil.ai/v2
  baseurl_source: declared
  description: Credits, and the plans you can buy.
  name: Argil Account API
  slug: argil-account-api
- baseURL: https://api.argil.ai/v2
  baseurl_source: declared
  description: Ready-made workflows of the agent, started as sessions.
  name: Argil Apps API
  slug: argil-apps-api
- baseURL: https://api.argil.ai/v2
  baseurl_source: declared
  description: 'The conversations with the agent: where each stands, its messages, its results.'
  name: Argil Conversations API
  slug: argil-conversations-api
- baseURL: https://api.argil.ai/v2
  baseurl_source: declared
  description: Characters, styles, locations, props and lore.
  name: Argil Elements API
  slug: argil-elements-api
- baseURL: https://api.argil.ai/v2
  baseurl_source: declared
  description: One model run producing videos, images or audio.
  name: Argil Generations API
  slug: argil-generations-api
- baseURL: https://api.argil.ai/v2
  baseurl_source: declared
  description: What you can generate, with which inputs, at which price.
  name: Argil Models API
  slug: argil-models-api
- baseURL: https://api.argil.ai/v2
  baseurl_source: declared
  description: 'Talk to Argil’s agent, which plans and makes videos, in the OpenAI Responses format: start a conversation, reply, answer its questions. Chat Completions too, as text.'
  name: Argil Responses API
  slug: argil-responses-api
- baseURL: https://api.argil.ai/v2
  baseurl_source: declared
  description: Where your workspace’s events are pushed.
  name: Argil Webhook endpoints API
  slug: argil-webhook-endpoints-api
- baseURL: https://api.argil.ai/v2
  baseurl_source: declared
  description: Events pushed to your endpoints.
  name: Argil Webhook events API
  slug: argil-webhook-events-api
artifact_total: 63
asyncapis:
- description: ''
  name: Argil Webhooks
  slug: argil-webhooks
collections:
- collection_type: open
  name: Argil Assets API
  slug: open-argil-assets-api
- collection_type: open
  name: Argil Assets Avatars API
  slug: open-argil-avatars-api
- collection_type: open
  name: Argil Assets Videos API
  slug: open-argil-videos-api
- collection_type: open
  name: Argil Assets Voices API
  slug: open-argil-voices-api
- collection_type: open
  name: Argil Assets Webhooks API
  slug: open-argil-webhooks-api
- collection_type: open
  name: Argil API
  slug: open-argil
common:
- group: design
  href: https://artifacts.apis.io/argil/rules/argil-rules.yml
  title: ''
  type: Spectral
  url: rules/argil-rules.yml
- group: design
  href: https://artifacts.apis.io/argil/json-ld/argil-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/argil-context.jsonld
- group: design
  href: https://artifacts.apis.io/argil/vocabulary/argil-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/argil-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/argil/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/argil/asyncapi/argil-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/argil-webhooks.yml
- group: design
  href: https://artifacts.apis.io/argil/data-model/argil-data-model.yml
  title: ''
  type: DataModel
  url: data-model/argil-data-model.yml
- group: design
  href: https://artifacts.apis.io/argil/conventions/argil-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/argil-conventions.yml
- group: design
  href: https://artifacts.apis.io/argil/conventions/argil-conventions.yml
  title: ''
  type: Conventions
  url: conventions/argil-conventions.yml
- group: design
  href: https://artifacts.apis.io/argil/errors/argil-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/argil-problem-types.yml
- group: design
  href: https://artifacts.apis.io/argil/conformance/argil-conformance.yml
  title: ''
  type: Conformance
  url: conformance/argil-conformance.yml
- group: agent
  href: https://artifacts.apis.io/argil/llms/argil-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/argil-llms.txt
- group: other
  href: https://artifacts.apis.io/argil/a2a/argil-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/argil-a2a.yml
- group: agent
  href: https://artifacts.apis.io/argil/well-known/argil-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/argil-well-known.yml
- group: other
  href: https://artifacts.apis.io/argil/hosts/argil-hosts.yml
  title: ''
  type: Hosts
  url: hosts/argil-hosts.yml
- group: build
  href: https://artifacts.apis.io/argil/integrations/argil-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/argil-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/argil/vendors/argil-vendors.yml
  title: ''
  type: Vendors
  url: vendors/argil-vendors.yml
- group: build
  href: https://artifacts.apis.io/argil/packages/argil-packages.yml
  title: ''
  type: SDKs
  url: packages/argil-packages.yml
- group: build
  href: https://artifacts.apis.io/argil/packages/argil-packages.yml
  title: ''
  type: Packages
  url: packages/argil-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.argil.ai/terms
- group: start
  title: ''
  type: Sandbox
  url: https://www.argil.ai/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.argil.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.argil.ai/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/argildotai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.argil.ai/pages/get-started/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.prd.argil.ai\\\
- group: docs
  title: ''
  type: APIReference
  url: https://docs.argil.ai/llms.txt
- group: other
  href: https://artifacts.apis.io/argil/capabilities/argil-capability-edges.yml
  title: Argil Business Capability Map
  type: CapabilityMap
  url: capabilities/argil-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/argil/agentic-access/argil-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/argil-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/argil/security/argil-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/argil-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/argil/authentication/argil-authentication.yml
  title: ''
  type: Authentication
  url: authentication/argil-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.argil.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.argil.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.argil.ai
- group: commercial
  href: https://artifacts.apis.io/argil/plans/argil-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/argil-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/argil/rate-limits/argil-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/argil-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/argil/finops/argil-finops.yml
  title: ''
  type: FinOps
  url: finops/argil-finops.yml
created: '2026-07-01'
description: Argil (Argil AI) is an AI‑powered avatar video generation platform that enables creators to transform scripts into fully rendered, subtitled avatar videos. The API programmatically creates talking‑avatar videos from text or audio, clones custom avatars and voices, manages B‑roll assets, and streams render‑event webhooks, providing a seamless end‑to‑end media production workflow for content creators and brands.
finops:
- has_sources: true
  method: generated
  name: Argil Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: argil-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/argil.png
json_schemas:
- name: App
  property_count: 9
  slug: argil-app
- name: Asset
  property_count: 5
  slug: argil-asset
- name: Avatar
  property_count: 5
  slug: argil-avatar
- name: Balance
  property_count: 4
  slug: argil-balance
- name: ChatCompletionCreateParams
  property_count: 6
  slug: argil-chat-completion-create-params
- name: CheckoutCreateParams
  property_count: 1
  slug: argil-checkout-create-params
- name: Checkout
  property_count: 4
  slug: argil-checkout
- name: Conversation
  property_count: 5
  slug: argil-conversation
- name: CreateAvatarRequest
  property_count: 3
  slug: argil-create-avatar-request
- name: CreateVideoRequest
  property_count: 7
  slug: argil-create-video-request
- name: CreateVoiceRequest
  property_count: 2
  slug: argil-create-voice-request
- name: CreateWebhookRequest
  property_count: 2
  slug: argil-create-webhook-request
- name: DeletedObject
  property_count: 3
  slug: argil-deleted-object
- name: ElementList
  property_count: 3
  slug: argil-element-list
- name: Element
  property_count: 9
  slug: argil-element
- name: Generation
  property_count: 16
  slug: argil-generation
- name: ModelList
  property_count: 3
  slug: argil-model-list
- name: ModelMode
  property_count: 7
  slug: argil-model-mode
- name: Model
  property_count: 11
  slug: argil-model
- name: PlanList
  property_count: 2
  slug: argil-plan-list
- name: ResponseCreateParams
  property_count: 9
  slug: argil-response-create-params
- name: Response
  property_count: 33
  slug: argil-response
- name: Video
  property_count: 12
  slug: argil-video
- name: Voice
  property_count: 5
  slug: argil-voice
- name: WebhookEndpointCreateParams
  property_count: 4
  slug: argil-webhook-endpoint-create-params
- name: WebhookEndpointList
  property_count: 3
  slug: argil-webhook-endpoint-list
- name: WebhookEndpoint
  property_count: 9
  slug: argil-webhook-endpoint
- name: WebhookEndpointUpdateParams
  property_count: 5
  slug: argil-webhook-endpoint-update-params
- name: WebhookEndpointWithSecret
  property_count: 10
  slug: argil-webhook-endpoint-with-secret
- name: Webhook
  property_count: 4
  slug: argil-webhook
jsonld:
- class_count: 73
  name: Argil Context
  property_count: 170
  slug: argil-context
layout: provider
modified: '2026-07-01'
name: Argil
nav: Providers
network: true
overview: 'Argil publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Assets API, Avatars API, Videos API, and 11 more. Tagged areas include Artificial Intelligence, Video Generation, Avatars, Voice Cloning, and Content Automation.


  The Argil catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Argil''s developer surface includes sandbox, pricing, getting-started guide, API reference, authentication, engineering blog, documentation, and 29 more developer resources.'
plans:
- name: Argil Plans Pricing
  plan_count: 4
  slug: argil-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: Argil Rate Limits
  slug: argil-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Argil API Rules
  rule_count: 69
  severity_counts:
    error: 51
    hint: 0
    info: 5
    warn: 13
  slug: argil-rules
score:
  band: developing
  composite: 51.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 17.9
      score: 16.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.74
  coverage:
    artifact_dirs: 34
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 80.8
    developer_ergonomics: 68.0
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 51.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 57.1
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 16.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/argil/argil-2026-07-25T201139.png
security:
- kind: authentication
  name: Argil Authentication
  slug: argil-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Argil Domain Security
  slug: argil-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: argil-account-purchase-plan
  slug: argil-account-purchase-plan
  url: https://artifacts.apis.io/argil/skills/argil-account-purchase-plan.md
- name: argil-create-and-retrieve-generation
  slug: argil-create-and-retrieve-generation
  url: https://artifacts.apis.io/argil/skills/argil-create-and-retrieve-generation.md
- name: argil-list-conversation-details
  slug: argil-list-conversation-details
  url: https://artifacts.apis.io/argil/skills/argil-list-conversation-details.md
- name: argil-manage-webhooks
  slug: argil-manage-webhooks
  url: https://artifacts.apis.io/argil/skills/argil-manage-webhooks.md
slug: argil
tags:
- Artificial Intelligence
- Video Generation
- Avatars
- Voice Cloning
- Content Automation
website: https://www.argil.ai/
---
