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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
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
  score: 41.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 137
  human_in_the_loop: 10
  name: ThoughtSpot Agentic Access
  operation_count: 191
  slug: thoughtspot-agentic-access
  summary_line: 191 operations · 137 acting · 10 human-in-the-loop
api_count: 1
apis:
- baseURL: https://my.thoughtspot.cloud/api/rest/2.0
  baseurl_source: declared
  description: The AI API from ThoughtSpot — 26 operation(s) for ai.
  name: ThoughtSpot AI API
  phrasing_intents:
  - id: createAgentConversation
    intent: Start a Spotter agent conversation
    question: How do I start a new Spotter agent conversation tied to a data source?
  - id: createConversation
    intent: Start a natural language conversation on a data model
    question: How do I start a natural language conversation on a worksheet or model?
  - id: deleteConversation
    intent: Delete a saved agent conversation
    question: How do I permanently delete a saved Spotter conversation?
  - id: exportMemory
    intent: Export Spotter memory for data models
    question: How do I export Spotter rules and recipes for a data model?
  - id: getAgentInstructions
    intent: Get the tenant's agent instructions
    question: What admin instructions are configured for Spotter across the tenant?
  - id: getConversation
    intent: Get the messages of an agent conversation
    question: How do I read the full message history of a saved agent conversation?
  - id: getConversationList
    intent: List saved agent conversations
    question: Which of my conversations are saved?
  - id: getDataSourceSuggestions
    intent: Suggest data sources for a question
    question: Which data sources are most relevant to a natural language question?
  phrasing_ops: 26
  slug: thoughtspot-ai-api
- baseURL: https://my.thoughtspot.cloud/api/rest/2.0
  baseurl_source: declared
  description: The Authentication API from ThoughtSpot — 11 operation(s) for authentication.
  name: ThoughtSpot Authentication API
  phrasing_intents:
  - id: configureAuthSettings
    intent: Enable or disable trusted authentication
    question: How do I turn trusted authentication on or off for the cluster or an org?
  - id: getCurrentUserInfo
    intent: Get the current user's session info
    question: Who am I logged in as right now?
  - id: getCurrentUserToken
    intent: Get details of my current session token
    question: How long until my current session token expires?
  - id: getCustomAccessToken
    intent: Get a token with row-level security variables
    question: How do I get a token that sets row-level security variables for a user?
  - id: getFullAccessToken
    intent: Get a full session token for a user
    question: How do I generate a full session token for a user with a password?
  - id: getObjectAccessToken
    intent: Get a token for a single metadata object
    question: How do I get a token that grants access to just one object?
  - id: login
    intent: Log in a user with a username and password
    question: How do I log in a user with a username and password?
  - id: logout
    intent: Log out the current user
    question: How do I log out the user whose token is in my request?
  phrasing_ops: 11
  slug: thoughtspot-authentication-api
- baseURL: https://my.thoughtspot.cloud/api/rest/2.0
  baseurl_source: declared
  description: The Collections API from ThoughtSpot — 4 operation(s) for collections.
  name: ThoughtSpot Collections API
  phrasing_intents:
  - id: createCollection
    intent: Create a collection
    question: How do I create a new collection to organize my Liveboards and answers?
  - id: deleteCollection
    intent: Delete a collection
    question: How do I delete a collection and everything in it?
  - id: searchCollections
    intent: Search collections
    question: Which collections exist in ThoughtSpot?
  - id: updateCollection
    intent: Update a collection
    question: How do I rename a collection or change its description?
  phrasing_ops: 4
  slug: thoughtspot-collections-api
- baseURL: https://my.thoughtspot.cloud/api/rest/2.0
  baseurl_source: declared
  description: The Connection Configurations API from ThoughtSpot — 4 operation(s) for connection configurations.
  name: ThoughtSpot Connection Configurations API
  phrasing_intents:
  - id: connectionConfigurationSearch
    intent: Search connection configurations
    question: Which connection configurations exist in ThoughtSpot?
  - id: createConnectionConfiguration
    intent: Create a connection configuration
    question: How do I add a new configuration to an existing data warehouse connection?
  - id: deleteConnectionConfiguration
    intent: Delete a connection configuration
    question: How do I remove a connection configuration?
  - id: updateConnectionConfiguration
    intent: Update a connection configuration
    question: How do I change the password stored in a connection configuration?
  phrasing_ops: 4
  slug: thoughtspot-connection-configurations-api
- baseURL: https://my.thoughtspot.cloud/api/rest/2.0
  baseurl_source: declared
  description: The Connections API from ThoughtSpot — 11 operation(s) for connections.
  name: ThoughtSpot Connections API
  phrasing_intents:
  - id: createConnection
    intent: Create a data warehouse connection
    question: How do I connect a data warehouse so users can query it live?
  - id: deleteConnection
    intent: Delete a connection (deprecated)
    question: Is the older delete-connection endpoint still supported?
  - id: deleteConnectionV2
    intent: Delete a connection
    question: How do I delete a connection object?
  - id: downloadConnectionMetadataChanges
    intent: Export connection metadata differences
    question: What changed in a connection's metadata between ThoughtSpot and the data warehouse?
  - id: fetchConnectionDiffStatus
    intent: Check a connection's metadata diff status
    question: Is there any difference between a connection's metadata in ThoughtSpot and the data warehouse?
  - id: revokeRefreshTokens
    intent: Revoke refresh tokens for a connection
    question: How do I force users to re-authenticate for a data warehouse connection?
  - id: searchConnection
    intent: Search data warehouse connections
    question: Which data warehouse connections exist in my instance?
  - id: syncMetadata
    intent: Resync connection metadata from the data warehouse
    question: How do I pull the latest table and column metadata from my data warehouse?
  phrasing_ops: 11
  slug: thoughtspot-connections-api
- baseURL: https://my.thoughtspot.cloud/api/rest/2.0
  baseurl_source: declared
  description: The Custom Action API from ThoughtSpot — 4 operation(s) for custom action.
  name: ThoughtSpot Custom Action API
  phrasing_intents:
  - id: createCustomAction
    intent: Create a custom action on Answers or Liveboards
    question: How do I add a custom action that runs a URL or callback on a saved Answer?
  - id: deleteCustomAction
    intent: Delete a custom action
    question: How do I remove a custom action from Answers or Liveboards?
  - id: searchCustomActions
    intent: Search custom actions
    question: Which custom actions are configured on my cluster?
  - id: updateCustomAction
    intent: Update a custom action
    question: How do I rename an existing custom action?
  phrasing_ops: 4
  slug: thoughtspot-custom-action-api
- baseURL: https://my.thoughtspot.cloud/api/rest/2.0
  baseurl_source: declared
  description: The Custom Calendars API from ThoughtSpot — 5 operation(s) for custom calendars.
  name: ThoughtSpot Custom Calendars API
  phrasing_intents:
  - id: createCalendar
    intent: Create a custom calendar
    question: How do I create a custom calendar from a table?
  - id: deleteCalendar
    intent: Delete a custom calendar
    question: How do I delete a custom calendar?
  - id: generateCSV
    intent: Export a custom calendar as CSV
    question: Can I download a custom calendar as a CSV file?
  - id: searchCalendars
    intent: Find custom calendars
    question: Which custom calendars exist in my instance?
  - id: updateCalendar
    intent: Update a custom calendar
    question: How do I change the start date of an existing custom calendar?
  phrasing_ops: 5
  slug: thoughtspot-custom-calendars-api
- baseURL: https://my.thoughtspot.cloud/api/rest/2.0
  baseurl_source: declared
  description: The Data API from ThoughtSpot — 3 operation(s) for data.
  name: ThoughtSpot Data API
  phrasing_intents:
  - id: fetchAnswerData
    intent: Download the data behind a saved Answer
    question: How do I export the underlying data of a saved Answer?
  - id: fetchLiveboardData
    intent: Download data from a Liveboard
    question: Can I export the raw data behind a Liveboard?
  - id: searchData
    intent: Generate and download data from a search query
    question: How do I run a search query and download the results as data?
  phrasing_ops: 3
  slug: thoughtspot-data-api
- baseURL: https://my.thoughtspot.cloud/api/rest/2.0
  baseurl_source: declared
  description: The DBT API from ThoughtSpot — 6 operation(s) for dbt.
  name: ThoughtSpot DBT API
  phrasing_intents:
  - id: dbtConnection
    intent: Create a DBT connection
    question: How do I connect a DBT cloud project to ThoughtSpot?
  - id: dbtGenerateSyncTml
    intent: Resync all DBT models into ThoughtSpot
    question: How do I pull every DBT model and worksheet into ThoughtSpot from a DBT connection?
  - id: dbtGenerateTml
    intent: Generate TML for selected DBT models
    question: How do I generate worksheet and table TML for specific DBT models?
  - id: dbtSearch
    intent: Search DBT connections
    question: Which DBT connections exist on my ThoughtSpot instance?
  - id: deleteDbtConnection
    intent: Delete a DBT connection
    question: How do I remove a DBT connection from ThoughtSpot?
  - id: updateDbtConnection
    intent: Update a DBT connection
    question: How do I change the database a DBT connection points to?
  phrasing_ops: 6
  slug: thoughtspot-dbt-api
- baseURL: https://my.thoughtspot.cloud/api/rest/2.0
  baseurl_source: declared
  description: The Email Customization API from ThoughtSpot — 6 operation(s) for email customization.
  name: ThoughtSpot Email Customization API
  phrasing_intents:
  - id: createEmailCustomization
    intent: Create a notification email customization
    question: How do I customize the notification email sent to users?
  - id: deleteEmailCustomization
    intent: Delete a notification email customization
    question: How do I remove a custom notification email template?
  - id: deleteOrgEmailCustomization
    intent: Delete an organization's email customization
    question: How do I clear the notification email template for one organization?
  - id: searchEmailCustomization
    intent: Search notification email customizations
    question: Which notification email templates are configured?
  - id: updateEmailCustomization
    intent: Update a notification email customization
    question: How do I change an existing notification email template?
  - id: validateEmailCustomization
    intent: Validate a notification email customization
    question: Does my notification email customization configuration pass validation?
  phrasing_ops: 6
  slug: thoughtspot-email-customization-api
- baseURL: https://my.thoughtspot.cloud/api/rest/2.0
  baseurl_source: declared
  description: The Groups API from ThoughtSpot — 5 operation(s) for groups.
  name: ThoughtSpot Groups API
  phrasing_intents:
  - id: createUserGroup
    intent: Create a user group
    question: How do I create a new group of users in ThoughtSpot?
  - id: deleteUserGroup
    intent: Delete a user group
    question: How do I remove a group from ThoughtSpot?
  - id: importUserGroups
    intent: Import user groups from an external source
    question: How do I bring user groups from our HR database into ThoughtSpot?
  - id: searchUserGroups
    intent: Search user groups
    question: Which groups have a given privilege or liveboard?
  - id: updateUserGroup
    intent: Update a user group
    question: How do I add users to an existing group?
  phrasing_ops: 5
  slug: thoughtspot-groups-api
- baseURL: https://my.thoughtspot.cloud/api/rest/2.0
  baseurl_source: declared
  description: The Input Tables API from ThoughtSpot — 3 operation(s) for input tables.
  name: ThoughtSpot Input Tables API
  phrasing_intents:
  - id: createInputTable
    intent: Create an input table linked to a model
    question: How do I let analysts import data into a worksheet through the UI?
  - id: deleteInputTable
    intent: Delete an input table
    question: How do I permanently remove an input table?
  - id: updateInputTable
    intent: Write rows into an input table
    question: How do I load new rows into an existing input table?
  phrasing_ops: 3
  slug: thoughtspot-input-tables-api
- baseURL: https://my.thoughtspot.cloud/api/rest/2.0
  baseurl_source: declared
  description: The Jobs API from ThoughtSpot — 1 operation(s) for jobs.
  name: ThoughtSpot Jobs API
  phrasing_intents:
  - id: searchChannelHistory
    intent: Search webhook delivery history
    question: Did my webhooks successfully deliver to a channel?
  phrasing_ops: 1
  slug: thoughtspot-jobs-api
- baseURL: https://my.thoughtspot.cloud/api/rest/2.0
  baseurl_source: declared
  description: The Log API from ThoughtSpot — 1 operation(s) for log.
  name: ThoughtSpot Log API
  phrasing_intents:
  - id: fetchLogs
    intent: Fetch security audit logs
    question: How do I pull security audit logs from ThoughtSpot?
  phrasing_ops: 1
  slug: thoughtspot-log-api
- baseURL: https://my.thoughtspot.cloud/api/rest/2.0
  baseurl_source: declared
  description: The Manual Translation API from ThoughtSpot — 4 operation(s) for manual translation.
  name: ThoughtSpot Manual Translation API
  phrasing_intents:
  - id: deleteManualTranslations
    intent: Delete all manual translations
    question: How do I wipe every manual translation from my org?
  - id: exportManualTranslations
    intent: Export manual translations as CSV
    question: Can I download all manual translations as a CSV file?
  - id: getManualTranslationBundle
    intent: Get manual translations for a locale
    question: What does a specific locale's manual translations look like?
  - id: importManualTranslations
    intent: Import manual translations from CSV
    question: How do I bulk upload translated strings?
  phrasing_ops: 4
  slug: thoughtspot-manual-translation-api
- baseURL: https://my.thoughtspot.cloud/api/rest/2.0
  baseurl_source: declared
  description: The Metadata API from ThoughtSpot — 16 operation(s) for metadata.
  name: ThoughtSpot Metadata API
  phrasing_intents:
  - id: convertWorksheetToModel
    intent: Convert worksheets to models
    question: How do I turn a worksheet into a model?
  - id: copyObject
    intent: Copy an Answer or Liveboard
    question: How do I duplicate an Answer or Liveboard?
  - id: deleteMetadata
    intent: Delete metadata objects
    question: How do I remove an Answer or Liveboard from ThoughtSpot?
  - id: exportMetadataTML
    intent: Export metadata as TML
    question: How do I export an Answer or Liveboard as TML?
  - id: exportMetadataTMLBatched
    intent: Export user, group and role metadata as TML
    question: How do I export all users and their roles as ThoughtSpot Metadata Language?
  - id: fetchAnswerSqlQuery
    intent: Get the SQL behind an Answer
    question: What SQL query does an Answer run?
  - id: fetchAsyncImportTaskStatus
    intent: Check a TML import task
    question: Has my TML import finished?
  - id: fetchLiveboardSqlQuery
    intent: Get the SQL behind a Liveboard
    question: What SQL queries power a Liveboard and its visualizations?
  phrasing_ops: 16
  slug: thoughtspot-metadata-api
- baseURL: https://my.thoughtspot.cloud/api/rest/2.0
  baseurl_source: declared
  description: The Orgs API from ThoughtSpot — 4 operation(s) for orgs.
  name: ThoughtSpot Orgs API
  phrasing_intents:
  - id: createOrg
    intent: Create an organization
    question: How do I create a new organization in ThoughtSpot?
  - id: deleteOrg
    intent: Delete an organization
    question: How do I delete an organization and everything in it?
  - id: searchOrgs
    intent: Search organizations
    question: Which organizations are configured in my cluster?
  - id: updateOrg
    intent: Update an organization
    question: How do I rename an organization?
  phrasing_ops: 4
  slug: thoughtspot-orgs-api
- baseURL: https://my.thoughtspot.cloud/api/rest/2.0
  baseurl_source: declared
  description: The Reports API from ThoughtSpot — 2 operation(s) for reports.
  name: ThoughtSpot Reports API
  phrasing_intents:
  - id: exportAnswerReport
    intent: Export an Answer as a file
    question: How do I download the data behind an Answer as CSV or PDF?
  - id: exportLiveboardReport
    intent: Export a Liveboard as a file
    question: How do I export a Liveboard's visualizations to PDF or PNG?
  phrasing_ops: 2
  slug: thoughtspot-reports-api
- baseURL: https://my.thoughtspot.cloud/api/rest/2.0
  baseurl_source: declared
  description: The Roles API from ThoughtSpot — 4 operation(s) for roles.
  name: ThoughtSpot Roles API
  phrasing_intents:
  - id: createRole
    intent: Create a role
    question: How do I create a new role with a set of privileges?
  - id: deleteRole
    intent: Delete a role
    question: How do I delete a role I no longer need?
  - id: searchRoles
    intent: Search roles
    question: Which roles have a given privilege?
  - id: updateRole
    intent: Update a role
    question: How do I change the privileges on an existing role?
  phrasing_ops: 4
  slug: thoughtspot-roles-api
- baseURL: https://my.thoughtspot.cloud/api/rest/2.0
  baseurl_source: declared
  description: The Schedules API from ThoughtSpot — 4 operation(s) for schedules.
  name: ThoughtSpot Schedules API
  phrasing_intents:
  - id: createSchedule
    intent: Schedule a Liveboard export
    question: How do I email a Liveboard as a PDF every week?
  - id: deleteSchedule
    intent: Delete a Liveboard schedule
    question: How do I stop a scheduled Liveboard export?
  - id: searchSchedules
    intent: List Liveboard schedules
    question: Which Liveboards are scheduled to export?
  - id: updateSchedule
    intent: Update a Liveboard schedule
    question: How do I change the frequency of an existing Liveboard schedule?
  phrasing_ops: 4
  slug: thoughtspot-schedules-api
- baseURL: https://my.thoughtspot.cloud/api/rest/2.0
  baseurl_source: declared
  description: The Security API from ThoughtSpot — 10 operation(s) for security.
  name: ThoughtSpot Security API
  phrasing_intents:
  - id: assignChangeAuthor
    intent: Transfer ownership of metadata objects
    question: How do I hand over ownership of a Liveboard or answer to another user?
  - id: fetchColumnSecurityRules
    intent: Get column-level security rules
    question: Which columns on a table are secured and who can see them?
  - id: fetchObjectPrivileges
    intent: List object-level privileges on metadata
    question: What object-level privileges do certain users or groups hold?
  - id: fetchPermissionsOfPrincipals
    intent: List what a user or group can access
    question: Which metadata objects can a particular user or group view?
  - id: fetchPermissionsOnMetadata
    intent: List who has access to a metadata object
    question: Who has access to a Liveboard or answer, and with what permissions?
  - id: manageObjectPrivilege
    intent: Add or remove object-level privileges
    question: How do I grant or revoke object-level privileges on logical tables?
  - id: publishMetadata
    intent: Publish metadata across organizations
    question: How do I share a Liveboard or answer across my tenant organizations?
  - id: shareMetadata
    intent: Share metadata with users or groups
    question: How do I share a Liveboard with a colleague by email?
  phrasing_ops: 10
  slug: thoughtspot-security-api
- baseURL: https://my.thoughtspot.cloud/api/rest/2.0
  baseurl_source: declared
  description: The Semantic Integrations API from ThoughtSpot — 4 operation(s) for semantic integrations.
  name: ThoughtSpot Semantic Integrations API
  phrasing_intents:
  - id: createSemanticIntegration
    intent: Create a semantic integration from a CDW view
    question: How do I import a semantic view from Snowflake into ThoughtSpot as a semantic integration?
  - id: deleteSemanticIntegration
    intent: Delete a semantic integration and its model
    question: How do I remove a semantic integration and its ThoughtSpot model?
  - id: importSemanticIntegration
    intent: Refresh an existing semantic integration from its CDW source
    question: How do I pull the latest changes from a CDW semantic view back into an existing semantic integration?
  - id: searchSemanticIntegrations
    intent: Search semantic integrations
    question: Which semantic integrations exist in my organization?
  phrasing_ops: 4
  slug: thoughtspot-semantic-integrations-api
- baseURL: https://my.thoughtspot.cloud/api/rest/2.0
  baseurl_source: declared
  description: The Style Customization API from ThoughtSpot — 7 operation(s) for style customization.
  name: ThoughtSpot Style Customization API
  phrasing_intents:
  - id: deleteStyleFonts
    intent: Delete custom fonts from the style library
    question: How do I remove fonts I no longer use from the cluster or org style library?
  - id: exportStyleLogos
    intent: Download the active style logos as a ZIP
    question: Can I download the default and wide logos for my org as a ZIP?
  - id: searchStyleCustomizations
    intent: Get cluster or org style preferences
    question: What navigation color and chart palette are set at the cluster level?
  - id: searchStyleFonts
    intent: Search custom fonts in the style library
    question: Which custom fonts are available in my org's font library?
  - id: updateStyleCustomization
    intent: Update style preferences for org or cluster
    question: How do I change the chart color palette for my org?
  - id: updateStyleFont
    intent: Rename or recolor an existing font
    question: Can I change the display name of a font I already uploaded?
  - id: uploadStyleFont
    intent: Upload a custom font to the style library
    question: How do I add a custom font to the cluster or org style library?
  phrasing_ops: 7
  slug: thoughtspot-style-customization-api
- baseURL: https://my.thoughtspot.cloud/api/rest/2.0
  baseurl_source: declared
  description: The System API from ThoughtSpot — 9 operation(s) for system.
  name: ThoughtSpot System API
  phrasing_intents:
  - id: configureCommunicationChannelPreferences
    intent: Configure communication channel preferences
    question: How do I set up email or webhook preferences for my ThoughtSpot instance?
  - id: configureSecuritySettings
    intent: Configure security settings
    question: How do I change the CORS allowlist for my instance?
  - id: getSystemConfig
    intent: Get the cluster configuration
    question: What configuration settings are applied on my cluster?
  - id: getSystemInformation
    intent: Get system information
    question: What release version and locale is my cluster on?
  - id: getSystemOverrideInfo
    intent: List configuration overrides
    question: Which configuration overrides are applied on the cluster?
  - id: searchCommunicationChannelPreferences
    intent: Search communication channel preferences
    question: What communication preferences are set for my instance?
  - id: searchSecuritySettings
    intent: Search security settings
    question: What CORS and CSP settings are configured for my instance?
  - id: updateSystemConfig
    intent: Update the cluster configuration
    question: How do I change a cluster configuration setting?
  phrasing_ops: 9
  slug: thoughtspot-system-api
- baseURL: https://my.thoughtspot.cloud/api/rest/2.0
  baseurl_source: declared
  description: The Tags API from ThoughtSpot — 6 operation(s) for tags.
  name: ThoughtSpot Tags API
  phrasing_intents:
  - id: assignTag
    intent: Tag a Liveboard, Answer, Table or Worksheet
    question: How do I tag a worksheet or answer with a subject-area label?
  - id: createTag
    intent: Create a tag
    question: How do I create a new tag like Sales or HR?
  - id: deleteTag
    intent: Delete a tag
    question: How do I remove a tag I no longer use?
  - id: searchTags
    intent: Search tags
    question: What tags exist in my ThoughtSpot instance?
  - id: unassignTag
    intent: Remove tags from a Liveboard, Answer, Table or Worksheet
    question: How do I take a tag off a worksheet I already labeled?
  - id: updateTag
    intent: Rename or recolor a tag
    question: How do I rename an existing tag?
  phrasing_ops: 6
  slug: thoughtspot-tags-api
- baseURL: https://my.thoughtspot.cloud/api/rest/2.0
  baseurl_source: declared
  description: The Users API from ThoughtSpot — 10 operation(s) for users.
  name: ThoughtSpot Users API
  phrasing_intents:
  - id: activateUser
    intent: Reactivate a deactivated user account
    question: How do I reactivate a user whose account was deactivated?
  - id: changeUserPassword
    intent: Change a user's own password
    question: How do I change my own password?
  - id: createUser
    intent: Create a user account
    question: How do I provision a new user with an email and password?
  - id: deactivateUser
    intent: Deactivate a user account
    question: How do I deactivate a user account?
  - id: deleteUser
    intent: Delete a user
    question: How do I permanently remove a user from ThoughtSpot?
  - id: forceLogoutUsers
    intent: Force users to log out of their sessions
    question: How do I force all users to log out of their sessions?
  - id: importUsers
    intent: Import users from an external database
    question: How do I bulk import users from an external database?
  - id: resetUserPassword
    intent: Reset a user's password
    question: How do I reset a user's password as an admin?
  phrasing_ops: 10
  slug: thoughtspot-users-api
- baseURL: https://my.thoughtspot.cloud/api/rest/2.0
  baseurl_source: declared
  description: The Variable API from ThoughtSpot — 7 operation(s) for variable.
  name: ThoughtSpot Variable API
  phrasing_intents:
  - id: createVariable
    intent: Create a variable for parameterizing metadata
    question: How do I create a variable that can parameterize metadata objects?
  - id: deleteVariable
    intent: Delete a single variable (deprecated)
    question: Can I still delete one variable by its name using the older endpoint?
  - id: deleteVariables
    intent: Delete several variables at once
    question: How do I delete multiple variables in one call?
  - id: putVariableValues
    intent: Update values of one variable
    question: How do I add or replace values on a single variable?
  - id: searchVariables
    intent: Search variables
    question: Which variables exist in ThoughtSpot?
  - id: updateVariable
    intent: Rename a variable
    question: How do I rename an existing variable?
  - id: updateVariableValues
    intent: Update values of several variables (deprecated)
    question: Can I still update values for many variables at once with the older endpoint?
  phrasing_ops: 7
  slug: thoughtspot-variable-api
- baseURL: https://my.thoughtspot.cloud/api/rest/2.0
  baseurl_source: declared
  description: The Version Control API from ThoughtSpot — 9 operation(s) for version control.
  name: ThoughtSpot Version Control API
  phrasing_intents:
  - id: commitBranch
    intent: Commit metadata changes to Git
    question: How do I push my ThoughtSpot object changes to the Git branch?
  - id: createConfig
    intent: Connect ThoughtSpot to a Git repo
    question: How do I connect my ThoughtSpot instance to a Git repository?
  - id: deleteConfig
    intent: Delete the Git repository version control config
    question: How do I remove the Git repository configuration from ThoughtSpot?
  - id: deployCommit
    intent: Deploy a Git commit to ThoughtSpot
    question: How do I deploy a Git commit to my ThoughtSpot instance?
  - id: revertCommit
    intent: Revert to a previous Git commit
    question: How do I undo a Git commit on my ThoughtSpot instance?
  - id: searchCommits
    intent: Search commit history for an object
    question: Who changed a particular view or table in Git, and when?
  - id: searchConfig
    intent: List Git repository connections
    question: Which Git repositories are connected to my ThoughtSpot instance?
  - id: updateConfig
    intent: Update Git repository settings
    question: How do I change the access token on an existing Git connection?
  phrasing_ops: 9
  slug: thoughtspot-version-control-api
- baseURL: https://my.thoughtspot.cloud/api/rest/2.0
  baseurl_source: declared
  description: The Webhooks API from ThoughtSpot — 5 operation(s) for webhooks.
  name: ThoughtSpot Webhooks API
  phrasing_intents:
  - id: createWebhookConfiguration
    intent: Create a webhook configuration
    question: How do I get ThoughtSpot notifications sent to my endpoint when certain events happen?
  - id: deleteWebhookConfigurations
    intent: Delete webhook configurations
    question: How do I stop receiving webhooks by removing their configuration?
  - id: getWebhookStorageConfig
    intent: Get webhook storage configuration
    question: What IAM identity do I need to configure customer-managed storage for webhooks?
  - id: searchWebhookConfigurations
    intent: Search webhook configurations
    question: Which webhooks are configured for a particular event type?
  - id: updateWebhookConfiguration
    intent: Update a webhook configuration
    question: How do I change the URL or events of an existing webhook?
  phrasing_ops: 5
  slug: thoughtspot-webhooks-api
artifact_total: 156
asyncapis:
- description: ''
  name: Thoughtspot Webhooks
  slug: thoughtspot-webhooks
collections:
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl API
  slug: postman-thoughtspot-10-1-0-cl-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl 10.10.0.cl API
  slug: postman-thoughtspot-10-10-0-cl-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl 10.12.0.cl API
  slug: postman-thoughtspot-10-12-0-cl-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl 10.13.0.cl API
  slug: postman-thoughtspot-10-13-0-cl-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl 10.14.0.cl API
  slug: postman-thoughtspot-10-14-0-cl-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl 10.15.0.cl API
  slug: postman-thoughtspot-10-15-0-cl-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl 10.3.0.cl API
  slug: postman-thoughtspot-10-3-0-cl-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl 10.4.0.cl API
  slug: postman-thoughtspot-10-4-0-cl-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl 10.6.0.cl API
  slug: postman-thoughtspot-10-6-0-cl-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl 10.7.0.cl API
  slug: postman-thoughtspot-10-7-0-cl-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl 10.8.0.cl API
  slug: postman-thoughtspot-10-8-0-cl-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl 10.9.0.cl API
  slug: postman-thoughtspot-10-9-0-cl-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl 26.2.0.cl API
  slug: postman-thoughtspot-26-2-0-cl-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl 26.3.0.cl API
  slug: postman-thoughtspot-26-3-0-cl-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl 26.4.0.cl API
  slug: postman-thoughtspot-26-4-0-cl-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl 26.5.0.cl API
  slug: postman-thoughtspot-26-5-0-cl-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl 26.6.0.cl API
  slug: postman-thoughtspot-26-6-0-cl-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl 26.7.0.cl API
  slug: postman-thoughtspot-26-7-0-cl-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl 26.8.0.cl API
  slug: postman-thoughtspot-26-8-0-cl-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl 26.9.0.cl API
  slug: postman-thoughtspot-26-9-0-cl-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl 9.0.0.cl API
  slug: postman-thoughtspot-9-0-0-cl-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl 9.12.0.cl API
  slug: postman-thoughtspot-9-12-0-cl-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl 9.2.0.cl API
  slug: postman-thoughtspot-9-2-0-cl-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl 9.4.0.cl API
  slug: postman-thoughtspot-9-4-0-cl-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl 9.5.0.cl API
  slug: postman-thoughtspot-9-5-0-cl-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl 9.6.0.cl API
  slug: postman-thoughtspot-9-6-0-cl-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl 9.7.0.cl API
  slug: postman-thoughtspot-9-7-0-cl-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl 9.9.0.cl API
  slug: postman-thoughtspot-9-9-0-cl-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl AI API
  slug: postman-thoughtspot-ai-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl Authentication API
  slug: postman-thoughtspot-authentication-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl Collections API
  slug: postman-thoughtspot-collections-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl Connection Configurations API
  slug: postman-thoughtspot-connection-configurations-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl Connections API
  slug: postman-thoughtspot-connections-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl Custom Action API
  slug: postman-thoughtspot-custom-action-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl Custom Calendars API
  slug: postman-thoughtspot-custom-calendars-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl Data API
  slug: postman-thoughtspot-data-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl DBT API
  slug: postman-thoughtspot-dbt-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl Email Customization API
  slug: postman-thoughtspot-email-customization-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl Groups API
  slug: postman-thoughtspot-groups-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl Input Tables API
  slug: postman-thoughtspot-input-tables-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl Jobs API
  slug: postman-thoughtspot-jobs-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl Log API
  slug: postman-thoughtspot-log-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl Manual Translation API
  slug: postman-thoughtspot-manual-translation-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl Metadata API
  slug: postman-thoughtspot-metadata-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl Orgs API
  slug: postman-thoughtspot-orgs-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl Reports API
  slug: postman-thoughtspot-reports-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl Roles API
  slug: postman-thoughtspot-roles-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl Schedules API
  slug: postman-thoughtspot-schedules-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl Security API
  slug: postman-thoughtspot-security-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl Semantic Integrations API
  slug: postman-thoughtspot-semantic-integrations-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl Style Customization API
  slug: postman-thoughtspot-style-customization-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl System API
  slug: postman-thoughtspot-system-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl Tags API
  slug: postman-thoughtspot-tags-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl Users API
  slug: postman-thoughtspot-users-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl Variable API
  slug: postman-thoughtspot-variable-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl Version Control API
  slug: postman-thoughtspot-version-control-api
- collection_type: postman
  name: ThoughtSpot Public REST 10.1.0.cl Webhooks API
  slug: postman-thoughtspot-webhooks-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl API
  slug: open-thoughtspot-10-1-0-cl-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl 10.10.0.cl API
  slug: open-thoughtspot-10-10-0-cl-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl 10.12.0.cl API
  slug: open-thoughtspot-10-12-0-cl-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl 10.13.0.cl API
  slug: open-thoughtspot-10-13-0-cl-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl 10.14.0.cl API
  slug: open-thoughtspot-10-14-0-cl-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl 10.15.0.cl API
  slug: open-thoughtspot-10-15-0-cl-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl 10.3.0.cl API
  slug: open-thoughtspot-10-3-0-cl-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl 10.4.0.cl API
  slug: open-thoughtspot-10-4-0-cl-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl 10.6.0.cl API
  slug: open-thoughtspot-10-6-0-cl-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl 10.7.0.cl API
  slug: open-thoughtspot-10-7-0-cl-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl 10.8.0.cl API
  slug: open-thoughtspot-10-8-0-cl-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl 10.9.0.cl API
  slug: open-thoughtspot-10-9-0-cl-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl 26.2.0.cl API
  slug: open-thoughtspot-26-2-0-cl-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl 26.3.0.cl API
  slug: open-thoughtspot-26-3-0-cl-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl 26.4.0.cl API
  slug: open-thoughtspot-26-4-0-cl-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl 26.5.0.cl API
  slug: open-thoughtspot-26-5-0-cl-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl 26.6.0.cl API
  slug: open-thoughtspot-26-6-0-cl-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl 26.7.0.cl API
  slug: open-thoughtspot-26-7-0-cl-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl 26.8.0.cl API
  slug: open-thoughtspot-26-8-0-cl-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl 26.9.0.cl API
  slug: open-thoughtspot-26-9-0-cl-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl 9.0.0.cl API
  slug: open-thoughtspot-9-0-0-cl-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl 9.12.0.cl API
  slug: open-thoughtspot-9-12-0-cl-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl 9.2.0.cl API
  slug: open-thoughtspot-9-2-0-cl-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl 9.4.0.cl API
  slug: open-thoughtspot-9-4-0-cl-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl 9.5.0.cl API
  slug: open-thoughtspot-9-5-0-cl-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl 9.6.0.cl API
  slug: open-thoughtspot-9-6-0-cl-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl 9.7.0.cl API
  slug: open-thoughtspot-9-7-0-cl-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl 9.9.0.cl API
  slug: open-thoughtspot-9-9-0-cl-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl AI API
  slug: open-thoughtspot-ai-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl Authentication API
  slug: open-thoughtspot-authentication-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl Collections API
  slug: open-thoughtspot-collections-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl Connection Configurations API
  slug: open-thoughtspot-connection-configurations-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl Connections API
  slug: open-thoughtspot-connections-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl Custom Action API
  slug: open-thoughtspot-custom-action-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl Custom Calendars API
  slug: open-thoughtspot-custom-calendars-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl Data API
  slug: open-thoughtspot-data-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl DBT API
  slug: open-thoughtspot-dbt-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl Email Customization API
  slug: open-thoughtspot-email-customization-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl Groups API
  slug: open-thoughtspot-groups-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl Input Tables API
  slug: open-thoughtspot-input-tables-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl Jobs API
  slug: open-thoughtspot-jobs-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl Log API
  slug: open-thoughtspot-log-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl Manual Translation API
  slug: open-thoughtspot-manual-translation-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl Metadata API
  slug: open-thoughtspot-metadata-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl Orgs API
  slug: open-thoughtspot-orgs-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl Reports API
  slug: open-thoughtspot-reports-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl Roles API
  slug: open-thoughtspot-roles-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl Schedules API
  slug: open-thoughtspot-schedules-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl Security API
  slug: open-thoughtspot-security-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl Semantic Integrations API
  slug: open-thoughtspot-semantic-integrations-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl Style Customization API
  slug: open-thoughtspot-style-customization-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl System API
  slug: open-thoughtspot-system-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl Tags API
  slug: open-thoughtspot-tags-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl Users API
  slug: open-thoughtspot-users-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl Variable API
  slug: open-thoughtspot-variable-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl Version Control API
  slug: open-thoughtspot-version-control-api
- collection_type: open
  name: ThoughtSpot Public REST 10.1.0.cl Webhooks API
  slug: open-thoughtspot-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/thoughtspot/plans/thoughtspot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thoughtspot-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.thoughtspot.com/rss.xml
- group: other
  href: https://artifacts.apis.io/thoughtspot/capabilities/thoughtspot-capability-edges.yml
  title: ThoughtSpot Business Capability Map
  type: CapabilityMap
  url: capabilities/thoughtspot-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/thoughtspot/overlays/thoughtspot-rest-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/thoughtspot-rest-v2-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/thoughtspot/overview
- group: auth
  href: https://artifacts.apis.io/thoughtspot/security/thoughtspot-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/thoughtspot-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.thoughtspot.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.thoughtspot.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.thoughtspot.com
- group: docs
  title: ''
  type: APIReference
  url: https://developers.thoughtspot.com/docs/rest-apiv2-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.thoughtspot.com/docs/rest-api-getstarted
- group: company
  title: ''
  type: Blog
  url: https://www.thoughtspot.com/blog
- group: operate
  title: ''
  type: Support
  url: https://community.thoughtspot.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thoughtspot
- group: commercial
  title: ''
  type: Pricing
  url: https://www.thoughtspot.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.thoughtspot.com/trial
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thoughtspot.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thoughtspot.com/privacy-statement
- group: auth
  title: ''
  type: Compliance
  url: https://trust.thoughtspot.com
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/thoughtspot
- group: build
  href: https://artifacts.apis.io/thoughtspot/packages/thoughtspot-packages.yml
  title: ''
  type: Packages
  url: packages/thoughtspot-packages.yml
- group: build
  href: https://artifacts.apis.io/thoughtspot/packages/thoughtspot-packages.yml
  title: ''
  type: SDKs
  url: packages/thoughtspot-packages.yml
- group: agent
  href: https://artifacts.apis.io/thoughtspot/mcp/thoughtspot-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/thoughtspot-mcp.yml
- group: agent
  href: https://artifacts.apis.io/thoughtspot/llms/thoughtspot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thoughtspot-llms.txt
- group: agent
  href: https://artifacts.apis.io/thoughtspot/well-known/thoughtspot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thoughtspot-well-known.yml
- group: auth
  href: https://artifacts.apis.io/thoughtspot/authentication/thoughtspot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thoughtspot-authentication.yml
- group: design
  href: https://artifacts.apis.io/thoughtspot/conventions/thoughtspot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/thoughtspot-conventions.yml
- group: design
  href: https://artifacts.apis.io/thoughtspot/conventions/thoughtspot-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/thoughtspot-conventions.yml
- group: operate
  href: https://artifacts.apis.io/thoughtspot/changelog/thoughtspot-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/thoughtspot-changelog.yml
- group: design
  href: https://artifacts.apis.io/thoughtspot/lifecycle/thoughtspot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/thoughtspot-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://thoughtspot.statuspage.io/
- group: build
  href: https://artifacts.apis.io/thoughtspot/cli/thoughtspot-cli.yml
  title: ''
  type: CLI
  url: cli/thoughtspot-cli.yml
- group: design
  href: https://artifacts.apis.io/thoughtspot/components/thoughtspot-components.yml
  title: ''
  type: Components
  url: components/thoughtspot-components.yml
- group: auth
  href: https://artifacts.apis.io/thoughtspot/security/thoughtspot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thoughtspot-domain-security.yml
- group: design
  href: https://artifacts.apis.io/thoughtspot/asyncapi/thoughtspot-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/thoughtspot-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/thoughtspot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/thoughtspot/terms/thoughtspot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thoughtspot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thoughtspot/privacy/thoughtspot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/thoughtspot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/thoughtspot/compliance/thoughtspot-compliance.yml
  title: ''
  type: Attestations
  url: compliance/thoughtspot-compliance.yml
- group: other
  href: https://artifacts.apis.io/thoughtspot/eligibility/thoughtspot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/thoughtspot-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/thoughtspot/ai-preferences/thoughtspot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/thoughtspot-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/thoughtspot/data-license/thoughtspot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/thoughtspot-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/thoughtspot/thoughtspot-agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/thoughtspot/spottercode-mcp-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/thoughtspot/mcp-server
created: '2026-07-17'
description: ThoughtSpot is an agentic analytics and business intelligence platform that turns data into decisions using AI agents (Spotter), Search, automated insights, and embedded analytics. The ThoughtSpot Public REST API v2.0 exposes 191 operations across authentication, users, groups, roles, orgs, metadata (Liveboards, Answers, Models, Tables), search and data, AI/Spotter agents and conversations, connections, custom actions, webhooks, schedules, version control (Git/TML), security and sharing, tags, collections, and system administration. Developers also embed ThoughtSpot with the Visual Embed SDK, build custom charts with the Chart SDK, and connect agents through an official hosted MCP server. This profile was enriched by the API Evangelist pipeline from ThoughtSpot's public developer surface (developers.thoughtspot.com, docs.thoughtspot.com, the thoughtspot GitHub org, npm, and PyPI).
finops:
- has_sources: true
  method: derived
  name: ThoughtSpot Finops
  primary_unit: user
  service_category: ''
  slug: thoughtspot-finops
  template: false
image: https://raw.githubusercontent.com/thoughtspot/visual-embed-sdk/main/static/doc-images/images/TS-Logo-black-no-bg.svg
layout: provider
mcp_servers:
- description: Remote MCP server at agent.thoughtspot.app over HTTP; 4 tools listed.
  name: ThoughtSpot
  slug: thoughtspot
modified: '2026-10-06'
name: ThoughtSpot
nav: Providers
network: true
overview: 'ThoughtSpot publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including AI API, Authentication API, Collections API, and 26 more. Tagged areas include Company, Enterprise Software, Analytics, Business Intelligence, and Data.


  The ThoughtSpot catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ThoughtSpot''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 38 more developer resources.'
plans:
- name: ThoughtSpot Plans Pricing
  plan_count: 6
  slug: thoughtspot-plans-pricing
- name: ThoughtSpot Price Estimates
  plan_count: 0
  slug: thoughtspot-price-estimates
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: ThoughtSpot API Rules
  rule_count: 55
  severity_counts:
    error: 37
    hint: 0
    info: 3
    warn: 15
  slug: thoughtspot-rules
score:
  band: exemplar
  composite: 67.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 15.1
      score: 25.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 65.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.75
  coverage:
    artifact_dirs: 43
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 31.8
    contract_quality: 55.6
    developer_ergonomics: 76.2
    discoverability: 75.0
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 67.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 29
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/thoughtspot/thoughtspot-2026-08-17T082344.png
security:
- kind: authentication
  name: ThoughtSpot Authentication
  slug: thoughtspot-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ThoughtSpot Domain Security
  slug: thoughtspot-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: ThoughtSpot Trust Center
  slug: thoughtspot-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 3
skills:
- name: Ask ThoughtSpot Spotter a data question
  slug: thoughtspot-ask-spotter
  url: https://artifacts.apis.io/thoughtspot/skills/thoughtspot-ask-spotter.md
- name: Provision ThoughtSpot users and groups
  slug: thoughtspot-provision-users
  url: https://artifacts.apis.io/thoughtspot/skills/thoughtspot-provision-users.md
- name: Export and import ThoughtSpot content as TML
  slug: thoughtspot-tml-version-control
  url: https://artifacts.apis.io/thoughtspot/skills/thoughtspot-tml-version-control.md
slug: thoughtspot
tags:
- Company
- Enterprise Software
- Analytics
- Business Intelligence
- Data
- Embedded Analytics
- Artificial Intelligence
- Agents
- REST API
website: https://www.thoughtspot.com
---
