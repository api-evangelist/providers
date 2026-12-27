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
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 61.7
  scored_at: '2026-12-26'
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
  phrasing_intents:
  - id: createCharacterPerformance
    intent: Animate a character from a reference performance
    question: How do I make a character's face and body move like a reference video?
  phrasing_ops: 1
  slug: runway-character-performance-api
- baseURL: https://api.dev.runwayml.com/v1
  baseurl_source: declared
  description: Upload and manage domain-specific knowledge documents that avatars can reference during conversations to provide accurate, contextual responses. Each avatar supports up to 50,000 tokens of knowledge.
  name: Runway Documents API
  phrasing_intents:
  - id: createDocument
    intent: Upload a knowledge document for avatars
    question: How do I give my avatar knowledge from a PDF or text document?
  - id: deleteDocument
    intent: Delete a knowledge document
    question: How do I remove a knowledge document from my avatar?
  phrasing_ops: 2
  slug: runway-documents-api
- baseURL: https://api.dev.runwayml.com/v1
  baseurl_source: declared
  description: Interpolate between video frames to increase frame rate and smoothness.
  name: Runway Frame Interpolation API
  phrasing_intents:
  - id: createFrameInterpolation
    intent: Interpolate frames in a video
    question: How do I make a video play at a higher frame rate by adding interpolated frames?
  phrasing_ops: 1
  slug: runway-frame-interpolation-api
- baseURL: https://api.dev.runwayml.com/v1
  baseurl_source: declared
  description: Generate videos from input images with optional text prompts using Gen-4, Gen-4 Turbo, Gen-4.5, or Aleph models.
  name: Runway Image to Video API
  phrasing_intents:
  - id: createImageToVideo
    intent: Generate a video from an image
    question: How do I turn a still image into a video with Runway?
  phrasing_ops: 1
  slug: runway-image-to-video-api
- baseURL: https://api.dev.runwayml.com/v1
  baseurl_source: declared
  description: Create generative videos where a selected face speaks lines from audio clips or AI-generated voices, supporting 28+ languages.
  name: Runway Lip Sync API
  phrasing_intents:
  - id: createLipSync
    intent: Animate a face to lip sync audio
    question: How do I make a face in a video lip-sync to a voice clip?
  phrasing_ops: 1
  slug: runway-lip-sync-api
- baseURL: https://api.dev.runwayml.com/v1
  baseurl_source: declared
  description: Generate sound effects for videos using AI.
  name: Runway Sound Effects API
  phrasing_intents:
  - id: createSoundEffect
    intent: Generate sound effects for a video
    question: How do I add AI-generated sound effects to a video?
  phrasing_ops: 1
  slug: runway-sound-effects-api
- baseURL: https://api.dev.runwayml.com/v1
  baseurl_source: declared
  description: Generate high-quality images from text prompts using the Gen-4 Image model.
  name: Runway Text to Image API
  phrasing_intents:
  - id: createTextToImage
    intent: Generate an image from a text prompt
    question: How do I generate a picture from a text description with Gen-4 Image?
  phrasing_ops: 1
  slug: runway-text-to-image-api
- baseURL: https://api.dev.runwayml.com/v1
  baseurl_source: declared
  description: Generate videos from text prompts alone using Gen-4.5, Veo 3.1, or Veo 3.1 Fast models.
  name: Runway Text to Video API
  phrasing_intents:
  - id: createTextToVideo
    intent: Generate a video from a text prompt
    question: How do I generate a video from just a text prompt with no image?
  phrasing_ops: 1
  slug: runway-text-to-video-api
- baseURL: https://api.dev.runwayml.com/v1
  baseurl_source: declared
  description: Generate new videos from existing video inputs using the Gen-4 Aleph model.
  name: Runway Video to Video API
  phrasing_intents:
  - id: createVideoToVideo
    intent: Transform a video into a new video with a prompt
    question: Can I turn an existing video into a new one with a text prompt?
  phrasing_ops: 1
  slug: runway-video-to-video-api
- baseURL: https://api.dev.runwayml.com/v1
  baseurl_source: declared
  description: Upscale video resolution and quality.
  name: Runway Video Upscale API
  phrasing_intents:
  - id: createVideoUpscale
    intent: Upscale a video to higher quality
    question: How do I upscale a low-res video to 4K?
  phrasing_ops: 1
  slug: runway-video-upscale-api
- baseURL: https://api.dev.runwayml.com/v1
  baseurl_source: declared
  description: Synthesize speech audio from text.
  name: Runway Text To Speech API
  phrasing_intents:
  - id: textToSpeech
    intent: Synthesize speech from text
    question: How do I turn a script into spoken audio?
  phrasing_ops: 1
  slug: runway-text-to-speech-api
- baseURL: https://api.dev.runwayml.com
  baseurl_source: declared
  description: The Avatar Videos API from Runway, for avatar videos.
  name: Runway Avatar Videos API
  phrasing_intents:
  - id: postV1AvatarVideos
    intent: Generate a video of an avatar speaking
    question: How do I get an avatar to lip-sync to my audio?
  phrasing_ops: 1
  slug: runway-avatar-videos-api
- baseURL: https://api.dev.runwayml.com
  baseurl_source: declared
  description: The Knowledge API from Runway, for knowledge.
  name: Runway Knowledge API
  phrasing_intents:
  - id: postV1Documents
    intent: Create a knowledge document
    question: How do I add a knowledge document for my avatar?
  - id: getV1Documents
    intent: List my knowledge documents
    question: Which knowledge documents have I uploaded?
  - id: getV1DocumentsById
    intent: Get a knowledge document
    question: What does a particular knowledge document contain?
  - id: patchV1DocumentsById
    intent: Update a knowledge document
    question: Can I rename or edit an existing knowledge document?
  - id: deleteV1DocumentsById
    intent: Delete a knowledge document
    question: How do I delete a knowledge document?
  phrasing_ops: 5
  slug: runway-knowledge-api
- baseURL: https://api.dev.runwayml.com
  baseurl_source: declared
  description: The Model Router API from Runway, for model router.
  name: Runway Model Router API
  phrasing_intents:
  - id: postV1GenerateVideo
    intent: Generate a video through a Model Router config
    question: How do I generate a video without picking a model myself?
  - id: postV1GenerateImage
    intent: Generate an image through a Model Router config
    question: Can I route an image generation to the best model without naming one?
  - id: postV1GenerateAudio
    intent: Generate audio through a Model Router config
    question: How do I generate speech, music or audio from text through a router?
  - id: getV1Routers
    intent: List Model Router configurations
    question: What Model Router configs exist in my organization?
  - id: postV1Routers
    intent: Create a Model Router configuration
    question: How do I create a Model Router that picks the best model for my generation?
  - id: getV1RoutersById
    intent: Retrieve a Model Router configuration
    question: Which models does a particular Model Router route to?
  - id: patchV1RoutersById
    intent: Update a Model Router configuration
    question: How do I change the settings of an existing Model Router?
  - id: deleteV1RoutersById
    intent: Delete a Model Router configuration
    question: Can I delete a Model Router I no longer use?
  phrasing_ops: 10
  slug: runway-model-router-api
- baseURL: https://api.dev.runwayml.com
  baseurl_source: declared
  description: The Recipes API from Runway, for recipes.
  name: Runway Recipes API
  phrasing_intents:
  - id: postV1RecipesAdLocalization
    intent: Localize an ad image into another language
    question: How do I adapt an existing ad image's on-screen text to Japanese?
  - id: postV1RecipesMarketingStockImage
    intent: Generate a marketing stock image from a text brief
    question: How do I generate a polished stock photo for a product campaign from a text description?
  - id: postV1RecipesProductAd
    intent: Generate a cinematic product ad video
    question: How do I turn product images into a cinematic ad video?
  - id: postV1RecipesProductCampaignImage
    intent: Generate fashion campaign images of a product
    question: How do I generate four fashion campaign images of a product in a given style?
  - id: postV1RecipesProductSwap
    intent: Replace a product in a video with a new one
    question: How do I put a new product into a video shot from a different angle?
  - id: postV1RecipesMultiShotVideo
    intent: Generate a multi-cut video from a prompt or shot list
    question: How do I generate a multi-shot video from a story prompt without writing shot-by-shot?
  - id: postV1RecipesProductUgc
    intent: Generate a vertical user-generated content ad
    question: How do I create a vertical UGC-style ad of a product with a character?
  phrasing_ops: 7
  slug: runway-recipes-api
- baseURL: https://api.dev.runwayml.com
  baseurl_source: declared
  description: These endpoints all kick off tasks to create generations.
  name: Runway Start generating API
  phrasing_intents:
  - id: postV1ImageToVector
    intent: Convert an image to a scalable SVG
    question: How do I turn a bitmap image into a scalable SVG?
  - id: postV1ImageToVideo
    intent: Generate a video from an image
    question: How do I animate a still image into a video?
  - id: postV1TextToVideo
    intent: Generate a video from a text prompt
    question: How do I create a video from a text description?
  - id: postV1VideoToVideo
    intent: Edit a video with a prompt
    question: How do I extend or transform an existing video with a text prompt?
  - id: postV1TextToImage
    intent: Generate images from text and reference images
    question: How do I generate images from a text prompt and reference images?
  - id: postV1ImageUpscale
    intent: Upscale an image with Magnific
    question: How do I upscale a low-resolution image with Magnific?
  - id: postV1VideoUpscale
    intent: Upscale a video
    question: How do I upscale a video to a higher resolution?
  - id: postV1VideoToHdr
    intent: Convert an SDR video to HDR
    question: How do I upconvert an SDR video to true HDR?
  phrasing_ops: 19
  slug: runway-start-generating-api
- baseURL: https://api.dev.runwayml.com
  baseurl_source: declared
  description: Endpoints for managing tasks that have been submitted.
  name: Runway Task management API
  phrasing_intents:
  - id: getV1TasksById
    intent: Get a task's details
    question: How do I check the status of a task I submitted?
  - id: deleteV1TasksById
    intent: Cancel or delete a task
    question: How do I cancel a task that is still running or pending?
  phrasing_ops: 2
  slug: runway-task-management-api
- baseURL: https://api.dev.runwayml.com
  baseurl_source: declared
  description: The Voices API from Runway, for voices.
  name: Runway Voices API
  phrasing_intents:
  - id: getV1Voices
    intent: List custom voices
    question: Which custom voices has my organization created?
  - id: postV1Voices
    intent: Create a custom voice
    question: How do I create a custom voice from a text description?
  - id: getV1VoicesById
    intent: Get a custom voice
    question: What are the details of one custom voice?
  - id: patchV1VoicesById
    intent: Rename or redescribe a custom voice
    question: Can I rename a custom voice after creating it?
  - id: deleteV1VoicesById
    intent: Delete a custom voice
    question: How do I delete a custom voice I no longer need?
  - id: postV1VoicesPreview
    intent: Preview a voice before creating it
    question: Can I hear a short sample of a voice before creating it?
  phrasing_ops: 6
  slug: runway-voices-api
- baseURL: https://api.dev.runwayml.com
  baseurl_source: declared
  description: The Workflows API from Runway, for workflows.
  name: Runway Workflows API
  phrasing_intents:
  - id: postV1WorkflowsById
    intent: Run a published workflow
    question: How do I start a new task to run a published workflow?
  - id: getV1WorkflowsById
    intent: Get a published workflow's details
    question: What does the graph schema of a published workflow look like?
  - id: getV1Workflows
    intent: List published workflows
    question: Which published workflows are available to me?
  - id: getV1WorkflowInvocationsById
    intent: Get a workflow invocation
    question: How do I check the status of a workflow run I started?
  phrasing_ops: 4
  slug: runway-workflows-api
- baseURL: https://api.dev.runwayml.com/v1
  baseurl_source: declared
  description: The Avatars API from Runway, for avatars.
  name: Runway Avatars API
  phrasing_intents:
  - id: createAvatar
    intent: Create a persistent avatar persona
    question: How do I create a persistent avatar from a single image and personality?
  - id: getV1Avatars
    intent: List avatars (v1)
    question: Which avatars have I created?
  - id: postV1Avatars
    intent: Create a custom avatar from a photo
    question: How do I bring a character to life as a talking avatar from just one image?
  - id: getV1AvatarConversations
    intent: List avatar conversations
    question: What avatar conversations have I had?
  - id: getV1AvatarUsage
    intent: Get avatar usage statistics
    question: How much time have I spent on avatar conversations?
  - id: getV1AvatarConversationsById
    intent: Get an avatar conversation
    question: Can I see the transcript of a specific avatar conversation?
  - id: deleteV1AvatarConversationsById
    intent: Delete an avatar conversation
    question: How do I permanently delete an avatar conversation?
  - id: getV1AvatarsById
    intent: Get an avatar
    question: What personality and voice does a specific avatar have?
  phrasing_ops: 10
  slug: runway-avatars-api
- baseURL: https://api.dev.runwayml.com/v1
  baseurl_source: declared
  description: The Organization API from Runway, for organization.
  name: Runway Organization API
  phrasing_intents:
  - id: getOrganization
    intent: Get the organization's credit balance
    question: How many credits are left on my organization's Runway account?
  - id: getV1OrganizationWebappUsage
    intent: List credit usage for linked workspaces
    question: How much has each of my linked workspaces used in credits this month?
  - id: getV1OrganizationWebappAuditLogs
    intent: List audit logs for linked workspaces
    question: Who deleted a generation in my linked workspaces recently?
  - id: getV1OrganizationWebappAuditLogsByEventId
    intent: Get one linked workspace audit log entry
    question: What exactly happened in a specific audit log event in my linked workspaces?
  - id: getV1OrganizationWebappMembers
    intent: List members of linked workspaces
    question: Who are the members of my linked workspaces, including pending invites?
  - id: getV1Organization
    intent: Check organization credit balance and tier
    question: What's my remaining credit balance before I start more video generations?
  - id: postV1OrganizationUsage
    intent: Query credit usage by model and day
    question: How much has each model cost me this month, broken down by day?
  - id: getV1ModelCatalog
    intent: List available generation models
    question: Which text-to-image models am I allowed to use?
  phrasing_ops: 8
  slug: runway-organization-api
- baseURL: https://api.dev.runwayml.com/v1
  baseurl_source: declared
  description: The Realtime Sessions API from Runway, for realtime sessions.
  name: Runway Realtime Sessions API
  phrasing_intents:
  - id: createRealtimeSession
    intent: Create a WebRTC session with an avatar
    question: How do I connect a user to an avatar for a live conversation?
  - id: postV1RealtimeSessions
    intent: Start a realtime avatar session (v1)
    question: Can I start a live avatar session through the v1 endpoint with a personality override?
  - id: getV1RealtimeSessionsById
    intent: Check a realtime session's status
    question: Is my realtime avatar session still active?
  - id: deleteV1RealtimeSessionsById
    intent: Cancel a realtime session
    question: How do I end a live avatar session early?
  phrasing_ops: 4
  slug: runway-realtime-sessions-api
- baseURL: https://api.dev.runwayml.com/v1
  baseurl_source: declared
  description: Retrieve status and output of asynchronous generation tasks.
  name: Runway Tasks API
  phrasing_intents:
  - id: getTask
    intent: Check an image generation task
    question: Has my image generation task finished?
  - id: deleteTask
    intent: Cancel or delete an image task
    question: Can I cancel an image generation task that hasn't started yet?
  phrasing_ops: 2
  slug: runway-tasks-api
- baseURL: https://api.dev.runwayml.com
  baseurl_source: declared
  description: Endpoints for uploading media files.
  name: Runway Uploads API
  phrasing_intents:
  - id: postV1Uploads
    intent: Upload a file for generation
    question: How do I upload a video so I can reference it in a generation request?
  - id: createUpload
    intent: Get a form upload for a media file
    question: Can I get a form upload URL to upload a file in chunks?
  phrasing_ops: 2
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
  composite: 64.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.5
      facet: regulatory
      mean: 17.9
      score: 27.9
      weight: 0.15
    - against: base
      contribution: 2.69
      facet: open_source
      score: 87.5
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.07
  coverage:
    artifact_dirs: 45
    catalog_earned: 63.0
    catalog_earned_first_party: 0.0
    catalog_gap: 52.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 75.0
    developer_ergonomics: 58.7
    discoverability: 73.3
    operational_transparency: 47.6
  open_source:
    applies: true
    score: 87.5
  previous_composite: 63.9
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
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
