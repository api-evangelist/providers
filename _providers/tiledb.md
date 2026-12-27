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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://api.tiledb.com/v1
  baseurl_source: declared
  description: The array API from TileDB — 29 operation(s) for array.
  name: TileDB Array API
  phrasing_intents:
  - id: getAllArrayMetadata
    intent: List all arrays I can access
    question: Which TileDB arrays do I have access to across my namespaces?
  - id: getArraysInNamespace
    intent: List arrays in a namespace
    question: What arrays exist in a given namespace?
  - id: deleteArray
    intent: Delete an array
    question: How do I delete a TileDB array?
  - id: getArray
    intent: Get an array's schema
    question: How do I fetch the schema of a TileDB array by its URI?
  - id: createArray
    intent: Create a TileDB array
    question: How do I create a new TileDB array with a schema?
  - id: arrayActivityLog
    intent: Get an array's activity log
    question: What actions have been taken on a TileDB array?
  - id: getActivityLogById
    intent: Get one array activity log entry
    question: How do I look up a single action recorded on an array?
  - id: deregisterArray
    intent: Deregister an array
    question: How do I deregister an array so it's no longer managed?
  phrasing_ops: 34
  slug: tiledb-array-api
- baseURL: https://api.tiledb.com/v1
  baseurl_source: declared
  description: The array_tasks API from TileDB — 1 operation(s) for array_tasks.
  name: TileDB Array Tasks API
  phrasing_intents:
  - id: getArrayTasksSidebar
    intent: Get the array tasks sidebar
    question: What array tasks have been created recently?
  phrasing_ops: 1
  slug: tiledb-array-tasks-api
- baseURL: https://api.tiledb.com/v1
  baseurl_source: declared
  description: The assets API from TileDB — 3 operation(s) for assets.
  name: TileDB Assets API
  phrasing_intents:
  - id: listAssets
    intent: List assets in a namespace
    question: Which assets are stored in my namespace?
  - id: listPublicAssets
    intent: List public assets
    question: What public assets are available to everyone?
  - id: changeAssetCredentials
    intent: Rotate credentials on assets
    question: How do I rotate the access credentials on several assets at once?
  phrasing_ops: 3
  slug: tiledb-assets-api
- baseURL: https://api.tiledb.com/v1
  baseurl_source: declared
  description: The favorites API from TileDB — 12 operation(s) for favorites.
  name: TileDB Favorites API
  phrasing_intents:
  - id: listArrayFavorites
    intent: List my favorite arrays
    question: Which arrays have I marked as favorites?
  - id: listArrayFavoritesUUIDs
    intent: List favorite array UUIDs
    question: What UUIDs do my favorite arrays have?
  - id: getArrayFavorite
    intent: Check if an array is a favorite
    question: Is a particular array already in my favorites?
  - id: addArrayFavorite
    intent: Favorite an array
    question: How do I add an array to my favorites?
  - id: deleteArrayFavorite
    intent: Remove an array from favorites
    question: How do I unfavorite an array?
  - id: listNotebookFavorites
    intent: List my favorite notebooks
    question: Which notebooks have I favorited?
  - id: listNotebookFavoritesUUIDs
    intent: List favorite notebook UUIDs
    question: What UUIDs do my favorite notebooks have?
  - id: getNotebookFavorite
    intent: Check if a notebook is a favorite
    question: Is a particular notebook already in my favorites?
  phrasing_ops: 20
  slug: tiledb-favorites-api
- baseURL: https://api.tiledb.com/v1
  baseurl_source: declared
  description: The files API from TileDB — 4 operation(s) for files.
  name: TileDB Files API
  phrasing_intents:
  - id: HandleCreateFile
    intent: Create a TileDB file from a storage URI
    question: How do I create a TileDB file from an existing storage URI in a namespace?
  - id: HandleUploadFile
    intent: Upload a file to a namespace as a TileDB file
    question: How do I upload a local file into a namespace as a TileDB file?
  - id: HandleExportFile
    intent: Export a TileDB file back to its original format
    question: How do I export a TileDB file back to its original file format?
  - id: postFilesByNamespaceByArrayUpload
    intent: Upload a file and wrap it as an array
    question: How do I upload a file and turn it into a TileDB array?
  phrasing_ops: 4
  slug: tiledb-files-api
- baseURL: https://api.tiledb.com/v1
  baseurl_source: declared
  description: The groups API from TileDB — 17 operation(s) for groups.
  name: TileDB Groups API
  phrasing_intents:
  - id: getGroupsBrowserOwnedFilters
    intent: Get filters for my owned groups
    question: What filters are available for the groups browser when I'm looking at my own groups?
  - id: listOwnedGroups
    intent: List my owned groups
    question: Which groups do I own?
  - id: getGroupsBrowserSharedFilters
    intent: Get filters for groups shared with me
    question: What filters are available for the groups browser when I'm looking at shared groups?
  - id: listSharedGroups
    intent: List groups shared with me
    question: Which groups have been shared with me?
  - id: getGroupsBrowserPublicFilters
    intent: Get filters for public groups
    question: What filters are available for the public groups browser?
  - id: listPublicGroups
    intent: List public groups
    question: Which public groups are available?
  - id: getGroupsByGroupNamespaceByGroupNameContentsFilters
    intent: Get filters for a group's contents
    question: What filters are available when browsing the contents of a group?
  - id: changeGroupContents
    intent: Add or remove members from a group
    question: How do I add arrays to a group?
  phrasing_ops: 25
  slug: tiledb-groups-api
- baseURL: https://api.tiledb.com/v1
  baseurl_source: declared
  description: The invitation API from TileDB — 10 operation(s) for invitation.
  name: TileDB Invitation API
  phrasing_intents:
  - id: fetchInvitations
    intent: List pending invitations
    question: Which array sharing invitations are still pending?
  - id: acceptInvitation
    intent: Accept an invitation
    question: How do I accept an array sharing invitation?
  - id: cancelShareArrayByInvite
    intent: Cancel an array share invitation
    question: Can I withdraw an invitation to share an array?
  - id: cancelShareGroupByInvite
    intent: Cancel a group share invitation
    question: Can I cancel an invitation to share a group?
  - id: cancelJoinOrganization
    intent: Cancel a join organization invitation
    question: Can I withdraw an invitation to join an organization?
  - id: shareArrayByInvite
    intent: Invite others to share an array
    question: How do I invite someone to share an array?
  - id: shareGroupByInvite
    intent: Invite someone to share a group
    question: How do I invite a teammate to share a group?
  - id: joinOrganization
    intent: Invite someone to join an organization
    question: How do I invite a user to join my organization?
  phrasing_ops: 10
  slug: tiledb-invitation-api
- baseURL: https://api.tiledb.com/v1
  baseurl_source: declared
  description: The notebook API from TileDB — 5 operation(s) for notebook.
  name: TileDB Notebook API
  phrasing_intents:
  - id: getNotebookServerStatus
    intent: Check a notebook server's status
    question: Is my notebook server up and running?
  - id: shutdownNotebookServer
    intent: Shut down a notebook server
    question: How do I shut down a notebook server?
  - id: updateNotebookName
    intent: Rename a notebook and move its S3 object
    question: How do I rename a notebook and move its S3 object to a new location?
  - id: HandleCopyNotebook
    intent: Copy a notebook to a new location
    question: How do I copy a notebook to a different namespace?
  - id: HandleUploadNotebook
    intent: Upload a notebook to a namespace
    question: How do I upload a notebook file to a namespace?
  phrasing_ops: 5
  slug: tiledb-notebook-api
- baseURL: https://api.tiledb.com/v1
  baseurl_source: declared
  description: The notebooks API from TileDB — 3 operation(s) for notebooks.
  name: TileDB Notebooks API
  phrasing_intents:
  - id: getNotebooksByNamespaceByArrayEndTimestamps
    intent: List notebook fragment end timestamps
    question: When did the fragments of my notebook array end?
  - id: postNotebooksByNamespaceByArrayPrune
    intent: Prune fragments of a notebook array
    question: How do I clean up old fragments from a notebook array?
  - id: HandleUploadNotebook
    intent: Upload a notebook into an array
    question: How do I upload a Jupyter notebook into a TileDB array?
  phrasing_ops: 3
  slug: tiledb-notebooks-api
- baseURL: https://api.tiledb.com/v1
  baseurl_source: declared
  description: The organization API from TileDB — 13 operation(s) for organization.
  name: TileDB Organization API
  phrasing_intents:
  - id: checkAWSAccessCredentials
    intent: Check AWS access credentials for a namespace
    question: How do I verify that AWS access keys are set for my namespace?
  - id: addAWSAccessCredentials
    intent: Add AWS access credentials to a namespace
    question: How do I add an AWS access key to a namespace?
  - id: checkAWSAccessCredentialsByName
    intent: Check AWS access credentials by name
    question: How do I check one AWS credential by name?
  - id: updateAWSAccessCredentials
    intent: Update AWS access credentials
    question: How do I rotate the secret key on an AWS credential?
  - id: deleteAWSAccessCredentials
    intent: Delete AWS access credentials
    question: How do I delete an AWS credential from a namespace?
  - id: createOrganization
    intent: Create an organization
    question: How do I create a new organization?
  - id: getAllOrganizations
    intent: List organizations I belong to
    question: Which organizations am I a member of?
  - id: getOrganization
    intent: Get an organization
    question: How do I look up one organization by name or ID?
  phrasing_ops: 25
  slug: tiledb-organization-api
- baseURL: https://api.tiledb.com/v1
  baseurl_source: declared
  description: The query API from TileDB — 5 operation(s) for query.
  name: TileDB Query API
  phrasing_intents:
  - id: submitQuery
    intent: Submit a query to an array
    question: How do I send a query to run against a TileDB array?
  - id: submitQueryJson
    intent: Submit a query and get JSON results
    question: Can I submit a query and get the results back as JSON?
  - id: getFile
    intent: Download an array's query results as a file
    question: Can I download the raw bytes of an array's query results?
  - id: finalizeQuery
    intent: Finalize an array query
    question: How do I finalize a query I've already submitted?
  - id: getEstResultSizes
    intent: Estimate the size of a query's results
    question: How big will the results of my query be before I run it?
  phrasing_ops: 5
  slug: tiledb-query-api
- baseURL: https://api.tiledb.com/v1
  baseurl_source: declared
  description: The registered_task_graphs API from TileDB — 2 operation(s) for registered_task_graphs.
  name: TileDB Registered Task Graphs API
  phrasing_intents:
  - id: getRegisteredTaskGraph
    intent: Get a registered task graph
    question: What does a registered task graph contain?
  - id: registerRegisteredTaskGraph
    intent: Register a task graph
    question: How do I register a reusable task graph?
  - id: updateRegisteredTaskGraph
    intent: Update a registered task graph
    question: Can I change the nodes of an existing registered task graph?
  - id: deleteRegisteredTaskGraph
    intent: Delete a registered task graph
    question: How do I delete a registered task graph?
  - id: getRegisteredTaskGraphSharingPolicies
    intent: Get sharing policies for a task graph
    question: Who has access to a registered task graph?
  - id: shareRegisteredTaskGraph
    intent: Share a registered task graph
    question: How do I share a registered task graph with another namespace?
  phrasing_ops: 6
  slug: tiledb-registered-task-graphs-api
- baseURL: https://api.tiledb.com/v1
  baseurl_source: declared
  description: The sql API from TileDB — 1 operation(s) for sql.
  name: TileDB Sql API
  phrasing_intents:
  - id: runSQL
    intent: Run a SQL query in a namespace
    question: How do I run a SQL query against a TileDB array?
  phrasing_ops: 1
  slug: tiledb-sql-api
- baseURL: https://api.tiledb.com/v1
  baseurl_source: declared
  description: The stats API from TileDB — 1 operation(s) for stats.
  name: TileDB Stats API
  phrasing_intents:
  - id: getTiledbStats
    intent: Get libtiledb statistics
    question: What are the current libtiledb stats for my storage?
  phrasing_ops: 1
  slug: tiledb-stats-api
- baseURL: https://api.tiledb.com/v1
  baseurl_source: declared
  description: The task_graph_logs API from TileDB — 8 operation(s) for task_graph_logs.
  name: TileDB Task Graph Logs API
  phrasing_intents:
  - id: createTaskGraphLog
    intent: Create a task graph execution log
    question: How do I record a task graph execution in a namespace?
  - id: listTaskGraphLogs
    intent: List task graph execution logs
    question: Which task graph executions ran in my namespace?
  - id: getTaskGraphLog
    intent: Get a task graph execution log
    question: What status and cost did a specific task graph execution report?
  - id: updateTaskGraphLog
    intent: Update a task graph execution log
    question: How do I change the status of a task graph execution after the fact?
  - id: reportClientNode
    intent: Report a client node in a task graph execution
    question: How does the client report the status of one node in a task graph?
  - id: resubmitTaskGraphExecution
    intent: Resubmit a task graph execution
    question: How do I rerun a task graph execution using its execution id?
  - id: retryTaskGraphExecution
    intent: Retry failed tasks of a task graph
    question: How do I retry only the failed tasks of a task graph?
  - id: stopTaskGraphExecution
    intent: Stop a running task graph execution
    question: How do I stop a task graph execution that is still running?
  phrasing_ops: 9
  slug: tiledb-task-graph-logs-api
- baseURL: https://api.tiledb.com/v1
  baseurl_source: declared
  description: The task_graphs API from TileDB — 3 operation(s) for task_graphs.
  name: TileDB Task Graphs API
  phrasing_intents:
  - id: listTaskGraphs
    intent: List task graphs in a namespace
    question: Which workflow graphs exist in my namespace?
  - id: createTaskGraph
    intent: Create a task graph
    question: How do I define a new workflow graph to run?
  - id: getTaskGraph
    intent: Get a task graph
    question: What are the details of one workflow graph?
  - id: updateTaskGraph
    intent: Update a task graph
    question: Can I change the retry strategy on a task graph I already created?
  - id: submitTaskGraph
    intent: Submit a task graph for execution
    question: How do I run a workflow graph I've defined?
  phrasing_ops: 5
  slug: tiledb-task-graphs-api
- baseURL: https://api.tiledb.com/v1
  baseurl_source: declared
  description: The tasks API from TileDB — 4 operation(s) for tasks.
  name: TileDB Tasks API
  phrasing_intents:
  - id: getTasks
    intent: List array tasks
    question: Which array tasks have I run?
  - id: getTaskById
    intent: Get an array task
    question: What is the status of a specific array task?
  - id: getTaskByIdResult
    intent: Download an array task's results
    question: How do I download the results of a finished array task?
  - id: runSQL
    intent: Run a SQL query on an array
    question: How do I run a SQL query against a TileDB array?
  phrasing_ops: 4
  slug: tiledb-tasks-api
- baseURL: https://api.tiledb.com/v1
  baseurl_source: declared
  description: The udf API from TileDB — 7 operation(s) for udf.
  name: TileDB Udf API
  phrasing_intents:
  - id: submitUDF
    intent: Run a UDF against an array
    question: How do I run a user-defined function against a TileDB array?
  - id: submitGenericUDF
    intent: Submit a generic UDF
    question: Can I submit a generic user-defined function to a namespace?
  - id: submitMultiArrayUDF
    intent: Submit a multi-array UDF
    question: How do I run a UDF across several arrays at once?
  - id: getUDFInfo
    intent: Get a registered UDF
    question: How do I look up a registered user-defined function?
  - id: registerUDFInfo
    intent: Register a UDF
    question: How do I register a user-defined function for reuse?
  - id: updateUDFInfo
    intent: Update a registered UDF
    question: How do I change the code of a registered UDF?
  - id: deleteUDFInfo
    intent: Delete a registered UDF
    question: Can I delete a registered user-defined function?
  - id: getUDFInfoSharingPolicies
    intent: Get a UDF's sharing policies
    question: Who has access to a registered UDF?
  phrasing_ops: 11
  slug: tiledb-udf-api
- baseURL: https://api.tiledb.com/v1
  baseurl_source: declared
  description: The user API from TileDB — 16 operation(s) for user.
  name: TileDB User API
  phrasing_intents:
  - id: getUser
    intent: Get my user account
    question: How do I see the details of the user account I'm signed in as?
  - id: createUser
    intent: Create a user
    question: How do I create a new user account?
  - id: resetUserPassword
    intent: Reset a user's password
    question: How do I reset a user's password?
  - id: confirmEmail
    intent: Confirm a user's email
    question: How do I confirm an email address for a user?
  - id: getUserWithUsername
    intent: Get a user by username
    question: How do I look up a user's profile by username?
  - id: deleteUser
    intent: Delete a user
    question: How do I delete a user account?
  - id: updateUser
    intent: Update a user's profile
    question: How do I change a user's email or company?
  - id: checkAWSAccessCredentials
    intent: Check AWS credentials in a namespace
    question: How do I check whether AWS access keys are set for a namespace?
  phrasing_ops: 27
  slug: tiledb-user-api
artifact_total: 30
common:
- group: other
  href: https://artifacts.apis.io/tiledb/capabilities/tiledb-capability-edges.yml
  title: TileDB Business Capability Map
  type: CapabilityMap
  url: capabilities/tiledb-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/tiledb/overlays/tiledb-cloud-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tiledb-cloud-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tiledb/overlays/tiledb-cloud-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tiledb-cloud-v2-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/tiledb/security/tiledb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tiledb-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tiledb/scopes/tiledb-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tiledb-scopes.yml
- group: auth
  href: https://artifacts.apis.io/tiledb/authentication/tiledb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tiledb-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.tiledb.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://documentation.cloud.tiledb.com/academy/home/
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.cloud.tiledb.com/academy/home/
- group: docs
  title: ''
  type: APIReference
  url: https://documentation.cloud.tiledb.com/academy/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://documentation.cloud.tiledb.com/academy/get-started/
- group: operate
  title: ''
  type: Support
  url: https://forum.tiledb.com/
- group: company
  title: ''
  type: Blog
  url: https://www.tiledb.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TileDB-Inc
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tiledb.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://cloud.tiledb.com/auth/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tiledb.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tiledb.com/privacy-policy
- group: build
  href: https://artifacts.apis.io/tiledb/packages/tiledb-packages.yml
  title: ''
  type: Packages
  url: packages/tiledb-packages.yml
- group: build
  href: https://artifacts.apis.io/tiledb/packages/tiledb-packages.yml
  title: ''
  type: SDKs
  url: packages/tiledb-packages.yml
- group: agent
  href: https://artifacts.apis.io/tiledb/llms/tiledb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tiledb-llms.txt
- group: design
  href: https://artifacts.apis.io/tiledb/conformance/tiledb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tiledb-conformance.yml
- group: design
  href: https://artifacts.apis.io/tiledb/errors/tiledb-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tiledb-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tiledb/lifecycle/tiledb-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tiledb-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tiledb/conventions/tiledb-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tiledb-conventions.yml
- group: operate
  href: https://artifacts.apis.io/tiledb/changelog/tiledb-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tiledb-changelog.yml
- group: build
  href: https://artifacts.apis.io/tiledb/cli/tiledb-cli.yml
  title: ''
  type: CLI
  url: cli/tiledb-cli.yml
- group: design
  href: https://artifacts.apis.io/tiledb/components/tiledb-components.yml
  title: ''
  type: Components
  url: components/tiledb-components.yml
- group: design
  href: https://artifacts.apis.io/tiledb/data-model/tiledb-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tiledb-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/tiledb/plans/tiledb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tiledb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tiledb/rate-limits/tiledb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tiledb-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/tiledb/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/tiledb/terms/tiledb-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tiledb-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tiledb/privacy/tiledb-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tiledb-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tiledb/eligibility/tiledb-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tiledb-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tiledb/ai-preferences/tiledb-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tiledb-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tiledb/data-license/tiledb-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tiledb-data-license.yml
created: '2026-08-30'
description: TileDB, Inc. builds a multimodal database around a single universal data model — the multi-dimensional array — that stores tables, genomics (VCF), single-cell (SOMA), biomedical imaging, vector embeddings, point clouds, files and ML models in one cloud-native format on S3, Azure Blob, GCS, Lustre or MinIO. The open-source TileDB Embedded storage engine is paired with TileDB Cloud (and the Carrara product line), a hosted and self-hostable platform for cataloging, sharing, governing and querying those assets, with serverless SQL, user-defined functions, task graphs, Jupyter notebooks and dashboards. The platform is programmable through the TileDB Storage Platform REST API (v1 and v2, whose Swagger 2.0 contracts TileDB publishes openly on GitHub), plus first-party clients for Python, R, Java, Go, C, C++, C#, JavaScript and Rust. The company is focused on life sciences and precision medicine.
finops:
- has_sources: true
  method: derived
  name: TileDB Finops
  primary_unit: seat
  service_category: ''
  slug: tiledb-finops
  template: false
image: https://images.ctfassets.net/nxe07oerbx6d/PTO0pDBxwkIxfaGzEiHPi/931e190a336eebdedc825cba1723b96b/TileDB-homepage-meta.jpg
layout: provider
modified: '2026-08-30'
name: TileDB
nav: Providers
network: true
overview: 'TileDB publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Array API, Array Tasks API, Assets API, and 16 more. Tagged areas include Company, Database, Multimodal Data, Life Sciences, and Genomics.


  The TileDB catalog on APIs.io includes 1 Spectral governance ruleset.


  TileDB''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 30 more developer resources.'
plans:
- name: TileDB Plans Pricing
  plan_count: 3
  slug: tiledb-plans-pricing
- name: TileDB Price Estimates
  plan_count: 0
  slug: tiledb-price-estimates
random_paper: 28
rate_limits:
- limit_count: 0
  name: TileDB Rate Limits
  slug: tiledb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: TileDB API Rules
  rule_count: 60
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 16
  slug: tiledb-rules
scopes:
- name: TileDB Scopes
  scope_count: 3
  slug: tiledb-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: strong
  composite: 57.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.5
      facet: regulatory
      mean: 12.1
      score: 22.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.97
  coverage:
    artifact_dirs: 39
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 31.8
    contract_quality: 54.1
    developer_ergonomics: 73.8
    discoverability: 71.4
    operational_transparency: 19.0
  previous_composite: 57.0
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 73.7
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tiledb/tiledb-2026-09-02T163742.png
security:
- kind: authentication
  name: TileDB Authentication
  slug: tiledb-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: TileDB Domain Security
  slug: tiledb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: tiledb-discover-and-inspect-arrays
  slug: tiledb-discover-and-inspect-arrays
  url: https://artifacts.apis.io/tiledb/skills/tiledb-discover-and-inspect-arrays.md
- name: tiledb-query-and-compute
  slug: tiledb-query-and-compute
  url: https://artifacts.apis.io/tiledb/skills/tiledb-query-and-compute.md
- name: tiledb-share-and-govern-assets
  slug: tiledb-share-and-govern-assets
  url: https://artifacts.apis.io/tiledb/skills/tiledb-share-and-govern-assets.md
slug: tiledb
tags:
- Company
- Database
- Multimodal Data
- Life Sciences
- Genomics
- Single Cell
- Biomedical Imaging
- Vector Search
- Data Management
- Cloud Storage
- Analytics
- Machine Learning
website: https://www.tiledb.com/
---
