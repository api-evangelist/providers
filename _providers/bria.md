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
  - scopes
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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 82
  human_in_the_loop: 1
  name: Bria Agentic Access
  operation_count: 107
  slug: bria-agentic-access
  summary_line: 107 operations · 82 acting · 1 human-in-the-loop
api_count: 11
apis:
- description: Bria's hosted, remote Model Context Protocol server, exposing image generation and editing to any MCP client. Authenticated with either a static api_token header or an OAuth 2.0 bearer token; anonymou
  name: Bria MCP Server
  slug: mcp
- baseURL: https://engine.prod.bria-api.com/v1
  baseurl_source: contract
  description: The Automotive Endpoints API from Bria — 7 operation(s) for automotive endpoints.
  name: Bria Automotive Endpoints API
  phrasing_intents:
  - id: vehicle-shot-by-text
    intent: Place a car in a scene described in text
    question: How do I put a car into a snowy or sandy background described in words?
  - id: vehicle-shot-by-image
    intent: Create an AI vehicle shot from a product image
    question: Can I generate an AI product shot of a car from a photo I upload?
  - id: vehicle-segmentation
    intent: Segment a car image into parts
    question: Can I get separate masks for a car's wheels, windows and body?
  - id: vehicle-generate-reflections
    intent: Add realistic reflections to a car image
    question: Can I make a car's windows and body reflect a rainy or foggy scene?
  - id: vehicle-refine-tires
    intent: Add snow, mud or grass textures to car tires
    question: Can I make a car's tires look muddy or snowy?
  - id: vehicle-apply-effect
    intent: Add dust, snow, fog or lens flare to a car image
    question: Can I make a car look dusty or foggy?
  - id: vehicle-harmonize
    intent: Match a car image to a lighting preset
    question: Can I make a car image look like it was shot on a hot day or cold night?
  phrasing_ops: 7
  slug: bria-automotive-endpoints-api
- baseURL: https://engine.prod.bria-api.com/v2
  baseurl_source: declared
  description: Manage training datasets
  name: Bria Dataset API
  phrasing_intents:
  - id: create-dataset
    intent: Create a new training dataset
    question: How do I start a new dataset for training?
  - id: get-datasets
    intent: List all my tailored generation datasets
    question: Which fine-tuning datasets do I have for consistent visuals?
  - id: get-datasets-by-project
    intent: List datasets in a project
    question: What datasets belong to a particular project?
  - id: get-dataset-by-id
    intent: Get a training dataset
    question: What images and schema does one dataset contain?
  - id: update-dataset
    intent: Update a training dataset
    question: How do I change a dataset's name or schema?
  - id: delete-dataset
    intent: Delete a training dataset
    question: Does deleting a dataset also remove its images?
  - id: clone-dataset
    intent: Copy a training dataset
    question: Can I make a copy of a dataset to train a variation?
  - id: upload-image
    intent: Add one image to a dataset
    question: How do I upload a single image to a dataset?
  phrasing_ops: 18
  slug: bria-dataset-api
- baseURL: https://engine.prod.bria-api.com/v2
  baseurl_source: declared
  description: Tools for modifying video content (Erase, Upscale, Remove BG, Green Screen, Replace Background). REST async.
  name: Bria Editing Endpoints API
  phrasing_intents:
  - id: erase-object
    intent: Erase an object from a video
    question: How do I remove a person or object from a video by masking it out?
  - id: increase-resolution
    intent: Upscale a video to higher resolution
    question: Can I upscale a video to 8K?
  - id: remove-background
    intent: Remove the background from a video
    question: How do I remove the background from a video and keep the subject?
  - id: replace-background
    intent: Replace a video's background with an image or video
    question: How do I put a new background image behind a person in a video?
  - id: green-screen
    intent: Turn a video into a green screen
    question: How do I turn a video into a chroma-key green screen?
  phrasing_ops: 5
  slug: bria-editing-endpoints-api
- baseURL: https://engine.prod.bria-api.com/v1
  baseurl_source: contract
  description: The Endpoints API from Bria — 15 operation(s) for endpoints.
  name: Bria Endpoints API
  phrasing_intents:
  - id: generate-ads
    intent: Generate branded ads from a template
    question: How do I generate a series of ads with the same branding and style?
  - id: get-brands
    intent: List my private ad brands
    question: What private brands do I have registered for ad generation?
  - id: get-templates
    intent: List my private ad templates
    question: What private templates are available for ad generation?
  - id: getAdsTemplatesByTemplateId
    intent: Get details of one private ad template
    question: How do I inspect a private template I created?
  - id: get-caption
    intent: Caption an image
    question: Can Bria describe what is in a photo?
  - id: search
    intent: Search my image gallery by text
    question: Can I find images in my gallery with a text query?
  - id: search-similar-images
    intent: Find images similar to a visual
    question: Can I find images similar to one I already onboarded?
  - id: image-generate
    intent: Generate an image from a prompt
    question: How do I generate a photorealistic image from a text prompt?
  phrasing_ops: 15
  slug: bria-endpoints-api
- baseURL: https://engine.prod.bria-api.com
  baseurl_source: contract
  description: The Image Attribution API from Bria — 2 operation(s) for image attribution.
  name: Bria Image Attribution API
  phrasing_intents:
  - id: postAttributionByImage
    intent: Attribute an image to its source
    question: How do I find out which image was used to generate an AI output?
  - id: postAttributionByEmbedding
    intent: Attribute an image from its embedding
    question: Can I send image embeddings instead of the image itself for attribution?
  phrasing_ops: 2
  slug: bria-image-attribution-api
- baseURL: https://engine.prod.bria-api.com/v2
  baseurl_source: declared
  description: Generate images using tailored models
  name: Bria Image Generation API
  phrasing_intents:
  - id: image-generate-tailored
    intent: Generate an image with a tailored model
    question: How do I generate a photo that matches my trained visual identity?
  - id: structured-prompt-generate-tailored
    intent: Create a structured prompt for a tailored model
    question: Can I get a JSON structured prompt before generating an image with a tailored model?
  phrasing_ops: 2
  slug: bria-image-generation-api
- baseURL: https://engine.prod.bria-api.com/v2
  baseurl_source: declared
  description: Tools for generating segmentation masks (by prompt, by key points, foreground). REST async.
  name: Bria Masking Endpoints API
  phrasing_intents:
  - id: mask-by-prompt
    intent: Generate a segmentation mask from a text prompt
    question: How do I generate a segmentation mask video from a text prompt?
  - id: mask-by-key-points
    intent: Generate a segmentation mask from key points
    question: Can I draw a mask around an object by giving its coordinates?
  - id: foreground-mask
    intent: Generate a foreground mask for a video
    question: How do I separate the foreground from the background in a video?
  phrasing_ops: 3
  slug: bria-masking-endpoints-api
- baseURL: https://engine.prod.bria-api.com/v2
  baseurl_source: declared
  description: Manage and train models
  name: Bria Model API
  phrasing_intents:
  - id: create-model
    intent: Create a tailored generation model
    question: How do I train a new tailored generation model from a dataset?
  - id: get-models
    intent: List all tailored generation models
    question: Which tailored generation models do I have across my account?
  - id: get-models-by-project
    intent: List models in a project
    question: What models belong to a particular project?
  - id: get-model
    intent: Get a tailored generation model
    question: How do I see the full details of one tailored generation model?
  - id: update-model
    intent: Rename or redescribe a model
    question: Can I rename a tailored generation model after creating it?
  - id: delete-model
    intent: Delete a tailored generation model
    question: How do I delete a tailored generation model I no longer use?
  - id: start-training
    intent: Start training a tailored generation model
    question: How long does training a tailored generation model take?
  - id: stop-training
    intent: Stop a model's training
    question: Can I stop a model's training early?
  phrasing_ops: 12
  slug: bria-model-api
- baseURL: https://engine.prod.bria-api.com/v1
  baseurl_source: contract
  description: The Product Endpoints API from Bria — 9 operation(s) for product endpoints.
  name: Bria Product Endpoints API
  phrasing_intents:
  - id: product-cutout
    intent: Create a product cutout from an image
    question: How do I remove the background from a product photo and crop it tightly around the item?
  - id: product-packshot
    intent: Create a professional pack shot on a seamless background
    question: How do I turn a product photo into a professional 2000x2000 pack shot?
  - id: product-shadow
    intent: Add a shadow to a product cutout
    question: How do I add a soft shadow beneath a product cutout?
  - id: product-lifestyle-shot-by-text
    intent: Place a product in a scene described by text
    question: How do I put a product into a scene described in words?
  - id: product-lifestyle-shot-by-image
    intent: Place a product in a scene guided by a reference image
    question: How do I place a product into a scene using a reference image?
  - id: product-integrate
    intent: Embed products into a predefined scene at coordinates
    question: How do I place a product into a specific spot in a scene at precise coordinates?
  - id: product-cutout-v2
    intent: Create a tight product cutout (v2)
    question: How do I create a clean product cutout from any image with the v2 endpoint?
  - id: consistent-product-shots
    intent: Create consistent product shots (coming soon)
    question: How do I generate a batch of product shots that all match the same scene?
  phrasing_ops: 9
  slug: bria-product-endpoints-api
- baseURL: https://engine.prod.bria-api.com/v2
  baseurl_source: declared
  description: Manage your projects
  name: Bria Project API
  phrasing_intents:
  - id: create-project
    intent: Create a tailored generation project
    question: How do I start a new tailored generation project?
  - id: get-projects
    intent: List all tailored generation projects
    question: Which tailored generation projects does my organization have?
  - id: get-project-by-id
    intent: Get a tailored generation project
    question: What are the details of one tailored generation project?
  - id: update-project
    intent: Update a tailored generation project
    question: Can I rename or redescribe an existing tailored generation project?
  - id: delete-project
    intent: Delete a tailored generation project
    question: How do I permanently delete a tailored generation project?
  phrasing_ops: 5
  slug: bria-project-api
- baseURL: https://engine.prod.bria-api.com/v2
  baseurl_source: declared
  description: Endpoints that are part of BRIA API version 2.
  name: Bria v2 endpoints API
  phrasing_intents:
  - id: edit-image
    intent: Edit an image with a text instruction
    question: Can I change the sky in a photo by describing the new color?
  - id: generate-structured-instruction
    intent: Generate a JSON edit instruction from text
    question: Can I turn a plain-language edit instruction into a structured JSON instruction?
  - id: add-object-by-text
    intent: Add an object to an image with text
    question: Can I insert a new object into a photo by describing it?
  - id: replace-object-by-text
    intent: Replace an object in an image with text
    question: Can I swap one object in a photo for another with a text prompt?
  - id: erase-object-by-text
    intent: Erase an object from an image by name
    question: Can I remove a specific object from a photo by naming it?
  - id: blend-image
    intent: Blend an object into an image with text
    question: Can I place one object onto another object in a photo with a text command?
  - id: reseason
    intent: Change the season or weather of an image
    question: Can I turn a summer photo into a winter scene?
  - id: rewrite
    intent: Replace text in an image with new text
    question: Can I change the text on a sign in a photo to new words?
  phrasing_ops: 23
  slug: bria-v2-endpoints-api
- baseURL: https://engine.prod.bria-api.com
  baseurl_source: contract
  description: The Video Attribution API from Bria — 2 operation(s) for video attribution.
  name: Bria Video Attribution API
  phrasing_intents:
  - id: postAttributionByVideo
    intent: Attribute a video from a URL
    question: How do I attribute a video by its URL?
  - id: postAttributionByVideoEmbedding
    intent: Attribute a video from its embeddings
    question: Can I send video still and motion embeddings instead of the video?
  phrasing_ops: 2
  slug: bria-video-attribution-api
- baseURL: https://engine.prod.bria-api.com/v2
  baseurl_source: declared
  description: Image-to-Video capabilities
  name: Bria Video Generation API
  phrasing_intents:
  - id: generate-video-from-tailored-image
    intent: Generate a 5-second animation from a tailored image
    question: Can I turn a tailored model's image into a short animated video?
  phrasing_ops: 1
  slug: bria-video-generation-api
- baseURL: https://mcp.prod.bria-api.com/mcp
  baseurl_source: declared
  description: The FastAPI API from Bria — 1 operation(s) for fastapi.
  name: Bria Fast API
  phrasing_intents:
  - id: route_else__get
    intent: Get the root route
    question: What does the root path of the Fast API return?
  phrasing_ops: 1
  slug: bria-fastapi-api
- baseURL: https://mcp.prod.bria-api.com/mcp
  baseurl_source: declared
  description: The Health API from Bria — 2 operation(s) for health.
  name: Bria Health API
  phrasing_intents:
  - id: health_live_route_health_live_get
    intent: Check the live health endpoint
    question: Is the Bria Health service up right now?
  - id: health_ready_route_health_ready_get
    intent: Check readiness of the health endpoint
    question: Is the health service ready to serve requests?
  phrasing_ops: 2
  slug: bria-health-api
artifact_total: 48
asyncapis:
- description: ''
  name: Bria Webhooks
  slug: bria-webhooks
collections:
- collection_type: open
  name: Product Shot API Reference Automotive Endpoints API
  slug: open-bria-automotive-endpoints-api
- collection_type: open
  name: Tailored Generation API Reference Dataset API
  slug: open-bria-dataset-api
- collection_type: open
  name: Video API Reference Editing Endpoints API
  slug: open-bria-editing-endpoints-api
- collection_type: open
  name: Bria Endpoints API
  slug: open-bria-endpoints-api
- collection_type: open
  name: Bria Attribution Service API Reference Image Attribution API
  slug: open-bria-image-attribution-api
- collection_type: open
  name: Tailored Generation API Reference Image Generation API
  slug: open-bria-image-generation-api
- collection_type: open
  name: Video API Reference Masking Endpoints API
  slug: open-bria-masking-endpoints-api
- collection_type: open
  name: Tailored Generation API Reference Model API
  slug: open-bria-model-api
- collection_type: open
  name: Product Shot API Reference Product Endpoints API
  slug: open-bria-product-endpoints-api
- collection_type: open
  name: Tailored Generation API Reference Project API
  slug: open-bria-project-api
- collection_type: open
  name: Image Editing API Reference v2 endpoints API
  slug: open-bria-v2-endpoints-api
- collection_type: open
  name: Bria Attribution Service API Reference Video Attribution API
  slug: open-bria-video-attribution-api
- collection_type: open
  name: Tailored Generation API Reference Video Generation API
  slug: open-bria-video-generation-api
common:
- group: operate
  href: https://artifacts.apis.io/bria/rate-limits/bria-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bria-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bria/plans/bria-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bria-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/bria/capabilities/bria-capability-edges.yml
  title: Bria Business Capability Map
  type: CapabilityMap
  url: capabilities/bria-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/bria/overlays/bria-ad-generation-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bria-ad-generation-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://bria.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.bria.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bria.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bria.ai/image-generation/endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bria.ai/products-overview
- group: start
  title: ''
  type: SignUp
  url: https://platform.bria.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://bria.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bria.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bria.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://bria.ai/contact-us
- group: company
  title: ''
  type: Blog
  url: https://bria.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Bria-AI
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bria.ai/
- group: auth
  title: ''
  type: Compliance
  url: https://bria.ai/security-and-compliance
- group: auth
  href: https://artifacts.apis.io/bria/security/bria-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bria-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/bria/llms/bria-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bria-llms.txt
- group: agent
  href: https://artifacts.apis.io/bria/llms/bria-platform-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bria-platform-llms.txt
- group: build
  href: https://artifacts.apis.io/bria/packages/bria-packages.yml
  title: ''
  type: Packages
  url: packages/bria-packages.yml
- group: build
  href: https://artifacts.apis.io/bria/packages/bria-packages.yml
  title: ''
  type: SDKs
  url: packages/bria-packages.yml
- group: build
  href: https://artifacts.apis.io/bria/cli/bria-cli.yml
  title: ''
  type: CLI
  url: cli/bria-cli.yml
- group: design
  href: https://artifacts.apis.io/bria/components/bria-components.yml
  title: ''
  type: Components
  url: components/bria-components.yml
- group: auth
  href: https://artifacts.apis.io/bria/authentication/bria-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bria-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bria/scopes/bria-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bria-scopes.yml
- group: agent
  href: https://artifacts.apis.io/bria/well-known/bria-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bria-well-known.yml
- group: design
  href: https://artifacts.apis.io/bria/conventions/bria-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bria-conventions.yml
- group: design
  href: https://artifacts.apis.io/bria/errors/bria-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bria-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bria/lifecycle/bria-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bria-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/bria/lifecycle/bria-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/bria-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bria/conformance/bria-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bria-conformance.yml
- group: design
  href: https://artifacts.apis.io/bria/data-model/bria-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bria-data-model.yml
- group: start
  href: https://artifacts.apis.io/bria/sandbox/bria-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bria-sandbox.yml
- group: design
  href: https://artifacts.apis.io/bria/asyncapi/bria-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bria-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/bria/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/bria/agentic-access/bria-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bria-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bria/security/bria-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bria-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/bria/terms/bria-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bria-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bria/privacy/bria-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bria-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bria/compliance/bria-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bria-compliance.yml
- group: other
  href: https://artifacts.apis.io/bria/eligibility/bria-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bria-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bria/ai-preferences/bria-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bria-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bria/data-license/bria-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bria-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bria-ai/bria-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bria-ai/cursor-plugin
created: '2026-08-08'
description: 'Bria is an enterprise visual generative AI platform that exposes image generation, image editing, video editing, product-shot and automotive imagery, tailored (fine-tuned) model training, ads generation and content attribution as production REST APIs on engine.prod.bria-api.com. Its models are trained exclusively on licensed data from partners such as Getty Images, Alamy and Envato, and outputs carry commercial licensing and IP indemnification. The v2 API is asynchronous by default: endpoints return a request_id plus a status_url for polling, with signed webhook delivery as the production alternative. Bria publishes ten OpenAPI 3.0 descriptions, a hosted MCP server at mcp.prod.bria-api.com, first-party Agent Skills for coding agents, a Python SDK, ComfyUI/Photoshop/Figma/Nuke/Houdini/OBS integrations, and an llms.txt index on both its documentation and platform hosts.'
finops:
- has_sources: true
  method: derived
  name: Bria Finops
  primary_unit: image
  service_category: ''
  slug: bria-finops
  template: false
image: https://cdn.sanity.io/images/zppcnj0l/production/315c9e01bd4534858413ec77d68e9130e9e86b17-1270x240.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.prod.bria-api.com over HTTP.
  name: Bria MCP Server
  slug: bria
modified: '2026-08-08'
name: Bria
nav: Providers
network: true
overview: 'Bria publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Automotive Endpoints API, Dataset API, Editing Endpoints API, and 13 more. Tagged areas include Artificial Intelligence, Generative AI, Image, Image Generation, and Image Editing.


  The Bria catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Bria''s developer surface includes documentation, API reference, getting-started guide, signup flow, pricing, support, engineering blog, and 40 more developer resources.'
plans:
- name: Bria Plans Pricing
  plan_count: 12
  slug: bria-plans-pricing
- name: Bria Price Estimates
  plan_count: 0
  slug: bria-price-estimates
random_paper: 14
rate_limits:
- limit_count: 3
  name: Bria Rate Limits
  slug: bria-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Bria API Rules
  rule_count: 53
  severity_counts:
    error: 31
    hint: 0
    info: 7
    warn: 15
  slug: bria-rules
scopes:
- name: Bria Scopes
  scope_count: 3
  slug: bria-scopes
  summary_line: 3 scopes · authorizationCode/deviceCode
score:
  band: exemplar
  composite: 67.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.06
      facet: regulatory
      mean: 17.9
      score: 38.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.56
  coverage:
    artifact_dirs: 44
    catalog_earned: 71.5
    catalog_earned_first_party: 24.0
    catalog_gap: 43.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 55.0
    developer_ergonomics: 76.7
    discoverability: 80.0
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 67.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 86.7
      derived: 0
      marker_coverage: 13.3
      total: 15
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 38.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bria/bria-2026-08-17T080703.png
security:
- kind: authentication
  name: Bria Authentication
  slug: bria-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Bria Domain Security
  slug: bria-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Bria Trust Center
  slug: bria-trust-center
  summary_line: SOC 2, ISO 27001, C2PA
skill_count: 7
skills:
- name: bria-ai
  slug: bria-bria-ai
  url: https://artifacts.apis.io/bria/skills/bria-bria-ai.md
- name: image-utils
  slug: bria-image-utils
  url: https://artifacts.apis.io/bria/skills/bria-image-utils.md
- name: bria-product-shot-pipeline
  slug: bria-product-shot-pipeline
  url: https://artifacts.apis.io/bria/skills/bria-product-shot-pipeline.md
- name: remove-background
  slug: bria-remove-background
  url: https://artifacts.apis.io/bria/skills/bria-remove-background.md
- name: bria-tailored-model-training
  slug: bria-tailored-model-training
  url: https://artifacts.apis.io/bria/skills/bria-tailored-model-training.md
- name: vgl
  slug: bria-vgl
  url: https://artifacts.apis.io/bria/skills/bria-vgl.md
- name: video-remove-background
  slug: bria-video-remove-background
  url: https://artifacts.apis.io/bria/skills/bria-video-remove-background.md
slug: bria
tags:
- Artificial Intelligence
- Generative AI
- Image
- Image Generation
- Image Editing
- Video
- Machine Learning
- Media
- Content
- Agents
- MCP
website: https://bria.ai/
---
