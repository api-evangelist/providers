---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 1
  name: Alteryx Agentic Access
  operation_count: 50
  slug: alteryx-agentic-access
  summary_line: 50 operations · 36 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: 'REST API for managing workflows, schedules, and jobs on Alteryx Server. Provides Subscription, User V2, Admin V1, Admin V2, and V3 API endpoints for creating, updating, searching, and deleting users, '
  name: Alteryx Server API
  slug: alteryx-server-api
- description: The V1 API for Alteryx Server provides endpoints for admins including the Migratable Endpoint for migrating workflows across Server environments and the Auditlog Endpoint for tracking changes to syste
  name: Alteryx Server API V1
  slug: alteryx-server-api-v1
- description: API for interacting with Alteryx Analytics Gallery for workflow sharing and execution.
  name: Alteryx Gallery API
  slug: alteryx-gallery-api
- description: API for Alteryx Connect data catalog and collaboration platform.
  name: Alteryx Connect API
  slug: alteryx-connect-api
- description: The AlteryxEngine API allows you to call into the Alteryx Engine to build applications that can programmatically execute Alteryx Designer workflows. Workflows and applications can be executed as a sep
  name: Alteryx AlteryxEngine API
  slug: alteryx-alteryxengine-api
- description: REST API for Alteryx Designer Cloud (powered by Trifacta) providing data preparation, transformation, and pipeline management capabilities. Enables programmatic access to data preparation workflows an
  name: Alteryx Designer Cloud API
  slug: alteryx-designer-cloud-api
- baseURL: https://your-server/webapi
  baseurl_source: declared
  description: Manage collections of workflows, schedules, users, and user groups
  name: Alteryx Collections API
  phrasing_intents:
  - id: createCollection
    intent: Create a collection
    question: How do I create a new collection for a team?
  - id: getCollections
    intent: List all collections
    question: What collections exist on my Alteryx Server?
  - id: getCollection
    intent: Get a collection's details
    question: Who owns a particular collection and what are its permissions?
  - id: updateCollection
    intent: Rename a collection or change its owner
    question: Can I rename a collection or change who owns it?
  - id: deleteCollection
    intent: Delete a collection
    question: How do I delete a collection?
  - id: addUserToCollection
    intent: Add a user to a collection
    question: How do I add a user to a collection with specific permissions?
  - id: updateCollectionUserPermissions
    intent: Change a user's permissions in a collection
    question: Can I change what one user is allowed to do in a collection?
  - id: removeUserFromCollection
    intent: Remove a user from a collection
    question: How do I take a user out of a collection?
  phrasing_ops: 15
  slug: alteryx-collections-api
- baseURL: https://your-server/webapi
  baseurl_source: declared
  description: Manage stored credentials and credential sharing
  name: Alteryx Credentials API
  phrasing_intents:
  - id: getCredentials
    intent: List stored credentials
    question: Which stored credentials can I see?
  - id: createCredential
    intent: Store a new credential
    question: How do I store a Windows login credential for a user?
  - id: getCredential
    intent: Get a credential
    question: What username and password are stored in a credential?
  - id: updateCredential
    intent: Change a credential's password
    question: How do I rotate the password on an existing credential?
  - id: deleteCredential
    intent: Delete a credential
    question: How do I remove a credential from the system?
  - id: shareCredentialWithUser
    intent: Share a credential with a user
    question: How do I give a user access to a credential?
  - id: removeCredentialUserAccess
    intent: Revoke a user's access to a credential
    question: How do I stop a user from using a credential?
  - id: shareCredentialWithUserGroup
    intent: Share a credential with a user group
    question: How do I give a whole user group access to a credential?
  phrasing_ops: 9
  slug: alteryx-credentials-api
- baseURL: https://your-server/webapi
  baseurl_source: declared
  description: Manage and monitor workflow execution jobs
  name: Alteryx Jobs API
  phrasing_intents:
  - id: getWorkflowJobs
    intent: List a workflow's execution jobs
    question: Which jobs have run for a particular workflow?
  - id: createJob
    intent: Queue a new execution job for a workflow
    question: How do I run a workflow on demand instead of on its schedule?
  phrasing_ops: 2
  slug: alteryx-jobs-api
- baseURL: https://your-server/webapi
  baseurl_source: declared
  description: Create, retrieve, update, and delete workflow execution schedules
  name: Alteryx Schedules API
  phrasing_intents:
  - id: createSchedule
    intent: Schedule a workflow to run
    question: How do I schedule a workflow to run on a recurring schedule?
  - id: getSchedules
    intent: List scheduled workflow runs
    question: Which workflows are scheduled to run on my server?
  - id: getSchedule
    intent: Get a scheduled workflow run
    question: What iteration and owner does a particular schedule have?
  - id: updateSchedule
    intent: Replace a schedule's properties
    question: How do I fully replace a schedule's settings?
  - id: patchSchedule
    intent: Change a schedule's settings
    question: Can I change just the priority or worker tag of an existing schedule?
  - id: deleteSchedule
    intent: Delete a schedule
    question: How do I remove a scheduled workflow run?
  phrasing_ops: 6
  slug: alteryx-schedules-api
- baseURL: https://your-server/webapi
  baseurl_source: declared
  description: Manage user accounts, permissions, and asset transfers
  name: Alteryx Users API
  phrasing_intents:
  - id: createUser
    intent: Create a new user account
    question: How do I add a new user to the server?
  - id: getUsers
    intent: List users on the server
    question: Which users are on our Alteryx Server?
  - id: getUser
    intent: Get a user's profile
    question: What role and permissions does a particular user have?
  - id: updateUser
    intent: Update a user's profile and permissions
    question: How do I change a user's role or permissions?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove a user who owns no assets?
  - id: deactivateUser
    intent: Deactivate a user account
    question: How do I deactivate a user without deleting them?
  - id: resetUserPassword
    intent: Send a user a password reset email
    question: How do I send a password reset email to a user?
  - id: getUserAssets
    intent: List a user's owned assets
    question: What workflows, schedules and collections does a user own?
  phrasing_ops: 9
  slug: alteryx-users-api
- baseURL: https://your-server/webapi
  baseurl_source: declared
  description: Manage workflows including upload, retrieval, update, deletion, versioning, and job execution
  name: Alteryx Workflows API
  phrasing_intents:
  - id: uploadWorkflow
    intent: Upload a workflow package
    question: How do I upload a YXZP workflow package to Alteryx Server?
  - id: getWorkflows
    intent: List workflows
    question: Which workflows are on my Alteryx Server?
  - id: getWorkflow
    intent: Get a workflow's details
    question: What are the details of one specific workflow?
  - id: updateWorkflow
    intent: Update an existing workflow
    question: How do I change the owner or district tags of an existing workflow?
  - id: deleteWorkflow
    intent: Delete a workflow
    question: How do I delete a workflow from the server?
  - id: uploadWorkflowVersion
    intent: Upload a new version of a workflow
    question: How do I add a new version to an existing workflow?
  - id: downloadWorkflowPackage
    intent: Download a workflow package
    question: How do I download the YXZP package of a workflow?
  - id: getWorkflowQuestions
    intent: Get a workflow's input questions
    question: What input questions does an analytic app workflow ask?
  phrasing_ops: 9
  slug: alteryx-workflows-api
artifact_total: 153
collections:
- collection_type: postman
  name: Alteryx Server API V3 Collections API
  slug: postman-alteryx-collections-api
- collection_type: postman
  name: Alteryx Server API V3 Collections Credentials API
  slug: postman-alteryx-credentials-api
- collection_type: postman
  name: Alteryx Server API V3 Collections Jobs API
  slug: postman-alteryx-jobs-api
- collection_type: postman
  name: Alteryx Server API V3 Collections Schedules API
  slug: postman-alteryx-schedules-api
- collection_type: postman
  name: Alteryx Server API V3 Collections Users API
  slug: postman-alteryx-users-api
- collection_type: postman
  name: Alteryx Server API V3 Collections Workflows API
  slug: postman-alteryx-workflows-api
- collection_type: open
  name: Alteryx Server API V3 Collections API
  slug: open-alteryx-collections-api
- collection_type: open
  name: Alteryx Server API V3 Collections Credentials API
  slug: open-alteryx-credentials-api
- collection_type: open
  name: Alteryx Server API V3 Collections Jobs API
  slug: open-alteryx-jobs-api
- collection_type: open
  name: Alteryx Server API V3 Collections Schedules API
  slug: open-alteryx-schedules-api
- collection_type: open
  name: Alteryx Server API V3
  slug: open-alteryx-server-api-v3
- collection_type: open
  name: Alteryx Server API V3 Collections Users API
  slug: open-alteryx-users-api
- collection_type: open
  name: Alteryx Server API V3 Collections Workflows API
  slug: open-alteryx-workflows-api
common:
- group: other
  href: https://artifacts.apis.io/alteryx/capabilities/alteryx-capability-edges.yml
  title: Alteryx Business Capability Map
  type: CapabilityMap
  url: capabilities/alteryx-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/alteryx/plans/alteryx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alteryx-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/alteryx/rate-limits/alteryx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/alteryx-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/alteryx/finops/alteryx-finops.yml
  title: ''
  type: FinOps
  url: finops/alteryx-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.alteryx.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/alteryx/overview
- group: agent
  href: https://artifacts.apis.io/alteryx/agentic-access/alteryx-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alteryx-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/alteryx/security/alteryx-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/alteryx-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/alteryx/security/alteryx-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/alteryx-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/alteryx/security/alteryx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alteryx-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/alteryx/authentication/alteryx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alteryx-authentication.yml
- group: auth
  href: https://artifacts.apis.io/alteryx/scopes/alteryx-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/alteryx-scopes.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.alteryx.com/current/en/developer-help.html
- group: start
  title: ''
  type: GettingStarted
  url: https://help.alteryx.com/current/en/developer-help/apis/get-started-with-apis.html
- group: build
  title: ''
  type: SDKs
  url: https://help.alteryx.com/current/en/developer-help/platform-sdk.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.alteryx.com
- group: operate
  title: ''
  type: Support
  url: https://community.alteryx.com
- group: company
  title: ''
  type: Blog
  url: https://community.alteryx.com/t5/Engine-Works/bg-p/engine-works
- group: other
  title: ''
  type: X
  url: https://twitter.com/alteryx
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alteryx
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/alteryx
- group: commercial
  title: ''
  type: Pricing
  url: https://www.alteryx.com/products/pricing
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.alteryx.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.alteryx.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alteryx.com/privacy-policy
- group: commercial
  title: ''
  type: Legal
  url: https://www.alteryx.com/legal
- group: other
  href: https://artifacts.apis.io/alteryx/privacy/alteryx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alteryx-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alteryx/compliance/alteryx-compliance.yml
  title: ''
  type: Attestations
  url: compliance/alteryx-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alteryx/skills
created: '2024-01-15'
description: Alteryx is an analytics automation platform that enables data analysts and scientists to break data barriers, deliver insights, and experience the thrill of getting to the answer faster.
examples:
- key_count: 4
  name: Alteryx Server V3 Collection Example
  slug: alteryx-server-v3-collection-example
- key_count: 6
  name: Alteryx Server V3 Collection Permission Flags Example
  slug: alteryx-server-v3-collection-permission-flags-example
- key_count: 7
  name: Alteryx Server V3 Collection User Permission Example
  slug: alteryx-server-v3-collection-user-permission-example
- key_count: 4
  name: Alteryx Server V3 Create Job Contract Example
  slug: alteryx-server-v3-create-job-contract-example
- key_count: 8
  name: Alteryx Server V3 Create Schedule Contract Example
  slug: alteryx-server-v3-create-schedule-contract-example
- key_count: 17
  name: Alteryx Server V3 Create User Contract Example
  slug: alteryx-server-v3-create-user-contract-example
- key_count: 2
  name: Alteryx Server V3 Credential Example
  slug: alteryx-server-v3-credential-example
- key_count: 2
  name: Alteryx Server V3 Error Response Example
  slug: alteryx-server-v3-error-response-example
- key_count: 10
  name: Alteryx Server V3 Job Detail Example
  slug: alteryx-server-v3-job-detail-example
- key_count: 6
  name: Alteryx Server V3 Job Summary Example
  slug: alteryx-server-v3-job-summary-example
- key_count: 9
  name: Alteryx Server V3 Patch Schedule Contract Example
  slug: alteryx-server-v3-patch-schedule-contract-example
- key_count: 24
  name: Alteryx Server V3 Schedule Detail Example
  slug: alteryx-server-v3-schedule-detail-example
- key_count: 9
  name: Alteryx Server V3 Schedule Iteration Example
  slug: alteryx-server-v3-schedule-iteration-example
- key_count: 6
  name: Alteryx Server V3 Schedule Summary Example
  slug: alteryx-server-v3-schedule-summary-example
- key_count: 10
  name: Alteryx Server V3 Update Schedule Contract Example
  slug: alteryx-server-v3-update-schedule-contract-example
- key_count: 21
  name: Alteryx Server V3 Update User Contract Example
  slug: alteryx-server-v3-update-user-contract-example
- key_count: 15
  name: Alteryx Server V3 Update Workflow Contract Example
  slug: alteryx-server-v3-update-workflow-contract-example
- key_count: 3
  name: Alteryx Server V3 User Asset Example
  slug: alteryx-server-v3-user-asset-example
- key_count: 22
  name: Alteryx Server V3 User Detail Example
  slug: alteryx-server-v3-user-detail-example
- key_count: 17
  name: Alteryx Server V3 Workflow Detail Example
  slug: alteryx-server-v3-workflow-detail-example
- key_count: 6
  name: Alteryx Server V3 Workflow Question Example
  slug: alteryx-server-v3-workflow-question-example
- key_count: 8
  name: Alteryx Server V3 Workflow Summary Example
  slug: alteryx-server-v3-workflow-summary-example
- key_count: 10
  name: Alteryx Server V3 Workflow Version Details Example
  slug: alteryx-server-v3-workflow-version-details-example
- key_count: 15
  name: Alteryx Server V3 Workflow Version Example
  slug: alteryx-server-v3-workflow-version-example
features:
- description: Visual drag-and-drop workflow builder for automating data preparation, blending, and analytics pipelines.
  name: Workflow Automation
- description: Schedule workflows to run at specific times or intervals for automated recurring analytics processes.
  name: Scheduled Execution
- description: Fine-grained user management with role-based access control for shared workflow environments.
  name: User and Access Management
- description: Secure storage and sharing of data source credentials across workflows and users.
  name: Credential Management
- description: Organize workflows, schedules, and users into collections for logical grouping and permission management.
  name: Collection Organization
- description: Browser-based data preparation and transformation through Designer Cloud with AI-assisted suggestions.
  name: Cloud Data Preparation
finops:
- has_sources: true
  method: derived
  name: Alteryx Finops
  primary_unit: user
  service_category: ''
  slug: alteryx-finops
  template: false
image: https://www.alteryx.com/sites/default/files/alteryx-logo-2021.svg
integrations:
- description: Native connector for reading from and writing to Snowflake data warehouse for cloud analytics.
  name: Snowflake
- description: Publish prepared data directly to Tableau Server for visualization and business intelligence.
  name: Tableau
- description: Connect to Salesforce CRM data for analytics, reporting, and automated data synchronization.
  name: Salesforce
- description: Read and write data to Amazon S3 for cloud-based data lake analytics workflows.
  name: AWS S3
- description: Integration with Azure data services including SQL Database, Blob Storage, and Synapse Analytics.
  name: Microsoft Azure
json_schemas:
- name: Collection
  property_count: 4
  slug: alteryx-collection
- name: CollectionPermissionFlags
  property_count: 6
  slug: alteryx-collectionpermissionflags
- name: CollectionUserPermission
  property_count: 7
  slug: alteryx-collectionuserpermission
- name: CreateJobContract
  property_count: 4
  slug: alteryx-createjobcontract
- name: CreateScheduleContract
  property_count: 9
  slug: alteryx-createschedulecontract
- name: CreateUserContract
  property_count: 17
  slug: alteryx-createusercontract
- name: Credential
  property_count: 2
  slug: alteryx-credential
- name: ErrorResponse
  property_count: 2
  slug: alteryx-errorresponse
- name: JobDetail
  property_count: 10
  slug: alteryx-jobdetail
- name: JobSummary
  property_count: 6
  slug: alteryx-jobsummary
- name: PatchScheduleContract
  property_count: 10
  slug: alteryx-patchschedulecontract
- name: ScheduleDetail
  property_count: 25
  slug: alteryx-scheduledetail
- name: ScheduleIteration
  property_count: 9
  slug: alteryx-scheduleiteration
- name: ScheduleSummary
  property_count: 6
  slug: alteryx-schedulesummary
- name: CollectionPermissionFlags
  property_count: 6
  slug: alteryx-server-v3-collection-permission-flags
- name: Collection
  property_count: 4
  slug: alteryx-server-v3-collection
- name: CollectionUserPermission
  property_count: 7
  slug: alteryx-server-v3-collection-user-permission
- name: CreateJobContract
  property_count: 4
  slug: alteryx-server-v3-create-job-contract
- name: CreateScheduleContract
  property_count: 8
  slug: alteryx-server-v3-create-schedule-contract
- name: CreateUserContract
  property_count: 17
  slug: alteryx-server-v3-create-user-contract
- name: Credential
  property_count: 2
  slug: alteryx-server-v3-credential
- name: ErrorResponse
  property_count: 2
  slug: alteryx-server-v3-error-response
- name: JobDetail
  property_count: 10
  slug: alteryx-server-v3-job-detail
- name: JobSummary
  property_count: 6
  slug: alteryx-server-v3-job-summary
- name: PatchScheduleContract
  property_count: 9
  slug: alteryx-server-v3-patch-schedule-contract
- name: ScheduleDetail
  property_count: 24
  slug: alteryx-server-v3-schedule-detail
- name: ScheduleIteration
  property_count: 9
  slug: alteryx-server-v3-schedule-iteration
- name: ScheduleSummary
  property_count: 6
  slug: alteryx-server-v3-schedule-summary
- name: UpdateScheduleContract
  property_count: 10
  slug: alteryx-server-v3-update-schedule-contract
- name: UpdateUserContract
  property_count: 21
  slug: alteryx-server-v3-update-user-contract
- name: UpdateWorkflowContract
  property_count: 15
  slug: alteryx-server-v3-update-workflow-contract
- name: UserAsset
  property_count: 3
  slug: alteryx-server-v3-user-asset
- name: UserDetail
  property_count: 22
  slug: alteryx-server-v3-user-detail
- name: WorkflowDetail
  property_count: 17
  slug: alteryx-server-v3-workflow-detail
- name: WorkflowQuestion
  property_count: 6
  slug: alteryx-server-v3-workflow-question
- name: WorkflowSummary
  property_count: 8
  slug: alteryx-server-v3-workflow-summary
- name: WorkflowVersionDetails
  property_count: 10
  slug: alteryx-server-v3-workflow-version-details
- name: WorkflowVersion
  property_count: 15
  slug: alteryx-server-v3-workflow-version
- name: UpdateScheduleContract
  property_count: 11
  slug: alteryx-updateschedulecontract
- name: UpdateUserContract
  property_count: 21
  slug: alteryx-updateusercontract
- name: UpdateWorkflowContract
  property_count: 15
  slug: alteryx-updateworkflowcontract
- name: UserAsset
  property_count: 3
  slug: alteryx-userasset
- name: UserDetail
  property_count: 22
  slug: alteryx-userdetail
- name: Alteryx Workflow
  property_count: 22
  slug: alteryx-workflow
- name: WorkflowDetail
  property_count: 17
  slug: alteryx-workflowdetail
- name: WorkflowQuestion
  property_count: 6
  slug: alteryx-workflowquestion
- name: WorkflowSummary
  property_count: 8
  slug: alteryx-workflowsummary
- name: WorkflowVersion
  property_count: 16
  slug: alteryx-workflowversion
- name: WorkflowVersionDetails
  property_count: 10
  slug: alteryx-workflowversiondetails
json_structures:
- name: Alteryx Server V3 Collection Permission Flags Structure
  property_count: 6
  slug: alteryx-server-v3-collection-permission-flags-structure
- name: Alteryx Server V3 Collection Structure
  property_count: 4
  slug: alteryx-server-v3-collection-structure
- name: Alteryx Server V3 Collection User Permission Structure
  property_count: 7
  slug: alteryx-server-v3-collection-user-permission-structure
- name: Alteryx Server V3 Create Job Contract Structure
  property_count: 4
  slug: alteryx-server-v3-create-job-contract-structure
- name: Alteryx Server V3 Create Schedule Contract Structure
  property_count: 8
  slug: alteryx-server-v3-create-schedule-contract-structure
- name: Alteryx Server V3 Create User Contract Structure
  property_count: 17
  slug: alteryx-server-v3-create-user-contract-structure
- name: Alteryx Server V3 Credential Structure
  property_count: 2
  slug: alteryx-server-v3-credential-structure
- name: Alteryx Server V3 Error Response Structure
  property_count: 2
  slug: alteryx-server-v3-error-response-structure
- name: Alteryx Server V3 Job Detail Structure
  property_count: 10
  slug: alteryx-server-v3-job-detail-structure
- name: Alteryx Server V3 Job Summary Structure
  property_count: 6
  slug: alteryx-server-v3-job-summary-structure
- name: Alteryx Server V3 Patch Schedule Contract Structure
  property_count: 9
  slug: alteryx-server-v3-patch-schedule-contract-structure
- name: Alteryx Server V3 Schedule Detail Structure
  property_count: 24
  slug: alteryx-server-v3-schedule-detail-structure
- name: Alteryx Server V3 Schedule Iteration Structure
  property_count: 9
  slug: alteryx-server-v3-schedule-iteration-structure
- name: Alteryx Server V3 Schedule Summary Structure
  property_count: 6
  slug: alteryx-server-v3-schedule-summary-structure
- name: Alteryx Server V3 Update Schedule Contract Structure
  property_count: 10
  slug: alteryx-server-v3-update-schedule-contract-structure
- name: Alteryx Server V3 Update User Contract Structure
  property_count: 21
  slug: alteryx-server-v3-update-user-contract-structure
- name: Alteryx Server V3 Update Workflow Contract Structure
  property_count: 15
  slug: alteryx-server-v3-update-workflow-contract-structure
- name: Alteryx Server V3 User Asset Structure
  property_count: 3
  slug: alteryx-server-v3-user-asset-structure
- name: Alteryx Server V3 User Detail Structure
  property_count: 22
  slug: alteryx-server-v3-user-detail-structure
- name: Alteryx Server V3 Workflow Detail Structure
  property_count: 17
  slug: alteryx-server-v3-workflow-detail-structure
- name: Alteryx Server V3 Workflow Question Structure
  property_count: 6
  slug: alteryx-server-v3-workflow-question-structure
- name: Alteryx Server V3 Workflow Summary Structure
  property_count: 8
  slug: alteryx-server-v3-workflow-summary-structure
- name: Alteryx Server V3 Workflow Version Details Structure
  property_count: 10
  slug: alteryx-server-v3-workflow-version-details-structure
- name: Alteryx Server V3 Workflow Version Structure
  property_count: 15
  slug: alteryx-server-v3-workflow-version-structure
- name: Alteryx Structure
  property_count: 0
  slug: alteryx-structure
jsonld:
- class_count: 0
  name: Alteryx Context
  property_count: 8
  slug: alteryx-context
- class_count: 0
  name: Alteryx Server V3 Context
  property_count: 0
  slug: alteryx-server-v3-context
layout: provider
modified: '2026-05-19'
name: Alteryx
nav: Providers
network: true
overview: 'Alteryx publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Collections API, Credentials API, Jobs API, and 9 more. Tagged areas include Analytics, Automation, Data Engineering, Data Preparation, and Data Science.


  The Alteryx catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Alteryx''s developer surface includes authentication, getting-started guide, support, engineering blog, pricing, legal docs, and 23 more developer resources.'
plans:
- name: Alteryx Plans Pricing
  plan_count: 3
  slug: alteryx-plans-pricing
- name: Alteryx Price Estimates
  plan_count: 0
  slug: alteryx-price-estimates
random_paper: 17
rate_limits:
- limit_count: 2
  name: Alteryx Rate Limits
  slug: alteryx-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Alteryx — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: alteryx-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Alteryx API Rules
  rule_count: 16
  severity_counts:
    error: 8
    hint: 0
    info: 2
    warn: 6
  slug: alteryx-spectral-rules
scopes:
- name: Alteryx Scopes
  scope_count: 0
  slug: alteryx-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.99
      facet: regulatory
      mean: 15.1
      score: 41.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.51
  coverage:
    artifact_dirs: 30
    catalog_earned: 58.5
    catalog_earned_first_party: 12.0
    catalog_gap: 56.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 13.6
    contract_quality: 61.6
    developer_ergonomics: 48.1
    discoverability: 57.1
    operational_transparency: 26.2
  previous_composite: 53.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/alteryx/alteryx-2026-06-20T171552.png
security:
- kind: authentication
  name: Alteryx Authentication
  slug: alteryx-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Alteryx Domain Security
  slug: alteryx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Alteryx Vulnerability Disclosure
  slug: alteryx-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Alteryx Trust Center
  slug: alteryx-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, FedRAMP, GDPR, CSA STAR
slug: alteryx
tags:
- Analytics
- Automation
- Data Engineering
- Data Preparation
- Data Science
- ETL
- Machine Learning
- Predictive Analytics
use_cases:
- description: Schedule and automate data preparation workflows to generate recurring business reports.
  name: Automated Reporting Pipelines
- description: Migrate workflows and configurations across Server environments using the V1 migration API.
  name: Data Migration
- description: Automate user provisioning, credential management, and workflow deployment through the V3 admin API.
  name: Server Administration Automation
- description: Enable business users to discover and run published workflows through the Gallery API.
  name: Self-Service Analytics
- description: Catalog and discover data assets across the organization using Alteryx Connect APIs.
  name: Enterprise Data Catalog
website: https://www.alteryx.com/
---
