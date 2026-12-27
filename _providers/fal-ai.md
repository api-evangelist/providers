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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 61.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: fal Agentic Access
  operation_count: 11
  slug: fal-ai-agentic-access
  summary_line: 11 operations · 5 acting
api_count: 4
apis:
- baseURL: wss://realtime.fal.run
  baseurl_source: declared
  description: WebSocket-based realtime inference for ultra-low latency interactive generative experiences such as LCM/SDXL sketch-to-image, live-portrait, and realtime upscaling. Bi-directional binary/JSON messagin
  name: fal Realtime API
  slug: fal-realtime-api
- baseURL: https://queue.fal.run
  baseurl_source: declared
  description: HTTP streaming endpoint (`/{model-id}/stream`) that emits progressive partial outputs as a model runs — used for LLM/VLM token streams, incremental video frames, and step-by-step image diffusion previ
  name: fal Streaming API
  slug: fal-streaming-api
- description: Read-only discovery endpoints for browsing fal's 1,000+ production model catalog, including model metadata, capability tags, pricing per output, supported parameters, example inputs, and OpenAPI schem
  name: fal Models Catalog API
  slug: fal-models-catalog-api
- description: Provision and manage dedicated GPU instances (H100, H200, A100, B200) with full SSH access for training, fine-tuning, and persistent workloads. Hourly or per-second billing with no lock-in.
  name: fal Compute API
  slug: fal-compute-api
- description: 'Manage fal API keys — create, list, scope, and revoke keys used to authenticate against the Model, Storage, Serverless, and Compute APIs via the Authorization: Key $FAL_KEY header.'
  name: fal API Keys API
  slug: fal-keys-api
- description: Programmatic access to usage metrics, per-model spend, GPU-second consumption, and invoicing history. Surfaces the same data shown on the fal dashboard so platform teams can pipe inference cost into i
  name: fal Usage and Billing API
  slug: fal-usage-billing-api
- baseURL: https://queue.fal.run
  baseurl_source: declared
  description: Submit, inspect, and cancel model inference jobs.
  name: fal Queue API
  phrasing_intents:
  - id: submitRequest
    intent: Queue a generation job on a hosted model
    question: How do I send a prompt to a fal model like flux/schnell and get a request ID back?
  - id: getRequestStatus
    intent: Check the status of a queued inference job
    question: Is my queued fal job still IN_QUEUE, IN_PROGRESS, or already COMPLETED?
  - id: getRequestResult
    intent: Fetch the output of a completed inference job
    question: How do I download the generated image or video once my queued request has completed?
  - id: cancelRequest
    intent: Cancel a queued or running inference job
    question: Can I stop a generation job that's still waiting in the queue or already running?
  phrasing_ops: 4
  slug: fal-ai-queue-api
- baseURL: https://rest.alpha.fal.ai
  baseurl_source: contract
  description: Manage per-org secrets injected into Serverless runs.
  name: fal Secrets API
  phrasing_intents:
  - id: listSecrets
    intent: List secret names available to serverless apps
    question: Which secrets are configured for my fal serverless apps?
  - id: setSecret
    intent: Create or replace a serverless secret
    question: Can I add an API token as an environment variable for my serverless runs?
  phrasing_ops: 2
  slug: fal-ai-secrets-api
- baseURL: https://queue.fal.run
  baseurl_source: declared
  description: Server-sent streaming of incremental model output.
  name: fal Streaming API
  phrasing_intents:
  - id: streamRequest
    intent: Stream a model's output as it generates
    question: Can I watch intermediate frames or diffusion steps arrive live instead of waiting for the final result?
  phrasing_ops: 1
  slug: fal-ai-streaming-api
- baseURL: https://api.fal.ai/v1
  baseurl_source: declared
  description: The Account API from fal, for account.
  name: fal Account API
  slug: fal-ai-account-api
- baseURL: https://api.fal.ai/v1
  baseurl_source: declared
  description: The Analytics API from fal, for analytics.
  name: fal Analytics API
  slug: fal-ai-analytics-api
- baseURL: https://api.fal.ai/v1
  baseurl_source: declared
  description: The Assets API from fal, for assets.
  name: fal Assets API
  slug: fal-ai-assets-api
- baseURL: https://api.fal.ai/v1
  baseurl_source: declared
  description: The Compute API from fal, for compute.
  name: fal Compute API
  slug: fal-ai-compute-api
- baseURL: https://api.fal.ai/v1
  baseurl_source: declared
  description: The Keys API from fal, for keys.
  name: fal Keys API
  slug: fal-ai-keys-api
- baseURL: https://api.fal.ai/v1
  baseurl_source: declared
  description: The Logs API from fal, for logs.
  name: fal Logs API
  slug: fal-ai-logs-api
- baseURL: https://api.fal.ai/v1
  baseurl_source: declared
  description: The Meta API from fal, for meta.
  name: fal Meta API
  slug: fal-ai-meta-api
- baseURL: https://api.fal.ai/v1
  baseurl_source: declared
  description: The Metrics API from fal, for metrics.
  name: fal Metrics API
  slug: fal-ai-metrics-api
- baseURL: https://api.fal.ai/v1
  baseurl_source: declared
  description: The Models API from fal, for models.
  name: fal Models API
  slug: fal-ai-models-api
- baseURL: https://api.fal.ai/v1
  baseurl_source: declared
  description: The Observability API from fal, for observability.
  name: fal Observability API
  slug: fal-ai-observability-api
- baseURL: https://api.fal.ai/v1
  baseurl_source: declared
  description: The Organization API from fal, for organization.
  name: fal Organization API
  slug: fal-ai-organization-api
- baseURL: https://api.fal.ai/v1
  baseurl_source: declared
  description: The Pricing API from fal, for pricing.
  name: fal Pricing API
  slug: fal-ai-pricing-api
- baseURL: https://api.fal.ai/v1
  baseurl_source: declared
  description: The Requests API from fal, for requests.
  name: fal Requests API
  slug: fal-ai-requests-api
- baseURL: https://api.fal.ai/v1
  baseurl_source: declared
  description: The Runners API from fal, for runners.
  name: fal Runners API
  slug: fal-ai-runners-api
- baseURL: https://api.fal.ai/v1
  baseurl_source: declared
  description: The Serverless API from fal, for serverless.
  name: fal Serverless API
  slug: fal-ai-serverless-api
- baseURL: https://api.fal.ai/v1
  baseurl_source: declared
  description: The Usage API from fal, for usage.
  name: fal Usage API
  slug: fal-ai-usage-api
- baseURL: https://api.fal.ai/v1
  baseurl_source: declared
  description: The Workflows API from fal, for workflows.
  name: fal Workflows API
  slug: fal-ai-workflows-api
- baseURL: https://rest.alpha.fal.ai
  baseurl_source: declared
  description: The Apps API from fal — 6 operation(s) for apps.
  name: fal Apps API
  phrasing_intents:
  - id: listApps
    intent: List the organization's serverless apps
    question: Which serverless apps has my organization deployed on fal?
  - id: getApp
    intent: Get a serverless app's details and scaling
    question: What endpoint URL does one of my deployed serverless apps use?
  phrasing_ops: 2
  slug: fal-ai-apps-api
- baseURL: https://rest.alpha.fal.ai
  baseurl_source: declared
  description: The Files API from fal — 6 operation(s) for files.
  name: fal Files API
  phrasing_intents:
  - id: listFiles
    intent: List files on the persistent data volume
    question: What files are stored on the /data volume my serverless runs mount?
  phrasing_ops: 1
  slug: fal-ai-files-api
- baseURL: https://rest.alpha.fal.ai
  baseurl_source: declared
  description: The Storage API from fal — 4 operation(s) for storage.
  name: fal Storage API
  phrasing_intents:
  - id: initiateUpload
    intent: Start an asset upload to the CDN
    question: Can I upload a local image so I can pass it to a model by URL?
  phrasing_ops: 1
  slug: fal-ai-storage-api
arazzos:
- description: Upload a reference image, submit an image-to-image job with a webhook, and confirm queue acceptance.
  name: fal Upload, Run Image-To-Image With Webhook
  slug: fal-ai-image-to-image-result-workflow
- description: Submit a model inference job, poll the queue until it completes, then fetch the result.
  name: fal Queue Inference
  slug: fal-ai-queue-inference-workflow
- description: List deployed Serverless apps, then fetch full metadata and scaling for the first one.
  name: fal Serverless App Discovery
  slug: fal-ai-serverless-app-discovery-workflow
- description: Confirm a Serverless app exists, then list files on its persistent /data volume.
  name: fal Serverless App Files Inspection
  slug: fal-ai-serverless-app-files-workflow
- description: Create or replace a Serverless secret, then list secret names to confirm it is present.
  name: fal Set And Verify Serverless Secret
  slug: fal-ai-set-and-verify-secret-workflow
- description: Run a model synchronously over the streaming endpoint to receive progressive output.
  name: fal Streaming Inference
  slug: fal-ai-stream-inference-workflow
- description: Submit an inference job, check its status once, and cancel it if it has not finished.
  name: fal Submit And Conditionally Cancel
  slug: fal-ai-submit-and-cancel-workflow
- description: Upload a binary reference asset to the fal CDN, then run an image-to-X model against it.
  name: fal Upload Asset Then Run Inference
  slug: fal-ai-upload-then-inference-workflow
- description: Submit an inference job with a webhook callback and confirm it was accepted into the queue.
  name: fal Webhook-Backed Submission
  slug: fal-ai-webhook-submission-workflow
artifact_total: 89
asyncapis:
- description: 'AsyncAPI description of fal''s event-driven inference surfaces. fal exposes two real-time channels in addition to its REST queue: (1) a Server-Sent Events stream that pushes incremental status updates '
  name: fal Event-Driven APIs
  slug: fal-ai-asyncapi
collections:
- collection_type: postman
  name: fal Model APIs
  slug: postman-fal-model-apis
- collection_type: postman
  name: fal Serverless Platform API
  slug: postman-fal-serverless-platform-api
- collection_type: postman
  name: fal Storage API
  slug: postman-fal-storage-api
- collection_type: open
  name: fal Model APIs Apps API
  slug: open-fal-ai-apps-api
- collection_type: open
  name: fal Model APIs Apps Files API
  slug: open-fal-ai-files-api
- collection_type: open
  name: fal Model APIs Apps Queue API
  slug: open-fal-ai-queue-api
- collection_type: open
  name: fal Model APIs Apps Secrets API
  slug: open-fal-ai-secrets-api
- collection_type: open
  name: fal Model APIs Apps Storage API
  slug: open-fal-ai-storage-api
- collection_type: open
  name: fal Model APIs Apps Streaming API
  slug: open-fal-ai-streaming-api
- collection_type: open
  name: fal Model APIs
  slug: open-fal-model-apis
- collection_type: open
  name: fal Serverless Platform API
  slug: open-fal-serverless-platform-api
- collection_type: open
  name: fal Storage API
  slug: open-fal-storage-api
common:
- group: start
  href: https://artifacts.apis.io/fal-ai/sandbox/fal-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fal-ai-sandbox.yml
- group: build
  href: https://artifacts.apis.io/fal-ai/mcp/fal-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/fal-ai-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/fal-ai/rules/fal-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/fal-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/fal-ai/rules/fal-ai-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/fal-ai-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/fal-ai/rules/fal-ai-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/fal-ai-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/fal-ai/vocabulary/fal-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fal-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fal-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fal-ai/conventions/fal-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fal-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.fal.ai
- group: other
  href: https://artifacts.apis.io/fal-ai/hosts/fal-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fal-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/fal-ai/integrations/fal-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/fal-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fal-ai/vendors/fal-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fal-ai-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://fal.ai/sandbox
- group: docs
  title: ''
  type: APIReference
  url: https://fal.ai/models/kling/v4/reference-to-video
- group: company
  title: ''
  type: Website
  url: https://www.fal.ai/
- group: other
  href: https://artifacts.apis.io/fal-ai/capabilities/fal-ai-capability-edges.yml
  title: fal Business Capability Map
  type: CapabilityMap
  url: capabilities/fal-ai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/fal-ai/overlays/fal-ai-model-apis-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fal-ai-model-apis-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/fal-ai/agentic-access/fal-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fal-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fal-ai/security/fal-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fal-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fal-ai/authentication/fal-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fal-ai-authentication.yml
- group: build
  href: https://artifacts.apis.io/fal-ai/packages/fal-ai-packages.yml
  title: ''
  type: Packages
  url: packages/fal-ai-packages.yml
- group: agent
  href: https://artifacts.apis.io/fal-ai/well-known/fal-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fal-ai-well-known.yml
- group: agent
  href: https://artifacts.apis.io/fal-ai/mcp/fal-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fal-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fal-ai/llms/fal-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fal-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/fal-ai/llms/fal-ai-llms-full.txt
  title: llms-full
  type: LLMsTxt
  url: llms/fal-ai-llms-full.txt
- group: design
  href: https://artifacts.apis.io/fal-ai/conformance/fal-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fal-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/fal-ai/errors/fal-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fal-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fal-ai/lifecycle/fal-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fal-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fal-ai/conventions/fal-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fal-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/fal-ai/data-model/fal-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fal-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/fal-ai/changelog/fal-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fal-ai-changelog.yml
- group: build
  href: https://artifacts.apis.io/fal-ai/cli/fal-ai-cli.yml
  title: ''
  type: CLI
  url: cli/fal-ai-cli.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/fal/overview
- group: design
  href: https://artifacts.apis.io/fal-ai/arazzo/fal-ai-image-to-image-result-workflow.yml
  title: fal Upload, Run Image-To-Image With Webhook
  type: Arazzo
  url: arazzo/fal-ai-image-to-image-result-workflow.yml
- group: design
  href: https://artifacts.apis.io/fal-ai/arazzo/fal-ai-queue-inference-workflow.yml
  title: fal Queue Inference
  type: Arazzo
  url: arazzo/fal-ai-queue-inference-workflow.yml
- group: design
  href: https://artifacts.apis.io/fal-ai/arazzo/fal-ai-serverless-app-discovery-workflow.yml
  title: fal Serverless App Discovery
  type: Arazzo
  url: arazzo/fal-ai-serverless-app-discovery-workflow.yml
- group: design
  href: https://artifacts.apis.io/fal-ai/arazzo/fal-ai-serverless-app-files-workflow.yml
  title: fal Serverless App Files Inspection
  type: Arazzo
  url: arazzo/fal-ai-serverless-app-files-workflow.yml
- group: design
  href: https://artifacts.apis.io/fal-ai/arazzo/fal-ai-set-and-verify-secret-workflow.yml
  title: fal Set And Verify Serverless Secret
  type: Arazzo
  url: arazzo/fal-ai-set-and-verify-secret-workflow.yml
- group: design
  href: https://artifacts.apis.io/fal-ai/arazzo/fal-ai-stream-inference-workflow.yml
  title: fal Streaming Inference
  type: Arazzo
  url: arazzo/fal-ai-stream-inference-workflow.yml
- group: design
  href: https://artifacts.apis.io/fal-ai/arazzo/fal-ai-submit-and-cancel-workflow.yml
  title: fal Submit And Conditionally Cancel
  type: Arazzo
  url: arazzo/fal-ai-submit-and-cancel-workflow.yml
- group: design
  href: https://artifacts.apis.io/fal-ai/arazzo/fal-ai-upload-then-inference-workflow.yml
  title: fal Upload Asset Then Run Inference
  type: Arazzo
  url: arazzo/fal-ai-upload-then-inference-workflow.yml
- group: design
  href: https://artifacts.apis.io/fal-ai/arazzo/fal-ai-webhook-submission-workflow.yml
  title: fal Webhook-Backed Submission
  type: Arazzo
  url: arazzo/fal-ai-webhook-submission-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://fal.ai
- group: docs
  title: ''
  type: Documentation
  url: https://fal.ai/docs
- group: docs
  title: Model APIs Quickstart
  type: Documentation
  url: https://fal.ai/docs/model-apis/quickstart
- group: docs
  title: Model Gallery
  type: Documentation
  url: https://fal.ai/models
- group: docs
  title: Authentication
  type: Documentation
  url: https://fal.ai/docs/authentication
- group: docs
  title: Webhooks
  type: Documentation
  url: https://fal.ai/docs/model-apis/webhooks
- group: docs
  title: Realtime
  type: Documentation
  url: https://fal.ai/docs/model-apis/real-time
- group: docs
  title: Streaming
  type: Documentation
  url: https://fal.ai/docs/model-apis/streaming
- group: docs
  title: File Uploads
  type: Documentation
  url: https://fal.ai/docs/model-apis/file-uploads
- group: docs
  title: Private Serverless Models
  type: Documentation
  url: https://fal.ai/docs/private-serverless-models
- group: start
  title: ''
  type: GettingStarted
  url: https://fal.ai/docs/model-apis/quickstart
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fal.ai
- group: company
  title: ''
  type: Blog
  url: https://blog.fal.ai
- group: start
  title: ''
  type: Signup
  url: https://fal.ai/login
- group: commercial
  title: ''
  type: Pricing
  url: https://fal.ai/pricing
- group: operate
  title: Discord
  type: Support
  url: https://discord.gg/fal-ai
- group: operate
  title: ''
  type: Forums
  url: https://discord.gg/fal-ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fal.ai/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fal.ai/legal/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.fal.ai
- group: auth
  href: https://artifacts.apis.io/fal-ai/security/fal-ai-trust-center.yml
  title: Trust Center Artifact
  type: TrustCenter
  url: security/fal-ai-trust-center.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/featuresandlabels
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/fal
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fal-ai
- group: build
  title: fal Python Client
  type: SDKs
  url: https://github.com/fal-ai/fal-client-python
- group: build
  title: fal JavaScript Client
  type: SDKs
  url: https://github.com/fal-ai/fal-js
- group: build
  title: fal Swift Client
  type: SDKs
  url: https://github.com/fal-ai/fal-swift
- group: build
  title: fal Java/Kotlin Client
  type: SDKs
  url: https://github.com/fal-ai/fal-java
- group: build
  title: fal Dart/Flutter Client
  type: SDKs
  url: https://github.com/fal-ai/fal-dart
- group: build
  title: fal Python SDK / Serverless
  type: SDKs
  url: https://github.com/fal-ai/fal
- group: build
  title: fal Terraform Provider
  type: Tools
  url: https://github.com/fal-ai/terraform-provider-fal
- group: build
  title: fal Blender Extension
  type: Tools
  url: https://github.com/fal-ai/fal-blender-extension
- group: build
  title: fal VS Code Extension (Serverless)
  type: Tools
  url: https://github.com/fal-ai/serverless-vscode
- group: build
  title: Awesome fal
  type: CodeExamples
  url: https://github.com/fal-ai/awesome
- group: build
  title: Real-Time Demo App
  type: CodeExamples
  url: https://github.com/fal-ai/real-time-demo-app
- group: build
  title: fal Next.js Template
  type: CodeExamples
  url: https://github.com/fal-ai/fal-nextjs-template
- group: docs
  title: MCP Server
  type: Documentation
  url: https://fal.ai/docs/mcp-server
- group: docs
  title: ComfyUI Integration
  type: Documentation
  url: https://fal.ai/docs/comfyui
- group: commercial
  href: https://artifacts.apis.io/fal-ai/plans/fal-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fal-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fal-ai/rate-limits/fal-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fal-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fal-ai/finops/fal-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/fal-ai-finops.yml
- group: commercial
  href: https://artifacts.apis.io/fal-ai/terms/fal-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fal-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fal-ai/privacy/fal-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fal-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fal-ai/compliance/fal-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fal-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/fal-ai/eligibility/fal-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fal-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fal-ai/ai-preferences/fal-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fal-ai-ai-preferences.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.fal.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://fal.ai/.well-known/agent-skills/index.json
created: '2026-05-25'
description: fal (Features and Labels, Inc.) is a generative media platform providing the world's fastest API for running image, video, audio, and multimodal generative AI models. Through a unified queue-based REST API at https://queue.fal.run, plus realtime WebSocket and SSE streaming surfaces, fal serves 1,000+ production models — including FLUX, Veo 3, Kling, Wan, Seedream, Nano Banana, and Stable Diffusion — on autoscaling GPU infrastructure. fal Serverless lets developers ship custom models with `@fal.function` / `fal.App` / BYO containers, while fal Compute provides dedicated H100/H200/A100/B200 instances. Trusted by Canva, Perplexity, Poe, and 1.5M+ developers; Series D funded ($140M, Sequoia-led, December 2025); SOC 2 with 99.99% uptime.
examples:
- key_count: 3
  name: Fal Flux Schnell Example
  slug: fal-flux-schnell-example
- key_count: 4
  name: Fal Storage Upload Example
  slug: fal-storage-upload-example
- key_count: 3
  name: Fal Veo3 Video Example
  slug: fal-veo3-video-example
features:
- Unified queue-based REST API at https://queue.fal.run/{model-id} for 1,000+ generative models
- Image generation models — FLUX (Schnell, Dev, Pro, Kontext Pro), Seedream V4, Nano Banana, Qwen, SDXL, SD3, Ideogram, Recraft
- Video generation models — Veo 3, Kling 2.5 Turbo Pro, Wan 2.5, Seedance 2.0, Ovi, Hunyuan, Sora-class
- Audio and voice models — Inworld TTS-1.5, ElevenLabs, MMAudio, MusicGen, Stable Audio
- 3D and multimodal models — TripoSR, Hunyuan3D, LivePortrait, FaceChain
- Synchronous, asynchronous queue, server-sent streaming, and WebSocket realtime invocation modes
- Webhook callbacks for queue completion with HMAC signature verification
- File uploads / CDN storage at https://v3.fal.media with signed upload URLs
- fal Serverless — `@fal.function`, `fal.App`, BYO container deployment with autoscaling from 0 to thousands of GPUs
- fal Compute — dedicated H100/H200/A100/B200 instances with SSH and per-second billing
- Per-output billing (image, video second, audio minute) plus per-second GPU billing for custom deployments
- 99.99% uptime SLA, SOC 2 compliance, private endpoints, and enterprise support
- Proprietary Inference Engine — up to 10x faster than reference implementations
- Official SDKs for Python (fal-client), JavaScript/TypeScript (@fal-ai/client), Swift, Java/Kotlin, Dart
- fal CLI for serverless deploy / run / apps / secrets / auth
- fal MCP Server exposing all 1,000+ models to AI assistants via the Model Context Protocol
- ComfyUI and Blender extensions, plus Terraform provider for infra-as-code
- Day-zero launch partner for major model releases (FLUX, Veo, Kling, Seedance, Wan, etc.)
finops:
- has_sources: true
  method: derived
  name: fal Finops
  primary_unit: gpu hour
  service_category: ''
  slug: fal-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fal-ai.png
json_schemas:
- name: fal Image Model Result
  property_count: 5
  slug: fal-image-result
- name: fal Queue Inference Request
  property_count: 10
  slug: fal-queue-request
- name: fal Queue Status Response
  property_count: 6
  slug: fal-queue-status
json_structures:
- name: fal Structure
  property_count: 0
  slug: fal-ai-structure
jsonld:
- class_count: 0
  name: Fal Ai Context
  property_count: 9
  slug: fal-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.fal.ai over HTTP; 9 tools listed.
  name: fal MCP Server
  slug: fal-ai
modified: '2026-06-20'
name: fal
nav: Providers
network: true
overview: 'fal publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Realtime API, Streaming API, Queue API, and 26 more. Tagged areas include Artificial Intelligence, Generative AI, Generative Media, Image Generation, and Video Generation.


  The fal catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  fal''s developer surface includes sandbox, API reference, authentication, changelog, CLI, developer portal, documentation, and 83 more developer resources.'
plans:
- name: fal Plans Pricing
  plan_count: 17
  slug: fal-ai-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: fal Rate Limits
  slug: fal-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: fal — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: fal-ai-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: fal — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: fal-ai-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: fal API Rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 2
    warn: 5
  slug: fal-ai-rules
score:
  band: exemplar
  composite: 72.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 17.9
      score: 24.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 72.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.71
  coverage:
    artifact_dirs: 52
    catalog_earned: 76.0
    catalog_earned_first_party: 12.0
    catalog_gap: 39.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 74.4
    developer_ergonomics: 91.3
    discoverability: 71.7
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 72.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fal-ai/fal-ai-2026-06-20T181030.png
security:
- kind: authentication
  name: fal Authentication
  slug: fal-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: fal Domain Security
  slug: fal-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: fal Trust Center
  slug: fal-ai-trust-center
  summary_line: SOC 2 Type II
skill_count: 1
skills:
- name: model-insights
  slug: fal-ai-model-insights
  url: https://artifacts.apis.io/fal-ai/skills/fal-ai-model-insights.md
slug: fal-ai
tags:
- Artificial Intelligence
- Generative AI
- Generative Media
- Image Generation
- Video Generation
- Audio Generation
- Inference
- Serverless
- GPU
- MCP
- Real-Time
website: https://www.fal.ai/
---
