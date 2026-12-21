---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: paginated
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 61.7
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Runway Agentic Access
  operation_count: 18
  slug: runway-agentic-access
  summary_line: 18 operations · 16 acting
api_count: 10
apis:
- description: The Runway Python SDK provides a convenient Python library for interacting with the Runway API. Supports Python 3.8+ with type annotations compatible with MyPy. Includes automatic retries, best-practi
  name: Runway Python SDK
  slug: python-sdk
- description: The Runway Node.js SDK provides a JavaScript and TypeScript library for integrating with the Runway API. Supports Node.js 18+ with TypeScript bindings, automatic retries, and best-practice error handl
  name: Runway Node.js SDK
  slug: nodejs-sdk
- baseURL: https://api.dev.runwayml.com/v1
  baseurl_source: declared
  description: Control a character's facial expressions and body movements using a reference performance video with the Act Two model.
  name: Runway Character Performance API
  slug: runway-character-performance-api
- baseURL: https://api.dev.runwayml.com/v1
  baseurl_source: declared
  description: Upload and manage domain-specific knowledge documents that avatars can reference during conversations to provide accurate, contextual responses. Each avatar supports up to 50,000 tokens of knowledge.
  name: Runway Documents API
  slug: runway-documents-api
- baseURL: https://api.dev.runwayml.com/v1
  baseurl_source: declared
  description: Interpolate between video frames to increase frame rate and smoothness.
  name: Runway Frame Interpolation API
  slug: runway-frame-interpolation-api
- baseURL: https://api.dev.runwayml.com/v1
  baseurl_source: declared
  description: Generate videos from input images with optional text prompts using Gen-4, Gen-4 Turbo, Gen-4.5, or Aleph models.
  name: Runway Image to Video API
  slug: runway-image-to-video-api
- baseURL: https://api.dev.runwayml.com/v1
  baseurl_source: declared
  description: Create generative videos where a selected face speaks lines from audio clips or AI-generated voices, supporting 28+ languages.
  name: Runway Lip Sync API
  slug: runway-lip-sync-api
- baseURL: https://api.dev.runwayml.com/v1
  baseurl_source: declared
  description: Generate sound effects for videos using AI.
  name: Runway Sound Effects API
  slug: runway-sound-effects-api
- baseURL: https://api.dev.runwayml.com/v1
  baseurl_source: declared
  description: Generate high-quality images from text prompts using the Gen-4 Image model.
  name: Runway Text to Image API
  slug: runway-text-to-image-api
- baseURL: https://api.dev.runwayml.com/v1
  baseurl_source: declared
  description: Generate videos from text prompts alone using Gen-4.5, Veo 3.1, or Veo 3.1 Fast models.
  name: Runway Text to Video API
  slug: runway-text-to-video-api
- baseURL: https://api.dev.runwayml.com/v1
  baseurl_source: declared
  description: Generate new videos from existing video inputs using the Gen-4 Aleph model.
  name: Runway Video to Video API
  slug: runway-video-to-video-api
- baseURL: https://api.dev.runwayml.com/v1
  baseurl_source: declared
  description: Upscale video resolution and quality.
  name: Runway Video Upscale API
  slug: runway-video-upscale-api
- baseURL: https://api.dev.runwayml.com/v1
  baseurl_source: declared
  description: Synthesize speech audio from text.
  name: Runway Text To Speech API
  slug: runway-text-to-speech-api
- baseURL: https://api.dev.runwayml.com
  baseurl_source: declared
  description: The Avatar Videos API from Runway, for avatar videos.
  name: Runway Avatar Videos API
  slug: runway-avatar-videos-api
- baseURL: https://api.dev.runwayml.com
  baseurl_source: declared
  description: The Knowledge API from Runway, for knowledge.
  name: Runway Knowledge API
  slug: runway-knowledge-api
- baseURL: https://api.dev.runwayml.com
  baseurl_source: declared
  description: The Model Router API from Runway, for model router.
  name: Runway Model Router API
  slug: runway-model-router-api
- baseURL: https://api.dev.runwayml.com
  baseurl_source: declared
  description: The Recipes API from Runway, for recipes.
  name: Runway Recipes API
  slug: runway-recipes-api
- baseURL: https://api.dev.runwayml.com
  baseurl_source: declared
  description: These endpoints all kick off tasks to create generations.
  name: Runway Start generating API
  slug: runway-start-generating-api
- baseURL: https://api.dev.runwayml.com
  baseurl_source: declared
  description: Endpoints for managing tasks that have been submitted.
  name: Runway Task management API
  slug: runway-task-management-api
- baseURL: https://api.dev.runwayml.com
  baseurl_source: declared
  description: The Voices API from Runway, for voices.
  name: Runway Voices API
  slug: runway-voices-api
- baseURL: https://api.dev.runwayml.com
  baseurl_source: declared
  description: The Workflows API from Runway, for workflows.
  name: Runway Workflows API
  slug: runway-workflows-api
- baseURL: https://api.dev.runwayml.com/v1
  baseurl_source: declared
  description: The Avatars API from Runway, for avatars.
  name: Runway Avatars API
  slug: runway-avatars-api
- baseURL: https://api.dev.runwayml.com/v1
  baseurl_source: declared
  description: The Organization API from Runway, for organization.
  name: Runway Organization API
  slug: runway-organization-api
- baseURL: https://api.dev.runwayml.com/v1
  baseurl_source: declared
  description: The Realtime Sessions API from Runway, for realtime sessions.
  name: Runway Realtime Sessions API
  slug: runway-realtime-sessions-api
- baseURL: https://api.dev.runwayml.com/v1
  baseurl_source: declared
  description: Retrieve status and output of asynchronous generation tasks.
  name: Runway Tasks API
  slug: runway-tasks-api
- baseURL: https://api.dev.runwayml.com
  baseurl_source: declared
  description: Endpoints for uploading media files.
  name: Runway Uploads API
  slug: runway-uploads-api
- description: Remote MCP server, authenticated with OAuth, that lets coding agents in Cursor, Claude, Codex and other clients work against a Runway Dev account to look up tasks, manage model routers and read the do
  name: Runway Dev MCP Server
  slug: runwayml-dev-mcp
artifact_total: 116
asyncapis:
- description: The Runway Characters realtime event interface describes the WebRTC-based communication protocol for live conversational avatar sessions powered by GWM-1. Once a realtime session is created via the RE
  name: Runway Characters Realtime Events
  slug: runway-characters-asyncapi
collections:
- collection_type: postman
  name: Runway Characters Avatars API
  slug: postman-runway-avatars-api
- collection_type: postman
  name: Runway Characters Avatars Character Performance API
  slug: postman-runway-character-performance-api
- collection_type: postman
  name: Runway Characters Avatars Documents API
  slug: postman-runway-documents-api
- collection_type: postman
  name: Runway Characters Avatars Frame Interpolation API
  slug: postman-runway-frame-interpolation-api
- collection_type: postman
  name: Runway Characters Avatars Image to Video API
  slug: postman-runway-image-to-video-api
- collection_type: postman
  name: Runway Characters Avatars Lip Sync API
  slug: postman-runway-lip-sync-api
- collection_type: postman
  name: Runway Characters Avatars Realtime Sessions API
  slug: postman-runway-realtime-sessions-api
- collection_type: postman
  name: Runway Characters Avatars Sound Effects API
  slug: postman-runway-sound-effects-api
- collection_type: postman
  name: Runway Characters Avatars Tasks API
  slug: postman-runway-tasks-api
- collection_type: postman
  name: Runway Characters Avatars Text to Image API
  slug: postman-runway-text-to-image-api
- collection_type: postman
  name: Runway Characters Avatars Text to Video API
  slug: postman-runway-text-to-video-api
- collection_type: postman
  name: Runway Characters Avatars Uploads API
  slug: postman-runway-uploads-api
- collection_type: postman
  name: Runway Characters Avatars Video to Video API
  slug: postman-runway-video-to-video-api
- collection_type: postman
  name: Runway Characters Avatars Video Upscale API
  slug: postman-runway-video-upscale-api
- collection_type: open
  name: Runway Characters Avatars API
  slug: open-runway-avatars-api
- collection_type: open
  name: Runway Characters Avatars Character Performance API
  slug: open-runway-character-performance-api
- collection_type: open
  name: Runway Characters API
  slug: open-runway-characters
- collection_type: open
  name: Runway Characters Avatars Documents API
  slug: open-runway-documents-api
- collection_type: open
  name: Runway Characters Avatars Frame Interpolation API
  slug: open-runway-frame-interpolation-api
- collection_type: open
  name: Runway Image Generation API
  slug: open-runway-image-generation
- collection_type: open
  name: Runway Characters Avatars Image to Video API
  slug: open-runway-image-to-video-api
- collection_type: open
  name: Runway Characters Avatars Lip Sync API
  slug: open-runway-lip-sync-api
- collection_type: open
  name: Runway Characters Avatars Realtime Sessions API
  slug: open-runway-realtime-sessions-api
- collection_type: open
  name: Runway Characters Avatars Sound Effects API
  slug: open-runway-sound-effects-api
- collection_type: open
  name: Runway Characters Avatars Tasks API
  slug: open-runway-tasks-api
- collection_type: open
  name: Runway Characters Avatars Text to Image API
  slug: open-runway-text-to-image-api
- collection_type: open
  name: Runway Characters Avatars Text to Video API
  slug: open-runway-text-to-video-api
- collection_type: open
  name: Runway Characters Avatars Uploads API
  slug: open-runway-uploads-api
- collection_type: open
  name: Runway Video Generation API
  slug: open-runway-video-generation
- collection_type: open
  name: Runway Characters Avatars Video to Video API
  slug: open-runway-video-to-video-api
- collection_type: open
  name: Runway Characters Avatars Video Upscale API
  slug: open-runway-video-upscale-api
- collection_type: open
  name: Runway API
  slug: open-runwayml
common:
- group: agent
  href: https://artifacts.apis.io/runway/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/runway/rules/runway-rules.yml
  title: ''
  type: Spectral
  url: rules/runway-rules.yml
- group: design
  href: https://artifacts.apis.io/runway/rules/runway-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/runway-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/runway/rules/runway-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/runway-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/runway/data-model/runway-data-model.yml
  title: ''
  type: DataModel
  url: data-model/runway-data-model.yml
- group: design
  href: https://artifacts.apis.io/runway/errors/runway-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/runway-problem-types.yml
- group: design
  href: https://artifacts.apis.io/runway/conformance/runway-conformance.yml
  title: ''
  type: Conformance
  url: conformance/runway-conformance.yml
- group: agent
  href: https://artifacts.apis.io/runway/llms/runway-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/runway-llms.txt
- group: agent
  href: https://artifacts.apis.io/runway/well-known/runway-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/runway-well-known.yml
- group: other
  href: https://artifacts.apis.io/runway/hosts/runway-hosts.yml
  title: ''
  type: Hosts
  url: hosts/runway-hosts.yml
- group: build
  href: https://artifacts.apis.io/runway/integrations/runway-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/runway-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/runway/vendors/runway-vendors.yml
  title: ''
  type: Vendors
  url: vendors/runway-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.runwayml.com/
- group: operate
  title: ''
  type: Support
  url: https://help.runwayml.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.runwayml.com
- group: commercial
  title: ''
  type: Pricing
  url: https://runway.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://runway.com/news
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dev.runwayml.com/characters/quickstart/
- group: commercial
  href: https://artifacts.apis.io/runway/plans/runway-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/runway-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/runway/rate-limits/runway-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/runway-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/runway/finops/runway-finops.yml
  title: ''
  type: FinOps
  url: finops/runway-finops.yml
- group: other
  href: https://artifacts.apis.io/runway/capabilities/runway-capability-edges.yml
  title: Runway Business Capability Map
  type: CapabilityMap
  url: capabilities/runway-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/runwayml/sdk-python/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/runwayml/sdk-python/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/runwayml/sdk-python/blob/main/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/runwayml/sdk-python/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/runwayml/sdk-python/blob/main/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/runway/overview
- group: agent
  href: https://artifacts.apis.io/runway/agentic-access/runway-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/runway-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/runway/security/runway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runway-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/runway/authentication/runway-authentication.yml
  title: ''
  type: Authentication
  url: authentication/runway-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/runwayml
- group: start
  title: ''
  type: Portal
  url: https://docs.dev.runwayml.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dev.runwayml.com/api/
- group: company
  title: ''
  type: Website
  url: https://runwayml.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.runwayml.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://runwayml.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://runwayml.com/terms-of-use
- group: company
  title: ''
  type: Blog
  url: https://runwayml.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.runwayml.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/runwayml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.dev.runwayml.com/api-details/api_changelog/
- group: design
  href: https://artifacts.apis.io/runway/vocabulary/runway-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/runway-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/runway/json-ld/runway-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/runway-context.jsonld
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/runwayml/runway-api-mcp-server
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/runwayml/runway-characters-meeting-skill
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.dev.runwayml.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/runway/terms/runway-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/runway-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/runway/privacy/runway-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/runway-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/runway/eligibility/runway-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/runway-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/runway/ai-preferences/runway-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/runway-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/runway/data-license/runway-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/runway-data-license.yml
- group: company
  title: ''
  type: Blog
  url: https://runwayml.com/research
created: '2025-03-01'
description: Runway is an applied AI research company that builds generative AI tools for creative professionals. Their developer platform provides APIs for video generation, image generation, real-time conversational avatar experiences, media uploads, and audio synthesis powered by advanced generative models including Gen-4, Gen-4 Turbo, Gen-4.5, Gen-4 Aleph, Veo 3.1, Act Two, and GWM-1 (General World Model). The API uses asynchronous task processing with Bearer token authentication.
examples:
- key_count: 3
  name: Runway Create Avatar Example
  slug: runway-create-avatar-example
- key_count: 3
  name: Runway Create Video Example
  slug: runway-create-video-example
features:
- 'Free: 125 one-time credits with Gen-4 Turbo image'
- 'Standard at $12/mo annual: 625 credits, all video models'
- 'Pro at $28/mo: 2,250 credits, custom voices'
- 'Unlimited at $76/mo: 2,250 credits + unlimited Explore Mode'
- 'Enterprise: SSO, custom org spaces, Workspace Analytics'
- Gen-4.5, Gen-4, Gen-4 Turbo video generation
- Image generation (Gen-4, Gemini 3 Pro/2.5)
- Text-to-Speech with custom voices
- Lip Sync
- Upscaling and watermark removal
- REST API for video/image generation
- Webhooks for completion notification
- OAuth 2.0 + API tokens
- Asset storage (5 GB Free, 100/500 GB paid)
- Video editor with unlimited projects on paid
- Enterprise integrations with internal tools
finops:
- has_sources: true
  method: generated
  name: Runway Finops
  primary_unit: ''
  service_category: Video Generation AI
  slug: runway-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/runway.png
json_schemas:
- name: Runway Avatar
  property_count: 8
  slug: runway-avatar
- name: CharacterPerformanceRequest
  property_count: 4
  slug: runway-character-performance-request
- name: CreateAvatarRequest
  property_count: 6
  slug: runway-create-avatar-request
- name: CreateDocumentRequest
  property_count: 2
  slug: runway-create-document-request
- name: CreateRealtimeSessionRequest
  property_count: 5
  slug: runway-create-realtime-session-request
- name: Document
  property_count: 3
  slug: runway-document
- name: FrameInterpolationRequest
  property_count: 2
  slug: runway-frame-interpolation-request
- name: ImageToVideoRequest
  property_count: 5
  slug: runway-image-to-video-request
- name: LipSyncRequest
  property_count: 3
  slug: runway-lip-sync-request
- name: Organization
  property_count: 2
  slug: runway-organization
- name: RealtimeSession
  property_count: 5
  slug: runway-realtime-session
- name: SoundEffectRequest
  property_count: 4
  slug: runway-sound-effect-request
- name: TaskCreatedResponse
  property_count: 1
  slug: runway-task-created-response
- name: TaskCreated
  property_count: 1
  slug: runway-task-created
- name: TaskResponse
  property_count: 5
  slug: runway-task-response
- name: Runway Generation Task
  property_count: 5
  slug: runway-task
- name: TextToImageRequest
  property_count: 3
  slug: runway-text-to-image-request
- name: TextToSpeechInput
  property_count: 3
  slug: runway-text-to-speech-input
- name: TextToVideoRequest
  property_count: 4
  slug: runway-text-to-video-request
- name: UploadRequest
  property_count: 1
  slug: runway-upload-request
- name: UploadResponse
  property_count: 3
  slug: runway-upload-response
- name: VideoToVideoRequest
  property_count: 4
  slug: runway-video-to-video-request
- name: VideoUpscaleRequest
  property_count: 2
  slug: runway-video-upscale-request
json_structures:
- name: Runway Task Structure
  property_count: 0
  slug: runway-task-structure
jsonld:
- class_count: 0
  name: Runway Context
  property_count: 7
  slug: runway-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: ''
  name: Runway MCP Server
  slug: runwayml-mcp-yml
- description: Remote MCP server at mcp.runwayml.com over HTTP.
  name: Runway MCP Server
  slug: runway
modified: '2026-05-19'
name: Runway
nav: Providers
network: true
overview: 'Runway publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Character Performance API, Documents API, Frame Interpolation API, and 24 more. Tagged areas include Video Generation, Image Generation, Artificial Intelligence, Machine Learning, and Generative AI.


  The Runway catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Runway''s developer surface includes support, pricing, getting-started guide, authentication, developer portal, documentation, engineering blog, and 46 more developer resources.'
plans:
- name: Runway Plans Pricing
  plan_count: 5
  slug: runway-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 2
  name: Runway Rate Limits
  slug: runway-rate-limits
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: Runway — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 8
  slug: runway-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Runway — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: runway-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Runway API Rules
  rule_count: 17
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 11
  slug: runway-rules
score:
  band: strong
  composite: 63.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.5
      facet: regulatory
      mean: 17.9
      score: 27.9
      weight: 0.15
    - against: base
      contribution: 2.57
      facet: open_source
      score: 86.3
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.95
  coverage:
    artifact_dirs: 44
    catalog_earned: 63.0
    catalog_earned_first_party: 0.0
    catalog_gap: 52.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.7
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 75.0
    developer_ergonomics: 58.7
    discoverability: 73.3
    operational_transparency: 47.6
  open_source:
    applies: true
    score: 86.3
  previous_composite: 64.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 33.3
      total: 24
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 27.9
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/runway/runway-2026-06-20T193255.png
security:
- kind: authentication
  name: Runway Authentication
  slug: runway-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Runway Domain Security
  slug: runway-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: runway-characters-meeting
  slug: runway-characters-meeting
slug: runway
tags:
- Video Generation
- Image Generation
- Artificial Intelligence
- Machine Learning
- Generative AI
- Avatars
- Characters
- WebRTC
- Creative Tools
- Real-Time
- AI Video
- Image-to-Video
- Video-to-Video
website: https://runwayml.com/
---
