---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 0
  name: Leonardo.AI Agentic Access
  operation_count: 55
  slug: leonardo-ai-agentic-access
  summary_line: 55 operations · 33 acting
api_count: 17
apis:
- baseURL: https://cloud.leonardo.ai/api/rest/v1
  baseurl_source: declared
  description: The 3D Model Assets API from Leonardo.AI — 3 operation(s) for 3d model assets.
  name: Leonardo.AI 3D Model Assets API
  phrasing_intents:
  - id: uploadModelAsset
    intent: Upload a 3D model
    question: How do I upload a 3D model for use in Rodin?
  - id: get3DModelsByUserId
    intent: List a user's 3D models
    question: Which 3D models does a given user own?
  - id: get3DModelById
    intent: Get a 3D model
    question: What are the details of one 3D model?
  - id: delete3DModelById
    intent: Delete a 3D model
    question: How do I delete a 3D model I no longer need?
  phrasing_ops: 4
  slug: leonardo-ai-3d-model-assets-api
- baseURL: https://cloud.leonardo.ai/api/rest/v1
  baseurl_source: declared
  description: The Blueprints API from Leonardo.AI — 6 operation(s) for blueprints.
  name: Leonardo.AI Blueprints API
  phrasing_intents:
  - id: listBlueprints
    intent: List Leonardo Blueprints
    question: Which Leonardo Blueprints are available for image and video workflows?
  - id: getBlueprintById
    intent: Get a Blueprint by ID
    question: What are the details of one Blueprint?
  - id: getBlueprintVersionsByBlueprintId
    intent: List a Blueprint's versions
    question: What versions exist for a Blueprint?
  - id: executeBlueprint
    intent: Run a Blueprint Version
    question: How do I run a pre-packaged Leonardo Blueprint?
  - id: getBlueprintExecution
    intent: Get a Blueprint execution
    question: Has my Blueprint execution finished?
  - id: getBlueprintExecutionGenerations
    intent: List a Blueprint execution's generations
    question: What images or videos did a Blueprint execution produce?
  phrasing_ops: 6
  slug: leonardo-ai-blueprints-api
- baseURL: https://cloud.leonardo.ai/api/rest/v1
  baseurl_source: declared
  description: The Dataset API from Leonardo.AI — 4 operation(s) for dataset.
  name: Leonardo.AI Dataset API
  phrasing_intents:
  - id: createDataset
    intent: Create a training dataset
    question: How do I create a new dataset for training custom models?
  - id: getDatasetById
    intent: Get a training dataset
    question: What are the details of a dataset I created?
  - id: deleteDatasetById
    intent: Delete a training dataset
    question: How do I delete a dataset I no longer need?
  - id: uploadDatasetImage
    intent: Upload an image to a dataset
    question: How do I upload my own image to a dataset?
  - id: uploadDatasetImageFromGen
    intent: Add a generated image to a dataset
    question: How do I add a generated image to a dataset?
  phrasing_ops: 5
  slug: leonardo-ai-dataset-api
- baseURL: https://cloud.leonardo.ai/api/rest/v1
  baseurl_source: declared
  description: The Elements API from Leonardo.AI — 3 operation(s) for elements.
  name: Leonardo.AI Elements API
  phrasing_intents:
  - id: getElementById
    intent: Get a custom element
    question: How do I look up one custom element by its ID?
  - id: deleteElementById
    intent: Delete a custom element
    question: How do I delete a custom element I no longer need?
  - id: getCustomElementsByUserId
    intent: List a user's custom elements
    question: Which custom elements belong to a given user?
  - id: createElement
    intent: Train a custom element
    question: How do I train a new custom element from my dataset?
  - id: listElements
    intent: List public custom elements
    question: What public custom elements are available for image generations?
  phrasing_ops: 5
  slug: leonardo-ai-elements-api
- baseURL: https://cloud.leonardo.ai/api/rest/v1
  baseurl_source: declared
  description: The Image API from Leonardo.AI — 3 operation(s) for image.
  name: Leonardo.AI Image API
  phrasing_intents:
  - id: createGeneration
    intent: Generate images from a prompt
    question: How do I generate an image from a text prompt?
  - id: getGenerationById
    intent: Get one image generation
    question: How do I check the status of a generation I started?
  - id: deleteGenerationById
    intent: Delete an image generation
    question: How do I delete a generation I no longer need?
  - id: getGenerationsByUserId
    intent: List a user's image generations
    question: Which generations has a particular user created?
  phrasing_ops: 4
  slug: leonardo-ai-image-api
- baseURL: https://cloud.leonardo.ai/api/rest/v1
  baseurl_source: declared
  description: The Init Images API from Leonardo.AI — 3 operation(s) for init images.
  name: Leonardo.AI Init Images API
  phrasing_intents:
  - id: uploadInitImage
    intent: Upload an init image for image-to-image
    question: How do I upload a base image for image-to-image generation?
  - id: getInitImageById
    intent: Get an init image
    question: Can I retrieve an init image I uploaded?
  - id: deleteInitImageById
    intent: Delete an init image
    question: How do I remove an init image?
  - id: uploadCanvasInitImage
    intent: Upload init and mask images for the Canvas Editor
    question: How do I upload both an init image and a mask for the Canvas Editor?
  phrasing_ops: 4
  slug: leonardo-ai-init-images-api
- baseURL: https://cloud.leonardo.ai/api/rest/v1
  baseurl_source: declared
  description: The Media API from Leonardo.AI — 2 operation(s) for media.
  name: Leonardo.AI Media API
  phrasing_intents:
  - id: uploadMedia
    intent: Get presigned upload details for media
    question: How do I upload an image or video frame for generation?
  - id: getUploadedMediaById
    intent: Get an uploaded media record
    question: What are the details of a media file I uploaded?
  - id: deleteUploadedMediaById
    intent: Delete uploaded media
    question: How do I delete a media file I uploaded?
  phrasing_ops: 3
  slug: leonardo-ai-media-api
- baseURL: https://cloud.leonardo.ai/api/rest/v1
  baseurl_source: declared
  description: The Models API from Leonardo.AI — 4 operation(s) for models.
  name: Leonardo.AI Models API
  phrasing_intents:
  - id: createModel
    intent: Train a custom model
    question: How do I train a custom model from my own dataset?
  - id: getModels
    intent: List production API models
    question: Which stable diffusion models can I call through the production API?
  - id: getModelById
    intent: Get a custom model by ID
    question: How do I look up one custom model by its ID?
  - id: deleteModelById
    intent: Delete a custom model
    question: How do I delete a custom model I no longer use?
  - id: getCustomModelsByUserId
    intent: List a user's custom models
    question: Which custom models does a given user own?
  - id: listPlatformModels
    intent: List public platform models
    question: Which public platform models can I use for generations?
  phrasing_ops: 6
  slug: leonardo-ai-models-api
- baseURL: https://cloud.leonardo.ai/api/rest/v1
  baseurl_source: declared
  description: The Motion API from Leonardo.AI — 3 operation(s) for motion.
  name: Leonardo.AI Motion API
  phrasing_intents:
  - id: createSVDMotionGeneration
    intent: Generate a video from an image with Stable Video Diffusion
    question: How do I turn an image into a video using Stable Video Diffusion?
  - id: createImageToVideoGeneration
    intent: Generate a video from an image prompt
    question: How do I animate a generated image into a video?
  - id: createTextToVideoGeneration
    intent: Generate a video from a text prompt
    question: How do I generate a video from a text description alone?
  phrasing_ops: 3
  slug: leonardo-ai-motion-api
- baseURL: https://cloud.leonardo.ai/api/rest/v1
  baseurl_source: declared
  description: The Pricing Calculator API from Leonardo.AI — 1 operation(s) for pricing calculator.
  name: Leonardo.AI Pricing Calculator API
  phrasing_intents:
  - id: pricingCalculator
    intent: Estimate the credit cost of a generation
    question: How many Leonardo credits will a generation cost before I submit it?
  phrasing_ops: 1
  slug: leonardo-ai-pricing-calculator-api
- baseURL: https://cloud.leonardo.ai/api/rest/v1
  baseurl_source: declared
  description: The Prompt API from Leonardo.AI — 2 operation(s) for prompt.
  name: Leonardo.AI Prompt API
  phrasing_intents:
  - id: promptRandom
    intent: Generate a random prompt
    question: Can I get a random prompt for inspiration?
  - id: promptImprove
    intent: Improve a prompt
    question: Can I get a better version of a prompt?
  phrasing_ops: 2
  slug: leonardo-ai-prompt-api
- baseURL: https://cloud.leonardo.ai/api/rest/v1
  baseurl_source: declared
  description: The Realtime Canvas API from Leonardo.AI — 4 operation(s) for realtime canvas.
  name: Leonardo.AI Realtime Canvas API
  phrasing_intents:
  - id: createLCMGeneration
    intent: Generate an image with LCM
    question: How do I generate an image with Leonardo's Latent Consistency Model?
  - id: performInstantRefine
    intent: Instantly refine an LCM image
    question: How do I instantly refine an existing LCM image?
  - id: performInpaintingLCM
    intent: Inpaint an LCM image
    question: How do I inpaint a region of an LCM image?
  - id: performAlchemyUpscaleLCM
    intent: Upscale an LCM image with Alchemy
    question: How do I upscale an LCM image with Alchemy?
  phrasing_ops: 4
  slug: leonardo-ai-realtime-canvas-api
- baseURL: https://cloud.leonardo.ai/api/rest/v1
  baseurl_source: declared
  description: The User API from Leonardo.AI — 1 operation(s) for user.
  name: Leonardo.AI User API
  phrasing_intents:
  - id: getUserSelf
    intent: Get my user profile and token balance
    question: How many Leonardo tokens do I have left on my account?
  phrasing_ops: 1
  slug: leonardo-ai-user-api
- baseURL: https://cloud.leonardo.ai/api/rest/v1
  baseurl_source: declared
  description: The Variation API from Leonardo.AI — 6 operation(s) for variation.
  name: Leonardo.AI Variation API
  phrasing_intents:
  - id: createVariationUnzoom
    intent: Unzoom an image (outpainting)
    question: How do I extend the canvas of an image by outpainting it?
  - id: createVariationUpscale
    intent: Upscale an image
    question: How do I make a higher-resolution version of an image?
  - id: createVariationNoBG
    intent: Remove the background from an image
    question: How do I remove the background from an image?
  - id: CreateUniversalUpscalerJob
    intent: Upscale with Universal Upscaler
    question: How do I use the Universal Upscaler to get a higher-res image?
  - id: getVariationById
    intent: Get an image variation
    question: What is the status of an image variation I created?
  - id: getMotionVariationById
    intent: Check a motion variation job
    question: Has my motion variation finished?
  phrasing_ops: 6
  slug: leonardo-ai-variation-api
- baseURL: https://cloud.leonardo.ai/api/rest/v2
  baseurl_source: contract
  description: The Generations API from Leonardo.AI — 1 operation(s) for generations.
  name: Leonardo.AI Generations API
  phrasing_intents:
  - id: createSyncGeneration
    intent: Generate an image in one response
    question: Can I get a generated image back right away instead of polling?
  phrasing_ops: 1
  slug: leonardo-ai-generations-api
artifact_total: 107
asyncapis:
- description: AsyncAPI description of Leonardo.AI's outbound webhook callback surface. Leonardo delivers asynchronous job-completion notifications to a customer- hosted HTTPS endpoint that is configured per Product
  name: Leonardo.AI Webhook Callbacks
  slug: leonardo-ai-webhooks-asyncapi
collections:
- collection_type: postman
  name: Leonardo.AI 3D Model Assets API
  slug: postman-leonardo-ai-3d-model-assets-api
- collection_type: postman
  name: Leonardo.AI 3D Model Assets Blueprints API
  slug: postman-leonardo-ai-blueprints-api
- collection_type: postman
  name: Leonardo.AI 3D Model Assets Dataset API
  slug: postman-leonardo-ai-dataset-api
- collection_type: postman
  name: Leonardo.AI 3D Model Assets Elements API
  slug: postman-leonardo-ai-elements-api
- collection_type: postman
  name: Leonardo.AI 3D Model Assets Image API
  slug: postman-leonardo-ai-image-api
- collection_type: postman
  name: Leonardo.AI 3D Model Assets Init Images API
  slug: postman-leonardo-ai-init-images-api
- collection_type: postman
  name: Leonardo.AI 3D Model Assets Media API
  slug: postman-leonardo-ai-media-api
- collection_type: postman
  name: Leonardo.AI 3D Model Assets Models API
  slug: postman-leonardo-ai-models-api
- collection_type: postman
  name: Leonardo.AI 3D Model Assets Motion API
  slug: postman-leonardo-ai-motion-api
- collection_type: postman
  name: Leonardo.AI 3D Model Assets Pricing Calculator API
  slug: postman-leonardo-ai-pricing-calculator-api
- collection_type: postman
  name: Leonardo.AI 3D Model Assets Prompt API
  slug: postman-leonardo-ai-prompt-api
- collection_type: postman
  name: Leonardo.AI 3D Model Assets Realtime Canvas API
  slug: postman-leonardo-ai-realtime-canvas-api
- collection_type: postman
  name: Leonardo.AI 3D Model Assets User API
  slug: postman-leonardo-ai-user-api
- collection_type: postman
  name: Leonardo.AI 3D Model Assets Variation API
  slug: postman-leonardo-ai-variation-api
- collection_type: open
  name: Leonardo.AI 3D Model Assets API
  slug: open-leonardo-ai-3d-model-assets-api
- collection_type: open
  name: Leonardo.AI 3D Model Assets API
  slug: open-leonardo-ai-3d-model-assets
- collection_type: open
  name: Leonardo.AI 3D Model Assets Blueprints API
  slug: open-leonardo-ai-blueprints-api
- collection_type: open
  name: Leonardo.AI Blueprints API
  slug: open-leonardo-ai-blueprints
- collection_type: open
  name: Leonardo.AI 3D Model Assets Dataset API
  slug: open-leonardo-ai-dataset-api
- collection_type: open
  name: Leonardo.AI Datasets API
  slug: open-leonardo-ai-datasets
- collection_type: open
  name: Leonardo.AI 3D Model Assets Elements API
  slug: open-leonardo-ai-elements-api
- collection_type: open
  name: Leonardo.AI Elements API
  slug: open-leonardo-ai-elements
- collection_type: open
  name: Leonardo.AI 3D Model Assets Image API
  slug: open-leonardo-ai-image-api
- collection_type: open
  name: Leonardo.AI Image Generation API
  slug: open-leonardo-ai-image-generation
- collection_type: open
  name: Leonardo.AI 3D Model Assets Init Images API
  slug: open-leonardo-ai-init-images-api
- collection_type: open
  name: Leonardo.AI Init Images API
  slug: open-leonardo-ai-init-images
- collection_type: open
  name: Leonardo.AI 3D Model Assets Media API
  slug: open-leonardo-ai-media-api
- collection_type: open
  name: Leonardo.AI Media API
  slug: open-leonardo-ai-media
- collection_type: open
  name: Leonardo.AI 3D Model Assets Models API
  slug: open-leonardo-ai-models-api
- collection_type: open
  name: Leonardo.AI Models API
  slug: open-leonardo-ai-models
- collection_type: open
  name: Leonardo.AI 3D Model Assets Motion API
  slug: open-leonardo-ai-motion-api
- collection_type: open
  name: Leonardo.AI 3D Model Assets Pricing Calculator API
  slug: open-leonardo-ai-pricing-calculator-api
- collection_type: open
  name: Leonardo.AI Pricing Calculator API
  slug: open-leonardo-ai-pricing-calculator
- collection_type: open
  name: Leonardo.AI 3D Model Assets Prompt API
  slug: open-leonardo-ai-prompt-api
- collection_type: open
  name: Leonardo.AI Prompt API
  slug: open-leonardo-ai-prompt
- collection_type: open
  name: Leonardo.AI 3D Model Assets Realtime Canvas API
  slug: open-leonardo-ai-realtime-canvas-api
- collection_type: open
  name: Leonardo.AI Realtime Canvas API
  slug: open-leonardo-ai-realtime-canvas
- collection_type: open
  name: Leonardo.AI 3D Model Assets User API
  slug: open-leonardo-ai-user-api
- collection_type: open
  name: Leonardo.AI User API
  slug: open-leonardo-ai-user
- collection_type: open
  name: Leonardo.AI 3D Model Assets Variation API
  slug: open-leonardo-ai-variation-api
- collection_type: open
  name: Leonardo.AI Variation & Upscale API
  slug: open-leonardo-ai-variation
- collection_type: open
  name: Leonardo.AI Video Generation API
  slug: open-leonardo-ai-video-generation
common:
- group: design
  href: https://artifacts.apis.io/leonardo-ai/rules/leonardo-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/leonardo-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/leonardo-ai/rules/leonardo-ai-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/leonardo-ai-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/leonardo-ai/rules/leonardo-ai-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/leonardo-ai-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/leonardo-ai/vocabulary/leonardo-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/leonardo-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/leonardo-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/leonardo-ai/asyncapi/leonardo-ai-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/leonardo-ai-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/leonardo-ai/data-model/leonardo-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leonardo-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/leonardo-ai/changelog/leonardo-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/leonardo-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/leonardo-ai/conventions/leonardo-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/leonardo-ai-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.leonardo.ai/docs/deprecations-changes
- group: design
  href: https://artifacts.apis.io/leonardo-ai/lifecycle/leonardo-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/leonardo-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/leonardo-ai/errors/leonardo-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/leonardo-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/leonardo-ai/errors/leonardo-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/leonardo-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/leonardo-ai/conformance/leonardo-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leonardo-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/leonardo-ai/overlays/leonardo-ai-3d-model-assets-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/leonardo-ai-3d-model-assets-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/leonardo-ai/llms/leonardo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leonardo-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/leonardo-ai/mcp/leonardo-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/leonardo-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/leonardo-ai/mcp/leonardo-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/leonardo-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/leonardo-ai/well-known/leonardo-ai-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/leonardo-ai-www-security.txt
- group: auth
  href: https://artifacts.apis.io/leonardo-ai/well-known/leonardo-ai-intercom-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/leonardo-ai-intercom-security.txt
- group: auth
  href: https://artifacts.apis.io/leonardo-ai/well-known/leonardo-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/leonardo-ai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/leonardo-ai/well-known/leonardo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leonardo-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/leonardo-ai/hosts/leonardo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leonardo-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/leonardo-ai/integrations/leonardo-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/leonardo-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/leonardo-ai/vendors/leonardo-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leonardo-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/leonardo-ai/packages/leonardo-ai-packages.yml
  title: ''
  type: Packages
  url: packages/leonardo-ai-packages.yml
- group: company
  title: ''
  type: Website
  url: https://leonardo.ai
- group: other
  href: https://artifacts.apis.io/leonardo-ai/capabilities/leonardo-ai-capability-edges.yml
  title: Leonardo.AI Business Capability Map
  type: CapabilityMap
  url: capabilities/leonardo-ai-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/leonardoai/overview
- group: agent
  href: https://artifacts.apis.io/leonardo-ai/agentic-access/leonardo-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/leonardo-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/leonardo-ai/security/leonardo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leonardo-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/leonardo-ai/authentication/leonardo-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leonardo-ai-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://leonardo.ai
- group: start
  title: Leonardo.AI API
  type: Portal
  url: https://leonardo.ai/api
- group: docs
  title: Leonardo.AI Documentation
  type: Documentation
  url: https://docs.leonardo.ai/
- group: start
  title: Quick Start Guide
  type: GettingStarted
  url: https://docs.leonardo.ai/docs/getting-started
- group: docs
  title: API Reference
  type: Documentation
  url: https://docs.leonardo.ai/reference
- group: docs
  title: llms.txt index
  type: Documentation
  url: https://docs.leonardo.ai/llms.txt
- group: docs
  title: API FAQ
  type: Documentation
  url: https://docs.leonardo.ai/docs/api-faq
- group: design
  title: API Error Messages
  type: ErrorCodes
  url: https://docs.leonardo.ai/docs/api-error-messages
- group: operate
  title: Concurrency, Queue, and Rate Limiting
  type: RateLimits
  url: https://docs.leonardo.ai/docs/guide-to-concurrency-queue-and-rate-limit
- group: design
  title: Guide to the Webhook Callback Feature
  type: Webhooks
  url: https://docs.leonardo.ai/docs/guide-to-the-webhook-callback-feature
- group: docs
  href: https://artifacts.apis.io/leonardo-ai/asyncapi/leonardo-ai-webhooks-asyncapi.yml
  title: Leonardo.AI Webhook Callbacks (AsyncAPI 2.6)
  type: AsyncAPI
  url: asyncapi/leonardo-ai-webhooks-asyncapi.yml
- group: commercial
  title: Pay-As-You-Go (PAYG) Guide
  type: Pricing
  url: https://docs.leonardo.ai/docs/payg-guide
- group: commercial
  title: Pricing Calculator Guide
  type: Pricing
  url: https://docs.leonardo.ai/docs/plan-with-the-pricing-calculator
- group: build
  title: Official SDKs
  type: SDKs
  url: https://docs.leonardo.ai/docs/leonardoai-official-sdks
- group: docs
  title: MCP Server Integration
  type: Documentation
  url: https://docs.leonardo.ai/docs/connect-to-leonardoai-mcp
- group: docs
  title: NSFW Handling
  type: Documentation
  url: https://docs.leonardo.ai/docs/guide-to-handling-not-safe-for-work-image-generation-nsfw
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Leonardo-Interactive
- group: build
  title: Python SDK
  type: SDKs
  url: https://github.com/Leonardo-Interactive/leonardo-python-sdk
- group: build
  title: TypeScript SDK
  type: SDKs
  url: https://github.com/Leonardo-Interactive/leonardo-ts-sdk
- group: build
  title: agent-browser
  type: Tools
  url: https://github.com/Leonardo-Interactive/agent-browser
- group: build
  title: background-removal-js
  type: Tools
  url: https://github.com/Leonardo-Interactive/background-removal-js
- group: build
  title: Blender Texturing Plugin
  type: Plugins
  url: https://github.com/Leonardo-Interactive/leonardo-texturing-blender-plugin
- group: build
  title: PyPI — leonardoai
  type: SDKs
  url: https://pypi.org/project/leonardoai/
- group: build
  title: npm — @leonardo-ai/sdk
  type: SDKs
  url: https://www.npmjs.com/package/@leonardo-ai/sdk
- group: start
  title: API Access Dashboard
  type: Signup
  url: https://app.leonardo.ai/api-access
- group: start
  title: Leonardo App
  type: Portal
  url: https://app.leonardo.ai/
- group: commercial
  title: Pricing
  type: Pricing
  url: https://leonardo.ai/pricing/
- group: company
  title: ''
  type: Blog
  url: https://leonardo.ai/news/
- group: company
  title: Joining Canva announcement
  type: Press
  url: https://leonardo.ai/news/supercharging-leonardo-with-canva/
- group: company
  title: Welcome to Canva, Leonardo!
  type: Press
  url: https://www.canva.com/newsroom/news/leonardo-ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leonardo.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leonardo.ai/privacy-policy/
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://leonardo.ai/legal/acceptable-use-policy/
- group: operate
  title: Leonardo.Ai Help Center
  type: Support
  url: https://intercom.help/leonardo-ai/
- group: docs
  title: API Reference and Guides (Help Center)
  type: Documentation
  url: https://intercom.help/leonardo-ai/en/articles/8973587-api-reference-and-guides-for-developers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/leonardo-ai/
- group: other
  title: ''
  type: X
  url: https://x.com/LeonardoAi
- group: commercial
  href: https://artifacts.apis.io/leonardo-ai/plans/leonardo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leonardo-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/leonardo-ai/rate-limits/leonardo-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/leonardo-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/leonardo-ai/finops/leonardo-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/leonardo-ai-finops.yml
- group: operate
  title: Need More Support?
  type: Support
  url: https://docs.leonardo.ai/docs/need-more-support
- group: commercial
  title: Pricing & Plans FAQs
  type: Pricing
  url: https://docs.leonardo.ai/docs/pricing-and-plans-faq
- group: commercial
  href: https://artifacts.apis.io/leonardo-ai/terms/leonardo-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/leonardo-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/leonardo-ai/privacy/leonardo-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/leonardo-ai-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/leonardo-ai/deprecation/leonardo-ai-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/leonardo-ai-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/leonardo-ai/eligibility/leonardo-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/leonardo-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/leonardo-ai/ai-preferences/leonardo-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/leonardo-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/leonardo-ai/data-license/leonardo-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/leonardo-ai-data-license.yml
created: '2026-05-25'
description: Leonardo.AI is an Australian generative-AI company (acquired by Canva in July 2024) offering a Production API for AI image generation, video generation, 3D model creation, custom model and element training, realtime canvas editing, upscaling and variations, and Blueprint workflow execution. The platform supports in-house Leonardo models (Phoenix, Lucid Origin, Lucid Realism) and third-party models (FLUX.1/FLUX.2, Ideogram 3.0, GPT Image, Nano Banana, Seedream, Kling, LTX, Veo, Seedance, Hailuo, Rodin) under a unified pay-as-you-go dollar-denominated API surface with webhook callbacks, MCP server integration, and official Python and TypeScript SDKs.
examples:
- key_count: 2
  name: Leonardo.AI Create Generation Example
  slug: leonardo-ai-create-generation-example
- key_count: 2
  name: Leonardo.AI Get Generation Example
  slug: leonardo-ai-get-generation-example
- key_count: 2
  name: Leonardo.AI Image To Video Example
  slug: leonardo-ai-image-to-video-example
- key_count: 2
  name: Leonardo.AI Me Example
  slug: leonardo-ai-me-example
- key_count: 2
  name: Leonardo.AI Pricing Calculator Example
  slug: leonardo-ai-pricing-calculator-example
features:
- Production API for image, video, 3D, and workflow generation under a unified dollar-denominated PAYG model
- In-house Leonardo models — Phoenix, Lucid Origin, Lucid Realism — alongside third-party FLUX.1/FLUX.2, Ideogram 3.0, GPT Image 2, Nano Banana, Seedream
- Video generation through Kling 2.x/3.x, LTX 2.x, Veo 3.x, Seedance, Hailuo, and Stable Video Diffusion motion models
- 3D model generation via Rodin V2 and 3D model asset management
- Realtime Canvas powered by LCM (Latent Consistency Models) for sub-second iterative editing
- Custom Models and Custom Elements — LoRA-style fine-tuning on user-uploaded datasets
- Blueprints — pre-packaged multi-step generation workflows that can be executed via the API
- PhotoReal, Alchemy, image prompts, image guidance (ControlNet), enhanced prompts, transparency
- Universal Upscaler, unzoom (outpainting), creative upscale, and background-removal variations
- Webhook callbacks for asynchronous job completion (no polling required)
- Pricing Calculator endpoint for pre-flight cost estimation
- Pay-As-You-Go billing in USD with manual and auto top-up, no monthly commitment, free starter credits
- Concurrency, queue, and rate-limit controls scoped per API key
- Production API key system (replaces deprecated User API key) — up to 10 keys per account
- Official Python and TypeScript SDKs generated from the OpenAPI spec via Speakeasy
- MCP Server integration for AI-agent workflows
- Browser-side background-removal JS library and Blender texturing plugin available as open source
- NSFW handling controls and per-model safety guardrails
- Acquired by Canva July 2024; tech being integrated into Canva Magic Studio while the API remains independent
finops:
- has_sources: true
  method: derived
  name: Leonardo.AI Finops
  primary_unit: ''
  service_category: ''
  slug: leonardo-ai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/leonardo-ai.png
json_schemas:
- name: Anime
  property_count: 3
  slug: leonardo-ai-anime-xl-generation-request
- name: Leonardo.AI Generation
  property_count: 0
  slug: leonardo-ai-generation
- name: Illustrative Albedo
  property_count: 3
  slug: leonardo-ai-illustrative-albedo-generation-request
- name: Cinematic Kino
  property_count: 3
  slug: leonardo-ai-kino-xl-generation-request
- name: Lifelike Vision
  property_count: 3
  slug: leonardo-ai-lifelike-vision-generation-request
- name: Leonardo Lightning
  property_count: 3
  slug: leonardo-ai-lightning-xl-generation-request
- name: Leonardo.AI Model
  property_count: 0
  slug: leonardo-ai-model
- name: Portrait Perfect
  property_count: 3
  slug: leonardo-ai-portrait-perfect-generation-request
json_structures:
- name: Leonardo.AI Generation Structure
  property_count: 0
  slug: leonardo-ai-generation-structure
jsonld:
- class_count: 0
  name: Leonardo Ai Context
  property_count: 7
  slug: leonardo-ai-context
layout: provider
mcp_servers:
- description: Official hosted MCP server ("Leonardo.Ai Connector") that lets an AI assistant use Leonardo.Ai image generation over the Model Context Protocol. Requires a Leonardo.Ai API plan and API key.
  name: Leonardo.Ai Connector (MCP Server)
  slug: leonardo-ai-connector-mcp-server
modified: '2026-10-21'
name: Leonardo.AI
nav: Providers
network: true
overview: 'Leonardo.AI publishes 17 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including 3D Model Assets API, Blueprints API, Dataset API, and 12 more. Tagged areas include Artificial Intelligence, Image Generation, Video Generation, Generative AI, and Creative.


  The Leonardo.AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Leonardo.AI''s developer surface includes changelog, authentication, developer portal, documentation, getting-started guide, pricing, tooling, and 73 more developer resources.'
plans:
- name: Leonardo.AI Plans Pricing
  plan_count: 2
  slug: leonardo-ai-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 1
  name: Leonardo.AI Rate Limits
  slug: leonardo-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: Leonardo.AI — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 3
  slug: leonardo-ai-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Leonardo.AI — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: leonardo-ai-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Leonardo.AI API Rules
  rule_count: 9
  severity_counts:
    error: 4
    hint: 1
    info: 0
    warn: 4
  slug: leonardo-ai-rules
score:
  band: strong
  composite: 64.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 17.9
      score: 22.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.57
  coverage:
    artifact_dirs: 48
    catalog_earned: 79.0
    catalog_earned_first_party: 16.0
    catalog_gap: 36.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 66.2
    developer_ergonomics: 68.0
    discoverability: 91.7
    operational_transparency: 66.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/leonardo-ai/leonardo-ai-2026-06-20T184426.png
security:
- kind: authentication
  name: Leonardo.AI Authentication
  slug: leonardo-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Leonardo.AI Domain Security
  slug: leonardo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: animate-an-image
  slug: leonardo-ai-animate-an-image
  url: https://artifacts.apis.io/leonardo-ai/skills/leonardo-ai-animate-an-image.md
- name: generate-images
  slug: leonardo-ai-generate-images
  url: https://artifacts.apis.io/leonardo-ai/skills/leonardo-ai-generate-images.md
- name: remove-background-and-upscale
  slug: leonardo-ai-remove-background-and-upscale
  url: https://artifacts.apis.io/leonardo-ai/skills/leonardo-ai-remove-background-and-upscale.md
- name: run-a-blueprint
  slug: leonardo-ai-run-a-blueprint
  url: https://artifacts.apis.io/leonardo-ai/skills/leonardo-ai-run-a-blueprint.md
- name: train-a-custom-model
  slug: leonardo-ai-train-a-custom-model
  url: https://artifacts.apis.io/leonardo-ai/skills/leonardo-ai-train-a-custom-model.md
slug: leonardo-ai
tags:
- Artificial Intelligence
- Image Generation
- Video Generation
- Generative AI
- Creative
- 3D
- Diffusion Models
- Canva
website: https://leonardo.ai
---
