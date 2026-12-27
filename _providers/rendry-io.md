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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 3
  name: rendry-io Agentic Access
  operation_count: 82
  slug: rendry-io-agentic-access
  summary_line: 82 operations · 44 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://rendry.io/api/v1
  baseurl_source: declared
  description: The Accounts API from rendry-io — 3 operation(s) for accounts.
  name: rendry-io Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List my browser memberships
    question: Which team accounts am I a member of in the browser?
  - id: createAccount
    intent: Create a team account
    question: How do I create a new team account?
  - id: listAccountMembers
    intent: List the members of a team account
    question: Who are the members of a team account?
  - id: setAccountMember
    intent: Add or change a team member's role
    question: How do I make someone an admin of a team account?
  - id: removeAccountMember
    intent: Remove a member from a team account
    question: How do I take someone off a team account without deleting the account?
  phrasing_ops: 5
  slug: rendry-io-accounts-api
- baseURL: https://rendry.io/api/v1
  baseurl_source: declared
  description: The Assets API from rendry-io — 7 operation(s) for assets.
  name: rendry-io Assets API
  phrasing_intents:
  - id: listAssets
    intent: List my uploaded images and fonts
    question: Which images and fonts have I uploaded to Rendry?
  - id: uploadAsset
    intent: Upload an image or font file
    question: How do I upload a PNG or TTF font without base64?
  - id: importAsset
    intent: Import an asset from a URL or base64
    question: Can I import an image into Rendry from a public URL?
  - id: deleteAsset
    intent: Delete an uploaded asset
    question: How do I delete an image I uploaded?
  - id: importPdfPage
    intent: Import a PDF page as a template
    question: Can I turn a PDF page into a text-free background image?
  - id: createUpload
    intent: Create a one-use upload session
    question: How do I upload a large file in parts without an asset slot?
  - id: putUpload
    intent: Store a file using an upload session
    question: How do I finish uploading a file once I have an upload session token?
  - id: aiStyle
    intent: Save, list, delete or upgrade an art style
    question: How do I save a set of reference images as an art style?
  phrasing_ops: 8
  slug: rendry-io-assets-api
- baseURL: https://rendry.io/api/v1
  baseurl_source: declared
  description: The Batch Tasks API from rendry-io — 8 operation(s) for batch tasks.
  name: rendry-io Batch Tasks API
  phrasing_intents:
  - id: createBatchTask
    intent: Queue a batch of up to 200 renders
    question: How do I render a whole table of data against a template in one batch?
  - id: previewBatchTask
    intent: Preview a batch mapping before queuing
    question: Can I see how my table columns map to template variables before queuing a batch?
  - id: getBatchTask
    intent: Check a batch task's progress
    question: Has my batch finished rendering yet?
  - id: downloadBatchArchive
    intent: Download a finished batch as a ZIP
    question: Where do I download the ZIP of a finished batch?
  - id: createGuestBatch
    intent: Render a batch without logging in
    question: Can I render a gallery template batch without an account?
  - id: previewGuestBatch
    intent: Preview a guest batch mapping
    question: Can I preview a guest batch mapping without queuing anything?
  - id: getGuestBatch
    intent: Check a guest batch's status
    question: Has my guest batch finished, and did it deliver?
  - id: downloadGuestBatchArchive
    intent: Download a guest batch ZIP
    question: How do I download the ZIP of a guest batch?
  phrasing_ops: 8
  slug: rendry-io-batch-tasks-api
- baseURL: https://rendry.io/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Capabilities API from rendry-io — 1 operation(s) for capabilities.
  name: rendry-io Capabilities API
  phrasing_intents:
  - id: getCapabilities
    intent: List the image generation capabilities
    question: What layer types and fonts can I use for image generation?
  phrasing_ops: 1
  slug: rendry-io-capabilities-api
- baseURL: https://rendry.io/api/v1
  baseurl_source: declared
  description: The Components API from rendry-io — 1 operation(s) for components.
  name: rendry-io Components API
  phrasing_intents:
  - id: getComponents
    intent: Browse the component library
    question: What ready-made blocks can I drop into my presets?
  phrasing_ops: 1
  slug: rendry-io-components-api
- baseURL: https://rendry.io/api/v1
  baseurl_source: declared
  description: The Design Guide API from rendry-io — 1 operation(s) for design guide.
  name: rendry-io Design Guide API
  phrasing_intents:
  - id: getDesignGuide
    intent: Read the design playbook
    question: What composition rails and palettes does the design playbook give?
  phrasing_ops: 1
  slug: rendry-io-design-guide-api
- baseURL: https://rendry.io/api/v1
  baseurl_source: declared
  description: The Documents API from rendry-io — 3 operation(s) for documents.
  name: rendry-io Documents API
  phrasing_intents:
  - id: listDocuments
    intent: List my document templates
    question: Which document templates do I have saved?
  - id: createDocument
    intent: Save a new multi-page document
    question: How do I save a new document made of several pages, some copied from presets?
  - id: getDocument
    intent: Get one document template
    question: How do I see the pages of a specific document template?
  - id: updateDocument
    intent: Update a document template
    question: How do I change the pages of an existing document template?
  - id: deleteDocument
    intent: Delete a document template
    question: How do I delete a document template?
  - id: getDocumentInputs
    intent: Describe a document's integration fields
    question: Which fields does a document template map to native integrations?
  phrasing_ops: 6
  slug: rendry-io-documents-api
- baseURL: https://rendry.io/api/v1
  baseurl_source: declared
  description: The Embed API from rendry-io — 6 operation(s) for embed.
  name: rendry-io Embed API
  phrasing_intents:
  - id: listEmbedOrigins
    intent: List registered parent origins for embeds
    question: Which parent origins are allowed to embed the editor?
  - id: setEmbedOrigin
    intent: Enable or disable an embed parent origin
    question: How do I allow a new origin to embed the editor?
  - id: issueEmbedSession
    intent: Issue a one-use editor embed session
    question: How do I issue a one-use session for a customer to edit a template?
  - id: revokeEmbedSession
    intent: Revoke an editor embed session
    question: How do I revoke an embed session before it expires?
  - id: getEmbedEditor
    intent: Open the embed editor wrapper
    question: How do I open the editor wrapper for an embed session?
  - id: redeemEmbedSession
    intent: Redeem an embed bootstrap secret
    question: How does the editor wrapper redeem its bootstrap secret?
  - id: getEmbedBrandLogo
    intent: Get the current embed brand logo
    question: What logo is shown in the embed editor?
  phrasing_ops: 7
  slug: rendry-io-embed-api
- baseURL: https://rendry.io/api/v1
  baseurl_source: declared
  description: The Files API from rendry-io — 1 operation(s) for files.
  name: rendry-io Files API
  phrasing_intents:
  - id: getFile
    intent: Fetch a rendered file or preview
    question: How do I download a rendered image or preview?
  phrasing_ops: 1
  slug: rendry-io-files-api
- baseURL: https://rendry.io/api/v1
  baseurl_source: declared
  description: The Generations API from rendry-io — 1 operation(s) for generations.
  name: rendry-io Generations API
  phrasing_intents:
  - id: listGenerations
    intent: List my generation jobs
    question: Which image generation jobs has my account run?
  phrasing_ops: 1
  slug: rendry-io-generations-api
- baseURL: https://rendry.io/api/v1
  baseurl_source: declared
  description: The Images API from rendry-io — 5 operation(s) for images.
  name: rendry-io Images API
  phrasing_intents:
  - id: extractObject
    intent: Cut one object out of a photo
    question: How do I cut a specific object out of a photo by pointing at it?
  - id: getImagePalette
    intent: Get the dominant colours of a photo
    question: What are the dominant colours in a photo, and which roles do they play?
  - id: removeBackground
    intent: Remove the background from a photo
    question: How do I cut a person out of a photo and keep a transparent background?
  - id: searchImages
    intent: Search licensed stock photos
    question: How do I find royalty-free photos of a concept?
  - id: generateImage
    intent: Generate AI images and save them
    question: How do I generate an AI image from a text prompt?
  phrasing_ops: 5
  slug: rendry-io-images-api
- baseURL: https://rendry.io/api/v1
  baseurl_source: declared
  description: The Mcp API from rendry-io — 1 operation(s) for mcp.
  name: rendry-io MCP API
  phrasing_intents:
  - id: callMcp
    intent: Send an MCP JSON-RPC request over HTTP
    question: How do I call the Model Context Protocol over HTTP for an agent?
  phrasing_ops: 1
  slug: rendry-io-mcp-api
- baseURL: https://rendry.io/api/v1
  baseurl_source: declared
  description: The Presets API from rendry-io — 9 operation(s) for presets.
  name: rendry-io Presets API
  phrasing_intents:
  - id: listPresets
    intent: List my templates
    question: What templates have I saved in Rendry?
  - id: createPreset
    intent: Create a template from JSON
    question: How do I create a template from a JSON DSL description?
  - id: getPreset
    intent: Get a template with its layers and placeholders
    question: What does a template contain, and how do I render it?
  - id: updatePreset
    intent: Patch a template by layer id
    question: Can I edit a template by patching its layers by id?
  - id: deletePreset
    intent: Delete one template version
    question: How do I delete a single version of a template?
  - id: addPresetComponents
    intent: Insert a ready-made block into a template
    question: How do I drop a CTA button or sale ribbon into a template?
  - id: setCurrentPreset
    intent: Save over a template's latest version
    question: How do I edit the newest version of a template in place?
  - id: deletePresetGroup
    intent: Delete a template and free its slot
    question: How do I remove a template and its whole history?
  phrasing_ops: 13
  slug: rendry-io-presets-api
- baseURL: https://rendry.io/api/v1
  baseurl_source: declared
  description: The Principal API from rendry-io — 1 operation(s) for principal.
  name: rendry-io Principal API
  phrasing_intents:
  - id: getPrincipal
    intent: Read the current credential authority
    question: Which account, role and credential mode is my current authority?
  phrasing_ops: 1
  slug: rendry-io-principal-api
- baseURL: https://rendry.io/api/v1
  baseurl_source: declared
  description: The Render API from rendry-io — 10 operation(s) for render.
  name: rendry-io Render API
  phrasing_intents:
  - id: renderAsync
    intent: Render an image asynchronously
    question: How do I render a branded image and get its URL later?
  - id: renderBatch
    intent: Render many images from one template
    question: Can I render a hundred customer invoices from a template in one call?
  - id: renderDocument
    intent: Render a multi-page PDF or HTML document
    question: How do I render a multi-page PDF from a saved document?
  - id: renderPreview
    intent: Render a quick preview of a design
    question: Can I see a quick JPEG preview of a design before rendering it?
  - id: getRenderStatus
    intent: Check a render job's status
    question: Has my asynchronous render finished yet?
  - id: renderSync
    intent: Render an image synchronously
    question: Can I render an image and get its PNG URL in the same call?
  - id: listRenderCompletions
    intent: List finished render jobs
    question: Which render jobs have finished recently?
  - id: listCompletionSubscriptions
    intent: List render completion subscriptions
    question: Which callbacks am I subscribed to for render completions?
  phrasing_ops: 11
  slug: rendry-io-render-api
- baseURL: https://rendry.io/api/v1
  baseurl_source: declared
  description: The Rendering API from rendry-io — 1 operation(s) for rendering.
  name: rendry-io Rendering API
  phrasing_intents:
  - id: prepareArt
    intent: Quote or prepare a preset's art
    question: How do I get a price quote before rendering a preset?
  phrasing_ops: 1
  slug: rendry-io-rendering-api
- baseURL: https://rendry.io/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Templates API from rendry-io — 3 operation(s) for templates.
  name: rendry-io Templates API
  phrasing_intents:
  - id: listTemplates
    intent: Browse the public template gallery
    question: What ready-made designs are in the public template gallery?
  - id: getTemplate
    intent: Get a template's canvas and layers
    question: What canvas and layer definitions does a template have?
  - id: cloneTemplate
    intent: Clone a gallery template into my account
    question: How do I copy a public template into my own presets?
  phrasing_ops: 3
  slug: rendry-io-templates-api
- baseURL: https://rendry.io/api/v1
  baseurl_source: declared
  description: The U API from rendry-io — 1 operation(s) for u.
  name: rendry-io U API
  phrasing_intents:
  - id: getPublicRender
    intent: Render a published template by its public link
    question: How do I render an image from a published template link anyone can use?
  phrasing_ops: 1
  slug: rendry-io-u-api
- baseURL: https://rendry.io/api/v1
  baseurl_source: declared
  description: The User API from rendry-io — 5 operation(s) for user.
  name: rendry-io User API
  phrasing_intents:
  - id: getUserLimits
    intent: Check plan limits and credit balance
    question: How many credits do I have left on my plan?
  - id: getUserUsage
    intent: Get plan usage and reset date
    question: When does my plan quota reset?
  - id: listApiKeys
    intent: List my account's API keys
    question: Which API keys have I issued for my account?
  - id: createApiKey
    intent: Issue a scoped API key
    question: How do I create an API key that can only render test images?
  - id: deleteApiKey
    intent: Revoke an API key
    question: How do I revoke an API key I no longer use?
  - id: getAccountDeletion
    intent: Preview what deleting my account costs
    question: What would happen if I deleted my account?
  - id: deleteAccount
    intent: Close and delete my account
    question: How do I permanently close my account?
  phrasing_ops: 7
  slug: rendry-io-user-api
artifact_total: 61
common:
- group: other
  href: https://artifacts.apis.io/rendry-io/capabilities/rendry-io-capability-edges.yml
  title: rendry-io Business Capability Map
  type: CapabilityMap
  url: capabilities/rendry-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rendry-io/agentic-access/rendry-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rendry-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rendry-io/plans/rendry-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rendry-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rendry-io/rules/rendry-io-rules.yml
  title: ''
  type: Spectral
  url: rules/rendry-io-rules.yml
- group: design
  href: https://artifacts.apis.io/rendry-io/json-ld/rendry-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rendry-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/rendry-io/vocabulary/rendry-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rendry-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rendry-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rendry-io/data-model/rendry-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rendry-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/rendry-io/authentication/rendry-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rendry-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/rendry-io/errors/rendry-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rendry-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rendry-io/conformance/rendry-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rendry-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rendry-io/llms/rendry-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rendry-io-llms.txt
- group: other
  href: https://artifacts.apis.io/rendry-io/hosts/rendry-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rendry-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/rendry-io/security/rendry-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rendry-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rendry.io/
- group: docs
  title: ''
  type: Documentation
  url: https://rendry.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://rendry.io/api/v1/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://rendry.io/docs
- group: operate
  title: ''
  type: Support
  url: https://rendry.io/contacts
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rendry.io/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rendry.io/legal#privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://rendry.io/#pricing
- group: commercial
  href: https://artifacts.apis.io/rendry-io/terms/rendry-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rendry-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rendry-io/privacy/rendry-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rendry-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rendry-io/eligibility/rendry-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rendry-io-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://rendry.io/.well-known/skills/index.json
created: '2026-10-31'
description: Rendry provides a template‑based image, PDF and HTML rendering service accessible via a REST API and a Machine‑Control‑Protocol (MCP) for external AI agents. Developers can design reusable templates in a visual editor, then generate PNG, JPEG, WebP, PDF or self‑contained HTML documents from structured data. The platform offers free starter credits, pay‑as‑you‑go credit packs, and a rich set of tools for batch rendering, image processing, and integration with AI workflows. Rendry’s API includes endpoints for rendering documents, managing templates, and accessing a catalog of pre‑built designs, all documented with OpenAPI and MCP specifications.
finops:
- has_sources: true
  method: derived
  name: rendry-io Finops
  primary_unit: ''
  service_category: ''
  slug: rendry-io-finops
  template: true
image: https://rendry.io/favicon.svg
json_schemas:
- name: AccountMember
  property_count: 3
  slug: rendry-io-account-member
- name: Account
  property_count: 5
  slug: rendry-io-account
- name: APIKey
  property_count: 8
  slug: rendry-io-apikey
- name: BatchTaskAccepted
  property_count: 5
  slug: rendry-io-batch-task-accepted
- name: BatchTaskPreview
  property_count: 9
  slug: rendry-io-batch-task-preview
- name: BatchTaskStatus
  property_count: 13
  slug: rendry-io-batch-task-status
- name: Capabilities
  property_count: 5
  slug: rendry-io-capabilities
- name: ClonedPreset
  property_count: 6
  slug: rendry-io-cloned-preset
- name: Cutout
  property_count: 7
  slug: rendry-io-cutout
- name: DeliverTo
  property_count: 1
  slug: rendry-io-deliver-to
- name: DocumentCreateInput
  property_count: 0
  slug: rendry-io-document-create-input
- name: DocumentOverview
  property_count: 9
  slug: rendry-io-document-overview
- name: DocumentRequest
  property_count: 17
  slug: rendry-io-document-request
- name: DocumentTemplate
  property_count: 8
  slug: rendry-io-document-template
- name: EmbedBrandRequest
  property_count: 3
  slug: rendry-io-embed-brand-request
- name: EmbedSession
  property_count: 11
  slug: rendry-io-embed-session
- name: GenerateImageReply
  property_count: 15
  slug: rendry-io-generate-image-reply
- name: GenerateImageRequest
  property_count: 8
  slug: rendry-io-generate-image-request
- name: GenerationsResponse
  property_count: 2
  slug: rendry-io-generations-response
- name: IntegrationInputs
  property_count: 2
  slug: rendry-io-integration-inputs
- name: PDFPassword
  property_count: 0
  slug: rendry-io-pdfpassword
- name: PhotoPalette
  property_count: 5
  slug: rendry-io-photo-palette
- name: PrepareArtReply
  property_count: 0
  slug: rendry-io-prepare-art-reply
- name: PrepareArtRequest
  property_count: 4
  slug: rendry-io-prepare-art-request
- name: PresetInput
  property_count: 10
  slug: rendry-io-preset-input
- name: Preset
  property_count: 16
  slug: rendry-io-preset
- name: Principal
  property_count: 9
  slug: rendry-io-principal
- name: RenderJobStatus
  property_count: 26
  slug: rendry-io-render-job-status
- name: RenderWatermark
  property_count: 1
  slug: rendry-io-render-watermark
- name: SyncRenderResponse
  property_count: 16
  slug: rendry-io-sync-render-response
- name: TemplateIndex
  property_count: 11
  slug: rendry-io-template-index
- name: TextFit
  property_count: 27
  slug: rendry-io-text-fit
- name: UserLimits
  property_count: 8
  slug: rendry-io-user-limits
jsonld:
- class_count: 113
  name: Rendry Io Context
  property_count: 428
  slug: rendry-io-context
layout: provider
modified: '2026-10-31'
name: rendry-io
nav: Providers
network: true
overview: 'rendry-io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Accounts API, Assets API, Batch Tasks API, and 16 more. Tagged areas include Company, Image Rendering, PDF Generation, Template Engine, and AI Integration.


  The rendry-io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  rendry-io''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, and 20 more developer resources.'
plans:
- name: rendry-io Plans Pricing
  plan_count: 5
  slug: rendry-io-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: rendry-io Rate Limits
  slug: rendry-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: rendry-io API Rules
  rule_count: 13
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 1
  slug: rendry-io-rules
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.37
  coverage:
    artifact_dirs: 41
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 73.4
    developer_ergonomics: 50.5
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rendry-io/rendry-io-2026-11-03T142149.png
security:
- kind: authentication
  name: rendry-io Authentication
  slug: rendry-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: rendry-io Domain Security
  slug: rendry-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: rendry-io-main
  slug: rendry-io-main
  url: https://artifacts.apis.io/rendry-io/skills/rendry-io-main.md
slug: rendry-io
tags:
- Company
- Image Rendering
- PDF Generation
- Template Engine
- AI Integration
website: https://rendry.io/
---
