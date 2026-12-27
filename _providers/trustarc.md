---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 129
  human_in_the_loop: 14
  name: TrustArc Agentic Access
  operation_count: 276
  slug: trustarc-agentic-access
  summary_line: 276 operations · 129 acting · 14 human-in-the-loop
api_count: 1
apis:
- description: Manage the website inventory of a Cookie Consent Manager instance and queue tracker scans. Version v1.0, released 2025-04-23, with a published versioning policy (URI versioning, 12-month support for s
  name: TrustArc Cookie Consent Manager External API
  slug: trustarc-cookie-consent-manager-external-api
- description: Create, label, search and close data subject requests (DSR/DSAR) in Individual Rights Manager, and register callbacks for request status changes. Request bodies are keyed by per-form field IDs discove
  name: TrustArc Individual Rights Manager External API
  slug: trustarc-individual-rights-manager-external-api
- description: Read and write consent records, consent forms, data subjects and their callbacks in Consent & Preference Manager, with a matching EU data-residency deployment at cpm.trustarc.eu. Exposes external cons
  name: TrustArc Consent & Preference Manager External API
  slug: trustarc-consent-preference-manager-external-api
- description: Synchronize the privacy data inventory — Business Processes, IT Systems, Company Affiliates and Third Parties — between a customer system of record and TrustArc's Data Mapping & Risk Manager. Every re
  name: TrustArc Data Mapping Hub External Integration API
  slug: trustarc-data-mapping-hub-external-integration-api
- description: Pull consent analytics out of Cookie Consent Manager — analytics reports, consent locations and GDPR reports, in JSON and CSV. Version 1.4 of the guide, last updated 2026-01-07. Auth server login.trus
  name: TrustArc Cookie Consent Manager Reporting API
  slug: trustarc-cookie-consent-manager-reporting-api
- description: Create Assessment Manager projects (PIA/DPIA/TIA) programmatically over a RESTful surface, plus an external-integration project answer endpoint and packaged Salesforce and ServiceNow connectors. Docum
  name: TrustArc Assessment Manager API
  slug: trustarc-assessment-manager-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Accounts API from TrustArc — 14 operation(s) for accounts.
  name: TrustArc Accounts API
  phrasing_intents:
  - id: get_12
    intent: Get an account
    question: How do I look up an account by its ID?
  - id: update_11
    intent: Update an account's details
    question: How do I change an account's legal name?
  - id: delete_10
    intent: Delete an account
    question: How do I delete an account?
  - id: list_12
    intent: List accounts
    question: Which accounts are set up in Guardian?
  - id: create_12
    intent: Create an account
    question: How do I create a new account?
  - id: uploadStatus
    intent: Check a user upload status
    question: Has the user upload for an account finished?
  - id: uploadUsers
    intent: Upload users to an account
    question: How do I bulk import users into an account?
  - id: tasks
    intent: Run a task on an account
    question: How do I trigger a task on an account?
  phrasing_ops: 18
  slug: trustarc-accounts-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Accounts-CustomMetaTags API from TrustArc — 7 operation(s) for accounts-custommetatags.
  name: TrustArc Accounts Custom Meta Tags API
  phrasing_intents:
  - id: get_16
    intent: Get a custom meta tag
    question: What is the name and display name of a custom meta tag?
  - id: update_16
    intent: Update a custom meta tag
    question: How do I rename a custom meta tag?
  - id: delete_14
    intent: Delete a custom meta tag
    question: How do I remove a custom meta tag?
  - id: create_17
    intent: Create a custom meta tag
    question: How do I add a new custom meta tag?
  - id: uploadMetaTags
    intent: Upload values for a custom meta tag
    question: How do I bulk load values into a custom meta tag?
  - id: list_30
    intent: List custom meta tags on an account
    question: Which custom meta tags exist on an account?
  - id: getValues
    intent: Get the values of a custom meta tag
    question: What values are stored in a custom meta tag?
  - id: tags
    intent: List tags used in a custom meta tag
    question: Which tags are used in a custom meta tag?
  phrasing_ops: 9
  slug: trustarc-accounts-custommetatags-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Accounts-Extension API from TrustArc — 6 operation(s) for accounts-extension.
  name: TrustArc Accounts Extension API
  phrasing_intents:
  - id: get_14
    intent: Get an account's extension data
    question: What does the extension object contain for an account?
  - id: upsert
    intent: Upsert an account's extension data
    question: How do I create or update an account's extension data?
  - id: getAccountLicense
    intent: Get an account's license for a client
    question: What license is assigned to a client in an account?
  - id: updateAccountLicense
    intent: Update an account's license for a client
    question: How do I change the license assigned to a client in an account?
  - id: runFilePuller
    intent: Run the file puller for an account
    question: How do I trigger the file puller for an account?
  - id: getSSOInfo
    intent: Get SSO info for an account
    question: What SSO settings does an account have?
  - id: get_26
    intent: List accounts with uploads
    question: Which accounts have uploads enabled?
  - id: list_33
    intent: List account extension records
    question: Which accounts have extension data?
  phrasing_ops: 8
  slug: trustarc-accounts-extension-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Accounts-fieldtypes API from TrustArc — 3 operation(s) for accounts-fieldtypes.
  name: TrustArc Accounts Fieldtypes API
  phrasing_intents:
  - id: list_21
    intent: List industry types
    question: What industry types can I choose from for a business?
  - id: list_25
    intent: List business types
    question: What business types can I select when creating an account?
  - id: list_26
    intent: List account statuses
    question: What account statuses can an account have?
  phrasing_ops: 3
  slug: trustarc-accounts-fieldtypes-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Accounts-MetaTags API from TrustArc — 3 operation(s) for accounts-metatags.
  name: TrustArc Accounts Meta Tags API
  phrasing_intents:
  - id: update_14
    intent: Update a meta tag on an account
    question: How do I rename a meta tag on an account?
  - id: delete_12
    intent: Delete a meta tag from an account
    question: How do I remove a meta tag from an account?
  - id: create_15
    intent: Add a meta tag to an account
    question: How do I add a new meta tag to an account?
  - id: list_29
    intent: List an account's meta tags
    question: Which meta tags are set on an account?
  phrasing_ops: 4
  slug: trustarc-accounts-metatags-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Accounts-OrganizationalStructure API from TrustArc — 6 operation(s) for accounts-organizationalstructure.
  name: TrustArc Accounts Organizational Structure API
  phrasing_intents:
  - id: update_12
    intent: Update an account's organizational structure
    question: How do I set the root of an account's org structure?
  - id: read
    intent: Read an account's organizational structure
    question: What does an account's org structure look like?
  - id: findRoot
    intent: Find the root of an account's org structure
    question: Which node is the root of an account's organizational hierarchy?
  - id: findParentHierarchy
    intent: Find the parent hierarchy of an org group
    question: How do I walk up the organizational tree from a group?
  - id: retrieveSingleOrganizationalGroup
    intent: Get one organizational group
    question: What are the details of a single org group?
  - id: listChildren
    intent: List the children of an org group
    question: Which groups sit under a given org group?
  phrasing_ops: 6
  slug: trustarc-accounts-organizationalstructure-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Accounts-PickTags API from TrustArc — 4 operation(s) for accounts-picktags.
  name: TrustArc Accounts Pick Tags API
  phrasing_intents:
  - id: get_6
    intent: Get a pick tag
    question: How do I look up one pick tag by its ID?
  - id: update_5
    intent: Replace a pick tag
    question: How do I overwrite a pick tag's values?
  - id: delete_4
    intent: Delete a pick tag
    question: Can I remove a tag a user picked?
  - id: patch_1
    intent: Change a pick tag's values
    question: How do I change just the values of a pick tag?
  - id: list_5
    intent: List pick tags
    question: Which pick tags exist in an account?
  - id: create_5
    intent: Create a pick tag
    question: How do I create a new pick tag?
  - id: upload_1
    intent: Upload pick tags from a file
    question: How do I bulk upload pick tags from a file?
  - id: values
    intent: List a pick tag's values
    question: What values does a pick tag have?
  phrasing_ops: 8
  slug: trustarc-accounts-picktags-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Accounts-Prefaces API from TrustArc — 3 operation(s) for accounts-prefaces.
  name: TrustArc Accounts Prefaces API
  phrasing_intents:
  - id: get_13
    intent: Get a preface on an account
    question: How do I read one preface from an account?
  - id: update_13
    intent: Enable or disable a preface
    question: How do I turn a preface on or off?
  - id: delete_11
    intent: Delete a preface
    question: How do I remove a preface from an account?
  - id: listByAccount
    intent: List an account's prefaces
    question: What prefaces are on an account?
  - id: create_14
    intent: Create a preface on an account
    question: How do I add a new preface to an account?
  - id: list_32
    intent: List prefaces across accounts
    question: Which prefaces exist across all accounts?
  phrasing_ops: 6
  slug: trustarc-accounts-prefaces-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Accounts-ReportConfigs API from TrustArc — 3 operation(s) for accounts-reportconfigs.
  name: TrustArc Accounts Report Configs API
  phrasing_intents:
  - id: get_15
    intent: Get a report config
    question: How do I read one report configuration for an account?
  - id: update_15
    intent: Update a report config
    question: How do I change the config or enabled state of a report config?
  - id: delete_13
    intent: Delete a report config
    question: How do I delete a report configuration?
  - id: create_16
    intent: Create a report config
    question: How do I create a new report configuration for an account?
  - id: list_28
    intent: List report configs for an account
    question: Which report configurations exist for an account?
  phrasing_ops: 5
  slug: trustarc-accounts-reportconfigs-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Accounts-SubAccount API from TrustArc — 2 operation(s) for accounts-subaccount.
  name: TrustArc Accounts Sub Account API
  phrasing_intents:
  - id: list_27
    intent: List sub-accounts of a guardian account
    question: Which sub-accounts belong to a guardian account?
  - id: count_1
    intent: Count sub-accounts of a guardian account
    question: How many sub-accounts does a guardian account have?
  phrasing_ops: 2
  slug: trustarc-accounts-subaccount-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Accounts-Tokens API from TrustArc — 3 operation(s) for accounts-tokens.
  name: TrustArc Accounts Tokens API
  phrasing_intents:
  - id: list_13
    intent: List tokens for an account
    question: Which tokens are issued to a specific account?
  - id: create_13
    intent: Issue a token for an account
    question: How do I issue a new token to an account?
  - id: list_31
    intent: Browse tokens across accounts with paging
    question: Which tokens across all accounts are about to expire?
  - id: delete_21
    intent: Revoke a token
    question: How do I revoke a token I issued?
  phrasing_ops: 4
  slug: trustarc-accounts-tokens-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Accounts-UserGroups API from TrustArc — 1 operation(s) for accounts-usergroups.
  name: TrustArc Accounts User Groups API
  phrasing_intents:
  - id: downloadUserGroups
    intent: Download a tag group's user groups
    question: Can I download the user groups under a tag group?
  phrasing_ops: 1
  slug: trustarc-accounts-usergroups-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  conformant_ops: 0
  description: Monitor and interact
  name: TrustArc Actuator API
  phrasing_intents:
  - id: links
    intent: List the actuator endpoints
    question: What actuator endpoints does Guardian expose?
  - id: scrape
    intent: Scrape Prometheus metrics
    question: How do I export Prometheus metrics from Guardian?
  - id: listNames
    intent: List Prometheus metric names
    question: Which Prometheus metric names does Guardian expose?
  - id: metric
    intent: Get one Prometheus metric
    question: How do I read a single Prometheus metric by name?
  - id: info_1
    intent: Get Guardian build information
    question: What version and build info does Guardian report?
  - id: health
    intent: Check Guardian health
    question: Is Guardian up and responding?
  phrasing_ops: 6
  slug: trustarc-actuator-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The anon-credential-resource API from TrustArc — 2 operation(s) for anon-credential-resource.
  name: TrustArc Anon Credential Resource API
  phrasing_intents:
  - id: resetPassword
    intent: Reset an anonymous user's password
    question: How do I reset the password of an anonymous user?
  - id: resetPasswordInQuery
    intent: Reset an anonymous user's password via query
    question: Can I reset an anonymous user's password by passing the username in the query string?
  phrasing_ops: 2
  slug: trustarc-anon-credential-resource-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  conformant_ops: 0
  description: The anon-session-controller API from TrustArc — 1 operation(s) for anon-session-controller.
  name: TrustArc Anon Session Controller API
  phrasing_intents:
  - id: get_17
    intent: Get the current session
    question: What session is my browser currently in?
  - id: post
    intent: Start a new session
    question: How do I create a new session?
  - id: delete_15
    intent: End the current session
    question: How do I end my current session?
  phrasing_ops: 3
  slug: trustarc-anon-session-controller-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Clients API from TrustArc — 13 operation(s) for clients.
  name: TrustArc Clients API
  phrasing_intents:
  - id: get_11
    intent: Get a client
    question: How do I look up a client by id?
  - id: update_10
    intent: Update a client
    question: Can I change a client's details?
  - id: delete_9
    intent: Delete a client
    question: How do I delete a client?
  - id: list_11
    intent: List clients
    question: Which clients exist in TrustArc?
  - id: create_11
    intent: Create a client
    question: How do I add a new client?
  - id: getRoles
    intent: List a client's roles
    question: What roles are assigned to a client?
  - id: createRoles
    intent: Assign roles to a client
    question: How do I give a client new roles?
  - id: resetKey
    intent: Reset a client's key
    question: How do I rotate a client's API key?
  phrasing_ops: 17
  slug: trustarc-clients-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Clients-Extension API from TrustArc — 1 operation(s) for clients-extension.
  name: TrustArc Clients Extension API
  phrasing_intents:
  - id: get_19
    intent: Get a client's extension record
    question: What licenses and attributes are stored on a client's extension record?
  - id: upsert_6
    intent: Create or update a client's extension record
    question: How do I store a client's license and attributes in the extension?
  - id: delete_17
    intent: Delete a client's extension record
    question: How do I remove the extension data from a client?
  phrasing_ops: 3
  slug: trustarc-clients-extension-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Clients-Extension-License API from TrustArc — 3 operation(s) for clients-extension-license.
  name: TrustArc Clients Extension License API
  phrasing_intents:
  - id: getLincenseAttributes
    intent: Get an attribute of a license
    question: How do I read one attribute value from a license?
  - id: upsert_3
    intent: Set a license attribute value
    question: How do I set a value on a license attribute?
  - id: getByIdentifier
    intent: Get a license by identifier
    question: How do I look up a license by its identifier?
  - id: delete_20
    intent: Delete a license
    question: How do I delete a license?
  phrasing_ops: 4
  slug: trustarc-clients-extension-license-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Clients-Roles API from TrustArc — 2 operation(s) for clients-roles.
  name: TrustArc Clients Roles API
  phrasing_intents:
  - id: list_18
    intent: List roles for an account
    question: Which roles are assigned to a TrustArc account?
  - id: getRoleByIdentifier
    intent: Get a role by identifier
    question: What does a single role record contain?
  phrasing_ops: 2
  slug: trustarc-clients-roles-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Clients-UserGroups API from TrustArc — 3 operation(s) for clients-usergroups.
  name: TrustArc Clients User Groups API
  phrasing_intents:
  - id: moveUserGroup
    intent: Move a user group
    question: How do I rename a user group in a client's account?
  - id: get_18
    intent: Get a client's user group info
    question: What user group info is stored for a client?
  - id: upsert_5
    intent: Save or update user group info
    question: How do I save a user group prefix for a client?
  - id: delete_16
    intent: Delete a client's user group info
    question: How do I clear a client's user group info?
  - id: getUserGroupUses
    intent: Count where a user group is used
    question: How many times is a user group used across a client's accounts?
  phrasing_ops: 5
  slug: trustarc-clients-usergroups-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Email Templates API from TrustArc — 4 operation(s) for email templates.
  name: TrustArc Email Templates API
  phrasing_intents:
  - id: get_10
    intent: Get an email template
    question: How do I retrieve an email template by id?
  - id: update_9
    intent: Update an email template
    question: Can I change the content of an existing email template?
  - id: delete_8
    intent: Delete an email template
    question: Can I delete an email template?
  - id: list_10
    intent: List email templates
    question: Which email templates exist for my account?
  - id: create_10
    intent: Create an email template
    question: How do I save a new email template?
  - id: getMacros
    intent: Get email template macros
    question: What macros are available for a given email template type?
  - id: getDefaults
    intent: Get default email templates
    question: What default email templates are available?
  phrasing_ops: 7
  slug: trustarc-email-templates-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Entity Configs API from TrustArc — 4 operation(s) for entity configs.
  name: TrustArc Entity Configs API
  phrasing_intents:
  - id: get_9
    intent: Get an entity configuration
    question: What does a single entity config contain?
  - id: update_8
    intent: Update an entity configuration
    question: How do I change the value of an entity config?
  - id: delete_7
    intent: Delete an entity configuration
    question: How do I remove an entity config?
  - id: list_9
    intent: List entity configurations
    question: Which entity configurations exist for an entity?
  - id: create_9
    intent: Create an entity configuration
    question: How do I add a new entity configuration?
  - id: upsert_4
    intent: Upsert an entity configuration
    question: How do I save an entity config, creating it if it doesn't exist?
  - id: keyInfo
    intent: Get entity config key information
    question: What key types are applicable to entity configs?
  phrasing_ops: 7
  slug: trustarc-entity-configs-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Groups API from TrustArc — 2 operation(s) for groups.
  name: TrustArc Groups API
  phrasing_intents:
  - id: get_2
    intent: Get a SCIM group
    question: How do I look up a single SCIM group by id?
  - id: update
    intent: Replace a SCIM group
    question: How do I overwrite a SCIM group's display name and members?
  - id: delete
    intent: Delete a SCIM group
    question: How do I delete a SCIM group?
  - id: patch
    intent: Patch a SCIM group
    question: How do I add or remove members from a SCIM group?
  - id: list
    intent: List SCIM groups
    question: Which SCIM groups exist in my directory?
  - id: create
    intent: Create a SCIM group
    question: How do I create a new SCIM group?
  phrasing_ops: 6
  slug: trustarc-groups-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The History API from TrustArc — 3 operation(s) for history.
  name: TrustArc History API
  phrasing_intents:
  - id: list_22
    intent: List history actions
    question: Who created an action on a given entity?
  - id: creatorType
    intent: List creator types
    question: What types of users can create history actions?
  - id: actionTypes
    intent: List action types
    question: What kinds of actions are recorded in the history log?
  phrasing_ops: 3
  slug: trustarc-history-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Jobs API from TrustArc — 3 operation(s) for jobs.
  name: TrustArc Jobs API
  phrasing_intents:
  - id: list_8
    intent: List jobs
    question: Which jobs are in progress for a given account?
  - id: create_8
    intent: Create a job
    question: How do I create a job for a user or group?
  - id: get_25
    intent: Get a job
    question: How do I look up one job by id?
  - id: deleteJob
    intent: Delete a job
    question: How do I delete a job?
  - id: info
    intent: Get job info
    question: What job types and statuses are supported?
  phrasing_ops: 5
  slug: trustarc-jobs-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Navigation-Menus API from TrustArc — 4 operation(s) for navigation-menus.
  name: TrustArc Navigation Menus API
  phrasing_intents:
  - id: get_8
    intent: Get a navigation menu item
    question: How do I read one navigation menu item by its ID?
  - id: update_7
    intent: Update a navigation menu item
    question: How do I change the URL or icon of a navigation menu item?
  - id: delete_6
    intent: Delete a navigation menu item
    question: How do I remove a navigation menu item?
  - id: list_7
    intent: List navigation menu items
    question: Which navigation menu items belong to a client?
  - id: create_7
    intent: Create a navigation menu item
    question: How do I add a new item to the navigation menu?
  - id: order
    intent: Reorder navigation menu items
    question: How do I change the order of navigation menu items?
  - id: fullList
    intent: Get the full navigation menu tree
    question: What is the complete navigation menu tree?
  phrasing_ops: 7
  slug: trustarc-navigation-menus-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Nymity API from TrustArc — 2 operation(s) for nymity.
  name: TrustArc Nymity API
  phrasing_intents:
  - id: sync
    intent: Sync nymity data for an account
    question: How do I push nymity data for an account into Guardian?
  - id: syncInfo
    intent: Get nymity sync status for an account
    question: Has nymity for an account finished syncing?
  phrasing_ops: 2
  slug: trustarc-nymity-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Preface API from TrustArc — 3 operation(s) for preface.
  name: TrustArc Preface API
  phrasing_intents:
  - id: list_19
    intent: List prefaces
    question: What prefaces are configured for guardian authentication?
  - id: get_24
    intent: Get a preface
    question: How do I look up one preface by ID?
  - id: getByName
    intent: Look up a preface by name
    question: Can I fetch a preface using its name?
  phrasing_ops: 3
  slug: trustarc-preface-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Reports API from TrustArc — 2 operation(s) for reports.
  name: TrustArc Reports API
  phrasing_intents:
  - id: list_4
    intent: List reports
    question: Which reports are stored in a given report store type?
  - id: create_4
    intent: Create a report
    question: How do I create a new report of a given type?
  - id: get_23
    intent: Get a report
    question: How do I fetch one report by id?
  - id: delete_18
    intent: Delete a report
    question: How do I delete a report?
  phrasing_ops: 4
  slug: trustarc-reports-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Schedules API from TrustArc — 3 operation(s) for schedules.
  name: TrustArc Schedules API
  phrasing_intents:
  - id: listTriggers
    intent: List schedule triggers
    question: Which schedule triggers are set up for a job?
  - id: listTriggerKeys
    intent: List trigger keys
    question: What trigger keys exist for my schedules?
  - id: listJobKeys
    intent: List job keys
    question: Which job keys are defined for my schedules?
  phrasing_ops: 3
  slug: trustarc-schedules-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Scim API from TrustArc — 5 operation(s) for scim.
  name: TrustArc SCIM API
  phrasing_intents:
  - id: getServiceProviderConfig
    intent: Get the SCIM service provider config
    question: What SCIM capabilities does the service provider advertise?
  - id: getSchemas
    intent: List SCIM schemas
    question: Which SCIM schemas are available for user and group resources?
  - id: getSchema
    intent: Get a SCIM schema
    question: What attributes does a particular SCIM resource schema define?
  - id: getResourceTypes
    intent: List SCIM resource types
    question: Which resource types does the SCIM service support?
  - id: getResourceType
    intent: Get a SCIM resource type
    question: What attributes and filters does a specific SCIM resource type support?
  phrasing_ops: 5
  slug: trustarc-scim-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Sessions API from TrustArc — 5 operation(s) for sessions.
  name: TrustArc Sessions API
  phrasing_intents:
  - id: listActiveUsers
    intent: List active user sessions
    question: Which users are currently active in Guardian?
  - id: countActiveUsers
    intent: Count active users
    question: How many users are active right now?
  - id: countActiveUsersSessions
    intent: Count sessions for active users
    question: How many sessions are open for a list of active users?
  - id: deleteAllActiveUser
    intent: Delete sessions for several active users
    question: How do I end the sessions of a list of active users?
  - id: deleteActiveUser
    intent: Delete one active user's session
    question: How do I end a single active user's session?
  phrasing_ops: 5
  slug: trustarc-sessions-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The sso-login-controller API from TrustArc — 1 operation(s) for sso-login-controller.
  name: TrustArc SSO Login Controller API
  phrasing_intents:
  - id: getUserSSOCOnfig
    intent: Get a user's SSO configuration
    question: How do I fetch the single sign-on configuration for a user?
  phrasing_ops: 1
  slug: trustarc-sso-login-controller-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Storage API from TrustArc — 1 operation(s) for storage.
  name: TrustArc Storage API
  phrasing_intents:
  - id: upload
    intent: Upload a file to storage
    question: How do I upload a file to Guardian storage?
  - id: deleteAllUnused
    intent: Delete all unused files
    question: How do I clean up files I no longer need?
  phrasing_ops: 2
  slug: trustarc-storage-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Sysinfo API from TrustArc — 1 operation(s) for sysinfo.
  name: TrustArc Sysinfo API
  phrasing_intents:
  - id: get_22
    intent: Get the 22 system information
    question: What does the 22 system information endpoint return?
  phrasing_ops: 1
  slug: trustarc-sysinfo-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Translations API from TrustArc — 2 operation(s) for translations.
  name: TrustArc Translations API
  phrasing_intents:
  - id: upsert_2
    intent: Save a screen translation
    question: How do I add or update a translation for a screen in a locale?
  - id: fetchByScreenAndLocale
    intent: Get a screen's translation for a locale
    question: What text is shown on a screen in a particular locale?
  - id: uploadCsvTranslation
    intent: Upload a CSV of translations for a screen
    question: How do I bulk upload translations for a screen in a locale?
  phrasing_ops: 3
  slug: trustarc-translations-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The user-info-resource API from TrustArc — 1 operation(s) for user-info-resource.
  name: TrustArc User Info Resource API
  phrasing_intents:
  - id: get
    intent: Get the signed-in user's profile
    question: Which user is signed in to the app right now?
  - id: get_1
    intent: Get the signed-in user's profile via POST
    question: Is there a POST form of the user info endpoint?
  phrasing_ops: 2
  slug: trustarc-user-info-resource-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The UserProfiles-Activations API from TrustArc — 2 operation(s) for userprofiles-activations.
  name: TrustArc User Profiles Activations API
  phrasing_intents:
  - id: listByUser
    intent: List a user's profile activations
    question: Which profile activations exist for a particular user?
  - id: deleteByUser
    intent: Delete a user's profile activations
    question: How do I clear all profile activations for one user?
  - id: list_16
    intent: List all profile activations
    question: What profile activations exist across all users?
  - id: deleteExpired
    intent: Delete expired profile activations
    question: How do I clean up expired profile activations system-wide?
  phrasing_ops: 4
  slug: trustarc-userprofiles-activations-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The UserProfiles-Users API from TrustArc — 4 operation(s) for userprofiles-users.
  name: TrustArc User Profiles Users API
  phrasing_intents:
  - id: update_3
    intent: Update a user in a user profile
    question: How do I change the default user for a user profile?
  - id: listById
    intent: List users in a user profile
    question: Which users belong to a particular user profile?
  - id: create_3
    intent: Create a user in a user profile
    question: How do I add a new user to a user profile?
  - id: setDefault
    intent: Set a user as the default in a profile
    question: How do I make one user the default for a profile?
  - id: listByUsername
    intent: Find users by username
    question: How do I find a user profile user by username?
  phrasing_ops: 5
  slug: trustarc-userprofiles-users-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Users API from TrustArc — 34 operation(s) for users.
  name: TrustArc Users API
  phrasing_intents:
  - id: getUser
    intent: Get a SCIM user
    question: Can I look up a user by SCIM id?
  - id: updateUser
    intent: Replace a SCIM user's profile
    question: How do I change a user's email or display name in the SCIM directory?
  - id: deleteUser
    intent: Delete a SCIM user
    question: Can I remove a user from the SCIM directory?
  - id: patchUser
    intent: Patch a SCIM user
    question: Can I add a group to a user without resending the whole profile?
  - id: get_4
    intent: Get a user by id (legacy v1)
    question: Can I fetch a user by id through the older v1 endpoint?
  - id: update_2
    intent: Update a legacy v1 user record
    question: How do I change the job title or phone number on a v1 user record?
  - id: delete_2
    intent: Delete a user (legacy v1)
    question: Can I delete a user through the older v1 endpoint?
  - id: updateNymityId
    intent: Set a user's nymity id
    question: How do I link a user to a nymity id?
  phrasing_ops: 41
  slug: trustarc-users-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Users-Audits API from TrustArc — 1 operation(s) for users-audits.
  name: TrustArc Users Audits API
  phrasing_intents:
  - id: download_1
    intent: Download user audit logs
    question: Can I pull the audit trail for a user or account?
  phrasing_ops: 1
  slug: trustarc-users-audits-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Users-Extension API from TrustArc — 1 operation(s) for users-extension.
  name: TrustArc Users Extension API
  phrasing_intents:
  - id: get_21
    intent: Get a user's 21 extension
    question: What does the 21 extension contain for a user?
  phrasing_ops: 1
  slug: trustarc-users-extension-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Users-fieldtypes API from TrustArc — 2 operation(s) for users-fieldtypes.
  name: TrustArc Users Fieldtypes API
  phrasing_intents:
  - id: list_20
    intent: List job titles
    question: What job titles are available for users?
  - id: list_23
    intent: List expertise areas
    question: Which expertise areas can users choose from?
  phrasing_ops: 2
  slug: trustarc-users-fieldtypes-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Users-History API from TrustArc — 3 operation(s) for users-history.
  name: TrustArc Users History API
  phrasing_intents:
  - id: list_17
    intent: List user action history
    question: How do I see the action history for all users?
  - id: listByUsername_1
    intent: List action history for one user
    question: What has a specific user done in the system?
  - id: download
    intent: Download user action history
    question: Can I export user action history for an account?
  phrasing_ops: 3
  slug: trustarc-users-history-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Users-MetaTags API from TrustArc — 4 operation(s) for users-metatags.
  name: TrustArc Users Meta Tags API
  phrasing_intents:
  - id: list_3
    intent: List a user's meta tags
    question: What meta tags are set on a user's profile?
  - id: upsertAll_1
    intent: Set a user's meta tags
    question: How do I replace all meta tags on a user's profile at once?
  - id: upsertOne
    intent: Set one meta tag on a user
    question: How do I set a single meta tag on a user's profile?
  - id: get_20
    intent: Get one meta tag on a user
    question: What value does a specific meta tag have on a user?
  - id: search_1
    intent: Search users by meta tag
    question: Which users have a given meta tag value?
  phrasing_ops: 5
  slug: trustarc-users-metatags-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Users-Simple API from TrustArc — 1 operation(s) for users-simple.
  name: TrustArc Users Simple API
  phrasing_intents:
  - id: createSimple
    intent: Create a simple user account
    question: How do I create a simple user account with a username and roles?
  phrasing_ops: 1
  slug: trustarc-users-simple-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Users-Switch API from TrustArc — 1 operation(s) for users-switch.
  name: TrustArc Users Switch API
  phrasing_intents:
  - id: listSwitchUser
    intent: List users who can switch to a client
    question: Which users are set up to switch to a given client?
  phrasing_ops: 1
  slug: trustarc-users-switch-api
- baseURL: https://login.truste.com
  baseurl_source: declared
  description: The Xauths API from TrustArc — 4 operation(s) for xauths.
  name: TrustArc Xauths API
  phrasing_intents:
  - id: get_3
    intent: Get an xauth configuration
    question: How do I look up one xauth configuration by ID?
  - id: update_1
    intent: Update an xauth configuration
    question: How do I change the IDP URL on an existing xauth config?
  - id: delete_1
    intent: Delete an xauth configuration
    question: How do I remove an xauth configuration?
  - id: list_1
    intent: List xauth configurations
    question: Which xauth configurations exist for my account?
  - id: create_1
    intent: Create an xauth configuration
    question: How do I set up a new xauth configuration for my app?
  - id: listMetaTags
    intent: List meta tags on an xauth config
    question: What meta tags are attached to an xauth configuration?
  - id: getMetadata
    intent: Get metadata for xauth configurations
    question: What metadata is available for xauth configurations?
  phrasing_ops: 7
  slug: trustarc-xauths-api
- baseURL: https://{your-ccm-domain}
  baseurl_source: declared
  description: The Permission Profiles API from TrustArc — 5 operation(s) for permission profiles.
  name: TrustArc Permission Profiles API
  phrasing_intents:
  - id: get_7
    intent: Get a permission profile
    question: What roles and user groups are in a permission profile?
  - id: update_6
    intent: Update a permission profile
    question: Can I change the roles or user groups in an existing permission profile?
  - id: delete_5
    intent: Delete a permission profile
    question: Can I delete a permission profile I no longer use?
  - id: list_6
    intent: List permission profiles
    question: Which permission profiles exist in my account?
  - id: create_6
    intent: Create a permission profile
    question: How do I create a new permission profile with roles and user groups?
  - id: findUsers
    intent: List users in a permission profile
    question: Which users are assigned to a particular permission profile?
  - id: updateUserPermissions
    intent: Assign users to a permission profile
    question: How do I give users access to an application through a permission profile?
  - id: removeUserPermissions
    intent: Revoke all users' access from a profile
    question: Can I revoke every user's access to an application by removing them from a profile?
  phrasing_ops: 10
  slug: trustarc-permission-profiles-api
- baseURL: https://{your-ccm-domain}
  baseurl_source: declared
  description: The User Profiles API from TrustArc — 11 operation(s) for user profiles.
  name: TrustArc User Profiles API
  phrasing_intents:
  - id: get_5
    intent: Get a user profile
    question: Can I fetch a user profile by its ID?
  - id: update_4
    intent: Update a user profile
    question: How do I change a user's password?
  - id: delete_3
    intent: Delete a user profile
    question: How do I permanently remove a user account?
  - id: resetTotpSecret
    intent: Reset a user's TOTP secret
    question: How do I reset a user's two-factor authentication secret?
  - id: enableTotp_1
    intent: Enable TOTP for a user
    question: How do I turn on two-factor authentication for a user?
  - id: disableTotp_1
    intent: Disable TOTP for a user
    question: How do I turn off two-factor authentication for a user?
  - id: disableTotp_2
    intent: Disable a user's own TOTP
    question: How can a user disable their own two-factor authentication?
  - id: enable_1
    intent: Enable a user account
    question: How do I reactivate a deactivated user account?
  phrasing_ops: 13
  slug: trustarc-user-profiles-api
artifact_total: 69
asyncapis:
- description: ''
  name: Trustarc Webhooks
  slug: trustarc-webhooks
common:
- group: other
  href: https://artifacts.apis.io/trustarc/capabilities/trustarc-capability-edges.yml
  title: TrustArc Business Capability Map
  type: CapabilityMap
  url: capabilities/trustarc-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/trustarc/skills/trustarc-scim-user-provisioning.md
  title: ''
  type: AgentSkill
  url: skills/trustarc-scim-user-provisioning.md
- group: agent
  href: https://artifacts.apis.io/trustarc/agentic-access/trustarc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trustarc-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/trustarc/scopes/trustarc-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/trustarc-scopes.yml
- group: auth
  href: https://artifacts.apis.io/trustarc/authentication/trustarc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trustarc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/trustarc/security/trustarc-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/trustarc-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/trustarc/security/trustarc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trustarc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trustarc.com
- group: other
  title: ''
  type: Company
  url: https://trustarc.com/company/
- group: other
  title: ''
  type: Products
  url: https://trustarc.com/products/
- group: commercial
  title: ''
  type: PrivacyStudio
  url: https://trustarc.com/products/consent-consumer-rights/
- group: other
  title: ''
  type: CookieConsentManager
  url: https://trustarc.com/products/consent-consumer-rights/cookie-consent-manager/
- group: docs
  title: ''
  type: ConsentPreferenceManager
  url: https://trustarc.com/products/consent-consumer-rights/consent-preference-manager/
- group: other
  title: ''
  type: IndividualRightsManager
  url: https://trustarc.com/products/consent-consumer-rights/individual-rights-manager/
- group: auth
  title: ''
  type: UnifiedTrustCenter
  url: https://trustarc.com/products/consent-consumer-rights/trust-center/
- group: other
  title: ''
  type: GovernanceSuite
  url: https://trustarc.com/products/privacy-data-governance/
- group: commercial
  title: ''
  type: PrivacyCentral
  url: https://trustarc.com/products/privacy-data-governance/privacycentral/
- group: other
  title: ''
  type: DataMappingRiskManager
  url: https://trustarc.com/products/privacy-data-governance/data-inventory-mapping/
- group: other
  title: ''
  type: AssessmentManager
  url: https://trustarc.com/products/privacy-data-governance/assessment-manager/
- group: other
  title: ''
  type: NymityResearch
  url: https://trustarc.com/products/privacy-data-governance/nymity-research/
- group: other
  title: ''
  type: AssuranceServices
  url: https://trustarc.com/products/assurance-certifications/
- group: build
  title: ''
  type: Integrations
  url: https://trustarc.com/products/integrations/
- group: operate
  title: ''
  type: HelpCenter
  url: https://trustarchelp.zendesk.com/hc/en-us
- group: docs
  title: ''
  type: APIGuides
  url: https://trustarchelp.zendesk.com/hc/en-us/sections/36115648969363-API-Guides
- group: build
  title: ''
  type: MobileSDKiOS
  url: https://trustarchelp.zendesk.com/hc/en-us/articles/32900734257939-iOS
- group: other
  title: ''
  type: Resources
  url: https://trustarc.com/resources/
- group: start
  title: ''
  type: Login
  url: https://login.truste.com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/trustarc
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/TrustArc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trustarc
- group: build
  href: https://artifacts.apis.io/trustarc/packages/trustarc-packages.yml
  title: ''
  type: Packages
  url: packages/trustarc-packages.yml
- group: build
  href: https://artifacts.apis.io/trustarc/packages/trustarc-packages.yml
  title: ''
  type: SDKs
  url: packages/trustarc-packages.yml
- group: agent
  href: https://artifacts.apis.io/trustarc/well-known/trustarc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trustarc-well-known.yml
- group: agent
  href: https://artifacts.apis.io/trustarc/llms/trustarc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trustarc-llms.txt
- group: design
  href: https://artifacts.apis.io/trustarc/conformance/trustarc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trustarc-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.trustarc.com/en-US/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.trustarc.com/en-US/
- group: design
  href: https://artifacts.apis.io/trustarc/errors/trustarc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trustarc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trustarc/lifecycle/trustarc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trustarc-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.trustarc.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://trustarchelp.zendesk.com/hc/en-us/articles/53518189041043-API-Versioning-Changelog
- group: design
  href: https://artifacts.apis.io/trustarc/conventions/trustarc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trustarc-conventions.yml
- group: operate
  href: https://artifacts.apis.io/trustarc/changelog/trustarc-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trustarc-changelog.yml
- group: design
  href: https://artifacts.apis.io/trustarc/components/trustarc-components.yml
  title: ''
  type: Components
  url: components/trustarc-components.yml
- group: design
  href: https://artifacts.apis.io/trustarc/data-model/trustarc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trustarc-data-model.yml
- group: design
  href: https://artifacts.apis.io/trustarc/asyncapi/trustarc-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/trustarc-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/trustarc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  href: https://artifacts.apis.io/trustarc/sandbox/trustarc-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/trustarc-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/trustarc/rate-limits/trustarc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trustarc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/trustarc/plans/trustarc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trustarc-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/trustarc/overlays/trustarc-guardian-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/trustarc-guardian-overlay.yaml
- group: docs
  title: ''
  type: Documentation
  url: https://trustarchelp.zendesk.com/hc/en-us
- group: docs
  title: ''
  type: APIReference
  url: https://trustarchelp.zendesk.com/hc/en-us/articles/53517557106963-API-Reference
- group: start
  title: ''
  type: GettingStarted
  url: https://trustarchelp.zendesk.com/hc/en-us/articles/53517235461651-Getting-Started
- group: operate
  title: ''
  type: Support
  url: https://trustarc.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://trustarc.com/resources/?action=resources&type=blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trustarc
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trust.trustarc.com/en-US/policies/site-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trust.trustarc.com/en-US/policies/trustarc-privacy-notice
- group: start
  title: ''
  type: SignUp
  url: https://trustarc.com/demo-request/
- group: commercial
  href: https://artifacts.apis.io/trustarc/terms/trustarc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trustarc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trustarc/privacy/trustarc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trustarc-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/trustarc/deprecation/trustarc-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/trustarc-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/trustarc/compliance/trustarc-compliance.yml
  title: ''
  type: Attestations
  url: compliance/trustarc-compliance.yml
- group: docs
  href: https://artifacts.apis.io/trustarc/ai-preferences/trustarc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/trustarc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/trustarc/data-license/trustarc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/trustarc-data-license.yml
created: '2026-05-25'
description: 'TrustArc is a Walnut Creek, California enterprise privacy management platform that helps organizations operationalize global data privacy programs. Its product portfolio spans three suites. Privacy Studio covers consumer-facing consent and rights with Cookie Consent Manager, Consent & Preference Manager, Individual Rights Manager (DSR automation), and the Unified Trust Center. The Governance Suite covers internal privacy program operations with PrivacyCentral, Data Mapping & Risk Manager, Assessment Manager (PIA/DPIA/TIA), and Nymity Research for regulatory intelligence. Assurance Services delivers third-party attestations including Data Privacy Framework verification, GDPR and CCPA/CPRA validation, APEC CBPR/PRP, and TRUSTe Responsible AI Certification. TrustArc exposes a developer surface through gated APIs documented in the customer help center — including the Gateway API, Individual Rights Manager Rapid/Client APIs, Cookie Consent Manager Reporting API, Consent & Preference
  Manager Rapid/Standard APIs, and Assessment Manager Internal API — plus a Mobile Consent SDK (iOS), 300+ prebuilt connectors to platforms such as Salesforce, HubSpot, Marketo, Adobe Experience Manager, Microsoft Dynamics, Jira, and Google Workspace, and a Google Consent Mode v2 template published on GitHub. The developer surface is larger than it looks: TrustArc serves one machine-readable contract openly — the Guardian identity API at login.truste.com/v3/api-docs, an OpenAPI 3.1.0 document with 205 paths, 276 operations and 158 schemas that includes a standards-compliant SCIM 2.0 provisioning surface — plus OpenID Connect and RFC 8414 discovery documents advertising PKCE, mTLS-bound tokens, DPoP and token exchange. Six further external APIs (Cookie Consent Manager External v1, CCM Reporting, Individual Rights Manager, Consent & Preference Manager, the Data Mapping Hub external-integration API and Assessment Manager) are fully documented in the public help center with endpoints, payloads,
  status codes and a versioning and deprecation policy, but publish no OpenAPI. Founded over 28 years ago and serving 1,500+ enterprises including Abbott, ADP, GE, Nike, and Starbucks, TrustArc operates on a commercial SaaS model with no published pricing; API credentials are issued by an account administrator rather than self-service.'
finops:
- has_sources: true
  method: derived
  name: TrustArc Finops
  primary_unit: ''
  service_category: ''
  slug: trustarc-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trustarc.png
layout: provider
modified: '2026-08-27'
name: TrustArc
nav: Providers
network: true
overview: 'TrustArc publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 56 APIs, including Accounts API, Accounts Custom Meta Tags API, Accounts Extension API, and 53 more. Tagged areas include Privacy, SCIM, Identity, OAuth, and User Provisioning.


  The TrustArc catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  TrustArc''s developer surface includes authentication, GitHub presence, changelog, sandbox, documentation, API reference, getting-started guide, and 59 more developer resources.'
plans:
- name: TrustArc Plans Pricing
  plan_count: 0
  slug: trustarc-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: TrustArc Rate Limits
  slug: trustarc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: TrustArc API Rules
  rule_count: 54
  severity_counts:
    error: 46
    hint: 0
    info: 3
    warn: 5
  slug: trustarc-rules
scopes:
- name: TrustArc Scopes
  scope_count: 1
  slug: trustarc-scopes
  summary_line: 1 scope · implicit
score:
  band: strong
  composite: 56.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 50.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.04
  coverage:
    artifact_dirs: 42
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 31.8
    contract_quality: 61.5
    developer_ergonomics: 62.2
    discoverability: 66.1
    operational_transparency: 52.4
  previous_composite: 56.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 50
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/trustarc/trustarc-2026-06-20T195803.png
security:
- kind: authentication
  name: TrustArc Authentication
  slug: trustarc-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: TrustArc Domain Security
  slug: trustarc-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: TrustArc Trust Center
  slug: trustarc-trust-center
  summary_line: SOC 2 Type II, ISO 27001, GDPR
skill_count: 3
skills:
- name: trustarc-cookie-consent-website-scan
  slug: trustarc-cookie-consent-website-scan
  url: https://artifacts.apis.io/trustarc/skills/trustarc-cookie-consent-website-scan.md
- name: trustarc-dsr-request-lifecycle
  slug: trustarc-dsr-request-lifecycle
  url: https://artifacts.apis.io/trustarc/skills/trustarc-dsr-request-lifecycle.md
- name: trustarc-scim-user-provisioning
  slug: trustarc-scim-user-provisioning
  url: https://artifacts.apis.io/trustarc/skills/trustarc-scim-user-provisioning.md
slug: trustarc
tags:
- Privacy
- SCIM
- Identity
- OAuth
- User Provisioning
- Privacy Management
- Consent Management
- Cookie Consent
- Preference Management
- Data Subject Rights
- DSR
- Privacy Governance
- Data Mapping
- Privacy Assessments
- PIA
- DPIA
- GDPR
- CCPA
- CPRA
- Data Privacy Framework
- TRUSTe
- AI Governance
- Responsible AI
- Compliance
- Certification
- RegTech
- Trust Center
- Enterprise Saas
- Authentication
website: https://trustarc.com
---
