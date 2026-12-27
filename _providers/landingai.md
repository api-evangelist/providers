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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://api.landing.ai
  baseurl_source: contract
  description: The Classes API from Landing.ai — 1 operation(s) for classes.
  name: Landing.ai Classes API
  phrasing_intents:
  - id: create_classes_v1_projects__project_id__classes_post
    intent: Add a class to a project
    question: How do I add a new defect class to a project?
  - id: get_classes_v1_projects__project_id__classes_get
    intent: List the classes in a project
    question: What defect classes are defined in my LandingLens project?
  phrasing_ops: 2
  slug: landingai-classes-api
- baseURL: https://api.landing.ai
  baseurl_source: contract
  description: The Deployment API from Landing.ai — 2 operation(s) for deployment.
  name: Landing.ai Deployment API
  phrasing_intents:
  - id: create_deployment_v1_projects__project_id__deployments_post
    intent: Create a model deployment
    question: How do I deploy a trained model so I can send it predictions?
  - id: get_deployments_v1_projects__project_id__deployments_get
    intent: List a project's deployments
    question: Which model deployments exist in my project?
  - id: update_deployment_v1_projects__project_id__deployments__deployment_id__put
    intent: Update a deployment's model or threshold
    question: How do I change the model a deployment runs?
  - id: get_single_deployment_v1_projects__project_id__deployments__deployment_id__get
    intent: Get one deployment
    question: What model and threshold does a specific deployment use?
  phrasing_ops: 4
  slug: landingai-deployment-api
- baseURL: https://api.ade.landing.ai
  baseurl_source: declared
  description: The Extract API from Landing.ai — 3 operation(s) for extract.
  name: Landing.ai Extract API
  phrasing_intents:
  - id: v2-extract_run_sync
    intent: Extract fields from parsed Markdown synchronously
    question: How do I pull specific fields out of parsed Markdown in one call?
  - id: v2-extract_create_job
    intent: Extract fields from parsed Markdown asynchronously
    question: How do I extract fields from parsed Markdown without waiting for the result?
  - id: v2-extract_list_jobs
    intent: List document extraction jobs
    question: Which document extractions have I run recently?
  - id: v2-extract_get_job
    intent: Get an async extract job's status and result
    question: Has my async extract job finished, and what did it return?
  phrasing_ops: 4
  slug: landingai-extract-api
- baseURL: https://api.landing.ai
  baseurl_source: contract
  description: The Image API from Landing.ai — 5 operation(s) for image.
  name: Landing.ai Image API
  phrasing_intents:
  - id: get_project_metadata_v1_projects__project_id__images__image_id__get
    intent: Get one image's metadata
    question: What metadata is stored on a single image in my project?
  - id: upload_image_v1_projects__project_id__images_post
    intent: Upload an image to a project
    question: How do I upload a new image into a LandingLens project?
  - id: append_metadata_to_media_list_v1_projects__project_id__images_metadata_post
    intent: Add metadata to several images
    question: Can I attach the same metadata to a batch of images in one call?
  - id: update_media_metadata_v1_projects__project_id__images__image_id__metadata_post
    intent: Replace an image's metadata
    question: How do I overwrite the metadata on one image?
  - id: append_tags_to_media_list_v1_projects__project_id__images_tags_post
    intent: Add tags to several images
    question: Can I tag a batch of images at once?
  phrasing_ops: 5
  slug: landingai-image-api
- baseURL: https://api.landing.ai
  baseurl_source: contract
  description: The Metadata API from Landing.ai — 2 operation(s) for metadata.
  name: Landing.ai Metadata API
  phrasing_intents:
  - id: get_project_metadata_v1_projects__project_id__metadata_get
    intent: Get a project's metadata
    question: What metadata is attached to a LandingLens project?
  - id: create_metadata_v1_projects__project_id__metadata_post
    intent: Create metadata on a project
    question: How do I add a new metadata field to a project?
  - id: update_metadata_v1_projects__project_id__metadata__metadata_id__post
    intent: Update a project metadata field
    question: How do I change the choices of an existing metadata field?
  phrasing_ops: 3
  slug: landingai-metadata-api
- baseURL: https://api.va.landing.ai
  baseurl_source: contract
  description: The Metrics API from Landing.ai — 1 operation(s) for metrics.
  name: Landing.ai Metrics API
  phrasing_intents:
  - id: metrics_metrics_get
    intent: Get Vision Tools usage metrics
    question: How much have my Vision Tools been used?
  phrasing_ops: 1
  slug: landingai-metrics-api
- baseURL: https://api.landing.ai
  baseurl_source: contract
  description: The Model API from Landing.ai — 3 operation(s) for model.
  name: Landing.ai Model API
  phrasing_intents:
  - id: get_models_v1_projects__project_id__models_get
    intent: List models in a project
    question: Which trained models exist in my LandingLens project?
  - id: get_single_model_v1_projects__project_id__models__model_id__get
    intent: Get a trained model
    question: What are the details of one trained model?
  - id: get_model_download_url_v1_projects__project_id__models__model_id__download_post
    intent: Get a trained model's download URL
    question: How do I download a trained model I built?
  phrasing_ops: 3
  slug: landingai-model-api
- baseURL: https://api.ade.landing.ai
  baseurl_source: declared
  description: The Parse API from Landing.ai — 3 operation(s) for parse.
  name: Landing.ai Parse API
  phrasing_intents:
  - id: parse_run_sync
    intent: Parse a document synchronously
    question: How do I get a PDF parsed into structured Markdown in one call?
  - id: parse_create_job
    intent: Start an asynchronous document parse
    question: How do I parse a large PDF without waiting for the result?
  - id: parse_list_jobs
    intent: List asynchronous parse jobs
    question: Which asynchronous document parsing jobs have I run?
  - id: parse_get_job
    intent: Check an asynchronous parse job
    question: Has my async parse job finished?
  phrasing_ops: 4
  slug: landingai-parse-api
- baseURL: https://api.landing.ai
  baseurl_source: contract
  description: The Project API from Landing.ai — 3 operation(s) for project.
  name: Landing.ai Project API
  phrasing_intents:
  - id: get_projects_v1_projects_get
    intent: List my LandingLens projects
    question: Which projects do I have in LandingLens?
  - id: create_project_v1_projects_post
    intent: Create a project
    question: How do I create a new project?
  - id: get_project_v1_projects__project_id__get
    intent: Get a project
    question: What are the details of one project?
  - id: update_active_project_v1_projects__project_id__active_put
    intent: Activate or deactivate a project
    question: How do I activate a project?
  phrasing_ops: 4
  slug: landingai-project-api
- baseURL: https://api.landing.ai
  baseurl_source: contract
  description: The Snapshot API from Landing.ai — 3 operation(s) for snapshot.
  name: Landing.ai Snapshot API
  phrasing_intents:
  - id: list_snapshots_v1_projects__project_id__dataset_snapshots_get
    intent: List dataset snapshots
    question: What snapshots exist in a project's dataset?
  - id: post_snapshot_export_v1_projects__project_id__dataset_snapshots__snapshot_version__export_post
    intent: Request a snapshot export
    question: How do I trigger a new export of a dataset snapshot?
  - id: get_snapshot_export_v1_projects__project_id__dataset_snapshots__snapshot_version__export_get
    intent: Get a snapshot export
    question: Where do I download a dataset snapshot export?
  - id: get_snapshot_metadata_v1_projects__project_id__dataset_snapshots__snapshot_version__metadata_get
    intent: Get a snapshot's metadata
    question: What metadata is stored for a dataset snapshot?
  phrasing_ops: 4
  slug: landingai-snapshot-api
- baseURL: https://api.landing.ai
  baseurl_source: contract
  description: The Tags API from Landing.ai — 2 operation(s) for tags.
  name: Landing.ai Tags API
  phrasing_intents:
  - id: get_project_tags_v1_projects__project_id__tags_get
    intent: List a project's tags
    question: What tags are defined in my LandingLens project?
  - id: create_project_tag_v1_projects__project_id__tags_post
    intent: Create a tag in a project
    question: How do I add a new label to a project?
  - id: update_project_tag_v1_projects__project_id__tags__tag_id__post
    intent: Rename a project tag
    question: How do I rename an existing label in a project?
  phrasing_ops: 3
  slug: landingai-tags-api
- baseURL: https://api.va.landing.ai
  baseurl_source: contract
  description: The Tools API from Landing.ai — 50 operation(s) for tools.
  name: Landing.ai Tools API
  phrasing_intents:
  - id: tool_agentic_doc_analysis_v1_tools_agentic_document_analysis_post
    intent: Parse a document with the legacy agentic document extractor
    question: How do I extract structured data from a PDF with the older agentic document analysis endpoint?
  - id: head_agentic_document_analysis_v1_tools_agentic_document_analysis_head
    intent: Check the agentic document analysis endpoint
    question: Is the legacy agentic document analysis endpoint up?
  - id: tool_markdown_to_jsonschema_v1_tools_markdown_schema_suggestion_post
    intent: Convert markdown to a JSON schema
    question: How do I turn a markdown document into a JSON schema?
  - id: tool_wsi_embedding_v1_tools_wsi_embedding_post
    intent: Generate a WSI embedding for a pathology patch
    question: How do I get a feature embedding for a whole slide image patch?
  - id: tool_qr_reader_v1_tools_qr_reader_post
    intent: Read QR codes from an image
    question: How do I extract the text encoded in a QR code?
  - id: tool_owlv2_v1_tools_owlv2_post
    intent: Detect objects in an image with OWL-ViT v2
    question: How do I detect a specific object in an image with OWL-ViT v2?
  - id: tool_depth_anything_v2_v1_tools_depth_anything_v2_post
    intent: Generate a depth map with Depth Anything V2
    question: How do I get a depth map from an image with Depth Anything V2?
  - id: tool_loca_v1_tools_loca_post
    intent: Analyze a region of an image with LOCA
    question: How do I analyze just a cropped region of an image with LOCA?
  phrasing_ops: 53
  slug: landingai-tools-api
- baseURL: https://api.landing.ai
  baseurl_source: contract
  description: The Training API from Landing.ai — 6 operation(s) for training.
  name: Landing.ai Training API
  phrasing_intents:
  - id: create_training_job_v1_projects__project_id__train_post
    intent: Start a training job
    question: How do I kick off a new training run for a project?
  - id: get_training_list_v1_projects__project_id__train_get
    intent: List training jobs in a project
    question: Which training jobs have run in my project?
  - id: get_training_status_v1_projects__project_id__train__training_id__status_get
    intent: Check a training job's status
    question: Is my training job finished yet?
  - id: get_train_archs_v1_projects__project_id__train_architectures_get
    intent: List training architectures
    question: Which neural network architectures can I train on?
  - id: auto_split_v1_projects__project_id__autosplit_post
    intent: Auto-split training data
    question: Can the API split my labeled training data automatically?
  - id: get_metrics_summary_for_all_splits_v1_projects__project_id__train__training_id__results_metrics_get
    intent: Get training metrics for all data splits
    question: What are the accuracy and precision scores for each data split?
  - id: get_confusion_matrix_for_all_splits_v1_projects__project_id__train__training_id__results_confusion_matrix_get
    intent: Get the confusion matrix for all splits
    question: What does the confusion matrix look like across all data splits?
  phrasing_ops: 7
  slug: landingai-training-api
artifact_total: 51
collections:
- collection_type: postman
  name: 'LandingAI Agentic Document Extraction (ADE) API v1: Parse, Extract, Classify, Split, Section Classes API'
  slug: postman-landingai-classes-api
- collection_type: postman
  name: 'LandingAI Agentic Document Extraction (ADE) API v1: Parse, Extract, Classify, Split, Section Classes Deployment API'
  slug: postman-landingai-deployment-api
- collection_type: postman
  name: 'LandingAI Agentic Document Extraction (ADE) API v1: Parse, , Classify, Split, Section Classes Extract API'
  slug: postman-landingai-extract-api
- collection_type: postman
  name: 'LandingAI Agentic Document Extraction (ADE) API v1: Parse, Extract, Classify, Split, Section Classes Image API'
  slug: postman-landingai-image-api
- collection_type: postman
  name: 'LandingAI Agentic Document Extraction (ADE) API v1: Parse, Extract, Classify, Split, Section Classes Metadata API'
  slug: postman-landingai-metadata-api
- collection_type: postman
  name: 'LandingAI Agentic Document Extraction (ADE) API v1: Parse, Extract, Classify, Split, Section Classes Metrics API'
  slug: postman-landingai-metrics-api
- collection_type: postman
  name: 'LandingAI Agentic Document Extraction (ADE) API v1: Parse, Extract, Classify, Split, Section Classes Model API'
  slug: postman-landingai-model-api
- collection_type: postman
  name: 'LandingAI Agentic Document Extraction (ADE) API v1: , Extract, Classify, Split, Section Classes Parse API'
  slug: postman-landingai-parse-api
- collection_type: postman
  name: 'LandingAI Agentic Document Extraction (ADE) API v1: Parse, Extract, Classify, Split, Section Classes Project API'
  slug: postman-landingai-project-api
- collection_type: postman
  name: 'LandingAI Agentic Document Extraction (ADE) API v1: Parse, Extract, Classify, Split, Section Classes Snapshot API'
  slug: postman-landingai-snapshot-api
- collection_type: postman
  name: 'LandingAI Agentic Document Extraction (ADE) API v1: Parse, Extract, Classify, Split, Section Classes Tags API'
  slug: postman-landingai-tags-api
- collection_type: postman
  name: 'LandingAI Agentic Document Extraction (ADE) API v1: Parse, Extract, Classify, Split, Section Classes Tools API'
  slug: postman-landingai-tools-api
- collection_type: postman
  name: 'LandingAI Agentic Document Extraction (ADE) API v1: Parse, Extract, Classify, Split, Section Classes Training API'
  slug: postman-landingai-training-api
- collection_type: open
  name: 'LandingAI Agentic Document Extraction (ADE) API v1: Parse, Extract, Classify, Split, Section Classes API'
  slug: open-landingai-classes-api
- collection_type: open
  name: 'LandingAI Agentic Document Extraction (ADE) API v1: Parse, Extract, Classify, Split, Section Classes Deployment API'
  slug: open-landingai-deployment-api
- collection_type: open
  name: 'LandingAI Agentic Document Extraction (ADE) API v1: Parse, , Classify, Split, Section Classes Extract API'
  slug: open-landingai-extract-api
- collection_type: open
  name: 'LandingAI Agentic Document Extraction (ADE) API v1: Parse, Extract, Classify, Split, Section Classes Image API'
  slug: open-landingai-image-api
- collection_type: open
  name: 'LandingAI Agentic Document Extraction (ADE) API v1: Parse, Extract, Classify, Split, Section Classes Metadata API'
  slug: open-landingai-metadata-api
- collection_type: open
  name: 'LandingAI Agentic Document Extraction (ADE) API v1: Parse, Extract, Classify, Split, Section Classes Metrics API'
  slug: open-landingai-metrics-api
- collection_type: open
  name: 'LandingAI Agentic Document Extraction (ADE) API v1: Parse, Extract, Classify, Split, Section Classes Model API'
  slug: open-landingai-model-api
- collection_type: open
  name: 'LandingAI Agentic Document Extraction (ADE) API v1: , Extract, Classify, Split, Section Classes Parse API'
  slug: open-landingai-parse-api
- collection_type: open
  name: 'LandingAI Agentic Document Extraction (ADE) API v1: Parse, Extract, Classify, Split, Section Classes Project API'
  slug: open-landingai-project-api
- collection_type: open
  name: 'LandingAI Agentic Document Extraction (ADE) API v1: Parse, Extract, Classify, Split, Section Classes Snapshot API'
  slug: open-landingai-snapshot-api
- collection_type: open
  name: 'LandingAI Agentic Document Extraction (ADE) API v1: Parse, Extract, Classify, Split, Section Classes Tags API'
  slug: open-landingai-tags-api
- collection_type: open
  name: 'LandingAI Agentic Document Extraction (ADE) API v1: Parse, Extract, Classify, Split, Section Classes Tools API'
  slug: open-landingai-tools-api
- collection_type: open
  name: 'LandingAI Agentic Document Extraction (ADE) API v1: Parse, Extract, Classify, Split, Section Classes Training API'
  slug: open-landingai-training-api
common:
- group: other
  href: https://artifacts.apis.io/landingai/capabilities/landingai-capability-edges.yml
  title: Landing.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/landingai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/landingai/overlays/landingai-ade-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/landingai-ade-v1-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/landingai/overview
- group: company
  title: ''
  type: Website
  url: https://landing.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.landing.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.landing.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.landing.ai/api-reference/parse/ade-parse
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.landing.ai/dpt3/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.landing.ai/support
- group: company
  title: ''
  type: Blog
  url: https://www.landing.ai/resources
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/landing-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://www.landing.ai/pricing-agentic-apis
- group: start
  title: ''
  type: SignUp
  url: https://ade.landing.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.landing.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.landing.ai/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.landing.ai/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.landing.ai/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.landing.ai/
- group: auth
  title: ''
  type: Security
  url: https://www.landing.ai/security-at-landingai
- group: start
  href: https://artifacts.apis.io/landingai/sandbox/landingai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/landingai-sandbox.yml
- group: build
  href: https://artifacts.apis.io/landingai/packages/landingai-packages.yml
  title: ''
  type: Packages
  url: packages/landingai-packages.yml
- group: build
  href: https://artifacts.apis.io/landingai/packages/landingai-packages.yml
  title: ''
  type: SDKs
  url: packages/landingai-packages.yml
- group: agent
  href: https://artifacts.apis.io/landingai/mcp/landingai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/landingai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/landingai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/landingai/llms/landingai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/landingai-llms.txt
- group: auth
  href: https://artifacts.apis.io/landingai/authentication/landingai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/landingai-authentication.yml
- group: design
  href: https://artifacts.apis.io/landingai/conventions/landingai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/landingai-conventions.yml
- group: design
  href: https://artifacts.apis.io/landingai/errors/landingai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/landingai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/landingai/lifecycle/landingai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/landingai-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.landing.ai/ade/ade-overview-legacy
- group: operate
  href: https://artifacts.apis.io/landingai/changelog/landingai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/landingai-changelog.yml
- group: design
  href: https://artifacts.apis.io/landingai/conformance/landingai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/landingai-conformance.yml
- group: design
  href: https://artifacts.apis.io/landingai/data-model/landingai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/landingai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/landingai/rate-limits/landingai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/landingai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/landingai/plans/landingai-plans.yml
  title: ''
  type: Plans
  url: plans/landingai-plans.yml
- group: agent
  href: https://artifacts.apis.io/landingai/well-known/landingai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/landingai-well-known.yml
- group: auth
  href: https://artifacts.apis.io/landingai/security/landingai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/landingai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/landingai/terms/landingai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/landingai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/landingai/privacy/landingai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/landingai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/landingai/compliance/landingai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/landingai-compliance.yml
- group: other
  href: https://artifacts.apis.io/landingai/eligibility/landingai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/landingai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/landingai/ai-preferences/landingai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/landingai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/landingai/data-license/landingai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/landingai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/landing-ai/ade-document-processing-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/landing-ai/ade-cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/landing-ai/ade-sample-projects
created: '2026-07-17'
description: 'LandingAI, founded by Andrew Ng, builds production AI for visual and document understanding. Its flagship product is Agentic Document Extraction (ADE), which converts real-world documents — PDFs, images, Office files and spreadsheets — into structured, auditable data. ADE exposes a family of REST APIs: Parse (document to reading-order Markdown plus hierarchical blocks with per-block visual grounding), Extract (schema-driven field extraction with character-span grounding back into the source), Build Extract Schema, and the preview Classify, Section and Split APIs, each available synchronously or as asynchronous Jobs for large files. The current generation runs on the DPT-3 document pre-trained transformer. LandingAI also operates LandingLens, a computer-vision platform API for creating projects, uploading images, defining classes, training models and deploying them to LandingAI-hosted cloud endpoints, plus a Vision Tools API surfacing OWLv2, Florence-2, SAM2, CountGD, Depth
  Anything, PaddleOCR and other vision models as HTTP tools. The company ships official Python and TypeScript ADE libraries, a hosted remote MCP server, published Agent Skills, an llms.txt agent surface, US and EU data residency, and SOC 2 Type II, HIPAA and GDPR compliance with a zero data retention option.'
finops:
- has_sources: true
  method: derived
  name: Landing.ai Finops
  primary_unit: credit
  service_category: ''
  slug: landingai-finops
  template: false
image: https://landing.ai/favicon.ico
layout: provider
mcp_servers:
- description: LandingAI publishes a hosted, remote MCP server for the ADE documentation surface. It is a streamable-HTTP MCP endpoint — a plain GET returns HTTP 405, which is the expected behavior for a POST-only M
  name: Landing.ai MCP Server
  slug: ade-docs
modified: '2026-07-19'
name: Landing.ai
nav: Providers
network: true
overview: 'Landing.ai publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Classes API, Deployment API, Extract API, and 10 more. Tagged areas include Company, Artificial Intelligence, Machine Learning, Document Extraction, and Document Processing.


  The Landing.ai catalog on APIs.io includes 1 Spectral governance ruleset.


  Landing.ai''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 39 more developer resources.'
plans:
- name: Landing.ai Plans
  plan_count: 3
  slug: landingai-plans
- name: Landing.ai Price Estimates
  plan_count: 0
  slug: landingai-price-estimates
random_paper: 15
rate_limits:
- limit_count: 4
  name: Landing.ai Rate Limits
  slug: landingai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Landing.ai API Rules
  rule_count: 57
  severity_counts:
    error: 45
    hint: 0
    info: 3
    warn: 9
  slug: landingai-rules
score:
  band: exemplar
  composite: 67.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.81
  coverage:
    artifact_dirs: 42
    catalog_earned: 71.5
    catalog_earned_first_party: 24.0
    catalog_gap: 43.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 53.5
    developer_ergonomics: 77.9
    discoverability: 76.7
    operational_transparency: 76.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 67.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 69.2
      total: 13
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/landingai/landingai-2026-07-25T224504.png
security:
- kind: authentication
  name: Landing.ai Authentication
  slug: landingai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Landing.ai Domain Security
  slug: landingai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Landing.ai Vulnerability Disclosure
  slug: landingai-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Landing.ai Trust Center
  slug: landingai-trust-center
  summary_line: SOC 2 Type II, HIPAA, GDPR
skill_count: 2
skills:
- name: document-extraction
  slug: landingai-document-extraction
  url: https://artifacts.apis.io/landingai/skills/landingai-document-extraction.md
- name: document-workflows
  slug: landingai-document-workflows
  url: https://artifacts.apis.io/landingai/skills/landingai-document-workflows.md
slug: landingai
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Document Extraction
- Document Processing
- Computer Vision
- OCR
- Data Extraction
- Agents
- Developer Tools
website: https://landing.ai/
---
