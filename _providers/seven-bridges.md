---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    pagination_ratio: paginated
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
  score: 27.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'CAVATICA is a pediatric-research data analysis platform Seven Bridges operates with the Children''s Hospital of Philadelphia and the NIH Common Fund. It exposes the same v2 REST API surface on its own '
  name: Seven Bridges CAVATICA API
  slug: seven-bridges-cavatica-api
- baseURL: https://cgc-api.sbgenomics.com/v2
  baseurl_source: contract
  description: The Action API from Seven Bridges — 3 operation(s) for action.
  name: Seven Bridges Action API
  phrasing_intents:
  - id: copy-files-between-projects-1
    intent: Copy files from one project to another
    question: How do I copy a set of files from a public project into my own project?
  - id: copy-files-between-projects
    intent: Copy files between projects
    question: How do I copy a batch of files from one project to another?
  - id: send-a-feedback-item
    intent: Send feedback
    question: How do I report an idea or problem through the API?
  phrasing_ops: 3
  slug: seven-bridges-action-api
- baseURL: https://cgc-api.sbgenomics.com/v2
  baseurl_source: contract
  conformant_ops: 0
  description: The API Settings API from Seven Bridges — 1 operation(s) for api settings.
  name: Seven Bridges API Settings API
  slug: seven-bridges-api-settings-api
- baseURL: https://api.sbgenomics.com/v2
  baseurl_source: declared
  description: The Apps API from Seven Bridges — 8 operation(s) for apps.
  name: Seven Bridges Apps API
  phrasing_intents:
  - id: list-all-apps-available-to-you
    intent: List apps available to me
    question: Which apps can I use in my Seven Bridges projects?
  - id: get-details-of-an-app
    intent: Get details of an app
    question: What are the details of an app in a project I can access?
  - id: synchronize-a-copied-app-with-its-parent-app
    intent: Sync a copied app with its parent
    question: How do I pull updates from the parent app into a copied app?
  - id: get-details-of-an-app-revision
    intent: Get an app revision
    question: What does a specific revision of an app contain?
  - id: add-an-app-using-raw-cwl
    intent: Add an app from raw CWL
    question: How do I upload a new app using its raw CWL description?
  - id: get-raw-cwl-for-an-app
    intent: Get an app's raw CWL
    question: What does the raw CWL of an app look like?
  - id: copy-an-app
    intent: Copy an app to a project
    question: How do I copy a public app into my own project?
  - id: add-an-app-revision-using-raw-cwl
    intent: Add a revision to an app from raw CWL
    question: How do I add a new revision to an existing app?
  phrasing_ops: 9
  slug: seven-bridges-apps-api
- baseURL: https://cgc-api.sbgenomics.com/v2
  baseurl_source: contract
  description: The Billing API from Seven Bridges — 8 operation(s) for billing.
  name: Seven Bridges Billing API
  phrasing_intents:
  - id: list-invoices
    intent: List billing invoices
    question: What billing invoices have I received?
  - id: list-billing-sub-urls
    intent: List billing API paths
    question: Which billing endpoints are available on the API?
  - id: get-a-single-billing-group
    intent: Get a billing group's balance and status
    question: What is the total balance and status of one billing group?
  - id: list-your-billing-groups
    intent: List billing groups
    question: Which billing groups do I have access to?
  - id: get-analysis-breakdown-for-a-billing-group
    intent: Break down a billing group's analysis costs
    question: How much of my billing group's spend went to analysis tasks?
  - id: get-storage-breakdown-for-a-billing-group
    intent: Break down a billing group's storage costs
    question: How much of my billing group's spend went to storage?
  - id: get-egress-breakdown-for-a-billing-group
    intent: Break down a billing group's egress costs
    question: How much of my billing group's spend went to data egress?
  - id: get-a-specific-invoice
    intent: Get a billing invoice
    question: What analysis and storage costs are on a particular invoice?
  phrasing_ops: 8
  slug: seven-bridges-billing-api
- baseURL: https://cgc-api.sbgenomics.com/v2
  baseurl_source: contract
  description: The Bulk API from Seven Bridges — 1 operation(s) for bulk.
  name: Seven Bridges Bulk API
  phrasing_intents:
  - id: start-a-bulk-export-job
    intent: Start a bulk export job
    question: How do I kick off a bulk export of my storage?
  phrasing_ops: 1
  slug: seven-bridges-bulk-api
- baseURL: https://cgc-api.sbgenomics.com/v2
  baseurl_source: contract
  description: The Files API from Seven Bridges — 10 operation(s) for files.
  name: Seven Bridges Files API
  phrasing_intents:
  - id: get-file-details
    intent: Get a file's details
    question: What name, size and type does a file have?
  - id: delete-a-file
    intent: Delete a file
    question: How do I remove a file from my project?
  - id: update-file-details
    intent: Rename or retag a file
    question: Can I rename a file or change its tags?
  - id: get-file-ids-from-file-paths
    intent: Look up file IDs from paths
    question: How do I find the file ID for a path I know?
  - id: get-a-files-metadata
    intent: Get a file's metadata
    question: What metadata is stored on a file?
  - id: modify-a-files-metadata
    intent: Change some of a file's metadata
    question: Can I change just one metadata field on a file?
  - id: overwrite-a-files-metadata
    intent: Replace a file's metadata
    question: How do I overwrite all of a file's metadata at once?
  - id: copy-a-file
    intent: Copy a file to another project
    question: How do I copy a file from one project to another?
  phrasing_ops: 15
  slug: seven-bridges-files-api
- baseURL: https://cgc-api.sbgenomics.com/v2
  baseurl_source: contract
  description: 'The Https: API from Seven Bridges — 1 operation(s) for https:.'
  name: 'Seven Bridges Https: API'
  phrasing_intents:
  - id: get-a-single-billing-group
    intent: Get a billing group
    question: How do I look up one billing group?
  phrasing_ops: 1
  slug: seven-bridges-https-api
- baseURL: https://cgc-api.sbgenomics.com/v2
  baseurl_source: contract
  description: The Projects API from Seven Bridges — 9 operation(s) for projects.
  name: Seven Bridges Projects API
  phrasing_intents:
  - id: get-the-list-of-files-in-a-project
    intent: List a project's files
    question: Which files are stored in a project?
  - id: get-project-details
    intent: Get a project's details
    question: What are the details of a project?
  - id: delete-a-project
    intent: Delete a project
    question: How do I delete a project?
  - id: edit-a-project
    intent: Edit a project's name, description or billing group
    question: Can I rename a project or change its description?
  - id: list-all-your-projects
    intent: List all projects I have access to
    question: Which projects do I have access to?
  - id: create-a-new-project
    intent: Create a new project
    question: How do I create a new project?
  - id: list-members-of-a-project
    intent: List the members of a project
    question: Who are the members of a project?
  - id: add-a-member-to-a-project
    intent: Add a user to a project
    question: How do I add a user to a project?
  phrasing_ops: 15
  slug: seven-bridges-projects-api
- baseURL: https://api.sbgenomics.com/v2
  baseurl_source: declared
  description: The Rate Limit API from Seven Bridges — 1 operation(s) for rate limit.
  name: Seven Bridges Rate Limit API
  phrasing_intents:
  - id: get-your-current-rate-limit-status
    intent: Check my API rate and instance limits
    question: How many API calls am I allowed to make in five minutes on the Seven Bridges Platform?
  phrasing_ops: 1
  slug: seven-bridges-rate-limit-api
- baseURL: https://api.sbgenomics.com/v2
  baseurl_source: declared
  description: The Search API from Seven Bridges — 1 operation(s) for search.
  name: Seven Bridges Search API
  phrasing_intents:
  - id: search-for-files
    intent: Search files with a query expression
    question: How do I search files on the Seven Bridges Platform with a query expression?
  phrasing_ops: 1
  slug: seven-bridges-search-api
- baseURL: https://api.sbgenomics.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Seven Bridges Platform API from Seven Bridges — 1 operation(s) for seven bridges platform.
  name: Seven Bridges Seven Bridges Platform API
  phrasing_intents:
  - id: list-all-api-paths
    intent: List every API path
    question: What endpoints does the Seven Bridges API expose?
  phrasing_ops: 1
  slug: seven-bridges-seven-bridges-platform-api
- baseURL: https://cgc-api.sbgenomics.com/v2
  baseurl_source: contract
  description: The Storage API from Seven Bridges — 14 operation(s) for storage.
  name: Seven Bridges Storage API
  phrasing_intents:
  - id: get-details-of-an-export-job-v2
    intent: Get an export job's status
    question: Has my file export finished?
  - id: list-the-contents-of-a-volume
    intent: List files in a volume
    question: What files are in one of my volumes?
  - id: get-details-of-a-file-within-a-volume
    intent: Get a file's details in a volume
    question: How do I look up a file's size and type in a volume?
  - id: getStorageVolumesByVolumeOwnerByVolumeNameByObjectId
    intent: Get a file in a volume by owner and name
    question: Can I fetch a file from a volume when I only know the owner and volume name?
  - id: create-a-volume-v2
    intent: Register a cloud storage volume
    question: How do I connect a Google Cloud Storage bucket to the Platform?
  - id: list-volumes-v2
    intent: List registered storage volumes
    question: Which storage volumes have I registered?
  - id: get-details-of-a-volume-v2
    intent: Get a volume's details
    question: What access mode and description does a volume have?
  - id: update-a-volume-v2
    intent: Update a volume's details
    question: Can I change the access mode of an existing volume?
  phrasing_ops: 22
  slug: seven-bridges-storage-api
- baseURL: https://cgc-api.sbgenomics.com/v2
  baseurl_source: contract
  description: The Tasks API from Seven Bridges — 8 operation(s) for tasks.
  name: Seven Bridges Tasks API
  phrasing_intents:
  - id: create-a-new-task
    intent: Create a new draft task
    question: How do I start a new draft task?
  - id: list-tasks-you-can-access
    intent: List tasks I can access
    question: Which tasks have I access to on Seven Bridges?
  - id: modify-a-task
    intent: Modify a task's details
    question: Can I change the name or description of an existing task?
  - id: delete-a-task
    intent: Delete a task
    question: How do I permanently delete a task?
  - id: get-details-of-a-task
    intent: Get a task's details
    question: What status is a task in, and when did it start and end?
  - id: get-task-inputs
    intent: Get a task's inputs
    question: What inputs did I provide to a task?
  - id: modify-task-inputs
    intent: Modify a task's inputs
    question: Can I change the input files a task runs on?
  - id: abort-a-task
    intent: Abort a running or queued task
    question: How do I stop a task that is still running or queued?
  phrasing_ops: 13
  slug: seven-bridges-tasks-api
- baseURL: https://cgc-api.sbgenomics.com/v2
  baseurl_source: contract
  description: The Upload API from Seven Bridges — 8 operation(s) for upload.
  name: Seven Bridges Upload API
  phrasing_intents:
  - id: report-an-uploaded-part
    intent: Report a part of a multipart upload
    question: How do I tell the platform one part of my multipart upload finished?
  - id: get-upload-url-for-a-file-part
    intent: Get a signed URL to upload a file part
    question: Where do I upload each part of a large file?
  - id: report-uploaded-parts
    intent: Report all parts of a multipart upload
    question: How do I commit a multipart upload once all parts are uploaded?
  - id: get-the-upload-url-for-a-file-part
    intent: Get a signed URL to upload a file part
    question: Where do I upload each part of a large file?
  - id: get-details-of-a-multipart-upload
    intent: Get details of an active multipart upload
    question: What parts have been reported on an active multipart upload?
  - id: abort-a-multipart-upload
    intent: Abort an active multipart upload
    question: How do I cancel a large file upload that's still in progress?
  - id: report-that-all-file-parts-have-uploaded
    intent: Report all file parts as uploaded
    question: How do I confirm every part of a large file has been uploaded?
  - id: initialize-a-multipart-upload
    intent: Start a multipart file upload
    question: How do I begin uploading a large file in parts?
  phrasing_ops: 11
  slug: seven-bridges-upload-api
- baseURL: https://api.sbgenomics.com/v2
  baseurl_source: declared
  description: The User API from Seven Bridges — 1 operation(s) for user.
  name: Seven Bridges User API
  phrasing_intents:
  - id: get-my-information
    intent: Get my user profile
    question: How do I see my own user profile on the platform?
  phrasing_ops: 1
  slug: seven-bridges-user-api
- baseURL: https://api.sbgenomics.com/v2
  baseurl_source: declared
  description: The Users API from Seven Bridges — 1 operation(s) for users.
  name: Seven Bridges Users API
  phrasing_intents:
  - id: list-user-resources
    intent: Get a user's profile
    question: How do I look up a user's profile by username?
  phrasing_ops: 1
  slug: seven-bridges-users-api
artifact_total: 28
common:
- group: other
  href: https://artifacts.apis.io/seven-bridges/capabilities/seven-bridges-capability-edges.yml
  title: Seven Bridges Business Capability Map
  type: CapabilityMap
  url: capabilities/seven-bridges-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/seven-bridges/security/seven-bridges-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/seven-bridges-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/seven-bridges/security/seven-bridges-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seven-bridges-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sevenbridges.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sevenbridges.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sevenbridges.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sevenbridges.com/reference/the-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sevenbridges.com/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.sevenbridges.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.sevenbridges.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sbg
- group: start
  title: ''
  type: Login
  url: https://accounts.sbgenomics.com/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sevenbridges.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sevenbridges.com/privacy-policy/
- group: design
  href: https://artifacts.apis.io/seven-bridges/lifecycle/seven-bridges-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/seven-bridges-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/seven-bridges/llms/seven-bridges-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seven-bridges-llms.txt
- group: build
  href: https://artifacts.apis.io/seven-bridges/packages/seven-bridges-packages.yml
  title: ''
  type: Packages
  url: packages/seven-bridges-packages.yml
- group: build
  href: https://artifacts.apis.io/seven-bridges/packages/seven-bridges-packages.yml
  title: ''
  type: SDKs
  url: packages/seven-bridges-packages.yml
- group: build
  href: https://artifacts.apis.io/seven-bridges/cli/seven-bridges-cli.yml
  title: ''
  type: CLI
  url: cli/seven-bridges-cli.yml
- group: auth
  href: https://artifacts.apis.io/seven-bridges/authentication/seven-bridges-authentication.yml
  title: ''
  type: Authentication
  url: authentication/seven-bridges-authentication.yml
- group: design
  href: https://artifacts.apis.io/seven-bridges/conventions/seven-bridges-conventions.yml
  title: ''
  type: Conventions
  url: conventions/seven-bridges-conventions.yml
- group: design
  href: https://artifacts.apis.io/seven-bridges/errors/seven-bridges-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/seven-bridges-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/seven-bridges/rate-limits/seven-bridges-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/seven-bridges-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/seven-bridges/plans/seven-bridges-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seven-bridges-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/seven-bridges/data-model/seven-bridges-data-model.yml
  title: ''
  type: DataModel
  url: data-model/seven-bridges-data-model.yml
- group: design
  href: https://artifacts.apis.io/seven-bridges/conformance/seven-bridges-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seven-bridges-conformance.yml
- group: auth
  href: https://artifacts.apis.io/seven-bridges/conformance/seven-bridges-conformance.yml
  title: ''
  type: Compliance
  url: conformance/seven-bridges-conformance.yml
- group: agent
  href: https://artifacts.apis.io/seven-bridges/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/seven-bridges/overlays/seven-bridges-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/seven-bridges-platform-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/seven-bridges/terms/seven-bridges-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/seven-bridges-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/seven-bridges/privacy/seven-bridges-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/seven-bridges-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/seven-bridges/compliance/seven-bridges-compliance.yml
  title: ''
  type: Attestations
  url: compliance/seven-bridges-compliance.yml
- group: other
  href: https://artifacts.apis.io/seven-bridges/eligibility/seven-bridges-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/seven-bridges-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/seven-bridges/ai-preferences/seven-bridges-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/seven-bridges-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/seven-bridges/data-license/seven-bridges-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/seven-bridges-data-license.yml
created: '2026-08-27'
description: Seven Bridges (a Velsera company) is a biomedical data analysis company whose cloud platform lets research organizations store, organize and analyze genomic and multi-omic data at scale. The Seven Bridges Platform exposes a public REST API at api.sbgenomics.com/v2 (AWS US) and eu-api.sbgenomics.com/v2 (AWS EU) covering projects, members and permissions, files and folders, file metadata and tags, multipart uploads, cloud storage volumes with import/export jobs, CWL and Nextflow apps and their revisions, task creation/execution/batching, billing groups, invoices and cost breakdowns, plus rate limit and advanced file search. The same API powers two NIH/NCI-funded deployments Seven Bridges operates - the Cancer Genomics Cloud (cgc-api.sbgenomics.com) and CAVATICA (cavatica-api.sbgenomics.com). Authentication is a per-user X-SBG-Auth-Token header, first-party Python and R client libraries and an `sb` command line interface are published, and the API is documented on a ReadMe developer
  hub that also serves an llms.txt index.
finops:
- has_sources: true
  method: derived
  name: Seven Bridges Finops
  primary_unit: ''
  service_category: ''
  slug: seven-bridges-finops
  template: true
image: https://www.sevenbridges.com/wp-content/uploads/2016/09/fb-image.png
layout: provider
modified: '2026-08-27'
name: Seven Bridges
nav: Providers
network: true
overview: 'Seven Bridges publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Action API, API Settings API, Apps API, and 14 more. Tagged areas include Genomics, Bioinformatics, Life Sciences, Healthcare, and Cloud Computing.


  The Seven Bridges catalog on APIs.io includes 1 Spectral governance ruleset.


  Seven Bridges'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, CLI, authentication, and 28 more developer resources.'
plans:
- name: Seven Bridges Plans Pricing
  plan_count: 0
  slug: seven-bridges-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: Seven Bridges Rate Limits
  slug: seven-bridges-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Seven Bridges API Rules
  rule_count: 39
  severity_counts:
    error: 28
    hint: 0
    info: 3
    warn: 8
  slug: seven-bridges-rules
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 12.1
      score: 23.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 52.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.57
  coverage:
    artifact_dirs: 37
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 53.7
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/seven-bridges/seven-bridges-2026-09-02T155037.png
security:
- kind: authentication
  name: Seven Bridges Authentication
  slug: seven-bridges-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Seven Bridges Domain Security
  slug: seven-bridges-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Seven Bridges Trust Center
  slug: seven-bridges-trust-center
  summary_line: ISO 27001, HIPAA, GDPR
skill_count: 4
skills:
- name: seven-bridges-attach-volume-and-import
  slug: seven-bridges-attach-volume-and-import
  url: https://artifacts.apis.io/seven-bridges/skills/seven-bridges-attach-volume-and-import.md
- name: seven-bridges-run-analysis-task
  slug: seven-bridges-run-analysis-task
  url: https://artifacts.apis.io/seven-bridges/skills/seven-bridges-run-analysis-task.md
- name: seven-bridges-track-project-spend
  slug: seven-bridges-track-project-spend
  url: https://artifacts.apis.io/seven-bridges/skills/seven-bridges-track-project-spend.md
- name: seven-bridges-upload-large-file
  slug: seven-bridges-upload-large-file
  url: https://artifacts.apis.io/seven-bridges/skills/seven-bridges-upload-large-file.md
slug: seven-bridges
tags:
- Genomics
- Bioinformatics
- Life Sciences
- Healthcare
- Cloud Computing
- Data Analysis
- Workflow Automation
- Research
- Precision Medicine
- Common Workflow Language
- File Storage
- Company
website: https://www.sevenbridges.com/
---
