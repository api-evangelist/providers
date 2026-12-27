---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 28.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 59
  human_in_the_loop: 1
  name: Oxen Agentic Access
  operation_count: 118
  slug: oxen-agentic-access
  summary_line: 118 operations · 59 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://hub.oxen.ai
  baseurl_source: declared
  conformant_ops: 2
  description: The Ai API from Oxen — 17 operation(s) for ai.
  name: Oxen Ai API
  phrasing_intents:
  - id: OxenApiWeb.Controllers.ModelController.generate_audio
    intent: Generate speech from a text prompt
    question: How do I turn a text prompt into spoken audio?
  - id: OxenApiWeb.Controllers.ModelController.get_model_response
    intent: Chat with a language model
    question: How do I send a chat conversation to a model and get a reply?
  - id: OxenApiWeb.Controllers.GenerationsController.index
    intent: List completed and in-flight generations
    question: What image and video generations have run in my namespace?
  - id: OxenApiWeb.Controllers.GenerationsController.show
    intent: Get details of one generation
    question: How much did a particular generation cost and who triggered it?
  - id: OxenApiWeb.Controllers.ModelController.edit_image
    intent: Edit an existing image with a prompt
    question: How do I change part of an existing image with a text prompt?
  - id: OxenApiWeb.Controllers.ModelController.generate_image
    intent: Generate an image from a text prompt
    question: How do I create an image from a text description?
  - id: OxenApiWeb.Controllers.ModelsController.index
    intent: List all available models
    question: Which language and image models are available to me?
  - id: OxenApiWeb.Controllers.ModelsController.list_favorites
    intent: List my favorite models
    question: Which models have I marked as favorites?
  phrasing_ops: 22
  slug: oxen-ai-api
- baseURL: https://hub.oxen.ai
  baseurl_source: declared
  description: The Branches API from Oxen — 4 operation(s) for branches.
  name: Oxen Branches API
  phrasing_intents:
  - id: maybe_create_merge
    intent: Merge a client commit into a branch
    question: How do I merge a client commit into a branch during a push?
  - id: delete
    intent: Delete a branch
    question: How do I force delete a branch?
  - id: show
    intent: Get a branch's details and current commit
    question: Which commit is a given branch pointing at?
  - id: update
    intent: Point a branch at a different commit
    question: How do I move a branch to a different commit?
  - id: list_entry_versions
    intent: List a file's versions on a branch
    question: How do I see every version of a file on a branch?
  - id: index
    intent: List all branches in a repository
    question: What branches exist in my repository?
  - id: create
    intent: Create a new branch
    question: How do I create a new branch from a commit or another branch?
  phrasing_ops: 7
  slug: oxen-branches-api
- baseURL: https://hub.oxen.ai
  baseurl_source: declared
  description: The Commits API from Oxen — 17 operation(s) for commits.
  name: Oxen Commits API
  phrasing_intents:
  - id: upload
    intent: Upload a commits database tarball
    question: How do I push a commits database tarball to a repository?
  - id: download_commits_db
    intent: Download a repository's commits database
    question: How do I download the commits database for cloning?
  - id: upload_chunk
    intent: Upload a chunk of file data
    question: How do I upload a chunk of file data for a large file upload?
  - id: complete
    intent: Notify a commit upload is finished
    question: How do I tell the server a commit upload is complete?
  - id: mark_commits_as_synced
    intent: Mark commits as synced (deprecated)
    question: Is the mark-commits-as-synced endpoint still supported?
  - id: root_commit
    intent: Get a repository's root commit
    question: What is the root commit of a repository?
  - id: show
    intent: Get a commit's details
    question: How do I see the details of one commit?
  - id: download_commit_entries_db
    intent: Download a commit's entries database
    question: How do I download the entries database for a commit?
  phrasing_ops: 18
  slug: oxen-commits-api
- baseURL: https://hub.oxen.ai
  baseurl_source: declared
  description: The Compare API from Oxen — 6 operation(s) for compare.
  name: Oxen Compare API
  phrasing_intents:
  - id: get_derived_df
    intent: Get derived diff rows for a comparison
    question: Can I page through the derived diff rows of a data frame comparison?
  - id: dir_entries
    intent: List changed files in a directory
    question: Which files and sub-directories changed between two revisions in a directory?
  - id: file
    intent: Get a file diff between revisions
    question: How do I see the line-by-line diff of one file between two revisions?
  - id: dir_tree
    intent: Get the changed directory tree
    question: What directories changed between two revisions of a repository?
  - id: entries
    intent: List changed files and directories
    question: Which files and directories changed between two revisions of a repository?
  - id: commits
    intent: List commits between two revisions
    question: Which commits were made between two revisions of a repository?
  phrasing_ops: 6
  slug: oxen-compare-api
- baseURL: https://hub.oxen.ai
  baseurl_source: declared
  description: The Data Frames API from Oxen — 5 operation(s) for data frames.
  name: Oxen Data Frames API
  phrasing_intents:
  - id: get
    intent: Read a slice of a tabular data frame
    question: How do I read a subset of rows from a large tabular file in a repo?
  - id: create_df_diff
    intent: Create a cached tabular diff
    question: How do I compare two data frames and cache the differences?
  - id: delete_df_diff
    intent: Delete a cached tabular diff
    question: How do I remove a tabular diff I no longer need?
  - id: get_df_diff
    intent: Get a cached tabular diff
    question: How do I retrieve a tabular diff I already created?
  - id: update_df_diff
    intent: Update a cached tabular diff
    question: How do I change the configuration of a diff I already created?
  - id: from_directory
    intent: Create a data frame from directory contents
    question: How do I turn a directory of files into a data frame?
  - id: index
    intent: Index a tabular file for querying
    question: How do I make a large tabular file queryable?
  phrasing_ops: 7
  slug: oxen-data-frames-api
- baseURL: https://hub.oxen.ai
  baseurl_source: declared
  description: The Directories API from Oxen — 1 operation(s) for directories.
  name: Oxen Directories API
  phrasing_intents:
  - id: get
    intent: List directory contents at a revision
    question: How do I list the files in a directory at a specific commit?
  phrasing_ops: 1
  slug: oxen-directories-api
- baseURL: https://hub.oxen.ai
  baseurl_source: declared
  description: The evaluations API from Oxen — 2 operation(s) for evaluations.
  name: Oxen Evaluations API
  phrasing_intents:
  - id: OxenApiWeb.Controllers.EvaluationController.create_evaluation
    intent: Run model inference over a dataset
    question: How do I run a model on a dataset in my repo?
  - id: OxenApiWeb.Controllers.EvaluationController.get_evaluation
    intent: Check an evaluation's progress
    question: Has my model evaluation finished?
  phrasing_ops: 2
  slug: oxen-evaluations-api
- baseURL: https://hub.oxen.ai
  baseurl_source: declared
  description: The Export API from Oxen — 1 operation(s) for export.
  name: Oxen Export API
  phrasing_intents:
  - id: download_zip
    intent: Download a directory as a zip
    question: How do I download a directory from an Oxen repo as a zip?
  phrasing_ops: 1
  slug: oxen-export-api
- baseURL: https://hub.oxen.ai
  baseurl_source: declared
  description: The Files API from Oxen — 1 operation(s) for files.
  name: Oxen Files API
  phrasing_intents:
  - id: delete
    intent: Delete a file or directory
    question: How do I remove a file from an Oxen repo?
  - id: get
    intent: Download a file from a repo
    question: How do I download an image from an Oxen repo and resize it?
  - id: mv
    intent: Move or rename a file
    question: How do I rename a file in an Oxen repo?
  - id: put
    intent: Upload files to a repo
    question: How do I upload a file into an Oxen repo?
  phrasing_ops: 4
  slug: oxen-files-api
- baseURL: https://hub.oxen.ai
  baseurl_source: declared
  description: The fine_tunes API from Oxen — 13 operation(s) for fine_tunes.
  name: Oxen Fine Tunes API
  phrasing_intents:
  - id: OxenApiWeb.Controllers.FineTuneController.list_for_org
    intent: List an organization's fine-tunes
    question: Which fine-tuning jobs does my organization own?
  - id: OxenApiWeb.Controllers.FineTuneController.index
    intent: List fine-tunes in a repository
    question: What fine-tuning jobs are in one of my repositories?
  - id: OxenApiWeb.Controllers.FineTuneController.create
    intent: Start a fine-tuning job
    question: How do I fine-tune a model on my training data?
  - id: OxenApiWeb.Controllers.FineTuneController.delete
    intent: Delete a fine-tuning job
    question: How do I delete a fine-tuning job I no longer need?
  - id: OxenApiWeb.Controllers.FineTuneController.show
    intent: Get a fine-tuning job
    question: What are the details of one fine-tuning job?
  - id: OxenApiWeb.Controllers.FineTuneController.update
    intent: Update a fine-tuning job
    question: Can I change attributes of a fine-tuning job after creating it?
  - id: OxenApiWeb.Controllers.FineTuneController.run
    intent: Start a fine-tuning job
    question: How do I kick off a fine-tuning job that is waiting?
  - id: OxenApiWeb.Controllers.FineTuneController.stop
    intent: Stop a running fine-tuning job
    question: How do I stop a fine-tuning job that is running or queued?
  phrasing_ops: 16
  slug: oxen-fine-tunes-api
- baseURL: https://hub.oxen.ai
  baseurl_source: declared
  conformant_ops: 1
  description: The Health API from Oxen — 1 operation(s) for health.
  name: Oxen Health API
  phrasing_intents:
  - id: index
    intent: Check the Oxen server status
    question: Is the Oxen server up and responding?
  phrasing_ops: 1
  slug: oxen-health-api
- baseURL: https://hub.oxen.ai
  baseurl_source: declared
  description: The Import API from Oxen — 2 operation(s) for import.
  name: Oxen Import API
  phrasing_intents:
  - id: import
    intent: Import a file from a URL into a repo
    question: How do I pull a file from a remote URL into an Oxen repo?
  - id: upload_zip
    intent: Upload and decompress a zip archive
    question: Can I upload a zip file and have its contents committed to a repo?
  phrasing_ops: 2
  slug: oxen-import-api
- baseURL: https://hub.oxen.ai
  baseurl_source: declared
  description: The Merge API from Oxen — 1 operation(s) for merge.
  name: Oxen Merge API
  phrasing_intents:
  - id: show
    intent: Check if two branches can be merged
    question: Can I merge these two branches before pushing?
  - id: merge
    intent: Merge one branch into another
    question: How do I merge a feature branch into main?
  phrasing_ops: 2
  slug: oxen-merge-api
- baseURL: https://hub.oxen.ai
  baseurl_source: declared
  description: The Metadata API from Oxen — 1 operation(s) for metadata.
  name: Oxen Metadata API
  phrasing_intents:
  - id: file
    intent: Get metadata for a file or directory
    question: What metadata is stored for a file in an Oxen repo?
  - id: update_metadata
    intent: Update metadata for a file version
    question: How do I change the metadata of a file in the version store?
  phrasing_ops: 2
  slug: oxen-metadata-api
- baseURL: https://hub.oxen.ai
  baseurl_source: declared
  description: Namespace management endpoints
  name: Oxen Namespaces API
  phrasing_intents:
  - id: show
    intent: Get a namespace
    question: What details are stored for a namespace?
  - id: index
    intent: List namespaces
    question: Which namespaces exist on the server?
  phrasing_ops: 2
  slug: oxen-namespaces-api
- baseURL: https://hub.oxen.ai
  baseurl_source: declared
  description: Repository management endpoints.
  name: Oxen Repositories API
  phrasing_intents:
  - id: stats
    intent: Get file count, size and types of a repo
    question: How many files and file types are in a repository?
  - id: index
    intent: List repositories in a namespace
    question: Which repositories exist in a namespace?
  - id: transfer_namespace
    intent: Move a repository to another namespace
    question: How do I move a repository into a different namespace?
  - id: get_size
    intent: Get a cached repo size
    question: How big is a repository, according to its cached size?
  - id: update_size
    intent: Recalculate a repository's cached size
    question: How do I force the server to recalculate a repo's size?
  - id: delete
    intent: Delete a repository
    question: How do I delete a repository?
  - id: show
    intent: Get a repository's details and data types
    question: What are the details of a repository, including its size and data types?
  - id: create
    intent: Create a repository with files
    question: How do I create a new repository with initial files?
  phrasing_ops: 8
  slug: oxen-repositories-api
- baseURL: https://hub.oxen.ai
  baseurl_source: declared
  description: The Version Files API from Oxen — 4 operation(s) for version files.
  name: Oxen Version Files API
  phrasing_intents:
  - id: batch_download
    intent: Download versioned files as a tarball
    question: How do I download several files from an Oxen repository at once?
  - id: download
    intent: Download a file by resource path
    question: How do I download a file from a versioned repo by its path?
  - id: metadata
    intent: Get metadata for a file version
    question: What metadata is stored for a file version by its hash?
  - id: batch_upload
    intent: Upload files by content hash
    question: How do I upload multiple files to a versioned repo by their content hashes?
  phrasing_ops: 4
  slug: oxen-version-files-api
- baseURL: https://hub.oxen.ai
  baseurl_source: declared
  description: The Workspace Files API from Oxen — 5 operation(s) for workspace files.
  name: Oxen Workspace Files API
  phrasing_intents:
  - id: add_version_files
    intent: Stage files into a workspace directory
    question: How do I stage a batch of file nodes into a directory of a workspace without uploading their contents?
  - id: get
    intent: Get a file from a workspace
    question: How do I download a file from a workspace?
  - id: add
    intent: Upload and stage a file into a workspace
    question: How do I upload a file into a workspace and have its hash computed?
  - id: unstage
    intent: Unstage a single file from a workspace
    question: How do I unstage one file from a workspace without removing it from the repo?
  - id: unstage_many
    intent: Unstage several files or directories from a workspace
    question: How do I unstage multiple files and directories from a workspace at once?
  - id: rm_files
    intent: Stage files for removal from the repository
    question: How do I mark files for removal from a repository?
  phrasing_ops: 6
  slug: oxen-workspace-files-api
- baseURL: https://hub.oxen.ai
  baseurl_source: declared
  description: The Workspaces API from Oxen — 5 operation(s) for workspaces.
  name: Oxen Workspaces API
  phrasing_intents:
  - id: clear
    intent: Delete all workspaces of a repo
    question: How do I wipe every workspace out of a repository?
  - id: mergeability
    intent: Check if a workspace can be committed
    question: Can I commit my workspace onto a branch without conflicts?
  - id: commit
    intent: Commit a workspace into a branch
    question: How do I commit a workspace into a branch with a message?
  - id: delete
    intent: Delete a workspace
    question: How do I delete a workspace I no longer need?
  - id: get
    intent: Get a workspace
    question: How do I look up a workspace by its ID?
  - id: get_or_create
    intent: Get or create a workspace
    question: How do I create a workspace if it doesn't exist?
  - id: list
    intent: List workspaces in a repo
    question: Which workspaces exist in my repository?
  phrasing_ops: 7
  slug: oxen-workspaces-api
artifact_total: 47
collections:
- collection_type: open
  name: oxen Ai API
  slug: open-oxen-ai-api
- collection_type: open
  name: oxen Ai Branches API
  slug: open-oxen-branches-api
- collection_type: open
  name: oxen Ai Commits API
  slug: open-oxen-commits-api
- collection_type: open
  name: oxen Ai Compare API
  slug: open-oxen-compare-api
- collection_type: open
  name: oxen Ai Data Frames API
  slug: open-oxen-data-frames-api
- collection_type: open
  name: oxen Ai Directories API
  slug: open-oxen-directories-api
- collection_type: open
  name: oxen Ai evaluations API
  slug: open-oxen-evaluations-api
- collection_type: open
  name: oxen Ai Export API
  slug: open-oxen-export-api
- collection_type: open
  name: oxen Ai Files API
  slug: open-oxen-files-api
- collection_type: open
  name: oxen Ai fine_tunes API
  slug: open-oxen-fine-tunes-api
- collection_type: open
  name: oxen Ai Health API
  slug: open-oxen-health-api
- collection_type: open
  name: oxen Ai Import API
  slug: open-oxen-import-api
- collection_type: open
  name: oxen Ai Merge API
  slug: open-oxen-merge-api
- collection_type: open
  name: oxen Ai Metadata API
  slug: open-oxen-metadata-api
- collection_type: open
  name: oxen Ai Namespaces API
  slug: open-oxen-namespaces-api
- collection_type: open
  name: oxen Ai Repositories API
  slug: open-oxen-repositories-api
- collection_type: open
  name: oxen Ai Version Files API
  slug: open-oxen-version-files-api
- collection_type: open
  name: oxen Ai Workspace Files API
  slug: open-oxen-workspace-files-api
- collection_type: open
  name: oxen Ai Workspaces API
  slug: open-oxen-workspaces-api
common:
- group: commercial
  href: https://artifacts.apis.io/oxen/plans/oxen-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oxen-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/oxen/capabilities/oxen-capability-edges.yml
  title: Oxen Business Capability Map
  type: CapabilityMap
  url: capabilities/oxen-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/oxen/overlays/oxen-hub-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/oxen-hub-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/oxen/security/oxen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oxen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.oxen.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.oxen.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oxen.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.oxen.ai/fine-tuning-api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.oxen.ai/getting-started/install
- group: company
  title: ''
  type: Blog
  url: https://www.oxen.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Oxen-AI
- group: operate
  title: ''
  type: Support
  url: https://www.oxen.ai/community
- group: commercial
  title: ''
  type: Pricing
  url: https://www.oxen.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.oxen.ai/register
- group: start
  title: ''
  type: Login
  url: https://www.oxen.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oxen.ai/about/terms_of_service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oxen.ai/about/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://oxenai.statuspage.io
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.oxen.ai/changelog
- group: agent
  href: https://artifacts.apis.io/oxen/llms/oxen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oxen-llms.txt
- group: build
  href: https://artifacts.apis.io/oxen/packages/oxen-packages.yml
  title: ''
  type: Packages
  url: packages/oxen-packages.yml
- group: build
  href: https://artifacts.apis.io/oxen/packages/oxen-packages.yml
  title: ''
  type: SDKs
  url: packages/oxen-packages.yml
- group: build
  href: https://artifacts.apis.io/oxen/cli/oxen-cli.yml
  title: ''
  type: CLI
  url: cli/oxen-cli.yml
- group: auth
  href: https://artifacts.apis.io/oxen/authentication/oxen-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oxen-authentication.yml
- group: design
  href: https://artifacts.apis.io/oxen/conventions/oxen-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oxen-conventions.yml
- group: design
  href: https://artifacts.apis.io/oxen/errors/oxen-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oxen-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oxen/lifecycle/oxen-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/oxen-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/oxen/conformance/oxen-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oxen-conformance.yml
- group: design
  href: https://artifacts.apis.io/oxen/data-model/oxen-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oxen-data-model.yml
- group: agent
  href: https://artifacts.apis.io/oxen/mcp/oxen-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/oxen-mcp.yml
- group: agent
  href: https://artifacts.apis.io/oxen/agentic-access/oxen-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oxen-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/oxen/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/oxen/terms/oxen-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oxen-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oxen/privacy/oxen-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oxen-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/oxen/eligibility/oxen-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oxen-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/oxen/ai-preferences/oxen-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/oxen-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/oxen/data-license/oxen-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oxen-data-license.yml
created: '2026-07-17'
description: Oxen.ai is a blazing-fast data version control system and AI platform for teams building with their own data. Its open-source Rust core (liboxen) versions, branches, and shares terabyte-scale datasets, model weights, and experiments without Git's large-file limits. On top of the version control layer, Oxen.ai offers a unified, OpenAI-compatible inference API across 200+ text, image, video, and audio models, plus a fine-tuning API for training and deploying custom LLMs, vision-language, image, and video models. Developers work through a Python SDK (oxenai), a command-line tool (oxen), and an HTTP API for repository management, workspaces, data-frame diffing, generation queues, and model deployment.
finops:
- has_sources: true
  method: derived
  name: Oxen Finops
  primary_unit: hour
  service_category: ''
  slug: oxen-finops
  template: false
image: https://github.com/Oxen-AI.png
layout: provider
modified: '2026-07-20'
name: Oxen
nav: Providers
network: true
overview: 'Oxen publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Ai API, Branches API, Commits API, and 16 more. Tagged areas include Company, Data Version Control, Machine Learning, Artificial Intelligence, and Fine-Tuning.


  The Oxen catalog on APIs.io includes 1 Spectral governance ruleset.


  Oxen''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 30 more developer resources.'
plans:
- name: Oxen Plans Pricing
  plan_count: 12
  slug: oxen-plans-pricing
- name: Oxen Price Estimates
  plan_count: 0
  slug: oxen-price-estimates
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Oxen API Rules
  rule_count: 57
  severity_counts:
    error: 37
    hint: 0
    info: 8
    warn: 12
  slug: oxen-rules
score:
  band: strong
  composite: 55.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.87
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 69.1
    contract_governance: 18.2
    contract_quality: 60.4
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 55.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/oxen/oxen-2026-08-07T191204.png
security:
- kind: authentication
  name: Oxen Authentication
  slug: oxen-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Oxen Domain Security
  slug: oxen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Fine-tune and deploy a custom model
  slug: oxen-fine-tune-and-deploy
  url: https://artifacts.apis.io/oxen/skills/oxen-fine-tune-and-deploy.md
- name: Run inference against Oxen models
  slug: oxen-run-inference
  url: https://artifacts.apis.io/oxen/skills/oxen-run-inference.md
slug: oxen
tags:
- Company
- Data Version Control
- Machine Learning
- Artificial Intelligence
- Fine-Tuning
- Inference
- Datasets
- MLOps
- LLM
- Model Deployment
- Developer Tools
- Version Control
website: https://www.oxen.ai
---
