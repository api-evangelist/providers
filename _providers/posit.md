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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: signal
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
    operation_distinctiveness: distinct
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
  score: 32.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 65
  human_in_the_loop: 1
  name: Posit Agentic Access
  operation_count: 154
  slug: posit-agentic-access
  summary_line: 154 operations · 65 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://connect.example.com/__api__
  baseurl_source: declared
  description: The API Keys API from Posit — 2 operation(s) for api keys.
  name: Posit API Keys API
  phrasing_intents:
  - id: listKeys
    intent: List my API keys
    question: Which API keys have I provisioned?
  - id: createKey
    intent: Create an API key
    question: How do I generate a new API key for my account?
  - id: deleteKey
    intent: Delete an API key
    question: How do I revoke an API key I no longer use?
  - id: getKey
    intent: Get an API key
    question: What role and expiry does a specific API key have?
  phrasing_ops: 4
  slug: posit-api-keys-api
- baseURL: https://connect.example.com/__api__
  baseurl_source: declared
  description: The Audit Logs API from Posit — 3 operation(s) for audit logs.
  name: Posit Audit Logs API
  phrasing_intents:
  - id: getAuditActions
    intent: List audit actions available for filtering
    question: Which audit actions can I use to filter audit logs?
  - id: getAuditLogs
    intent: List audit log entries
    question: Can I page through the audit log entries?
  - id: searchAuditLogs
    intent: Search audit logs with a query
    question: Can I search audit logs by user or action?
  phrasing_ops: 3
  slug: posit-audit-logs-api
- baseURL: https://connect.example.com/__api__
  baseurl_source: declared
  description: The Bookmarks API from Posit — 1 operation(s) for bookmarks.
  name: Posit Bookmarks API
  phrasing_intents:
  - id: deleteBookmark
    intent: Remove a bookmark
    question: How do I unbookmark a dashboard I saved?
  - id: getBookmark
    intent: Check whether I bookmarked an item
    question: Have I bookmarked a particular dashboard or document?
  - id: createBookmark
    intent: Bookmark a content item
    question: How do I save a dashboard for quick access later?
  phrasing_ops: 3
  slug: posit-bookmarks-api
- baseURL: https://connect.example.com/__api__
  baseurl_source: declared
  description: The Bootstrap API from Posit — 2 operation(s) for bootstrap.
  name: Posit Bootstrap API
  phrasing_intents:
  - id: bootstrap
    intent: Create the first admin and API key
    question: How do I provision the initial administrator user and API key on a fresh Connect install?
  - id: bootstrapExperimental
    intent: Create the first admin and API key (deprecated)
    question: Is the experimental bootstrap endpoint still supported for creating the first admin user?
  phrasing_ops: 2
  slug: posit-bootstrap-api
- baseURL: https://connect.example.com/__api__
  baseurl_source: declared
  description: The Bundles API from Posit — 5 operation(s) for bundles.
  name: Posit Bundles API
  phrasing_intents:
  - id: getBundles
    intent: List deployment bundles for content
    question: Which deployment bundles exist for a piece of content?
  - id: uploadContentBundle
    intent: Create a bundle from an uploaded archive
    question: How do I create a deployment bundle by uploading a compressed archive?
  - id: deleteBundle
    intent: Delete a deployment bundle
    question: How do I delete an old deployment bundle?
  - id: getBundle
    intent: Get details of a deployment bundle
    question: What environment and status does a specific bundle have?
  - id: downloadBundle
    intent: Download a deployment bundle archive
    question: How do I download the code and data from a bundle as a .tar.gz archive?
  - id: listBundleFiles
    intent: List files inside a deployment bundle
    question: Which files are inside a deployment bundle?
  - id: getBundleFileContent
    intent: Read the contents of a file in a bundle
    question: How do I read the source code of a single file inside a bundle?
  phrasing_ops: 7
  slug: posit-bundles-api
- baseURL: https://connect.example.com/__api__
  baseurl_source: declared
  description: The Content API from Posit — 14 operation(s) for content.
  name: Posit Content API
  phrasing_intents:
  - id: getContents
    intent: List content items
    question: Which content items can I see on Connect?
  - id: createContent
    intent: Create a content item
    question: How do I create a new content item on Connect?
  - id: deleteContent
    intent: Delete a content item
    question: How do I delete a content item?
  - id: getContent
    intent: Get a content item's details
    question: What are the details of one content item?
  - id: updateContent
    intent: Update a content item
    question: How do I change the access type of an existing content item?
  - id: testPublicAccess
    intent: Test public access to content
    question: Is my content reachable from the public internet?
  - id: buildContentBundle
    intent: Build a content deployment bundle
    question: How do I rebuild a content item's environment after a server change?
  - id: deployContentBundle
    intent: Deploy a content deployment bundle
    question: How do I make a built bundle live for serving?
  phrasing_ops: 24
  slug: posit-content-api
- baseURL: https://connect.example.com/__api__
  baseurl_source: declared
  description: The Content Permissions API from Posit — 2 operation(s) for content permissions.
  name: Posit Content Permissions API
  phrasing_intents:
  - id: listContentPermissions
    intent: List who has access to a content item
    question: Who has been given access to a particular app or document?
  - id: addContentPermission
    intent: Share a content item with a user or group
    question: How do I share a document with a specific user or group?
  - id: deleteContentPermission
    intent: Revoke a permission on content
    question: How do I remove a specific person's permission to view a document?
  - id: getContentPermission
    intent: Get one permission entry on a content item
    question: What role does a specific user or group have on a content item?
  - id: updateContentPermission
    intent: Change a user's role on a content item
    question: How do I change someone's access role on a document?
  phrasing_ops: 5
  slug: posit-content-permissions-api
- baseURL: https://connect.example.com/__api__
  baseurl_source: declared
  description: The Custom Documentation API from Posit — 1 operation(s) for custom documentation.
  name: Posit Custom Documentation API
  phrasing_intents:
  - id: deleteCustomDocumentation
    intent: Delete the server's custom documentation
    question: How do I remove the custom documentation from my server?
  - id: getCustomDocumentation
    intent: Get the server's custom documentation
    question: What custom documentation is configured on my Connect server?
  - id: setCustomDocumentation
    intent: Set the server's custom documentation
    question: How do I set custom documentation on my Connect server?
  phrasing_ops: 3
  slug: posit-custom-documentation-api
- baseURL: https://connect.example.com/__api__
  baseurl_source: declared
  description: The Environment Permissions API from Posit — 2 operation(s) for environment permissions.
  name: Posit Environment Permissions API
  phrasing_intents:
  - id: listEnvironmentPermissions
    intent: List who has access to an environment
    question: Who has access to a particular execution environment?
  - id: addEnvironmentPermission
    intent: Grant a user or group access to an environment
    question: How do I give a user access to an execution environment?
  - id: deleteEnvironmentPermission
    intent: Revoke a user's or group's access to an environment
    question: How do I remove a user's access to an execution environment?
  - id: getEnvironmentPermission
    intent: Get one environment permission entry
    question: What does a specific permission entry on an environment grant?
  phrasing_ops: 4
  slug: posit-environment-permissions-api
- baseURL: https://connect.example.com/__api__
  baseurl_source: declared
  description: The Environments API from Posit — 2 operation(s) for environments.
  name: Posit Environments API
  phrasing_intents:
  - id: listEnvironments
    intent: List execution environments
    question: Which execution environments are available on my Connect server?
  - id: createEnvironment
    intent: Create an execution environment
    question: How do I create a new execution environment for my apps?
  - id: deleteEnvironment
    intent: Delete an execution environment
    question: How do I delete an execution environment?
  - id: getEnvironment
    intent: Get an execution environment's details
    question: What R version and Python installation does a given environment use?
  - id: updateEnvironment
    intent: Update an execution environment
    question: Can I change the R version on an existing environment?
  phrasing_ops: 5
  slug: posit-environments-api
- baseURL: https://connect.example.com/__api__
  baseurl_source: declared
  description: The Examples API from Posit — 3 operation(s) for examples.
  name: Posit Examples API
  phrasing_intents:
  - id: getExamples
    intent: List deprecated examples
    question: How do I list the examples through the deprecated examples endpoint?
  - id: getExampleThumbnail
    intent: Download a deprecated example thumbnail
    question: How do I download the thumbnail image for an example with the deprecated endpoint?
  - id: getExampleZip
    intent: Download a deprecated example as ZIP
    question: How do I download an example as a ZIP archive with the deprecated endpoint?
  phrasing_ops: 3
  slug: posit-examples-api
- baseURL: https://connect.example.com/__api__
  baseurl_source: declared
  description: The Feature Usage API from Posit — 1 operation(s) for feature usage.
  name: Posit Feature Usage API
  phrasing_intents:
  - id: listFeatureUsage
    intent: List feature usage across Connect
    question: Which features are being tracked on my Connect server?
  phrasing_ops: 1
  slug: posit-feature-usage-api
- baseURL: https://connect.example.com/__api__
  baseurl_source: declared
  description: The Groups API from Posit — 6 operation(s) for groups.
  name: Posit Groups API
  phrasing_intents:
  - id: getGroupOwnershipExperimental
    intent: List content a group can access
    question: Which content items does a given group have access to?
  - id: getGroups
    intent: List or search Connect groups
    question: Which local groups exist in my Connect instance?
  - id: createGroup
    intent: Create a local group
    question: How do I create a new group for password, PAM, SAML or OAuth2 users?
  - id: createRemoteGroup
    intent: Create a group from an LDAP group
    question: How do I create a Connect group from an existing LDAP group?
  - id: searchRemoteGroups
    intent: Search remote groups (LDAP)
    question: How do I find LDAP groups to create on Connect?
  - id: getGroupMembers
    intent: List a group's members
    question: Who are the members of a particular group?
  - id: addGroupMember
    intent: Add a user to a group
    question: How do I add a user to an existing group?
  - id: removeGroupMember
    intent: Remove a user from a group
    question: How do I remove a user from a group?
  phrasing_ops: 12
  slug: posit-groups-api
- baseURL: https://connect.example.com/__api__
  baseurl_source: declared
  description: The Instrumentation API from Posit — 3 operation(s) for instrumentation.
  name: Posit Instrumentation API
  phrasing_intents:
  - id: getContentHits
    intent: Get all content usage hits
    question: How many times has any content on Connect been visited?
  - id: getContentVisits
    intent: Get visits to content (non-Shiny)
    question: How many times has a user visited a document or report on Connect?
  - id: getShinyAppUsage
    intent: Get Shiny app usage
    question: How many times have users visited a Shiny app?
  phrasing_ops: 3
  slug: posit-instrumentation-api
- baseURL: https://connect.example.com/__api__
  baseurl_source: declared
  description: The Jobs API from Posit — 8 operation(s) for jobs.
  name: Posit Jobs API
  phrasing_intents:
  - id: getJobs
    intent: List jobs for content
    question: What jobs have run on a piece of content?
  - id: killJob
    intent: Request to kill a job
    question: Can I stop a running job on content?
  - id: getJob
    intent: Get one job for content
    question: How do I look up a single job on content by its key?
  - id: jobDownloadLog
    intent: Download a job log file
    question: How do I download the raw log file for a job?
  - id: jobError
    intent: Get a job's primary error
    question: What error did a job fail with?
  - id: jobLogs
    intent: Get a job's log output
    question: How do I read the log output of a job?
  - id: getJobMetrics
    intent: Get CPU, memory and connection metrics for a job
    question: What CPU and memory did a job use?
  - id: jobTailLog
    intent: Tail a job's log output
    question: How do I stream a job's log output in real time?
  phrasing_ops: 9
  slug: posit-jobs-api
- baseURL: https://connect.example.com/__api__
  baseurl_source: declared
  description: The Metrics API from Posit — 1 operation(s) for metrics.
  name: Posit Metrics API
  phrasing_intents:
  - id: getActiveUserCounts
    intent: Get active user counts by role
    question: How many licensed users were active in Connect over the last 30 days?
  phrasing_ops: 1
  slug: posit-metrics-api
- baseURL: https://connect.example.com/__api__
  baseurl_source: declared
  description: The OAuth Clients API from Posit — 2 operation(s) for oauth clients.
  name: Posit OAuth Clients API
  phrasing_intents:
  - id: listOAuthClients
    intent: List registered OAuth clients
    question: Which OAuth clients are registered on Connect?
  - id: deleteOAuthClient
    intent: Delete an OAuth client
    question: How do I remove an OAuth client?
  - id: getOAuthClient
    intent: Get an OAuth client
    question: What are the details of one OAuth client?
  phrasing_ops: 3
  slug: posit-oauth-clients-api
- baseURL: https://connect.example.com/__api__
  baseurl_source: declared
  description: The OAuth Integration Templates API from Posit — 2 operation(s) for oauth integration templates.
  name: Posit OAuth Integration Templates API
  phrasing_intents:
  - id: listOAuthTemplates
    intent: List OAuth templates
    question: Which OAuth templates are available for Connect?
  - id: getOAuthTemplate
    intent: Get an OAuth template
    question: What does a specific OAuth template contain?
  phrasing_ops: 2
  slug: posit-oauth-integration-templates-api
- baseURL: https://connect.example.com/__api__
  baseurl_source: declared
  description: The OAuth Integrations API from Posit — 5 operation(s) for oauth integrations.
  name: Posit OAuth Integrations API
  phrasing_intents:
  - id: listOAuthIntegrations
    intent: List OAuth integrations
    question: Which OAuth integrations are available to my Connect server?
  - id: createOAuthIntegration
    intent: Create an OAuth integration
    question: How do I set up a new OAuth integration for Connect?
  - id: exchangeCredentials
    intent: Exchange Connect credentials for OAuth credentials
    question: How do I get OAuth credentials for a viewer from their Connect credentials?
  - id: deleteOAuthIntegration
    intent: Delete an OAuth integration
    question: How do I remove an OAuth integration?
  - id: getOAuthIntegration
    intent: Get an OAuth integration
    question: What are the details of a specific OAuth integration?
  - id: updateOAuthIntegration
    intent: Update an OAuth integration
    question: How do I change the config of an existing OAuth integration?
  - id: listOAuthIntegrationAssociations
    intent: List associations of an OAuth integration
    question: Which content items are associated with an OAuth integration?
  - id: verifyServiceAccountIntegration
    intent: Verify a service account OAuth integration
    question: How do I check that a service account OAuth integration is configured correctly?
  phrasing_ops: 8
  slug: posit-oauth-integrations-api
- baseURL: https://connect.example.com/__api__
  baseurl_source: declared
  description: The OAuth Sessions API from Posit — 2 operation(s) for oauth sessions.
  name: Posit OAuth Sessions API
  phrasing_intents:
  - id: listOAuthSessions
    intent: List my OAuth sessions
    question: Which OAuth sessions have I signed in to on Connect?
  - id: deleteOAuthSession
    intent: End an OAuth session
    question: How do I sign out of Connect from a remote session?
  - id: getOAuthSession
    intent: Get an OAuth session
    question: How do I see the details of one OAuth session?
  phrasing_ops: 3
  slug: posit-oauth-sessions-api
- baseURL: https://connect.example.com/__api__
  baseurl_source: declared
  description: The Packages API from Posit — 1 operation(s) for packages.
  name: Posit Packages API
  phrasing_intents:
  - id: getPackages
    intent: List package dependencies across content
    question: Which R and Python packages are installed across all content items?
  phrasing_ops: 1
  slug: posit-packages-api
- baseURL: https://connect.example.com/__api__
  baseurl_source: declared
  description: The Queue API from Posit — 2 operation(s) for queue.
  name: Posit Queue API
  phrasing_intents:
  - id: getQueue
    intent: List items in the job queue
    question: Which jobs are waiting in the Connect job queue?
  - id: deleteQueueItem
    intent: Delete an item from the job queue
    question: How do I remove a job from the queue?
  phrasing_ops: 2
  slug: posit-queue-api
- baseURL: https://connect.example.com/__api__
  baseurl_source: declared
  description: The Schedules API from Posit — 1 operation(s) for schedules.
  name: Posit Schedules API
  phrasing_intents:
  - id: getScheduleHistory
    intent: Get the schedule change history for content
    question: Who changed the schedule of a document and when?
  phrasing_ops: 1
  slug: posit-schedules-api
- baseURL: https://connect.example.com/__api__
  baseurl_source: declared
  description: The Server Information API from Posit — 7 operation(s) for server information.
  name: Posit Server Information API
  phrasing_intents:
  - id: getNodeJsInformation
    intent: List Node.js versions available for content
    question: Which Node.js versions can I run R Markdown documents on?
  - id: getPublicSettings
    intent: Get public server settings for the dashboard
    question: What authentication providers and self-registration settings does the server use?
  - id: getPythonInformation
    intent: List Python versions available for content
    question: Which Python versions can I run R Markdown documents on?
  - id: getQuartoInformation
    intent: List Quarto versions available for content
    question: Which Quarto versions can I run R Markdown documents on?
  - id: getRInformation
    intent: List the R versions Connect can run
    question: Which versions of R are available for running content on Connect?
  - id: getTensorFlowInformation
    intent: List the TensorFlow versions Connect can run
    question: Which versions of TensorFlow are available for executing content on Connect?
  - id: getTimeZones
    intent: List time zones the server knows
    question: What time zones and offsets does the server recognize?
  phrasing_ops: 7
  slug: posit-server-information-api
- baseURL: https://connect.example.com/__api__
  baseurl_source: declared
  description: The Service Tokens API from Posit — 3 operation(s) for service tokens.
  name: Posit Service Tokens API
  phrasing_intents:
  - id: listServiceTokens
    intent: List service tokens
    question: Which service tokens exist on my Connect server?
  - id: createServiceToken
    intent: Create a service token
    question: How do I create a service token for a script to authenticate?
  - id: listServiceTokenScopes
    intent: List scopes available to service tokens
    question: What scopes can I assign to a service token?
  - id: deleteServiceToken
    intent: Delete a service token
    question: How do I revoke a service token so it stops working?
  phrasing_ops: 4
  slug: posit-service-tokens-api
- baseURL: https://connect.example.com/__api__
  baseurl_source: declared
  description: The Storage API from Posit — 2 operation(s) for storage.
  name: Posit Storage API
  phrasing_intents:
  - id: getContentStorageList
    intent: List content storage usage
    question: Which content items use the most storage on my Connect server?
  - id: getContentStorageDetail
    intent: Get storage details for a content item
    question: How much storage does each bundle of a content item use?
  phrasing_ops: 2
  slug: posit-storage-api
- baseURL: https://connect.example.com/__api__
  baseurl_source: declared
  description: The System API from Posit — 1 operation(s) for system.
  name: Posit System API
  phrasing_intents:
  - id: getServerStorage
    intent: Get server storage metrics
    question: How much total bundle storage is used on my Connect server?
  phrasing_ops: 1
  slug: posit-system-api
- baseURL: https://connect.example.com/__api__
  baseurl_source: declared
  description: The System Checks API from Posit — 3 operation(s) for system checks.
  name: Posit System Checks API
  phrasing_intents:
  - id: listSystemCheckRuns
    intent: List system check runs
    question: Which system checks have been run on my Connect server?
  - id: runSystemChecks
    intent: Start a system check run
    question: How do I kick off a system health check on Connect?
  - id: deleteSystemCheckRun
    intent: Delete a system check run
    question: How do I delete a system check run and its results?
  - id: getSystemCheckRun
    intent: Check a system check run
    question: Has my system check run finished?
  - id: getSystemCheckRunResults
    intent: Get a system check run's results
    question: Where do I see the results of a system check run?
  phrasing_ops: 5
  slug: posit-system-checks-api
- baseURL: https://connect.example.com/__api__
  baseurl_source: declared
  description: The System Information API from Posit — 3 operation(s) for system information.
  name: Posit System Information API
  phrasing_intents:
  - id: deleteRuntimeCache
    intent: Delete a runtime package cache
    question: How do I clear an old R or Python package cache?
  - id: listRuntimeCaches
    intent: List content runtime caches
    question: Which packrat and Python environment caches exist on Connect?
  - id: listHosts
    intent: List Connect hosts
    question: Which Connect hosts are still active?
  - id: listServiceAccounts
    intent: List off-host service accounts
    question: Which Kubernetes service accounts does off-host execution use?
  phrasing_ops: 4
  slug: posit-system-information-api
- baseURL: https://connect.example.com/__api__
  baseurl_source: declared
  description: The Tags API from Posit — 5 operation(s) for tags.
  name: Posit Tags API
  phrasing_intents:
  - id: listContentTags
    intent: List tags on a content item
    question: Which tags are attached to a particular content item?
  - id: addTag
    intent: Add a tag to content
    question: How do I tag a content item with a category?
  - id: removeTag
    intent: Remove a tag from content
    question: How do I untag a content item?
  - id: listTags
    intent: List all tags
    question: What tags exist in the tag tree?
  - id: createTag
    intent: Create a tag
    question: How do I add a new category to the tag tree?
  - id: deleteTag
    intent: Delete a tag and its children
    question: How do I remove a tag and everything under it?
  - id: getTag
    intent: Get a tag by ID or path
    question: How do I look up a tag by its path of names?
  - id: updateTag
    intent: Rename or re-parent a tag
    question: Can I rename an existing tag?
  phrasing_ops: 9
  slug: posit-tags-api
- baseURL: https://connect.example.com/__api__
  baseurl_source: declared
  description: The Tasks API from Posit — 1 operation(s) for tasks.
  name: Posit Tasks API
  phrasing_intents:
  - id: getTask
    intent: Get a task's state and output
    question: Has my long-running task finished yet?
  phrasing_ops: 1
  slug: posit-tasks-api
- baseURL: https://connect.example.com/__api__
  baseurl_source: declared
  description: The Users API from Posit — 5 operation(s) for users.
  name: Posit Users API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get the user making the request
    question: Who am I logged in as on Connect?
  - id: getUsers
    intent: List or search local users
    question: How do I find a local user by name or email?
  - id: createPushUser
    intent: Create a user with supplied details
    question: How do I create a new user with a username and password?
  - id: createPullUser
    intent: Pull a user from LDAP or Google OAuth2
    question: How do I add a user from my LDAP directory to Connect?
  - id: searchRemoteUsers
    intent: Search remote users (LDAP or Google OAuth2)
    question: How do I find a user in my LDAP directory before creating them?
  - id: getUser
    intent: Get a user's details
    question: What are the details of a specific user?
  - id: updateUser
    intent: Update a user's details
    question: How do I change a user's email address?
  - id: lockUser
    intent: Lock or unlock a user account
    question: How do I lock a user out of Connect?
  phrasing_ops: 8
  slug: posit-users-api
- baseURL: https://connect.example.com/__api__
  baseurl_source: declared
  description: The Vanity URLs API from Posit — 2 operation(s) for vanity urls.
  name: Posit Vanity URLs API
  phrasing_intents:
  - id: deleteVanity
    intent: Remove a content item's vanity URL
    question: How do I remove the vanity URL from an app?
  - id: getVanity
    intent: Get a content item's vanity URL
    question: What vanity URL is set for a Connect app?
  - id: setVanity
    intent: Set a vanity URL for content
    question: How do I give a Connect app its own short URL?
  - id: listVanities
    intent: List all vanity URLs
    question: Which vanity URLs are defined across all apps?
  phrasing_ops: 4
  slug: posit-vanity-urls-api
artifact_total: 135
collections:
- collection_type: open
  name: Posit Connect API Reference API Keys API
  slug: open-posit-api-keys-api
- collection_type: open
  name: Posit Connect API Reference API Keys Audit Logs API
  slug: open-posit-audit-logs-api
- collection_type: open
  name: Posit Connect API Reference API Keys Bookmarks API
  slug: open-posit-bookmarks-api
- collection_type: open
  name: Posit Connect API Reference API Keys Bootstrap API
  slug: open-posit-bootstrap-api
- collection_type: open
  name: Posit Connect API Reference API Keys Bundles API
  slug: open-posit-bundles-api
- collection_type: open
  name: Posit Connect API Reference API Keys Content API
  slug: open-posit-content-api
- collection_type: open
  name: Posit Connect API Reference API Keys Content Permissions API
  slug: open-posit-content-permissions-api
- collection_type: open
  name: Posit Connect API Reference API Keys Custom Documentation API
  slug: open-posit-custom-documentation-api
- collection_type: open
  name: Posit Connect API Reference API Keys Environment Permissions API
  slug: open-posit-environment-permissions-api
- collection_type: open
  name: Posit Connect API Reference API Keys Environments API
  slug: open-posit-environments-api
- collection_type: open
  name: Posit Connect API Reference API Keys Examples API
  slug: open-posit-examples-api
- collection_type: open
  name: Posit Connect API Reference API Keys Feature Usage API
  slug: open-posit-feature-usage-api
- collection_type: open
  name: Posit Connect API Reference API Keys Groups API
  slug: open-posit-groups-api
- collection_type: open
  name: Posit Connect API Reference API Keys Instrumentation API
  slug: open-posit-instrumentation-api
- collection_type: open
  name: Posit Connect API Reference API Keys Jobs API
  slug: open-posit-jobs-api
- collection_type: open
  name: Posit Connect API Reference API Keys Metrics API
  slug: open-posit-metrics-api
- collection_type: open
  name: Posit Connect API Reference API Keys OAuth Clients API
  slug: open-posit-oauth-clients-api
- collection_type: open
  name: Posit Connect API Reference API Keys OAuth Integration Templates API
  slug: open-posit-oauth-integration-templates-api
- collection_type: open
  name: Posit Connect API Reference API Keys OAuth Integrations API
  slug: open-posit-oauth-integrations-api
- collection_type: open
  name: Posit Connect API Reference API Keys OAuth Sessions API
  slug: open-posit-oauth-sessions-api
- collection_type: open
  name: Posit Connect API Reference API Keys Packages API
  slug: open-posit-packages-api
- collection_type: open
  name: Posit Connect API Reference API Keys Queue API
  slug: open-posit-queue-api
- collection_type: open
  name: Posit Connect API Reference API Keys Schedules API
  slug: open-posit-schedules-api
- collection_type: open
  name: Posit Connect API Reference API Keys Server Information API
  slug: open-posit-server-information-api
- collection_type: open
  name: Posit Connect API Reference API Keys Service Tokens API
  slug: open-posit-service-tokens-api
- collection_type: open
  name: Posit Connect API Reference API Keys Storage API
  slug: open-posit-storage-api
- collection_type: open
  name: Posit Connect API Reference API Keys System API
  slug: open-posit-system-api
- collection_type: open
  name: Posit Connect API Reference API Keys System Checks API
  slug: open-posit-system-checks-api
- collection_type: open
  name: Posit Connect API Reference API Keys System Information API
  slug: open-posit-system-information-api
- collection_type: open
  name: Posit Connect API Reference API Keys Tags API
  slug: open-posit-tags-api
- collection_type: open
  name: Posit Connect API Reference API Keys Tasks API
  slug: open-posit-tasks-api
- collection_type: open
  name: Posit Connect API Reference API Keys Users API
  slug: open-posit-users-api
- collection_type: open
  name: Posit Connect API Reference API Keys Vanity URLs API
  slug: open-posit-vanity-urls-api
common:
- group: company
  title: ''
  type: Blog
  url: https://opensource.posit.co/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://opensource.posit.co/blog/index.xml
- group: design
  href: https://artifacts.apis.io/posit/rules/posit-rules.yml
  title: ''
  type: Spectral
  url: rules/posit-rules.yml
- group: design
  href: https://artifacts.apis.io/posit/json-ld/posit-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/posit-context.jsonld
- group: design
  href: https://artifacts.apis.io/posit/vocabulary/posit-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/posit-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/posit/hosts/posit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/posit-hosts.yml
- group: other
  href: https://artifacts.apis.io/posit/vendors/posit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/posit-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://posit.co/about/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://posit.co/products/enterprise/team
- group: commercial
  href: https://artifacts.apis.io/posit/plans/posit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/posit-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/posit/capabilities/posit-capability-edges.yml
  title: Posit Business Capability Map
  type: CapabilityMap
  url: capabilities/posit-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/posit/overlays/posit-connect-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/posit-connect-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/posit/security/posit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/posit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://posit.co
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.posit.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.posit.co/connect/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.posit.co/connect/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.posit.co/connect/user/
- group: company
  title: ''
  type: Blog
  url: https://posit.co/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/posit-dev
- group: commercial
  title: ''
  type: Pricing
  url: https://posit.co/pricing/
- group: operate
  title: ''
  type: Support
  url: https://support.posit.co/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.posit.co/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.posit.co/connect/news/
- group: build
  href: https://artifacts.apis.io/posit/packages/posit-packages.yml
  title: ''
  type: SDKs
  url: packages/posit-packages.yml
- group: build
  href: https://artifacts.apis.io/posit/cli/posit-cli.yml
  title: ''
  type: CLI
  url: cli/posit-cli.yml
- group: agent
  href: https://artifacts.apis.io/posit/agentic-access/posit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/posit-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/posit/authentication/posit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/posit-authentication.yml
- group: build
  href: https://artifacts.apis.io/posit/packages/posit-packages.yml
  title: ''
  type: Packages
  url: packages/posit-packages.yml
- group: design
  href: https://artifacts.apis.io/posit/conventions/posit-conventions.yml
  title: ''
  type: Conventions
  url: conventions/posit-conventions.yml
- group: design
  href: https://artifacts.apis.io/posit/errors/posit-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/posit-problem-types.yml
- group: design
  href: https://artifacts.apis.io/posit/lifecycle/posit-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/posit-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/posit/lifecycle/posit-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/posit-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/posit/conformance/posit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/posit-conformance.yml
- group: design
  href: https://artifacts.apis.io/posit/data-model/posit-data-model.yml
  title: ''
  type: DataModel
  url: data-model/posit-data-model.yml
- group: agent
  href: https://artifacts.apis.io/posit/well-known/posit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/posit-well-known.yml
- group: agent
  href: https://artifacts.apis.io/posit/mcp/posit-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/posit-mcp.yml
- group: agent
  href: https://artifacts.apis.io/posit/llms/posit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/posit-llms.txt
- group: agent
  href: https://artifacts.apis.io/posit/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/posit/changelog/posit-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/posit-changelog.yml
- group: other
  href: https://artifacts.apis.io/posit/privacy/posit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/posit-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/posit-dev/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/posit-dev/great-docs
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/posit-dev/chatlas
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/posit-dev/btw
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/posit-dev/clinical-trials-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/posit-dev/shiny-showcase-bioinformatics
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/posit-dev/commons
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/posit-dev/ai-intro
created: '2026-07-17'
description: Posit, PBC (formerly RStudio) builds open-source and enterprise software for data science teams working in R and Python. Its professional products — Posit Workbench, Posit Connect, and Posit Package Manager (bundled as Posit Team), plus Posit Cloud and the Positron IDE — help organizations develop, publish, and govern data science work. Posit Connect exposes a full REST Server API (the Connect API) for automating content publishing, deployment bundles, users and groups, permissions, jobs, environments, tags, audit logs, and API keys, authenticated with per-user API keys. Posit also stewards widely used open-source projects including the Tidyverse, Shiny, Quarto, and tidymodels.
finops:
- has_sources: true
  method: derived
  name: Posit Finops
  primary_unit: ''
  service_category: ''
  slug: posit-finops
  template: true
image: https://posit.co/wp-content/uploads/2022/10/Posit-Logo-Black-TransparentBackground.png
json_schemas:
- name: AccessTestResult
  property_count: 5
  slug: posit-access-test-result
- name: ActiveUsersResponse
  property_count: 1
  slug: posit-active-users-response
- name: APIKeyCreateInput
  property_count: 3
  slug: posit-apikey-create-input
- name: APIKey
  property_count: 7
  slug: posit-apikey
- name: AuditActionResult
  property_count: 2
  slug: posit-audit-action-result
- name: AuditLogSearchResults
  property_count: 2
  slug: posit-audit-log-search-results
- name: AuditLogs
  property_count: 2
  slug: posit-audit-logs
- name: Bookmark
  property_count: 1
  slug: posit-bookmark
- name: BootstrapSuccess
  property_count: 1
  slug: posit-bootstrap-success
- name: Bundle
  property_count: 15
  slug: posit-bundle
- name: ContentHitEntry
  property_count: 5
  slug: posit-content-hit-entry
- name: Content
  property_count: 57
  slug: posit-content
- name: ContentVisitLogs
  property_count: 2
  slug: posit-content-visit-logs
- name: CreateContentInput
  property_count: 28
  slug: posit-create-content-input
- name: CreateEnvironmentInput
  property_count: 12
  slug: posit-create-environment-input
- name: CustomDocumentationInput
  property_count: 2
  slug: posit-custom-documentation-input
- name: CustomDocumentationResult
  property_count: 2
  slug: posit-custom-documentation-result
- name: EnvironmentPermissionInput
  property_count: 2
  slug: posit-environment-permission-input
- name: EnvironmentPermission
  property_count: 5
  slug: posit-environment-permission
- name: Environment
  property_count: 18
  slug: posit-environment
- name: Feature
  property_count: 2
  slug: posit-feature
- name: GitLocationOutput
  property_count: 7
  slug: posit-git-location-output
- name: GroupCreateInput
  property_count: 3
  slug: posit-group-create-input
- name: GroupCreateRemoteInput
  property_count: 1
  slug: posit-group-create-remote-input
- name: GroupMemberAddInput
  property_count: 1
  slug: posit-group-member-add-input
- name: GroupOwnershipContent
  property_count: 5
  slug: posit-group-ownership-content
- name: GroupPatchInput
  property_count: 3
  slug: posit-group-patch-input
- name: Group
  property_count: 6
  slug: posit-group
- name: JobMetrics
  property_count: 3
  slug: posit-job-metrics
- name: Job
  property_count: 25
  slug: posit-job
- name: JobSummary
  property_count: 2
  slug: posit-job-summary
- name: KillJobOrder
  property_count: 8
  slug: posit-kill-job-order
- name: LogEntry
  property_count: 3
  slug: posit-log-entry
- name: LoggedError
  property_count: 3
  slug: posit-logged-error
- name: NodeJsInfo
  property_count: 2
  slug: posit-node-js-info
- name: OAuthClient
  property_count: 6
  slug: posit-oauth-client
- name: OAuthClients
  property_count: 3
  slug: posit-oauth-clients
- name: OAuthCredentials
  property_count: 4
  slug: posit-oauth-credentials
- name: OAuthIntegrationAssociationOutput
  property_count: 8
  slug: posit-oauth-integration-association-output
- name: OAuthIntegrationInput
  property_count: 5
  slug: posit-oauth-integration-input
- name: OAuthIntegration
  property_count: 12
  slug: posit-oauth-integration
- name: OAuthIntegrationUpdate
  property_count: 4
  slug: posit-oauth-integration-update
- name: OAuthSession
  property_count: 7
  slug: posit-oauth-session
- name: OAuthTemplate
  property_count: 7
  slug: posit-oauth-template
- name: PackagesResponse
  property_count: 3
  slug: posit-packages-response
- name: PermissionInput
  property_count: 4
  slug: posit-permission-input
- name: Permission
  property_count: 5
  slug: posit-permission
- name: PublicSettings
  property_count: 8
  slug: posit-public-settings
- name: PythonInfo
  property_count: 2
  slug: posit-python-info
- name: QuartoInstallations
  property_count: 1
  slug: posit-quarto-installations
- name: QueueResponse
  property_count: 3
  slug: posit-queue-response
- name: RInstallations
  property_count: 1
  slug: posit-rinstallations
- name: ScheduleHistoryResponse
  property_count: 1
  slug: posit-schedule-history-response
- name: ServiceTokenCreateInput
  property_count: 3
  slug: posit-service-token-create-input
- name: ServiceToken
  property_count: 7
  slug: posit-service-token
- name: ServiceTokenScopes
  property_count: 1
  slug: posit-service-token-scopes
- name: ShinyAppUsageLogs
  property_count: 2
  slug: posit-shiny-app-usage-logs
- name: TensorFlowInstallations
  property_count: 1
  slug: posit-tensor-flow-installations
- name: UpdateContentInput
  property_count: 32
  slug: posit-update-content-input
- name: UpdateEnvironmentInput
  property_count: 10
  slug: posit-update-environment-input
jsonld:
- class_count: 120
  name: Posit Context
  property_count: 288
  slug: posit-context
layout: provider
modified: '2026-10-06'
name: Posit
nav: Providers
network: true
overview: 'Posit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including API Keys API, Audit Logs API, Bookmarks API, and 30 more. Tagged areas include Company, Data Science, Analytics, Developer Tools, and R.


  The Posit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Posit''s developer surface includes engineering blog, documentation, API reference, getting-started guide, pricing, support, changelog, and 42 more developer resources.'
plans:
- name: Posit Plans Pricing
  plan_count: 3
  slug: posit-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Posit API Rules
  rule_count: 17
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 4
  slug: posit-rules
score:
  band: strong
  composite: 62.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 59.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.96
  coverage:
    artifact_dirs: 38
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 86.1
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 62.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 33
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
    score: 33.3
screenshot: https://apis.io/screenshots/posit/posit-2026-08-17T081325.png
security:
- kind: authentication
  name: Posit Authentication
  slug: posit-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Posit Domain Security
  slug: posit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Publish and deploy content to Posit Connect
  slug: posit-deploy-content
  url: https://artifacts.apis.io/posit/skills/posit-deploy-content.md
- name: Manage content access and permissions
  slug: posit-manage-access
  url: https://artifacts.apis.io/posit/skills/posit-manage-access.md
slug: posit
tags:
- Company
- Data Science
- Analytics
- Developer Tools
- R
- Python
- Publishing
- Machine Learning
- Enterprise
- Reproducibility
website: https://posit.co
---
