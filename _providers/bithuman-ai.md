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
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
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
  score: 48.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 2
  name: bithuman-ai Agentic Access
  operation_count: 52
  slug: bithuman-ai-agentic-access
  summary_line: 52 operations · 27 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.bithuman.ai
  baseurl_source: declared
  description: Identity, plan, credits, and pricing.
  name: bithuman-ai Account API
  phrasing_intents:
  - id: getMe
    intent: Get my account identity and credit balance
    question: How many credits do I have left on my account?
  - id: getPricing
    intent: Get credit pricing for billable operations
    question: How much does a billable operation cost in credits?
  phrasing_ops: 2
  slug: bithuman-ai-account-api
- baseURL: https://api.bithuman.ai
  baseurl_source: declared
  description: Control live avatar sessions — make them speak or inject knowledge.
  name: bithuman-ai Agent Context API
  phrasing_intents:
  - id: agentSpeak
    intent: Make an agent avatar speak
    question: How do I get an avatar to speak a message in a room?
  - id: listAgentSessions
    intent: List an agent's live sessions
    question: Which live rooms does an agent currently have open?
  - id: addContext
    intent: Add background context to an agent
    question: How do I give an agent background knowledge it uses in replies?
  phrasing_ops: 3
  slug: bithuman-ai-agent-context-api
- baseURL: https://api.bithuman.ai
  baseurl_source: declared
  description: Create new avatar agents from prompts, portraits, and voice samples.
  name: bithuman-ai Agent Generation API
  phrasing_intents:
  - id: generateAgent
    intent: Create an avatar agent from a prompt
    question: How do I generate a talking avatar agent from a text prompt?
  - id: getAgentStatus
    intent: Check an agent's generation status
    question: Has my avatar agent finished being generated yet?
  phrasing_ops: 2
  slug: bithuman-ai-agent-generation-api
- baseURL: https://api.bithuman.ai
  baseurl_source: declared
  conformant_ops: 1
  description: Retrieve and update existing agents.
  name: bithuman-ai Agent Management API
  phrasing_intents:
  - id: getAgent
    intent: Get an agent's details
    question: What are the full details of an agent by its code?
  - id: updateAgent
    intent: Update an agent's prompt or providers
    question: How do I change an existing agent's system prompt?
  - id: deleteAgent
    intent: Delete an agent
    question: How do I permanently delete an agent I own?
  - id: addAgentModel
    intent: Add a model to an agent
    question: How do I add an avatar model to an agent I already created?
  - id: downloadAgentModel
    intent: Download an agent's model artifact
    question: How do I download the generated model file for an agent?
  - id: getShowcaseManifest
    intent: List freely downloadable showcase models
    question: Which Essence 2 and Expression 2 showcase identities can I download for free?
  - id: listAgents
    intent: List the agents I own
    question: Which agents do I own, newest first?
  phrasing_ops: 7
  slug: bithuman-ai-agent-management-api
- baseURL: https://api.bithuman.ai
  baseurl_source: declared
  description: 'Create, list and delete your account''s API secrets: [https://docs.bithuman.ai/api/api-keys](https://docs.bithuman.ai/api/api-keys).'
  name: bithuman-ai API secrets API
  phrasing_intents:
  - id: createApiSecret
    intent: Create an API secret
    question: How do I generate a new API key for my account?
  - id: listApiSecrets
    intent: List my API secrets
    question: Which API secrets have I created on my account?
  - id: revealApiSecret
    intent: Reveal an API secret (console only)
    question: Can I fetch the actual value of an API secret I stored?
  - id: deleteApiSecret
    intent: Delete an API secret
    question: How do I revoke a leaked API key?
  phrasing_ops: 4
  slug: bithuman-ai-api-secrets-api
- baseURL: https://api.bithuman.ai
  baseurl_source: declared
  description: Verify API credentials with `POST /v1/validate`.
  name: bithuman-ai Authentication API
  phrasing_intents:
  - id: validateApiSecret
    intent: Check that my API secret is valid
    question: Is my API secret still valid and my account active?
  - id: mintScopedRuntimeToken
    intent: Mint a runtime token for one agent
    question: How do I get a short-lived token for a single agent without exposing my master API secret?
  - id: requestRuntimeToken
    intent: Exchange API secret for a runtime token
    question: How do I get a short-lived token to start a cloud avatar session?
  phrasing_ops: 3
  slug: bithuman-ai-authentication-api
- baseURL: https://api.bithuman.ai
  baseurl_source: declared
  description: Check credit balance, plan details, and usage history.
  name: bithuman-ai Billing API
  phrasing_intents:
  - id: getCreditSummaries
    intent: Check my credit balance and minutes
    question: How many credits and minutes do I have left on my plan?
  - id: getUsage
    intent: List my usage history
    question: How much have I used so far this month?
  phrasing_ops: 2
  slug: bithuman-ai-billing-api
- baseURL: https://api.bithuman.ai
  baseurl_source: declared
  description: 'Generate and manage conversational gesture animations (wave, nod, laugh, idle motions) for an avatar. Generate them asynchronously, then toggle on/off to make them the active model for live sessions. '
  name: bithuman-ai Dynamics API
  phrasing_intents:
  - id: generateDynamics
    intent: Generate gesture animations for an agent
    question: Can I make my agent wave or nod during live sessions?
  - id: getDynamics
    intent: List an agent's gesture animations
    question: Which gestures can an agent perform?
  - id: updateDynamics
    intent: Update an agent's gesture settings
    question: How do I turn gesture animations on or off for an agent?
  phrasing_ops: 3
  slug: bithuman-ai-dynamics-api
- baseURL: https://api.bithuman.ai
  baseurl_source: declared
  description: Mint short-lived tokens for website avatar embeds.
  name: bithuman-ai Embedding API
  phrasing_intents:
  - id: requestEmbedToken
    intent: Generate a JWT embed token for an avatar
    question: How do I get a JWT token to embed an avatar on my website?
  phrasing_ops: 1
  slug: bithuman-ai-embedding-api
- baseURL: https://api.bithuman.ai
  baseurl_source: declared
  description: Upload images, videos, audio, and documents.
  name: bithuman-ai Files API
  phrasing_intents:
  - id: uploadFile
    intent: Upload an image, video, audio or document
    question: How do I upload a photo or video so I can use it in a prompt?
  phrasing_ops: 1
  slug: bithuman-ai-files-api
- baseURL: https://api.bithuman.ai
  baseurl_source: declared
  description: 'Ingest sources and build knowledge bases, with an organization API secret: [https://docs.bithuman.ai/api/knowledge](https://docs.bithuman.ai/api/knowledge).'
  name: bithuman-ai Knowledge API
  phrasing_intents:
  - id: ingestKnowledgeFile
    intent: Add a file or URL as a knowledge source
    question: How do I add a PDF or web page to my knowledge base?
  - id: createKnowledgeBase
    intent: Create a knowledge base
    question: How do I create a new knowledge base?
  - id: listKnowledgeBases
    intent: List knowledge bases
    question: Which knowledge bases exist in my organization?
  - id: rebuildKnowledgeBase
    intent: Rebuild a knowledge base
    question: How do I re-index a knowledge base after its sources change?
  phrasing_ops: 4
  slug: bithuman-ai-knowledge-api
- baseURL: https://api.bithuman.ai
  baseurl_source: declared
  description: 'Bring your own LLM, STT and TTS keys: [https://docs.bithuman.ai/api/providers](https://docs.bithuman.ai/api/providers).'
  name: bithuman-ai Providers API
  phrasing_intents:
  - id: getProviders
    intent: Get my configured provider keys
    question: Which AI provider keys have I configured for BYOK?
  - id: updateProviders
    intent: Replace my configured provider keys
    question: How do I replace all my provider keys at once?
  phrasing_ops: 2
  slug: bithuman-ai-providers-api
- baseURL: https://api.bithuman.ai
  baseurl_source: declared
  description: OpenAI Realtime voice through bitHuman; the WebSocket relay is on [https://docs.bithuman.ai/api/realtime](https://docs.bithuman.ai/api/realtime).
  name: bithuman-ai Realtime API
  phrasing_intents:
  - id: realtimeConnect
    intent: Start or end a WebRTC Realtime call
    question: How do I start a WebRTC voice call with the Realtime model?
  phrasing_ops: 1
  slug: bithuman-ai-realtime-api
- baseURL: https://api.bithuman.ai
  baseurl_source: declared
  description: 'List live sessions, read a transcript, end or terminate a session, revoke every runtime key: [https://docs.bithuman.ai/api/runtime-sessions](https://docs.bithuman.ai/api/runtime-sessions).'
  name: bithuman-ai Runtime sessions API
  phrasing_intents:
  - id: listRuntimeSessions
    intent: List a user's runtime sessions
    question: Which cloud and self-hosted runtime sessions have I started?
  - id: getRuntimeSessionMessages
    intent: Read a runtime session transcript
    question: What did my cloud avatar session say?
  - id: terminateRuntimeSession
    intent: Stop one runtime session
    question: How do I stop a single cloud avatar session?
  - id: revokeAllRuntimeKeys
    intent: Revoke all runtime keys on an account
    question: How do I stop every runtime key on my account at once?
  - id: getCloudAvatarSession
    intent: Read a cloud avatar session
    question: How many seconds has my cloud avatar session run so far?
  - id: endCloudAvatarSession
    intent: End a cloud avatar session
    question: How do I end a cloud avatar session I started?
  phrasing_ops: 6
  slug: bithuman-ai-runtime-sessions-api
- baseURL: https://api.bithuman.ai
  baseurl_source: declared
  description: 'The two routes a self-hosted or on-device runtime calls: check that its key is still live, and report the session time it served. See [Pricing](https://docs.bithuman.ai/pricing).'
  name: bithuman-ai Self Hosting API
  phrasing_intents:
  - id: validateSelfHostedKey
    intent: Check a self-hosted key
    question: Is my self-hosted runtime key still valid?
  - id: postMeterBeat
    intent: Report usage from a self-hosted session
    question: How do I bill a self-hosted session for running time?
  phrasing_ops: 2
  slug: bithuman-ai-self-hosting-api
- baseURL: https://api.bithuman.ai
  baseurl_source: declared
  conformant_ops: 1
  description: Is the API currently refusing work? Unauthenticated, always HTTP 200 — read the `status` field. For a fleet-wide view use [status.bithuman.ai](https://status.bithuman.ai).
  name: bithuman-ai Status API
  phrasing_intents:
  - id: getReadiness
    intent: Check whether the API is refusing work
    question: Is the API currently refusing work?
  phrasing_ops: 1
  slug: bithuman-ai-status-api
- baseURL: https://api.bithuman.ai
  baseurl_source: declared
  description: 'Render a finished talking-video mp4 from text or audio. Submit [`POST /v1/video/generate`](#operation/generateTalkingVideo) — async by default, or `wait: true` for a blocking render — and poll [`GET /'
  name: bithuman-ai Video API
  phrasing_intents:
  - id: generateTalkingVideo
    intent: Render a talking video from audio
    question: How do I turn my audio into a talking video with an agent avatar?
  - id: getTalkingVideo
    intent: Check a talking-video render job
    question: Has my talking-video render finished?
  phrasing_ops: 2
  slug: bithuman-ai-video-api
- baseURL: https://api.bithuman.ai
  baseurl_source: declared
  description: Register HTTPS endpoints to receive signed event notifications when async work finishes (`agent.ready`, `agent.failed`, `video.completed`, `video.failed`). Each delivery carries an `X-BitHuman-Signatu
  name: bithuman-ai Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Register an HTTPS endpoint for events
    question: How do I get signed event notifications delivered to my server?
  - id: listWebhooks
    intent: List registered webhooks
    question: Which HTTPS endpoints am I receiving signed event notifications on?
  - id: getWebhook
    intent: Get a webhook's details
    question: What events does a specific webhook subscribe to?
  - id: deleteWebhook
    intent: Remove a webhook
    question: How do I stop event notifications going to an endpoint?
  - id: testWebhook
    intent: Send a test ping to a webhook
    question: How do I check that my endpoint can receive signed events?
  - id: listWebhookDeliveries
    intent: List a webhook's delivery attempts
    question: Did my webhook endpoint receive recent event deliveries?
  phrasing_ops: 6
  slug: bithuman-ai-webhooks-api
artifact_total: 33
common:
- group: other
  href: https://artifacts.apis.io/bithuman-ai/capabilities/bithuman-ai-capability-edges.yml
  title: bithuman-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/bithuman-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bithuman-ai/mcp/bithuman-ai-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/bithuman-ai-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bithuman-ai/agentic-access/bithuman-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bithuman-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/bithuman-ai/plans/bithuman-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bithuman-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bithuman-ai/rules/bithuman-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/bithuman-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/bithuman-ai/json-ld/bithuman-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bithuman-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/bithuman-ai/vocabulary/bithuman-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bithuman-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bithuman-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bithuman-ai/data-model/bithuman-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bithuman-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/bithuman-ai/changelog/bithuman-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bithuman-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/bithuman-ai/authentication/bithuman-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bithuman-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/bithuman-ai/lifecycle/bithuman-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bithuman-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bithuman-ai/errors/bithuman-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bithuman-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bithuman-ai/conformance/bithuman-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bithuman-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bithuman-ai/llms/bithuman-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bithuman-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/bithuman-ai/well-known/bithuman-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bithuman-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/bithuman-ai/hosts/bithuman-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bithuman-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/bithuman-ai/vendors/bithuman-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bithuman-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/bithuman-ai/packages/bithuman-ai-packages.yml
  title: ''
  type: Packages
  url: packages/bithuman-ai-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.bithuman.ai/security
- group: build
  title: ''
  type: SDKs
  url: https://gitlab.com/bithuman/sdk/bithuman-examples
- group: start
  title: ''
  type: Login
  url: https://www.bithuman.ai/sign-in
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bithuman.ai/platforms/ios/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.bithuman.ai/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bithuman.ai/api
- group: auth
  href: https://artifacts.apis.io/bithuman-ai/security/bithuman-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bithuman-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bithuman.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.bithuman.ai/developer
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bithuman.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bithuman.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.bithuman.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bithuman.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bithuman.ai/legal/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bithuman.ai/
- group: operate
  title: ''
  type: Support
  url: https://docs.bithuman.ai/support
- group: commercial
  href: https://artifacts.apis.io/bithuman-ai/terms/bithuman-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bithuman-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bithuman-ai/privacy/bithuman-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bithuman-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bithuman-ai/eligibility/bithuman-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bithuman-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bithuman-ai/data-license/bithuman-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bithuman-ai-data-license.yml
created: '2026-10-29'
description: 'bitHuman makes real-time AI avatars for your app or your enterprise: iPhone, Android, Mac, Linux and the browser, or your own servers. Every configuration we publish renders faster than playback speed.'
finops:
- has_sources: true
  method: derived
  name: bithuman-ai Finops
  primary_unit: subscription
  service_category: ''
  slug: bithuman-ai-finops
  template: false
image: https://www.bithuman.ai/bithuman_heroshot_image.jpg
json_schemas:
- name: AgentListItem
  property_count: 14
  slug: bithuman-ai-agent-list-item
- name: Agent
  property_count: 31
  slug: bithuman-ai-agent
- name: ProviderSelection
  property_count: 0
  slug: bithuman-ai-provider-selection
- name: UsageEvent
  property_count: 11
  slug: bithuman-ai-usage-event
- name: WebhookDelivery
  property_count: 7
  slug: bithuman-ai-webhook-delivery
- name: Webhook
  property_count: 7
  slug: bithuman-ai-webhook
jsonld:
- class_count: 9
  name: Bithuman Ai Context
  property_count: 56
  slug: bithuman-ai-context
layout: provider
modified: '2026-10-29'
name: bithuman-ai
nav: Providers
network: true
overview: 'bithuman-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Account API, Agent Context API, Agent Generation API, and 15 more. Tagged areas include Company, Artificial Intelligence, Avatars, Real-Time, and Platform.


  The bithuman-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  bithuman-ai''s developer surface includes changelog, authentication, getting-started guide, API reference, documentation, pricing, engineering blog, and 32 more developer resources.'
plans:
- name: bithuman-ai Plans Pricing
  plan_count: 4
  slug: bithuman-ai-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: bithuman-ai Rate Limits
  slug: bithuman-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: bithuman-ai API Rules
  rule_count: 16
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 4
  slug: bithuman-ai-rules
score:
  band: strong
  composite: 65.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.04
  coverage:
    artifact_dirs: 44
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 75.0
    developer_ergonomics: 69.1
    discoverability: 75.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 65.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bithuman-ai/bithuman-ai-2026-11-03T121800.png
security:
- kind: authentication
  name: bithuman-ai Authentication
  slug: bithuman-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: bithuman-ai Domain Security
  slug: bithuman-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: api-secret-management
  slug: bithuman-ai-api-secret-management
  url: https://artifacts.apis.io/bithuman-ai/skills/bithuman-ai-api-secret-management.md
slug: bithuman-ai
tags:
- Company
- Artificial Intelligence
- Avatars
- Real-Time
- Platform
website: https://bithuman.ai/
---
