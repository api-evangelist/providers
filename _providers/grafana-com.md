---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 218
  human_in_the_loop: 37
  name: Grafana Agentic Access
  operation_count: 418
  slug: grafana-com-agentic-access
  summary_line: 418 operations · 218 acting · 37 human-in-the-loop
api_count: 1
apis:
- description: Manage Grafana Cloud stacks (instances), plugins, data sources, regions, access policies, and tokens at `https://grafana.com/api`. Authenticated with Cloud Access Policy bearer tokens. The recommended
  name: Grafana Cloud API
  slug: grafana-cloud-api
- description: Query and push logs to Grafana Loki. Endpoints include `/loki/api/v1/push` (log ingestion), `/loki/api/v1/query` and `/query_range` (LogQL), `/loki/api/v1/labels`, `/loki/api/v1/series`, `/loki/api/v1
  name: Grafana Loki HTTP API
  slug: loki-http-api
- description: Horizontally scalable, multi-tenant, long-term Prometheus-compatible metrics storage. Exposes Prometheus remote-write at `/api/v1/push`, the full Prometheus query API (`/api/v1/query`, `/query_range`,
  name: Grafana Mimir HTTP API
  slug: mimir-http-api
- description: High-volume, minimal-dependency distributed tracing backend. Supports OTLP ingestion, trace lookup by ID (`/api/traces/{traceID}`), TraceQL search (`/api/search`), tag and value listing, and metrics d
  name: Grafana Tempo HTTP API
  slug: tempo-http-api
- description: 'Continuous profiling backend. Ingest pprof and Pyroscope-format CPU, memory, and lock profiles, query flame graphs and merge profiles, and run profile-based comparisons. Pyroscope merged with Grafana '
  name: Grafana Pyroscope HTTP API
  slug: pyroscope-http-api
- description: Programmatically trigger, list, and manage cloud-hosted k6 load tests, projects, organizations, test runs, thresholds, and results. Pairs with the open-source `k6` CLI for JavaScript-authored performa
  name: Grafana k6 Cloud API
  slug: k6-cloud-api
- description: Programmatic access to OnCall alert groups, integrations, escalation chains, schedules, on-call shifts, routes, slack channels, webhooks, and users. Powers on-call rotation management and alert routin
  name: Grafana OnCall API
  slug: oncall-api
- description: Create and manage synthetic probes (HTTP, HTTPS, DNS, TCP, ICMP/ping, traceroute, multi-step scripted browser, gRPC) executed from Grafana Labs' global probe network plus optional private probes. Resu
  name: Grafana Synthetic Monitoring API
  slug: synthetic-monitoring-api
- baseURL: /api
  baseurl_source: spec
  description: 'The API can be used to create, update, get and list roles, and create or remove built-in role assignments. To use the API, you would need to enable fine-grained access control. This only available in '
  name: Grafana Access Control API
  phrasing_intents:
  - id: listRoles
    intent: List all roles
    question: What roles exist in my Grafana organization?
  - id: createRole
    intent: Create a custom role
    question: How do I create a custom role with its own set of permissions?
  - id: getRole
    intent: Get a role
    question: What permissions does a given role grant?
  - id: updateRole
    intent: Update a custom role
    question: How do I change the permissions of an existing custom role?
  - id: deleteRole
    intent: Delete a custom role
    question: How do I delete a custom role?
  - id: getRoleAssignments
    intent: List who a role is assigned to
    question: Which users and teams hold a particular role?
  - id: setRoleAssignments
    intent: Replace a role's assignments
    question: How do I replace the users and teams assigned to a role?
  - id: getAccessControlStatus
    intent: Check if fine-grained access control is on
    question: Is fine-grained access control enabled in my Grafana instance?
  phrasing_ops: 25
  slug: grafana-com-access-control-api
- baseURL: /api
  baseurl_source: spec
  description: The Admin HTTP API does not currently work with an API Token. API Tokens are currently only linked to an organization and an organization role. They cannot be given the permission of server admin, onl
  name: Grafana Admin API
  phrasing_intents:
  - id: adminGetSettings
    intent: Get Grafana admin settings
    question: How do I read the current Grafana admin settings?
  - id: adminGetStats
    intent: Get Grafana server statistics
    question: What server stats does Grafana expose to admins?
  phrasing_ops: 2
  slug: grafana-com-admin-api
- baseURL: /api
  baseurl_source: spec
  description: The admin_ldap API from Grafana — 5 operation(s) for admin_ldap.
  name: Grafana Admin Ldap API
  phrasing_intents:
  - id: getSyncStatus
    intent: Check the LDAP sync background job
    question: Is the LDAP background sync currently running?
  - id: reloadLDAPCfg
    intent: Reload the LDAP configuration
    question: How do I reload the LDAP configuration without restarting Grafana?
  - id: getLDAPStatus
    intent: Test connections to all LDAP servers
    question: Can Grafana reach each of its configured LDAP servers?
  - id: postSyncUserWithLDAP
    intent: Enable a user for LDAP sync
    question: How do I start syncing a Grafana user with LDAP?
  - id: getUserFromLDAP
    intent: Look up a user in LDAP
    question: What does LDAP return for a given username?
  phrasing_ops: 5
  slug: grafana-com-admin-ldap-api
- baseURL: /api
  baseurl_source: spec
  description: The admin_provisioning API from Grafana — 4 operation(s) for admin_provisioning.
  name: Grafana Admin Provisioning API
  phrasing_intents:
  - id: adminProvisioningReloadAccessControl
    intent: Reload the access control provisioning config
    question: How do I reload the access control provisioning configuration?
  - id: adminProvisioningReloadDashboards
    intent: Reload dashboard provisioning configs
    question: How do I reload dashboard provisioning configurations?
  - id: adminProvisioningReloadDatasources
    intent: Reload data source provisioning configs
    question: How do I reload data source provisioning configurations?
  - id: adminProvisioningReloadPlugins
    intent: Reload plugin provisioning configs
    question: How do I reload plugin provisioning configurations?
  phrasing_ops: 4
  slug: grafana-com-admin-provisioning-api
- baseURL: /api
  baseurl_source: spec
  description: The admin_users API from Grafana — 11 operation(s) for admin_users.
  name: Grafana Admin Users API
  phrasing_intents:
  - id: adminCreateUser
    intent: Create a global admin user
    question: How do I add a new global admin user through the API?
  - id: adminDeleteUser
    intent: Delete a global user
    question: How do I permanently remove a global admin user?
  - id: adminGetUserAuthTokens
    intent: List a user's active auth tokens
    question: Which devices is a user logged in from?
  - id: adminDisableUser
    intent: Disable a global user
    question: How do I disable a global admin user?
  - id: adminEnableUser
    intent: Enable a disabled global user
    question: How do I reactivate a disabled admin user?
  - id: adminLogoutUser
    intent: Log out a user from all devices
    question: How do I force a user off every device at once?
  - id: adminUpdateUserPassword
    intent: Set a user's password
    question: How do I reset a user's password?
  - id: adminUpdateUserPermissions
    intent: Grant or revoke admin privileges
    question: How do I make a user a Grafana admin?
  phrasing_ops: 11
  slug: grafana-com-admin-users-api
- baseURL: /api
  baseurl_source: spec
  description: Grafana Annotations feature released in Grafana 4.6. Annotations are saved in the Grafana database (sqlite, mysql or postgres). Annotations can be organization annotations that can be shown on any das
  name: Grafana Annotations API
  phrasing_intents:
  - id: getAnnotations
    intent: List annotations
    question: How do I find annotations created by a specific user?
  - id: postAnnotation
    intent: Create an annotation
    question: How do I add a user annotation to a dashboard?
  - id: postGraphiteAnnotation
    intent: Create a Graphite-style annotation
    question: How do I send a Graphite event annotation?
  - id: massDeleteAnnotations
    intent: Delete several annotations
    question: How do I delete multiple annotations at once?
  - id: getAnnotationTags
    intent: List annotation tags
    question: What tags have been used in annotations?
  - id: getAnnotationByID
    intent: Get an annotation
    question: How do I read one annotation by its ID?
  - id: updateAnnotation
    intent: Replace an annotation
    question: How do I overwrite every field of an annotation?
  - id: deleteAnnotationByID
    intent: Delete an annotation
    question: How do I delete a single annotation by ID?
  phrasing_ops: 10
  slug: grafana-com-annotations-api
- baseURL: /api
  baseurl_source: spec
  description: The convert_prometheus API from Grafana — 6 operation(s) for convert_prometheus.
  name: Grafana Convert Prometheus API
  phrasing_intents:
  - id: RouteConvertPrometheusCortexGetRules
    intent: List Cortex Prometheus alert rules
    question: Which alert rules did I import from a Cortex Prometheus source?
  - id: RouteConvertPrometheusCortexPostRuleGroups
    intent: Convert Cortex Prometheus rule groups
    question: How do I convert a batch of Cortex Prometheus rule groups into Grafana-managed rules?
  - id: RouteConvertPrometheusCortexGetNamespace
    intent: Get Cortex alert rules imported from Prometheus
    question: Can I read Cortex alert rules from a Prometheus-compatible import namespace?
  - id: RouteConvertPrometheusCortexPostRuleGroup
    intent: Convert a Cortex rule group to Grafana rules
    question: How do I push a Cortex rule group into Grafana alerting?
  - id: RouteConvertPrometheusCortexDeleteNamespace
    intent: Delete a Cortex Prometheus rule namespace
    question: How do I delete all Cortex Prometheus rules in a namespace?
  - id: RouteConvertPrometheusCortexGetRuleGroup
    intent: Get a Cortex Prometheus rule group
    question: Can I read a Cortex Prometheus rule group in Prometheus format?
  - id: RouteConvertPrometheusCortexDeleteRuleGroup
    intent: Delete a Cortex Prometheus rule group
    question: How do I delete one Cortex Prometheus rule group?
  - id: RouteConvertPrometheusGetRules
    intent: List all Grafana alert rules from Prometheus imports
    question: Which alert rules did I import from Prometheus?
  phrasing_ops: 14
  slug: grafana-com-convert-prometheus-api
- baseURL: /api
  baseurl_source: spec
  description: The correlations API from Grafana — 4 operation(s) for correlations.
  name: Grafana Correlations API
  phrasing_intents:
  - id: getCorrelations
    intent: List correlations between data sources
    question: Which data sources are correlated with each other?
  - id: getCorrelationsBySourceUID
    intent: List correlations from one data source
    question: What correlations originate from a given data source?
  - id: createCorrelation
    intent: Create a correlation between data sources
    question: How do I link two data sources together?
  - id: getCorrelation
    intent: Get one correlation
    question: What does a specific correlation contain?
  - id: updateCorrelation
    intent: Update a correlation
    question: Can I change the label on an existing correlation?
  - id: deleteCorrelation
    intent: Delete a correlation
    question: How do I unlink two data sources by removing their correlation?
  phrasing_ops: 6
  slug: grafana-com-correlations-api
- baseURL: /api
  baseurl_source: spec
  description: The dashboard_public API from Grafana — 6 operation(s) for dashboard_public.
  name: Grafana Dashboard Public API
  phrasing_intents:
  - id: listPublicDashboards
    intent: List public dashboards
    question: Which public dashboards are shared across my Grafana instance?
  - id: getPublicDashboard
    intent: Get a public dashboard's settings
    question: How do I check whether a public dashboard is enabled?
  - id: createPublicDashboard
    intent: Share a dashboard publicly
    question: How do I publish a dashboard so anyone with the link can view it?
  - id: deletePublicDashboard
    intent: Revoke a public dashboard
    question: How do I stop sharing a dashboard publicly?
  - id: updatePublicDashboard
    intent: Update a public dashboard's settings
    question: How do I disable a public dashboard I already shared?
  - id: viewPublicDashboard
    intent: View a public dashboard by access token
    question: How do I open a public dashboard when I only have its access token?
  - id: getPublicAnnotations
    intent: Get annotations on a public dashboard
    question: How do I see the annotations on a public dashboard?
  - id: queryPublicDashboard
    intent: Query a panel on a public dashboard
    question: How do I get the query results for one panel on a public dashboard?
  phrasing_ops: 8
  slug: grafana-com-dashboard-public-api
- baseURL: /api
  baseurl_source: spec
  description: The dashboards API from Grafana — 20 operation(s) for dashboards.
  name: Grafana Dashboards API
  phrasing_intents:
  - id: searchDashboardSnapshots
    intent: Search dashboard snapshots
    question: How do I find dashboard snapshots I've shared?
  - id: postDashboard
    intent: Save a dashboard
    question: How do I save a dashboard to a folder?
  - id: getHomeDashboard
    intent: Get the home dashboard
    question: What dashboard is shown on my Grafana home page?
  - id: importDashboard
    intent: Import a dashboard
    question: How do I import a dashboard from a JSON file?
  - id: interpolateDashboard
    intent: Interpolate a dashboard
    question: How do I interpolate a dashboard's variables?
  - id: listPublicDashboards
    intent: List public dashboards
    question: Which dashboards are published publicly?
  - id: getDashboardTags
    intent: List dashboard tags
    question: What tags are used across my dashboards?
  - id: getPublicDashboard
    intent: Get a public dashboard
    question: How do I fetch a public dashboard by its UID?
  phrasing_ops: 25
  slug: grafana-com-dashboards-api
- baseURL: /api
  baseurl_source: spec
  description: The devices API from Grafana — 2 operation(s) for devices.
  name: Grafana Devices API
  phrasing_intents:
  - id: listDevices
    intent: List devices from the last 30 days
    question: Which devices have been seen in the last 30 days?
  - id: SearchDevices
    intent: Search devices by name
    question: Can I search devices by name?
  phrasing_ops: 2
  slug: grafana-com-devices-api
- baseURL: /api
  baseurl_source: spec
  description: These are only available in Grafana Enterprise
  name: Grafana Enterprise API
  phrasing_intents:
  - id: listRoles
    intent: List all roles
    question: What roles exist in my organization's access control?
  - id: createRole
    intent: Create a custom role
    question: How do I create a custom role with specific permissions?
  - id: getRole
    intent: Get a role
    question: What permissions does a particular role have?
  - id: updateRole
    intent: Update a custom role
    question: How do I change the permissions of an existing custom role?
  - id: deleteRole
    intent: Delete a custom role
    question: How do I delete a custom role?
  - id: getRoleAssignments
    intent: List who a role is assigned to
    question: Which users and teams have a given role assigned?
  - id: setRoleAssignments
    intent: Replace a role's assignments
    question: How do I replace every user and team assigned to a role?
  - id: getAccessControlStatus
    intent: Check if fine-grained access control is enabled
    question: Is fine-grained access control turned on in my organization?
  phrasing_ops: 65
  slug: grafana-com-enterprise-api
- baseURL: /api
  baseurl_source: spec
  description: 'Folders are identified by the identifier (id) and the unique identifier (uid). The identifier (id) of a folder is an auto-incrementing numeric value and is only unique per Grafana install. The unique '
  name: Grafana Folders API
  phrasing_intents:
  - id: getFolders
    intent: List folders
    question: Which folders can I see in Grafana?
  - id: createFolder
    intent: Create a folder
    question: How do I create a new folder in Grafana?
  - id: getFolderByUID
    intent: Get a folder
    question: What is the title and description of a folder?
  - id: updateFolder
    intent: Rename or describe a folder
    question: How do I rename a folder?
  - id: deleteFolder
    intent: Delete a folder and its contents
    question: Does deleting a folder also delete the dashboards inside it?
  - id: getFolderDescendantCounts
    intent: Count dashboards and folders inside a folder
    question: How many dashboards and folders are nested inside a folder?
  - id: moveFolder
    intent: Move a folder under a different parent
    question: How do I move a folder to another folder?
  - id: getFolderPermissionList
    intent: List a folder's permissions
    question: Who has access to a particular folder?
  phrasing_ops: 9
  slug: grafana-com-folders-api
- baseURL: /api
  baseurl_source: spec
  description: The health API from Grafana — 2 operation(s) for health.
  name: Grafana Health API
  phrasing_intents:
  - id: checkDatasourceHealthWithUID
    intent: Check a plugin data source's health
    question: Is my plugin data source up and responding?
  - id: getHealth
    intent: Check Grafana server health
    question: Is the Grafana server up and can it reach the database?
  phrasing_ops: 2
  slug: grafana-com-health-api
- baseURL: /api
  baseurl_source: spec
  description: The invites API from Grafana — 2 operation(s) for invites.
  name: Grafana Invites API
  phrasing_intents:
  - id: getPendingOrgInvites
    intent: List pending organization invites
    question: Who has been invited to my organization but hasn't accepted yet?
  - id: addOrgInvite
    intent: Invite a user to the organization
    question: How do I invite a teammate to my organization by email?
  - id: revokeInvite
    intent: Revoke an organization invite
    question: How do I cancel an invitation I sent to someone?
  phrasing_ops: 3
  slug: grafana-com-invites-api
- baseURL: /api
  baseurl_source: spec
  description: The identifier (ID) of a library element is an auto-incrementing numeric value that is unique per Grafana install. The unique identifier (UID) of a library element uniquely identifies library elements
  name: Grafana Library Elements API
  phrasing_intents:
  - id: getLibraryElements
    intent: List library elements
    question: Which reusable panels and variables are shared across my dashboards?
  - id: createLibraryElement
    intent: Create a library element
    question: How do I share a panel across several dashboards?
  - id: getLibraryElementByName
    intent: Look up a library element by name
    question: What model does a library element with a given name have?
  - id: getLibraryElementByUID
    intent: Look up a library element by UID
    question: How do I fetch the details of a single library element when I have its UID?
  - id: deleteLibraryElementByUID
    intent: Delete a library element
    question: Can I delete a library element I no longer use?
  - id: updateLibraryElement
    intent: Update a library element
    question: How do I change the model of a shared panel?
  - id: getLibraryElementConnections
    intent: List where a library element is used
    question: Which panels are currently using a given library element?
  phrasing_ops: 7
  slug: grafana-com-library-elements-api
- baseURL: /api
  baseurl_source: spec
  description: 'Licensing is only available in Grafana Enterprise. Read more about Grafana Enterprise. If you are running Grafana Enterprise and have Fine-grained access control enabled, for some endpoints you would '
  name: Grafana Licensing API
  phrasing_intents:
  - id: getStatus
    intent: Check whether a license is available
    question: Is a Grafana Enterprise license currently available?
  - id: getCustomPermissionsReport
    intent: Get the custom permissions report (deprecated)
    question: Is there still a custom permissions report I can download?
  - id: getCustomPermissionsCSV
    intent: Get the custom permissions CSV (deprecated)
    question: Can I still export the custom permissions report as CSV?
  - id: refreshLicenseStats
    intent: Refresh license usage statistics
    question: How do I refresh the license usage stats?
  - id: getLicenseToken
    intent: Get the current license token
    question: What license token is currently in use?
  - id: postLicenseToken
    intent: Create a license token
    question: How do I upload a new license token?
  - id: deleteLicenseToken
    intent: Remove the stored license token
    question: How do I remove the license stored in the database?
  - id: postRenewLicenseToken
    intent: Force a license refresh
    question: How do I manually force a new license token?
  phrasing_ops: 8
  slug: grafana-com-licensing-api
- baseURL: /api
  baseurl_source: spec
  description: The migrations API from Grafana — 10 operation(s) for migrations.
  name: Grafana Migrations API
  phrasing_intents:
  - id: getSessionList
    intent: List cloud migration sessions
    question: Which cloud migration sessions have I created?
  - id: createSession
    intent: Create a cloud migration session
    question: How do I start a migration session for my cloud instance?
  - id: getSession
    intent: Get a cloud migration session
    question: What is the status of one of my migration sessions?
  - id: deleteSession
    intent: Delete a cloud migration session
    question: How do I delete a migration session I no longer need?
  - id: createSnapshot
    intent: Trigger a snapshot for a session
    question: How do I take a snapshot of my instance for migration?
  - id: getSnapshot
    intent: Get a snapshot's status
    question: Is my instance snapshot ready to upload?
  - id: cancelSnapshot
    intent: Cancel a snapshot
    question: How do I cancel a snapshot that's still processing?
  - id: uploadSnapshot
    intent: Upload a snapshot to the migration service
    question: How do I upload my instance snapshot to the migration service?
  phrasing_ops: 13
  slug: grafana-com-migrations-api
- baseURL: /api
  baseurl_source: spec
  description: If you are running Grafana Enterprise and have Fine-grained access control enabled, for some endpoints you would need to have relevant permissions. Refer to specific resources to understand what permi
  name: Grafana Org API
  phrasing_intents:
  - id: getCurrentOrg
    intent: Get the current organization
    question: Which organization is my user signed in to?
  - id: updateCurrentOrg
    intent: Rename the current organization
    question: How do I rename my organization?
  - id: updateCurrentOrgAddress
    intent: Update the current organization's address
    question: How do I update my organization's billing address?
  - id: getPendingOrgInvites
    intent: List pending organization invites
    question: Which invites to my organization are still pending?
  - id: addOrgInvite
    intent: Invite a user to the organization
    question: How do I invite a colleague to my organization?
  - id: revokeInvite
    intent: Revoke an organization invite
    question: How do I cancel an invite I sent to someone?
  - id: getOrgPreferences
    intent: Get the current organization's preferences
    question: What theme and language is my organization set to?
  - id: updateOrgPreferences
    intent: Set the current organization's preferences
    question: How do I set the organization's default theme and language?
  phrasing_ops: 15
  slug: grafana-com-org-api
- baseURL: /api
  baseurl_source: spec
  description: The Admin Organizations HTTP API does not currently work with an API Token. API Tokens are currently only linked to an organization and an organization role. They cannot be given the permission of ser
  name: Grafana Orgs API
  phrasing_intents:
  - id: searchOrgs
    intent: Search organizations
    question: Which organizations exist in my Grafana instance?
  - id: createOrg
    intent: Create an organization
    question: How do I create a new organization for my team?
  - id: getOrgByName
    intent: Look up an organization by name
    question: What are the details of an organization with a given name?
  - id: getOrgByID
    intent: Get an organization by ID
    question: How do I fetch an organization's details from its ID?
  - id: updateOrg
    intent: Rename an organization
    question: How do I rename an existing organization?
  - id: deleteOrgByID
    intent: Delete an organization
    question: How do I delete an organization?
  - id: updateOrgAddress
    intent: Update an organization's address
    question: How do I update the billing address on an organization?
  - id: getOrgQuota
    intent: Get an organization's quota limits
    question: What quota limits apply to an organization?
  phrasing_ops: 14
  slug: grafana-com-orgs-api
- baseURL: /api
  baseurl_source: spec
  description: Permissions with `folderId=-1` are the default permissions for users with the Viewer and Editor roles. Permissions can be set for a user, a team or a role (Viewer or Editor). Permissions cannot be set
  name: Grafana Permissions API
  phrasing_intents:
  - id: getDashboardPermissionsListByUID
    intent: List a dashboard's permissions
    question: Who has access to a particular dashboard?
  - id: updateDashboardPermissionsByUID
    intent: Update a dashboard's permissions
    question: How do I change who can access a dashboard?
  - id: getFolderPermissionList
    intent: List a folder's permissions
    question: Who has access to a folder?
  - id: updateFolderPermissions
    intent: Update a folder's permissions
    question: How do I change who can access a folder?
  phrasing_ops: 4
  slug: grafana-com-permissions-api
- baseURL: /api
  baseurl_source: spec
  description: The playlists API from Grafana — 3 operation(s) for playlists.
  name: Grafana Playlists API
  phrasing_intents:
  - id: searchPlaylists
    intent: List playlists
    question: Which playlists are saved in my Grafana instance?
  - id: createPlaylist
    intent: Create a playlist
    question: How do I create a new playlist of dashboards?
  - id: getPlaylist
    intent: Get a playlist
    question: What dashboards are in a particular playlist?
  - id: updatePlaylist
    intent: Update a playlist
    question: How do I change the dashboards in an existing playlist?
  - id: deletePlaylist
    intent: Delete a playlist
    question: How do I remove a playlist I no longer use?
  - id: getPlaylistItems
    intent: List a playlist's items
    question: Which dashboards are in a playlist?
  phrasing_ops: 6
  slug: grafana-com-playlists-api
- baseURL: /api
  baseurl_source: spec
  description: The preferences API from Grafana — 3 operation(s) for preferences.
  name: Grafana Preferences API
  phrasing_intents:
  - id: getOrgPreferences
    intent: Get the organization's preferences
    question: What theme and language is my organization set to?
  - id: updateOrgPreferences
    intent: Set the organization's preferences
    question: How do I set my organization's default theme and timezone?
  - id: patchOrgPreferences
    intent: Patch the organization's preferences
    question: Can I change just one organization preference without resending the rest?
  - id: getTeamPreferences
    intent: Get a team's preferences
    question: What preferences does a particular team have?
  - id: updateTeamPreferences
    intent: Set a team's preferences
    question: How do I set a team's default dashboard and theme?
  - id: getUserPreferences
    intent: Get my user preferences
    question: What theme and language do I have set?
  - id: updateUserPreferences
    intent: Set my user preferences
    question: How do I change my own theme and timezone?
  - id: patchUserPreferences
    intent: Patch my user preferences
    question: Can I change just my language without resending my theme?
  phrasing_ops: 8
  slug: grafana-com-preferences-api
- baseURL: /api
  baseurl_source: spec
  description: The provisioning API from Grafana — 17 operation(s) for provisioning.
  name: Grafana Provisioning API
  phrasing_intents:
  - id: RouteGetAlertRules
    intent: List alert rules
    question: Which alert rules are configured in my Grafana instance?
  - id: RoutePostAlertRule
    intent: Create an alert rule
    question: How do I create a new alert rule for a folder?
  - id: RouteGetAlertRulesExport
    intent: Export all alert rules
    question: Can I export all alert rules as a provisioning file?
  - id: RouteGetAlertRule
    intent: Get an alert rule
    question: What condition and interval does a specific alert rule have?
  - id: RoutePutAlertRule
    intent: Update an alert rule
    question: How do I change the condition of an existing alert rule?
  - id: RouteDeleteAlertRule
    intent: Delete an alert rule
    question: How do I remove an alert rule I no longer need?
  - id: RouteGetAlertRuleExport
    intent: Export an alert rule
    question: Can I export one alert rule to a provisioning file?
  - id: RouteGetContactpoints
    intent: List contact points
    question: Which notification contact points are configured?
  phrasing_ops: 31
  slug: grafana-com-provisioning-api
- baseURL: /api
  baseurl_source: spec
  description: 'The identifier (ID) of a query in query history is an auto-incrementing numeric value that is unique per Grafana install. The unique identifier (UID) of a query history uniquely identifies queries in '
  name: Grafana Query History API
  phrasing_intents:
  - id: searchQueries
    intent: Search the query history
    question: Which queries have I run in Grafana recently?
  - id: createQuery
    intent: Add queries to the query history
    question: How do I add a new query to my query history?
  - id: starQuery
    intent: Star a query in the query history
    question: How do I star a query I keep coming back to?
  - id: unstarQuery
    intent: Unstar a query in the query history
    question: How do I remove a star from a query I no longer need?
  - id: deleteQuery
    intent: Delete a query from the query history
    question: How do I clear an old query from my query history?
  - id: patchQueryComment
    intent: Edit a query comment in the history
    question: How do I change the comment on a query in my history?
  phrasing_ops: 6
  slug: grafana-com-query-history-api
- baseURL: /api
  baseurl_source: spec
  description: The quota API from Grafana — 6 operation(s) for quota.
  name: Grafana Quota API
  phrasing_intents:
  - id: getUserQuota
    intent: Get one user's quota limits
    question: What quota limits are set on a specific user?
  - id: updateUserQuota
    intent: Change one user's quota limit
    question: How do I raise a user's quota limit?
  - id: getCurrentOrgQuota
    intent: Get the current organization's quota
    question: What quota limits does my current organization have?
  - id: getOrgQuota
    intent: Get one organization's quota limits
    question: What quota limits are set on a specific organization?
  - id: updateOrgQuota
    intent: Change one organization's quota limit
    question: How do I raise an organization's quota limit?
  - id: getUserQuotas
    intent: Get the current user's quota limits
    question: What quota limits apply to the user I'm signed in as?
  phrasing_ops: 6
  slug: grafana-com-quota-api
- baseURL: /api
  baseurl_source: spec
  description: The recording_rules API from Grafana — 4 operation(s) for recording_rules.
  name: Grafana Recording Rules API
  phrasing_intents:
  - id: listRecordingRules
    intent: List recording rules
    question: Which recording rules are defined in my Grafana instance?
  - id: updateRecordingRule
    intent: Update a recording rule
    question: How do I change the active status of an existing recording rule?
  - id: createRecordingRule
    intent: Create a recording rule
    question: How do I create a new recording rule that starts automatically?
  - id: testCreateRecordingRule
    intent: Test a recording rule definition
    question: Can I test a recording rule definition before creating it?
  - id: getRecordingRuleWriteTarget
    intent: Get the recording rule remote write target
    question: Where are recording rules being written to?
  - id: createRecordingRuleWriteTarget
    intent: Create a recording rule remote write target
    question: How do I point recording rules at a Prometheus remote write endpoint?
  - id: deleteRecordingRuleWriteTarget
    intent: Delete the recording rule remote write target
    question: How do I stop recording rules from being written anywhere?
  - id: deleteRecordingRule
    intent: Delete a recording rule
    question: How do I stop and remove a recording rule?
  phrasing_ops: 8
  slug: grafana-com-recording-rules-api
- baseURL: /api
  baseurl_source: spec
  description: This API allows you to interact programmatically with the Reporting feature. Reporting is only available in Grafana Enterprise. Read more about Grafana Enterprise. If you have Fine-grained access Cont
  name: Grafana Reports API
  phrasing_intents:
  - id: getReports
    intent: List scheduled reports
    question: Which scheduled reports exist in my Grafana instance?
  - id: createReport
    intent: Schedule a new report
    question: How do I schedule a PDF report of my dashboards to go out automatically?
  - id: getReportsByDashboardUID
    intent: List reports for a dashboard
    question: Which reports are scheduled for a particular dashboard?
  - id: sendReport
    intent: Generate and send a report now
    question: How do I generate and send a report right away instead of waiting for its schedule?
  - id: getSettingsImage
    intent: Get the custom branding image
    question: What custom branding image is used for reports?
  - id: renderReportCSVs
    intent: Download CSVs for a report
    question: How do I download a CSV export of a report's data?
  - id: renderReportPDFs
    intent: Render a PDF report
    question: How do I generate a PDF of several dashboards for a report?
  - id: getReportSettings
    intent: Get report settings
    question: What branding and PDF settings are configured for reports?
  phrasing_ops: 13
  slug: grafana-com-reports-api
- baseURL: /api
  baseurl_source: spec
  description: The saml API from Grafana — 4 operation(s) for saml.
  name: Grafana SAML API
  phrasing_intents:
  - id: getSAMLLogout
    intent: Start a SAML single logout
    question: How do I start a SAML single logout from Grafana?
  - id: postACS
    intent: Handle a SAML assertion consumer service request
    question: What does the SAML assertion consumer service endpoint receive from the identity provider?
  - id: getMetadata
    intent: Get the SAML service provider metadata
    question: Where can I get the SAML metadata for the Grafana service provider?
  - id: getSLO
    intent: Handle a SAML single logout callback
    question: What happens when the identity provider sends a logout response back to Grafana after SLO?
  - id: postSLO
    intent: Respond to a SAML single logout request
    question: How do I send a SAML logout response back to the identity provider?
  phrasing_ops: 5
  slug: grafana-com-saml-api
- baseURL: /api
  baseurl_source: spec
  description: The search API from Grafana — 2 operation(s) for search.
  name: Grafana Search API
  phrasing_intents:
  - id: search
    intent: Search dashboards and folders
    question: How do I find dashboards by name or tag?
  - id: listSortOptions
    intent: List dashboard search sort options
    question: Which sorting options are available when searching dashboards?
  phrasing_ops: 2
  slug: grafana-com-search-api
- baseURL: /api
  baseurl_source: spec
  description: If you are running Grafana Enterprise, for some endpoints you'll need to have specific permissions. Refer to [Role-based access control permissions](https://grafana.com/docs/grafana/latest/administrat
  name: Grafana Service Accounts API
  phrasing_intents:
  - id: createServiceAccount
    intent: Create a service account
    question: How do I create a service account for an integration?
  - id: searchOrgServiceAccountsWithPaging
    intent: Search service accounts
    question: Which service accounts exist in my Grafana organization?
  - id: retrieveServiceAccount
    intent: Get a service account
    question: What role and status does a particular service account have?
  - id: deleteServiceAccount
    intent: Delete a service account
    question: How do I remove a service account I no longer use?
  - id: updateServiceAccount
    intent: Update a service account
    question: Can I rename a service account or change its role?
  - id: listTokens
    intent: List tokens for a service account
    question: What API tokens exist for a service account?
  - id: createToken
    intent: Issue a token for a service account
    question: How do I generate a new API token for a service account?
  - id: deleteToken
    intent: Revoke a service account token
    question: How do I revoke a leaked API token from a service account?
  phrasing_ops: 8
  slug: grafana-com-service-accounts-api
- baseURL: /api
  baseurl_source: spec
  description: The signed_in_user API from Grafana — 10 operation(s) for signed_in_user.
  name: Grafana Signed In User API
  phrasing_intents:
  - id: getSignedInUser
    intent: Get the signed-in user
    question: Who am I logged in as in Grafana?
  - id: updateSignedInUser
    intent: Update the signed-in user
    question: Can I change my own name or email in Grafana?
  - id: getUserAuthTokens
    intent: List my auth tokens
    question: Which devices am I currently logged in from?
  - id: getSignedInUserOrgList
    intent: List the organizations I belong to
    question: Which organizations is my user a member of?
  - id: changeUserPassword
    intent: Change my password
    question: How do I change my Grafana password?
  - id: getUserPreferences
    intent: Get my user preferences
    question: What theme, timezone and home dashboard are set for my user?
  - id: updateUserPreferences
    intent: Replace my user preferences
    question: How do I overwrite my home dashboard and theme for my user?
  - id: patchUserPreferences
    intent: Patch my user preferences
    question: Can I change just my theme without touching my home dashboard?
  phrasing_ops: 14
  slug: grafana-com-signed-in-user-api
- baseURL: /api
  baseurl_source: spec
  description: The signing_keys API from Grafana — 1 operation(s) for signing_keys.
  name: Grafana Signing Keys API
  phrasing_intents:
  - id: retrieveJWKS
    intent: Get the JWKS for verifying tokens
    question: Where do I get the public keys to verify Grafana ID tokens?
  phrasing_ops: 1
  slug: grafana-com-signing-keys-api
- baseURL: /api
  baseurl_source: spec
  description: The snapshots API from Grafana — 5 operation(s) for snapshots.
  name: Grafana Snapshots API
  phrasing_intents:
  - id: searchDashboardSnapshots
    intent: Search dashboard snapshots
    question: How do I find public dashboard snapshots by keyword?
  - id: getSharingOptions
    intent: Get snapshot sharing settings
    question: What sharing options are available for dashboard snapshots?
  - id: createDashboardSnapshot
    intent: Create a dashboard snapshot
    question: How do I share a dashboard as a public snapshot?
  - id: deleteDashboardSnapshotByDeleteKey
    intent: Delete a snapshot by its delete key
    question: How do I delete a snapshot using its delete key?
  - id: getDashboardSnapshot
    intent: Get a dashboard snapshot
    question: How do I fetch a public dashboard snapshot by its key?
  - id: deleteDashboardSnapshot
    intent: Delete a dashboard snapshot
    question: How do I delete a dashboard snapshot by its key?
  phrasing_ops: 6
  slug: grafana-com-snapshots-api
- baseURL: /api
  baseurl_source: spec
  description: The sso_settings API from Grafana — 2 operation(s) for sso_settings.
  name: Grafana SSO Settings API
  phrasing_intents:
  - id: listAllProvidersSettings
    intent: List SSO settings for all identity providers
    question: Which SSO settings are configured for my identity providers?
  - id: getProviderSettings
    intent: Get SSO settings for one identity provider
    question: What SSO settings are configured for a specific identity provider?
  - id: updateProviderSettings
    intent: Update SSO settings for a provider
    question: How do I turn on SSO for an auth provider?
  - id: removeProviderSettings
    intent: Remove SSO settings for an identity provider
    question: How do I remove the SSO settings for an identity provider?
  - id: patchProviderSettings
    intent: Partially update SSO settings for an identity provider
    question: Can I change just one field of an identity provider's SSO settings?
  phrasing_ops: 5
  slug: grafana-com-sso-settings-api
- baseURL: /api
  baseurl_source: spec
  description: The sync_team_groups API from Grafana — 2 operation(s) for sync_team_groups.
  name: Grafana Sync Team Groups API
  phrasing_intents:
  - id: getTeamGroupsApi
    intent: List external groups synced to a team
    question: Which external groups are synced to a team?
  - id: addTeamGroupApi
    intent: Sync an external group to a team
    question: How do I sync an external group to a team?
  - id: removeTeamGroupApiQuery
    intent: Unsync an external group from a team
    question: How do I stop syncing a group with a team?
  - id: searchTeamGroups
    intent: Search synced groups on a team
    question: Can I search a team's synced groups by name?
  phrasing_ops: 4
  slug: grafana-com-sync-team-groups-api
- baseURL: /api
  baseurl_source: spec
  description: This API can be used to create/update/delete Teams and to add/remove users to Teams. All actions require that the user has the Admin role for the organization.
  name: Grafana Teams API
  phrasing_intents:
  - id: createTeam
    intent: Create a team
    question: How do I create a new team for my organization?
  - id: searchTeams
    intent: Search teams
    question: Which teams exist in my organization?
  - id: getTeamByID
    intent: Get a team
    question: What are the details of a specific team?
  - id: updateTeam
    intent: Update a team
    question: How do I rename an existing team?
  - id: deleteTeamByID
    intent: Delete a team
    question: How do I delete a team?
  - id: getTeamMembers
    intent: List a team's members
    question: Who are the members of a team?
  - id: setTeamMemberships
    intent: Replace a team's members and admins
    question: How do I set exactly who is an admin and who is a member of a team?
  - id: addTeamMember
    intent: Add a user to a team
    question: How do I add a user to a team by user ID?
  phrasing_ops: 12
  slug: grafana-com-teams-api
- baseURL: /api
  baseurl_source: spec
  description: The user API from Grafana — 1 operation(s) for user.
  name: Grafana User API
  phrasing_intents:
  - id: updateUserEmail
    intent: Update a user's email
    question: How do I change a user's email address?
  phrasing_ops: 1
  slug: grafana-com-user-api
- baseURL: /api
  baseurl_source: spec
  description: The users API from Grafana — 6 operation(s) for users.
  name: Grafana Users API
  phrasing_intents:
  - id: searchUsers
    intent: List users I can see
    question: Which users can I see in Grafana?
  - id: getUserByLoginOrEmail
    intent: Look up a user by login or email
    question: How do I find a user's ID from their login or email?
  - id: searchUsersWithPaging
    intent: Search users with paging
    question: Can I search users with paging?
  - id: getUserByID
    intent: Get a user by ID
    question: How do I fetch a user's profile from their user ID?
  - id: updateUser
    intent: Update a user's profile
    question: Can I change a user's email or name?
  - id: getUserOrgList
    intent: List organizations a user belongs to
    question: Which organizations does a user belong to?
  - id: getUserTeams
    intent: List teams a user belongs to
    question: Which teams is a user a member of?
  phrasing_ops: 7
  slug: grafana-com-users-api
- baseURL: /api
  baseurl_source: spec
  description: The versions API from Grafana — 3 operation(s) for versions.
  name: Grafana Versions API
  phrasing_intents:
  - id: restoreDashboardVersionByUID
    intent: Restore a dashboard to an earlier version
    question: How do I roll back a dashboard to a previous version?
  - id: getDashboardVersionsByUID
    intent: List a dashboard's versions
    question: What versions exist for a dashboard?
  - id: getDashboardVersionByUID
    intent: Get one dashboard version
    question: How do I fetch a single version of a dashboard?
  phrasing_ops: 3
  slug: grafana-com-versions-api
- baseURL: /api
  baseurl_source: spec
  description: If you are running Grafana Enterprise and have Fine-grained access control enabled, for some endpoints you would need to have relevant permissions. Refer to specific resources to understand what permi
  name: Grafana Data Sources API
  phrasing_intents:
  - id: getDataSources
    intent: List all data sources
    question: Which data sources are configured in Grafana?
  - id: addDataSource
    intent: Add a data source
    question: How do I add a new database data source?
  - id: getCorrelations
    intent: List data source correlations
    question: What correlations exist between my data sources?
  - id: getDataSourceIdByName
    intent: Look up a data source by name (deprecated)
    question: Is there an older endpoint that resolves a data source name to its ID?
  - id: getDataSourceByName
    intent: Get a data source by name
    question: How do I fetch a data source when I only know its name?
  - id: deleteDataSourceByName
    intent: Delete a data source by name
    question: How do I remove a data source when I only know its name?
  - id: datasourceProxyGETByUIDcalls
    intent: Proxy a GET call to a data source
    question: How do I proxy a GET request to a data source through its UID?
  - id: datasourceProxyPOSTByUIDcalls
    intent: POST to a data source using its UID
    question: How do I send a POST request through a data source to a proxy route?
  phrasing_ops: 20
  slug: grafana-com-data-sources-api
artifact_total: 100
common:
- group: other
  href: https://artifacts.apis.io/grafana-com/capabilities/grafana-com-capability-edges.yml
  title: Grafana Business Capability Map
  type: CapabilityMap
  url: capabilities/grafana-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/grafana-com/agentic-access/grafana-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/grafana-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/grafana-com/finops/grafana-com-finops.yml
  title: ''
  type: FinOps
  url: finops/grafana-com-finops.yml
- group: operate
  href: https://artifacts.apis.io/grafana-com/rate-limits/grafana-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/grafana-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/grafana-com/plans/grafana-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/grafana-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/grafana-com/rules/grafana-com-rules.yml
  title: ''
  type: Spectral
  url: rules/grafana-com-rules.yml
- group: design
  href: https://artifacts.apis.io/grafana-com/vocabulary/grafana-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/grafana-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/grafana-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/grafana-com/data-model/grafana-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/grafana-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/grafana-com/changelog/grafana-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/grafana-com-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.grafana.com/
- group: auth
  href: https://artifacts.apis.io/grafana-com/security/grafana-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/grafana-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/grafana-com/authentication/grafana-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/grafana-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/grafana-com/errors/grafana-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/grafana-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/grafana-com/conformance/grafana-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/grafana-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/grafana-com/llms/grafana-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grafana-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/grafana-com/well-known/grafana-com-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/grafana-com-status-security.txt
- group: agent
  href: https://artifacts.apis.io/grafana-com/well-known/grafana-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/grafana-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/grafana-com/hosts/grafana-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grafana-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/grafana-com/vendors/grafana-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/grafana-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://grafana.com/press/
- group: start
  title: ''
  type: Login
  url: https://grafana.com/auth/sign-in/
- group: start
  title: ''
  type: GettingStarted
  url: https://grafana.com/docs/learning-paths/grafana-cloud-onboarding
- group: auth
  href: https://artifacts.apis.io/grafana-com/security/grafana-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/grafana-com-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://www.grafana.com/
- group: auth
  href: https://artifacts.apis.io/grafana-com/security/grafana-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/grafana-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/grafana-com/security/grafana-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grafana-com-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://grafana.com
- group: docs
  title: Grafana Documentation
  type: Documentation
  url: https://grafana.com/docs/
- group: docs
  title: Grafana OSS Docs
  type: Documentation
  url: https://grafana.com/docs/grafana/latest/
- group: docs
  title: Grafana Cloud Docs
  type: Documentation
  url: https://grafana.com/docs/grafana-cloud/
- group: docs
  title: Grafana HTTP API Reference
  type: Documentation
  url: https://grafana.com/docs/grafana/latest/developers/http_api/
- group: docs
  title: Canonical Grafana OpenAPI Spec
  type: OpenAPI
  url: https://github.com/grafana/grafana/blob/main/public/api-merged.json
- group: docs
  title: Developer Resources
  type: Documentation
  url: https://grafana.com/docs/grafana/latest/developers/
- group: auth
  title: Authentication
  type: Authentication
  url: https://grafana.com/docs/grafana/latest/developers/http_api/authentication/
- group: auth
  title: Grafana Cloud Access Policies
  type: Authentication
  url: https://grafana.com/docs/grafana-cloud/account-management/authentication-and-permissions/access-policies/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/grafana
- group: build
  title: Grafana (main repo)
  type: SourceCode
  url: https://github.com/grafana/grafana
- group: docs
  title: Community Dashboards Library
  type: Documentation
  url: https://grafana.com/grafana/dashboards/
- group: docs
  title: Plugin Catalog
  type: Documentation
  url: https://grafana.com/grafana/plugins/
- group: docs
  title: Plugin Developer Docs
  type: Documentation
  url: https://grafana.com/docs/plugins/
- group: build
  title: Plugin Tools (create-plugin)
  type: Tools
  url: https://grafana.com/developers/plugin-tools/
- group: docs
  title: Scenes (dashboard composition framework)
  type: Documentation
  url: https://grafana.com/developers/scenes
- group: docs
  title: Saga Design System
  type: Documentation
  url: https://grafana.com/developers/saga-design-system/
- group: build
  title: Grafana Foundation SDK
  type: SDKs
  url: https://github.com/grafana/grafana-foundation-sdk
- group: build
  title: Grafana OpenAPI Client (Go)
  type: SDKs
  url: https://github.com/grafana/grafana-openapi-client-go
- group: build
  title: Grafana API Go Client (legacy)
  type: SDKs
  url: https://github.com/grafana/grafana-api-golang-client
- group: build
  title: Terraform Provider for Grafana
  type: Tools
  url: https://github.com/grafana/terraform-provider-grafana
- group: docs
  title: Terraform Registry — grafana/grafana
  type: Documentation
  url: https://registry.terraform.io/providers/grafana/grafana/latest/docs
- group: build
  title: Grafana Operator (Kubernetes)
  type: Tools
  url: https://github.com/grafana/grafana-operator
- group: build
  title: Grafana Helm Charts
  type: Tools
  url: https://github.com/grafana/helm-charts
- group: build
  title: Grafana Image Renderer
  type: Tools
  url: https://github.com/grafana/grafana-image-renderer
- group: build
  title: Grafonnet (Jsonnet library)
  type: SDKs
  url: https://github.com/grafana/grafonnet
- group: build
  title: Grizzly (dashboards/alerts as code CLI)
  type: Tools
  url: https://github.com/grafana/grizzly
- group: build
  title: Grafana Loki
  type: SourceCode
  url: https://github.com/grafana/loki
- group: build
  title: Grafana Mimir
  type: SourceCode
  url: https://github.com/grafana/mimir
- group: build
  title: Grafana Tempo
  type: SourceCode
  url: https://github.com/grafana/tempo
- group: build
  title: Grafana Pyroscope
  type: SourceCode
  url: https://github.com/grafana/pyroscope
- group: build
  title: Grafana k6
  type: SourceCode
  url: https://github.com/grafana/k6
- group: build
  title: Grafana Alloy (OpenTelemetry-native collector)
  type: SourceCode
  url: https://github.com/grafana/alloy
- group: build
  title: Grafana Beyla (eBPF auto-instrumentation)
  type: SourceCode
  url: https://github.com/grafana/beyla
- group: build
  title: Grafana Faro Web SDK (frontend observability)
  type: SDKs
  url: https://github.com/grafana/faro-web-sdk
- group: build
  title: Grafana OnCall
  type: SourceCode
  url: https://github.com/grafana/oncall
- group: build
  title: Synthetic Monitoring Agent
  type: SourceCode
  url: https://github.com/grafana/synthetic-monitoring-agent
- group: build
  title: Grafana Plugin SDK (Go)
  type: SDKs
  url: https://github.com/grafana/grafana-plugin-sdk-go
- group: commercial
  title: Grafana Cloud Pricing
  type: Pricing
  url: https://grafana.com/pricing/
- group: commercial
  title: Usage Pricing
  type: Pricing
  url: https://grafana.com/pricing/
- group: operate
  title: Data Source Rate Limiting
  type: RateLimits
  url: https://grafana.com/docs/grafana/latest/setup-grafana/configure-grafana/configure-rate-limit-data-source/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.grafana.com
- group: company
  title: ''
  type: Blog
  url: https://grafana.com/blog/
- group: company
  title: Engineering Blog
  type: Blog
  url: https://grafana.com/blog/categories/engineering/
- group: docs
  title: About / Team
  type: Documentation
  url: https://grafana.com/about/team/
- group: other
  title: Events
  type: Events
  url: https://grafana.com/about/events/
- group: other
  title: GrafanaCON
  type: Events
  url: https://grafana.com/events/grafanacon/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://grafana.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://grafana.com/legal/privacy-policy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.grafana.com/
- group: start
  title: ''
  type: Signup
  url: https://grafana.com/auth/sign-up
- group: start
  title: Grafana Cloud
  type: Portal
  url: https://grafana.com/products/cloud/
- group: start
  title: Grafana Enterprise
  type: Portal
  url: https://grafana.com/products/enterprise/
- group: start
  title: Grafana Play (Sandbox)
  type: Sandbox
  url: https://grafana.com/play/
- group: operate
  title: Community Forum
  type: Forums
  url: https://community.grafana.com/
- group: operate
  title: ''
  type: Support
  url: https://grafana.com/contact
- group: operate
  title: GitHub Discussions
  type: Forums
  url: https://github.com/grafana/grafana/discussions
- group: learn
  title: ''
  type: Training
  url: https://grafana.com/tutorials/
- group: learn
  title: Grafana University
  type: Training
  url: https://university.grafana.com/
- group: design
  title: ''
  type: Versioning
  url: https://grafana.com/docs/release-life-cycle/
- group: operate
  title: ''
  type: ChangeLog
  url: https://grafana.com/docs/grafana/latest/whatsnew/
- group: docs
  title: ''
  type: Documentation
  url: https://grafana.com/about/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/grafana-labs
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/grafana
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/Grafana
- group: company
  title: ''
  type: Mastodon
  url: https://fosstodon.org/@grafana
- group: commercial
  href: https://artifacts.apis.io/grafana-com/terms/grafana-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/grafana-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/grafana-com/privacy/grafana-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/grafana-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/grafana-com/eligibility/grafana-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/grafana-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/grafana-com/ai-preferences/grafana-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/grafana-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/grafana-com/data-license/grafana-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/grafana-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/grafana/xk6-subcommand-agent
created: '2026-05-25T00:00:00.000Z'
description: Grafana Labs builds the open and composable observability stack used by millions of engineers to visualize, query, alert on, and explore their metrics, logs, traces, and profiles. The flagship Grafana OSS dashboarding platform is paired with Grafana Loki (logs), Grafana Mimir (Prometheus-compatible metrics), Grafana Tempo (distributed traces), and Grafana Pyroscope (continuous profiling) — all under the LGTM stack. Grafana Cloud delivers the entire portfolio as a managed SaaS with a generous free tier, while Grafana Enterprise extends self-managed deployments with premium plugins, reporting, RBAC, LBAC, and caching. The ecosystem extends to Grafana k6 (load testing), Grafana Alloy (OpenTelemetry-native collector), Grafana Beyla (eBPF auto-instrumentation), Grafana Faro (frontend observability), Grafana OnCall (incident response), and Synthetic Monitoring. A canonical OpenAPI specification at public/api-merged.json powers the official Go client, the Terraform provider, the Grafana
  Operator, and a deep dashboards-as-code toolchain (Foundation SDK, Grafonnet, Grizzly, Scenes).
features:
- Open-source Grafana — composable observability and dashboarding platform (AGPLv3)
- Grafana Cloud — fully managed observability SaaS with free tier
- Grafana Enterprise — self-managed commercial distribution with premium plugins and features
- Grafana Loki — Prometheus-style label model applied to logs with LogQL query language
- Grafana Mimir — horizontally scalable, multi-tenant, long-term Prometheus-compatible metrics storage
- Grafana Tempo — minimal-dependency distributed tracing backend with TraceQL search
- Grafana Pyroscope — continuous profiling backend (CPU, memory, lock, goroutine)
- Grafana k6 — JavaScript-authored load and performance testing with Cloud execution
- Grafana Alloy — OpenTelemetry-native distribution of the OpenTelemetry Collector
- Grafana Beyla — eBPF-based zero-instrumentation observability for HTTP/gRPC/SQL services
- Grafana Faro — frontend observability SDK for real user monitoring
- Grafana OnCall — on-call scheduling, escalation, and alert routing
- Grafana Incident and IRM (Incident Response Management) suite
- Grafana SLO — declarative service level objectives backed by Prometheus
- Grafana Synthetic Monitoring — global probe network for HTTP, DNS, TCP, ICMP, scripted browser, gRPC
- Grafana Application Observability — OpenTelemetry-driven APM
- Grafana Kubernetes Monitoring — preconfigured Kubernetes observability stack
- Adaptive Metrics — automated cardinality reduction (up to 80% savings)
- Adaptive Logs — log volume reduction (~50%)
- Adaptive Telemetry — unified Adaptive Metrics / Logs / Traces cost optimization
- 150+ data sources (Prometheus, InfluxDB, Elasticsearch, OpenSearch, MySQL, Postgres, MSSQL, CloudWatch, Azure Monitor, Google Cloud Monitoring, Snowflake, Splunk, Datadog, BigQuery, MongoDB, and more)
- 500+ community plugins (panels, data sources, apps)
- Library panels and library variables for reusable dashboard components
- Dashboards-as-code via Foundation SDK, Grafonnet, Grizzly, and Terraform Provider
- Grafana Operator for Kubernetes-native dashboard, alert, and data source provisioning
- Scenes framework for composable dashboard authoring
- Plugin SDK and create-plugin (plugin-tools) for community and enterprise plugin development
- RBAC with custom roles, service accounts, and folder/dashboard/data source permission grants
- SSO via SAML, OAuth, LDAP with team sync
- Public dashboards and snapshot sharing
- OpenTelemetry-first ingestion via Alloy with OTLP, Prometheus remote write, Loki, and Tempo protocols
- Unified Alerting with rule provisioning API, contact points, mute timings, notification templates
- Correlations between data sources for click-through pivots across metrics, logs, traces, profiles
- Data source Label-Based Access Control (LBAC) for tenant isolation
- Query and resource caching (Enterprise)
- Scheduled PDF/CSV reporting (Enterprise)
- Federal Cloud, Public Cloud, and Bring Your Own Cloud deployment options
- FedRAMP Moderate, SOC 2 Type II, PCI DSS, GDPR, HIPAA-eligible compliance posture
- Canonical OpenAPI 2.0 specification (api-merged.json) drives Go client, Terraform provider, and SDKs
finops:
- has_sources: true
  method: generated
  name: Grafana Finops
  primary_unit: telemetry-ingested
  service_category: Observability and Monitoring
  slug: grafana-com-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/grafana-com.png
layout: provider
modified: '2026-05-25'
name: Grafana
nav: Providers
network: true
overview: 'Grafana publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 49 APIs, including Access Control API, Admin API, Admin Ldap API, and 46 more. Tagged areas include Observability, Monitoring, Dashboards, Logs, and Metrics.


  The Grafana catalog on APIs.io includes 1 Spectral governance ruleset.


  Grafana''s developer surface includes changelog, authentication, getting-started guide, developer portal, documentation, tooling, pricing, and 92 more developer resources.'
plans:
- name: Grafana Plans Pricing
  plan_count: 5
  slug: grafana-com-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 7
  name: Grafana Rate Limits
  slug: grafana-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Grafana API Rules
  rule_count: 13
  severity_counts:
    error: 5
    hint: 0
    info: 2
    warn: 6
  slug: grafana-com-rules
score:
  band: strong
  composite: 64.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 58.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.72
  coverage:
    artifact_dirs: 35
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 57.1
    developer_ergonomics: 62.2
    discoverability: 76.8
    operational_transparency: 50.0
  previous_composite: 64.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 41
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/grafana-com/grafana-com-2026-06-20T182343.png
security:
- kind: authentication
  name: Grafana Authentication
  slug: grafana-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Grafana Domain Security
  slug: grafana-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Grafana Vulnerability Disclosure
  slug: grafana-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Grafana Trust Center
  slug: grafana-com-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, FedRAMP, GDPR, CSA STAR
skill_count: 3
skills:
- name: grafana-com-annotations-create-and-retrieve
  slug: grafana-com-annotations-create-and-retrieve
  url: https://artifacts.apis.io/grafana-com/skills/grafana-com-annotations-create-and-retrieve.md
- name: grafana-com-create-dashboard
  slug: grafana-com-create-dashboard
  url: https://artifacts.apis.io/grafana-com/skills/grafana-com-create-dashboard.md
- name: grafana-com-create-folder
  slug: grafana-com-create-folder
  url: https://artifacts.apis.io/grafana-com/skills/grafana-com-create-folder.md
slug: grafana-com
tags:
- Observability
- Monitoring
- Dashboards
- Logs
- Metrics
- Traces
- Profiling
- Alerting
- Open Source
- Grafana Labs
website: https://www.grafana.com/
---
