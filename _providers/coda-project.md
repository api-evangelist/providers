---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 101
  human_in_the_loop: 4
  name: Coda Project Agentic Access
  operation_count: 212
  slug: coda-project-agentic-access
  summary_line: 212 operations · 101 acting · 4 human-in-the-loop
api_count: 2
apis:
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: At this time, the API exposes some limited information about your account. However, `/whoami` is a good endpoint to hit to verify that you're hitting the API correctly and that your token is working a
  name: Coda Project Account API
  phrasing_intents:
  - id: whoami
    intent: Get the current user's info
    question: Which user am I authenticated as in Superhuman Docs?
  phrasing_ops: 1
  slug: coda-project-account-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: This API offers analytics data for your docs and Packs over time.
  name: Coda Project Analytics API
  phrasing_intents:
  - id: listDocAnalytics
    intent: List daily analytics for documents
    question: How much daily activity do my Coda docs have?
  - id: listPageAnalytics
    intent: List daily page analytics for a doc
    question: How do I get page-level analytics for one Coda doc?
  - id: listDocAnalyticsSummary
    intent: Summarize document analytics
    question: Can I get a summary of document analytics?
  - id: listPackAnalytics
    intent: List daily analytics for Packs
    question: How much daily activity do my Packs have?
  - id: listPackAnalyticsSummary
    intent: Summarize Pack analytics
    question: Can I get a summary of Pack analytics?
  - id: listPackFormulaAnalytics
    intent: List daily analytics for Pack formulas
    question: How do I get usage analytics for individual Pack formulas?
  - id: getAnalyticsLastUpdated
    intent: Get the last analytics update day
    question: When were the analytics last updated?
  phrasing_ops: 7
  slug: coda-project-analytics-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: View and revoke individual user API tokens within an organization.
  name: Coda Project API Tokens API
  phrasing_intents:
  - id: listOrgApiTokens
    intent: List API tokens created by users
    question: Which API tokens have users in my organization created?
  - id: revokeApiToken
    intent: Revoke an API token
    question: How do I stop a leaked API token from being used?
  phrasing_ops: 2
  slug: coda-project-api-tokens-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: This API allows you to trigger automations.
  name: Coda Project Automations API
  phrasing_intents:
  - id: triggerWebhookAutomation
    intent: Trigger a webhook automation
    question: How do I fire a webhook automation on a Coda doc?
  phrasing_ops: 1
  slug: coda-project-automations-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: 'While columns in Superhuman Docs have user-friendly names, they also have immutable IDs that are used when reading and writing rows. These endpoints let you query the columns in a table and get basic '
  name: Coda Project Columns API
  phrasing_intents:
  - id: listColumns
    intent: List the columns of a table
    question: What columns exist in a table in a Superhuman Docs doc?
  - id: getColumn
    intent: Get a column of a table
    question: How do I look up one column's details in a table?
  phrasing_ops: 2
  slug: coda-project-columns-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: Controls provide a user-friendly way to input a value that can affect other parts of the doc. This API lets you list controls and get their current values.
  name: Coda Project Controls API
  phrasing_intents:
  - id: listControls
    intent: List controls in a document
    question: What controls exist in a Coda document?
  - id: getControl
    intent: Get a control in a document
    question: How do I look up one control by name in a document?
  phrasing_ops: 2
  slug: coda-project-controls-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: The CustomDocDomains API from Coda Project — 3 operation(s) for customdocdomains.
  name: Coda Project CustomDocDomains API
  phrasing_intents:
  - id: listCustomDocDomains
    intent: List a published doc's custom domains
    question: Which custom domains are attached to my published doc?
  - id: addCustomDocDomain
    intent: Add a custom domain to a published doc
    question: How do I point a custom domain at my published doc?
  - id: deleteCustomDocDomain
    intent: Remove a custom domain from a published doc
    question: How do I stop using a custom domain on my doc?
  - id: updateCustomDocDomain
    intent: Update a custom domain on a published doc
    question: Can I change the settings of a custom domain on my doc?
  - id: getCustomDocDomainProvider
    intent: Find the provider of a custom domain
    question: Which DNS provider hosts a custom domain I use for a doc?
  phrasing_ops: 5
  slug: coda-project-customdocdomains-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: Export docs for backup or ingestion into a DLP or eDiscovery system.
  name: Coda Project Doc Export API
  phrasing_intents:
  - id: exportDocV2
    intent: Export a doc to a format
    question: How do I export a Coda doc to PDF or Word?
  - id: getExportRequestStatusV2
    intent: Check a doc export request
    question: Has my doc export finished yet?
  - id: exportDoc
    intent: Export a doc (legacy endpoint)
    question: Is there an older endpoint that exports a doc to a format?
  - id: getExportRequestStatus
    intent: Check a doc export request (legacy endpoint)
    question: Can I still check a doc export status with the older endpoint?
  phrasing_ops: 4
  slug: coda-project-doc-export-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: This API lets you manage sharing and permissions for your docs.
  name: Coda Project Doc Permissions API
  phrasing_intents:
  - id: listDocPermissionsV2
    intent: List a workspace doc's permissions (v2)
    question: Who has access to a doc in a workspace, with the v2 ACL endpoint?
  - id: addDocPermissionV2
    intent: Add a permission to a workspace doc (v2)
    question: How do I share a workspace document with a user or group using the v2 ACL endpoint?
  - id: deleteDocPermissionV2
    intent: Revoke a workspace doc permission (v2)
    question: How do I remove someone's access to a workspace document with the v2 ACL endpoint?
  - id: listDocPermissions
    intent: List a doc's permissions
    question: Who has access to a document in an organization?
  - id: addDocPermission
    intent: Add a permission to a document
    question: How do I share a document with a user or group?
  - id: deleteDocPermission
    intent: Revoke a document permission
    question: How do I remove someone's access to a document?
  phrasing_ops: 6
  slug: coda-project-doc-permissions-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: Documents are foundational, top-level collaborative projects that contain pages. The API lets you list and search your documents.
  name: Coda Project Docs API
  phrasing_intents:
  - id: listDocs
    intent: List an organization's docs
    question: Which documents exist in my organization?
  - id: getDocV2
    intent: Get a doc's metadata (workspace path)
    question: How do I read the metadata of a doc in a specific workspace?
  - id: deleteDocV2
    intent: Delete a doc (workspace path)
    question: How do I delete a doc using the workspace path?
  - id: reviveDocV2
    intent: Restore a deleted doc (workspace path)
    question: How do I restore a doc I deleted from a workspace?
  - id: moveDocV2
    intent: Move a doc to another folder (workspace path)
    question: How do I move a doc to a different folder in a workspace?
  - id: getDoc
    intent: Get a doc's metadata (org path)
    question: How do I read the metadata of a doc using the organization path?
  - id: deleteDoc
    intent: Delete a doc (org path)
    question: How do I delete a doc using the organization path?
  - id: reviveDoc
    intent: Restore a deleted doc (org path)
    question: How do I restore a doc I deleted from an organization?
  phrasing_ops: 14
  slug: coda-project-docs-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: Provides access to audit events within an organization.
  name: Coda Project Events API
  phrasing_intents:
  - id: listEvents
    intent: List audit events in an organization
    question: Who changed what in our Coda organization recently?
  phrasing_ops: 1
  slug: coda-project-events-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: This API lets you manage sharing and permissions for your folders.
  name: Coda Project Folder Permissions API
  phrasing_intents:
  - id: listFolderPermissions
    intent: List a folder's sharing permissions
    question: Who currently has access to a shared folder?
  - id: addFolderPermission
    intent: Share a folder with a person or group
    question: How do I share a folder with someone?
  - id: deleteFolderPermission
    intent: Revoke a folder permission
    question: How do I stop someone from accessing a folder?
  phrasing_ops: 3
  slug: coda-project-folder-permissions-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: Folders contain docs and enable folder members to access those docs.
  name: Coda Project Folders API
  phrasing_intents:
  - id: listFolders
    intent: List folders in a workspace
    question: Which folders exist in a Coda workspace?
  - id: getFolder
    intent: Get a folder in a workspace
    question: What are the details of one folder in a workspace?
  - id: deleteFolder
    intent: Delete an empty folder in a workspace
    question: Can I delete a folder from a workspace?
  - id: getFolders
    intent: List my folders across workspaces
    question: Which folders do I have access to across all my workspaces?
  - id: createFolder
    intent: Create a folder in a workspace
    question: How do I create a new folder in a workspace?
  - id: getFoldersByFolderId
    intent: Get a folder by ID
    question: What are the details of a folder when I only have its ID?
  - id: updateFolder
    intent: Rename or redescribe a folder
    question: How do I rename a folder?
  - id: deleteFoldersByFolderId
    intent: Delete a folder by ID
    question: Can I delete a folder from any workspace by its ID?
  phrasing_ops: 8
  slug: coda-project-folders-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: Formulas can be great for performing one-off computations, or used with tables and other formulas to compute a single value. With this API, you can discover formulas in a doc and obtain computed resul
  name: Coda Project Formulas API
  phrasing_intents:
  - id: listFormulas
    intent: List formulas in a document
    question: What formulas are defined in a Superhuman Docs document?
  - id: getFormula
    intent: Get a formula's definition
    question: How do I read the definition of one formula in a document?
  phrasing_ops: 2
  slug: coda-project-formulas-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: The Go Links API from Coda Project — 1 operation(s) for go links.
  name: Coda Project Go Links API
  phrasing_intents:
  - id: addGoLink
    intent: Add a go link to an organization
    question: How do I create a go link that redirects to a URL?
  phrasing_ops: 1
  slug: coda-project-go-links-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: This API lets you enumerate groups and group membership.
  name: Coda Project Groups API
  phrasing_intents:
  - id: listGroups
    intent: List groups in an organization
    question: Which groups exist in my organization?
  - id: getGroup
    intent: Get one group
    question: What are the details of a single group?
  - id: listGroupMembers
    intent: List members of a group
    question: Who belongs to a particular group?
  phrasing_ops: 3
  slug: coda-project-groups-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: These endpoints wouldn't fit anywhere else, but you may find them useful when working with Superhuman Docs.
  name: Coda Project Miscellaneous API
  phrasing_intents:
  - id: resolveBrowserLink
    intent: Resolve a Superhuman Docs link
    question: How do I turn a browser link to a Superhuman Docs page into an object ID?
  - id: getMutationStatus
    intent: Check an asynchronous mutation
    question: How do I know if a background document mutation has finished?
  phrasing_ops: 2
  slug: coda-project-miscellaneous-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: This API enables viewing and modifying user information at the Organization level.
  name: Coda Project Organization Users API
  phrasing_intents:
  - id: listOrgUsers
    intent: List users in an organization
    question: Which users are registered in my Coda organization?
  - id: transferResources
    intent: Transfer a deactivated user's resources
    question: How do I hand over the documents and workspace membership of someone who left?
  - id: activateOrgUser
    intent: Reactivate a deactivated user
    question: Can I bring back a deactivated user without re-inviting them?
  - id: deactivateOrgUser
    intent: Deactivate a user
    question: How do I deactivate a user so they stop being paid and their docs can be reassigned?
  phrasing_ops: 4
  slug: coda-project-organization-users-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: Organizations are where Enterprise-level policy is set for users and workspaces.
  name: Coda Project Organizations API
  phrasing_intents:
  - id: listOrganizations
    intent: List organizations I administer
    question: Which Coda organizations am I an admin of?
  - id: getOrganization
    intent: Get an organization
    question: What details are stored for one organization?
  phrasing_ops: 2
  slug: coda-project-organizations-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: Pack configurations control fine grained access, scopes, feature sets, shareability of docs with installed Packs, and more settings.
  name: Coda Project Pack Configurations API
  phrasing_intents:
  - id: listOrganizationPackRequests
    intent: List Pack connection requests
    question: Which users have requested access to a Pack in our organization?
  - id: listOrganizationPackConfigurations
    intent: List Pack configurations
    question: Which Packs are configured for our organization?
  - id: addOrganizationPackConfiguration
    intent: Configure a Pack for the organization
    question: How do I let my organization use a Pack?
  - id: getOrganizationPackConfiguration
    intent: Get a Pack configuration
    question: What policy does a particular Pack configuration apply?
  - id: updateOrganizationPackConfiguration
    intent: Update a Pack configuration
    question: Can I change the policy on an existing Pack configuration?
  - id: deleteOrganizationPackConfiguration
    intent: Delete a Pack configuration
    question: How do I stop the organization from using a Pack?
  - id: listOrganizationPackConfigurationPermissions
    intent: List who can use a Pack configuration
    question: Which users or groups are allowed to use a Pack configuration?
  - id: addOrganizationPackConfigurationPermission
    intent: Grant a principal access to a Pack configuration
    question: How do I let one user use a Pack configuration?
  phrasing_ops: 13
  slug: coda-project-pack-configurations-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: Pack controls govern access to Packs within an organization.
  name: Coda Project Pack Controls API
  phrasing_intents:
  - id: listOrganizationPackControls
    intent: List Pack controls for an organization
    question: Which Packs are controlled in my organization?
  - id: setOrganizationPackControl
    intent: Set a Pack's control for an organization
    question: How do I restrict a Pack for my whole organization?
  phrasing_ops: 2
  slug: coda-project-pack-controls-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: Packs are integrations connecting Superhuman Docs to external data sources.
  name: Coda Project Packs API
  phrasing_intents:
  - id: listDocPackConnections
    intent: List Pack connections on docs
    question: Which Pack connections are linked to docs in my organization?
  - id: listPacks
    intent: List accessible Packs
    question: What Packs can I access?
  - id: createPack
    intent: Create a new Pack
    question: How do I register a new Pack ID before uploading its contents?
  - id: getPack
    intent: Get a Pack
    question: What are the details of one Pack?
  - id: updatePack
    intent: Update a Pack's details
    question: Can I change a Pack's name, logo or description?
  - id: deletePack
    intent: Delete a Pack
    question: How do I delete a Pack I no longer need?
  - id: getPackConfigurationSchema
    intent: Get a Pack's configuration schema
    question: What configuration fields does a Pack accept?
  - id: listPackVersions
    intent: List a Pack's versions
    question: Which versions exist for a Pack?
  phrasing_ops: 61
  slug: coda-project-packs-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: Pages in Superhuman Docs offer canvases containing rich text, tables, controls, and other objects.
  name: Coda Project Pages API
  phrasing_intents:
  - id: listPagesV2
    intent: List pages in a workspace doc
    question: How do I list the pages in a doc inside a workspace?
  - id: getPageV2
    intent: Get a page in a workspace doc
    question: How do I fetch one page from a doc in a workspace?
  - id: listPageViewersV2
    intent: List viewers of pages in a workspace doc
    question: Who viewed the pages in a workspace doc last month?
  - id: listPages
    intent: List pages in an organization doc
    question: How do I list the pages of a doc in my organization?
  - id: getPage
    intent: Get a page in an organization doc
    question: How do I fetch a page from a doc in my organization?
  - id: listPageViewers
    intent: List viewers of pages in an organization doc
    question: Who viewed the pages of an organization doc recently?
  - id: getDocsByDocIdPages
    intent: List pages in a document
    question: How do I list the pages of a document?
  - id: createPage
    intent: Create a page in a document
    question: How do I create a new page in a document?
  phrasing_ops: 15
  slug: coda-project-pages-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: This API lets you manage sharing and permissions for your docs.
  name: Coda Project Permissions API
  phrasing_intents:
  - id: getSharingMetadata
    intent: Get a document's sharing metadata
    question: Who currently has access to a document and how is it shared?
  - id: getPermissions
    intent: List a document's permissions
    question: What permissions are set on a document?
  - id: addPermission
    intent: Share a document with a user or group
    question: How do I share a document with a colleague?
  - id: deletePermission
    intent: Revoke a document permission
    question: How do I stop someone from editing a document?
  - id: searchPrincipals
    intent: Find users or groups to share a document with
    question: Who can I share a document with?
  - id: getAclSettings
    intent: Get a document's ACL settings
    question: What ACL settings are on a document?
  - id: updateAclSettings
    intent: Update a document's ACL settings
    question: Can I stop editors from changing a document's permissions?
  phrasing_ops: 7
  slug: coda-project-permissions-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: Import preferences control how external entities are imported (exempt, owner, location), scoped to an organization and importer.
  name: Coda Project Preferences API
  phrasing_intents:
  - id: listImportPreferences
    intent: List an importer's preferences
    question: What preferences are set for a data importer in my organization?
  - id: addImportPreference
    intent: Create an importer preference
    question: How do I add a preference for a data importer?
  - id: getImportPreference
    intent: Get an importer preference
    question: What type and settings does one importer preference have?
  - id: updateImportPreference
    intent: Replace an importer preference
    question: How do I change the type or settings of an existing preference?
  - id: removeImportPreference
    intent: Delete an importer preference
    question: How do I remove a preference from a data importer?
  phrasing_ops: 5
  slug: coda-project-preferences-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: Documents can be published publicly and associated with categories to help the world discover them. This API lets you manage the publishing settings of your docs.
  name: Coda Project Publishing API
  phrasing_intents:
  - id: listCategories
    intent: List doc categories
    question: What categories are available for organizing my docs?
  - id: publishDoc
    intent: Publish a doc
    question: How do I publish a doc so it's discoverable?
  - id: unpublishDoc
    intent: Unpublish a doc
    question: How do I unpublish a doc I published by mistake?
  phrasing_ops: 3
  slug: coda-project-publishing-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: You'll likely use this part of the API the most. These endpoints let you retrieve row data from tables in Superhuman Docs as well as create, upsert, update, and delete them. Most of these endpoints wo
  name: Coda Project Rows API
  phrasing_intents:
  - id: listRows
    intent: List rows in a table
    question: How do I read the rows of a table in a Coda doc?
  - id: upsertRows
    intent: Insert or upsert rows
    question: How do I add new rows to a table?
  - id: deleteRows
    intent: Delete several rows
    question: How do I delete multiple rows from a table at once?
  - id: getRow
    intent: Get one row
    question: How do I read a single row from a table?
  - id: updateRow
    intent: Update a row
    question: How do I change the values in one row?
  - id: deleteRow
    intent: Delete one row
    question: How do I delete a single row from a table?
  - id: pushButton
    intent: Run a button on a row
    question: How do I trigger a button on a row?
  phrasing_ops: 7
  slug: coda-project-rows-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: The Tables API from Coda Project — 2 operation(s) for tables.
  name: Coda Project Tables API
  phrasing_intents:
  - id: listTables
    intent: List tables and views in a document
    question: Which tables and views exist in a Superhuman Docs document?
  - id: getTable
    intent: Get a table or view
    question: How do I look up one table or view by name in a document?
  phrasing_ops: 2
  slug: coda-project-tables-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: The Webhooks API from Coda Project — 3 operation(s) for webhooks.
  name: Coda Project Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List an organization's webhooks
    question: Which webhooks are subscribed in my organization?
  - id: addWebhook
    intent: Subscribe a webhook to a resource
    question: How do I get notified when a page is updated by sending payloads to my URL?
  - id: getWebhook
    intent: Get a webhook subscription
    question: What target and filters does a specific webhook use?
  - id: updateWebhook
    intent: Update a webhook subscription
    question: How do I change the target URL of an existing webhook?
  - id: removeWebhook
    intent: Delete a webhook subscription
    question: How do I stop a webhook from receiving events?
  - id: resetWebhook
    intent: Reset a webhook subscription
    question: My webhook failed its initial handshake, can I restart it?
  phrasing_ops: 6
  slug: coda-project-webhooks-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: This API enables viewing and modifying user membership within a workspace. It is accessible both to organization admins and workspace admins for the respective workspaces.
  name: Coda Project Workspace Users API
  phrasing_intents:
  - id: listWorkspaceUsers
    intent: List users in a workspace
    question: Who are the members of a workspace?
  - id: addWorkspaceUser
    intent: Add an existing user to a workspace
    question: How do I invite an existing user to a workspace?
  - id: updateWorkspaceUserRole
    intent: Change a workspace user's role
    question: How do I promote an existing workspace member to admin?
  - id: removeWorkspaceUser
    intent: Remove a user from a workspace
    question: How do I take a user out of a workspace?
  phrasing_ops: 4
  slug: coda-project-workspace-users-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: This API allows you to list and view your organization's workspaces.
  name: Coda Project Workspaces API
  phrasing_intents:
  - id: listWorkspaces
    intent: List workspaces in an organization
    question: Which workspaces exist in my organization?
  - id: getWorkspace
    intent: Get a workspace
    question: What are the details of one workspace?
  - id: listWorkspaceMembers
    intent: List members of a workspace
    question: Who are the members of a workspace?
  - id: changeUserRole
    intent: Change a workspace user's role
    question: How do I promote a teammate to admin in a workspace?
  - id: listWorkspaceRoleActivity
    intent: Track role counts over time in a workspace
    question: How has the distribution of roles changed over time in a workspace?
  phrasing_ops: 5
  slug: coda-project-workspaces-api
- baseURL: https://coda.io/apis/v1
  baseurl_source: declared
  description: Legal holds are used to ensure a given set of docs cannot be deleted and enables simplified export management of doc content.
  name: Coda Project Legal Holds API
  phrasing_intents:
  - id: listLegalHolds
    intent: List legal holds in an organization
    question: Which users and documents are under legal hold in my organization?
  - id: addLegalHold
    intent: Create a legal hold
    question: How do I preserve all documents for a set of users during an investigation?
  - id: getLegalHold
    intent: Get a legal hold
    question: What date range and users does a specific legal hold cover?
  - id: updateLegalHold
    intent: Update a legal hold
    question: Can I extend the end date of an existing legal hold?
  - id: deleteLegalHold
    intent: Delete a legal hold
    question: How do I remove a legal hold I no longer need?
  - id: listLegalHoldDocs
    intent: List documents covered by a legal hold
    question: Which documents are included in a given legal hold?
  - id: listLegalHoldExports
    intent: List exports of a legal hold
    question: What exports have been created for a legal hold?
  - id: addLegalHoldExport
    intent: Create an export of a legal hold
    question: How do I export the documents covered by a legal hold?
  phrasing_ops: 12
  slug: coda-project-legal-holds-api
arazzos:
- description: Create a doc, add a page, then upsert rows and wait for the async mutation to complete.
  name: Create a Coda doc and populate a table
  slug: coda-project-create-doc-and-populate
- description: Validate the token, find a doc and table, and read its rows.
  name: List and read Coda doc rows
  slug: coda-project-list-and-read-rows
- description: Resolve key columns, upsert rows idempotently, await the mutation, and verify.
  name: Upsert and reconcile Coda table rows
  slug: coda-project-upsert-rows
artifact_total: 116
asyncapis:
- description: ''
  name: Coda Project Webhooks
  slug: coda-project-webhooks
collections:
- collection_type: postman
  name: Superhuman Docs Admin Account API
  slug: postman-coda-project-account-api
- collection_type: postman
  name: Superhuman Docs Admin Account Analytics API
  slug: postman-coda-project-analytics-api
- collection_type: postman
  name: Superhuman Docs Admin Account API Tokens API
  slug: postman-coda-project-api-tokens-api
- collection_type: postman
  name: Superhuman Docs Admin Account Automations API
  slug: postman-coda-project-automations-api
- collection_type: postman
  name: Superhuman Docs Admin Account Columns API
  slug: postman-coda-project-columns-api
- collection_type: postman
  name: Superhuman Docs Admin Account Controls API
  slug: postman-coda-project-controls-api
- collection_type: postman
  name: Superhuman Docs Admin Account CustomDocDomains API
  slug: postman-coda-project-customdocdomains-api
- collection_type: postman
  name: Superhuman Docs Admin Account Doc Export API
  slug: postman-coda-project-doc-export-api
- collection_type: postman
  name: Superhuman Docs Admin Account Doc Permissions API
  slug: postman-coda-project-doc-permissions-api
- collection_type: postman
  name: Superhuman Admin Account Docs API
  slug: postman-coda-project-docs-api
- collection_type: postman
  name: Superhuman Docs Admin Account Events API
  slug: postman-coda-project-events-api
- collection_type: postman
  name: Superhuman Docs Admin Account Folder Permissions API
  slug: postman-coda-project-folder-permissions-api
- collection_type: postman
  name: Superhuman Docs Admin Account Folders API
  slug: postman-coda-project-folders-api
- collection_type: postman
  name: Superhuman Docs Admin Account Formulas API
  slug: postman-coda-project-formulas-api
- collection_type: postman
  name: Superhuman Docs Admin Account Go Links API
  slug: postman-coda-project-go-links-api
- collection_type: postman
  name: Superhuman Docs Admin Account Groups API
  slug: postman-coda-project-groups-api
- collection_type: postman
  name: Superhuman Docs Admin Account LegalHolds API
  slug: postman-coda-project-legalholds-api
- collection_type: postman
  name: Superhuman Docs Admin Account Miscellaneous API
  slug: postman-coda-project-miscellaneous-api
- collection_type: postman
  name: Superhuman Docs Admin Account Organization Users API
  slug: postman-coda-project-organization-users-api
- collection_type: postman
  name: Superhuman Docs Admin Account Organizations API
  slug: postman-coda-project-organizations-api
- collection_type: postman
  name: Superhuman Docs Admin Account Pack Configurations API
  slug: postman-coda-project-pack-configurations-api
- collection_type: postman
  name: Superhuman Docs Admin Account Pack Controls API
  slug: postman-coda-project-pack-controls-api
- collection_type: postman
  name: Superhuman Docs Admin Account Packs API
  slug: postman-coda-project-packs-api
- collection_type: postman
  name: Superhuman Docs Admin Account Pages API
  slug: postman-coda-project-pages-api
- collection_type: postman
  name: Superhuman Docs Admin Account Permissions API
  slug: postman-coda-project-permissions-api
- collection_type: postman
  name: Superhuman Docs Admin Account Preferences API
  slug: postman-coda-project-preferences-api
- collection_type: postman
  name: Superhuman Docs Admin Account Publishing API
  slug: postman-coda-project-publishing-api
- collection_type: postman
  name: Superhuman Docs Admin Account Rows API
  slug: postman-coda-project-rows-api
- collection_type: postman
  name: Superhuman Docs Admin Account Tables API
  slug: postman-coda-project-tables-api
- collection_type: postman
  name: Superhuman Docs Admin Account Webhooks API
  slug: postman-coda-project-webhooks-api
- collection_type: postman
  name: Superhuman Docs Admin Account Workspace Users API
  slug: postman-coda-project-workspace-users-api
- collection_type: postman
  name: Superhuman Docs Admin Account Workspaces API
  slug: postman-coda-project-workspaces-api
- collection_type: open
  name: Superhuman Docs Admin Account API
  slug: open-coda-project-account-api
- collection_type: open
  name: Superhuman Docs Admin Account Analytics API
  slug: open-coda-project-analytics-api
- collection_type: open
  name: Superhuman Docs Admin Account API Tokens API
  slug: open-coda-project-api-tokens-api
- collection_type: open
  name: Superhuman Docs Admin Account Automations API
  slug: open-coda-project-automations-api
- collection_type: open
  name: Superhuman Docs Admin Account Columns API
  slug: open-coda-project-columns-api
- collection_type: open
  name: Superhuman Docs Admin Account Controls API
  slug: open-coda-project-controls-api
- collection_type: open
  name: Superhuman Docs Admin Account CustomDocDomains API
  slug: open-coda-project-customdocdomains-api
- collection_type: open
  name: Superhuman Docs Admin Account Doc Export API
  slug: open-coda-project-doc-export-api
- collection_type: open
  name: Superhuman Docs Admin Account Doc Permissions API
  slug: open-coda-project-doc-permissions-api
- collection_type: open
  name: Superhuman Admin Account Docs API
  slug: open-coda-project-docs-api
- collection_type: open
  name: Superhuman Docs Admin Account Events API
  slug: open-coda-project-events-api
- collection_type: open
  name: Superhuman Docs Admin Account Folder Permissions API
  slug: open-coda-project-folder-permissions-api
- collection_type: open
  name: Superhuman Docs Admin Account Folders API
  slug: open-coda-project-folders-api
- collection_type: open
  name: Superhuman Docs Admin Account Formulas API
  slug: open-coda-project-formulas-api
- collection_type: open
  name: Superhuman Docs Admin Account Go Links API
  slug: open-coda-project-go-links-api
- collection_type: open
  name: Superhuman Docs Admin Account Groups API
  slug: open-coda-project-groups-api
- collection_type: open
  name: Superhuman Docs Admin Account LegalHolds API
  slug: open-coda-project-legalholds-api
- collection_type: open
  name: Superhuman Docs Admin Account Miscellaneous API
  slug: open-coda-project-miscellaneous-api
- collection_type: open
  name: Superhuman Docs Admin Account Organization Users API
  slug: open-coda-project-organization-users-api
- collection_type: open
  name: Superhuman Docs Admin Account Organizations API
  slug: open-coda-project-organizations-api
- collection_type: open
  name: Superhuman Docs Admin Account Pack Configurations API
  slug: open-coda-project-pack-configurations-api
- collection_type: open
  name: Superhuman Docs Admin Account Pack Controls API
  slug: open-coda-project-pack-controls-api
- collection_type: open
  name: Superhuman Docs Admin Account Packs API
  slug: open-coda-project-packs-api
- collection_type: open
  name: Superhuman Docs Admin Account Pages API
  slug: open-coda-project-pages-api
- collection_type: open
  name: Superhuman Docs Admin Account Permissions API
  slug: open-coda-project-permissions-api
- collection_type: open
  name: Superhuman Docs Admin Account Preferences API
  slug: open-coda-project-preferences-api
- collection_type: open
  name: Superhuman Docs Admin Account Publishing API
  slug: open-coda-project-publishing-api
- collection_type: open
  name: Superhuman Docs Admin Account Rows API
  slug: open-coda-project-rows-api
- collection_type: open
  name: Superhuman Docs Admin Account Tables API
  slug: open-coda-project-tables-api
- collection_type: open
  name: Superhuman Docs Admin Account Webhooks API
  slug: open-coda-project-webhooks-api
- collection_type: open
  name: Superhuman Docs Admin Account Workspace Users API
  slug: open-coda-project-workspace-users-api
- collection_type: open
  name: Superhuman Docs Admin Account Workspaces API
  slug: open-coda-project-workspaces-api
common:
- group: commercial
  href: https://artifacts.apis.io/coda-project/plans/coda-project-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coda-project-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://coda.io
- group: other
  href: https://artifacts.apis.io/coda-project/capabilities/coda-project-capability-edges.yml
  title: Coda Project Business Capability Map
  type: CapabilityMap
  url: capabilities/coda-project-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/coda-project/overlays/coda-project-admin-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coda-project-admin-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/coda-project/overview
- group: auth
  href: https://artifacts.apis.io/coda-project/security/coda-project-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/coda-project-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/coda-project/security/coda-project-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coda-project-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/coda-project/agentic-access/coda-project-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coda-project-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/coda-project/authentication/coda-project-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coda-project-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coda-project/scopes/coda-project-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/coda-project-scopes.yml
- group: auth
  href: https://artifacts.apis.io/coda-project/security/coda-project-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/coda-project-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/coda_bbp
- group: operate
  href: https://artifacts.apis.io/coda-project/rate-limits/coda-project-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coda-project-rate-limits.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://coda.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://coda.io/developers/apis/v1
- group: docs
  title: ''
  type: APIReference
  url: https://coda.io/developers/apis/v1
- group: start
  title: ''
  type: GettingStarted
  url: https://coda.io/developers/apis/v1#section/Using-the-API
- group: operate
  title: ''
  type: Support
  url: https://help.coda.io/
- group: company
  title: ''
  type: Blog
  url: https://coda.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coda
- group: commercial
  title: ''
  type: Pricing
  url: https://coda.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://coda.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coda.io/trust/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coda.io/trust/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.coda.io
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/codaio/coda-workspace
- group: build
  href: https://artifacts.apis.io/coda-project/packages/coda-project-packages.yml
  title: ''
  type: Packages
  url: packages/coda-project-packages.yml
- group: build
  href: https://artifacts.apis.io/coda-project/packages/coda-project-packages.yml
  title: ''
  type: SDKs
  url: packages/coda-project-packages.yml
- group: build
  href: https://artifacts.apis.io/coda-project/cli/coda-project-cli.yml
  title: ''
  type: CLI
  url: cli/coda-project-cli.yml
- group: agent
  href: https://artifacts.apis.io/coda-project/mcp/coda-project-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coda-project-mcp.yml
- group: agent
  href: https://artifacts.apis.io/coda-project/well-known/coda-project-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coda-project-well-known.yml
- group: auth
  href: https://artifacts.apis.io/coda-project/well-known/coda-project-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/coda-project-security.txt
- group: agent
  href: https://artifacts.apis.io/coda-project/llms/coda-project-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coda-project-llms.txt
- group: design
  href: https://artifacts.apis.io/coda-project/conformance/coda-project-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coda-project-conformance.yml
- group: auth
  href: https://artifacts.apis.io/coda-project/security/coda-project-trust-center.yml
  title: ''
  type: Compliance
  url: security/coda-project-trust-center.yml
- group: design
  href: https://artifacts.apis.io/coda-project/errors/coda-project-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coda-project-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coda-project/lifecycle/coda-project-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coda-project-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coda-project/conventions/coda-project-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coda-project-conventions.yml
- group: design
  href: https://artifacts.apis.io/coda-project/data-model/coda-project-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coda-project-data-model.yml
- group: design
  href: https://artifacts.apis.io/coda-project/asyncapi/coda-project-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/coda-project-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/coda-project/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/coda-project/arazzo/coda-project-list-and-read-rows.yml
  title: List and read doc rows
  type: Arazzo
  url: arazzo/coda-project-list-and-read-rows.yml
- group: design
  href: https://artifacts.apis.io/coda-project/arazzo/coda-project-create-doc-and-populate.yml
  title: Create a doc and populate a table
  type: Arazzo
  url: arazzo/coda-project-create-doc-and-populate.yml
- group: design
  href: https://artifacts.apis.io/coda-project/arazzo/coda-project-upsert-rows.yml
  title: Upsert and reconcile rows
  type: Arazzo
  url: arazzo/coda-project-upsert-rows.yml
- group: other
  href: https://artifacts.apis.io/coda-project/privacy/coda-project-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coda-project-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coda-project/compliance/coda-project-compliance.yml
  title: ''
  type: Attestations
  url: compliance/coda-project-compliance.yml
created: '2026-07-17'
description: Coda Project, Inc. is the maker of Coda (now branded Superhuman Docs), an all-in-one collaborative workspace that blends the flexibility of a document, the structure of a spreadsheet, the power of applications, and the intelligence of AI into a single canvas. Founded in 2014 by Shishir Mehrotra and Alex DeNeui and used by tens of thousands of teams, Coda exposes a RESTful Docs API that lets developers list and search docs, create and copy docs, discover pages, tables, formulas, and controls, and read, insert, upsert, update, and delete rows. A separate Admin API provides programmatic organization administration — workspaces, users, groups, legal holds, audit events, webhooks, and Pack governance. Coda also ships a first-party Packs SDK and CLI for extending the platform, an official remote MCP server for AI clients, OAuth 2.0 with dynamic client registration, and a public Postman workspace.
finops:
- has_sources: true
  method: derived
  name: Coda Project Finops
  primary_unit: doc maker
  service_category: ''
  slug: coda-project-finops
  template: false
image: https://sanity-images.imgix.net/production/6b46953798756d87bc1ad579a32d2af427ba6d3d-1200x628.png
layout: provider
mcp_servers:
- description: Official Coda (Superhuman Docs) remote MCP server. Lets AI clients (Claude, Cursor, and other MCP hosts) read and write Coda docs using natural-language prompts. In beta — tools and behavior are subje
  name: Coda Project MCP Server
  slug: coda
modified: '2026-09-16'
name: Coda Project
nav: Providers
network: true
overview: 'Coda Project publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Account API, Analytics API, API Tokens API, and 29 more. Tagged areas include Company, Productivity, Documents, Spreadsheets, and Collaboration.


  The Coda Project catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Coda Project''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 39 more developer resources.'
plans:
- name: Coda Project Plans Pricing
  plan_count: 4
  slug: coda-project-plans-pricing
- name: Coda Project Price Estimates
  plan_count: 0
  slug: coda-project-price-estimates
random_paper: 11
rate_limits:
- limit_count: 3
  name: Coda Project Rate Limits
  slug: coda-project-rate-limits
rules:
- authorship: generated
  effective_rule_count: 120
  extends:
  - spectral:oas
  name: Coda Project API Rules
  rule_count: 79
  severity_counts:
    error: 56
    hint: 0
    info: 3
    warn: 20
  slug: coda-project-rules
scopes:
- name: Coda Project Scopes
  scope_count: 1
  slug: coda-project-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 73.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.15
      facet: regulatory
      mean: 15.1
      score: 42.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 67.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.03
  coverage:
    artifact_dirs: 37
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 64.8
    developer_ergonomics: 76.2
    discoverability: 75.0
    operational_transparency: 64.3
  previous_composite: 73.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 32
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/coda-project/coda-project-2026-07-25T205859.png
security:
- kind: authentication
  name: Coda Project Authentication
  slug: coda-project-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Coda Project Domain Security
  slug: coda-project-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Coda Project Vulnerability Disclosure
  slug: coda-project-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Coda Project Trust Center
  slug: coda-project-trust-center
  summary_line: SOC 2 Type II, SOC 3, ISO 27001, ISO 27017, ISO 27018, HIPAA, GDPR, CCPA
skill_count: 4
skills:
- name: Create a doc and populate a table
  slug: coda-project-create-doc-and-populate
  url: https://artifacts.apis.io/coda-project/skills/coda-project-create-doc-and-populate.md
- name: List docs and read table rows
  slug: coda-project-list-and-read-rows
  url: https://artifacts.apis.io/coda-project/skills/coda-project-list-and-read-rows.md
- name: Manage document sharing and permissions
  slug: coda-project-manage-permissions
  url: https://artifacts.apis.io/coda-project/skills/coda-project-manage-permissions.md
- name: Upsert and reconcile table rows
  slug: coda-project-upsert-rows
  url: https://artifacts.apis.io/coda-project/skills/coda-project-upsert-rows.md
slug: coda-project
tags:
- Company
- Productivity
- Documents
- Spreadsheets
- Collaboration
- No-Code
- Workspace
- Artificial Intelligence
- Content Management
- Software-as-a-Service
website: https://coda.io
---
