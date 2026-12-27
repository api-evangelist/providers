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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 64.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 206
  human_in_the_loop: 3
  name: Losant Agentic Access
  operation_count: 380
  slug: losant-agentic-access
  summary_line: 380 operations · 206 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Application Api Tokens API from Losant — 2 operation(s) for application api tokens.
  name: Losant Application Api Tokens API
  phrasing_intents:
  - id: applicationApiTokens.get
    intent: List an application's API tokens
    question: Which API tokens exist for my application?
  - id: applicationApiTokens.post
    intent: Create an API token for an application
    question: How do I generate a new API token for my application?
  - id: applicationApiToken.get
    intent: Get one API token
    question: What are the details of a specific API token?
  - id: applicationApiToken.patch
    intent: Update an API token
    question: Can I rename an existing API token?
  - id: applicationApiToken.delete
    intent: Delete an API token
    question: How do I revoke an API token from my application?
  phrasing_ops: 5
  slug: losant-application-api-tokens-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Application Certificate Authorities API from Losant — 2 operation(s) for application certificate authorities.
  name: Losant Application Certificate Authorities API
  phrasing_intents:
  - id: applicationCertificateAuthorities.get
    intent: List an application's certificate authorities
    question: Which certificate authorities are configured on my application?
  - id: applicationCertificateAuthorities.post
    intent: Create an application certificate authority
    question: How do I add a new certificate authority to an application?
  - id: applicationCertificateAuthority.get
    intent: Get an application certificate authority
    question: What CA bundle and status does one application certificate authority have?
  - id: applicationCertificateAuthority.patch
    intent: Update an application certificate authority
    question: Can I change the status of an application certificate authority?
  - id: applicationCertificateAuthority.delete
    intent: Delete an application certificate authority
    question: How do I remove a certificate authority from an application?
  phrasing_ops: 5
  slug: losant-application-certificate-authorities-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Application Certificates API from Losant — 2 operation(s) for application certificates.
  name: Losant Application Certificates API
  phrasing_intents:
  - id: applicationCertificates.get
    intent: List an application's certificates
    question: Which certificates are attached to my application?
  - id: applicationCertificates.post
    intent: Create an application certificate
    question: How do I add a certificate to an application?
  - id: applicationCertificate.get
    intent: Get an application certificate
    question: What topics and addresses does a specific application certificate allow?
  - id: applicationCertificate.patch
    intent: Update an application certificate
    question: Can I change the topics an application certificate publishes to?
  - id: applicationCertificate.delete
    intent: Delete an application certificate
    question: How do I revoke a certificate from an application?
  phrasing_ops: 5
  slug: losant-application-certificates-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Application Dashboards API from Losant — 2 operation(s) for application dashboards.
  name: Losant Application Dashboards API
  phrasing_intents:
  - id: applicationDashboards.get
    intent: List an application's dashboards
    question: What dashboards exist in my application?
  - id: applicationDashboards.post
    intent: Create a dashboard in an application
    question: How do I create a new dashboard for my application?
  - id: applicationDashboard.get
    intent: Get an application dashboard
    question: What blocks and settings does a specific dashboard have?
  - id: applicationDashboard.patch
    intent: Update an application dashboard
    question: How do I rename an existing dashboard?
  - id: applicationDashboard.delete
    intent: Delete an application dashboard
    question: How do I delete a dashboard from my application?
  - id: applicationDashboard.sendReport
    intent: Email a dashboard snapshot
    question: How do I email a snapshot of a dashboard to someone?
  phrasing_ops: 6
  slug: losant-application-dashboards-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Application Job Logs API from Losant — 2 operation(s) for application job logs.
  name: Losant Application Job Logs API
  phrasing_intents:
  - id: applicationJobLogs.get
    intent: List job logs for an application
    question: How do I see the job execution logs for an application?
  - id: applicationJobLog.get
    intent: Get one job log
    question: What did a specific job execution log say?
  phrasing_ops: 2
  slug: losant-application-job-logs-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Application Keys API from Losant — 2 operation(s) for application keys.
  name: Losant Application Keys API
  phrasing_intents:
  - id: applicationKeys.get
    intent: List an application's API keys
    question: Which API keys are registered on my application?
  - id: applicationKeys.post
    intent: Create an API key for an application
    question: How do I generate a new API key for my application?
  - id: applicationKey.get
    intent: Get an application API key
    question: What are the settings of one application key?
  - id: applicationKey.patch
    intent: Update an application API key
    question: Can I rename or disable an existing application key?
  - id: applicationKey.delete
    intent: Delete an application API key
    question: How do I revoke an application key?
  phrasing_ops: 5
  slug: losant-application-keys-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Application Templates API from Losant — 4 operation(s) for application templates.
  name: Losant Application Templates API
  phrasing_intents:
  - id: applicationTemplates.get
    intent: List application templates
    question: Which application templates can I see?
  - id: applicationTemplates.getCategories
    intent: List application template categories
    question: What categories are application templates grouped into?
  - id: applicationTemplates.getUniqueKeywords
    intent: List keywords used in templates
    question: Which keywords are used across application templates?
  - id: applicationTemplate.get
    intent: Get an application template
    question: How do I view the details of one application template?
  phrasing_ops: 4
  slug: losant-application-templates-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Applications API from Losant — 22 operation(s) for applications.
  name: Losant Applications API
  phrasing_intents:
  - id: applications.get
    intent: List my applications
    question: Which Losant applications can I see?
  - id: applications.post
    intent: Create an application
    question: How do I create a new application from a template?
  - id: applications.import
    intent: Create an application from an import bundle
    question: Can I import an application from a bundle file?
  - id: applications.periodSummaries
    intent: Summarize application usage over a date range
    question: How much has my application used resources over a date range?
  - id: application.get
    intent: Get an application's details
    question: What are the details of one application?
  - id: application.patch
    intent: Update an application's details
    question: Can I rename an application or change its description?
  - id: application.delete
    intent: Delete an application
    question: How do I delete an application?
  - id: application.applyTemplate
    intent: Add resources to an application from a template
    question: Can I add resources to an application by applying a template?
  phrasing_ops: 26
  slug: losant-applications-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Audit Logs API from Losant — 2 operation(s) for audit logs.
  name: Losant Audit Logs API
  phrasing_intents:
  - id: auditLogs.get
    intent: List an organization's audit logs
    question: Who changed what in my Losant organization last week?
  - id: auditLog.get
    intent: Get one audit log entry
    question: What exactly happened in a specific audit log entry?
  phrasing_ops: 2
  slug: losant-audit-logs-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Auth API from Losant — 5 operation(s) for auth.
  name: Losant Auth API
  phrasing_intents:
  - id: auth.authenticateDevice
    intent: Authenticate a device
    question: How do I authenticate a device with a key and secret?
  - id: auth.ssoDomain
    intent: Check an email domain for SSO
    question: Is single sign-on configured for a given email domain?
  - id: auth.authenticateUser
    intent: Authenticate a user with a password
    question: How do I log in a user with their email and password?
  - id: auth.authenticateUserGithub
    intent: Authenticate a user via GitHub OAuth
    question: How do I authenticate a user who signed in with GitHub?
  - id: auth.authenticateUserSaml
    intent: Authenticate a user with a SAML response
    question: How do I authenticate a user from a SAML response?
  phrasing_ops: 5
  slug: losant-auth-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Credentials API from Losant — 3 operation(s) for credentials.
  name: Losant Credentials API
  phrasing_intents:
  - id: credentials.get
    intent: List an application's credentials
    question: Which credentials are configured on my application?
  - id: credentials.post
    intent: Create a credential for an application
    question: How do I add a new AWS or Azure credential to an application?
  - id: credential.get
    intent: Get one credential on an application
    question: What type and config does a specific credential have?
  - id: credential.patch
    intent: Update a credential on an application
    question: How do I rename or disable an existing credential?
  - id: credential.delete
    intent: Delete a credential from an application
    question: How do I remove a credential from an application?
  - id: credential.linkedResources
    intent: List resources linked to a credential
    question: Which workflows or nodes use a given credential?
  phrasing_ops: 6
  slug: losant-credentials-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Dashboards API from Losant — 3 operation(s) for dashboards.
  name: Losant Dashboards API
  phrasing_intents:
  - id: dashboards.get
    intent: List dashboards
    question: Which dashboards can I see in my organization?
  - id: dashboards.post
    intent: Create a dashboard
    question: How do I create a new dashboard?
  - id: dashboard.get
    intent: Get a dashboard
    question: What blocks and refresh rate does a particular dashboard have?
  - id: dashboard.patch
    intent: Update a dashboard
    question: How do I rename a dashboard or change its blocks?
  - id: dashboard.delete
    intent: Delete a dashboard
    question: How do I delete a dashboard?
  - id: dashboard.sendReport
    intent: Email a dashboard snapshot
    question: How do I email a snapshot of a dashboard to someone?
  - id: dashboard.validateContext
    intent: Validate dashboard context
    question: Does a context object I pass fit my dashboard's configuration?
  phrasing_ops: 7
  slug: losant-dashboards-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Data API from Losant — 3 operation(s) for data.
  name: Losant Data API
  phrasing_intents:
  - id: data.export
    intent: Export device data as CSV
    question: How do I export device data for a time range into a CSV file?
  - id: data.lastValueQuery
    intent: Get the last known value of a device attribute
    question: What was the most recent reading of a sensor attribute?
  - id: data.timeSeriesQuery
    intent: Get a time series of device data
    question: How do I chart a device's readings over time?
  phrasing_ops: 3
  slug: losant-data-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Data Table Rows API from Losant — 6 operation(s) for data table rows.
  name: Losant Data Table Rows API
  phrasing_intents:
  - id: dataTableRows.get
    intent: List rows in a data table
    question: How do I read all the rows stored in a data table?
  - id: dataTableRows.post
    intent: Add rows to a data table
    question: How do I insert new rows into a data table?
  - id: dataTableRows.delete
    intent: Delete rows from a data table
    question: How do I remove specific rows from a table?
  - id: dataTableRows.export
    intent: Export a data table's rows
    question: How do I get a copy of all the data in a data table?
  - id: dataTableRows.query
    intent: Query rows in a data table
    question: How do I find rows in a data table?
  - id: dataTableRows.truncate
    intent: Clear all rows from a data table
    question: How do I wipe every row out of a data table?
  - id: dataTableRow.get
    intent: Get one data table row
    question: How do I read a single row from a data table?
  - id: dataTableRow.patch
    intent: Update a data table row
    question: How do I change the values of one row in a data table?
  phrasing_ops: 9
  slug: losant-data-table-rows-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Data Tables API from Losant — 3 operation(s) for data tables.
  name: Losant Data Tables API
  phrasing_intents:
  - id: dataTables.get
    intent: List an application's data tables
    question: Which data tables exist in my Losant application?
  - id: dataTables.post
    intent: Create a data table
    question: How do I create a new data table in an application?
  - id: dataTable.get
    intent: Get a data table
    question: What are the details of one data table?
  - id: dataTable.patch
    intent: Rename or redescribe a data table
    question: Can I rename an existing data table?
  - id: dataTable.delete
    intent: Delete a data table
    question: How do I delete a data table from an application?
  - id: dataTable.addColumn
    intent: Add a column to a data table
    question: How do I add a column to an existing data table?
  - id: dataTable.removeColumn
    intent: Remove a column from a data table
    question: Can I drop a column from a data table?
  phrasing_ops: 7
  slug: losant-data-tables-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Device Attributes API from Losant — 2 operation(s) for device attributes.
  name: Losant Device Attributes API
  phrasing_intents:
  - id: deviceAttributes.get
    intent: List a device's attributes
    question: What attributes are defined on a device?
  - id: deviceAttributes.post
    intent: Add an attribute to a device
    question: How do I add a new attribute to a device?
  - id: deviceAttribute.get
    intent: Get a device attribute
    question: What type and content type does a device attribute have?
  - id: deviceAttribute.patch
    intent: Update a device's attribute
    question: How do I change the description of an existing device attribute?
  - id: deviceAttribute.delete
    intent: Remove an attribute from a device
    question: How do I remove an attribute from a device?
  phrasing_ops: 5
  slug: losant-device-attributes-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Device Recipes API from Losant — 3 operation(s) for device recipes.
  name: Losant Device Recipes API
  phrasing_intents:
  - id: deviceRecipes.get
    intent: List device recipes for an application
    question: Which device recipes are defined for my application?
  - id: deviceRecipes.post
    intent: Create a device recipe
    question: How do I define a new recipe for devices in my application?
  - id: deviceRecipe.get
    intent: Get a device recipe
    question: What are the settings of one device recipe?
  - id: deviceRecipe.patch
    intent: Update a device recipe
    question: Can I rename an existing device recipe?
  - id: deviceRecipe.delete
    intent: Delete a device recipe
    question: How do I remove a device recipe I no longer use?
  - id: deviceRecipe.bulkCreate
    intent: Bulk create devices from a recipe
    question: How do I create many devices from a recipe using a CSV?
  phrasing_ops: 6
  slug: losant-device-recipes-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Devices API from Losant — 24 operation(s) for devices.
  name: Losant Devices API
  phrasing_intents:
  - id: devices.get
    intent: List devices in an application
    question: What devices are registered in my Losant application?
  - id: devices.post
    intent: Create a device in an application
    question: How do I register a new device in my application?
  - id: devices.patch
    intent: Update many devices at once
    question: Can I change the attributes of several devices in one request?
  - id: devices.attributeNames
    intent: List attribute names across devices
    question: Which attribute names are used across my devices?
  - id: devices.sendCommand
    intent: Send a command to many devices
    question: How do I send a reboot command to all devices tagged a certain way?
  - id: devices.getCompositeState
    intent: Get composite state of devices
    question: What was the last complete state of my devices over a time range?
  - id: devices.delete
    intent: Delete devices
    question: How do I permanently remove devices from my application?
  - id: devices.deviceNames
    intent: List device names matching a filter
    question: Which device names start with a given prefix?
  phrasing_ops: 30
  slug: losant-devices-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Edge Deployments API from Losant — 5 operation(s) for edge deployments.
  name: Losant Edge Deployments API
  phrasing_intents:
  - id: edgeDeployments.get
    intent: List edge deployments to devices
    question: Which workflows are deployed to my edge devices?
  - id: edgeDeployments.release
    intent: Deploy an edge workflow version to devices
    question: How do I push a new workflow version out to my edge devices?
  - id: edgeDeployments.remove
    intent: Remove an edge workflow from a device
    question: How do I clear an old workflow off a specific edge device?
  - id: edgeDeployments.replace
    intent: Replace an old edge workflow version with a new one
    question: How do I swap an older workflow version on devices for a newer one?
  - id: edgeDeployment.get
    intent: Get an edge deployment
    question: What workflow version is deployed on a particular edge deployment?
  phrasing_ops: 5
  slug: losant-edge-deployments-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Embedded Deployments API from Losant — 6 operation(s) for embedded deployments.
  name: Losant Embedded Deployments API
  phrasing_intents:
  - id: embeddedDeployments.get
    intent: List embedded deployments
    question: Which embedded devices are running a given workflow version?
  - id: embeddedDeployments.export
    intent: Export compiled WASM for embedded deployments
    question: How do I download the compiled WASM files for an embedded deployment?
  - id: embeddedDeployments.release
    intent: Deploy an embedded workflow version to devices
    question: How do I push a new embedded workflow version to devices?
  - id: embeddedDeployments.remove
    intent: Remove embedded deployments from a device
    question: How do I wipe every embedded deployment of a workflow from a device?
  - id: embeddedDeployments.replace
    intent: Replace an embedded flow version with a new one
    question: How do I swap every deployment of an old embedded workflow version for a newer one?
  - id: embeddedDeployment.get
    intent: Get an embedded deployment
    question: What version and status does a specific embedded deployment have?
  phrasing_ops: 6
  slug: losant-embedded-deployments-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Events API from Losant — 5 operation(s) for events.
  name: Losant Events API
  phrasing_intents:
  - id: events.get
    intent: List an application's events
    question: What events have been logged in my application?
  - id: events.post
    intent: Log a new event
    question: How do I log a new event from a device?
  - id: events.patch
    intent: Update matching events in bulk
    question: Can I change the state of several events at once?
  - id: events.delete
    intent: Delete events by filter
    question: How do I delete events older than a date?
  - id: events.export
    intent: Export an application's event data
    question: Can I export all events for an application?
  - id: events.mostRecentBySeverity
    intent: Get the most severe new event
    question: What is the most severe event that has not been processed yet?
  - id: event.get
    intent: Get one event
    question: How do I look up a single event by ID?
  - id: event.patch
    intent: Update one event
    question: How do I change the state of one event?
  phrasing_ops: 9
  slug: losant-events-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Experience Domains API from Losant — 2 operation(s) for experience domains.
  name: Losant Experience Domains API
  phrasing_intents:
  - id: experienceDomains.get
    intent: List an application's experience domains
    question: Which custom domains are configured for my application's experience?
  - id: experienceDomains.post
    intent: Add a custom domain to an application
    question: How do I add a custom domain to my application's experience?
  - id: experienceDomain.get
    intent: Get an experience domain
    question: What are the details of one experience domain?
  - id: experienceDomain.patch
    intent: Update an experience domain
    question: Can I change the SSL certificate on an existing experience domain?
  - id: experienceDomain.delete
    intent: Delete an experience domain
    question: How do I remove a custom domain from my application?
  phrasing_ops: 5
  slug: losant-experience-domains-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Experience Endpoints API from Losant — 4 operation(s) for experience endpoints.
  name: Losant Experience Endpoints API
  phrasing_intents:
  - id: experienceEndpoints.get
    intent: List an application's experience endpoints
    question: Which endpoints are exposed in my application's experience?
  - id: experienceEndpoints.post
    intent: Create an experience endpoint
    question: How do I expose a new device endpoint through the experience?
  - id: experienceEndpoints.stats
    intent: Get experience endpoint request statistics
    question: How many requests have my experience endpoints received?
  - id: experienceEndpoint.get
    intent: Get an experience endpoint
    question: What route and method does a specific experience endpoint use?
  - id: experienceEndpoint.patch
    intent: Update an experience endpoint
    question: How do I change the route or method of an existing experience endpoint?
  - id: experienceEndpoint.delete
    intent: Delete an experience endpoint
    question: How do I remove an endpoint from my experience?
  - id: experienceEndpoint.linkedResources
    intent: List resources linked to an experience endpoint
    question: Which workflows and custom nodes use a given experience endpoint?
  phrasing_ops: 7
  slug: losant-experience-endpoints-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Experience Groups API from Losant — 2 operation(s) for experience groups.
  name: Losant Experience Groups API
  phrasing_intents:
  - id: experienceGroups.get
    intent: List experience groups in an application
    question: Which experience groups exist in my application?
  - id: experienceGroups.post
    intent: Create an experience group
    question: How do I create a new experience group for a set of users?
  - id: experienceGroup.get
    intent: Get an experience group
    question: What users and devices belong to a given experience group?
  - id: experienceGroup.patch
    intent: Update an experience group
    question: How do I rename an existing experience group?
  - id: experienceGroup.delete
    intent: Delete an experience group
    question: How do I remove an experience group?
  phrasing_ops: 5
  slug: losant-experience-groups-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Experience Slugs API from Losant — 2 operation(s) for experience slugs.
  name: Losant Experience Slugs API
  phrasing_intents:
  - id: experienceSlugs.get
    intent: List an application's experience slugs
    question: What experience slugs are configured for my application?
  - id: experienceSlugs.post
    intent: Create an experience slug
    question: How do I add a custom URL to an application?
  - id: experienceSlug.get
    intent: Get an experience slug
    question: What does a specific experience slug point to?
  - id: experienceSlug.patch
    intent: Update an experience slug
    question: Can I change the URL an experience slug points to?
  - id: experienceSlug.delete
    intent: Delete an experience slug
    question: How do I remove a custom URL from an application?
  phrasing_ops: 5
  slug: losant-experience-slugs-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Experience Users API from Losant — 2 operation(s) for experience users.
  name: Losant Experience Users API
  phrasing_intents:
  - id: experienceUsers.get
    intent: List experience users in an application
    question: Who has access to my experience application?
  - id: experienceUsers.post
    intent: Create an experience user
    question: How do I add a new user to my experience application?
  - id: experienceUser.get
    intent: Get an experience user
    question: What email and groups does a specific experience user have?
  - id: experienceUser.patch
    intent: Update an experience user
    question: How do I change an experience user's email or password?
  - id: experienceUser.delete
    intent: Delete an experience user
    question: How do I remove a user from my experience application?
  phrasing_ops: 5
  slug: losant-experience-users-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Experience Versions API from Losant — 2 operation(s) for experience versions.
  name: Losant Experience Versions API
  phrasing_intents:
  - id: experienceVersions.get
    intent: List an application's experience versions
    question: What experience versions exist for my application?
  - id: experienceVersions.post
    intent: Create an experience version
    question: How do I add a new experience version to an application?
  - id: experienceVersion.get
    intent: Get an experience version
    question: What are the details of a specific experience version?
  - id: experienceVersion.patch
    intent: Update an experience version
    question: How do I change the CORS settings of an existing experience version?
  - id: experienceVersion.delete
    intent: Delete an experience version
    question: How do I remove an experience version from an application?
  phrasing_ops: 5
  slug: losant-experience-versions-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Experience Views API from Losant — 3 operation(s) for experience views.
  name: Losant Experience Views API
  phrasing_intents:
  - id: experienceViews.get
    intent: List an application's experience views
    question: What experience views are defined in my application?
  - id: experienceViews.post
    intent: Create an experience view
    question: How do I add a new experience view to an application?
  - id: experienceView.get
    intent: Get an experience view
    question: What layout and type does a particular experience view have?
  - id: experienceView.patch
    intent: Update an experience view
    question: How do I rename an existing experience view?
  - id: experienceView.delete
    intent: Delete an experience view
    question: How do I remove an experience view from an application?
  - id: experienceView.linkedResources
    intent: List resources linked to an experience view
    question: Which workflows and nodes reference a given experience view?
  phrasing_ops: 6
  slug: losant-experience-views-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Experiences API from Losant — 2 operation(s) for experiences.
  name: Losant Experiences API
  phrasing_intents:
  - id: experience.delete
    intent: Delete an application's experience
    question: How do I wipe an application's experience, including users and groups?
  - id: experience.bootstrap
    intent: Bootstrap an application's experience
    question: How do I set up standard views and endpoints for an application's experience?
  phrasing_ops: 2
  slug: losant-experiences-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Files API from Losant — 4 operation(s) for files.
  name: Losant Files API
  phrasing_intents:
  - id: file.get
    intent: Get a file in an application
    question: How do I fetch a file by its ID in an application?
  - id: file.patch
    intent: Reupload a file
    question: How do I replace a file's content in an application?
  - id: file.delete
    intent: Delete a file or directory
    question: How do I delete a file from an application?
  - id: file.move
    intent: Move a file or directory
    question: How do I move a file to another directory?
  - id: file.upload
    intent: Upload a file
    question: How do I upload a file to an application?
  - id: files.get
    intent: List files in an application
    question: What files are stored in an application?
  - id: files.post
    intent: Create a file in an application
    question: How do I create a new file in an application?
  phrasing_ops: 7
  slug: losant-files-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Flow Versions API from Losant — 6 operation(s) for flow versions.
  name: Losant Flow Versions API
  phrasing_intents:
  - id: flowVersions.get
    intent: List versions of a flow
    question: What versions exist for a particular workflow?
  - id: flowVersions.post
    intent: Create or replace a flow version
    question: How do I create a new version of a workflow?
  - id: flowVersions.delete
    intent: Delete flow versions by query
    question: How do I delete several versions of a workflow at once?
  - id: flowVersion.get
    intent: Get a flow version's details
    question: What triggers and nodes make up a specific workflow version?
  - id: flowVersion.patch
    intent: Update a flow version's notes or enabled state
    question: Can I change the notes on a workflow version?
  - id: flowVersion.delete
    intent: Delete a flow version
    question: How do I delete one version of a workflow?
  - id: flowVersion.errors
    intent: Get errors from a flow version's runs
    question: Which devices had errors in a workflow version?
  - id: flowVersion.getLogEntries
    intent: Get recent log entries for a flow version
    question: What did a workflow version log in its recent runs?
  phrasing_ops: 9
  slug: losant-flow-versions-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Flows API from Losant — 11 operation(s) for flows.
  name: Losant Flows API
  phrasing_intents:
  - id: flows.get
    intent: List an application's flows
    question: What flows are defined in my Losant application?
  - id: flows.post
    intent: Create a flow in an application
    question: How do I create a new workflow in an application?
  - id: flows.import
    intent: Import flows and versions into an application
    question: How do I bulk import flows and their versions into an application?
  - id: flows.palette
    intent: Get extra nodes for the flow palette
    question: Which additional nodes are available in the flow palette?
  - id: flows.getByVersion
    intent: List flows by version
    question: How do I see all the flows in a particular version of my application?
  - id: flow.get
    intent: Get a flow's details
    question: What triggers and nodes does a specific flow have?
  - id: flow.patch
    intent: Update a flow's details
    question: How do I rename a flow or change its description?
  - id: flow.delete
    intent: Delete a flow
    question: How do I delete a workflow from an application?
  phrasing_ops: 16
  slug: losant-flows-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Instance Api Tokens API from Losant — 2 operation(s) for instance api tokens.
  name: Losant Instance Api Tokens API
  phrasing_intents:
  - id: instanceApiTokens.get
    intent: List an instance's API tokens
    question: Which API tokens exist on my Losant instance?
  - id: instanceApiTokens.post
    intent: Create an API token for an instance
    question: How do I generate a new API token for an instance?
  - id: instanceApiToken.get
    intent: Get an instance API token
    question: What role and status does a specific instance API token have?
  - id: instanceApiToken.patch
    intent: Update an instance API token
    question: Can I rename an existing instance API token?
  - id: instanceApiToken.delete
    intent: Delete an instance API token
    question: How do I revoke an instance API token?
  phrasing_ops: 5
  slug: losant-instance-api-tokens-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Instance Audit Logs API from Losant — 2 operation(s) for instance audit logs.
  name: Losant Instance Audit Logs API
  phrasing_intents:
  - id: instanceAuditLogs.get
    intent: List an instance's audit logs
    question: Who changed what on my instance and when?
  - id: instanceAuditLog.get
    intent: Get one instance audit log
    question: What does a single audit log entry on my instance say?
  phrasing_ops: 2
  slug: losant-instance-audit-logs-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Instance Custom Nodes API from Losant — 4 operation(s) for instance custom nodes.
  name: Losant Instance Custom Nodes API
  phrasing_intents:
  - id: instanceCustomNodes.get
    intent: List custom nodes on an instance
    question: What custom nodes are defined on my Losant instance?
  - id: instanceCustomNodes.post
    intent: Create a custom node on an instance
    question: How do I add a new custom node to an instance?
  - id: instanceCustomNode.get
    intent: Get a custom node on an instance
    question: What triggers and nodes does a custom node on my instance have?
  - id: instanceCustomNode.patch
    intent: Update a custom node on an instance
    question: Can I rename a custom node on an instance?
  - id: instanceCustomNode.delete
    intent: Delete a custom node from an instance
    question: How do I remove a custom node from an instance?
  - id: instanceCustomNode.errors
    intent: List errors from a custom node's runs
    question: What errors has my custom node hit while running?
  - id: instanceCustomNode.stats
    intent: Get run statistics for a custom node
    question: How many times has a custom node run?
  phrasing_ops: 7
  slug: losant-instance-custom-nodes-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Instance Members API from Losant — 2 operation(s) for instance members.
  name: Losant Instance Members API
  phrasing_intents:
  - id: instanceMembers.get
    intent: List members of an instance
    question: Who are the members of a Losant instance?
  - id: instanceMembers.post
    intent: Add a member to an instance
    question: How do I invite a user to an instance by email?
  - id: instanceMember.get
    intent: Get an instance member
    question: What role does a specific user have on an instance?
  - id: instanceMember.patch
    intent: Change an instance member's role
    question: How do I promote a member to admin on an instance?
  - id: instanceMember.delete
    intent: Remove a member from an instance
    question: How do I remove someone from an instance?
  phrasing_ops: 5
  slug: losant-instance-members-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Instance Notification Rules API from Losant — 4 operation(s) for instance notification rules.
  name: Losant Instance Notification Rules API
  phrasing_intents:
  - id: instanceNotificationRules.get
    intent: List an instance's notification rules
    question: Which notification rules are set up on my instance?
  - id: instanceNotificationRules.post
    intent: Create a notification rule
    question: How do I get an email when a device property crosses a threshold?
  - id: instanceNotificationRule.get
    intent: Get a notification rule
    question: What target and rule config does one notification rule use?
  - id: instanceNotificationRule.patch
    intent: Update a notification rule
    question: Can I change the target query of an existing notification rule?
  - id: instanceNotificationRule.delete
    intent: Delete a notification rule
    question: How do I remove a notification rule I no longer need?
  - id: instanceNotificationRule.evaluate
    intent: Queue a notification rule evaluation
    question: How do I force a notification rule to run right now?
  - id: instanceNotificationRule.logs
    intent: List a notification rule's delivery logs
    question: Did my notification rule actually deliver a message?
  phrasing_ops: 7
  slug: losant-instance-notification-rules-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Instance Org Invites API from Losant — 2 operation(s) for instance org invites.
  name: Losant Instance Org Invites API
  phrasing_intents:
  - id: instanceOrgInvites.get
    intent: List organization invites on an instance
    question: Who has been invited to an instance organization?
  - id: instanceOrgInvites.post
    intent: Invite a member to an instance organization
    question: How do I invite a colleague to an instance organization?
  - id: instanceOrgInvite.get
    intent: Get an organization invite
    question: Has a particular invite been sent to someone?
  - id: instanceOrgInvite.delete
    intent: Revoke an organization invite
    question: How do I cancel an invitation that was sent by mistake?
  - id: instanceOrgInvite.resendInvite
    intent: Resend an organization invite
    question: Can I resend an invitation with a different role?
  phrasing_ops: 5
  slug: losant-instance-org-invites-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Instance Org Members API from Losant — 2 operation(s) for instance org members.
  name: Losant Instance Org Members API
  phrasing_intents:
  - id: instanceOrgMembers.get
    intent: List members of an instance organization
    question: Who are the members of my Losant instance organization?
  - id: instanceOrgMembers.post
    intent: Add a member to an instance organization
    question: How do I invite a new user to my instance organization?
  - id: instanceOrgMember.get
    intent: Get an instance organization member
    question: What role does a specific user have in my instance organization?
  - id: instanceOrgMember.patch
    intent: Change a member's role in an instance organization
    question: How do I change a user's role in my instance organization?
  - id: instanceOrgMember.delete
    intent: Remove a member from an instance organization
    question: How do I remove a user from my instance organization?
  phrasing_ops: 5
  slug: losant-instance-org-members-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Instance Orgs API from Losant — 6 operation(s) for instance orgs.
  name: Losant Instance Orgs API
  phrasing_intents:
  - id: instanceOrgs.get
    intent: List organizations on an instance
    question: Which organizations exist on my Losant instance?
  - id: instanceOrgs.post
    intent: Create an organization on an instance
    question: How do I create a new organization in my instance?
  - id: instanceOrg.get
    intent: Get an organization on an instance
    question: What are the details of one organization on my instance?
  - id: instanceOrg.patch
    intent: Update an organization on an instance
    question: Can I rename an organization or change its limits?
  - id: instanceOrg.delete
    intent: Delete an organization from an instance
    question: How do I delete an organization from my instance?
  - id: instanceOrg.deviceCounts
    intent: Get device counts for an organization
    question: How many devices has my organization had each day?
  - id: instanceOrg.notebookMinuteCounts
    intent: Get notebook usage for an organization
    question: How many notebook execution minutes has my organization used?
  - id: instanceOrg.payloadCounts
    intent: Get payload counts for an organization
    question: How many payloads has my organization received?
  phrasing_ops: 9
  slug: losant-instance-orgs-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Instance Sandboxes API from Losant — 7 operation(s) for instance sandboxes.
  name: Losant Instance Sandboxes API
  slug: losant-instance-sandboxes-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Instances API from Losant — 8 operation(s) for instances.
  name: Losant Instances API
  phrasing_intents:
  - id: instances.get
    intent: List platform instances
    question: Which Losant instances exist in my organization?
  - id: instance.get
    intent: Get a platform instance
    question: What are the details of one instance?
  - id: instance.patch
    intent: Update an instance's settings
    question: Can I change the MFA mode on an instance?
  - id: instance.deviceCounts
    intent: Get device counts for an instance
    question: How many devices did an instance have each day?
  - id: instance.generateReport
    intent: Generate a CSV report for an instance
    question: Can I get a CSV report of an instance's stats?
  - id: instance.historicalSummaries
    intent: Get historical summaries for an instance
    question: What were the historical summaries for an instance?
  - id: instance.notebookMinuteCounts
    intent: Get notebook usage for an instance
    question: How much notebook execution time did an instance use?
  - id: instance.payloadCounts
    intent: Get payload counts for an instance
    question: How many payloads did an instance send?
  phrasing_ops: 9
  slug: losant-instances-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Integrations API from Losant — 2 operation(s) for integrations.
  name: Losant Integrations API
  phrasing_intents:
  - id: integrations.get
    intent: List an application's integrations
    question: Which integrations are set up on my Losant application?
  - id: integrations.post
    intent: Create an integration on an application
    question: How do I connect a new integration to my application?
  - id: integration.get
    intent: Get an integration's details
    question: What type and topics does a specific integration use?
  - id: integration.patch
    intent: Update an integration
    question: How do I rename an existing integration?
  - id: integration.delete
    intent: Delete an integration
    question: How do I remove an integration from an application?
  phrasing_ops: 5
  slug: losant-integrations-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Me API from Losant — 17 operation(s) for me.
  name: Losant Me API
  phrasing_intents:
  - id: me.get
    intent: Get my own user profile
    question: What are my own user details in Losant?
  - id: me.patch
    intent: Update my own user profile
    question: How do I change my own email or phone number?
  - id: me.changePassword
    intent: Change my own password
    question: How do I change my own password?
  - id: me.delete
    intent: Delete my own user account
    question: How do I permanently delete my own user account?
  - id: me.deviceCounts
    intent: Get my device counts over time
    question: How many devices did I have each day over a period?
  - id: me.disableTwoFactorAuth
    intent: Turn off two-factor auth for myself
    question: How do I turn off two-factor authentication on my own account?
  - id: me.disconnectGithub
    intent: Disconnect my GitHub account
    question: How do I unlink my GitHub account from Losant?
  - id: me.enableTwoFactorAuth
    intent: Enable two-factor authentication
    question: How do I turn on multi-factor authentication for my user?
  phrasing_ops: 20
  slug: losant-me-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Notebooks API from Losant — 8 operation(s) for notebooks.
  name: Losant Notebooks API
  phrasing_intents:
  - id: notebooks.get
    intent: List an application's notebooks
    question: Which Jupyter notebooks are defined in my Losant application?
  - id: notebooks.post
    intent: Create a notebook in an application
    question: How do I create a new Jupyter notebook in an application?
  - id: notebook.get
    intent: Get a notebook's details
    question: What inputs and outputs does a particular notebook have?
  - id: notebook.patch
    intent: Update a notebook's inputs, outputs or image version
    question: Can I change the inputs or outputs of an existing notebook?
  - id: notebook.delete
    intent: Delete a notebook
    question: How do I delete a notebook from an application?
  - id: notebook.cancelExecution
    intent: Cancel a notebook execution
    question: How do I stop a notebook execution that is still running?
  - id: notebook.execute
    intent: Run a notebook
    question: How do I trigger a notebook to run?
  - id: notebook.logs
    intent: Get a notebook's execution logs
    question: What happened during the last few runs of a notebook?
  phrasing_ops: 11
  slug: losant-notebooks-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Org Invites API from Losant — 1 operation(s) for org invites.
  name: Losant Org Invites API
  phrasing_intents:
  - id: orgInvites.get
    intent: Get an organization invite
    question: What is the status of an invite I was sent to an organization?
  - id: orgInvites.post
    intent: Accept or reject an organization invite
    question: How do I accept an organization invite?
  phrasing_ops: 2
  slug: losant-org-invites-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Orgs API from Losant — 9 operation(s) for orgs.
  name: Losant Orgs API
  phrasing_intents:
  - id: orgs.get
    intent: List my organizations
    question: Which organizations am I a member of?
  - id: orgs.post
    intent: Create an organization
    question: How do I create a new organization?
  - id: org.get
    intent: Get an organization
    question: What are the details of one organization?
  - id: org.patch
    intent: Update an organization
    question: Can I change an organization's name or plan?
  - id: org.delete
    intent: Delete an organization
    question: How do I delete an organization?
  - id: org.deviceCounts
    intent: Get device counts for an org
    question: How many devices did my organization have each day?
  - id: org.pendingInvites
    intent: List pending invites to an org
    question: Who is still waiting to accept an invite to my organization?
  - id: org.inviteMember
    intent: Invite someone to an organization
    question: How do I invite a new person to my organization?
  phrasing_ops: 15
  slug: losant-orgs-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Private Files API from Losant — 4 operation(s) for private files.
  name: Losant Private Files API
  phrasing_intents:
  - id: privateFiles.get
    intent: List private files in an application
    question: Which private files are stored in my application?
  - id: privateFiles.post
    intent: Create a private file
    question: How do I upload a private file to an application?
  - id: privateFile.get
    intent: Get a private file
    question: How do I look up one private file by ID?
  - id: privateFile.patch
    intent: Reupload a private file
    question: How do I replace the contents of a private file?
  - id: privateFile.delete
    intent: Delete a private file or directory
    question: How do I delete a private file?
  - id: privateFile.move
    intent: Move a private file or directory
    question: How do I move a private file to another directory?
  - id: privateFile.upload
    intent: Upload the contents of a private file
    question: How do I upload the actual bytes of a private file?
  phrasing_ops: 7
  slug: losant-private-files-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Resource Jobs API from Losant — 5 operation(s) for resource jobs.
  name: Losant Resource Jobs API
  phrasing_intents:
  - id: resourceJobs.get
    intent: List an application's resource jobs
    question: Which resource jobs are queued or running in my application?
  - id: resourceJobs.post
    intent: Create a resource job
    question: How do I queue a resource job that runs a query against a data table?
  - id: resourceJob.get
    intent: Get a resource job
    question: What query and concurrency settings does a particular resource job use?
  - id: resourceJob.patch
    intent: Update a resource job
    question: Can I change the query a resource job runs?
  - id: resourceJob.delete
    intent: Delete a resource job
    question: How do I delete a resource job I no longer need?
  - id: resourceJob.cancelExecution
    intent: Cancel a resource job execution
    question: How do I stop a resource job execution that is taking too long?
  - id: resourceJob.execute
    intent: Queue a resource job execution
    question: How do I run a resource job on demand right now?
  - id: resourceJob.logs
    intent: Get logs for a resource job
    question: Where can I see the execution logs of a resource job?
  phrasing_ops: 8
  slug: losant-resource-jobs-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The User Api Tokens API from Losant — 2 operation(s) for user api tokens.
  name: Losant User Api Tokens API
  phrasing_intents:
  - id: userApiTokens.get
    intent: List my API tokens
    question: Which API tokens have I created?
  - id: userApiTokens.post
    intent: Create an API token
    question: How do I generate a new API token for my own account?
  - id: userApiToken.get
    intent: Get an API token
    question: What scope and status does a particular API token have?
  - id: userApiToken.patch
    intent: Update an API token
    question: Can I rename an API token or change its default role?
  - id: userApiToken.delete
    intent: Delete an API token
    question: How do I revoke an API token I no longer use?
  phrasing_ops: 5
  slug: losant-user-api-tokens-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The User Oauth Clients API from Losant — 2 operation(s) for user oauth clients.
  name: Losant User Oauth Clients API
  phrasing_intents:
  - id: userOauthClients.get
    intent: List my private OAuth clients
    question: Which private OAuth clients have I registered?
  - id: userOauthClients.post
    intent: Create a private OAuth client
    question: How do I register a new private OAuth client?
  - id: userOauthClient.get
    intent: Get a private OAuth client
    question: What redirect URIs and scopes does one of my OAuth clients have?
  - id: userOauthClient.patch
    intent: Update a private OAuth client
    question: Can I change the redirect URIs of an existing OAuth client?
  - id: userOauthClient.delete
    intent: Delete a private OAuth client
    question: How do I revoke a private OAuth client I no longer use?
  phrasing_ops: 5
  slug: losant-user-oauth-clients-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The User Oauth Tokens API from Losant — 2 operation(s) for user oauth tokens.
  name: Losant User Oauth Tokens API
  phrasing_intents:
  - id: userOauthTokens.get
    intent: List my OAuth tokens
    question: Which OAuth tokens have I created for my account?
  - id: userOauthTokens.post
    intent: Create an OAuth token
    question: How do I generate a new OAuth token for my account?
  - id: userOauthToken.get
    intent: Get an OAuth token
    question: What scopes and roles does a specific OAuth token have?
  - id: userOauthToken.patch
    intent: Update an OAuth token
    question: Can I rename an OAuth token or change its description?
  - id: userOauthToken.delete
    intent: Delete an OAuth token
    question: How do I revoke an OAuth token I no longer use?
  phrasing_ops: 5
  slug: losant-user-oauth-tokens-api
- baseURL: https://api.losant.com
  baseurl_source: spec
  description: The Webhooks API from Losant — 2 operation(s) for webhooks.
  name: Losant Webhooks API
  phrasing_intents:
  - id: webhooks.get
    intent: List an application's webhooks
    question: Which webhooks are configured for my application?
  - id: webhooks.post
    intent: Create a webhook for an application
    question: How do I send device data to a webhook URL?
  - id: webhook.get
    intent: Get one webhook's details
    question: What URL and settings does a specific webhook use?
  - id: webhook.patch
    intent: Update a webhook's settings
    question: How do I change the URL of an existing webhook?
  - id: webhook.delete
    intent: Delete a webhook
    question: How do I remove a webhook from my application?
  phrasing_ops: 5
  slug: losant-webhooks-api
artifact_total: 103
asyncapis:
- description: ''
  name: Losant Event Surface
  slug: losant-event-surface
collections:
- collection_type: postman
  name: Losant Application API
  slug: postman-losant-application-api
- collection_type: postman
  name: Losant Application Authentication and Account API
  slug: postman-losant-authentication-and-account-api
- collection_type: postman
  name: Losant Application Data and Data Tables API
  slug: postman-losant-data-and-data-tables-api
- collection_type: postman
  name: Losant Application Device API
  slug: postman-losant-device-api
- collection_type: postman
  name: Losant Application Edge and Embedded Compute API
  slug: postman-losant-edge-and-embedded-compute-api
- collection_type: postman
  name: Losant Application Enterprise Instance API
  slug: postman-losant-enterprise-instance-api
- collection_type: postman
  name: Losant Application Experience API
  slug: postman-losant-experience-api
- collection_type: postman
  name: Losant Application Notebooks API
  slug: postman-losant-notebooks-api
- collection_type: postman
  name: Losant Application Workflow Engine API
  slug: postman-losant-workflow-engine-api
common:
- group: other
  href: https://artifacts.apis.io/losant/capabilities/losant-capability-edges.yml
  title: Losant Business Capability Map
  type: CapabilityMap
  url: capabilities/losant-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.losant.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/losant/overview
- group: agent
  href: https://artifacts.apis.io/losant/agentic-access/losant-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/losant-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/losant/security/losant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/losant-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/losant/authentication/losant-authentication.yml
  title: ''
  type: Authentication
  url: authentication/losant-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.losant.com/
- group: docs
  title: Losant Documentation
  type: Documentation
  url: https://docs.losant.com/
- group: start
  title: Getting Started Walkthrough
  type: GettingStarted
  url: https://docs.losant.com/getting-started/walkthrough/
- group: docs
  title: REST API Overview
  type: Documentation
  url: https://docs.losant.com/rest-api/overview/
- group: docs
  title: MQTT Specification
  type: Documentation
  url: https://docs.losant.com/mqtt/overview/
- group: docs
  title: Losant CLI
  type: Documentation
  url: https://docs.losant.com/cli/overview/
- group: other
  title: Losant University
  type: Education
  url: https://docs.losant.com/university/overview/
- group: other
  title: Application Template Library
  type: Templates
  url: https://docs.losant.com/template-library/overview/
- group: docs
  title: Workflow Lab
  type: Documentation
  url: https://docs.losant.com/workflow-lab/overview/
- group: docs
  title: Solution Guides
  type: Guides
  url: https://docs.losant.com/guides/overview/
- group: build
  title: Losant on GitHub
  type: SourceCode
  url: https://github.com/Losant
- group: build
  title: Node.js / JavaScript REST Client
  type: SDKs
  url: https://github.com/Losant/losant-rest-js
- group: build
  title: Python REST Client
  type: SDKs
  url: https://github.com/Losant/losant-rest-python
- group: build
  title: Ruby REST Client
  type: SDKs
  url: https://github.com/Losant/losant-rest-ruby
- group: build
  title: Node.js MQTT Client
  type: SDKs
  url: https://github.com/Losant/losant-mqtt-js
- group: build
  title: Python MQTT Client
  type: SDKs
  url: https://github.com/Losant/losant-mqtt-python
- group: build
  title: Ruby MQTT Client
  type: SDKs
  url: https://github.com/Losant/losant-mqtt-ruby
- group: build
  title: Arduino MQTT Client
  type: SDKs
  url: https://github.com/Losant/losant-mqtt-arduino
- group: build
  title: ESP-IDF (ESP32) MQTT Client
  type: SDKs
  url: https://github.com/Losant/losant-esp-idf-esp32
- group: build
  title: Losant CLI Source
  type: CLI
  url: https://github.com/Losant/losant-cli
- group: build
  title: Embedded Edge Agent (EEA) Examples
  type: SourceCode
  url: https://github.com/Losant/eea-examples
- group: build
  title: Notebook Examples
  type: SourceCode
  url: https://github.com/Losant/notebook-examples
- group: build
  title: Application Templates
  type: SourceCode
  url: https://github.com/Losant/application-templates
- group: build
  title: Community Workflow Node Catalog
  type: SourceCode
  url: https://github.com/Losant/workflow-node-catalog
- group: company
  title: Losant Blog
  type: Blog
  url: https://www.losant.com/blog
- group: operate
  title: Losant Status
  type: StatusPage
  url: https://status.losant.com/
- group: commercial
  title: Pricing (Custom / Contact Sales)
  type: Pricing
  url: https://www.losant.com/pricing
- group: operate
  title: Contact Losant
  type: Support
  url: https://www.losant.com/contact
- group: company
  title: Losant on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/losant/
- group: company
  title: Losant on X
  type: Twitter
  url: https://x.com/losantiot
- group: commercial
  href: https://artifacts.apis.io/losant/plans/losant-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/losant-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/losant/rate-limits/losant-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/losant-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/losant/finops/losant-finops.yml
  title: ''
  type: FinOps
  url: finops/losant-finops.yml
- group: design
  href: https://artifacts.apis.io/losant/vocabulary/losant-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/losant-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/losant/rules/losant-rules.yml
  title: ''
  type: SpectralRules
  url: rules/losant-rules.yml
- group: design
  href: https://artifacts.apis.io/losant/json-ld/losant-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/losant-context.jsonld
- group: build
  href: https://artifacts.apis.io/losant/packages/losant-packages.yml
  title: Losant first-party SDKs and packages
  type: Packages
  url: packages/losant-packages.yml
- group: agent
  href: https://artifacts.apis.io/losant/well-known/losant-well-known.yml
  title: Losant .well-known discovery documents
  type: WellKnown
  url: well-known/losant-well-known.yml
- group: agent
  href: https://artifacts.apis.io/losant/mcp/losant-mcp.yml
  title: Losant MCP Server
  type: MCPServer
  url: mcp/losant-mcp.yml
- group: agent
  title: Losant hosted MCP endpoint
  type: MCPServer
  url: https://mcp.losant.com/mcp
- group: build
  href: https://artifacts.apis.io/losant/mcp/losant-tool-crosswalk.yml
  title: MCP tools to REST operations crosswalk
  type: ToolCrosswalk
  url: mcp/losant-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/losant/llms/losant-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/losant-llms.txt
- group: design
  href: https://artifacts.apis.io/losant/conformance/losant-conformance.yml
  title: ''
  type: Conformance
  url: conformance/losant-conformance.yml
- group: auth
  title: Losant Security Overview (SOC 2, ISO 27001)
  type: Compliance
  url: https://docs.losant.com/references/security/
- group: design
  href: https://artifacts.apis.io/losant/errors/losant-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/losant-problem-types.yml
- group: design
  href: https://artifacts.apis.io/losant/lifecycle/losant-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/losant-lifecycle.yml
- group: operate
  title: Gateway Edge Agent version support and end-of-life policy
  type: Deprecation
  url: https://docs.losant.com/edge-compute/gateway-edge-agent/changelog/
- group: auth
  href: https://artifacts.apis.io/losant/scopes/losant-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/losant-scopes.yml
- group: auth
  href: https://artifacts.apis.io/losant/security/losant-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/losant-vulnerability-disclosure.yml
- group: auth
  title: Losant security policy and vulnerability reporting
  type: Security
  url: https://github.com/Losant/losant-mcp-server/blob/main/SECURITY.md
- group: start
  href: https://artifacts.apis.io/losant/sandbox/losant-sandbox.yml
  title: Losant Developer Sandbox and test facilities
  type: Sandbox
  url: sandbox/losant-sandbox.yml
- group: design
  href: https://artifacts.apis.io/losant/conventions/losant-conventions.yml
  title: Losant API conventions and reversibility
  type: Conventions
  url: conventions/losant-conventions.yml
- group: operate
  href: https://artifacts.apis.io/losant/changelog/losant-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/losant-changelog.yml
- group: build
  href: https://artifacts.apis.io/losant/cli/losant-cli.yml
  title: Losant CLI command surface
  type: CLI
  url: cli/losant-cli.yml
- group: design
  href: https://artifacts.apis.io/losant/data-model/losant-data-model.yml
  title: ''
  type: DataModel
  url: data-model/losant-data-model.yml
- group: design
  href: https://artifacts.apis.io/losant/asyncapi/losant-event-surface.yml
  title: Losant event surface - MQTT topics and application webhooks
  type: Webhooks
  url: asyncapi/losant-event-surface.yml
- group: agent
  href: https://artifacts.apis.io/losant/skills/_index.yml
  title: Losant Agent Skills
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/losant/overlays/losant-application-api-overlay.yaml
  title: Application API overlay
  type: Overlay
  url: overlays/losant-application-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/losant/overlays/losant-authentication-and-account-api-overlay.yaml
  title: Authentication and Account API overlay
  type: Overlay
  url: overlays/losant-authentication-and-account-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/losant/overlays/losant-data-and-data-tables-api-overlay.yaml
  title: Data and Data Tables API overlay
  type: Overlay
  url: overlays/losant-data-and-data-tables-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/losant/overlays/losant-device-api-overlay.yaml
  title: Device API overlay
  type: Overlay
  url: overlays/losant-device-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/losant/overlays/losant-edge-and-embedded-compute-api-overlay.yaml
  title: Edge and Embedded Compute API overlay
  type: Overlay
  url: overlays/losant-edge-and-embedded-compute-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/losant/overlays/losant-enterprise-instance-api-overlay.yaml
  title: Enterprise Instance API overlay
  type: Overlay
  url: overlays/losant-enterprise-instance-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/losant/overlays/losant-experience-api-overlay.yaml
  title: Experience API overlay
  type: Overlay
  url: overlays/losant-experience-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/losant/overlays/losant-notebooks-api-overlay.yaml
  title: Notebooks API overlay
  type: Overlay
  url: overlays/losant-notebooks-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/losant/overlays/losant-workflow-engine-api-overlay.yaml
  title: Workflow Engine API overlay
  type: Overlay
  url: overlays/losant-workflow-engine-api-overlay.yaml
- group: docs
  title: Losant REST API reference
  type: APIReference
  url: https://docs.losant.com/rest-api/overview/
- group: build
  title: Losant on GitHub
  type: GitHubOrganization
  url: https://github.com/Losant
- group: start
  title: Create a free Losant account
  type: SignUp
  url: https://accounts.losant.com/create-account
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.losant.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.losant.com/legal/privacy-policy
- group: operate
  title: Losant Forums
  type: Community
  url: https://forums.losant.com/
- group: start
  title: Losant
  type: DeveloperPortal
  url: https://www.losant.com/
- group: other
  title: SUSE (acquired Losant)
  type: ParentCompany
  url: https://www.suse.com/news/suse-acquires-losant
- group: commercial
  href: https://artifacts.apis.io/losant/terms/losant-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/losant-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/losant/privacy/losant-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/losant-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/losant/deprecation/losant-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/losant-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/losant/compliance/losant-compliance.yml
  title: ''
  type: Attestations
  url: compliance/losant-compliance.yml
- group: other
  href: https://artifacts.apis.io/losant/eligibility/losant-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/losant-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/losant/data-license/losant-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/losant-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/losant/losant-mcp-server
created: '2026-05-25'
description: Losant is an Enterprise IoT Platform that lets product teams build connected experiences, manage fleets of devices, orchestrate edge and embedded compute, and visualize and act on IoT data. The platform exposes a comprehensive REST API (the Platform API) covering applications, devices, data tables, time-series data, events, workflows (visual workflow engine), edge and embedded deployments, end-user experiences, notebooks, files, integrations, webhooks, dashboards, organizations, audit logs, and self-hosted enterprise instance administration. Devices may also connect via MQTT. Customers include industrial, smart-building, agriculture, and connected-product companies; Losant emphasizes white-labeled end-user experiences ("Experiences") and edge compute on Linux gateways plus microcontrollers via the Embedded Edge Agent (EEA). Losant also ships a hosted, OAuth 2.0-protected Model Context Protocol (MCP) server at https://mcp.losant.com/mcp so AI assistants can query and write application
  configuration and telemetry. Losant was acquired by SUSE, which is folding the platform into an open process automation offering for Industrial IoT.
examples:
- key_count: 4
  name: Losant Application Api Create Application Example
  slug: losant-application-api-create-application-example
- key_count: 4
  name: Losant Application Api Get Application Example
  slug: losant-application-api-get-application-example
- key_count: 4
  name: Losant Auth Api Authenticate Device Example
  slug: losant-auth-api-authenticate-device-example
- key_count: 4
  name: Losant Auth Api Authenticate User Example
  slug: losant-auth-api-authenticate-user-example
- key_count: 4
  name: Losant Data Api Last Value Query Example
  slug: losant-data-api-last-value-query-example
- key_count: 4
  name: Losant Data Api Time Series Query Example
  slug: losant-data-api-time-series-query-example
- key_count: 4
  name: Losant Device Api Send Command Example
  slug: losant-device-api-send-command-example
- key_count: 4
  name: Losant Device Api Send State Example
  slug: losant-device-api-send-state-example
- key_count: 4
  name: Losant Edge Api Release Edge Deployment Example
  slug: losant-edge-api-release-edge-deployment-example
- key_count: 4
  name: Losant Experience Api Create Experience User Example
  slug: losant-experience-api-create-experience-user-example
- key_count: 4
  name: Losant Notebook Api Execute Notebook Example
  slug: losant-notebook-api-execute-notebook-example
- key_count: 4
  name: Losant Workflow Api Create Flow Example
  slug: losant-workflow-api-create-flow-example
finops:
- has_sources: false
  method: generated
  name: Losant Finops
  primary_unit: ''
  service_category: ''
  slug: losant-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/losant.png
json_schemas:
- name: Losant Application
  property_count: 19
  slug: losant-application
- name: Losant DataTable
  property_count: 8
  slug: losant-data-table
- name: Losant Device
  property_count: 18
  slug: losant-device
- name: Losant EdgeDeployment
  property_count: 17
  slug: losant-edge-deployment
- name: Losant Event
  property_count: 18
  slug: losant-event
- name: Losant ExperienceUser
  property_count: 14
  slug: losant-experience-user
- name: Losant Flow
  property_count: 27
  slug: losant-flow
- name: Losant Notebook
  property_count: 13
  slug: losant-notebook
json_structures:
- name: Losant Application Structure
  property_count: 19
  slug: losant-application-structure
- name: Losant Data Structure
  property_count: 0
  slug: losant-data-structure
- name: Losant Device Structure
  property_count: 18
  slug: losant-device-structure
- name: Losant Flow Structure
  property_count: 27
  slug: losant-flow-structure
jsonld:
- class_count: 20
  name: Losant Context
  property_count: 7
  slug: losant-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.losant.com over HTTP requiring OAuth; 3 tools listed.
  name: Losant MCP Server
  slug: losant
modified: '2026-08-26'
name: Losant
nav: Providers
network: true
overview: 'Losant publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 53 APIs, including Application Api Tokens API, Application Certificate Authorities API, Application Certificates API, and 50 more. Tagged areas include IoT, Devices, Edge Compute, Embedded, and MQTT.


  The Losant catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Losant''s developer surface includes authentication, developer portal, documentation, getting-started guide, CLI, engineering blog, pricing, and 80 more developer resources.'
plans:
- name: Losant Plans Pricing
  plan_count: 4
  slug: losant-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 17
  name: Losant Rate Limits
  slug: losant-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Losant — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: losant-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Losant API Rules
  rule_count: 5
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 3
  slug: losant-rules
scopes:
- name: Losant Scopes
  scope_count: 7
  slug: losant-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: exemplar
  composite: 76.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 66.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 76.06
  coverage:
    artifact_dirs: 48
    catalog_earned: 68.0
    catalog_earned_first_party: 24.0
    catalog_gap: 47.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 45.5
    contract_quality: 31.7
    developer_ergonomics: 94.3
    discoverability: 51.7
    operational_transparency: 90.5
  previous_composite: 76.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 53
      marker_coverage: 100.0
      total: 53
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/losant/losant-2026-06-20T184729.png
security:
- kind: authentication
  name: Losant Authentication
  slug: losant-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Losant Domain Security
  slug: losant-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Losant Vulnerability Disclosure
  slug: losant-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 4
skills:
- name: losant-data-tables-and-export
  slug: losant-data-tables-and-export
  url: https://artifacts.apis.io/losant/skills/losant-data-tables-and-export.md
- name: losant-ingest-via-webhook
  slug: losant-ingest-via-webhook
  url: https://artifacts.apis.io/losant/skills/losant-ingest-via-webhook.md
- name: losant-provision-devices
  slug: losant-provision-devices
  url: https://artifacts.apis.io/losant/skills/losant-provision-devices.md
- name: losant-publish-an-experience
  slug: losant-publish-an-experience
  url: https://artifacts.apis.io/losant/skills/losant-publish-an-experience.md
slug: losant
tags:
- IoT
- Devices
- Edge Compute
- Embedded
- MQTT
- Industrial IoT
- Telemetry
- Workflow Automation
- Visual Workflow Engine
- Dashboards
- Time Series
- Connected Products
- Enterprise
website: https://www.losant.com/
---
