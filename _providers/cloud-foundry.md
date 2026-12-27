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
    auth_clarity: bound
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 135
  human_in_the_loop: 4
  name: Cloud Foundry Agentic Access
  operation_count: 266
  slug: cloud-foundry-agentic-access
  summary_line: 266 operations · 135 acting · 4 human-in-the-loop
api_count: 2
apis:
- description: The User Account and Authentication (UAA) server is Cloud Foundry's identity provider and OAuth 2.0 authorization server. It issues tokens consumed by the Cloud Controller, brokers, and operator tooli
  name: Cloud Foundry UAA
  slug: uaa
- description: Loggregator is Cloud Foundry's distributed log and metric pipeline that aggregates application logs, platform component logs, and metrics for streaming consumption by users and external sinks. It expo
  name: Cloud Foundry Loggregator
  slug: loggregator
- description: BOSH is Cloud Foundry's release engineering tool for packaging, deploying, and managing distributed software. The BOSH Director API exposes deployment, stemcell, release, task, and VM lifecycle operat
  name: BOSH Director API
  slug: bosh
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: The Apps API from Cloud Foundry — 4 operation(s) for apps.
  name: Cloud Foundry Apps API
  phrasing_intents:
  - id: listApps
    intent: List apps in a space or org
    question: Which apps do I have access to in a space?
  - id: createApp
    intent: Create an app in a space
    question: How do I create a new app in a space?
  - id: getApp
    intent: Get an app
    question: What is the current state of one app?
  - id: updateApp
    intent: Update an app's name or environment
    question: Can I rename an existing app?
  - id: deleteApp
    intent: Delete an app
    question: How do I delete an app?
  - id: startApp
    intent: Start an app
    question: How do I start an app that is stopped?
  - id: stopApp
    intent: Stop an app
    question: How do I stop an app without deleting it?
  - id: restartApp
    intent: Restart an app
    question: How do I restart an app so it picks up new environment variables?
  phrasing_ops: 21
  slug: cloud-foundry-apps-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: The Builds API from Cloud Foundry — 1 operation(s) for builds.
  name: Cloud Foundry Builds API
  phrasing_intents:
  - id: listBuilds
    intent: List staging builds
    question: Which staging builds have failed?
  - id: createBuild
    intent: Stage a build from a package
    question: How do I stage a droplet from a package?
  - id: getBuild
    intent: Get a staging build
    question: What state is a particular staging build in?
  - id: updateBuild
    intent: Update a staging build
    question: Can I change the memory or disk limits of a staging build?
  - id: listAppBuilds
    intent: List an app's staging builds
    question: What staging builds exist for my app?
  - id: updateBuildViaApp
    intent: Update an app's staging build metadata
    question: Can I update metadata on an app's staging build?
  phrasing_ops: 6
  slug: cloud-foundry-builds-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: The Deployments API from Cloud Foundry — 1 operation(s) for deployments.
  name: Cloud Foundry Deployments API
  phrasing_intents:
  - id: listDeployments
    intent: List app deployments
    question: Which deployments have failed or are still in progress?
  - id: createDeployment
    intent: Deploy an app revision or droplet
    question: How do I deploy a specific droplet to an app?
  - id: getDeployment
    intent: Get a deployment
    question: What is the status of a particular deployment?
  - id: updateDeployment
    intent: Update a deployment's metadata
    question: Can I change the metadata on an existing deployment?
  - id: cancelDeployment
    intent: Cancel a deployment
    question: How do I stop a deployment that is stuck?
  - id: continueDeployment
    intent: Resume a paused deployment
    question: How do I resume a deployment that was paused?
  phrasing_ops: 6
  slug: cloud-foundry-deployments-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: The Jobs API from Cloud Foundry — 1 operation(s) for jobs.
  name: Cloud Foundry Jobs API
  phrasing_intents:
  - id: getJob
    intent: Get a job
    question: How do I check the status of a long-running job?
  phrasing_ops: 1
  slug: cloud-foundry-jobs-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: The Organizations API from Cloud Foundry — 2 operation(s) for organizations.
  name: Cloud Foundry Organizations API
  phrasing_intents:
  - id: listOrganizations
    intent: List organizations
    question: Which organizations can I see in Cloud Foundry?
  - id: createOrganization
    intent: Create an organization
    question: How do I create a new organization?
  - id: getOrganization
    intent: Get an organization
    question: What are the details of a specific organization?
  - id: updateOrganization
    intent: Update an organization
    question: How do I rename an existing organization?
  - id: deleteOrganization
    intent: Delete an organization
    question: What happens to user roles when an organization is deleted?
  - id: getDefaultDomainForOrganization
    intent: Get an organization's default domain
    question: What is the default domain of an organization?
  - id: getUsageSummaryForOrganization
    intent: Get an organization's memory and instance usage
    question: How much memory and how many app instances does my organization use?
  - id: listUsersForOrganization
    intent: List users in an organization
    question: Who are the users with roles in my organization?
  phrasing_ops: 10
  slug: cloud-foundry-organizations-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: The Service Instances API from Cloud Foundry — 2 operation(s) for service instances.
  name: Cloud Foundry Service Instances API
  phrasing_intents:
  - id: listServiceInstances
    intent: List service instances
    question: Which service instances do I have access to in Cloud Foundry?
  - id: createServiceInstance
    intent: Create a service instance
    question: How do I create a managed service instance?
  - id: getServiceInstance
    intent: Get a service instance
    question: What are the details of one service instance?
  - id: updateServiceInstance
    intent: Update a service instance
    question: Can I change the parameters of a managed service instance?
  - id: deleteServiceInstance
    intent: Delete a service instance
    question: How do I delete a service instance?
  - id: getServiceInstanceCredentials
    intent: Get credentials of a user-provided service instance
    question: Where do I find the credentials for a user-provided service instance?
  - id: getServiceInstanceParameters
    intent: Get the parameters of a managed service instance
    question: What parameters were used to provision a managed service instance?
  - id: getServiceInstancePermissions
    intent: Check my permissions on a service instance
    question: What read and manage permissions do I have on a Cloud Foundry service instance?
  phrasing_ops: 17
  slug: cloud-foundry-service-instances-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: The Spaces API from Cloud Foundry — 2 operation(s) for spaces.
  name: Cloud Foundry Spaces API
  phrasing_intents:
  - id: listSpaces
    intent: List spaces in an organization
    question: Which spaces do I have access to in my organization?
  - id: createSpace
    intent: Create a space
    question: How do I create a new space for my apps?
  - id: getSpace
    intent: Get a space
    question: What are the details of one space?
  - id: updateSpace
    intent: Rename or update a space
    question: How do I rename a space?
  - id: deleteSpace
    intent: Delete a space
    question: What happens to user roles when I delete a space?
  - id: applyManifestToSpace
    intent: Apply a manifest to apps in a space
    question: How do I push changes from a manifest into a space?
  - id: listSpaceFeatures
    intent: List features of a space
    question: Which features are enabled on a space?
  - id: getSpaceFeature
    intent: Get one feature of a space
    question: Is a particular feature enabled on a space?
  phrasing_ops: 17
  slug: cloud-foundry-spaces-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: Administrative operations for Cloud Foundry platform management.
  name: Cloud Foundry Admin API
  phrasing_intents:
  - id: clearBuildpackCache
    intent: Clear the buildpack cache
    question: How do I clear the buildpack cache to free up blobstore space?
  phrasing_ops: 1
  slug: cloud-foundry-admin-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: App usage events are a record of changes in the usage of apps and tasks.
  name: Cloud Foundry App Usage Events API
  phrasing_intents:
  - id: listAppUsageEvents
    intent: List app usage events
    question: What usage events have been recorded for my apps?
  - id: getAppUsageEvent
    intent: Get an app usage event
    question: How do I look up one app usage event by its guid?
  - id: purgeAndSeedAppUsageEvents
    intent: Purge and reseed app usage events
    question: How do I wipe all app usage events and repopulate them?
  phrasing_ops: 3
  slug: cloud-foundry-app-usage-events-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: List aggregated metrics of an application.
  name: Cloud Foundry Application Metric API V1 API
  phrasing_intents:
  - id: getV1AppsByGuidAggregatedMetricHistoriesByMetricType
    intent: Get aggregated instance metrics for an app
    question: How much CPU has my app used over a time window?
  phrasing_ops: 1
  slug: cloud-foundry-application-metric-api-v1-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: Audit events help Cloud Foundry operators monitor actions taken against resources (such as apps) via user or system actions.
  name: Cloud Foundry Audit Events API
  phrasing_intents:
  - id: listAuditEvents
    intent: List audit events
    question: Who changed what in my Cloud Foundry org last week?
  - id: getAuditEvent
    intent: Get an audit event
    question: What exactly happened in a specific audit event?
  phrasing_ops: 2
  slug: cloud-foundry-audit-events-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: Buildpacks are used during a build to download external dependencies and transform a package into an executable droplet.
  name: Cloud Foundry Buildpacks API
  phrasing_intents:
  - id: listBuildpacks
    intent: List buildpacks
    question: Which buildpacks are available for staging apps?
  - id: createBuildpack
    intent: Create a buildpack
    question: How do I register a new buildpack with Cloud Foundry?
  - id: getBuildpack
    intent: Get a buildpack
    question: What stack and position does a buildpack use?
  - id: updateBuildpack
    intent: Update a buildpack
    question: Can I change a buildpack's position or stack?
  - id: deleteBuildpack
    intent: Delete a buildpack
    question: How do I remove a buildpack I no longer use?
  - id: uploadBuildpack
    intent: Upload buildpack bits
    question: How do I upload the actual bits of a buildpack?
  phrasing_ops: 6
  slug: cloud-foundry-buildpacks-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: The Catalog API from Cloud Foundry — 1 operation(s) for catalog.
  name: Cloud Foundry Catalog API
  phrasing_intents:
  - id: catalog.get
    intent: List the service broker's catalog
    question: What services and plans does my service broker offer?
  phrasing_ops: 1
  slug: cloud-foundry-catalog-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: The Create Policy API V1 API from Cloud Foundry — 1 operation(s) for create policy api v1.
  name: Cloud Foundry Create Policy API V1 API
  phrasing_intents:
  - id: putV1AppsByGuidPolicy
    intent: Set an application's scaling policy
    question: How do I scale an application up and down automatically?
  phrasing_ops: 1
  slug: cloud-foundry-create-policy-api-v1-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: Work with application-specific custom metrics to scale your application.
  name: Cloud Foundry Custom Metrics API V1 API
  phrasing_intents:
  - id: postV1AppsByAppGuidMetrics
    intent: Submit custom metrics for dynamic scaling
    question: How do I send custom metrics from my app instances so they can scale automatically?
  phrasing_ops: 1
  slug: cloud-foundry-custom-metrics-api-v1-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: The Delete Policy API V1 API from Cloud Foundry — 1 operation(s) for delete policy api v1.
  name: Cloud Foundry Delete Policy API V1 API
  phrasing_intents:
  - id: deleteV1AppsByGuidPolicy
    intent: Delete an app's scaling policy
    question: How do I remove the scaling policy from an application?
  phrasing_ops: 1
  slug: cloud-foundry-delete-policy-api-v1-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: Domains represent a fully qualified domain name that is used for application routes.
  name: Cloud Foundry Domains API
  phrasing_intents:
  - id: listDomains
    intent: List all accessible domains
    question: Which domains can I access across all organizations?
  - id: createDomain
    intent: Create a domain
    question: How do I add a new domain for routing apps?
  - id: getDomain
    intent: Get a domain
    question: What are the details of one domain?
  - id: updateDomain
    intent: Update a domain's metadata
    question: Can I update the metadata on an existing domain?
  - id: deleteDomain
    intent: Delete a domain
    question: How do I remove a domain I no longer need?
  - id: shareDomain
    intent: Share an organization-scoped domain
    question: How do I let other organizations use my domain?
  - id: unshareDomain
    intent: Unshare an organization-scoped domain
    question: How do I stop another organization from using my domain?
  - id: checkReservedRoutesForDomain
    intent: Check reserved routes on a domain
    question: Is a particular route already reserved on this domain?
  phrasing_ops: 9
  slug: cloud-foundry-domains-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: Droplets are the result of staging an application package.
  name: Cloud Foundry Droplets API
  phrasing_intents:
  - id: listAppDroplets
    intent: List droplets for an app
    question: Which droplets belong to a particular app?
  - id: listDroplets
    intent: List all droplets
    question: What droplets exist across the whole platform?
  - id: createDroplet
    intent: Create a droplet from relationships
    question: How do I create a droplet without a package?
  - id: getDroplet
    intent: Get a droplet
    question: What is the state of a specific droplet?
  - id: updateDroplet
    intent: Update a droplet
    question: Can I change the image reference of an existing droplet?
  - id: deleteDroplet
    intent: Delete a droplet
    question: How do I delete a droplet?
  - id: downloadDroplet
    intent: Download a droplet's bits
    question: How do I download the bits of a staged droplet?
  - id: uploadDroplet
    intent: Upload droplet bits
    question: How do I upload droplet bits to a droplet?
  phrasing_ops: 9
  slug: cloud-foundry-droplets-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: 'There are two types of environment variable groups: running and staging.'
  name: Cloud Foundry Environment Variable Groups API
  phrasing_intents:
  - id: getEnvironmentVariableGroup
    intent: Get an environment variable group
    question: How do I read the environment variables set on a group?
  - id: updateEnvironmentVariableGroup
    intent: Update an environment variable group
    question: How do I add or change variables in an environment variable group?
  phrasing_ops: 2
  slug: cloud-foundry-environment-variable-groups-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: Feature flags are runtime flags that enable or disable functionality on the API.
  name: Cloud Foundry Feature Flags API
  phrasing_intents:
  - id: listFeatureFlags
    intent: List feature flags
    question: Which feature flags are enabled in my Cloud Foundry installation?
  - id: getFeatureFlag
    intent: Get a feature flag
    question: Is a particular feature flag enabled in my Cloud Foundry installation?
  - id: updateFeatureFlag
    intent: Enable or disable a feature flag
    question: How do I turn a feature flag on or off for my Cloud Foundry installation?
  phrasing_ops: 3
  slug: cloud-foundry-feature-flags-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: The Get Policy API V1 API from Cloud Foundry — 1 operation(s) for get policy api v1.
  name: Cloud Foundry Get Policy API V1 API
  phrasing_intents:
  - id: getV1AppsByGuidPolicy
    intent: Get an app's scaling policy
    question: How do I see the scaling policy for one app?
  phrasing_ops: 1
  slug: cloud-foundry-get-policy-api-v1-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: Info endpoints expose Cloud Controller configuration information.
  name: Cloud Foundry Info API
  phrasing_intents:
  - id: getPlatformInfo
    intent: Get information about the platform
    question: What version of Cloud Foundry is this platform running?
  - id: getPlatformUsageSummary
    intent: Get a high-level usage summary
    question: How much of the platform's capacity is being used right now?
  phrasing_ops: 2
  slug: cloud-foundry-info-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: Isolation Segments provide dedicated pools of resources to which apps can be deployed to isolate workloads.
  name: Cloud Foundry Isolation Segments API
  phrasing_intents:
  - id: listIsolationSegments
    intent: List isolation segments
    question: Which isolation segments exist in my Cloud Foundry system?
  - id: createIsolationSegment
    intent: Create an isolation segment
    question: How do I create a new isolation segment for my organizations?
  - id: getIsolationSegment
    intent: Get an isolation segment
    question: What are the details of a specific isolation segment?
  - id: updateIsolationSegment
    intent: Update an isolation segment
    question: Can I rename an existing isolation segment?
  - id: deleteIsolationSegment
    intent: Delete an isolation segment
    question: How do I delete an isolation segment I no longer need?
  - id: entitleOrganizationsForIsolationSegment
    intent: Entitle organizations to an isolation segment
    question: How do I give several organizations access to an isolation segment?
  - id: listOrganizationsForIsolationSegment
    intent: List entitled organizations (long path)
    question: Which organizations are entitled to a given isolation segment?
  - id: revokeIsolationSegmentForOrganization
    intent: Revoke an organization's entitlement
    question: How do I stop an organization from using a particular isolation segment?
  phrasing_ops: 10
  slug: cloud-foundry-isolation-segments-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: A manifest is a method for applying bulk configurations to apps and their underlying processes.
  name: Cloud Foundry Manifests API
  phrasing_intents:
  - id: generateManifest
    intent: Generate a manifest for an app
    question: Can I download the manifest that an app was deployed from?
  phrasing_ops: 1
  slug: cloud-foundry-manifests-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: Organization quotas are named sets of memory, log rate, service, and instance usage quotas.
  name: Cloud Foundry Organization Quotas API
  phrasing_intents:
  - id: listOrganizationQuotas
    intent: List organization quotas
    question: What quotas are defined for my Cloud Foundry organizations?
  - id: createOrganizationQuota
    intent: Create an organization quota
    question: How do I cap how many apps, routes and domains an organization can have?
  - id: getOrganizationQuota
    intent: Get an organization quota
    question: What limits does a particular organization quota set?
  - id: updateOrganizationQuota
    intent: Update an organization quota
    question: Can I raise the app limit on an existing organization quota?
  - id: deleteOrganizationQuota
    intent: Delete an organization quota
    question: Can I delete an organization quota that is still applied to organizations?
  - id: applyOrganizationQuota
    intent: Apply an organization quota to organizations
    question: How do I assign an organization quota to a specific organization?
  phrasing_ops: 6
  slug: cloud-foundry-organization-quotas-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: A package is an application’s ‘source code’; either raw bits for your application or a pointer to these bits.
  name: Cloud Foundry Packages API
  phrasing_intents:
  - id: listPackages
    intent: List packages
    question: Which packages exist in my Cloud Foundry account?
  - id: createPackage
    intent: Create a package
    question: How do I create a package to hold bits for an app?
  - id: getPackage
    intent: Get a package
    question: What type and state is a given package?
  - id: updatePackage
    intent: Update a package's registry credentials
    question: How do I change the registry username and password on a Docker package?
  - id: deletePackage
    intent: Delete a package
    question: How do I delete a package I no longer need?
  - id: listPackageDroplets
    intent: List droplets built from a package
    question: Which droplets were built from a particular package?
  - id: listAppPackages
    intent: List packages for an app
    question: What packages does a given app have?
  - id: uploadPackageBits
    intent: Upload bits to a package
    question: How do I upload a zip of app bits to a package?
  phrasing_ops: 9
  slug: cloud-foundry-packages-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: Processes define the runnable units of an app.
  name: Cloud Foundry Processes API
  phrasing_intents:
  - id: listProcesses
    intent: List all processes
    question: Which processes are running across my apps?
  - id: getProcess
    intent: Get a process
    question: What are the details of one process?
  - id: updateProcess
    intent: Update a process's command or health check
    question: How do I change the start command of a process?
  - id: listProcessInstances
    intent: List instances of a process
    question: Which instances of a process are running?
  - id: getProcessStats
    intent: Get stats for a process
    question: What are the stats for a process?
  - id: scaleProcess
    intent: Scale a process up or down
    question: How do I scale a process to more instances?
  - id: terminateProcessInstance
    intent: Terminate one process instance
    question: How do I stop a single misbehaving instance of a process?
  - id: listAppProcesses
    intent: List an app's processes
    question: Which processes, like web or worker, run an app?
  phrasing_ops: 13
  slug: cloud-foundry-processes-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: Resource Matches are used to determine if a resource has been previously uploaded to the Cloud Controller.
  name: Cloud Foundry Resource Matches API
  phrasing_intents:
  - id: postResourceMatches
    intent: Check which files are already cached
    question: How do I avoid re-uploading files I already have cached?
  phrasing_ops: 1
  slug: cloud-foundry-resource-matches-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: Revisions represent code used by an application at a specific time.
  name: Cloud Foundry Revisions API
  phrasing_intents:
  - id: getRevision
    intent: Get an app revision
    question: What does a particular revision of my app contain?
  - id: updateRevision
    intent: Update an app revision
    question: Can I change the metadata of an existing app revision?
  - id: getRevisionEnvironmentVariables
    intent: Get an app revision's environment variables
    question: What environment variables are set on a specific app revision?
  - id: listRevisionsForApp
    intent: List an app's revisions
    question: Which revisions have been created for my app?
  - id: listDeployedRevisionsForApp
    intent: List an app's deployed revisions
    question: Which revisions of my app are currently deployed?
  phrasing_ops: 5
  slug: cloud-foundry-revisions-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: Roles are used to control access to resources.
  name: Cloud Foundry Roles API
  phrasing_intents:
  - id: listRoles
    intent: List user roles in organizations and spaces
    question: Which roles do I have access to in my Cloud Foundry account?
  - id: createRole
    intent: Assign a user a role in an organization or space
    question: How do I give a user a role in an organization?
  - id: getRole
    intent: Get a role
    question: What does a particular role grant?
  - id: deleteRole
    intent: Revoke a role from a user
    question: How do I take away a role from a user?
  phrasing_ops: 4
  slug: cloud-foundry-roles-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: Root API endpoints that provide entry points and API information.
  name: Cloud Foundry Root API
  phrasing_intents:
  - id: getApiRoot
    intent: Get the root of the Cloud Foundry API
    question: Where are the API endpoints for my Cloud Foundry deployment?
  - id: getV3ApiRoot
    intent: Get the V3 API root
    question: What does the V3 API root return?
  phrasing_ops: 2
  slug: cloud-foundry-root-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: Routes are used to map a URL to an app.
  name: Cloud Foundry Routes API
  phrasing_intents:
  - id: listRoutes
    intent: List routes
    question: Which routes do I have access to in Cloud Foundry?
  - id: createRoute
    intent: Create a route
    question: How do I create a route to an app?
  - id: listDestinationsForRoute
    intent: List destinations of a route
    question: Which destinations are attached to a route?
  - id: insertDestinationsForRoute
    intent: Add destinations to a route
    question: How do I add more destinations to a route?
  - id: replaceDestinationsForRouteWithPatch
    intent: Replace all destinations of a route
    question: How do I replace every destination on a route?
  - id: updateDestinationProtocolForRoute
    intent: Change a route destination's protocol
    question: How do I change the protocol of a route destination?
  - id: removeDestinationForRoute
    intent: Remove a destination from a route
    question: How do I take a destination off a route?
  - id: listAppRoutes
    intent: List routes pointing at an app
    question: Which routes point at a given app?
  phrasing_ops: 15
  slug: cloud-foundry-routes-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: List the scaling history of an Application
  name: Cloud Foundry Scaling History API V1 API
  phrasing_intents:
  - id: getV1AppsByGuidScalingHistories
    intent: Get an app's scaling history
    question: What did my app scale up and down to over time?
  phrasing_ops: 1
  slug: cloud-foundry-scaling-history-api-v1-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: Security groups are used to control access to apps.
  name: Cloud Foundry Security Groups API
  phrasing_intents:
  - id: listSecurityGroups
    intent: List security groups
    question: Which security groups are defined in my Cloud Foundry org?
  - id: createSecurityGroup
    intent: Create a security group
    question: How do I create a new security group with a set of rules?
  - id: getSecurityGroup
    intent: Get a security group
    question: What rules are in a particular security group?
  - id: updateSecurityGroup
    intent: Update a security group
    question: Can I change the rules of an existing security group?
  - id: deleteSecurityGroup
    intent: Delete a security group
    question: How do I delete a security group I no longer use?
  - id: bindRunningSecurityGroup
    intent: Bind a security group to running spaces
    question: How do I apply a security group to the running lifecycle of spaces?
  - id: unbindRunningSecurityGroup
    intent: Unbind a security group from a running space
    question: How do I stop a security group from applying to the running lifecycle of one space?
  - id: bindStagingSecurityGroup
    intent: Bind a security group to staging spaces
    question: How do I apply a security group to the staging lifecycle of spaces?
  phrasing_ops: 9
  slug: cloud-foundry-security-groups-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: Service brokers are used to manage services.
  name: Cloud Foundry Service Brokers API
  phrasing_intents:
  - id: listServiceBrokers
    intent: List service brokers
    question: Which service brokers are available to me?
  - id: createServiceBroker
    intent: Create a service broker
    question: How do I register a new service broker with Cloud Foundry?
  - id: getServiceBroker
    intent: Get a service broker
    question: What URL and authentication does a service broker use?
  - id: updateServiceBroker
    intent: Update a service broker
    question: Can I change the URL of an existing service broker?
  - id: deleteServiceBroker
    intent: Delete a service broker
    question: How do I remove a service broker?
  phrasing_ops: 5
  slug: cloud-foundry-service-brokers-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: Service credential bindings are used to bind a service instance to an app.
  name: Cloud Foundry Service Credential Bindings API
  phrasing_intents:
  - id: listServiceCredentialBindings
    intent: List service credential bindings
    question: Which apps and service instances have credential bindings?
  - id: createServiceCredentialBinding
    intent: Create a service credential binding
    question: How do I bind a service instance to an app so the app can use its credentials?
  - id: getServiceCredentialBinding
    intent: Get a service credential binding
    question: What type and status does a credential binding have?
  - id: updateServiceCredentialBinding
    intent: Update labels and annotations on a credential binding
    question: Can I add labels to an existing credential binding?
  - id: deleteServiceCredentialBinding
    intent: Delete a service credential binding
    question: How do I unbind an app from a service instance?
  - id: getServiceCredentialBindingDetails
    intent: Get details of a credential binding
    question: What details are stored on a credential binding?
  - id: getServiceCredentialBindingParameters
    intent: Get the broker parameters of a credential binding
    question: What parameters did the service broker return for a credential binding?
  phrasing_ops: 7
  slug: cloud-foundry-service-credential-bindings-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: Service offerings are services that are available to be used.
  name: Cloud Foundry Service Offerings API
  phrasing_intents:
  - id: listServiceOfferings
    intent: List service offerings
    question: Which service offerings are available to me?
  - id: getServiceOffering
    intent: Get a service offering
    question: What are the details of one service offering?
  - id: updateServiceOffering
    intent: Update a service offering's labels and annotations
    question: Can I add labels to a service offering?
  - id: deleteServiceOffering
    intent: Delete a service offering
    question: How do I remove an orphaned service offering?
  phrasing_ops: 4
  slug: cloud-foundry-service-offerings-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: Service plans are plans for a service.
  name: Cloud Foundry Service Plans API
  phrasing_intents:
  - id: listServicePlans
    intent: List service plans
    question: Which service plans are available to my users?
  - id: getServicePlan
    intent: Get a service plan
    question: What are the details of one service plan?
  - id: updateServicePlan
    intent: Update a service plan's labels and annotations
    question: Can I add labels and annotations to a service plan?
  - id: deleteServicePlan
    intent: Delete a service plan
    question: How do I remove a service plan from the database?
  - id: getServicePlanVisibility
    intent: Get a service plan's visibility
    question: Which organizations can see a given service plan?
  - id: updateServicePlanVisibility
    intent: Replace a service plan's visibility organizations
    question: Can I replace the organizations a service plan is visible to?
  - id: applyServicePlanVisibility
    intent: Append organizations to a service plan's visibility
    question: How do I make a service plan visible to additional organizations?
  - id: removeOrganizationFromServicePlanVisibility
    intent: Remove an organization from a service plan's visibility
    question: How do I stop one organization from seeing a service plan?
  phrasing_ops: 8
  slug: cloud-foundry-service-plans-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: Service route bindings are used to bind a route to a service instance.
  name: Cloud Foundry Service Route Bindings API
  phrasing_intents:
  - id: listServiceRouteBindings
    intent: List route service bindings
    question: Which routes are bound to my service instances?
  - id: createServiceRouteBinding
    intent: Bind a route to a service instance
    question: How do I route traffic from a route to a service instance?
  - id: getServiceRouteBinding
    intent: Get a route binding
    question: What route and service instance does a route binding connect?
  - id: updateServiceRouteBinding
    intent: Update labels and annotations on a route binding
    question: Can I add labels or annotations to a route binding?
  - id: deleteServiceRouteBinding
    intent: Unbind a route from a service instance
    question: How do I stop routing traffic from a route to a service instance?
  - id: getServiceRouteBindingParameters
    intent: Get the broker parameters of a route binding
    question: What parameters did the service broker return for a route binding?
  phrasing_ops: 6
  slug: cloud-foundry-service-route-bindings-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: Service usage events are a record of changes in the usage of services.
  name: Cloud Foundry Service Usage Events API
  phrasing_intents:
  - id: listServiceUsageEvents
    intent: List service usage events
    question: Which service usage events have been recorded for my service instances?
  - id: getServiceUsageEvent
    intent: Get a service usage event
    question: What happened in a specific service usage event?
  - id: purgeAndSeedServiceUsageEvents
    intent: Purge and reseed service usage events
    question: How do I wipe all service usage events and seed fresh ones?
  phrasing_ops: 3
  slug: cloud-foundry-service-usage-events-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: The ServiceBindings API from Cloud Foundry — 2 operation(s) for servicebindings.
  name: Cloud Foundry Service Bindings API
  phrasing_intents:
  - id: serviceBinding.lastOperation.get
    intent: Check the last operation on a service binding
    question: Has the binding operation on my service binding finished?
  - id: serviceBinding.binding
    intent: Bind an application to a service instance
    question: How do I bind an app to a service instance?
  - id: serviceBinding.unbinding
    intent: Unbind an application from a service instance
    question: How do I unbind an app from a service instance?
  - id: serviceBinding.get
    intent: Get a service binding
    question: What credentials does a service binding hold?
  phrasing_ops: 4
  slug: cloud-foundry-servicebindings-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: Sidecars are used to run a process alongside an app.
  name: Cloud Foundry Sidecars API
  phrasing_intents:
  - id: getSidecar
    intent: Get a sidecar
    question: How do I see the command and memory of a sidecar?
  - id: updateSidecar
    intent: Update a sidecar
    question: How do I change the command a sidecar runs?
  - id: deleteSidecar
    intent: Delete a sidecar
    question: How do I remove a sidecar from an app?
  - id: listAppSidecars
    intent: List sidecars for an app
    question: Which sidecars are attached to my app?
  - id: createSidecar
    intent: Create a sidecar for an app
    question: How do I attach a sidecar to an app?
  - id: listProcessSidecars
    intent: List sidecars for a process
    question: Which sidecars run alongside a particular process?
  phrasing_ops: 6
  slug: cloud-foundry-sidecars-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: Space quotas are named sets of memory, log rate, service, and instance usage quotas.
  name: Cloud Foundry Space Quotas API
  phrasing_intents:
  - id: listSpaceQuotas
    intent: List space quotas
    question: Which space quotas exist in my organization?
  - id: createSpaceQuota
    intent: Create a space quota
    question: How do I cap how many apps, routes and services a space can use?
  - id: getSpaceQuota
    intent: Get a space quota
    question: What limits does a particular space quota set?
  - id: updateSpaceQuota
    intent: Update a space quota
    question: Can I raise the app limit on an existing space quota?
  - id: deleteSpaceQuota
    intent: Delete a space quota
    question: Can I delete a space quota that is still applied to spaces?
  - id: applySpaceQuota
    intent: Apply a space quota to spaces
    question: How do I cap the resources a space can use by applying a quota?
  - id: removeSpaceQuotaFromSpace
    intent: Remove a space quota from a space
    question: Can I lift a space quota from one space without deleting the quota?
  phrasing_ops: 7
  slug: cloud-foundry-space-quotas-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: Stacks are used to specify the operating system and runtime environment for an app.
  name: Cloud Foundry Stacks API
  phrasing_intents:
  - id: listStacks
    intent: List stacks
    question: Which stacks are available for apps to run on?
  - id: createStack
    intent: Create a stack
    question: How do I create a new stack for my apps?
  - id: getStack
    intent: Get a stack
    question: What details are stored for a particular stack?
  - id: updateStack
    intent: Update a stack
    question: Can I change the description of an existing stack?
  - id: deleteStack
    intent: Delete a stack
    question: How do I delete a stack I no longer use?
  - id: listAppsOnStack
    intent: List apps using a stack
    question: Which apps are running on a given stack?
  phrasing_ops: 6
  slug: cloud-foundry-stacks-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: Tasks are one-off commands that can be run against an app.
  name: Cloud Foundry Tasks API
  phrasing_intents:
  - id: listTasks
    intent: List all tasks I can see
    question: Which tasks have I run across all my apps?
  - id: getTask
    intent: Get a task
    question: What state is a particular task in?
  - id: updateTask
    intent: Update a task's metadata
    question: Can I change the metadata on a task?
  - id: cancelTask
    intent: Cancel a task with POST
    question: Is there a POST endpoint for canceling a task?
  - id: cancelTaskPut
    intent: Cancel a task with PUT
    question: Can I cancel a task that is still running?
  - id: cancelTaskShort
    intent: Cancel a task (deprecated short path)
    question: Is the short /cancel path for canceling tasks still supported?
  - id: listAppTasks
    intent: List an app's tasks
    question: What tasks have been run on one of my apps?
  - id: createTask
    intent: Run a one-off task on an app
    question: How do I run a one-off command on an app?
  phrasing_ops: 8
  slug: cloud-foundry-tasks-api
- baseURL: https://api.{system-domain}
  baseurl_source: declared
  description: Users are the users of the Cloud Foundry platform.
  name: Cloud Foundry Users API
  phrasing_intents:
  - id: listUsers
    intent: List users in the Cloud Controller
    question: Which users can I see in Cloud Foundry?
  - id: createUser
    intent: Create a user in the Cloud Controller
    question: How do I add a user to Cloud Foundry through the API?
  - id: getUser
    intent: Get a user
    question: What are the details of a particular user?
  - id: updateUser
    intent: Update a user's metadata
    question: Can I change a user's presentation name?
  - id: deleteUser
    intent: Delete a user
    question: What happens to a user's roles when I delete them?
  phrasing_ops: 5
  slug: cloud-foundry-users-api
artifact_total: 72
asyncapis:
- description: ''
  name: Cloud Foundry Event Surface
  slug: cloud-foundry-event-surface
collections:
- collection_type: open
  name: Cloud Foundry Cloud Controller API v3 Apps API
  slug: open-cloud-foundry-apps-api
- collection_type: open
  name: Cloud Foundry Cloud Controller API v3 Apps Builds API
  slug: open-cloud-foundry-builds-api
- collection_type: open
  name: Apps Cloud Foundry Cloud Controller API V3 API
  slug: open-cloud-foundry-cloud-foundry-cloud-controller-api-v3-api
- collection_type: open
  name: Cloud Foundry Cloud Controller API v3 Apps Deployments API
  slug: open-cloud-foundry-deployments-api
- collection_type: open
  name: Cloud Foundry Cloud Controller API v3 Apps Jobs API
  slug: open-cloud-foundry-jobs-api
- collection_type: open
  name: Cloud Foundry Cloud Controller API v3 Apps Organizations API
  slug: open-cloud-foundry-organizations-api
- collection_type: open
  name: Cloud Foundry Cloud Controller API v3 Apps Service Instances API
  slug: open-cloud-foundry-service-instances-api
- collection_type: open
  name: Cloud Foundry Cloud Controller API v3 Apps Spaces API
  slug: open-cloud-foundry-spaces-api
- collection_type: open
  name: Cloud Foundry Cloud Controller API v3
  slug: open-cloud-foundry
common:
- group: other
  href: https://artifacts.apis.io/cloud-foundry/capabilities/cloud-foundry-capability-edges.yml
  title: Cloud Foundry Business Capability Map
  type: CapabilityMap
  url: capabilities/cloud-foundry-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/cloud-foundry/scopes/cloud-foundry-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cloud-foundry-scopes.yml
- group: agent
  href: https://artifacts.apis.io/cloud-foundry/agentic-access/cloud-foundry-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cloud-foundry-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cloud-foundry/security/cloud-foundry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloud-foundry-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cloud-foundry/authentication/cloud-foundry-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloud-foundry-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cloud-foundry
- group: company
  title: ''
  type: Website
  url: https://www.cloudfoundry.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cloudfoundry.org/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/cloudfoundry
- group: other
  title: ''
  type: Foundation
  url: https://www.cloudfoundry.org/foundation/
- group: operate
  title: ''
  type: Community
  url: https://www.cloudfoundry.org/community/
- group: company
  title: ''
  type: Blog
  url: https://www.cloudfoundry.org/blog/
- group: other
  title: ''
  type: Events
  url: https://www.cloudfoundry.org/events/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.linuxfoundation.org/privacy
- group: other
  title: ''
  type: Trademark
  url: https://www.linuxfoundation.org/trademark-usage
- group: design
  href: https://artifacts.apis.io/cloud-foundry/json-ld/cloud-foundry-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloud-foundry-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloud-foundry/rules/cloud-foundry-rules.yml
  title: ''
  type: Spectral
  url: rules/cloud-foundry-rules.yml
- group: operate
  title: ''
  type: Slack
  url: https://cloudfoundry.slack.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cloudfoundry.org/terms/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.cloudfoundry.org/
- group: docs
  title: ''
  type: APIReference
  url: https://v3-apidocs.cloudfoundry.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cloudfoundry.org/cf-cli/getting-started.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cloudfoundry
- group: operate
  title: ''
  type: Support
  url: https://www.cloudfoundry.org/community/
- group: build
  href: https://artifacts.apis.io/cloud-foundry/packages/cloud-foundry-packages.yml
  title: ''
  type: Packages
  url: packages/cloud-foundry-packages.yml
- group: build
  href: https://artifacts.apis.io/cloud-foundry/packages/cloud-foundry-packages.yml
  title: ''
  type: SDKs
  url: packages/cloud-foundry-packages.yml
- group: build
  href: https://artifacts.apis.io/cloud-foundry/cli/cloud-foundry-cli.yml
  title: ''
  type: CLI
  url: cli/cloud-foundry-cli.yml
- group: agent
  href: https://artifacts.apis.io/cloud-foundry/llms/cloud-foundry-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloud-foundry-llms.txt
- group: other
  href: https://artifacts.apis.io/cloud-foundry/overlays/cloud-foundry-capi-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloud-foundry-capi-v3-overlay.yaml
- group: design
  href: https://artifacts.apis.io/cloud-foundry/conformance/cloud-foundry-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloud-foundry-conformance.yml
- group: design
  href: https://artifacts.apis.io/cloud-foundry/errors/cloud-foundry-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cloud-foundry-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cloud-foundry/lifecycle/cloud-foundry-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cloud-foundry-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/cloud-foundry/lifecycle/cloud-foundry-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cloud-foundry-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/cloud-foundry/security/cloud-foundry-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cloud-foundry-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cloud-foundry/security/cloud-foundry-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cloud-foundry-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/cloud-foundry/conventions/cloud-foundry-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cloud-foundry-conventions.yml
- group: operate
  href: https://artifacts.apis.io/cloud-foundry/changelog/cloud-foundry-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cloud-foundry-changelog.yml
- group: design
  href: https://artifacts.apis.io/cloud-foundry/data-model/cloud-foundry-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cloud-foundry-data-model.yml
- group: agent
  href: https://artifacts.apis.io/cloud-foundry/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/cloud-foundry/plans/cloud-foundry-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloud-foundry-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cloud-foundry/rate-limits/cloud-foundry-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloud-foundry-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/cloud-foundry/collections/cloud-foundry.postman_collection.json
  title: ''
  type: PostmanCollection
  url: collections/cloud-foundry.postman_collection.json
- group: build
  href: https://artifacts.apis.io/cloud-foundry/collections/cloud-foundry.opencollection.json
  title: ''
  type: OpenCollection
  url: collections/cloud-foundry.opencollection.json
- group: other
  href: https://artifacts.apis.io/cloud-foundry/asyncapi/cloud-foundry-event-surface.yml
  title: ''
  type: EventSurface
  url: asyncapi/cloud-foundry-event-surface.yml
created: '2024-01-01'
description: Cloud Foundry is an open-source, multi-cloud Platform as a Service (PaaS) governed by the Cloud Foundry Foundation. It provides a developer-friendly application platform where operators push source code or container images and Cloud Foundry handles staging, routing, scaling, and lifecycle management. The CF API (api.cloudfoundry.org) is the primary control plane and is documented at v3.cloudfoundry.org/version/release-candidate. The ecosystem also includes the User Account and Authentication (UAA) OAuth 2.0 server, the Loggregator log and metric pipeline, the Diego container scheduler, the Open Service Broker API for marketplace services, and the Eirini Kubernetes-based scheduler.
finops:
- has_sources: true
  method: derived
  name: Cloud Foundry Finops
  primary_unit: ''
  service_category: ''
  slug: cloud-foundry-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cloud-foundry.png
jsonld:
- class_count: 0
  name: Cloud Foundry Context
  property_count: 11
  slug: cloud-foundry-context
layout: provider
modified: '2026-09-05'
name: Cloud Foundry
nav: Providers
network: true
overview: 'Cloud Foundry publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 49 APIs, including Apps API, Builds API, Deployments API, and 46 more. Tagged areas include Cloud Foundry Foundation, Containers, Multi-Cloud, Open Source, and Platform-as-a-Service.


  The Cloud Foundry catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Cloud Foundry''s developer surface includes authentication, documentation, GitHub presence, engineering blog, API reference, getting-started guide, support, and 37 more developer resources.'
plans:
- name: Cloud Foundry Plans Pricing
  plan_count: 0
  slug: cloud-foundry-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Cloud Foundry Rate Limits
  slug: cloud-foundry-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Cloud Foundry API Rules
  rule_count: 10
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 5
  slug: cloud-foundry-rules
scopes:
- name: Cloud Foundry Scopes
  scope_count: 7
  slug: cloud-foundry-scopes
  summary_line: 7 scopes · implicit
score:
  band: strong
  composite: 55.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 50.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.04
  coverage:
    artifact_dirs: 37
    catalog_earned: 49.5
    catalog_earned_first_party: 0.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 31.8
    contract_quality: 66.1
    developer_ergonomics: 75.0
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 55.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 46
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/cloud-foundry/cloud-foundry-2026-06-20T174548.png
security:
- kind: authentication
  name: Cloud Foundry Authentication
  slug: cloud-foundry-authentication
  summary_line: http/mutualTLS/oauth2 · 4 schemes
- kind: domain-security
  name: Cloud Foundry Domain Security
  slug: cloud-foundry-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cloud Foundry Vulnerability Disclosure
  slug: cloud-foundry-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: cloud-foundry-deploy-application
  slug: cloud-foundry-deploy-application
  url: https://artifacts.apis.io/cloud-foundry/skills/cloud-foundry-deploy-application.md
- name: cloud-foundry-rollback-deployment
  slug: cloud-foundry-rollback-deployment
  url: https://artifacts.apis.io/cloud-foundry/skills/cloud-foundry-rollback-deployment.md
- name: cloud-foundry-run-task
  slug: cloud-foundry-run-task
  url: https://artifacts.apis.io/cloud-foundry/skills/cloud-foundry-run-task.md
slug: cloud-foundry
tags:
- Cloud Foundry Foundation
- Containers
- Multi-Cloud
- Open Source
- Platform-as-a-Service
- Platform
website: https://www.cloudfoundry.org/
---
