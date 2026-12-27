---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: bitbybit-dev Agentic Access
  operation_count: 32
  slug: bitbybit-dev-agentic-access
  summary_line: 32 operations · 22 acting
api_count: 1
apis:
- baseURL: https://api.bitbybit.dev
  baseurl_source: declared
  description: The CAD Operations API from bitbybit-dev — 3 operation(s) for cad operations.
  name: bitbybit-dev CAD Operations API
  phrasing_intents:
  - id: postApiV1CadExecute
    intent: Run one CAD operation
    question: How do I create a box with a single operation?
  - id: postApiV1CadPipeline
    intent: Run a sequence of CAD operations
    question: How do I create a model by chaining several CAD operations?
  - id: postApiV1CadCompound
    intent: Run independent CAD operations in parallel
    question: How do I generate several models at once without dependencies?
  phrasing_ops: 3
  slug: bitbybit-dev-cad-operations-api
- baseURL: https://api.bitbybit.dev
  baseurl_source: declared
  description: The Convert API from bitbybit-dev — 4 operation(s) for convert.
  name: bitbybit-dev Convert API
  phrasing_intents:
  - id: postApiV1ConvertStepToGltf
    intent: Convert a STEP file to glTF
    question: How do I turn a STEP file into a glTF model?
  - id: postApiV1ConvertStepToGltfAdvanced
    intent: Convert STEP to glTF with advanced options
    question: Can I choose the coordinate system when converting STEP to glTF?
  - id: postApiV1ConvertStepToGltfWithDraco
    intent: Convert STEP to compressed Draco glTF
    question: Can I get a Draco-compressed glTF file from a STEP model?
  - id: postApiV1ConvertStepToGltfAdvancedWithDraco
    intent: Convert STEP to Draco glTF with advanced options
    question: Can I combine Draco compression with advanced STEP to glTF options?
  phrasing_ops: 4
  slug: bitbybit-dev-convert-api
- baseURL: https://api.bitbybit.dev
  baseurl_source: declared
  description: The Files API from bitbybit-dev — 4 operation(s) for files.
  name: bitbybit-dev Files API
  phrasing_intents:
  - id: postApiV1FilesUpload
    intent: Request a pre-signed upload URL
    question: How do I upload a CAD file to Bitbybit for conversion?
  - id: getApiV1Files
    intent: List uploaded files
    question: Which CAD files have I uploaded?
  - id: getApiV1FilesByFileId
    intent: Get a file's details and download URL
    question: Where do I download a file I uploaded?
  - id: deleteApiV1FilesByFileId
    intent: Delete an uploaded file
    question: How do I permanently delete a CAD file I uploaded?
  - id: postApiV1FilesByFileIdConfirm
    intent: Confirm an upload to a pre-signed URL
    question: How do I mark an upload as confirmed after PUTting to the pre-signed URL?
  phrasing_ops: 5
  slug: bitbybit-dev-files-api
- baseURL: https://api.bitbybit.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from bitbybit-dev — 1 operation(s) for health.
  name: bitbybit-dev Health API
  phrasing_intents:
  - id: getHealth
    intent: Check the CAD Cloud API health
    question: Is the Bitbybit CAD Cloud API up and ready?
  phrasing_ops: 1
  slug: bitbybit-dev-health-api
- baseURL: https://api.bitbybit.dev
  baseurl_source: declared
  description: The Models API from bitbybit-dev — 5 operation(s) for models.
  name: bitbybit-dev Models API
  phrasing_intents:
  - id: getApiV1Models
    intent: List available parametric models
    question: Which parametric models can I generate?
  - id: postApiV1ModelsDefinitions
    intent: Get parameter schemas for models
    question: What parameters and defaults does a model need?
  - id: postApiV1ModelsByModelName
    intent: Generate a parametric model
    question: How do I generate a dragon cup model?
  - id: postApiV1ModelsByModelNameBatch
    intent: Generate a batch of a model
    question: Can I generate several dragon cups with different parameters in one request?
  - id: getApiV1ModelsByModelNameParams
    intent: Get a model's parameter schema
    question: What parameters does a dragon cup model take?
  phrasing_ops: 5
  slug: bitbybit-dev-models-api
- baseURL: https://api.bitbybit.dev
  baseurl_source: declared
  description: The Models - Dragon Cup API from bitbybit-dev — 1 operation(s) for models - dragon cup.
  name: bitbybit-dev Models - Dragon Cup API
  phrasing_intents:
  - id: postApiV1ModelsDragonCup
    intent: Build a dragon-scale cup model
    question: How do I generate a parametric dragon-scale cup with a twisted body?
  phrasing_ops: 1
  slug: bitbybit-dev-models-dragon-cup-api
- baseURL: https://api.bitbybit.dev
  baseurl_source: declared
  description: The Models - Phone Nest API from bitbybit-dev — 1 operation(s) for models - phone nest.
  name: bitbybit-dev Models - Phone Nest API
  phrasing_intents:
  - id: postApiV1ModelsPhoneNest
    intent: Build a parametric phone nest model
    question: How do I generate a 3D-printable phone stand with a cradle?
  phrasing_ops: 1
  slug: bitbybit-dev-models-phone-nest-api
- baseURL: https://api.bitbybit.dev
  baseurl_source: declared
  description: The Sheet Metal API from bitbybit-dev — 5 operation(s) for sheet metal.
  name: bitbybit-dev Sheet Metal API
  phrasing_intents:
  - id: postApiV1CadProUnfoldFaceToFlat
    intent: Flatten one face of a sheet metal part
    question: How do I flatten a single developable face of a sheet metal part to flat geometry?
  - id: postApiV1CadProUnfoldFaceReport
    intent: Report unfold metrics for one face
    question: Can I get developability and area metrics for a single face before unfolding it?
  - id: postApiV1CadProUnfoldSolidToFlat
    intent: Flatten all solids of a sheet metal part
    question: How do I unfold every solid in a sheet metal part into one flat pattern?
  - id: postApiV1CadProUnfoldSolidReport
    intent: Report unfold metrics for all solids
    question: Can I get per-solid unfold metrics for every solid in a sheet metal part?
  - id: postApiV1CadProUnfoldSolid
    intent: Flatten all solids and report metrics
    question: Can I unfold every solid in a sheet metal part and get per-solid metrics in one call?
  phrasing_ops: 5
  slug: bitbybit-dev-sheet-metal-api
- baseURL: https://api.bitbybit.dev
  baseurl_source: declared
  description: The Tasks API from bitbybit-dev — 6 operation(s) for tasks.
  name: bitbybit-dev Tasks API
  phrasing_intents:
  - id: getApiV1Tasks
    intent: List my CAD generation tasks
    question: Which CAD generation tasks are still running?
  - id: getApiV1TasksByTaskId
    intent: Check a CAD task's status
    question: Has my CAD model finished processing?
  - id: deleteApiV1TasksByTaskId
    intent: Cancel a CAD task
    question: Can I cancel a CAD task that is still queued?
  - id: getApiV1TasksByTaskIdResult
    intent: Download a CAD task's primary result
    question: Where do I download the main output of a finished CAD task?
  - id: getApiV1TasksByTaskIdResultByFormat
    intent: Download a CAD task result in a format
    question: Can I download a CAD task's output as a GLTF file?
  - id: getApiV1TasksByTaskIdResults
    intent: Download all results of a CAD task
    question: Can I get every output format of a CAD task in one call?
  - id: postApiV1TasksByTaskIdRetry
    intent: Retry a failed CAD task
    question: Can I re-run a CAD task that failed or was cancelled?
  phrasing_ops: 7
  slug: bitbybit-dev-tasks-api
artifact_total: 35
common:
- group: agent
  href: https://artifacts.apis.io/bitbybit-dev/mcp/bitbybit-dev-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/bitbybit-dev-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bitbybit-dev/agentic-access/bitbybit-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bitbybit-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/bitbybit-dev/rules/bitbybit-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/bitbybit-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/bitbybit-dev/json-ld/bitbybit-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bitbybit-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/bitbybit-dev/vocabulary/bitbybit-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bitbybit-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bitbybit-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bitbybit-dev/data-model/bitbybit-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bitbybit-dev-data-model.yml
- group: auth
  href: https://artifacts.apis.io/bitbybit-dev/authentication/bitbybit-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bitbybit-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/bitbybit-dev/errors/bitbybit-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bitbybit-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bitbybit-dev/conformance/bitbybit-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bitbybit-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bitbybit-dev/llms/bitbybit-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bitbybit-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/bitbybit-dev/hosts/bitbybit-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bitbybit-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/bitbybit-dev/vendors/bitbybit-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bitbybit-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/bitbybit-dev/packages/bitbybit-dev-packages.yml
  title: ''
  type: Packages
  url: packages/bitbybit-dev-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bitbybit.dev/terms-and-conditions
- group: build
  title: ''
  type: SDKs
  url: https://learn.bitbybit.dev/api/sdk/typescript/files
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bitbybit.dev/privacy-policy
- group: auth
  href: https://artifacts.apis.io/bitbybit-dev/security/bitbybit-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitbybit-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bitbybit.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bitbybit.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bitbybit.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.bitbybit.dev/learn/intro
- group: company
  title: ''
  type: Blog
  url: https://learn.bitbybit.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bitbybit-dev
- group: commercial
  title: ''
  type: Pricing
  url: https://bitbybit.dev/auth/pick-plan
- group: start
  title: ''
  type: SignUp
  url: https://bitbybit.dev/auth/sign-up
- group: start
  title: ''
  type: Login
  url: https://bitbybit.dev/auth/login
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/bitbybit-dev/workspace
- group: commercial
  href: https://artifacts.apis.io/bitbybit-dev/terms/bitbybit-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bitbybit-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bitbybit-dev/privacy/bitbybit-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bitbybit-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bitbybit-dev/eligibility/bitbybit-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bitbybit-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bitbybit-dev/ai-preferences/bitbybit-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bitbybit-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bitbybit-dev/data-license/bitbybit-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bitbybit-dev-data-license.yml
created: '2026-10-29'
description: Bitbybit provides a browser‑based 3D CAD and configurator platform that enables developers to create, render, and manipulate complex geometry using a rich TypeScript API. The service integrates multiple modeling kernels such as OpenCascade, JSCAD, Manifold, BabylonJS, Three.js and PlayCanvas, offering algorithms for shapes, boolean operations, meshing, curves, surfaces, and real‑time rendering. It also supplies cloud‑hosted editors, project galleries, and a marketplace of 3D models, targeting designers, engineers, and e‑commerce developers.
image: https://bitbybit.dev/logo-gold-small.png
json_schemas:
- name: BatchModelSubmissionBody
  property_count: 2
  slug: bitbybit-dev-batch-model-submission-body
- name: CancelTaskResponse
  property_count: 2
  slug: bitbybit-dev-cancel-task-response
- name: CompoundTaskAcceptedResponse
  property_count: 2
  slug: bitbybit-dev-compound-task-accepted-response
- name: DefinitionsBody
  property_count: 1
  slug: bitbybit-dev-definitions-body
- name: DragonCupBody
  property_count: 2
  slug: bitbybit-dev-dragon-cup-body
- name: FileUploadBody
  property_count: 4
  slug: bitbybit-dev-file-upload-body
- name: HealthResponse
  property_count: 2
  slug: bitbybit-dev-health-response
- name: ModelBatchDefinitionsResponse
  property_count: 2
  slug: bitbybit-dev-model-batch-definitions-response
- name: ModelSubmissionBody
  property_count: 2
  slug: bitbybit-dev-model-submission-body
- name: PhoneNestBody
  property_count: 2
  slug: bitbybit-dev-phone-nest-body
- name: PipelineBody
  property_count: 3
  slug: bitbybit-dev-pipeline-body
- name: StepToGltfBody
  property_count: 6
  slug: bitbybit-dev-step-to-gltf-body
- name: StepToGltfWithDracoBody
  property_count: 7
  slug: bitbybit-dev-step-to-gltf-with-draco-body
- name: TaskAcceptedResponse
  property_count: 2
  slug: bitbybit-dev-task-accepted-response
- name: TaskDetailResponse
  property_count: 2
  slug: bitbybit-dev-task-detail-response
- name: TaskListResponse
  property_count: 2
  slug: bitbybit-dev-task-list-response
- name: TaskResultResponse
  property_count: 2
  slug: bitbybit-dev-task-result-response
- name: TaskResultsResponse
  property_count: 2
  slug: bitbybit-dev-task-results-response
- name: UnfoldSolidBody
  property_count: 4
  slug: bitbybit-dev-unfold-solid-body
- name: UnfoldSolidToFlatBody
  property_count: 4
  slug: bitbybit-dev-unfold-solid-to-flat-body
jsonld:
- class_count: 89
  name: Bitbybit Dev Context
  property_count: 186
  slug: bitbybit-dev-context
layout: provider
modified: '2026-10-30'
name: bitbybit-dev
nav: Providers
network: true
overview: 'bitbybit-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including CAD Operations API, Convert API, Files API, and 6 more. Tagged areas include 3D CAD, TypeScript, Platform, Creative Coding, and Modeling.


  The bitbybit-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  bitbybit-dev''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 26 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: bitbybit-dev API Rules
  rule_count: 16
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 3
  slug: bitbybit-dev-rules
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.42
  coverage:
    artifact_dirs: 36
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 76.5
    developer_ergonomics: 57.4
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bitbybit-dev/bitbybit-dev-2026-11-03T121749.png
security:
- kind: authentication
  name: bitbybit-dev Authentication
  slug: bitbybit-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: bitbybit-dev Domain Security
  slug: bitbybit-dev-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: execute-cad
  slug: bitbybit-dev-execute-cad
  url: https://artifacts.apis.io/bitbybit-dev/skills/bitbybit-dev-execute-cad.md
slug: bitbybit-dev
tags:
- 3D CAD
- TypeScript
- Platform
- Creative Coding
- Modeling
website: https://bitbybit.dev/
---
