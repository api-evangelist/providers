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
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 103
  human_in_the_loop: 6
  name: Wherobots Agentic Access
  operation_count: 193
  slug: wherobots-agentic-access
  summary_line: 193 operations · 103 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  description: The audit-log API from Wherobots — 2 operation(s) for audit-log.
  name: Wherobots Audit Log API
  phrasing_intents:
  - id: queryAuditLog
    intent: Search the audit log
    question: Who changed what in our account recently?
  - id: exportAuditLog
    intent: Export the audit log as CSV
    question: Can I download the audit log as a CSV file?
  phrasing_ops: 2
  slug: wherobots-audit-log-api
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  description: The catalogs API from Wherobots — 7 operation(s) for catalogs.
  name: Wherobots Catalogs API
  phrasing_intents:
  - id: listCatalogs
    intent: List all managed catalogs
    question: Which managed catalogs exist in my organization?
  - id: createCatalog
    intent: Create a managed catalog
    question: How do I create a new managed catalog?
  - id: listNamespaces
    intent: List namespaces in a catalog
    question: What namespaces are in a given catalog?
  - id: listTables
    intent: List tables in a namespace
    question: Which tables are in a namespace of a catalog?
  - id: getTable
    intent: Get details of a table
    question: What are the details of a specific table in a catalog?
  - id: deleteTable
    intent: Remove a table from a catalog
    question: How do I remove a table from a catalog?
  - id: getTableCredentials
    intent: Get temporary credentials for a table
    question: How do I get temporary credentials to read a table's storage?
  - id: getView
    intent: Get a view's details
    question: What do I know about a specific view in a namespace?
  phrasing_ops: 9
  slug: wherobots-catalogs-api
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  description: The cloud-connections API from Wherobots — 11 operation(s) for cloud-connections.
  name: Wherobots Cloud Connections API
  phrasing_intents:
  - id: listCloudConnections
    intent: List cloud connections
    question: Which cloud connections have I set up?
  - id: createCloudConnection
    intent: Create a cloud connection
    question: How do I connect a new AWS account as a cloud connection?
  - id: getCloudConnection
    intent: Get a cloud connection
    question: What are the details of one cloud connection?
  - id: deleteCloudConnection
    intent: Delete a cloud connection
    question: How do I remove a cloud connection?
  - id: verifyCloudConnection
    intent: Verify a cloud connection
    question: How do I confirm a cloud connection works?
  - id: getCloudConnectionCreateLink
    intent: Get a Quick-Create link for a connection stack
    question: Can I get a CloudFormation link to create the connection stack?
  - id: getCloudConnectionStorageCreateLink
    intent: Get a Quick-Create link for an S3 binding stack
    question: Can I get a link to create an S3 binding stack for a bucket?
  - id: downloadCloudConnectionTemplate
    intent: Download a connection stack's CloudFormation template
    question: Can I download the rendered template for a connection stack?
  phrasing_ops: 13
  slug: wherobots-cloud-connections-api
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  description: The coupon API from Wherobots — 1 operation(s) for coupon.
  name: Wherobots Coupon API
  phrasing_intents:
  - id: redeemCoupon
    intent: Redeem an organization coupon
    question: How do I redeem a coupon code for my organization?
  phrasing_ops: 1
  slug: wherobots-coupon-api
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  description: The environment-override--preset API from Wherobots — 2 operation(s) for environment-override--preset.
  name: Wherobots Environment Override Preset API
  phrasing_intents:
  - id: listEnvironmentOverridePresets
    intent: List environment override presets
    question: Which environment override presets are available?
  - id: createOrUpdateEnvironmentOverridePreset
    intent: Create or update an environment override preset
    question: How do I save a Spark configuration preset for a cluster?
  - id: deleteEnvironmentOverridePreset
    intent: Delete an environment override preset
    question: How do I remove a saved Spark configuration preset?
  phrasing_ops: 3
  slug: wherobots-environment-override-preset-api
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  description: The environment-preset API from Wherobots — 2 operation(s) for environment-preset.
  name: Wherobots Environment Preset API
  phrasing_intents:
  - id: listEnvironmentPresets
    intent: List saved Spark environment presets
    question: Which Spark environment presets have I saved?
  - id: createOrUpdateEnvironmentPreset
    intent: Create or update a Spark environment preset
    question: How do I save a Spark environment preset with its dependencies?
  - id: deleteEnvironmentPreset
    intent: Delete a Spark environment preset
    question: How do I delete a Spark environment preset I no longer use?
  phrasing_ops: 3
  slug: wherobots-environment-preset-api
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  description: The files API from Wherobots — 8 operation(s) for files.
  name: Wherobots Files API
  phrasing_intents:
  - id: getIntegrationDirectory
    intent: List an integration's storage directory
    question: What files are stored in an integration's directory?
  - id: getDirectory
    intent: List files in managed storage
    question: How do I list the files in my managed storage?
  - id: createUploadUrl
    intent: Create a URL for uploading a file
    question: How do I get a link to upload a file to managed storage?
  - id: deleteFiles
    intent: Delete files from managed storage
    question: How do I delete files from managed storage?
  - id: createFolder
    intent: Create a folder in managed storage
    question: How do I create a folder in managed storage?
  - id: downloadFile
    intent: Download a file from managed storage
    question: How do I download a file from managed storage?
  - id: renameFile
    intent: Rename a file in managed storage
    question: How do I rename a file in managed storage?
  - id: createIngestCredentials
    intent: Create temporary ingest credentials
    question: How do I get temporary credentials to ingest files?
  phrasing_ops: 8
  slug: wherobots-files-api
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  description: The Flags API from Wherobots — 1 operation(s) for flags.
  name: Wherobots Flags API
  phrasing_intents:
  - id: listFeatureFlags
    intent: List feature flags (debug only)
    question: Which feature flags are currently enabled in Wherobots Cloud?
  phrasing_ops: 1
  slug: wherobots-flags-api
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  description: The foreign-catalog API from Wherobots — 4 operation(s) for foreign-catalog.
  name: Wherobots Foreign Catalog API
  phrasing_intents:
  - id: listForeignCatalogs
    intent: List foreign catalogs
    question: Which external data catalogs can I see?
  - id: createForeignCatalog
    intent: Create a foreign catalog connection
    question: How do I connect to an external data catalog?
  - id: getForeignCatalog
    intent: Get a foreign catalog
    question: What are the details of one foreign catalog?
  - id: updateForeignCatalog
    intent: Update a foreign catalog
    question: Can I change the settings of an existing foreign catalog?
  - id: deleteForeignCatalog
    intent: Delete a foreign catalog
    question: How do I remove an external data catalog?
  - id: testUnsavedForeignCatalogConnection
    intent: Test a foreign catalog connection before creating it
    question: Can I check connection details for a foreign catalog before creating it?
  - id: testExistingForeignCatalogConnection
    intent: Test an existing foreign catalog connection
    question: How do I verify an external data catalog is still reachable?
  phrasing_ops: 7
  slug: wherobots-foreign-catalog-api
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Health API from Wherobots — 1 operation(s) for health.
  name: Wherobots Health API
  phrasing_intents:
  - id: healthCheck
    intent: Check the service health
    question: Is the service up right now?
  phrasing_ops: 1
  slug: wherobots-health-api
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  description: The Is Super User API from Wherobots — 1 operation(s) for is super user.
  name: Wherobots Is Super User API
  phrasing_intents:
  - id: isSuperUser
    intent: Check whether the current user is a superuser
    question: Is the user who owns this API key a superuser?
  phrasing_ops: 1
  slug: wherobots-is-super-user-api
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  description: The jupyter_lab API from Wherobots — 5 operation(s) for jupyter_lab.
  name: Wherobots Jupyter Lab API
  phrasing_intents:
  - id: getNotebookInstance
    intent: Get a Jupyter notebook instance
    question: How do I look up one Jupyter notebook instance by its ID?
  - id: latestNotebookInstance
    intent: Get my latest Jupyter notebook instance
    question: Which Jupyter notebook instance did I start most recently?
  - id: listNotebookInstances
    intent: List my Jupyter notebook instances
    question: What Jupyter notebook instances do I have?
  - id: createNotebookInstance
    intent: Create a Jupyter notebook instance
    question: How do I start a new Jupyter notebook instance in a region?
  - id: destroyNotebookInstance
    intent: Destroy a Jupyter notebook instance
    question: How do I shut down and destroy a Jupyter notebook instance?
  - id: getNotebookConfigHint
    intent: Get Jupyter notebook config hints
    question: What runtime and version hints does the notebook service suggest?
  phrasing_ops: 6
  slug: wherobots-jupyter-lab-api
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  description: The management API from Wherobots — 16 operation(s) for management.
  name: Wherobots Management API
  phrasing_intents:
  - id: getOrganizationSubscription
    intent: Get an organization's subscription
    question: What plan and subscription type is an organization on?
  - id: getOrganizationWorkloadCosts
    intent: Get workload costs for an organization
    question: How much are the workloads of another organization costing?
  - id: listAllQuotas
    intent: List quotas across all organizations
    question: What quotas are set across every organization?
  - id: getOrganizationQuotas
    intent: Get an organization's quotas
    question: What quotas does one organization have?
  - id: updateOrganizationQuota
    intent: Change an organization's quota
    question: How do I raise a quota for an organization?
  - id: refreshOrganizationQuotas
    intent: Refresh an organization's K8s quotas
    question: How do I sync an organization's quotas back into its Kubernetes cluster?
  - id: refreshOrganizationUsers
    intent: Refresh an organization's user list
    question: How do I sync the users in an organization with the directory?
  - id: verifyOrganization
    intent: Verify an organization
    question: How do I verify an organization's details?
  phrasing_ops: 16
  slug: wherobots-management-api
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  description: The me API from Wherobots — 3 operation(s) for me.
  name: Wherobots Me API
  phrasing_intents:
  - id: getMe
    intent: Get my own user profile
    question: What profile details are stored for the user I'm signed in as?
  - id: updateRole
    intent: Change my own role
    question: How do I change the role assigned to my own user account?
  - id: verifyPathAccess
    intent: Check whether I can access an app path
    question: Can I check whether my current user has access to a specific app path?
  phrasing_ops: 3
  slug: wherobots-me-api
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  description: The orb API from Wherobots — 1 operation(s) for orb.
  name: Wherobots Orb API
  phrasing_intents:
  - id: orb_webhook_webhook_orb_post
    intent: Send an Orb webhook
    question: How do I send an Orb webhook to my own server?
  phrasing_ops: 1
  slug: wherobots-orb-api
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  description: The organization API from Wherobots — 25 operation(s) for organization.
  name: Wherobots Organization API
  phrasing_intents:
  - id: listQuotas
    intent: List the organization's quotas
    question: What are my organization's usage quotas?
  - id: redeemCoupon
    intent: Redeem an organization coupon
    question: How do I apply a coupon code to my organization?
  - id: getOrganizationInvitations
    intent: List pending organization invitations
    question: Who has been invited to my organization and not accepted yet?
  - id: getMyOrganization
    intent: Get the current user's organization
    question: Which organization am I signed in to?
  - id: deleteMyOrganization
    intent: Delete the current organization
    question: How do I permanently delete my organization?
  - id: updateMyOrganization
    intent: Update the current organization's settings
    question: How do I change my organization's name or billing contact?
  - id: inviteUsers
    intent: Invite users to the organization
    question: How do I invite new people to my organization?
  - id: cancelInvitation
    intent: Cancel a pending organization invitation
    question: How do I withdraw an invitation I sent to someone?
  phrasing_ops: 27
  slug: wherobots-organization-api
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  description: The quota API from Wherobots — 1 operation(s) for quota.
  name: Wherobots Quota API
  phrasing_intents:
  - id: listQuotas
    intent: List an organization's quotas
    question: What quotas are set on my organization?
  phrasing_ops: 1
  slug: wherobots-quota-api
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  description: The rasterflow API from Wherobots — 1 operation(s) for rasterflow.
  name: Wherobots Rasterflow API
  phrasing_intents:
  - id: cancelRasterflowRun
    intent: Cancel a running Rasterflow workflow run
    question: How do I stop a Union workflow run that is still running?
  phrasing_ops: 1
  slug: wherobots-rasterflow-api
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  description: The runs API from Wherobots — 5 operation(s) for runs.
  name: Wherobots Runs API
  phrasing_intents:
  - id: listJobRuns
    intent: List job runs
    question: Which job runs have finished in a region?
  - id: createJobRun
    intent: Run a Python or JAR job
    question: How do I run a Python script on a Spark cluster?
  - id: getJobRun
    intent: Get a job run
    question: What is the status of a specific job run?
  - id: cancelJobRun
    intent: Cancel a job run
    question: Can I stop a job run that is still running?
  - id: getJobRunLogs
    intent: Get logs for a job run
    question: Where can I see the logs from a finished job run?
  - id: getJobRunMetrics
    intent: Get metrics for a job run
    question: How much time did a job run take?
  phrasing_ops: 6
  slug: wherobots-runs-api
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  description: The service API from Wherobots — 3 operation(s) for service.
  name: Wherobots Service API
  phrasing_intents:
  - id: listServicePrincipals
    intent: List service principals
    question: Which service principals exist in my organization?
  - id: getServicePrincipal
    intent: Get a service principal
    question: What roles and policies does a specific service principal have?
  - id: updateServicePrincipal
    intent: Update a service principal
    question: Can I change the roles or policies on an existing service principal?
  - id: deleteServicePrincipal
    intent: Delete a service principal
    question: How do I remove a service account I no longer use?
  - id: registerServicePrincipal
    intent: Register a new service principal
    question: How do I create a new service account for an application?
  phrasing_ops: 5
  slug: wherobots-service-api
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  conformant_ops: 0
  description: The service_token_endpoint API from Wherobots — 3 operation(s) for service_token_endpoint.
  name: Wherobots Service Token Endpoint API
  phrasing_intents:
  - id: getSteJwks
    intent: Get the JWKS for verifying service tokens
    question: Where do I get the public keys to verify a service token?
  - id: exchangeAccessToken
    intent: Exchange a refresh token for an access token
    question: How do I get a new access token when my refresh token is still valid?
  - id: exchangeIcebergToken
    intent: Exchange a token for Iceberg REST access
    question: How do I get an Iceberg REST client token from my existing access token?
  phrasing_ops: 3
  slug: wherobots-service-token-endpoint-api
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  description: The solution_notebooks API from Wherobots — 3 operation(s) for solution_notebooks.
  name: Wherobots Solution Notebooks API
  phrasing_intents:
  - id: listSolutionNotebooks
    intent: List solution notebooks
    question: Which solution notebooks are available to me?
  - id: createSolutionNotebook
    intent: Create a solution notebook
    question: How do I add a new solution notebook from an EFS path?
  - id: getSolutionNotebook
    intent: Get a solution notebook
    question: What are the details of one solution notebook?
  - id: replaceSolutionNotebook
    intent: Replace a solution notebook
    question: How do I overwrite a solution notebook's name and EFS path?
  - id: deleteSolutionNotebook
    intent: Delete a solution notebook
    question: How do I delete a solution notebook?
  - id: getSolutionNotebookThumbnail
    intent: Get a solution notebook's thumbnail
    question: What does the thumbnail of a solution notebook look like?
  phrasing_ops: 6
  slug: wherobots-solution-notebooks-api
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  description: The sql API from Wherobots — 3 operation(s) for sql.
  name: Wherobots Sql API
  phrasing_intents:
  - id: listSqlSessions
    intent: List my SQL sessions
    question: Which SQL sessions am I running right now?
  - id: getSqlSession
    intent: Get a SQL session
    question: How do I check the status of one SQL session?
  - id: deleteSqlSession
    intent: Delete a SQL session
    question: Can I end a SQL session I no longer need?
  - id: createSqlSession
    intent: Create a SQL session
    question: How do I start a new SQL session for a runtime?
  phrasing_ops: 4
  slug: wherobots-sql-api
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  description: The storage API from Wherobots — 12 operation(s) for storage.
  name: Wherobots Storage API
  phrasing_intents:
  - id: listIntegration
    intent: List storage integrations
    question: Which cloud storage integrations are connected to my account?
  - id: createIntegration
    intent: Connect a cloud storage integration
    question: How do I connect an S3 bucket as a storage integration?
  - id: deleteIntegration
    intent: Delete a storage integration
    question: How do I disconnect a storage integration?
  - id: getIntegration
    intent: Get a storage integration
    question: What path and role does a specific storage integration use?
  - id: getTrustRelationship
    intent: Get the IAM trust relationship
    question: What IAM trust relationship does my account have?
  - id: getS3AccessType
    intent: Check the access type of an S3 bucket
    question: Is a given S3 bucket public or private?
  - id: getSamplePolicy
    intent: Get an IAM policy for a storage integration
    question: Can I see an example IAM policy for a storage integration?
  - id: getStorageCredentials
    intent: Get temporary credentials for a storage path
    question: How do I get temporary AWS credentials to write to an S3 path?
  phrasing_ops: 17
  slug: wherobots-storage-api
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  description: The stripe API from Wherobots — 1 operation(s) for stripe.
  name: Wherobots Stripe API
  phrasing_intents:
  - id: stripe_webhook_webhook_stripe_subscriptions_post
    intent: Receive Stripe subscription events
    question: How does Wherobots receive Stripe subscription events?
  phrasing_ops: 1
  slug: wherobots-stripe-api
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  description: The subscriptions API from Wherobots — 7 operation(s) for subscriptions.
  name: Wherobots Subscriptions API
  phrasing_intents:
  - id: getAmazonMarketplaceCustomerDetails
    intent: Get AWS Marketplace customer details
    question: How do I look up the customer details behind an AWS Marketplace registration token?
  - id: linkAmazonMarketplace
    intent: Link an organization to AWS Marketplace
    question: How do I connect my organization to the AWS Marketplace?
  - id: getMySubscription
    intent: Get the current organization subscription
    question: What subscription is my organization on right now?
  - id: initiateSubscriptionUpgrade
    intent: Start a subscription upgrade
    question: How do I begin upgrading my organization's subscription?
  - id: confirmSubscriptionUpgrade
    intent: Confirm a subscription upgrade
    question: How do I confirm the Stripe SetupIntent so the upgrade takes effect?
  - id: cancelStripeSubscription
    intent: Cancel the organization's Stripe subscription
    question: How do I cancel my organization's Stripe subscription?
  - id: getPortalUrl
    intent: Get the billing portal URL
    question: Where can I manage my subscription billing?
  phrasing_ops: 7
  slug: wherobots-subscriptions-api
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  description: The superuser API from Wherobots — 18 operation(s) for superuser.
  name: Wherobots Superuser API
  phrasing_intents:
  - id: getOrganizationSubscription
    intent: Get an organization's subscription
    question: What plan and subscription type is an organization on?
  - id: getOrganizationWorkloadCosts
    intent: Get workload costs for an organization
    question: How much are the workloads of an organization costing?
  - id: listAllQuotas
    intent: List every organization quota
    question: What quotas are defined across all organizations?
  - id: getOrganizationQuotas
    intent: Get an organization's quotas
    question: What quotas does a particular organization have?
  - id: updateOrganizationQuota
    intent: Change an organization's quota
    question: How do I raise an organization's quota limit?
  - id: refreshOrganizationQuotas
    intent: Refresh an organization's K8s quotas
    question: How do I sync an organization's quotas back into Kubernetes?
  - id: refreshOrganizationUsers
    intent: Refresh an organization's users
    question: How do I sync the users in an organization from the directory?
  - id: verifyOrganization
    intent: Verify an organization
    question: How do I mark an organization as verified?
  phrasing_ops: 19
  slug: wherobots-superuser-api
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  description: The union-executions API from Wherobots — 1 operation(s) for union-executions.
  name: Wherobots Union Executions API
  phrasing_intents:
  - id: getUnionExecutionDetails
    intent: Get a Union execution's live inputs and outputs
    question: Can I see the live inputs and outputs of a Union execution?
  phrasing_ops: 1
  slug: wherobots-union-executions-api
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  description: The usage API from Wherobots — 5 operation(s) for usage.
  name: Wherobots Usage API
  phrasing_intents:
  - id: getWorkloadUsageChart
    intent: Get a workload usage chart
    question: How much compute did my workloads use over a time range?
  - id: getWorkloadUsageInfo
    intent: Summarize workload usage
    question: What is the total usage of my workloads?
  - id: getWorkloadUsage
    intent: List deprecated workload usage
    question: Is the older workload usage list still available?
  - id: getWorkloadHistory
    intent: Get unified workload history
    question: What happened to my workloads and workflows over time?
  - id: getWorkloadCosts
    intent: Break down workload costs
    question: How much did each of my workloads cost?
  phrasing_ops: 5
  slug: wherobots-usage-api
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  description: The user-management API from Wherobots — 2 operation(s) for user-management.
  name: Wherobots User Management API
  phrasing_intents:
  - id: getUserById
    intent: Get a user by ID
    question: How do I look up a user's profile when I have their user ID?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove a user from the platform?
  - id: getUserByEmail
    intent: Find users by email
    question: How do I find users whose email contains a given string?
  phrasing_ops: 3
  slug: wherobots-user-management-api
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  description: The users API from Wherobots — 4 operation(s) for users.
  name: Wherobots Users API
  phrasing_intents:
  - id: getMe
    intent: Get my user profile
    question: What are my own user details in Wherobots?
  - id: updateRole
    intent: Change my own role
    question: How do I change my own role in Wherobots?
  - id: verifyPathAccess
    intent: Check access to an app path
    question: Do I have access to a particular app path?
  - id: getOrganizationInvitations
    intent: List pending organization invitations
    question: Which organization invitations are waiting for me?
  phrasing_ops: 4
  slug: wherobots-users-api
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  description: The webhook API from Wherobots — 3 operation(s) for webhook.
  name: Wherobots Webhook API
  phrasing_intents:
  - id: orb_webhook_webhook_orb_post
    intent: Receive webhook events from Orb
    question: How do I receive webhook events from Orb?
  - id: stripe_webhook_webhook_stripe_subscriptions_post
    intent: Receive Stripe subscription webhook events
    question: How do I receive Stripe subscription events like payment succeeded?
  - id: workos_user_registration_action_webhook_workos_actions_user_registration_post
    intent: Handle a WorkOS user registration action
    question: How do I approve or deny a user registration from WorkOS AuthKit?
  phrasing_ops: 3
  slug: wherobots-webhook-api
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  description: The workos API from Wherobots — 1 operation(s) for workos.
  name: Wherobots Workos API
  phrasing_intents:
  - id: workos_user_registration_action_webhook_workos_actions_user_registration_post
    intent: Handle a WorkOS sign-up action
    question: How does WorkOS decide whether to allow a new user to sign up?
  phrasing_ops: 1
  slug: wherobots-workos-api
- baseURL: https://api.cloud.wherobots.com
  baseurl_source: declared
  description: The API Key API from Wherobots — 2 operation(s) for api key.
  name: Wherobots API Key API
  phrasing_intents:
  - id: getApiKeys
    intent: List API keys
    question: Which API keys have I created?
  - id: createApiKey
    intent: Create an API key
    question: How do I generate a new API key?
  - id: updateApiKey
    intent: Change an API key's expiry
    question: Can I extend the expiry of an existing API key?
  - id: revokeApiKey
    intent: Revoke an API key
    question: How do I permanently disable an API key?
  phrasing_ops: 4
  slug: wherobots-api-key-api
artifact_total: 81
collections:
- collection_type: open
  name: Wherobots Cloud apikey API
  slug: open-wherobots-apikey-api
- collection_type: open
  name: Wherobots Cloud apikey audit-log API
  slug: open-wherobots-audit-log-api
- collection_type: open
  name: Wherobots Cloud apikey catalogs API
  slug: open-wherobots-catalogs-api
- collection_type: open
  name: Wherobots Cloud apikey cloud-connections API
  slug: open-wherobots-cloud-connections-api
- collection_type: open
  name: Wherobots Cloud apikey coupon API
  slug: open-wherobots-coupon-api
- collection_type: open
  name: Wherobots Cloud apikey environment-override--preset API
  slug: open-wherobots-environment-override-preset-api
- collection_type: open
  name: Wherobots Cloud apikey environment-preset API
  slug: open-wherobots-environment-preset-api
- collection_type: open
  name: Wherobots Cloud apikey files API
  slug: open-wherobots-files-api
- collection_type: open
  name: Wherobots Cloud apikey Flags API
  slug: open-wherobots-flags-api
- collection_type: open
  name: Wherobots Cloud apikey foreign-catalog API
  slug: open-wherobots-foreign-catalog-api
- collection_type: open
  name: Wherobots Cloud apikey Health API
  slug: open-wherobots-health-api
- collection_type: open
  name: Wherobots Cloud apikey Is Super User API
  slug: open-wherobots-is-super-user-api
- collection_type: open
  name: Wherobots Cloud apikey jupyter_lab API
  slug: open-wherobots-jupyter-lab-api
- collection_type: open
  name: Wherobots Cloud apikey management API
  slug: open-wherobots-management-api
- collection_type: open
  name: Wherobots Cloud apikey me API
  slug: open-wherobots-me-api
- collection_type: open
  name: Wherobots Cloud apikey orb API
  slug: open-wherobots-orb-api
- collection_type: open
  name: Wherobots Cloud apikey organization API
  slug: open-wherobots-organization-api
- collection_type: open
  name: Wherobots Cloud apikey quota API
  slug: open-wherobots-quota-api
- collection_type: open
  name: Wherobots Cloud apikey rasterflow API
  slug: open-wherobots-rasterflow-api
- collection_type: open
  name: Wherobots Cloud apikey runs API
  slug: open-wherobots-runs-api
- collection_type: open
  name: Wherobots Cloud apikey service API
  slug: open-wherobots-service-api
- collection_type: open
  name: Wherobots Cloud apikey service_token_endpoint API
  slug: open-wherobots-service-token-endpoint-api
- collection_type: open
  name: Wherobots Cloud apikey solution_notebooks API
  slug: open-wherobots-solution-notebooks-api
- collection_type: open
  name: Wherobots Cloud apikey sql API
  slug: open-wherobots-sql-api
- collection_type: open
  name: Wherobots Cloud apikey storage API
  slug: open-wherobots-storage-api
- collection_type: open
  name: Wherobots Cloud apikey stripe API
  slug: open-wherobots-stripe-api
- collection_type: open
  name: Wherobots Cloud apikey subscriptions API
  slug: open-wherobots-subscriptions-api
- collection_type: open
  name: Wherobots Cloud apikey superuser API
  slug: open-wherobots-superuser-api
- collection_type: open
  name: Wherobots Cloud apikey union-executions API
  slug: open-wherobots-union-executions-api
- collection_type: open
  name: Wherobots Cloud apikey usage API
  slug: open-wherobots-usage-api
- collection_type: open
  name: Wherobots Cloud apikey user-management API
  slug: open-wherobots-user-management-api
- collection_type: open
  name: Wherobots Cloud apikey users API
  slug: open-wherobots-users-api
- collection_type: open
  name: Wherobots Cloud apikey webhook API
  slug: open-wherobots-webhook-api
- collection_type: open
  name: Wherobots Cloud apikey workos API
  slug: open-wherobots-workos-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://wherobots.com/feed/
- group: commercial
  href: https://artifacts.apis.io/wherobots/plans/wherobots-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wherobots-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/wherobots/capabilities/wherobots-capability-edges.yml
  title: Wherobots Business Capability Map
  type: CapabilityMap
  url: capabilities/wherobots-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.wherobots.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wherobots.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.wherobots.com/api-playground/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.wherobots.com/get-started/wherobots-cloud/start-notebook/
- group: operate
  title: ''
  type: Support
  url: https://docs.wherobots.com/support/
- group: company
  title: ''
  type: Blog
  url: https://wherobots.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wherobots
- group: commercial
  title: ''
  type: Pricing
  url: https://wherobots.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://wherobots.com/free-trial/
- group: start
  title: ''
  type: Login
  url: https://cloud.wherobots.com/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wherobots.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wherobots.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wherobots.com
- group: auth
  href: https://artifacts.apis.io/wherobots/authentication/wherobots-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wherobots-authentication.yml
- group: build
  href: https://artifacts.apis.io/wherobots/packages/wherobots-packages.yml
  title: ''
  type: Packages
  url: packages/wherobots-packages.yml
- group: build
  href: https://artifacts.apis.io/wherobots/packages/wherobots-packages.yml
  title: ''
  type: SDKs
  url: packages/wherobots-packages.yml
- group: build
  href: https://artifacts.apis.io/wherobots/cli/wherobots-cli.yml
  title: ''
  type: CLI
  url: cli/wherobots-cli.yml
- group: agent
  href: https://artifacts.apis.io/wherobots/mcp/wherobots-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wherobots-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wherobots/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/wherobots/llms/wherobots-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wherobots-llms.txt
- group: design
  href: https://artifacts.apis.io/wherobots/conventions/wherobots-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wherobots-conventions.yml
- group: design
  href: https://artifacts.apis.io/wherobots/errors/wherobots-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wherobots-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wherobots/lifecycle/wherobots-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wherobots-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.wherobots.com/auto-retirement-community/
- group: operate
  href: https://artifacts.apis.io/wherobots/changelog/wherobots-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wherobots-changelog.yml
- group: design
  href: https://artifacts.apis.io/wherobots/data-model/wherobots-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wherobots-data-model.yml
- group: other
  href: https://artifacts.apis.io/wherobots/overlays/wherobots-cloud-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wherobots-cloud-overlay.yaml
- group: design
  href: https://artifacts.apis.io/wherobots/conformance/wherobots-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wherobots-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://wherobots.com/security/
- group: agent
  href: https://artifacts.apis.io/wherobots/agentic-access/wherobots-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wherobots-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wherobots/security/wherobots-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/wherobots-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/wherobots/security/wherobots-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wherobots-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://wherobots.com/security/
- group: auth
  href: https://artifacts.apis.io/wherobots/security/wherobots-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wherobots-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wherobots.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.wherobots.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/wherobots/terms/wherobots-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wherobots-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wherobots/privacy/wherobots-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wherobots-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wherobots/compliance/wherobots-compliance.yml
  title: ''
  type: Attestations
  url: compliance/wherobots-compliance.yml
- group: other
  href: https://artifacts.apis.io/wherobots/eligibility/wherobots-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wherobots-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/wherobots/data-license/wherobots-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wherobots-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/wherobots/agent-skills
created: '2026-07-17'
description: Wherobots is a managed cloud platform for geospatial analytics and spatial AI at planetary scale, built by the creators of Apache Sedona. WherobotsDB is a distributed Spatial SQL engine with 300+ spatial functions, raster and vector processing (RasterFlow), Havasu (Apache Iceberg-compatible) tables, and data federation across AWS Glue, Databricks Unity Catalog and S3. Developers reach it through the Wherobots Cloud API and a Spatial SQL API, with Python (DB-API), JDBC and TypeScript SDKs, a CLI, an Apache Airflow provider, a hosted MCP server, and agent skills for AI-assisted geospatial development.
finops:
- has_sources: true
  method: derived
  name: Wherobots Finops
  primary_unit: rasterflow su
  service_category: ''
  slug: wherobots-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wherobots.png
layout: provider
mcp_servers:
- description: Hosted Wherobots Cloud MCP Server for geospatial data exploration and Spatial SQL query generation. Enables intelligent catalog exploration, natural-language query generation, and query execution from
  name: Wherobots MCP Server
  slug: wherobots
modified: '2026-10-06'
name: Wherobots
nav: Providers
network: true
overview: 'Wherobots publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Audit Log API, Catalogs API, Cloud Connections API, and 31 more. Tagged areas include Company, Geospatial, Spatial Analytics, Apache Sedona, and Spatial SQL.


  The Wherobots catalog on APIs.io includes 1 Spectral governance ruleset.


  Wherobots'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 38 more developer resources.'
plans:
- name: Wherobots Plans Pricing
  plan_count: 11
  slug: wherobots-plans-pricing
- name: Wherobots Price Estimates
  plan_count: 0
  slug: wherobots-price-estimates
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Wherobots API Rules
  rule_count: 56
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 17
  slug: wherobots-rules
score:
  band: strong
  composite: 65.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 15.1
      score: 32.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 61.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.52
  coverage:
    artifact_dirs: 40
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 84.0
    contract_governance: 31.8
    contract_quality: 54.4
    developer_ergonomics: 73.8
    discoverability: 71.7
    operational_transparency: 40.5
  previous_composite: 65.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 34
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/wherobots/wherobots-2026-08-17T082916.png
security:
- kind: authentication
  name: Wherobots Authentication
  slug: wherobots-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Wherobots Domain Security
  slug: wherobots-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wherobots Vulnerability Disclosure
  slug: wherobots-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Wherobots Trust Center
  slug: wherobots-trust-center
  summary_line: SOC 2, GDPR
skill_count: 3
skills:
- name: Explore the spatial data catalog
  slug: wherobots-explore-catalog
  url: https://artifacts.apis.io/wherobots/skills/wherobots-explore-catalog.md
- name: Run a Spatial SQL query
  slug: wherobots-run-spatial-sql
  url: https://artifacts.apis.io/wherobots/skills/wherobots-run-spatial-sql.md
- name: Submit and monitor a job run
  slug: wherobots-submit-job-run
  url: https://artifacts.apis.io/wherobots/skills/wherobots-submit-job-run.md
slug: wherobots
tags:
- Company
- Geospatial
- Spatial Analytics
- Apache Sedona
- Spatial SQL
- Geospatial AI
- Cloud Data Platform
- Raster
- GIS
- Artificial Intelligence
- Data Engine
- Cloud
website: https://wherobots.com
---
