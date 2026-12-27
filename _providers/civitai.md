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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Civitai Agentic Access
  operation_count: 29
  slug: civitai-agentic-access
  summary_line: 29 operations · 7 acting
api_count: 3
apis:
- description: OAuth 2.0 authorization-code with PKCE for third-party apps that act on behalf of a Civitai user. Supports scoped tokens, refresh flow, and per-app Buzz spend caps so a delegated app cannot drain a us
  name: Civitai OAuth API
  slug: civitai-oauth-api
- baseURL: https://orchestration.civitai.com
  baseurl_source: spec
  description: Upload and reference blobs for inputs and outputs.
  name: Civitai Blobs API
  phrasing_intents:
  - id: uploadBlob
    intent: Upload an image, video or audio blob with moderation
    question: How do I upload a picture or video for moderation before using it in a workflow?
  - id: getBlobUploadUrl
    intent: Get a presigned upload URL for a blob
    question: How do I get a presigned URL to upload a file to a blob?
  - id: getBlob
    intent: Get a blob's details
    question: What are the details of a blob I uploaded?
  - id: headBlob
    intent: Check a blob exists and is moderated
    question: Has my uploaded blob passed moderation yet?
  - id: refreshBlob
    intent: Refresh a blob's download URL
    question: How do I get a fresh download URL for a blob I already uploaded?
  phrasing_ops: 5
  slug: civitai-blobs-api
- baseURL: https://civitai.com/api/v1
  baseurl_source: spec
  conformant_ops: 1
  description: Users who publish models.
  name: Civitai Creators API
  phrasing_intents:
  - id: listCreators
    intent: Search creators
    question: How do I find the artists behind the models on Civitai?
  phrasing_ops: 1
  slug: civitai-creators-api
- baseURL: https://civitai.com/api/v1
  baseurl_source: spec
  conformant_ops: 0
  description: Enumerations used throughout the API.
  name: Civitai Enums API
  phrasing_intents:
  - id: getEnums
    intent: List the site's enumeration values
    question: What enum values does the Civitai site use for model types, licenses and tags?
  phrasing_ops: 1
  slug: civitai-enums-api
- baseURL: https://civitai.com/api/v1
  baseurl_source: spec
  conformant_ops: 0
  description: Community-shared generation outputs.
  name: Civitai Images API
  phrasing_intents:
  - id: listImages
    intent: List images from the public catalog
    question: Can I browse the public images on Civitai?
  phrasing_ops: 1
  slug: civitai-images-api
- baseURL: https://civitai.com/api/v1
  baseurl_source: spec
  description: Catalog of model checkpoints, LoRAs, embeddings, and VAEs.
  name: Civitai Models API
  phrasing_intents:
  - id: listModels
    intent: Search and browse models
    question: How do I find Stable Diffusion models by a particular creator?
  - id: getModel
    intent: Get a model
    question: How do I look up one model by its ID?
  phrasing_ops: 2
  slug: civitai-models-api
- baseURL: https://civitai.com/api/v1
  baseurl_source: spec
  description: Permission checks for the current bearer.
  name: Civitai Permissions API
  phrasing_intents:
  - id: checkPermissions
    intent: Check my permissions on an entity
    question: Can I see what permissions I have on a model or user?
  phrasing_ops: 1
  slug: civitai-permissions-api
- baseURL: https://civitai.com/api/v1
  baseurl_source: spec
  conformant_ops: 1
  description: Catalog tag taxonomy.
  name: Civitai Tags API
  phrasing_intents:
  - id: listTags
    intent: Search tags in the model catalog
    question: How do I search the tags used to tag models on Civitai?
  phrasing_ops: 1
  slug: civitai-tags-api
- baseURL: https://civitai.com/api/v1
  baseurl_source: spec
  conformant_ops: 0
  description: User accounts.
  name: Civitai Users API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get the user I'm signed in as
    question: Which user account am I authenticated against?
  - id: listUsers
    intent: Find a user by username
    question: How do I look up a user by username?
  phrasing_ops: 2
  slug: civitai-users-api
- baseURL: https://civitai.com/api/v1
  baseurl_source: spec
  description: A user's saved-model vault (membership tiers).
  name: Civitai Vault API
  phrasing_intents:
  - id: getVaultItem
    intent: Get one model version from the vault
    question: Can I fetch a single model version from my vault?
  - id: getAllVaultItems
    intent: List all items in the vault
    question: Which model versions are in my vault?
  - id: checkVault
    intent: Check vault status
    question: Is my vault currently enabled?
  - id: toggleVaultVersion
    intent: Add or remove a model version from the vault
    question: Can I add a model version to my vault?
  phrasing_ops: 4
  slug: civitai-vault-api
- baseURL: https://orchestration.civitai.com
  baseurl_source: spec
  description: Submit and manage generation workflows.
  name: Civitai Workflows API
  phrasing_intents:
  - id: submitWorkflow
    intent: Submit an image, video, audio or training workflow
    question: How do I submit a multi-step image generation workflow?
  - id: queryWorkflows
    intent: List submitted workflows
    question: Which image, video or training workflows have I submitted?
  - id: getWorkflow
    intent: Get a submitted workflow
    question: What steps and status does one of my submitted workflows have?
  - id: updateWorkflow
    intent: Update a generation workflow
    question: How do I change the tags on a workflow I already submitted?
  - id: patchWorkflow
    intent: Partially update a workflow
    question: Can I change just the tags on a workflow without resending the rest?
  - id: deleteWorkflow
    intent: Delete a submitted workflow
    question: Can I delete a workflow I submitted by mistake?
  phrasing_ops: 6
  slug: civitai-workflows-api
- description: The Recipes API from Civitai — 1 operation(s) for recipes.
  name: Civitai Recipes API
  phrasing_intents:
  - id: InvokePromptEnhancementStepTemplate
    intent: Analyze and improve a prompt for an AI ecosystem
    question: Can I get a better version of my text prompt for Stable Diffusion?
  phrasing_ops: 1
  slug: civitai-recipes-api
- baseURL: https://civitai.com/api/v1
  baseurl_source: declared
  description: Specific versions of a model with files, hashes, and AIR identifiers.
  name: Civitai Model Versions API
  phrasing_intents:
  - id: getModelVersion
    intent: Get a model version
    question: How do I fetch the full details of one model version by ID?
  - id: getModelVersionMini
    intent: Get a lightweight model version
    question: Is there a lighter version of a model version record for client tools?
  - id: getModelVersionByHash
    intent: Get a model version by hash
    question: How do I find a model version using its file hash?
  - id: getModelVersionsByHashes
    intent: Get several model versions by hash
    question: Can I fetch the full records of several model versions from their hashes at once?
  - id: getModelVersionIdsByHashes
    intent: Get model version IDs by hash
    question: Can I get only the IDs of model versions from their hashes?
  phrasing_ops: 5
  slug: civitai-model-versions-api
arazzos:
- description: Resolve many file hashes to version ids in bulk, then enrich the first match with model detail.
  name: Civitai Batch Hash Reconciliation
  slug: civitai-batch-hash-reconcile-workflow
- description: Upload a source image blob, run an img2img workflow against it, poll, and read the result.
  name: Civitai Blob Upload and Image-to-Image Generation
  slug: civitai-blob-upload-img2img-workflow
- description: Find a creator, list the models they publish, and pull a gallery of images for one model.
  name: Civitai Creator Models and Image Gallery
  slug: civitai-creator-models-gallery-workflow
- description: Submit an image generation workflow, poll until it finishes, and collect the output blobs.
  name: Civitai Image Generation Submit and Poll
  slug: civitai-image-generation-poll-workflow
- description: Open a model, browse its community images, and resolve the version behind the top image.
  name: Civitai Model Images Explorer
  slug: civitai-model-images-explorer-workflow
- description: Resolve a local model file's hash to its model version, then load the parent model.
  name: Civitai Identify a Model From a File Hash
  slug: civitai-model-version-by-hash-workflow
- description: Resolve a catalog model version's AIR, generate an image with it, poll, and read the result.
  name: Civitai Generate From a Catalog Model Version
  slug: civitai-model-version-to-generation-workflow
- description: Resolve a model version, check the bearer's permissions, and branch on download rights.
  name: Civitai Permission-Gated Version Download
  slug: civitai-permission-gated-download-workflow
- description: Request a presigned blob upload URL, reference the blob in a workflow with webhook callbacks, and poll.
  name: Civitai Presigned Blob Upload Then Generate
  slug: civitai-presigned-blob-generate-workflow
- description: Search the model catalog, open the top matching model, and resolve one of its versions.
  name: Civitai Search Models and Drill Into a Version
  slug: civitai-search-models-detail-workflow
- description: Pick a tag from the taxonomy, list models carrying that tag, and open the top model.
  name: Civitai Tag-Driven Model Discovery
  slug: civitai-tag-models-discovery-workflow
- description: Confirm the user, check vault capacity, add a model version to the vault, and verify storage.
  name: Civitai Vault Add and Verify
  slug: civitai-vault-toggle-verify-workflow
- description: List active workflows, inspect the first one, cancel it, and confirm the canceled state.
  name: Civitai Query and Cancel a Running Workflow
  slug: civitai-workflow-query-cancel-workflow
artifact_total: 84
asyncapis:
- description: ''
  name: Civitai Webhooks
  slug: civitai-webhooks
collections:
- collection_type: postman
  name: Civitai Orchestration API
  slug: postman-civitai-orchestration-api
- collection_type: postman
  name: Civitai Site API
  slug: postman-civitai-site-api
- collection_type: open
  name: Civitai Orchestration Blobs API
  slug: open-civitai-blobs-api
- collection_type: open
  name: Civitai Orchestration Blobs Creators API
  slug: open-civitai-creators-api
- collection_type: open
  name: Civitai Orchestration Blobs Enums API
  slug: open-civitai-enums-api
- collection_type: open
  name: Civitai Orchestration Blobs Images API
  slug: open-civitai-images-api
- collection_type: open
  name: Civitai Orchestration Blobs Models API
  slug: open-civitai-models-api
- collection_type: open
  name: Civitai Orchestration Blobs ModelVersions API
  slug: open-civitai-modelversions-api
- collection_type: open
  name: Civitai Orchestration API
  slug: open-civitai-orchestration-api
- collection_type: open
  name: Civitai Orchestration Blobs Permissions API
  slug: open-civitai-permissions-api
- collection_type: open
  name: Civitai Site API
  slug: open-civitai-site-api
- collection_type: open
  name: Civitai Orchestration Blobs Tags API
  slug: open-civitai-tags-api
- collection_type: open
  name: Civitai Orchestration Blobs Users API
  slug: open-civitai-users-api
- collection_type: open
  name: Civitai Orchestration Blobs Vault API
  slug: open-civitai-vault-api
- collection_type: open
  name: Civitai Orchestration Blobs Workflows API
  slug: open-civitai-workflows-api
common:
- group: design
  href: https://artifacts.apis.io/civitai/rules/civitai-rules.yml
  title: ''
  type: Spectral
  url: rules/civitai-rules.yml
- group: design
  href: https://artifacts.apis.io/civitai/rules/civitai-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/civitai-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/civitai/vocabulary/civitai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/civitai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/civitai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/civitai/asyncapi/civitai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/civitai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/civitai/data-model/civitai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/civitai-data-model.yml
- group: design
  href: https://artifacts.apis.io/civitai/conventions/civitai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/civitai-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/civitai/civitai/blob/main/SECURITY.md
- group: design
  href: https://artifacts.apis.io/civitai/errors/civitai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/civitai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/civitai/conformance/civitai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/civitai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/civitai/llms/civitai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/civitai-llms.txt
- group: auth
  href: https://artifacts.apis.io/civitai/well-known/civitai-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/civitai-www-security.txt
- group: auth
  href: https://artifacts.apis.io/civitai/well-known/civitai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/civitai-security.txt
- group: auth
  href: https://artifacts.apis.io/civitai/well-known/civitai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/civitai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/civitai/well-known/civitai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/civitai-well-known.yml
- group: other
  href: https://artifacts.apis.io/civitai/hosts/civitai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/civitai-hosts.yml
- group: build
  href: https://artifacts.apis.io/civitai/integrations/civitai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/civitai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/civitai/vendors/civitai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/civitai-vendors.yml
- group: build
  href: https://artifacts.apis.io/civitai/packages/civitai-packages.yml
  title: ''
  type: Packages
  url: packages/civitai-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://developer.civitai.com/llms-full.txt
- group: other
  href: https://artifacts.apis.io/civitai/capabilities/civitai-capability-edges.yml
  title: Civitai Business Capability Map
  type: CapabilityMap
  url: capabilities/civitai-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.civitai.com/
- group: agent
  href: https://artifacts.apis.io/civitai/agentic-access/civitai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/civitai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/civitai/security/civitai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/civitai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/civitai/security/civitai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/civitai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/civitai/authentication/civitai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/civitai-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/civitai/overview
- group: design
  href: https://artifacts.apis.io/civitai/arazzo/civitai-batch-hash-reconcile-workflow.yml
  title: Civitai Batch Hash Reconciliation
  type: Arazzo
  url: arazzo/civitai-batch-hash-reconcile-workflow.yml
- group: design
  href: https://artifacts.apis.io/civitai/arazzo/civitai-blob-upload-img2img-workflow.yml
  title: Civitai Blob Upload and Image-to-Image Generation
  type: Arazzo
  url: arazzo/civitai-blob-upload-img2img-workflow.yml
- group: design
  href: https://artifacts.apis.io/civitai/arazzo/civitai-creator-models-gallery-workflow.yml
  title: Civitai Creator Models and Image Gallery
  type: Arazzo
  url: arazzo/civitai-creator-models-gallery-workflow.yml
- group: design
  href: https://artifacts.apis.io/civitai/arazzo/civitai-image-generation-poll-workflow.yml
  title: Civitai Image Generation Submit and Poll
  type: Arazzo
  url: arazzo/civitai-image-generation-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/civitai/arazzo/civitai-model-images-explorer-workflow.yml
  title: Civitai Model Images Explorer
  type: Arazzo
  url: arazzo/civitai-model-images-explorer-workflow.yml
- group: design
  href: https://artifacts.apis.io/civitai/arazzo/civitai-model-version-by-hash-workflow.yml
  title: Civitai Identify a Model From a File Hash
  type: Arazzo
  url: arazzo/civitai-model-version-by-hash-workflow.yml
- group: design
  href: https://artifacts.apis.io/civitai/arazzo/civitai-model-version-to-generation-workflow.yml
  title: Civitai Generate From a Catalog Model Version
  type: Arazzo
  url: arazzo/civitai-model-version-to-generation-workflow.yml
- group: design
  href: https://artifacts.apis.io/civitai/arazzo/civitai-permission-gated-download-workflow.yml
  title: Civitai Permission-Gated Version Download
  type: Arazzo
  url: arazzo/civitai-permission-gated-download-workflow.yml
- group: design
  href: https://artifacts.apis.io/civitai/arazzo/civitai-presigned-blob-generate-workflow.yml
  title: Civitai Presigned Blob Upload Then Generate
  type: Arazzo
  url: arazzo/civitai-presigned-blob-generate-workflow.yml
- group: design
  href: https://artifacts.apis.io/civitai/arazzo/civitai-search-models-detail-workflow.yml
  title: Civitai Search Models and Drill Into a Version
  type: Arazzo
  url: arazzo/civitai-search-models-detail-workflow.yml
- group: design
  href: https://artifacts.apis.io/civitai/arazzo/civitai-tag-models-discovery-workflow.yml
  title: Civitai Tag-Driven Model Discovery
  type: Arazzo
  url: arazzo/civitai-tag-models-discovery-workflow.yml
- group: design
  href: https://artifacts.apis.io/civitai/arazzo/civitai-vault-toggle-verify-workflow.yml
  title: Civitai Vault Add and Verify
  type: Arazzo
  url: arazzo/civitai-vault-toggle-verify-workflow.yml
- group: design
  href: https://artifacts.apis.io/civitai/arazzo/civitai-workflow-query-cancel-workflow.yml
  title: Civitai Query and Cancel a Running Workflow
  type: Arazzo
  url: arazzo/civitai-workflow-query-cancel-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/civitai
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/HelloCivitai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/civitai
- group: start
  title: ''
  type: Portal
  url: https://civitai.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.civitai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://education.civitai.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.civitai.com/orchestration/guide/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://developer.civitai.com/orchestration/guide/authentication
- group: design
  title: ''
  type: Webhooks
  url: https://developer.civitai.com/orchestration/guide/results-and-webhooks
- group: design
  title: ''
  type: ErrorCodes
  url: https://developer.civitai.com/orchestration/guide/errors-and-retries
- group: start
  title: ''
  type: Signup
  url: https://civitai.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://civitai.com/content/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://civitai.com/content/privacy
- group: other
  title: ''
  type: ContentPolicy
  url: https://civitai.com/content/content-policy
- group: operate
  title: ''
  type: Support
  url: https://education.civitai.com/
- group: company
  title: ''
  type: Blog
  url: https://civitai.com/articles
- group: build
  title: Civitai JavaScript Client
  type: SDKs
  url: https://github.com/civitai/civitai-client-javascript
- group: build
  title: Civitai App Starters (OAuth + PKCE SDK)
  type: SDKs
  url: https://github.com/civitai/civitai-app-starters
- group: build
  title: Civitai Link Desktop
  type: Tools
  url: https://github.com/civitai/civitai-link-desktop
- group: build
  title: Civitai Platform (open source)
  type: GitHubRepository
  url: https://github.com/civitai/civitai
- group: build
  title: AI Toolkit (Diffusion Finetuning)
  type: Tools
  url: https://github.com/civitai/ai-toolkit
- group: build
  title: Model Scanner
  type: Tools
  url: https://github.com/civitai/model-scanner
- group: build
  title: ComfyUI (Civitai fork)
  type: Tools
  url: https://github.com/civitai/ComfyUI
- group: build
  title: ComfyUI smZNodes
  type: Plugins
  url: https://github.com/civitai/ComfyUI_smZNodes
- group: build
  title: Bitdex (bitmap index engine)
  type: GitHubRepository
  url: https://github.com/civitai/bitdex
- group: docs
  title: AI Resource Identifier (AIR)
  type: Documentation
  url: https://developer.civitai.com/site/guide/air
- group: agent
  title: Civitai MCP Server
  type: MCPServer
  url: https://developer.civitai.com/orchestration/mcp
- group: docs
  title: LLM-friendly docs index
  type: Documentation
  url: https://developer.civitai.com/llms.txt
- group: docs
  title: LLM-friendly full docs
  type: Documentation
  url: https://developer.civitai.com/llms-full.txt
- group: commercial
  href: https://artifacts.apis.io/civitai/plans/civitai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/civitai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/civitai/rate-limits/civitai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/civitai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/civitai/finops/civitai-finops.yml
  title: ''
  type: FinOps
  url: finops/civitai-finops.yml
- group: commercial
  href: https://artifacts.apis.io/civitai/terms/civitai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/civitai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/civitai/privacy/civitai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/civitai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/civitai/eligibility/civitai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/civitai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/civitai/ai-preferences/civitai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/civitai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/civitai/data-license/civitai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/civitai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/civitai/civitai-gen-skill
created: '2026-05-25'
description: Civitai is the largest open community for Stable Diffusion, SDXL, Flux, and video AI models — hosting over a million model checkpoints, LoRAs, embeddings, and VAEs uploaded and rated by creators. Beyond hosting, Civitai operates a hosted AI image, video, audio, and language generation service through its Orchestration API, which races workflows across providers (Flux 1/2, SDXL, SD1, Z-Image, Qwen, Seedream, Grok, WAN 2.1-2.7, Kling, LTX2, Vidu, Veo 3, HunyuanVideo) and supports LoRA training jobs. The Site API exposes the public catalog plus user vault, permissions, and AIR identifier resolution. OAuth 2.0 with PKCE and per-app Buzz spend caps lets third parties build delegated experiences without owning a user's full credit balance. Generation is metered in Buzz, a virtual credit topped up via memberships or one-off packs.
examples:
- key_count: 3
  name: Civitai Image Generation Example
  slug: civitai-image-generation-example
- key_count: 3
  name: Civitai Video Generation Example
  slug: civitai-video-generation-example
features:
- Largest community catalog of Stable Diffusion, SDXL, and Flux checkpoints, LoRAs, embeddings, and VAEs
- Image, video, audio, and language generation through a single Orchestration API
- Multi-provider workflow racing across Flux 1/2, SDXL, SD1, Z-Image, Qwen, Seedream, Grok, WAN, Kling, LTX2, Vidu, Veo 3, HunyuanVideo
- LoRA training jobs for SDXL, Flux, WAN, and LTX2 ecosystems
- AI Resource Identifier (AIR) URN scheme for unambiguously referencing models, versions, and weights
- Bearer-token authentication via per-user API keys, plus OAuth 2.0 + PKCE for third-party apps
- In-order, serialized webhooks for workflow, step, and job lifecycle events
- HTTPS-only webhook endpoints with retry on non-2xx; idempotency keyed on `(workflowId, status, timestamp)`
- Blob upload API with built-in NSFW moderation and presigned upload URLs
- Buzz credit system for metering generation, with per-app spend caps on delegated OAuth tokens
- Civitai Vault for membership-tier model storage and retrieval via API
- Hash-based model-version lookup for client tools (ComfyUI, A1111, Civitai Link)
- Public MCP server exposing Civitai as tools for Claude, Cursor, and other MCP-aware agents
- Open-source Civitai platform repo (TypeScript) on GitHub
- Official JavaScript SDK (`civitai-client-javascript`) and OAuth SDK (`civitai-app-starters`)
- Civitai Link Desktop for syncing models into local Stable Diffusion installs
- AI Toolkit for diffusion model finetuning; Model Scanner for safety/security checks
- Education portal and community articles, posts, comics, challenges, and bounties
finops:
- has_sources: true
  method: generated
  name: Civitai Finops
  primary_unit: buzz
  service_category: AI and Machine Learning
  slug: civitai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/civitai.png
json_schemas:
- name: Civitai Image
  property_count: 12
  slug: civitai-image
- name: Civitai Model
  property_count: 14
  slug: civitai-model
- name: ModelVersionMini
  property_count: 6
  slug: civitai-model-version-mini
- name: ModelVersion
  property_count: 14
  slug: civitai-model-version
- name: PromptEnhancementInput
  property_count: 6
  slug: civitai-prompt-enhancement-input
- name: PromptEnhancementOutput
  property_count: 4
  slug: civitai-prompt-enhancement-output
- name: Civitai Orchestration Workflow
  property_count: 10
  slug: civitai-workflow
json_structures:
- name: Civitai Model Structure
  property_count: 0
  slug: civitai-model-structure
jsonld:
- class_count: 53
  name: Civitai Context
  property_count: 20
  slug: civitai-context
layout: provider
mcp_servers:
- description: ''
  name: Civitai MCP Server
  slug: civitai-mcp-server
modified: '2026-05-25'
name: Civitai
nav: Providers
network: true
overview: 'Civitai publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Blobs API, Creators API, Enums API, and 10 more. Tagged areas include Artificial Intelligence, Image Generation, Video Generation, Stable Diffusion, and SDXL.


  The Civitai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Civitai''s developer surface includes API reference, authentication, developer portal, documentation, getting-started guide, signup flow, support, and 71 more developer resources.'
plans:
- name: Civitai Plans Pricing
  plan_count: 7
  slug: civitai-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 4
  name: Civitai Rate Limits
  slug: civitai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Civitai — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: civitai-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Civitai API Rules
  rule_count: 10
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 7
  slug: civitai-rules
score:
  band: strong
  composite: 59.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 17.9
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.28
  coverage:
    artifact_dirs: 46
    catalog_earned: 73.0
    catalog_earned_first_party: 0.0
    catalog_gap: 42.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 31.8
    contract_quality: 74.3
    developer_ergonomics: 65.7
    discoverability: 80.4
    operational_transparency: 28.6
  previous_composite: 59.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 91.7
      derived: 0
      marker_coverage: 8.3
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/civitai/civitai-2026-06-20T174434.png
security:
- kind: authentication
  name: Civitai Authentication
  slug: civitai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Civitai Domain Security
  slug: civitai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Civitai Vulnerability Disclosure
  slug: civitai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: civitai-submit-and-retrieve-workflow
  slug: civitai-submit-and-retrieve-workflow
  url: https://artifacts.apis.io/civitai/skills/civitai-submit-and-retrieve-workflow.md
- name: civitai-upload-blob
  slug: civitai-upload-blob
  url: https://artifacts.apis.io/civitai/skills/civitai-upload-blob.md
- name: civitai-vault-manage
  slug: civitai-vault-manage
  url: https://artifacts.apis.io/civitai/skills/civitai-vault-manage.md
slug: civitai
tags:
- Artificial Intelligence
- Image Generation
- Video Generation
- Stable Diffusion
- SDXL
- Flux
- LoRA
- Model Hosting
- Community
- Generative AI
website: https://www.civitai.com/
---
