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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 753
  human_in_the_loop: 29
  name: Spectro Cloud Agentic Access
  operation_count: 1341
  slug: spectro-cloud-agentic-access
  summary_line: 1341 operations · 753 acting · 29 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The activations API from Spectro Cloud — 1 operation(s) for activations.
  name: Spectro Cloud Activations API
  phrasing_intents:
  - id: v1ActivationsSystemGet
    intent: Check the system activation state
    question: Is the system activated right now?
  phrasing_ops: 1
  slug: spectro-cloud-activations-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The appProfiles API from Spectro Cloud — 11 operation(s) for appprofiles.
  name: Spectro Cloud App Profiles API
  phrasing_intents:
  - id: v1AppProfilesCreate
    intent: Create an application profile
    question: How do I create an application profile for my Palette project?
  - id: v1AppProfilesMacrosList
    intent: List application profile macros
    question: What macros are available for application profiles?
  - id: v1AppProfilesUidDelete
    intent: Delete an application profile
    question: How do I delete an application profile?
  - id: v1AppProfilesUidGet
    intent: Get an application profile
    question: How do I view one application profile's spec?
  - id: v1AppProfilesUidUpdate
    intent: Replace an application profile's spec
    question: How do I overwrite an application profile's spec?
  - id: v1AppProfilesUidClone
    intent: Clone an application profile
    question: How do I copy an application profile to a new one?
  - id: v1AppProfilesUidCloneValidate
    intent: Validate a cloned application profile
    question: Can I check a cloned app profile name before creating it?
  - id: v1AppProfilesUidMetadataUpdate
    intent: Update an application profile's metadata
    question: How do I change the metadata of an application profile?
  phrasing_ops: 20
  slug: spectro-cloud-appprofiles-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The audits API from Spectro Cloud — 4 operation(s) for audits.
  name: Spectro Cloud Audits API
  phrasing_intents:
  - id: v1AuditsList
    intent: List audit logs
    question: Who changed what in my Spectro Cloud tenant recently?
  - id: v1AuditsUidGet
    intent: Get an audit log
    question: What exactly happened in a specific audit log entry?
  - id: v1AuditsUidGetSysMsg
    intent: Get a system audit message
    question: Where can I read the system message attached to an audit log?
  - id: v1AuditsUidMsgUpdate
    intent: Add a user message to an audit log
    question: Can I annotate an audit log with my own note?
  phrasing_ops: 4
  slug: spectro-cloud-audits-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  conformant_ops: 4
  description: The auth API from Spectro Cloud — 17 operation(s) for auth.
  name: Spectro Cloud Auth API
  phrasing_intents:
  - id: v1Authenticate
    intent: Log in with email and password
    question: How do I log in to Palette with my email and password?
  - id: V1AuthMfaDevicesList
    intent: List my MFA devices
    question: Which multi-factor authentication devices are registered on my account?
  - id: v1AuthOrg
    intent: Get the login methods for an organization
    question: What login methods does my organization allow?
  - id: V1OidcCallback
    intent: Complete OIDC login with an authorization code
    question: How do I finish logging in with an OIDC provider's authorization code?
  - id: V1OidcLogout
    intent: Log out of OIDC and return to the callback
    question: How do I log out of an OIDC provider and get a callback?
  - id: V1SamlCallback
    intent: Complete SAML login with a SAML response
    question: How do I finish logging in with a SAML response from my identity provider?
  - id: V1SamlLogout
    intent: Log out of SAML and return to the callback
    question: How do I log out of a SAML provider and get a callback?
  - id: V1AuthOrgs
    intent: List the organizations I can log in to
    question: Which organizations am I allowed to log in to?
  phrasing_ops: 17
  slug: spectro-cloud-auth-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The cloudconfigs API from Spectro Cloud — 87 operation(s) for cloudconfigs.
  name: Spectro Cloud Cloudconfigs API
  slug: spectro-cloud-cloudconfigs-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The clouds API from Spectro Cloud — 95 operation(s) for clouds.
  name: Spectro Cloud Clouds API
  slug: spectro-cloud-clouds-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The clusterprofiles API from Spectro Cloud — 26 operation(s) for clusterprofiles.
  name: Spectro Cloud Clusterprofiles API
  phrasing_intents:
  - id: v1ClusterProfilesCreate
    intent: Create a cluster profile
    question: How do I create a cluster profile for my Palette project?
  - id: v1ClusterProfilesBulkDelete
    intent: Delete several cluster profiles at once
    question: Can I delete a list of cluster profiles in a single request?
  - id: v1ClusterProfilesImport
    intent: Import a cluster profile
    question: How do I import a cluster profile from a spec?
  - id: v1ClusterProfilesImportFile
    intent: Import a cluster profile from a file
    question: Can I import a cluster profile by uploading a YAML or JSON file?
  - id: v1ClusterProfilesImportValidate
    intent: Validate a cluster profile import
    question: Can I check a cluster profile spec is valid before importing it?
  - id: v1MacrosList
    intent: List cluster profile macros
    question: What macros are available for cluster profiles?
  - id: v1ClusterProfilesValidateNameVersion
    intent: Validate a cluster profile name and version
    question: Is a cluster profile name and version already taken?
  - id: v1ClusterProfilesValidatePacks
    intent: Validate cluster profile packs
    question: Can I validate the packs a cluster profile will use?
  phrasing_ops: 37
  slug: spectro-cloud-clusterprofiles-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The clusterTemplates API from Spectro Cloud — 11 operation(s) for clustertemplates.
  name: Spectro Cloud Cluster Templates API
  phrasing_intents:
  - id: V1ClusterTemplatesCreate
    intent: Create a cluster template
    question: How do I create a reusable cluster template for launching clusters?
  - id: V1ClusterTemplatesUidSpectroClustersUidVariablesPatch
    intent: Update a cluster's template variables
    question: How do I change the template variables on a cluster launched from a template?
  - id: V1ClusterTemplatesTagsGet
    intent: List cluster template tags
    question: What tags are used on cluster templates?
  - id: V1ClusterTemplatesValidateName
    intent: Validate a cluster template name
    question: Is a cluster template name already taken?
  - id: V1ClusterTemplatesUidDelete
    intent: Delete a cluster template
    question: How do I delete a cluster template?
  - id: V1ClusterTemplatesUidGet
    intent: Get a cluster template
    question: How do I view the spec of a cluster template?
  - id: V1ClusterTemplatesUidMetadataUpdate
    intent: Update a cluster template's metadata
    question: How do I change the metadata of an existing cluster template?
  - id: V1ClusterTemplatesUidPoliciesUpdate
    intent: Update a cluster template's policies
    question: How do I attach security policies to a cluster template?
  phrasing_ops: 12
  slug: spectro-cloud-clustertemplates-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The dashboard API from Spectro Cloud — 61 operation(s) for dashboard.
  name: Spectro Cloud Dashboard API
  phrasing_intents:
  - id: v1DashboardAppDeployments
    intent: List application deployments in a project
    question: Which application deployments are running in my Spectro Cloud project?
  - id: v1DashboardAppProfiles
    intent: List application profiles
    question: What application profiles are available for my projects?
  - id: v1DashboardAppProfilesMetadata
    intent: List application profile metadata
    question: What application profile metadata is available across my projects?
  - id: v1EdgeHostsMetadata
    intent: List edge hosts in a project
    question: Which edge hosts are registered in my project?
  - id: v1DashboardCloudAccountsMetadata
    intent: List cloud account metadata
    question: Which cloud account metadata is available for my projects?
  - id: v1ClusterTemplatesFilterSummary
    intent: List cluster templates in a project
    question: Which cluster templates are available for my projects?
  - id: v1ClusterTemplatesMetadataGet
    intent: List all cluster template metadata
    question: What cluster template metadata is available across all projects?
  - id: v1ClusterTemplatesUidSpectroclustersMetaGet
    intent: Get spectroclusters metadata for a cluster template
    question: Which spectroclusters were launched from a given cluster template?
  phrasing_ops: 64
  slug: spectro-cloud-dashboard-api
- baseURL: https://edge-host-ip:5080
  baseurl_source: contract
  description: The edge-mgmt API from Spectro Cloud — 64 operation(s) for edge-mgmt.
  name: Spectro Cloud Edge Mgmt API
  phrasing_intents:
  - id: v1ClusterConfig
    intent: Get the edge cluster's configuration
    question: What cluster configuration is currently deployed?
  - id: v1CreateCluster
    intent: Create an edge cluster
    question: How do I create a new edge cluster?
  - id: v1DeleteCluster
    intent: Delete an edge cluster
    question: How do I delete an edge cluster?
  - id: v1PatchCluster
    intent: 'Deprecated: Patch the cluster configuration'
    question: Is the old deprecated patch endpoint still available for changing cluster settings?
  - id: v1ClusterApplications
    intent: List the cluster's packs
    question: Which packs are installed on my edge cluster?
  - id: v1CertificateDetails
    intent: Get the cluster's certificates
    question: What certificates are deployed on my edge cluster?
  - id: v1ClusterGet
    intent: Get edge cluster details
    question: What are the details of my edge cluster?
  - id: v1GetClusterEvents
    intent: List cluster events
    question: What events have happened on my edge cluster?
  phrasing_ops: 84
  slug: spectro-cloud-edge-mgmt-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The edgehosts API from Spectro Cloud — 22 operation(s) for edgehosts.
  name: Spectro Cloud Edgehosts API
  phrasing_intents:
  - id: v1EdgeHostDevicesList
    intent: List edge host devices (deprecated)
    question: How do I list edge host devices with the deprecated v1 endpoint?
  - id: v1EdgeHostDevicesCreate
    intent: Create an edge host device
    question: How do I register a new edge host device?
  - id: v1EdgeHostsMetadataQuickFilterGet
    intent: List edge host metadata by quick filter
    question: Can I get edge host metadata matching a quick filter?
  - id: v1EdgeHostDevicesRegister
    intent: Register an edge host device
    question: How do I register an edge host device with a spec?
  - id: v1EdgeHostsTagsGet
    intent: List edge host tags
    question: What tags are used on edge hosts?
  - id: v1EdgeTokensList
    intent: List edge host tokens
    question: Which edge host tokens exist?
  - id: v1EdgeTokensCreate
    intent: Create an edge host token
    question: How do I create an edge host registration token?
  - id: v1EdgeTokensUidDelete
    intent: Delete an edge host token
    question: How do I revoke an edge host registration token?
  phrasing_ops: 30
  slug: spectro-cloud-edgehosts-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The events API from Spectro Cloud — 3 operation(s) for events.
  name: Spectro Cloud Events API
  phrasing_intents:
  - id: v1EventsComponentsList
    intent: List component events
    question: What component events have been recorded across my Palette projects?
  - id: v1EventsComponentsCreate
    intent: Record a component event
    question: How do I log an event for a Palette component?
  - id: v1EventsComponentsCreateBulk
    intent: Record component events in bulk
    question: Can I send several component events in one request?
  - id: v1EventsComponentsObjTypeUidDelete
    intent: Delete component events for an object
    question: Can I clear all component events for an object?
  - id: v1EventsComponentsObjTypeUidList
    intent: List component events for an object
    question: What component events are recorded for a given object?
  phrasing_ops: 5
  slug: spectro-cloud-events-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The features API from Spectro Cloud — 2 operation(s) for features.
  name: Spectro Cloud Features API
  phrasing_intents:
  - id: v1FeaturesList
    intent: List features
    question: Which features are available in my Spectro Cloud project?
  - id: v1FeaturesUpdate
    intent: Update a feature
    question: How do I change the spec of an existing feature?
  phrasing_ops: 2
  slug: spectro-cloud-features-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The filters API from Spectro Cloud — 4 operation(s) for filters.
  name: Spectro Cloud Filters API
  phrasing_intents:
  - id: v1FiltersList
    intent: List all tag filters
    question: Which tag filters exist in my Spectro Cloud project?
  - id: v1FiltersMetadata
    intent: List metadata for tag filters
    question: What metadata is available for tag filters?
  - id: v1TagFiltersCreate
    intent: Create a tag filter
    question: How do I filter resources by tag in Spectro Cloud?
  - id: v1TagFilterUidDelete
    intent: Delete a tag filter
    question: How do I delete a tag filter?
  - id: v1TagFilterUidGet
    intent: Get a tag filter
    question: What does a specific tag filter contain?
  - id: v1TagFilterUidUpdate
    intent: Update a tag filter
    question: How do I change an existing tag filter?
  phrasing_ops: 6
  slug: spectro-cloud-filters-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The grpc API from Spectro Cloud — 1 operation(s) for grpc.
  name: Spectro Cloud Grpc API
  phrasing_intents:
  - id: V1GrpcConfiguration
    intent: Get the gRPC configuration
    question: What gRPC settings are configured for my project?
  phrasing_ops: 1
  slug: spectro-cloud-grpc-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The health API from Spectro Cloud — 2 operation(s) for health.
  name: Spectro Cloud Health API
  phrasing_intents:
  - id: V1HealthPing
    intent: Ping the service health endpoint
    question: Is the service up and responding to a ping?
  - id: V1HealthReady
    intent: Check whether the service is ready
    question: Is the service ready to accept requests?
  phrasing_ops: 2
  slug: spectro-cloud-health-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The installers API from Spectro Cloud — 1 operation(s) for installers.
  name: Spectro Cloud Installers API
  phrasing_intents:
  - id: v1SpectrospectroInstallerCreate
    intent: Create the spectro installer
    question: How do I install the spectro agent on a cluster?
  phrasing_ops: 1
  slug: spectro-cloud-installers-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The metrics API from Spectro Cloud — 2 operation(s) for metrics.
  name: Spectro Cloud Metrics API
  phrasing_intents:
  - id: v1MetricsList
    intent: Get metrics for a resource kind
    question: How do I get the CPU and memory metrics for all nodes of a kind?
  - id: v1MetricsUidDelete
    intent: Delete metrics for a resource
    question: How do I clear the metrics stored for a node?
  - id: v1MetricsUidList
    intent: Get metric values for one resource by UID
    question: What are the CPU and memory values of one specific cluster over the last few hours?
  phrasing_ops: 3
  slug: spectro-cloud-metrics-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The notifications API from Spectro Cloud — 5 operation(s) for notifications.
  name: Spectro Cloud Notifications API
  phrasing_intents:
  - id: v1NotificationsList
    intent: List notifications
    question: What notifications have been sent across my Palette account?
  - id: v1NotificationsEventCreate
    intent: Send a notification event
    question: How do I send a custom notification event to Palette?
  - id: v1NotificationsObjTypeUidList
    intent: List notifications for an object
    question: What notifications are pending for a specific cluster or service?
  - id: v1NotificationsUidAck
    intent: Acknowledge a notification
    question: How do I acknowledge a notification so it stops alerting?
  - id: v1NotificationsUidDone
    intent: Mark a notification action as done
    question: How do I mark a notification action as done?
  phrasing_ops: 5
  slug: spectro-cloud-notifications-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The overlords API from Spectro Cloud — 29 operation(s) for overlords.
  name: Spectro Cloud Overlords API
  phrasing_intents:
  - id: v1OverlordsList
    intent: List private gateways
    question: Which private gateways does my tenant own?
  - id: v1OverlordsCloudStackManifest
    intent: Get CloudStack private gateway manifests
    question: What manifests do I need to install a CloudStack private gateway?
  - id: v1OverlordsUidCloudStackAccountCreate
    intent: Create a CloudStack private gateway account
    question: How do I add CloudStack credentials to a private gateway?
  - id: v1OverlordsUidCloudStackAccountUpdate
    intent: Update a CloudStack private gateway account
    question: How do I change the CloudStack credentials on a private gateway?
  - id: v1OverlordsUidCloudStackAccountValidate
    intent: Validate a CloudStack private gateway account
    question: Can I check that CloudStack credentials work before saving them?
  - id: v1OverlordsUidCloudStackCloudConfigCreate
    intent: Create a CloudStack private gateway config
    question: How do I set up a new CloudStack private gateway cluster?
  - id: v1OverlordsUidCloudStackCloudConfigUpdate
    intent: Update a CloudStack private gateway config
    question: How do I resize the machine pool on a CloudStack private gateway?
  - id: v1OverlordsUidCloudStackClusterProfile
    intent: Get a CloudStack private gateway cluster profile
    question: What cluster profile is a CloudStack private gateway using?
  phrasing_ops: 47
  slug: spectro-cloud-overlords-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The packs API from Spectro Cloud — 6 operation(s) for packs.
  name: Spectro Cloud Packs API
  phrasing_intents:
  - id: v1PacksSummaryList
    intent: List packs
    question: Which packs are available in my Spectro Cloud project?
  - id: v1PacksSearch
    intent: Search packs with a filter
    question: How do I find packs that match a specific filter?
  - id: v1PacksNameRegistryUidList
    intent: List packs from a registry
    question: What packs are available in a given registry?
  - id: v1PacksPackUidLogo
    intent: Get a pack's logo
    question: How do I get the logo image for a pack?
  - id: v1PacksUid
    intent: Get a pack
    question: How do I look up one pack by its UID?
  - id: v1PacksUidReadme
    intent: Get a pack's readme
    question: Where can I read the documentation for a pack?
  phrasing_ops: 6
  slug: spectro-cloud-packs-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The pcg API from Spectro Cloud — 4 operation(s) for pcg.
  name: Spectro Cloud Pcg API
  phrasing_intents:
  - id: v1PcgSelfHosted
    intent: Get the private gateway manifest link
    question: Where do I get the private gateway manifest for my cluster?
  - id: v1PcgUidRegister
    intent: Register a private cluster gateway
    question: How do I register a private cluster gateway with a pairing code?
  - id: v1PcgUidAllyManifestGet
    intent: Get the PCG ally manifest
    question: What does the ally manifest of my private cluster gateway contain?
  - id: v1PcgUidJetManifestGet
    intent: Get the PCG jet manifest
    question: Where do I find the jet manifest for my private cluster gateway?
  phrasing_ops: 4
  slug: spectro-cloud-pcg-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The permissions API from Spectro Cloud — 1 operation(s) for permissions.
  name: Spectro Cloud Permissions API
  phrasing_intents:
  - id: v1PermissionsList
    intent: List available permissions
    question: What permissions can I grant to users?
  phrasing_ops: 1
  slug: spectro-cloud-permissions-api
- baseURL: https://edge-host-ip:5080
  baseurl_source: contract
  description: The ping API from Spectro Cloud — 1 operation(s) for ping.
  name: Spectro Cloud Ping API
  phrasing_intents:
  - id: V1Ping
    intent: Ping the service to check it is up
    question: Is the service up and responding?
  phrasing_ops: 1
  slug: spectro-cloud-ping-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The plans API from Spectro Cloud — 9 operation(s) for plans.
  name: Spectro Cloud Plans API
  phrasing_intents:
  - id: v1PlansList
    intent: List user plans
    question: Which user plans exist in my Spectro Cloud account?
  - id: v1PlansCreate
    intent: Create a user plan
    question: Can I create a new user plan for my account?
  - id: v1PlansUidGet
    intent: Get a user plan
    question: What are the details of one user plan?
  - id: v1PlansUidCreditsUidDelete
    intent: Delete a plan's credit
    question: How do I remove a credit entry from a plan?
  - id: v1PlansUidCreditsUidUpdate
    intent: Update a plan's credit
    question: How do I change the credit data on an existing plan?
  - id: v1PlansUidExpiryPatch
    intent: Set a plan's expiry
    question: How do I set an expiry date on a user plan?
  - id: v1PlansUidFreeCreditAdd
    intent: Add free credit to a plan
    question: How do I give a user plan some free credit?
  - id: v1PlansUidPlanLimitUpdate
    intent: Set a plan's monthly limit
    question: How do I cap how many times a user plan can be used each month?
  phrasing_ops: 11
  slug: spectro-cloud-plans-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The projects API from Spectro Cloud — 12 operation(s) for projects.
  name: Spectro Cloud Projects API
  phrasing_intents:
  - id: v1ProjectsList
    intent: List projects (deprecated)
    question: How do I list projects through the deprecated v1 endpoint?
  - id: v1ProjectsCreate
    intent: Create a Spectro Cloud project
    question: How do I create a project for a palette?
  - id: v1ProjectsAlerts
    intent: List supported alerts for a project
    question: Which alert types does a project support?
  - id: v1ProjectsUidDelete
    intent: Delete a project
    question: How do I delete a project?
  - id: v1ProjectsUidGet
    intent: Get a project
    question: How do I look up one project by its UID?
  - id: v1ProjectsUidUpdate
    intent: Update a project's spec
    question: How do I change a project's spec?
  - id: v1ProjectsUidAlertDelete
    intent: Delete an alert on a project
    question: How do I remove a breached baseline alert from a project?
  - id: v1ProjectsUidAlertCreate
    intent: Create an alert on a project
    question: How do I create a new alert on a project?
  phrasing_ops: 23
  slug: spectro-cloud-projects-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The registries API from Spectro Cloud — 28 operation(s) for registries.
  name: Spectro Cloud Registries API
  phrasing_intents:
  - id: v1RegistriesHelmList
    intent: List Helm chart registries
    question: Which Helm chart repositories are configured in my Palette project?
  - id: v1RegistriesHelmCreate
    intent: Create a Helm chart registry
    question: How do I add a Helm chart registry to Spectro Cloud?
  - id: v1RegistriesHelmSummaryList
    intent: Summarize Helm chart registries
    question: Can I get a quick summary of all Helm chart repositories?
  - id: V1RegistriesHelmValidate
    intent: Validate a Helm chart registry
    question: Can I check that a Helm chart repository endpoint and credentials are valid before saving it?
  - id: v1RegistriesHelmUidDelete
    intent: Delete a Helm chart registry
    question: How do I remove a Helm chart repository from Palette?
  - id: v1RegistriesHelmUidGet
    intent: Get a Helm chart registry
    question: What credentials and status does one Helm chart registry have?
  - id: v1RegistriesHelmUidUpdate
    intent: Update a Helm chart registry
    question: Can I change the credentials of an existing Helm chart repository?
  - id: v1RegistriesHelmUidSync
    intent: Sync a Helm chart registry
    question: How do I refresh the Helm charts in a Helm registry?
  phrasing_ops: 38
  slug: spectro-cloud-registries-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The roles API from Spectro Cloud — 3 operation(s) for roles.
  name: Spectro Cloud Roles API
  phrasing_intents:
  - id: v1RolesList
    intent: List roles
    question: Which roles are defined in my Spectro Cloud project?
  - id: v1RolesCreate
    intent: Create a role with permissions
    question: How do I create a new role with specific permissions?
  - id: v1RolesUidDelete
    intent: Delete a role
    question: How do I delete a role I no longer need?
  - id: v1RolesUidGet
    intent: Get a role
    question: What permissions does a particular role grant?
  - id: v1RolesUidUpdate
    intent: Update a role
    question: How do I change the permissions of an existing role?
  - id: v1RolesClone
    intent: Clone a role
    question: Can I duplicate an existing role with a new name?
  phrasing_ops: 6
  slug: spectro-cloud-roles-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The services API from Spectro Cloud — 2 operation(s) for services.
  name: Spectro Cloud Services API
  phrasing_intents:
  - id: v1ServiceVersionGet
    intent: Get the latest version of a service
    question: What is the latest version of a Palette service?
  - id: v1ServiceManifestGet
    intent: Get a service manifest for a version
    question: How do I download the manifest for a service at a specific version?
  phrasing_ops: 2
  slug: spectro-cloud-services-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The spcPolicies API from Spectro Cloud — 5 operation(s) for spcpolicies.
  name: Spectro Cloud Spc Policies API
  phrasing_intents:
  - id: V1SpcPoliciesMaintenanceCreate
    intent: Create a maintenance policy
    question: How do I create a policy that runs maintenance on clusters?
  - id: V1SpcPoliciesMaintenanceUidGet
    intent: Get a maintenance policy
    question: What does a maintenance policy I created look like?
  - id: V1SpcPoliciesMaintenanceUidUpdate
    intent: Update a maintenance policy
    question: How do I change the schedule of an existing maintenance policy?
  - id: V1SpcPoliciesTagsGet
    intent: List SPC policy tags
    question: What tags are used on SPC policies?
  - id: V1SpcPoliciesValidateName
    intent: Check an SPC policy name is valid
    question: Is a policy name already taken or invalid?
  - id: V1SpcPoliciesUidDelete
    intent: Delete an SPC policy
    question: How do I delete a policy I no longer need?
  phrasing_ops: 6
  slug: spectro-cloud-spcpolicies-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The spectroclusters API from Spectro Cloud — 158 operation(s) for spectroclusters.
  name: Spectro Cloud Spectroclusters API
  slug: spectro-cloud-spectroclusters-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The system API from Spectro Cloud — 95 operation(s) for system.
  name: Spectro Cloud System API
  slug: spectro-cloud-system-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The teams API from Spectro Cloud — 7 operation(s) for teams.
  name: Spectro Cloud Teams API
  phrasing_intents:
  - id: v1TeamsList
    intent: List teams in a project
    question: Which teams exist in my Spectro Cloud project?
  - id: v1TeamsCreate
    intent: Create a team with users and roles
    question: How do I create a new team and assign users and roles to it?
  - id: v1TeamsSummary
    intent: List team summaries (deprecated)
    question: Is the old GET team summary endpoint still supported?
  - id: v1TeamsSummaryGet
    intent: Filter team summaries with a POST body
    question: How do I filter team summaries using a POST body filter?
  - id: v1TeamsUidDelete
    intent: Delete a team
    question: How do I delete a team I no longer need?
  - id: v1TeamsUidGet
    intent: Get a team
    question: What are the details of one specific team?
  - id: v1TeamsUidPatch
    intent: Update a Spectro Cloud team
    question: Can I rename or edit a team I already created?
  - id: v1TeamsUidUpdate
    intent: Replace a team's spec and roles
    question: How do I fully replace a team's specification and roles?
  phrasing_ops: 16
  slug: spectro-cloud-teams-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The tenants API from Spectro Cloud — 51 operation(s) for tenants.
  name: Spectro Cloud Tenants API
  phrasing_intents:
  - id: v1TenantsList
    intent: List tenants
    question: Which tenants exist in my Palette account?
  - id: v1TenantsCreate
    intent: Create a tenant
    question: How do I create a new tenant?
  - id: v1MarketplaceAwsSetup
    intent: Set up an AWS Marketplace tenant
    question: How do I register an AWS Marketplace user through the browser setup link?
  - id: v1MarketplaceRegister
    intent: Register a marketplace user
    question: How do I finish the SaaS registration after buying on AWS Marketplace?
  - id: v1TenantsSelfSignUp
    intent: Self-sign up a tenant
    question: Can I sign up a new tenant myself without an admin?
  - id: v1TenantsSelfSignUpActivate
    intent: Activate a self-signed tenant
    question: How do I activate a tenant I signed up myself?
  - id: v1TenantsValidate
    intent: Validate a tenant
    question: Is a tenant name or email already taken?
  - id: v1TenantsDelete
    intent: Delete a tenant
    question: How do I delete a tenant I no longer need?
  phrasing_ops: 80
  slug: spectro-cloud-tenants-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The tunnel API from Spectro Cloud — 1 operation(s) for tunnel.
  name: Spectro Cloud Tunnel API
  phrasing_intents:
  - id: V1TunnelConfiguration
    intent: Get the tunnel configuration
    question: What tunnel configuration is currently set up for my project?
  phrasing_ops: 1
  slug: spectro-cloud-tunnel-api
- baseURL: https://edge-host-ip:5080
  baseurl_source: contract
  description: The users API from Spectro Cloud — 44 operation(s) for users.
  name: Spectro Cloud Users API
  phrasing_intents:
  - id: V1CurrentUser
    intent: Get my own user profile
    question: Who am I logged in as in Spectro Cloud?
  - id: v1PatchCurrentUser
    intent: Update my own user settings
    question: How do I change my own username or SSH keys?
  - id: V1UserLogin
    intent: Log in as a user
    question: How do I authenticate as a user with a username and password?
  - id: V1UserLogout
    intent: Log out of the system
    question: How do I sign out of Spectro Cloud?
  - id: V1UserPasswordReset
    intent: Reset my password
    question: How do I change my password?
  - id: V1UserTokenRenewal
    intent: Refresh my authentication token
    question: How do I get a new access token without logging in again?
  - id: v1UsersList
    intent: List users in my context
    question: Who are the users in my Spectro Cloud context?
  - id: v1UsersCreate
    intent: Create a user
    question: How do I create a new user account?
  phrasing_ops: 70
  slug: spectro-cloud-users-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The workspaces API from Spectro Cloud — 14 operation(s) for workspaces.
  name: Spectro Cloud Workspaces API
  phrasing_intents:
  - id: v1WorkspacesCreate
    intent: Create a workspace
    question: How do I create a new workspace in Spectro Cloud?
  - id: v1TeamsWorkspaceGetRoles
    intent: List a team's workspace roles
    question: Which workspaces and roles does a given team have?
  - id: v1TeamsWorkspaceRolesPut
    intent: Update a team's workspace roles
    question: How do I change which workspaces a team can access?
  - id: v1UsersWorkspaceGetRoles
    intent: List a user's workspace roles
    question: Which workspaces and roles does a given user have?
  - id: v1UsersWorkspaceRolesPut
    intent: Update a user's workspace roles
    question: How do I change which workspaces a user can access?
  - id: v1WorkspacesValidateName
    intent: Check if a workspace name is valid
    question: Is a given workspace name valid for my project?
  - id: v1WorkspacesUidDelete
    intent: Delete a workspace
    question: How do I delete a workspace?
  - id: v1WorkspacesUidGet
    intent: Get a workspace
    question: How do I look up a workspace by its UID?
  phrasing_ops: 21
  slug: spectro-cloud-workspaces-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The API Keys API from Spectro Cloud — 3 operation(s) for api keys.
  name: Spectro Cloud API Keys API
  phrasing_intents:
  - id: v1ApiKeysList
    intent: List API keys
    question: Which API keys have been issued to my account?
  - id: v1ApiKeysCreate
    intent: Create an API key
    question: How do I generate a new API key for my account?
  - id: v1ApiKeysUidDelete
    intent: Delete an API key
    question: How do I revoke an API key I no longer use?
  - id: v1ApiKeysUidGet
    intent: Get an API key
    question: What are the details of a specific API key?
  - id: v1ApiKeysUidActiveState
    intent: Activate or deactivate an API key
    question: Can I temporarily disable an API key without deleting it?
  - id: v1ApiKeysUidUpdate
    intent: Update an API key
    question: Can I rename or edit an existing API key?
  - id: v1ApiKeysUidState
    intent: Revoke or reactivate API key access
    question: Can I revoke an API key's access and later restore it?
  phrasing_ops: 7
  slug: spectro-cloud-api-keys-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The App Deployments API from Spectro Cloud — 9 operation(s) for app deployments.
  name: Spectro Cloud App Deployments API
  phrasing_intents:
  - id: v1AppDeploymentsVirtualClusterCreate
    intent: Create an app deployment in a virtual cluster
    question: How do I deploy an application into a virtual cluster?
  - id: v1AppDeploymentsClusterGroupCreate
    intent: Create an app deployment in a cluster group
    question: Can I deploy an application into one virtual cluster of a cluster group?
  - id: v1AppDeploymentsUidDelete
    intent: Delete an application deployment
    question: How do I remove a deployed application?
  - id: v1AppDeploymentsUidGet
    intent: Get an application deployment
    question: What are the details of a deployed application?
  - id: v1AppDeploymentsUidProfileGet
    intent: Get an application deployment's profile
    question: What does the profile of a deployed application contain?
  - id: v1AppDeploymentsUidProfileUpdate
    intent: Update an application deployment's profile
    question: How do I change the profile of a deployed application?
  - id: v1AppDeploymentsUidProfileApply
    intent: Apply an application deployment's profile updates
    question: How do I apply pending profile changes to a deployed application?
  - id: v1AppDeploymentsProfileTiersUidGet
    intent: Get one tier of an app deployment profile
    question: What does one tier of an application deployment profile contain?
  phrasing_ops: 13
  slug: spectro-cloud-app-deployments-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The Cloud Accounts API from Spectro Cloud — 32 operation(s) for cloud accounts.
  name: Spectro Cloud Cloud Accounts API
  phrasing_intents:
  - id: v1CloudAccountsCloudStackList
    intent: List Apache CloudStack cloud accounts
    question: Which Apache CloudStack cloud accounts are configured in Spectro Cloud?
  - id: v1CloudAccountsCloudStackCreate
    intent: Create an Apache CloudStack cloud account
    question: How do I add an Apache CloudStack account to Spectro Cloud?
  - id: v1CloudAccountsCloudStackDelete
    intent: Delete an Apache CloudStack cloud account
    question: How do I remove an Apache CloudStack account?
  - id: v1CloudAccountsCloudStackGet
    intent: Get an Apache CloudStack cloud account
    question: What are the details of one Apache CloudStack account?
  - id: v1CloudAccountsCloudStackUpdate
    intent: Update an Apache CloudStack cloud account
    question: Can I change the credentials of an existing Apache CloudStack account?
  - id: v1CloudstackAccountsUidDiskofferings
    intent: List disk offerings of a CloudStack account
    question: What disk offerings are available in a CloudStack account?
  - id: v1CloudstackAccountsUidDomains
    intent: List CloudStack domains for a cloud account
    question: Which CloudStack domains are available on a cloud account?
  - id: v1CloudstackAccountsUidKeypairs
    intent: List SSH key pairs of a CloudStack account
    question: Which SSH key pairs are available in a CloudStack account?
  phrasing_ops: 65
  slug: spectro-cloud-cloud-accounts-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The cluster groups API from Spectro Cloud — 10 operation(s) for cluster groups.
  name: Spectro Cloud cluster groups API
  phrasing_intents:
  - id: v1ClusterGroupsCreate
    intent: Create a cluster group
    question: How do I create a group of clusters to manage together?
  - id: v1ClusterGroupsDeveloperCreditUsageGet
    intent: Get developer credit usage by scope
    question: How much developer credit has each cluster group used?
  - id: v1ClusterGroupsHostClusterSummary
    intent: Summarize host clusters across cluster groups
    question: Which host clusters are managed by my cluster groups?
  - id: v1ClusterGroupsHostClusterMetadata
    intent: List host cluster metadata for cluster groups
    question: Which cluster groups have a host cluster attached?
  - id: v1ClusterGroupsValidateName
    intent: Validate a cluster group name
    question: Is a cluster group name already taken?
  - id: v1ClusterGroupsUidDelete
    intent: Delete a cluster group
    question: How do I delete a cluster group I no longer use?
  - id: v1ClusterGroupsUidGet
    intent: Get a cluster group
    question: What are the details of one cluster group?
  - id: v1ClusterGroupsUidHostClusterUpdate
    intent: Update host cluster references and config
    question: How do I change which host clusters a cluster group references?
  phrasing_ops: 12
  slug: spectro-cloud-cluster-groups-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The Data Sinks API from Spectro Cloud — 1 operation(s) for data sinks.
  name: Spectro Cloud Data Sinks API
  phrasing_intents:
  - id: V1DataSinksCloudWatchSink
    intent: Sync data to CloudWatch
    question: How do I send my cluster data to CloudWatch?
  phrasing_ops: 1
  slug: spectro-cloud-data-sinks-api
artifact_total: 261
collections:
- collection_type: open
  name: Local Management APIs activations API
  slug: open-spectro-cloud-activations-api
- collection_type: open
  name: Local Management APIs activations apiKeys API
  slug: open-spectro-cloud-apikeys-api
- collection_type: open
  name: Local Management APIs activations appDeployments API
  slug: open-spectro-cloud-appdeployments-api
- collection_type: open
  name: Local Management APIs activations appProfiles API
  slug: open-spectro-cloud-appprofiles-api
- collection_type: open
  name: Local Management APIs activations audits API
  slug: open-spectro-cloud-audits-api
- collection_type: open
  name: Local Management APIs activations auth API
  slug: open-spectro-cloud-auth-api
- collection_type: open
  name: Local Management APIs activations cloudaccounts API
  slug: open-spectro-cloud-cloudaccounts-api
- collection_type: open
  name: Local Management APIs activations cloudconfigs API
  slug: open-spectro-cloud-cloudconfigs-api
- collection_type: open
  name: Local Management APIs activations clouds API
  slug: open-spectro-cloud-clouds-api
- collection_type: open
  name: Local Management APIs activations clustergroups API
  slug: open-spectro-cloud-clustergroups-api
- collection_type: open
  name: Local Management APIs activations clusterprofiles API
  slug: open-spectro-cloud-clusterprofiles-api
- collection_type: open
  name: Local Management APIs activations clusterTemplates API
  slug: open-spectro-cloud-clustertemplates-api
- collection_type: open
  name: Local Management APIs activations dashboard API
  slug: open-spectro-cloud-dashboard-api
- collection_type: open
  name: Local Management APIs activations datasinks API
  slug: open-spectro-cloud-datasinks-api
- collection_type: open
  name: Local Management APIs activations edge-mgmt API
  slug: open-spectro-cloud-edge-mgmt-api
- collection_type: open
  name: Local Management APIs activations edgehosts API
  slug: open-spectro-cloud-edgehosts-api
- collection_type: open
  name: Local Management APIs activations events API
  slug: open-spectro-cloud-events-api
- collection_type: open
  name: Local Management APIs activations features API
  slug: open-spectro-cloud-features-api
- collection_type: open
  name: Local Management APIs activations filters API
  slug: open-spectro-cloud-filters-api
- collection_type: open
  name: Local Management APIs activations grpc API
  slug: open-spectro-cloud-grpc-api
- collection_type: open
  name: Local Management APIs activations health API
  slug: open-spectro-cloud-health-api
- collection_type: open
  name: Local Management APIs activations installers API
  slug: open-spectro-cloud-installers-api
- collection_type: open
  name: Local Management APIs activations metrics API
  slug: open-spectro-cloud-metrics-api
- collection_type: open
  name: Local Management APIs activations notifications API
  slug: open-spectro-cloud-notifications-api
- collection_type: open
  name: Local Management APIs activations overlords API
  slug: open-spectro-cloud-overlords-api
- collection_type: open
  name: Local Management APIs activations packs API
  slug: open-spectro-cloud-packs-api
- collection_type: open
  name: Local Management APIs activations pcg API
  slug: open-spectro-cloud-pcg-api
- collection_type: open
  name: Local Management APIs activations permissions API
  slug: open-spectro-cloud-permissions-api
- collection_type: open
  name: Local Management APIs activations ping API
  slug: open-spectro-cloud-ping-api
- collection_type: open
  name: Local Management APIs activations plans API
  slug: open-spectro-cloud-plans-api
- collection_type: open
  name: Local Management APIs activations projects API
  slug: open-spectro-cloud-projects-api
- collection_type: open
  name: Local Management APIs activations registries API
  slug: open-spectro-cloud-registries-api
- collection_type: open
  name: Local Management APIs activations roles API
  slug: open-spectro-cloud-roles-api
- collection_type: open
  name: Local Management APIs activations services API
  slug: open-spectro-cloud-services-api
- collection_type: open
  name: Local Management APIs activations spcPolicies API
  slug: open-spectro-cloud-spcpolicies-api
- collection_type: open
  name: Local Management APIs activations spectroclusters API
  slug: open-spectro-cloud-spectroclusters-api
- collection_type: open
  name: Local Management APIs activations system API
  slug: open-spectro-cloud-system-api
- collection_type: open
  name: Local Management APIs activations teams API
  slug: open-spectro-cloud-teams-api
- collection_type: open
  name: Local Management APIs activations tenants API
  slug: open-spectro-cloud-tenants-api
- collection_type: open
  name: Local Management APIs activations tunnel API
  slug: open-spectro-cloud-tunnel-api
- collection_type: open
  name: Local Management APIs activations users API
  slug: open-spectro-cloud-users-api
- collection_type: open
  name: Local Management APIs activations workspaces API
  slug: open-spectro-cloud-workspaces-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.spectrocloud.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/spectro-cloud/capabilities/spectro-cloud-capability-edges.yml
  title: Spectro Cloud Business Capability Map
  type: CapabilityMap
  url: capabilities/spectro-cloud-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/spectro-cloud/agentic-access/spectro-cloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spectro-cloud-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://spectrocloud.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.spectrocloud.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spectrocloud.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.spectrocloud.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.spectrocloud.com/tutorials/getting-started
- group: operate
  title: ''
  type: Support
  url: https://spectrocloud.atlassian.net/servicedesk/customer/portal/6
- group: start
  title: ''
  type: Login
  url: https://console.spectrocloud.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spectrocloud.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spectrocloud.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://www.spectrocloud.com/get-started
- group: company
  title: ''
  type: Blog
  url: https://www.spectrocloud.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spectrocloud
- group: auth
  href: https://artifacts.apis.io/spectro-cloud/authentication/spectro-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spectro-cloud-authentication.yml
- group: docs
  href: https://artifacts.apis.io/spectro-cloud/openapi/_original/spectro-cloud-palette-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/spectro-cloud-palette-openapi.json
- group: build
  href: https://artifacts.apis.io/spectro-cloud/packages/spectro-cloud-packages.yml
  title: ''
  type: Packages
  url: packages/spectro-cloud-packages.yml
- group: build
  href: https://artifacts.apis.io/spectro-cloud/packages/spectro-cloud-packages.yml
  title: ''
  type: SDKs
  url: packages/spectro-cloud-packages.yml
- group: build
  href: https://artifacts.apis.io/spectro-cloud/cli/spectro-cloud-cli.yml
  title: ''
  type: CLI
  url: cli/spectro-cloud-cli.yml
- group: agent
  href: https://artifacts.apis.io/spectro-cloud/mcp/spectro-cloud-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/spectro-cloud-mcp.yml
- group: agent
  href: https://artifacts.apis.io/spectro-cloud/llms/spectro-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spectro-cloud-llms.txt
- group: agent
  href: https://artifacts.apis.io/spectro-cloud/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/spectro-cloud/overlays/spectro-cloud-palette-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spectro-cloud-palette-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/spectro-cloud/well-known/spectro-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spectro-cloud-well-known.yml
- group: design
  href: https://artifacts.apis.io/spectro-cloud/conformance/spectro-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spectro-cloud-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.spectrocloud.com/security
- group: design
  href: https://artifacts.apis.io/spectro-cloud/errors/spectro-cloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spectro-cloud-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spectro-cloud/lifecycle/spectro-cloud-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spectro-cloud-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.spectrocloud.com/release-notes/
- group: operate
  href: https://artifacts.apis.io/spectro-cloud/changelog/spectro-cloud-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/spectro-cloud-changelog.yml
- group: design
  href: https://artifacts.apis.io/spectro-cloud/conventions/spectro-cloud-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spectro-cloud-conventions.yml
- group: design
  href: https://artifacts.apis.io/spectro-cloud/data-model/spectro-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spectro-cloud-data-model.yml
- group: operate
  href: https://artifacts.apis.io/spectro-cloud/rate-limits/spectro-cloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spectro-cloud-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/spectro-cloud/security/spectro-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spectro-cloud-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spectro-cloud/security/spectro-cloud-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/spectro-cloud-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/spectro-cloud/terms/spectro-cloud-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spectro-cloud-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spectro-cloud/privacy/spectro-cloud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spectro-cloud-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/spectro-cloud/compliance/spectro-cloud-compliance.yml
  title: ''
  type: Attestations
  url: compliance/spectro-cloud-compliance.yml
- group: other
  href: https://artifacts.apis.io/spectro-cloud/eligibility/spectro-cloud-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spectro-cloud-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/spectro-cloud/ai-preferences/spectro-cloud-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/spectro-cloud-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/spectro-cloud/data-license/spectro-cloud-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spectro-cloud-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/spectrocloud/palette-agent-toolkit
created: '2026-07-17'
description: Spectro Cloud provides Palette, an enterprise platform for managing the full lifecycle of Kubernetes clusters and cloud-native and AI infrastructure across data centers, public clouds, bare metal, and the edge. Palette uses declarative cluster profiles (packs, Helm charts, manifests) for repeatable deployments, unified VM, container, and AI-workload management, and granular governance across distributed and air-gapped environments. Palette VerteX adds FIPS 140 and FedRAMP posture for regulated and public-sector organizations. The Palette API is a large REST surface (1,200+ operations) covering clusters, cluster profiles, cloud accounts, projects, tenants, registries, and edge hosts, with Go/TypeScript SDKs, a Terraform provider, a Crossplane provider, and the Palette CLI for automation.
image: https://www.spectrocloud.com/favicon.ico
json_schemas:
- name: v1ActivationsSystemResponse
  property_count: 1
  slug: spectro-cloud-v1-activations-system-response
- name: v1ApiKeyActiveState
  property_count: 1
  slug: spectro-cloud-v1-api-key-active-state
- name: v1ApiKeyCreateResponse
  property_count: 2
  slug: spectro-cloud-v1-api-key-create-response
- name: v1ApiKeyEntity
  property_count: 2
  slug: spectro-cloud-v1-api-key-entity
- name: v1ApiKey
  property_count: 3
  slug: spectro-cloud-v1-api-key
- name: v1ApiKeyUpdate
  property_count: 2
  slug: spectro-cloud-v1-api-key-update
- name: v1ApiKeys
  property_count: 1
  slug: spectro-cloud-v1-api-keys
- name: v1AppDeploymentClusterGroupEntity
  property_count: 2
  slug: spectro-cloud-v1-app-deployment-cluster-group-entity
- name: v1AppDeploymentProfileVersions
  property_count: 3
  slug: spectro-cloud-v1-app-deployment-profile-versions
- name: v1AppDeployment
  property_count: 3
  slug: spectro-cloud-v1-app-deployment
- name: v1AppDeploymentVirtualClusterEntity
  property_count: 2
  slug: spectro-cloud-v1-app-deployment-virtual-cluster-entity
- name: v1AppProfileCloneMetaInputEntity
  property_count: 3
  slug: spectro-cloud-v1-app-profile-clone-meta-input-entity
- name: v1AppProfileEntity
  property_count: 2
  slug: spectro-cloud-v1-app-profile-entity
- name: v1AppProfile
  property_count: 3
  slug: spectro-cloud-v1-app-profile
- name: v1AppTierEntity
  property_count: 10
  slug: spectro-cloud-v1-app-tier-entity
- name: v1AppTierUpdateEntity
  property_count: 7
  slug: spectro-cloud-v1-app-tier-update-entity
- name: v1AuditMsgUpdate
  property_count: 1
  slug: spectro-cloud-v1-audit-msg-update
- name: v1Audit
  property_count: 2
  slug: spectro-cloud-v1-audit
- name: v1AuditSysMsg
  property_count: 2
  slug: spectro-cloud-v1-audit-sys-msg
- name: v1Audits
  property_count: 2
  slug: spectro-cloud-v1-audits
- name: v1AuthLogin
  property_count: 3
  slug: spectro-cloud-v1-auth-login
- name: V1AwsAccountSts
  property_count: 3
  slug: spectro-cloud-v1-aws-account-sts
- name: v1AwsCloudAccount
  property_count: 9
  slug: spectro-cloud-v1-aws-cloud-account
- name: v1AwsCloudConfig
  property_count: 5
  slug: spectro-cloud-v1-aws-cloud-config
- name: v1AwsS3BucketCredentials
  property_count: 4
  slug: spectro-cloud-v1-aws-s3-bucket-credentials
- name: v1AzureAccount
  property_count: 5
  slug: spectro-cloud-v1-azure-account
- name: v1AzureCloudAccount
  property_count: 7
  slug: spectro-cloud-v1-azure-cloud-account
- name: v1AzureCloudConfig
  property_count: 5
  slug: spectro-cloud-v1-azure-cloud-config
- name: v1BasicOciRegistrySpec
  property_count: 9
  slug: spectro-cloud-v1-basic-oci-registry-spec
- name: v1Bond
  property_count: 16
  slug: spectro-cloud-v1-bond
- name: v1BridgeRequest
  property_count: 9
  slug: spectro-cloud-v1-bridge-request
- name: v1Bridge
  property_count: 11
  slug: spectro-cloud-v1-bridge
- name: v1Channel
  property_count: 8
  slug: spectro-cloud-v1-channel
- name: v1CloudStackAccount
  property_count: 5
  slug: spectro-cloud-v1-cloud-stack-account
- name: v1CloudStackCloudAccount
  property_count: 5
  slug: spectro-cloud-v1-cloud-stack-cloud-account
- name: v1CloudStackCloudConfig
  property_count: 5
  slug: spectro-cloud-v1-cloud-stack-cloud-config
- name: v1ClusterGroupHostClusterEntity
  property_count: 2
  slug: spectro-cloud-v1-cluster-group-host-cluster-entity
- name: v1ClusterGroup
  property_count: 3
  slug: spectro-cloud-v1-cluster-group
- name: v1ClusterGroupsDeveloperCreditUsage
  property_count: 2
  slug: spectro-cloud-v1-cluster-groups-developer-credit-usage
- name: v1ClusterPreference
  property_count: 4
  slug: spectro-cloud-v1-cluster-preference
- name: v1ClusterProfileCloneMetaInputEntity
  property_count: 3
  slug: spectro-cloud-v1-cluster-profile-clone-meta-input-entity
- name: v1ClusterProfileEntity
  property_count: 2
  slug: spectro-cloud-v1-cluster-profile-entity
- name: v1ClusterProfileNotificationUpdateEntity
  property_count: 2
  slug: spectro-cloud-v1-cluster-profile-notification-update-entity
- name: v1ClusterProfilePacksManifests
  property_count: 2
  slug: spectro-cloud-v1-cluster-profile-packs-manifests
- name: v1ClusterProfile
  property_count: 5
  slug: spectro-cloud-v1-cluster-profile
- name: v1ClusterProfileSummary
  property_count: 3
  slug: spectro-cloud-v1-cluster-profile-summary
- name: v1ClusterProfileUpdateEntity
  property_count: 2
  slug: spectro-cloud-v1-cluster-profile-update-entity
- name: v1ClusterRbac
  property_count: 3
  slug: spectro-cloud-v1-cluster-rbac
- name: v1ClusterReconcile
  property_count: 3
  slug: spectro-cloud-v1-cluster-reconcile
- name: v1ClusterTemplatePoliciesUpdateEntity
  property_count: 1
  slug: spectro-cloud-v1-cluster-template-policies-update-entity
- name: v1ClusterTemplateProfileVariablesResponse
  property_count: 1
  slug: spectro-cloud-v1-cluster-template-profile-variables-response
- name: v1ClusterTemplateProfilesUpdateEntity
  property_count: 1
  slug: spectro-cloud-v1-cluster-template-profiles-update-entity
- name: v1ClusterTemplateProfilesVariablesBatchEntity
  property_count: 1
  slug: spectro-cloud-v1-cluster-template-profiles-variables-batch-entity
- name: v1ClusterTemplateVariablesUpdateEntity
  property_count: 1
  slug: spectro-cloud-v1-cluster-template-variables-update-entity
- name: v1CustomAccount
  property_count: 5
  slug: spectro-cloud-v1-custom-account
- name: v1.DataSinkCloudWatchConfig
  property_count: 2
  slug: spectro-cloud-v1-data-sink-cloud-watch-config
- name: v1EcrRegistrySpec
  property_count: 11
  slug: spectro-cloud-v1-ecr-registry-spec
- name: v1EdgeHostDevice
  property_count: 4
  slug: spectro-cloud-v1-edge-host-device
- name: v1EdgeHostDevices
  property_count: 2
  slug: spectro-cloud-v1-edge-host-devices
- name: v1EdgeHostHealth
  property_count: 3
  slug: spectro-cloud-v1-edge-host-health
- name: v1EdgeNativeMachinePoolConfig
  property_count: 16
  slug: spectro-cloud-v1-edge-native-machine-pool-config
- name: v1EdgeToken
  property_count: 3
  slug: spectro-cloud-v1-edge-token
- name: v1Event
  property_count: 7
  slug: spectro-cloud-v1-event
- name: v1FeatureUpdate
  property_count: 2
  slug: spectro-cloud-v1-feature-update
- name: v1Features
  property_count: 1
  slug: spectro-cloud-v1-features
- name: v1FiltersMetadata
  property_count: 1
  slug: spectro-cloud-v1-filters-metadata
- name: v1FiltersSummary
  property_count: 2
  slug: spectro-cloud-v1-filters-summary
- name: v1GcpAccountEntity
  property_count: 5
  slug: spectro-cloud-v1-gcp-account-entity
- name: v1GcpAccount
  property_count: 5
  slug: spectro-cloud-v1-gcp-account
- name: v1GrpcConfiguration
  property_count: 2
  slug: spectro-cloud-v1-grpc-configuration
- name: v1HealthPing
  property_count: 1
  slug: spectro-cloud-v1-health-ping
- name: v1HelmRegistrySpec
  property_count: 6
  slug: spectro-cloud-v1-helm-registry-spec
- name: v1IdentityProviders
  property_count: 0
  slug: spectro-cloud-v1-identity-providers
- name: v1LoginBannerSettings
  property_count: 3
  slug: spectro-cloud-v1-login-banner-settings
- name: v1LoginResponse
  property_count: 8
  slug: spectro-cloud-v1-login-response
- name: v1MaasCloudAccount
  property_count: 3
  slug: spectro-cloud-v1-maas-cloud-account
- name: v1MaasCloudConfig
  property_count: 5
  slug: spectro-cloud-v1-maas-cloud-config
- name: v1ManifestRefUpdateEntity
  property_count: 3
  slug: spectro-cloud-v1-manifest-ref-update-entity
- name: v1MarketplaceRegisterEntity
  property_count: 6
  slug: spectro-cloud-v1-marketplace-register-entity
- name: v1MetricTimeSeriesList
  property_count: 1
  slug: spectro-cloud-v1-metric-time-series-list
- name: v1MetricTimeSeries
  property_count: 1
  slug: spectro-cloud-v1-metric-time-series
- name: v1MfaCredentialCreationRequest
  property_count: 8
  slug: spectro-cloud-v1-mfa-credential-creation-request
- name: v1NotificationEvent
  property_count: 5
  slug: spectro-cloud-v1-notification-event
- name: v1Notifications
  property_count: 2
  slug: spectro-cloud-v1-notifications
- name: v1ObjectMeta
  property_count: 7
  slug: spectro-cloud-v1-object-meta
- name: v1OciImageRegistry
  property_count: 8
  slug: spectro-cloud-v1-oci-image-registry
- name: v1Organizations
  property_count: 1
  slug: spectro-cloud-v1-organizations
- name: v1OverlordCloudStackCloudConfig
  property_count: 5
  slug: spectro-cloud-v1-overlord-cloud-stack-cloud-config
- name: v1OverlordMaasCloudConfig
  property_count: 5
  slug: spectro-cloud-v1-overlord-maas-cloud-config
- name: v1OverlordVsphereCloudConfig
  property_count: 4
  slug: spectro-cloud-v1-overlord-vsphere-cloud-config
- name: v1PackMetadataList
  property_count: 2
  slug: spectro-cloud-v1-pack-metadata-list
- name: v1PackReadme
  property_count: 1
  slug: spectro-cloud-v1-pack-readme
- name: v1PackRegistrySpec
  property_count: 6
  slug: spectro-cloud-v1-pack-registry-spec
- name: v1PackSummaries
  property_count: 2
  slug: spectro-cloud-v1-pack-summaries
- name: v1PackTagEntity
  property_count: 10
  slug: spectro-cloud-v1-pack-tag-entity
- name: v1PacksFilterSpec
  property_count: 2
  slug: spectro-cloud-v1-packs-filter-spec
- name: v1PairingCode
  property_count: 1
  slug: spectro-cloud-v1-pairing-code
- name: v1PasswordResetRequest
  property_count: 2
  slug: spectro-cloud-v1-password-reset-request
- name: v1PcgSelfHostedParams
  property_count: 2
  slug: spectro-cloud-v1-pcg-self-hosted-params
- name: v1PcgServiceKubectlCommands
  property_count: 2
  slug: spectro-cloud-v1-pcg-service-kubectl-commands
- name: v1Permissions
  property_count: 0
  slug: spectro-cloud-v1-permissions
- name: v1Ping
  property_count: 1
  slug: spectro-cloud-v1-ping
- name: v1PlanAddFreeCreditUpdate
  property_count: 1
  slug: spectro-cloud-v1-plan-add-free-credit-update
- name: v1PlanChangeUpdate
  property_count: 6
  slug: spectro-cloud-v1-plan-change-update
- name: v1PlanExpiry
  property_count: 1
  slug: spectro-cloud-v1-plan-expiry
- name: v1PlanLimitUpdate
  property_count: 1
  slug: spectro-cloud-v1-plan-limit-update
- name: v1Plan
  property_count: 3
  slug: spectro-cloud-v1-plan
- name: v1Plans
  property_count: 2
  slug: spectro-cloud-v1-plans
- name: v1ProjectActiveResources
  property_count: 3
  slug: spectro-cloud-v1-project-active-resources
- name: v1ProjectCleanup
  property_count: 2
  slug: spectro-cloud-v1-project-cleanup
- name: v1Project
  property_count: 3
  slug: spectro-cloud-v1-project
- name: v1Projects
  property_count: 2
  slug: spectro-cloud-v1-projects
- name: v1RateConfig
  property_count: 10
  slug: spectro-cloud-v1-rate-config
- name: v1RegistrySyncStatus
  property_count: 6
  slug: spectro-cloud-v1-registry-sync-status
- name: v1ResourceRolesUpdateEntity
  property_count: 3
  slug: spectro-cloud-v1-resource-roles-update-entity
- name: v1ResourcesConsumption
  property_count: 4
  slug: spectro-cloud-v1-resources-consumption
- name: v1RoleClone
  property_count: 1
  slug: spectro-cloud-v1-role-clone
- name: v1Role
  property_count: 3
  slug: spectro-cloud-v1-role
- name: v1Roles
  property_count: 2
  slug: spectro-cloud-v1-roles
- name: v1ServiceManifest
  property_count: 4
  slug: spectro-cloud-v1-service-manifest
- name: v1ServiceVersion
  property_count: 4
  slug: spectro-cloud-v1-service-version
- name: v1SpcPolicyEntity
  property_count: 2
  slug: spectro-cloud-v1-spc-policy-entity
- name: v1SpcPolicyTags
  property_count: 1
  slug: spectro-cloud-v1-spc-policy-tags
- name: v1SpectroAwsClusterEntity
  property_count: 2
  slug: spectro-cloud-v1-spectro-aws-cluster-entity
- name: v1SpectroClusterProfilesResolvedValues
  property_count: 1
  slug: spectro-cloud-v1-spectro-cluster-profiles-resolved-values
- name: v1SpectroClusterProfiles
  property_count: 2
  slug: spectro-cloud-v1-spectro-cluster-profiles
- name: v1SpectroClusterUidSummary
  property_count: 3
  slug: spectro-cloud-v1-spectro-cluster-uid-summary
- name: v1SpectroCustomClusterEntity
  property_count: 2
  slug: spectro-cloud-v1-spectro-custom-cluster-entity
- name: v1SpectroEksClusterEntity
  property_count: 2
  slug: spectro-cloud-v1-spectro-eks-cluster-entity
- name: v1SpectroInstallerInputEntity
  property_count: 1
  slug: spectro-cloud-v1-spectro-installer-input-entity
- name: v1SpectroMaasClusterEntity
  property_count: 2
  slug: spectro-cloud-v1-spectro-maas-cluster-entity
- name: v1SpectroTunnelConfig
  property_count: 2
  slug: spectro-cloud-v1-spectro-tunnel-config
- name: v1SpectroVsphereClusterEntity
  property_count: 2
  slug: spectro-cloud-v1-spectro-vsphere-cluster-entity
- name: v1SplunkSinkSpec
  property_count: 5
  slug: spectro-cloud-v1-splunk-sink-spec
- name: v1SsoLogins
  property_count: 0
  slug: spectro-cloud-v1-sso-logins
- name: v1SystemActivationResponse
  property_count: 3
  slug: spectro-cloud-v1-system-activation-response
- name: v1SystemOidcClientSpec
  property_count: 8
  slug: spectro-cloud-v1-system-oidc-client-spec
- name: v1SystemPasswordPolicySpec
  property_count: 13
  slug: spectro-cloud-v1-system-password-policy-spec
- name: v1SystemResourceLimits
  property_count: 1
  slug: spectro-cloud-v1-system-resource-limits
- name: v1TagFilter
  property_count: 2
  slug: spectro-cloud-v1-tag-filter
- name: v1TagFilterSummary
  property_count: 2
  slug: spectro-cloud-v1-tag-filter-summary
- name: v1Team
  property_count: 3
  slug: spectro-cloud-v1-team
- name: v1Teams
  property_count: 2
  slug: spectro-cloud-v1-teams
- name: v1TeamsSummaryList
  property_count: 1
  slug: spectro-cloud-v1-teams-summary-list
- name: v1TeamsSummary
  property_count: 2
  slug: spectro-cloud-v1-teams-summary
- name: v1TeamsSummarySpec
  property_count: 2
  slug: spectro-cloud-v1-teams-summary-spec
- name: v1TenantOidcClientSpec
  property_count: 13
  slug: spectro-cloud-v1-tenant-oidc-client-spec
- name: v1TenantSamlRequestSpec
  property_count: 8
  slug: spectro-cloud-v1-tenant-saml-request-spec
- name: v1TenantSamlSpec
  property_count: 15
  slug: spectro-cloud-v1-tenant-saml-spec
- name: v1TunnelConfiguration
  property_count: 2
  slug: spectro-cloud-v1-tunnel-configuration
- name: v1Uid
  property_count: 1
  slug: spectro-cloud-v1-uid
- name: v1UserKubectlSession
  property_count: 12
  slug: spectro-cloud-v1-user-kubectl-session
- name: v1UserSpec
  property_count: 3
  slug: spectro-cloud-v1-user-spec
- name: v1UserToken
  property_count: 2
  slug: spectro-cloud-v1-user-token
- name: v1UsersSummary
  property_count: 2
  slug: spectro-cloud-v1-users-summary
- name: v1VirtualCloudConfig
  property_count: 5
  slug: spectro-cloud-v1-virtual-cloud-config
- name: v1VLAN
  property_count: 13
  slug: spectro-cloud-v1-vlan
- name: v1VLANRequest
  property_count: 9
  slug: spectro-cloud-v1-vlanrequest
- name: v1VsphereAccount
  property_count: 5
  slug: spectro-cloud-v1-vsphere-account
- name: v1VsphereCloudConfig
  property_count: 5
  slug: spectro-cloud-v1-vsphere-cloud-config
- name: v1WorkspaceBackupConfigEntity
  property_count: 3
  slug: spectro-cloud-v1-workspace-backup-config-entity
- name: v1WorkspaceClusterNamespacesEntity
  property_count: 3
  slug: spectro-cloud-v1-workspace-cluster-namespaces-entity
- name: v1WorkspaceClustersWorkloadDaemonSets
  property_count: 2
  slug: spectro-cloud-v1-workspace-clusters-workload-daemon-sets
- name: v1WorkspaceClustersWorkloadRoleBindings
  property_count: 2
  slug: spectro-cloud-v1-workspace-clusters-workload-role-bindings
- name: v1WorkspaceClustersWorkloadStatefulSets
  property_count: 2
  slug: spectro-cloud-v1-workspace-clusters-workload-stateful-sets
- name: v1WorkspaceResourceAllocationsEntity
  property_count: 3
  slug: spectro-cloud-v1-workspace-resource-allocations-entity
- name: v1WorkspaceRestoreConfigEntity
  property_count: 2
  slug: spectro-cloud-v1-workspace-restore-config-entity
jsonld:
- class_count: 120
  name: Spectro Cloud Context
  property_count: 140
  slug: spectro-cloud-context
layout: provider
modified: '2026-10-06'
name: Spectro Cloud
nav: Providers
network: true
overview: 'Spectro Cloud publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Activations API, App Profiles API, Audits API, and 39 more. Tagged areas include Company, Infrastructure, Kubernetes, Cloud-Native, and Cluster Management.


  The Spectro Cloud catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Spectro Cloud''s developer surface includes documentation, API reference, getting-started guide, support, signup flow, engineering blog, authentication, and 36 more developer resources.'
random_paper: 28
rate_limits:
- limit_count: 1
  name: Spectro Cloud Rate Limits
  slug: spectro-cloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Spectro Cloud API Rules
  rule_count: 10
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 4
  slug: spectro-cloud-rules
score:
  band: strong
  composite: 65.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 58.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.31
  coverage:
    artifact_dirs: 44
    catalog_earned: 63.5
    catalog_earned_first_party: 8.0
    catalog_gap: 51.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 57.1
    developer_ergonomics: 73.8
    discoverability: 78.6
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 65.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 95.2
      derived: 0
      marker_coverage: 0.0
      total: 42
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: fedramp
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/spectro-cloud/spectro-cloud-2026-08-17T082021.png
security:
- kind: authentication
  name: Spectro Cloud Authentication
  slug: spectro-cloud-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Spectro Cloud Domain Security
  slug: spectro-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Spectro Cloud Trust Center
  slug: spectro-cloud-trust-center
  summary_line: FedRAMP
skill_count: 3
skills:
- name: authenticate-and-inspect-clusters
  slug: spectro-cloud-authenticate-and-inspect-clusters
  url: https://artifacts.apis.io/spectro-cloud/skills/spectro-cloud-authenticate-and-inspect-clusters.md
- name: create-and-publish-cluster-profile
  slug: spectro-cloud-create-and-publish-cluster-profile
  url: https://artifacts.apis.io/spectro-cloud/skills/spectro-cloud-create-and-publish-cluster-profile.md
- name: manage-projects
  slug: spectro-cloud-manage-projects
  url: https://artifacts.apis.io/spectro-cloud/skills/spectro-cloud-manage-projects.md
slug: spectro-cloud
tags:
- Company
- Infrastructure
- Kubernetes
- Cloud-Native
- Cluster Management
- Edge Computing
- Multi-Cloud
- DevOps
- AI Infrastructure
website: https://spectrocloud.com/
---
