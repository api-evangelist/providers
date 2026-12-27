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
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 51
  human_in_the_loop: 3
  name: Centaur Labs Agentic Access
  operation_count: 76
  slug: centaur-labs-agentic-access
  summary_line: 76 operations · 51 acting · 3 human-in-the-loop
api_count: 5
apis:
- description: Public REST API for importing data and managing labeling projects, tasks, cases, assets, gold standards, prelabels, tags and for downloading aggregated labeling results. Split across several versioned
  name: Centaur Public API
  slug: centaur-public-api
- baseURL: https://api.centaurlabs.com
  baseurl_source: declared
  description: Set and remove gold standard answers and prelabels on the cases in a task.
  name: Centaur Labs Add and Manage Labels API
  phrasing_intents:
  - id: set_gold_standards_override_cases_goldStandards_public_v1_set_patch
    intent: Set gold standard answers for cases
    question: How do I set gold standard answers for a few cases in a labeling task?
  - id: unset_gs_from_problems_cases_goldStandards_public_v1_unset_delete
    intent: Remove gold standards from cases
    question: How do I clear gold standard answers from specific cases?
  - id: handler_set_prelabels_override_cases_prelabels_public_v1_set_put
    intent: Set prelabels for cases
    question: How do I set prelabel annotations on cases for a segmentation task?
  - id: handler_unset_prelabels_from_problems_cases_prelabels_public_v1_unset_delete
    intent: Remove prelabels from cases
    question: How do I clear prelabel annotations from specific cases?
  - id: unset_gs_from_task_tasks_goldStandards_public_v1_unset_delete
    intent: Remove gold standards from all cases in a task
    question: How do I clear gold standard answers from every case in a task?
  - id: handler_unset_prelabels_from_task_tasks_prelabels_public_v1_unset_delete
    intent: Remove prelabels from a labeling task
    question: How do I clear every prelabel annotation from a labeling task?
  phrasing_ops: 6
  slug: centaur-labs-add-and-manage-labels-api
- baseURL: https://api.centaurlabs.com
  baseurl_source: declared
  description: Create, update, list, and delete projects.
  name: Centaur Labs Add and Manage Projects API
  phrasing_intents:
  - id: create_project_public_projects_public_v1_add_post
    intent: Create a new project
    question: How do I create a new project in Centaur?
  - id: delete_project_projects_public_v1_delete_delete
    intent: Delete a project
    question: How do I delete a project by its ID?
  - id: get_project_projects_public_v1_get_get
    intent: Get a project's details
    question: What are the details of a specific project?
  - id: list_projects_projects_public_v1_list_get
    intent: List my projects
    question: Which projects do I have access to?
  - id: update_project_public_projects_public_v1_set_patch
    intent: Update a project
    question: How do I rename a project or change its description?
  phrasing_ops: 5
  slug: centaur-labs-add-and-manage-projects-api
- baseURL: https://api.centaurlabs.com
  baseurl_source: declared
  description: Create and configure labeling tasks, including their answer classes, label class groups, and instructions.
  name: Centaur Labs Add and Manage Tasks API
  phrasing_intents:
  - id: handler_add_answer_legacy_answers_public_v1_add_post
    intent: Add answer classes to a task (legacy)
    question: How do I add new answer classes to a task using the older answers endpoint?
  - id: handler_delete_answer_legacy_answers_public_v1_delete_delete
    intent: Remove an answer class from a task (legacy)
    question: How do I remove an answer class from a task with the legacy answers endpoint?
  - id: update_label_classes_answers_public_v1_update_patch
    intent: Rename an answer class on a task
    question: How do I rename an existing answer class on a task?
  - id: handler_add_answer_labelClasses_public_v1_add_post
    intent: Add answer classes to a task
    question: How do I add new answer classes to a labeling task?
  - id: handler_delete_answer_labelClasses_public_v1_delete_delete
    intent: Remove an answer class from a task
    question: How can I take a specific answer choice off a task?
  - id: handler_add_label_class_group_labelClasses_public_v1_groups_post
    intent: Create an answer group on a task
    question: How do I create a new answer group on a labeling task?
  - id: handler_list_label_class_groups_labelClasses_public_v1_groups_get
    intent: List a task's answer groups
    question: What answer groups are defined on a labeling task?
  - id: handler_reorder_label_class_groups_labelClasses_public_v1_groups_reorder_put
    intent: Reorder a task's answer groups
    question: How do I change the order of answer groups on a labeling task?
  phrasing_ops: 22
  slug: centaur-labs-add-and-manage-tasks-api
- baseURL: https://api.centaurlabs.com
  baseurl_source: declared
  description: Create, duplicate, update, and delete the individual cases that labelers work on.
  name: Centaur Labs Create and Manage Cases API
  phrasing_intents:
  - id: update_problem_cases_custom_v1_update_patch
    intent: Update an existing case
    question: How do I change the answers or notes on a case?
  - id: delete_case_cases_public_v1_delete_delete
    intent: Delete a case from a task
    question: How do I remove a single case from a labeling task?
  - id: handler_duplicate_case_cases_public_v1_duplicate_post
    intent: Duplicate cases into another task
    question: How do I copy labeled cases from one task into another?
  - id: add_asset_to_task_tasks_assets_public_v1_add_post
    intent: Create a case for one asset in a task
    question: How do I create a labeling case for a single asset?
  - id: add_imports_to_task_public_tasks_imports_public_v1_add_post
    intent: Add imports to a task
    question: How do I bring in new imports so they get labeled cases?
  phrasing_ops: 5
  slug: centaur-labs-create-and-manage-cases-api
- baseURL: https://api.centaurlabs.com
  baseurl_source: declared
  conformant_ops: 4
  description: The Get API Version API from Centaur Labs — 4 operation(s) for get api version.
  name: Centaur Labs Get API Version API
  phrasing_intents:
  - id: getReadsPublicV1Version
    intent: Get the public reads API version
    question: Which release version is the public reads API on?
  - id: getResultsPublicV1Version
    intent: Get the public results API v1 version
    question: What release version is the public results v1 API on?
  - id: getResultsPublicV2Version
    intent: Get the public results API v2 version
    question: Which release version is the public results v2 API on?
  - id: version_auth_public_v1_version_get
    intent: Get the public authorizer app version
    question: Which release version is the public authorizer app on?
  phrasing_ops: 4
  slug: centaur-labs-get-api-version-api
- baseURL: https://api.centaurlabs.com
  baseurl_source: declared
  description: The Get Case Results API from Centaur Labs — 2 operation(s) for get case results.
  name: Centaur Labs Get Case Results API
  phrasing_intents:
  - id: getResultsPublicV1Get
    intent: Get a labeling result (v1)
    question: How do I fetch the labeling result for one case with the v1 endpoint?
  - id: getResultsPublicV2Get
    intent: Get a labeling result (v2)
    question: How do I fetch the labeling result for one case with the v2 endpoint?
  phrasing_ops: 2
  slug: centaur-labs-get-case-results-api
- baseURL: https://api.centaurlabs.com
  baseurl_source: declared
  description: The Get Task Results API from Centaur Labs — 3 operation(s) for get task results.
  name: Centaur Labs Get Task Results API
  phrasing_intents:
  - id: getResultsPublicV1List
    intent: List labeling results for a task (v1)
    question: How do I list the labeled cases in a labeling task?
  - id: getResultsPublicV2GetResultsArchiveUrl
    intent: Get a download URL for labeling results (v2)
    question: Can I download all labeling results for a task as an archive?
  - id: getResultsPublicV2List
    intent: List labeling results for a task (v2)
    question: How do I page through labeling results for a task with the v2 API?
  phrasing_ops: 3
  slug: centaur-labs-get-task-results-api
- baseURL: https://api.centaurlabs.com
  baseurl_source: declared
  description: Import assets from cloud storage or URLs, and manage the resulting assets and file manifests.
  name: Centaur Labs Import and Manage Data API
  phrasing_intents:
  - id: shared_add_asset_override_assets_public_v1_add_post
    intent: Create text assets in a project
    question: How do I add a batch of text assets to a project?
  - id: shared_get_asset_assets_public_v1_get_get
    intent: Get one asset by content ID
    question: How do I fetch a single asset from a project by its content ID?
  - id: public_list_assets_assets_public_v1_list_get
    intent: List assets in a project
    question: Which assets exist in my project?
  - id: shared_list_series_assets_public_v1_listSeries_post
    intent: List series and study UUIDs for a project
    question: What series and study UUIDs are in a project?
  - id: shared_list_assets_v2_assets_public_v2_list_post
    intent: List and filter assets in a project
    question: How do I filter a project's assets by tag text or character count?
  - id: add_asset_and_case_from_file_cases_public_v1_addImageFromFile_post
    intent: Upload an image and create a case in one step
    question: How do I upload an image file and create a case for it in one call?
  - id: add_import_imports_public_v1_add_post
    intent: Start a cloud storage import
    question: How do I import files from an S3 URI into a project?
  - id: add_assets_from_urls_imports_public_v1_addAssetsFromURLs_post
    intent: Import assets from HTTPS URLs
    question: How do I import text assets by HTTPS URL?
  phrasing_ops: 15
  slug: centaur-labs-import-and-manage-data-api
- baseURL: https://api.centaurlabs.com
  baseurl_source: declared
  description: The Login API from Centaur Labs — 1 operation(s) for login.
  name: Centaur Labs Login API
  phrasing_intents:
  - id: login_auth_public_v1_login_post
    intent: Log in to a public API session
    question: How do I open a public API session with a username and password?
  phrasing_ops: 1
  slug: centaur-labs-login-api
- baseURL: https://api.centaurlabs.com
  baseurl_source: declared
  description: The Logout API from Centaur Labs — 1 operation(s) for logout.
  name: Centaur Labs Logout API
  phrasing_intents:
  - id: logout_auth_public_v1_logout_post
    intent: Invalidate my current API session
    question: How do I end my current API session?
  phrasing_ops: 1
  slug: centaur-labs-logout-api
- baseURL: https://api.centaurlabs.com
  baseurl_source: declared
  description: The masks-public API from Centaur Labs — 2 operation(s) for masks-public.
  name: Centaur Labs Masks Public API
  phrasing_intents:
  - id: public_commit_masks_route_masks_public_v1_commit_post
    intent: Commit uploaded masks to the permanent bucket
    question: How do I move my uploaded DICOMSEG or TIFF masks into the permanent bucket?
  - id: public_generate_presigned_urls_route_masks_public_v1_generate_presigned_urls_post
    intent: Get pre-signed URLs for mask uploads
    question: How do I upload DICOMSEG or TIFF masks directly to the permanent bucket?
  phrasing_ops: 2
  slug: centaur-labs-masks-public-api
- baseURL: https://api.centaurlabs.com
  baseurl_source: declared
  description: The Reads (Opinions) Lookup API from Centaur Labs — 1 operation(s) for reads (opinions) lookup.
  name: Centaur Labs Reads (Opinions) Lookup API
  phrasing_intents:
  - id: postReadsPublicV1Lookup
    intent: Look up specific reads in a task
    question: How do I fetch several specific opinions a reader gave on a task?
  phrasing_ops: 1
  slug: centaur-labs-reads-opinions-lookup-api
- baseURL: https://api.centaurlabs.com
  baseurl_source: declared
  description: The Refresh Token API from Centaur Labs — 1 operation(s) for refresh token.
  name: Centaur Labs Refresh Token API
  phrasing_intents:
  - id: refresh_token_auth_public_v1_refreshToken_post
    intent: Get a new access token
    question: How do I renew my access token when it expires?
  phrasing_ops: 1
  slug: centaur-labs-refresh-token-api
- baseURL: https://api.centaurlabs.com
  baseurl_source: declared
  description: Organize cases and assets by applying, removing, and listing tags.
  name: Centaur Labs Tags API
  phrasing_intents:
  - id: public_add_tag_tags_public_v1_add_post
    intent: Add a tag to cases in a task
    question: How do I tag several cases in a labeling task at once?
  - id: public_add_asset_tag_tags_public_v1_asset_add_post
    intent: Add a category tag to assets
    question: How do I tag a set of assets with a category like 'bad'?
  - id: public_remove_asset_tag_tags_public_v1_asset_delete_delete
    intent: Remove a category tag from assets
    question: How do I take a category tag off an asset?
  - id: public_list_asset_tags_tags_public_v1_asset_list_get
    intent: List category tags on an asset
    question: Which category tags are currently on an asset?
  - id: public_remove_tag_tags_public_v1_delete_delete
    intent: Remove a tag from cases in a task
    question: How do I take a tag off cases in a labeling task?
  - id: public_list_tags_tags_public_v1_list_get
    intent: List an organization's tags
    question: What tags exist across my organization?
  phrasing_ops: 6
  slug: centaur-labs-tags-api
- baseURL: https://api.centaurlabs.com
  baseurl_source: declared
  description: The Test Token API from Centaur Labs — 1 operation(s) for test token.
  name: Centaur Labs Test Token API
  phrasing_intents:
  - id: test_token_auth_public_v1_testToken_post
    intent: Check that the current token is valid
    question: Is my current test token still valid?
  phrasing_ops: 1
  slug: centaur-labs-test-token-api
- baseURL: https://api.centaurlabs.com
  baseurl_source: declared
  conformant_ops: 1
  description: Report the running version of the Ingest API.
  name: Centaur Labs Version API
  phrasing_intents:
  - id: get_version_imports_public_api_v1_version_get
    intent: Get the ingest API version
    question: Which version of the ingest API is this?
  phrasing_ops: 1
  slug: centaur-labs-version-api
artifact_total: 63
common:
- group: other
  href: https://artifacts.apis.io/centaur-labs/capabilities/centaur-labs-capability-edges.yml
  title: Centaur Labs Business Capability Map
  type: CapabilityMap
  url: capabilities/centaur-labs-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/centaur-labs/agentic-access/centaur-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/centaur-labs-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/centaur-labs/rules/centaur-labs-rules.yml
  title: ''
  type: Spectral
  url: rules/centaur-labs-rules.yml
- group: design
  href: https://artifacts.apis.io/centaur-labs/json-ld/centaur-labs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/centaur-labs-context.jsonld
- group: design
  href: https://artifacts.apis.io/centaur-labs/vocabulary/centaur-labs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/centaur-labs-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/centaur-labs/errors/centaur-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/centaur-labs-problem-types.yml
- group: other
  href: https://artifacts.apis.io/centaur-labs/hosts/centaur-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/centaur-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/centaur-labs/vendors/centaur-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/centaur-labs-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://go.centaurlabs.com/playground
- group: company
  title: ''
  type: Newsroom
  url: https://centaur.ai/news
- group: company
  title: ''
  type: Website
  url: https://www.centaurlabs.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://go.centaurlabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.centaurlabs.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.centaurlabs.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.centaurlabs.com/docs/getting-started-1
- group: company
  title: ''
  type: Blog
  url: https://centaur.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://docs.centaurlabs.com/docs/get-support
- group: start
  title: ''
  type: SignUp
  url: https://go.centaurlabs.com/signup
- group: start
  title: ''
  type: Login
  url: https://go.centaurlabs.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://centaur.ai/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.centaurlabs.com/changelog/welcome-to-centaur
- group: auth
  href: https://artifacts.apis.io/centaur-labs/conformance/centaur-labs-conformance.yml
  title: ''
  type: Compliance
  url: conformance/centaur-labs-conformance.yml
- group: auth
  href: https://artifacts.apis.io/centaur-labs/security/centaur-labs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/centaur-labs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/centaur-labs/security/centaur-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/centaur-labs-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/centaur-labs/well-known/centaur-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/centaur-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/centaur-labs/privacy/centaur-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/centaur-labs-privacy-policy.yml
created: '2026-07-17'
description: Centaur Labs (centaur.ai) provides expert data annotation and labeling for healthcare and scientific AI. Its platform combines large crowds of vetted human experts with AI models in a competitive "collective intelligence" model to produce high-quality, aggregated training labels across images, text, audio, video, waveform and DICOM medical imaging. Centaur exposes a public REST API (api.centaurlabs.com) for importing data, creating and managing labeling projects, tasks, cases, gold standards, tags and prelabels, and for downloading aggregated results. The company is SOC 2 Type II audited and HIPAA compliant, was founded by Erik Duhaime out of the MIT Center for Collective Intelligence, and is backed by Accel and Matrix Partners.
image: https://files.readme.io/90ad1dc-small-Centaur_Labs_black3x.png
json_schemas:
- name: AddAssetTagRequest
  property_count: 3
  slug: centaur-labs-add-asset-tag-request
- name: AddAssetToTaskBody
  property_count: 3
  slug: centaur-labs-add-asset-to-task-body
- name: AddAssetToTaskResponse
  property_count: 1
  slug: centaur-labs-add-asset-to-task-response
- name: AddImportsToTaskBody
  property_count: 3
  slug: centaur-labs-add-imports-to-task-body
- name: AddTagRequest
  property_count: 4
  slug: centaur-labs-add-tag-request
- name: CaseResultList
  property_count: 4
  slug: centaur-labs-case-result-list
- name: CaseResult
  property_count: 19
  slug: centaur-labs-case-result
- name: CommitMasksRequestPublicApi
  property_count: 2
  slug: centaur-labs-commit-masks-request-public-api
- name: CommitMasksResponse
  property_count: 2
  slug: centaur-labs-commit-masks-response
- name: CreateProjectParams
  property_count: 7
  slug: centaur-labs-create-project-params
- name: DatabaseExistingProblem
  property_count: 6
  slug: centaur-labs-database-existing-problem
- name: DuplicateCaseFields
  property_count: 11
  slug: centaur-labs-duplicate-case-fields
- name: ExistingTaskClassification
  property_count: 19
  slug: centaur-labs-existing-task-classification
- name: ExistingTaskClassification_V2
  property_count: 20
  slug: centaur-labs-existing-task-classification-v2
- name: ExistingTaskRange
  property_count: 19
  slug: centaur-labs-existing-task-range
- name: ExistingTaskSegmentation
  property_count: 19
  slug: centaur-labs-existing-task-segmentation
- name: GeneratePresignedURLsRequest
  property_count: 3
  slug: centaur-labs-generate-presigned-urls-request
- name: GeneratePresignedURLsResponse
  property_count: 3
  slug: centaur-labs-generate-presigned-urls-response
- name: ListAssetTagsResponse
  property_count: 1
  slug: centaur-labs-list-asset-tags-response
- name: ListTagsResponse
  property_count: 3
  slug: centaur-labs-list-tags-response
- name: MessageResponse
  property_count: 1
  slug: centaur-labs-message-response
- name: ProjectListResponse
  property_count: 4
  slug: centaur-labs-project-list-response
- name: ProjectResponse
  property_count: 11
  slug: centaur-labs-project-response
- name: PublicLoginRequest
  property_count: 2
  slug: centaur-labs-public-login-request
- name: PublicLoginResponse
  property_count: 8
  slug: centaur-labs-public-login-response
- name: ReadsLookupRequest
  property_count: 3
  slug: centaur-labs-reads-lookup-request
- name: ReadsLookup
  property_count: 3
  slug: centaur-labs-reads-lookup
- name: RefreshTokenResponse
  property_count: 1
  slug: centaur-labs-refresh-token-response
- name: ResponseSummary
  property_count: 2
  slug: centaur-labs-response-summary
- name: ResultListV1
  property_count: 4
  slug: centaur-labs-result-list-v1
- name: ResultV1
  property_count: 16
  slug: centaur-labs-result-v1
- name: SetGoldStandardRequest
  property_count: 1
  slug: centaur-labs-set-gold-standard-request
- name: SetGoldStandardResponse
  property_count: 1
  slug: centaur-labs-set-gold-standard-response
- name: SetPreLabelRequest
  property_count: 1
  slug: centaur-labs-set-pre-label-request
- name: TaskClassification_V2
  property_count: 16
  slug: centaur-labs-task-classification-v2
- name: TaskRange_V2
  property_count: 16
  slug: centaur-labs-task-range-v2
- name: UpdateProjectParams
  property_count: 5
  slug: centaur-labs-update-project-params
- name: VersionResponse
  property_count: 1
  slug: centaur-labs-version-response
jsonld:
- class_count: 120
  name: Centaur Labs Context
  property_count: 203
  slug: centaur-labs-context
layout: provider
modified: '2026-07-18'
name: Centaur Labs
nav: Providers
network: true
overview: 'Centaur Labs publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Add and Manage Labels API, Add and Manage Projects API, Add and Manage Tasks API, and 14 more. Tagged areas include Company, Artificial Intelligence, Data Annotation, Data Labeling, and Machine Learning.


  The Centaur Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Centaur Labs'' developer surface includes sandbox, documentation, API reference, getting-started guide, engineering blog, support, signup flow, and 19 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Centaur Labs API Rules
  rule_count: 14
  severity_counts:
    error: 7
    hint: 0
    info: 2
    warn: 5
  slug: centaur-labs-rules
score:
  band: developing
  composite: 50.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.56
      facet: regulatory
      mean: 12.1
      score: 15.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.88
  coverage:
    artifact_dirs: 30
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 35.6
    contract_quality: 79.2
    developer_ergonomics: 55.2
    discoverability: 80.4
    operational_transparency: 21.4
  previous_composite: 50.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/centaur-labs/centaur-labs-2026-07-25T204921.png
security:
- kind: authentication
  name: Centaur Labs Authentication
  slug: centaur-labs-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Centaur Labs Domain Security
  slug: centaur-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Centaur Labs Trust Center
  slug: centaur-labs-trust-center
  summary_line: SOC 2 Type II, HIPAA
skill_count: 2
skills:
- name: download-labeling-results
  slug: centaur-labs-download-labeling-results
  url: https://artifacts.apis.io/centaur-labs/skills/centaur-labs-download-labeling-results.md
- name: import-data-for-labeling
  slug: centaur-labs-import-data-for-labeling
  url: https://artifacts.apis.io/centaur-labs/skills/centaur-labs-import-data-for-labeling.md
slug: centaur-labs
tags:
- Company
- Artificial Intelligence
- Data Annotation
- Data Labeling
- Machine Learning
- Healthcare
- Medical Imaging
- Training Data
website: https://www.centaurlabs.com/
---
