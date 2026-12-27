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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 63
  human_in_the_loop: 3
  name: AAA AI Agentic Access
  operation_count: 102
  slug: aaaai-me-agentic-access
  summary_line: 102 operations · 63 acting · 3 human-in-the-loop
api_count: 1
apis:
- description: The provider-documented purchase surface for autonomous agents, described in https://aaaai.me/pay.md and machine-readably in https://aaaai.me/.well-known/agent-payments.json but absent from the Swagge
  name: AAA AI Agent Checkout (Billing) API
  slug: aaaai-agent-checkout-api
- baseURL: https://web.aaaai.me
  baseurl_source: declared
  description: The Agents API from AAA AI — 3 operation(s) for agents.
  name: AAA AI Agents API
  phrasing_intents:
  - id: getApiGoalJobs
    intent: List my background goal jobs
    question: Which long-running goal jobs have I started?
  - id: getApiGoalJobsByJobId
    intent: Check a background goal job's status
    question: Is my background goal job still running?
  - id: postApiGoalJobsByJobIdStop
    intent: Stop a background goal job
    question: How do I cancel a background goal job?
  phrasing_ops: 3
  slug: aaaai-me-agents-api
- baseURL: https://web.aaaai.me
  baseurl_source: declared
  conformant_ops: 0
  description: The Approvals API from AAA AI — 3 operation(s) for approvals.
  name: AAA AI Approvals API
  phrasing_intents:
  - id: getApiApprovals
    intent: List pending destructive command approvals
    question: Which destructive commands are waiting on approval?
  - id: postApiApprovals
    intent: Request approval for a destructive command
    question: How does an agent get approval for a destructive command when there is no TTY?
  - id: getApiApprovalsByApprovalId
    intent: Poll an approval
    question: Has an approval I asked for come back yet?
  - id: postApiApprovalsByApprovalIdResolve
    intent: Approve or reject an approval request
    question: How do I approve or reject a pending approval request?
  phrasing_ops: 4
  slug: aaaai-me-approvals-api
- baseURL: https://web.aaaai.me
  baseurl_source: declared
  description: Authentication
  name: AAA AI Auth API
  phrasing_intents:
  - id: postApiAuthApple
    intent: Sign in with Apple
    question: How do I sign in a user with their Apple ID?
  - id: postApiAuthDeleteAccount
    intent: Permanently delete my account
    question: How do I permanently delete my AAAAI account and all my data?
  - id: postApiAuthLogin
    intent: Log in with username and password
    question: How do I log in to my account with a username and password?
  - id: postApiAuthLogout
    intent: Log out of my account
    question: How do I log out of my account on the device I'm using?
  - id: postApiAuthRegister
    intent: Register a new user
    question: How do I register a new user account?
  phrasing_ops: 5
  slug: aaaai-me-auth-api
- baseURL: https://web.aaaai.me
  baseurl_source: declared
  conformant_ops: 0
  description: Chat and queries
  name: AAA AI Chat API
  phrasing_intents:
  - id: postApiAsk
    intent: Ask a simple question
    question: How do I ask a single question and get an answer back?
  - id: postApiAudioSpeech
    intent: Generate speech from text
    question: How do I turn text into spoken audio?
  - id: postApiAudioTranscribe
    intent: Transcribe speech to text
    question: How do I turn an audio recording into text?
  - id: getApiAudioVoices
    intent: List available TTS voices
    question: Which text-to-speech voices can I use?
  - id: getApiChats
    intent: List my chats
    question: What chats have I started?
  - id: postApiChats
    intent: Start a new chat
    question: How do I start a new chat conversation?
  - id: deleteApiChatsByChatId
    intent: Delete a chat
    question: How do I delete a chat?
  - id: getApiChatsByChatId
    intent: Get a chat
    question: How do I read the messages in one chat?
  phrasing_ops: 31
  slug: aaaai-me-chat-api
- baseURL: https://web.aaaai.me
  baseurl_source: declared
  description: Code-only generation (Cursor / CLI / IDE)
  name: AAA AI Code API
  phrasing_intents:
  - id: postApiCode
    intent: Generate code from a prompt
    question: Can I get just the generated code back without any chat or explanation?
  phrasing_ops: 1
  slug: aaaai-me-code-api
- baseURL: https://web.aaaai.me
  baseurl_source: declared
  description: Cognitive scaling status and control
  name: AAA AI Cognitive Scaling API
  phrasing_intents:
  - id: getApiCognitiveScalingMemory
    intent: List recent cognitive scaling decisions
    question: What cognitive scaling decisions has the system made recently?
  - id: getApiCognitiveScalingStatus
    intent: Check cognitive scaling status
    question: Is cognitive scaling currently enabled?
  - id: postApiCognitiveScalingToggle
    intent: Toggle cognitive scaling on or off
    question: How do I turn cognitive scaling on or off?
  phrasing_ops: 3
  slug: aaaai-me-cognitive-scaling-api
- baseURL: https://web.aaaai.me
  baseurl_source: declared
  conformant_ops: 0
  description: The Cron API from AAA AI — 3 operation(s) for cron.
  name: AAA AI Cron API
  phrasing_intents:
  - id: getApiCronJobs
    intent: List scheduled cron jobs
    question: Which cron jobs are scheduled in OpenClaw-style?
  - id: postApiCronJobs
    intent: Schedule a cron job
    question: How do I schedule a cron job to run on a schedule?
  - id: deleteApiCronJobsByJobId
    intent: Delete a cron job
    question: How do I remove a scheduled cron job?
  - id: getApiCronJobsByJobId
    intent: Get a cron job
    question: What schedule and request does a cron job have?
  - id: postApiCronJobsByJobIdTrigger
    intent: Run a cron job now
    question: Can I trigger a cron job immediately instead of waiting for its schedule?
  phrasing_ops: 5
  slug: aaaai-me-cron-api
- baseURL: https://web.aaaai.me
  baseurl_source: declared
  description: Debug and development
  name: AAA AI Debug API
  phrasing_intents:
  - id: getApiDebugSearch
    intent: Search the AAAAI system
    question: How do I search the AAAAI system for a term?
  phrasing_ops: 1
  slug: aaaai-me-debug-api
- baseURL: https://web.aaaai.me
  baseurl_source: declared
  conformant_ops: 0
  description: The Deep Agent API from AAA AI — 3 operation(s) for deep agent.
  name: AAA AI Deep Agent API
  phrasing_intents:
  - id: postApiDeepAgentChat
    intent: Chat with the Deep Agent
    question: How do I send a message to the Deep Agent and keep the conversation going across turns?
  - id: postApiDeepAgentRun
    intent: Run a one-shot task through the Deep Agent
    question: How do I get the Deep Agent to do a single task and return the result without a chat session?
  - id: getApiDeepAgentStatus
    intent: Check the Deep Agent status
    question: Is the Deep Agent currently up and responding?
  phrasing_ops: 3
  slug: aaaai-me-deep-agent-api
- baseURL: https://web.aaaai.me
  baseurl_source: declared
  description: Dynamic expert creation and management
  name: AAA AI Dynamic Experts API
  phrasing_intents:
  - id: postApiDynamicExpertsCreate
    intent: Create a custom expert
    question: How do I create a custom expert with a specialty?
  - id: getApiDynamicExpertsList
    intent: List dynamically created experts
    question: Which custom experts have been created?
  - id: getApiDynamicExpertsStatus
    intent: Get dynamic expert creation status
    question: Is dynamic expert creation turned on?
  - id: postApiDynamicExpertsToggle
    intent: Turn dynamic expert creation on or off
    question: How do I switch dynamic expert creation on or off?
  - id: deleteApiDynamicExpertsByExpertId
    intent: Delete a custom expert
    question: How do I delete a custom expert?
  - id: patchApiDynamicExpertsByExpertId
    intent: Update a custom expert
    question: How do I change the specialty of an existing expert?
  phrasing_ops: 6
  slug: aaaai-me-dynamic-experts-api
- baseURL: https://web.aaaai.me
  baseurl_source: declared
  description: Expert system management
  name: AAA AI Experts API
  phrasing_intents:
  - id: postApiExpertsAdd
    intent: Add an expert to the pool
    question: How do I add a new expert type to the expert pool?
  - id: postApiExpertsAutoScale
    intent: Toggle expert auto-scaling
    question: Can I turn expert auto-scaling on or off?
  - id: postApiExpertsEdit
    intent: Edit an expert's name, provider or model
    question: Can I change the provider or model of an existing expert?
  - id: postApiExpertsRemove
    intent: Remove an expert from the pool
    question: How do I take an expert out of the expert pool?
  - id: postApiExpertsScaleDown
    intent: Scale down optional experts
    question: How do I remove optional experts to scale down the pool?
  - id: postApiExpertsScaleUp
    intent: Scale up to add missing experts
    question: How do I add every missing expert back into the pool?
  - id: getApiExpertsSettings
    intent: Get expert model settings
    question: Which model settings are configured for the expert system?
  - id: postApiExpertsSettings
    intent: Apply expert model settings
    question: How do I apply the expert model settings I edited?
  phrasing_ops: 10
  slug: aaaai-me-experts-api
- baseURL: https://web.aaaai.me
  baseurl_source: declared
  conformant_ops: 0
  description: Health and status
  name: AAA AI Health API
  phrasing_intents:
  - id: getApiHealth
    intent: Check the API health endpoint
    question: Is the API up and responding to a health check?
  - id: getApiStatus
    intent: Get the system status
    question: What is the current system status of the API?
  phrasing_ops: 2
  slug: aaaai-me-health-api
- baseURL: https://web.aaaai.me
  baseurl_source: declared
  conformant_ops: 0
  description: The Nodes API from AAA AI — 2 operation(s) for nodes.
  name: AAA AI Nodes API
  phrasing_intents:
  - id: getApiNodes
    intent: List connected nodes
    question: Which nodes are currently connected to my account?
  - id: deleteApiNodesByNodeId
    intent: Unpair a node
    question: How do I unpair a device or agent from my account?
  phrasing_ops: 2
  slug: aaaai-me-nodes-api
- baseURL: https://web.aaaai.me
  baseurl_source: declared
  conformant_ops: 0
  description: Platform and expert settings
  name: AAA AI Settings API
  phrasing_intents:
  - id: getApiMediaEndpoints
    intent: List audio and video API endpoints and models
    question: Which audio and video endpoints and effective models are available to me?
  - id: getApiSettingsAll
    intent: Get all expert model, platform and video agent settings
    question: What expert model, platform and video agent settings are configured?
  - id: getApiSettingsMcpPlatforms
    intent: Get MCP platform settings per platform
    question: What MCP settings are configured for each platform?
  - id: putApiSettingsMcpPlatforms
    intent: Update MCP platform settings
    question: Can I change the MCP settings for each platform?
  - id: getApiSettingsPlatform
    intent: Get platform settings
    question: What platform settings are configured?
  - id: postApiSettingsPlatform
    intent: Apply platform settings
    question: How do I apply the platform settings I just edited?
  - id: putApiSettingsPlatform
    intent: Update platform settings
    question: Can I change the platform settings without applying them?
  - id: getApiSettingsSystemAgent
    intent: Get system agent settings
    question: What system agent settings are configured?
  phrasing_ops: 16
  slug: aaaai-me-settings-api
- baseURL: https://web.aaaai.me
  baseurl_source: declared
  conformant_ops: 0
  description: Current user and avatar
  name: AAA AI User API
  phrasing_intents:
  - id: deleteApiUserAvatar
    intent: Remove the user's avatar
    question: How do I clear my profile picture?
  - id: getApiUserAvatar
    intent: Get the user's avatar URL
    question: Where can I get the URL of my profile picture?
  - id: postApiUserAvatar
    intent: Upload a profile picture
    question: How do I upload a new profile photo?
  - id: getApiUserAvatarRaw
    intent: Download the raw avatar image
    question: Can I download the actual image file of my avatar?
  - id: getApiUserCurrent
    intent: Get the current user's profile
    question: Who am I logged in as?
  - id: getApiUserUiPreferences
    intent: Get UI preferences
    question: What language and appearance settings are saved for me?
  - id: putApiUserUiPreferences
    intent: Save UI preferences
    question: How do I change my preferred language?
  phrasing_ops: 7
  slug: aaaai-me-user-api
- baseURL: https://web.aaaai.me
  baseurl_source: declared
  description: Video sessions
  name: AAA AI Video API
  phrasing_intents:
  - id: getApiVideoSessions
    intent: List video sessions
    question: Which video sessions have been recorded?
  - id: deleteApiVideoSessionsBySessionId
    intent: Delete a video session
    question: Can I delete a video session?
  - id: getApiVideoSessionsBySessionId
    intent: Get a video session
    question: How do I look up one video session by its ID?
  phrasing_ops: 3
  slug: aaaai-me-video-api
artifact_total: 30
common:
- group: other
  href: https://artifacts.apis.io/aaaai-me/capabilities/aaaai-me-capability-edges.yml
  title: AAA AI Business Capability Map
  type: CapabilityMap
  url: capabilities/aaaai-me-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/aaaai-me/overlays/aaaai-me-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aaaai-me-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/aaaai-me/agentic-access/aaaai-me-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aaaai-me-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://aaaai.me/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://web.aaaai.me/
- group: docs
  title: ''
  type: Documentation
  url: https://aaaai.me/docs.html
- group: docs
  title: ''
  type: APIReference
  url: https://web.aaaai.me/apidocs
- group: start
  title: Agent authentication and entry guide (auth.md)
  type: GettingStarted
  url: https://aaaai.me/auth.md
- group: start
  title: ''
  type: Login
  url: https://web.aaaai.me/
- group: start
  title: ''
  type: SignUp
  url: https://aaaai.me/register.html
- group: commercial
  title: ''
  type: Pricing
  url: https://aaaai.me/pay/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aaaai.me/terms-and-conditions.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aaaai.me/privacy.html
- group: operate
  title: ''
  type: Support
  url: mailto:support@aaaai.me
- group: company
  title: ''
  type: Blog
  url: https://aaaai.me/blog.html
- group: company
  title: ''
  type: BlogRSS
  url: https://aaaai.me/blog/feed.xml
- group: company
  title: ''
  type: Newsroom
  url: https://aaaai.me/news.html
- group: other
  title: ''
  type: Downloads
  url: https://aaaai.me/downloads.html
- group: agent
  href: https://artifacts.apis.io/aaaai-me/llms/aaaai-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aaaai-me-llms.txt
- group: agent
  title: llms.txt (provider-hosted)
  type: LLMsTxt
  url: https://aaaai.me/llms.txt
- group: agent
  href: https://artifacts.apis.io/aaaai-me/well-known/aaaai-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aaaai-me-well-known.yml
- group: other
  title: RFC 9727 API catalog (provider-hosted)
  type: APICatalog
  url: https://aaaai.me/.well-known/api-catalog
- group: auth
  href: https://artifacts.apis.io/aaaai-me/authentication/aaaai-me-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aaaai-me-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aaaai-me/scopes/aaaai-me-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aaaai-me-scopes.yml
- group: design
  href: https://artifacts.apis.io/aaaai-me/conventions/aaaai-me-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aaaai-me-conventions.yml
- group: design
  href: https://artifacts.apis.io/aaaai-me/errors/aaaai-me-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aaaai-me-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aaaai-me/lifecycle/aaaai-me-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aaaai-me-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/aaaai-me/changelog/aaaai-me-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aaaai-me-changelog.yml
- group: operate
  title: Product news feed (provider-hosted)
  type: ChangeLog
  url: https://aaaai.me/news/feed.xml
- group: design
  href: https://artifacts.apis.io/aaaai-me/conformance/aaaai-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aaaai-me-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/aaaai-me/plans/aaaai-me-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aaaai-me-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aaaai-me/rate-limits/aaaai-me-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aaaai-me-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/aaaai-me/packages/aaaai-me-packages.yml
  title: ''
  type: Packages
  url: packages/aaaai-me-packages.yml
- group: build
  href: https://artifacts.apis.io/aaaai-me/cli/aaaai-me-cli.yml
  title: ''
  type: CLI
  url: cli/aaaai-me-cli.yml
- group: design
  href: https://artifacts.apis.io/aaaai-me/data-model/aaaai-me-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aaaai-me-data-model.yml
- group: agent
  href: https://artifacts.apis.io/aaaai-me/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/aaaai-me/security/aaaai-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aaaai-me-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://aaaai.me/privacy.html
- group: other
  title: ''
  type: AITransparency
  url: https://web.aaaai.me/meet
- group: other
  title: ''
  type: ExitAssistance
  url: https://aaaai.me/docs.html
- group: other
  href: https://artifacts.apis.io/aaaai-me/regulatory/aaaai-me-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/aaaai-me-regulatory-posture.yml
- group: commercial
  href: https://artifacts.apis.io/aaaai-me/terms/aaaai-me-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aaaai-me-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aaaai-me/privacy/aaaai-me-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aaaai-me-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aaaai-me/eligibility/aaaai-me-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aaaai-me-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aaaai-me/data-license/aaaai-me-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aaaai-me-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://aaaai.me/.well-known/agent-skills/index.json
created: '2026-09-19'
description: 'AAA AI (Autonomous Agents Automations; product spelling AAAAI) is a Montenegro-based multi-agent AI platform operated by Kirill Pokidov: a workspace at web.aaaai.me that routes questions through a panel of expert models with debate and verification modes, runs visual workflows with human-approval nodes across a catalog of integrations, pairs desktop "agents" on a user''s own machines, and adds Meet — voice and video calls with live AI notes. Sold as a $20/month Pro cloud plan (card, crypto or SBP) or self-hosted. The API is a 102-operation Swagger 2.0 contract on web.aaaai.me (chat, streaming queries, an OpenAI-compatible /v1/chat/completions, approvals, cron jobs, goal jobs, experts, settings) authenticated by an X-User-Login header, plus a documented crypto checkout API that lets an agent buy the subscription autonomously. The static site aaaai.me publishes an unusually complete agent-discovery layer — RFC 9727 api-catalog, OAuth/OIDC/RFC 9728 metadata, ai-plugin.json, an
  MCP server card, an agentskills.io index, agent-payments.json, llms.txt and the full ai-visibility.org.uk file set — several of whose targets (the named OpenAPI URL, the MCP endpoint, the JWKS) do not exist.'
finops:
- has_sources: true
  method: derived
  name: AAA AI Finops
  primary_unit: user
  service_category: ''
  slug: aaaai-me-finops
  template: false
image: https://aaaai.me/og-image.png
layout: provider
modified: '2026-09-19'
name: AAA AI
nav: Providers
network: true
overview: 'AAA AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Agents API, Approvals API, Auth API, and 14 more. Tagged areas include Artificial Intelligence, Agents, Multi-Agent, LLM Orchestration, and Meetings.


  The AAA AI catalog on APIs.io includes 1 Spectral governance ruleset.


  AAA AI''s developer surface includes documentation, API reference, getting-started guide, signup flow, pricing, support, engineering blog, and 39 more developer resources.'
plans:
- name: AAA AI Plans Pricing
  plan_count: 4
  slug: aaaai-me-plans-pricing
- name: AAA AI Price Estimates
  plan_count: 0
  slug: aaaai-me-price-estimates
random_paper: 28
rate_limits:
- limit_count: 0
  name: AAA AI Rate Limits
  slug: aaaai-me-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: AAA AI API Rules
  rule_count: 41
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 2
  slug: aaaai-me-rules
scopes:
- name: AAA AI Scopes
  scope_count: 5
  slug: aaaai-me-scopes
  summary_line: 5 scopes · authorizationCode/refreshToken/password
score:
  band: strong
  composite: 59.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.19
      facet: regulatory
      mean: 15.1
      score: 36.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.07
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 51.1
    developer_ergonomics: 66.9
    discoverability: 85.7
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - montenegro
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 59.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aaaai-me/aaaai-me-2026-10-11T092338.png
security:
- kind: authentication
  name: AAA AI Authentication
  slug: aaaai-me-authentication
  summary_line: apiKey/cookie · 4 schemes
- kind: domain-security
  name: AAA AI Domain Security
  slug: aaaai-me-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: aaaai-me-approvals-loop
  slug: aaaai-me-approvals-loop
  url: https://artifacts.apis.io/aaaai-me/skills/aaaai-me-approvals-loop.md
- name: aaaai-me-ask-and-stream
  slug: aaaai-me-ask-and-stream
  url: https://artifacts.apis.io/aaaai-me/skills/aaaai-me-ask-and-stream.md
- name: aaaai-me-buy-pro-as-agent
  slug: aaaai-me-buy-pro-as-agent
  url: https://artifacts.apis.io/aaaai-me/skills/aaaai-me-buy-pro-as-agent.md
- name: aaaai-me-schedule-and-goals
  slug: aaaai-me-schedule-and-goals
  url: https://artifacts.apis.io/aaaai-me/skills/aaaai-me-schedule-and-goals.md
slug: aaaai-me
tags:
- Artificial Intelligence
- Agents
- Multi-Agent
- LLM Orchestration
- Meetings
- Voice
- Video
- Workflows
- MCP
- Agentic Commerce
- OpenAI-Compatible
- Self-Hosted
- Agent-Native
- Montenegro
website: https://aaaai.me/
---
