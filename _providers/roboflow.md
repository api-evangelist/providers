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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: true
    oss_license_coverage: most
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
  score: 58.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 0
  name: Roboflow Agentic Access
  operation_count: 39
  slug: roboflow-agentic-access
  summary_line: 39 operations · 30 acting
api_count: 1
apis:
- description: The authoritative management interface to the Roboflow platform — workspaces, projects, dataset versions, image upload and annotation, training jobs, model evaluations, Workflows, folders, vision even
  name: Roboflow REST API
  slug: rest
- description: Roboflow's hosted, remote Model Context Protocol server. Exposes 67 tools across agent chat, projects, images, annotation, batches, dataset versions, model training, model evaluations, Workflows, edge
  name: Roboflow MCP Server
  slug: mcp
- baseURL: https://serverless.roboflow.com
  baseurl_source: declared
  description: The Clip API from Roboflow — 3 operation(s) for clip.
  name: Roboflow Clip API
  phrasing_intents:
  - id: clip_embed_image_clip_embed_image_post
    intent: Embed an image with CLIP
    question: How do I get a vector embedding of an image with CLIP?
  - id: clip_embed_text_clip_embed_text_post
    intent: Embed text with CLIP
    question: How do I turn a caption into a vector with CLIP?
  - id: clip_compare_clip_compare_post
    intent: Compare text and image with CLIP
    question: How do I measure how similar a prompt is to an image?
  phrasing_ops: 3
  slug: roboflow-clip-api
- baseURL: https://serverless.roboflow.com
  baseurl_source: declared
  description: The Dashboard.html API from Roboflow — 1 operation(s) for dashboard.html.
  name: Roboflow Dashboard.html API
  phrasing_intents:
  - id: dashboard_guard_dashboard_html_get
    intent: Open the Roboflow inference server dashboard
    question: How do I open the Roboflow inference server dashboard?
  - id: dashboard_guard_dashboard_html_head
    intent: Check the dashboard page exists
    question: Can I check the dashboard page is reachable without downloading it?
  phrasing_ops: 2
  slug: roboflow-dashboard-html-api
- baseURL: https://serverless.roboflow.com
  baseurl_source: declared
  description: The Doctr API from Roboflow — 1 operation(s) for doctr.
  name: Roboflow Doctr API
  phrasing_intents:
  - id: doctr_retrieve_text_doctr_ocr_post
    intent: Extract text from an image with DocTR OCR
    question: How do I run DocTR OCR on an image to extract text?
  phrasing_ops: 1
  slug: roboflow-doctr-api
- baseURL: https://serverless.roboflow.com
  baseurl_source: declared
  description: The Easy Ocr API from Roboflow — 1 operation(s) for easy ocr.
  name: Roboflow Easy Ocr API
  phrasing_intents:
  - id: easy_ocr_retrieve_text_easy_ocr_ocr_post
    intent: Extract text from an image with EasyOCR
    question: How do I read text out of an image with EasyOCR?
  phrasing_ops: 1
  slug: roboflow-easy-ocr-api
- baseURL: https://serverless.roboflow.com
  baseurl_source: declared
  description: The Gaze API from Roboflow — 1 operation(s) for gaze.
  name: Roboflow Gaze API
  phrasing_intents:
  - id: gaze_detection_deprecated_gaze_gaze_detection_post
    intent: Use gaze detection (deprecated)
    question: Is the gaze detection endpoint still available?
  phrasing_ops: 1
  slug: roboflow-gaze-api
- baseURL: https://serverless.roboflow.com
  baseurl_source: declared
  description: The Grounding Dino API from Roboflow — 1 operation(s) for grounding dino.
  name: Roboflow Grounding Dino API
  phrasing_intents:
  - id: grounding_dino_infer_grounding_dino_infer_post
    intent: Run zero-shot object detection on an image
    question: How do I detect objects in an image with a text prompt using Grounding DINO?
  phrasing_ops: 1
  slug: roboflow-grounding-dino-api
- baseURL: https://serverless.roboflow.com
  baseurl_source: declared
  description: The Healthz API from Roboflow — 1 operation(s) for healthz.
  name: Roboflow Healthz API
  phrasing_intents:
  - id: healthz_healthz_get
    intent: Check the inference server health
    question: Is the Roboflow inference server up?
  phrasing_ops: 1
  slug: roboflow-healthz-api
- baseURL: https://serverless.roboflow.com
  baseurl_source: declared
  description: The Infer API from Roboflow — 4 operation(s) for infer.
  name: Roboflow Infer API
  phrasing_intents:
  - id: infer_lmm_infer_lmm_post
    intent: Run multimodal inference on a model
    question: How do I ask a multimodal model to describe an image?
  - id: infer_lmm_with_model_id_infer_lmm__model_id__post
    intent: Run multimodal inference with model ID in the path
    question: Can I pass the model ID in the URL path for multimodal inference?
  - id: depth_estimation_infer_depth_estimation_post
    intent: Generate a depth map from an image
    question: How do I generate a depth map from a photo?
  - id: depth_estimation_with_model_id_infer_depth_estimation__model_id__post
    intent: Generate a depth map with model ID in the path
    question: Can I pass the depth model ID in the URL path?
  phrasing_ops: 4
  slug: roboflow-infer-api
- baseURL: https://serverless.roboflow.com
  baseurl_source: declared
  description: The Info API from Roboflow — 1 operation(s) for info.
  name: Roboflow Info API
  phrasing_intents:
  - id: root_info_get
    intent: Get the inference server name and version
    question: Which Roboflow inference server am I connected to and what version is it running?
  phrasing_ops: 1
  slug: roboflow-info-api
- baseURL: https://serverless.roboflow.com
  baseurl_source: declared
  description: The Initialise Webrtc Worker API from Roboflow — 1 operation(s) for initialise webrtc worker.
  name: Roboflow Initialise Webrtc Worker API
  phrasing_intents:
  - id: initialise_webrtc_worker_initialise_webrtc_worker_post
    intent: Start a WebRTC video stream with a model
    question: How do I stream video from a camera over WebRTC and run a model on it?
  phrasing_ops: 1
  slug: roboflow-initialise-webrtc-worker-api
- baseURL: https://serverless.roboflow.com
  baseurl_source: declared
  description: The Logs API from Roboflow — 1 operation(s) for logs.
  name: Roboflow Logs API
  phrasing_intents:
  - id: get_logs_logs_get
    intent: Get recent application logs
    question: How do I see recent application logs for debugging?
  phrasing_ops: 1
  slug: roboflow-logs-api
- baseURL: https://serverless.roboflow.com
  baseurl_source: declared
  description: The Metrics API from Roboflow — 1 operation(s) for metrics.
  name: Roboflow Metrics API
  phrasing_intents:
  - id: metrics_metrics_get
    intent: Get Prometheus metrics
    question: Where can I scrape Prometheus metrics from my Roboflow inference server?
  phrasing_ops: 1
  slug: roboflow-metrics-api
- baseURL: https://serverless.roboflow.com
  baseurl_source: declared
  description: The Model API from Roboflow — 1 operation(s) for model.
  name: Roboflow Model API
  phrasing_intents:
  - id: registry_model_registry_get
    intent: List loaded models
    question: Which models are loaded on my Roboflow inference server?
  phrasing_ops: 1
  slug: roboflow-model-api
- baseURL: https://serverless.roboflow.com
  baseurl_source: declared
  description: The Ocr API from Roboflow — 2 operation(s) for ocr.
  name: Roboflow Ocr API
  phrasing_intents:
  - id: trocr_retrieve_text_ocr_trocr_post
    intent: Extract text from an image with TrOCR
    question: Can I run TrOCR on an image to get its text?
  - id: pp_ocr_retrieve_text_ocr_pp_ocr_post
    intent: Extract text from an image with PP-OCR
    question: Can I run PP-OCR on an image to get its text?
  phrasing_ops: 2
  slug: roboflow-ocr-api
- baseURL: https://serverless.roboflow.com
  baseurl_source: declared
  description: The Owlv2 API from Roboflow — 1 operation(s) for owlv2.
  name: Roboflow Owlv2 API
  phrasing_intents:
  - id: owlv2_infer_owlv2_infer_post
    intent: Run few-shot object detection with OwlV2
    question: How do I run few-shot object detection on an image with OwlV2?
  phrasing_ops: 1
  slug: roboflow-owlv2-api
- baseURL: https://serverless.roboflow.com
  baseurl_source: declared
  description: The Perception Encoder API from Roboflow — 3 operation(s) for perception encoder.
  name: Roboflow Perception Encoder API
  phrasing_intents:
  - id: pe_embed_image_perception_encoder_embed_image_post
    intent: Embed an image with the perception encoder
    question: How do I get a vector embedding of an image with the perception encoder?
  - id: pe_embed_text_perception_encoder_embed_text_post
    intent: Embed text with the perception encoder
    question: How do I turn a text prompt into a vector with the perception encoder?
  - id: pe_compare_perception_encoder_compare_post
    intent: Compare text and image embeddings
    question: How do I compute a similarity score between a text prompt and an image?
  phrasing_ops: 3
  slug: roboflow-perception-encoder-api
- baseURL: https://serverless.roboflow.com
  baseurl_source: declared
  description: The Readiness API from Roboflow — 1 operation(s) for readiness.
  name: Roboflow Readiness API
  phrasing_intents:
  - id: readiness_readiness_get
    intent: Check the inference server readiness probe
    question: Is the Roboflow inference server ready for traffic?
  phrasing_ops: 1
  slug: roboflow-readiness-api
- baseURL: https://serverless.roboflow.com
  baseurl_source: declared
  description: The Roboflow Inference Server API from Roboflow — 1 operation(s) for roboflow inference server.
  name: Roboflow Inference Server API
  phrasing_intents:
  - id: legacy_infer_from_request__dataset_id___version_id__post
    intent: Run inference on an image with the legacy POST endpoint
    question: Can I POST an image to a model and get predictions back as JSON?
  - id: legacy_infer_from_request__dataset_id___version_id__get
    intent: Run inference on an image with the legacy GET endpoint
    question: Can I send an image URL to a Roboflow model and get predictions back as JSON?
  phrasing_ops: 2
  slug: roboflow-roboflow-inference-server-api
- baseURL: https://serverless.roboflow.com
  baseurl_source: declared
  description: The Sam API from Roboflow — 2 operation(s) for sam.
  name: Roboflow Sam API
  phrasing_intents:
  - id: sam_embed_image_sam_embed_image_post
    intent: Get image embeddings with Segment Anything
    question: How do I get vector embeddings for an image with Segment Anything?
  - id: sam_segment_image_sam_segment_image_post
    intent: Segment an image with Segment Anything
    question: How do I segment an object in an image with Segment Anything?
  phrasing_ops: 2
  slug: roboflow-sam-api
- baseURL: https://serverless.roboflow.com
  baseurl_source: declared
  description: The Sam2 API from Roboflow — 2 operation(s) for sam2.
  name: Roboflow Sam2 API
  phrasing_intents:
  - id: sam2_embed_image_sam2_embed_image_post
    intent: Embed an image with SAM2
    question: How do I get an embedding vector for an image with Segment Anything 2?
  - id: sam2_segment_image_sam2_segment_image_post
    intent: Segment objects in an image with SAM2
    question: How do I segment objects in an image with Segment Anything 2?
  phrasing_ops: 2
  slug: roboflow-sam2-api
- baseURL: https://serverless.roboflow.com
  baseurl_source: declared
  description: The Sam3 3d API from Roboflow — 1 operation(s) for sam3 3d.
  name: Roboflow Sam3 3d API
  phrasing_intents:
  - id: sam3_3d_infer_sam3_3d_infer_post
    intent: Generate 3D meshes from a 2D image and mask
    question: How do I turn a 2D image and mask into a 3D mesh with SAM3 3D?
  phrasing_ops: 1
  slug: roboflow-sam3-3d-api
- baseURL: https://serverless.roboflow.com
  baseurl_source: declared
  description: The Sam3 API from Roboflow — 3 operation(s) for sam3.
  name: Roboflow Sam3 API
  phrasing_intents:
  - id: sam3_embed_image_sam3_embed_image_post
    intent: Get embedding vectors for an image
    question: How do I get embedding vectors for an image to use in a multimodal search?
  - id: sam3_segment_image_sam3_concept_segment_post
    intent: Segment an image by text prompts
    question: How do I segment an image into regions matching a text prompt?
  - id: sam3_visual_segment_sam3_visual_segment_post
    intent: Segment an image with visual prompts
    question: How do I segment an image using click or box prompts drawn on it?
  phrasing_ops: 3
  slug: roboflow-sam3-api
- baseURL: https://serverless.roboflow.com
  baseurl_source: declared
  description: The Webrtc API from Roboflow — 2 operation(s) for webrtc.
  name: Roboflow Webrtc API
  phrasing_intents:
  - id: webrtc_session_heartbeat_webrtc_session_heartbeat_post
    intent: Send a heartbeat for an active WebRTC session
    question: How do I keep my WebRTC session alive so it isn't removed from the quota count?
  - id: webrtc_session_end_webrtc_session_heartbeat_end_post
    intent: End a WebRTC session and free its quota slot
    question: How do I free a WebRTC quota slot immediately?
  phrasing_ops: 2
  slug: roboflow-webrtc-api
- baseURL: https://serverless.roboflow.com
  baseurl_source: declared
  description: The Yolo World API from Roboflow — 1 operation(s) for yolo world.
  name: Roboflow Yolo World API
  phrasing_intents:
  - id: yolo_world_infer_yolo_world_infer_post
    intent: Detect objects by text prompt with YOLO-World
    question: How do I detect objects in an image using a text prompt with YOLO-World?
  phrasing_ops: 1
  slug: roboflow-yolo-world-api
artifact_total: 71
collections:
- collection_type: open
  name: Roboflow Inference Server Clip API
  slug: open-roboflow-clip-api
- collection_type: open
  name: Roboflow Inference Server Dashboard.html API
  slug: open-roboflow-dashboard-html-api
- collection_type: open
  name: Roboflow Inference Server Doctr API
  slug: open-roboflow-doctr-api
- collection_type: open
  name: Roboflow Inference Server Easy Ocr API
  slug: open-roboflow-easy-ocr-api
- collection_type: open
  name: Roboflow Inference Server Gaze API
  slug: open-roboflow-gaze-api
- collection_type: open
  name: Roboflow Inference Server Grounding Dino API
  slug: open-roboflow-grounding-dino-api
- collection_type: open
  name: Roboflow Inference Server Healthz API
  slug: open-roboflow-healthz-api
- collection_type: open
  name: Roboflow Inference Server Infer API
  slug: open-roboflow-infer-api
- collection_type: open
  name: Roboflow Inference Server
  slug: open-roboflow-inference
- collection_type: open
  name: Roboflow Inference Server Info API
  slug: open-roboflow-info-api
- collection_type: open
  name: Roboflow Inference Server Initialise Webrtc Worker API
  slug: open-roboflow-initialise-webrtc-worker-api
- collection_type: open
  name: Roboflow Inference Server Logs API
  slug: open-roboflow-logs-api
- collection_type: open
  name: Roboflow Inference Server Metrics API
  slug: open-roboflow-metrics-api
- collection_type: open
  name: Roboflow Inference Server Model API
  slug: open-roboflow-model-api
- collection_type: open
  name: Roboflow Inference Server Ocr API
  slug: open-roboflow-ocr-api
- collection_type: open
  name: Roboflow Inference Server Owlv2 API
  slug: open-roboflow-owlv2-api
- collection_type: open
  name: Roboflow Inference Server Perception Encoder API
  slug: open-roboflow-perception-encoder-api
- collection_type: open
  name: Roboflow Inference Server Readiness API
  slug: open-roboflow-readiness-api
- collection_type: open
  name: Roboflow Inference Server API
  slug: open-roboflow-roboflow-inference-server-api
- collection_type: open
  name: Roboflow Inference Server Sam API
  slug: open-roboflow-sam-api
- collection_type: open
  name: Roboflow Inference Server Sam2 API
  slug: open-roboflow-sam2-api
- collection_type: open
  name: Roboflow Inference Server Sam3 3d API
  slug: open-roboflow-sam3-3d-api
- collection_type: open
  name: Roboflow Inference Server Sam3 API
  slug: open-roboflow-sam3-api
- collection_type: open
  name: Roboflow Inference Server Webrtc API
  slug: open-roboflow-webrtc-api
- collection_type: open
  name: Roboflow Inference Server Yolo World API
  slug: open-roboflow-yolo-world-api
common:
- group: commercial
  href: https://artifacts.apis.io/roboflow/plans/roboflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/roboflow-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/roboflow/capabilities/roboflow-capability-edges.yml
  title: Roboflow Business Capability Map
  type: CapabilityMap
  url: capabilities/roboflow-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/roboflow/overlays/roboflow-inference-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/roboflow-inference-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/roboflow/security/roboflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roboflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://roboflow.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.roboflow.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.roboflow.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.roboflow.com/reference/platform/rest-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.roboflow.com/guides/model-training
- group: operate
  title: ''
  type: Support
  url: https://docs.roboflow.com/platform/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.roboflow.com/
- group: operate
  title: ''
  type: Community
  url: https://discuss.roboflow.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.roboflow.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/roboflow
- group: commercial
  title: ''
  type: Pricing
  url: https://roboflow.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.roboflow.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://roboflow.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://roboflow.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.roboflow.com/
- group: operate
  href: https://artifacts.apis.io/roboflow/changelog/roboflow-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/roboflow-changelog.yml
- group: design
  href: https://artifacts.apis.io/roboflow/lifecycle/roboflow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/roboflow-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/roboflow/authentication/roboflow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/roboflow-authentication.yml
- group: auth
  href: https://artifacts.apis.io/roboflow/scopes/roboflow-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/roboflow-scopes.yml
- group: agent
  href: https://artifacts.apis.io/roboflow/well-known/roboflow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/roboflow-well-known.yml
- group: build
  href: https://artifacts.apis.io/roboflow/packages/roboflow-packages.yml
  title: ''
  type: Packages
  url: packages/roboflow-packages.yml
- group: build
  href: https://artifacts.apis.io/roboflow/packages/roboflow-packages.yml
  title: ''
  type: SDKs
  url: packages/roboflow-packages.yml
- group: build
  href: https://artifacts.apis.io/roboflow/cli/roboflow-cli.yml
  title: ''
  type: CLI
  url: cli/roboflow-cli.yml
- group: agent
  href: https://artifacts.apis.io/roboflow/llms/roboflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roboflow-llms.txt
- group: design
  href: https://artifacts.apis.io/roboflow/conventions/roboflow-conventions.yml
  title: ''
  type: Conventions
  url: conventions/roboflow-conventions.yml
- group: design
  href: https://artifacts.apis.io/roboflow/errors/roboflow-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/roboflow-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/roboflow/rate-limits/roboflow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/roboflow-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/roboflow/conformance/roboflow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/roboflow-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://roboflow.com/security
- group: auth
  href: https://artifacts.apis.io/roboflow/security/roboflow-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/roboflow-trust-center.yml
- group: design
  href: https://artifacts.apis.io/roboflow/data-model/roboflow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/roboflow-data-model.yml
- group: agent
  href: https://artifacts.apis.io/roboflow/agentic-access/roboflow-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/roboflow-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/roboflow/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/roboflow/terms/roboflow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/roboflow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/roboflow/privacy/roboflow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/roboflow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/roboflow/eligibility/roboflow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/roboflow-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/roboflow/ai-preferences/roboflow-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/roboflow-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/roboflow/data-license/roboflow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/roboflow-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/roboflow/computer-vision-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/roboflow/inference
created: '2026-08-02'
description: Roboflow is a computer vision platform used by over one million engineers to annotate images, train custom models, and deploy them to production from the cloud to the edge. The platform spans dataset management and AI-assisted labeling, model training (RF-DETR, YOLO and NAS architectures), evaluation with mAP and confusion-matrix analysis, and low-code Workflows that compose models with logic and visualization into deployable pipelines. Deployment options include a serverless hosted inference API, dedicated deployments, batch processing, self-hosted Docker inference servers, in-browser inference, and managed edge devices. Roboflow Universe publishes a large open library of community datasets and models. Developers reach the platform through a REST API, a Python SDK and CLI, an OpenAPI-described inference server, and a hosted OAuth-protected MCP server paired with first-party Agent Skills.
finops:
- has_sources: true
  method: derived
  name: Roboflow Finops
  primary_unit: credits
  service_category: ''
  slug: roboflow-finops
  template: false
image: https://cdn.prod.website-files.com/5f6bc60e665f54545a1e52a5/670954c541fe7e67c3d2cb01_og-logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.roboflow.com over HTTP; 67 tools listed.
  name: Roboflow MCP Server
  slug: roboflow
modified: '2026-09-16'
name: Roboflow
nav: Providers
network: true
overview: 'Roboflow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Clip API, Dashboard.html API, Doctr API, and 23 more. Tagged areas include Computer Vision, Machine Learning, Artificial Intelligence, Object Detection, and Image Annotation.


  The Roboflow catalog on APIs.io includes 1 Spectral governance ruleset.


  Roboflow''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 37 more developer resources.'
plans:
- name: Roboflow Plans Pricing
  plan_count: 13
  slug: roboflow-plans-pricing
- name: Roboflow Price Estimates
  plan_count: 0
  slug: roboflow-price-estimates
random_paper: 34
rate_limits:
- limit_count: 3
  name: Roboflow Rate Limits
  slug: roboflow-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Roboflow API Rules
  rule_count: 61
  severity_counts:
    error: 47
    hint: 0
    info: 4
    warn: 10
  slug: roboflow-rules
scopes:
- name: Roboflow Scopes
  scope_count: 67
  slug: roboflow-scopes
  summary_line: 67 scopes · authorizationCode
score:
  band: exemplar
  composite: 68.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.74
      facet: regulatory
      mean: 15.1
      score: 33.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.99
  coverage:
    artifact_dirs: 43
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 52.5
    developer_ergonomics: 79.1
    discoverability: 75.0
    operational_transparency: 66.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 68.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 24
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/roboflow/roboflow-2026-08-17T081621.png
security:
- kind: authentication
  name: Roboflow Authentication
  slug: roboflow-authentication
  summary_line: apiKey/http/oauth2/openIdConnect · 5 schemes
- kind: domain-security
  name: Roboflow Domain Security
  slug: roboflow-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Roboflow Trust Center
  slug: roboflow-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 9
skills:
- name: roboflow-api-reference
  slug: roboflow-api-reference
  url: https://artifacts.apis.io/roboflow/skills/roboflow-api-reference.md
- name: roboflow-cloud-storage
  slug: roboflow-cloud-storage
  url: https://artifacts.apis.io/roboflow/skills/roboflow-cloud-storage.md
- name: roboflow-custom-weights-upload
  slug: roboflow-custom-weights-upload
  url: https://artifacts.apis.io/roboflow/skills/roboflow-custom-weights-upload.md
- name: roboflow-data-management
  slug: roboflow-data-management
  url: https://artifacts.apis.io/roboflow/skills/roboflow-data-management.md
- name: roboflow-inference
  slug: roboflow-inference
  url: https://artifacts.apis.io/roboflow/skills/roboflow-inference.md
- name: roboflow-plans-and-pricing
  slug: roboflow-plans-and-pricing
  url: https://artifacts.apis.io/roboflow/skills/roboflow-plans-and-pricing.md
- name: roboflow-product-navigation
  slug: roboflow-product-navigation
  url: https://artifacts.apis.io/roboflow/skills/roboflow-product-navigation.md
- name: roboflow-training-and-evaluation
  slug: roboflow-training-and-evaluation
  url: https://artifacts.apis.io/roboflow/skills/roboflow-training-and-evaluation.md
- name: roboflow-universe
  slug: roboflow-universe
  url: https://artifacts.apis.io/roboflow/skills/roboflow-universe.md
slug: roboflow
tags:
- Computer Vision
- Machine Learning
- Artificial Intelligence
- Object Detection
- Image Annotation
- Model Training
- Inference
- MLOps
- Edge AI
- Datasets
website: https://roboflow.com
---
