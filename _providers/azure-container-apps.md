---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 106
  human_in_the_loop: 6
  name: Azure Container Apps Agentic Access
  operation_count: 236
  slug: azure-container-apps-agentic-access
  summary_line: 236 operations · 106 acting · 6 human-in-the-loop
api_count: 2
apis:
- baseURL: https://management.azure.com
  baseurl_source: spec
  description: Manage container app jobs
  name: Azure Container Apps Jobs API
  phrasing_intents:
  - id: Jobs_ListBySubscription
    intent: List Container Apps Jobs in a subscription
    question: Which Container Apps Jobs exist across my whole subscription?
  - id: Jobs_ListByResourceGroup
    intent: List Container Apps Jobs in a resource group
    question: What jobs are in a particular resource group?
  - id: Jobs_Get
    intent: Get a Container Apps Job
    question: How do I read the properties of one Container Apps Job?
  - id: Jobs_CreateOrUpdate
    intent: Create or update a Container Apps Job
    question: How do I create a new Container Apps Job?
  - id: Jobs_Update
    intent: Patch a Container Apps Job's properties
    question: How do I change just some properties of a job without resending it?
  - id: Jobs_Delete
    intent: Delete a Container Apps Job
    question: How do I delete a Container Apps Job?
  - id: Jobs_ProxyGet
    intent: Get a Container Apps Job's detector property
    question: How do I read one specific property of a job's detector?
  - id: Jobs_ListDetectors
    intent: List diagnostics detectors for a job
    question: Which diagnostics detectors are available for a Container Apps Job?
  phrasing_ops: 17
  slug: azure-container-apps-jobs-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Agents API from Azure Container Apps — 5 operation(s) for agents.
  name: Azure Container Apps Agents API
  phrasing_intents:
  - id: Agents_ListBySubscription
    intent: List Container Apps agents across a subscription
    question: Which Container Apps agents exist in my whole subscription?
  - id: Agents_ListByResourceGroup
    intent: List Container Apps agents in a resource group
    question: What agents are deployed in one resource group?
  - id: Agents_Get
    intent: Get a Container Apps agent
    question: How do I view the configuration of one Container Apps agent?
  - id: Agents_CreateOrUpdate
    intent: Create or replace a Container Apps agent
    question: How do I create a Container Apps agent?
  - id: Agents_Update
    intent: Update a Container Apps agent
    question: Can I change an agent's tags or identity without recreating it?
  - id: Agents_Delete
    intent: Delete a Container Apps agent
    question: How do I delete a Container Apps agent?
  - id: Agents_Start
    intent: Start a Container Apps agent
    question: How do I start a stopped Container Apps agent?
  - id: Agents_Stop
    intent: Stop a Container Apps agent
    question: How do I stop a Container Apps agent?
  phrasing_ops: 8
  slug: azure-container-apps-agents-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AgentsConnectors API from Azure Container Apps — 4 operation(s) for agentsconnectors.
  name: Azure Container Apps Agents Connectors API
  phrasing_intents:
  - id: AgentsConnectors_ListByAgent
    intent: List an agent's data connectors
    question: Which data connectors are attached to my agent?
  - id: AgentsConnectors_Get
    intent: Get an agent connector's properties
    question: What are the current settings of one agent connector?
  - id: AgentsConnectors_CreateOrUpdate
    intent: Create or update an agent connector
    question: How do I add a new data connector to an agent?
  - id: AgentsConnectors_Delete
    intent: Delete an agent connector
    question: How do I remove a data connector from an agent?
  - id: AgentsConnectors_ListSecrets
    intent: Get an agent connector's secrets
    question: How do I retrieve the secrets stored for an agent connector?
  - id: AgentsConnectors_ListWithSecretsByAgent
    intent: List an agent's connectors with secrets
    question: Which of my agent's connectors have secrets stored?
  phrasing_ops: 6
  slug: azure-container-apps-agentsconnectors-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AvailableEnvironmentModes API from Azure Container Apps — 1 operation(s) for availableenvironmentmodes.
  name: Azure Container Apps Available Environment Modes API
  phrasing_intents:
  - id: AvailableEnvironmentModes_List
    intent: List managed environment modes available in a region
    question: Which managed environment modes can I create in a given region?
  phrasing_ops: 1
  slug: azure-container-apps-availableenvironmentmodes-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AvailableWorkloadProfiles API from Azure Container Apps — 1 operation(s) for availableworkloadprofiles.
  name: Azure Container Apps Available Workload Profiles API
  phrasing_intents:
  - id: AvailableWorkloadProfiles_Get
    intent: List workload profiles available for managed environments
    question: Which workload profiles can I choose when creating a managed environment in a region?
  phrasing_ops: 1
  slug: azure-container-apps-availableworkloadprofiles-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AzureFunctionsOnContainerApps API from Azure Container Apps — 4 operation(s) for azurefunctionsoncontainerapps.
  name: Azure Container Apps Azure Functions On Container Apps API
  phrasing_intents:
  - id: ContainerAppsFunctions_List
    intent: List the functions on a Container App
    question: Which Azure Functions are exposed on my Container App?
  - id: ContainerAppsFunctions_Get
    intent: Get a function on a Container App
    question: How do I read the details of one function on a Container App?
  - id: ContainerAppsRevisionFunctions_List
    intent: List the functions on a Container App revision
    question: Which functions are in a specific revision of my Container App?
  - id: ContainerAppsRevisionFunctions_Get
    intent: Get a function on a Container App revision
    question: How do I read one function's details on a Container App revision?
  phrasing_ops: 4
  slug: azure-container-apps-azurefunctionsoncontainerapps-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BillingMeters API from Azure Container Apps — 1 operation(s) for billingmeters.
  name: Azure Container Apps Billing Meters API
  phrasing_intents:
  - id: BillingMeters_Get
    intent: List billing meters for a region
    question: Which billing meters are available in a given region?
  phrasing_ops: 1
  slug: azure-container-apps-billingmeters-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Certificates API from Azure Container Apps — 4 operation(s) for certificates.
  name: Azure Container Apps Certificates API
  phrasing_intents:
  - id: ConnectedEnvironmentsCertificates_List
    intent: List certificates in a connected environment
    question: Which TLS certificates are installed in my connected environment?
  - id: ConnectedEnvironmentsCertificates_Get
    intent: Get a certificate in a connected environment
    question: How do I view one certificate installed in a connected environment?
  - id: ConnectedEnvironmentsCertificates_CreateOrUpdate
    intent: Create or update a certificate in a connected environment
    question: How do I upload a TLS certificate to a connected environment?
  - id: ConnectedEnvironmentsCertificates_Update
    intent: Update tags on a certificate in a connected environment
    question: Can I change the tags on a certificate in a connected environment?
  - id: ConnectedEnvironmentsCertificates_Delete
    intent: Delete a certificate from a connected environment
    question: How do I remove a certificate from a connected environment?
  - id: Certificates_List
    intent: List certificates in a managed environment
    question: Which certificates are in my managed environment?
  - id: Certificates_Get
    intent: Get a certificate in a managed environment
    question: How do I view one certificate in a managed environment?
  - id: Certificates_CreateOrUpdate
    intent: Create or update a certificate in a managed environment
    question: How do I upload a TLS certificate to a managed environment?
  phrasing_ops: 10
  slug: azure-container-apps-certificates-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ConnectedEnvironments API from Azure Container Apps — 6 operation(s) for connectedenvironments.
  name: Azure Container Apps Connected Environments API
  phrasing_intents:
  - id: ConnectedEnvironments_ListBySubscription
    intent: List connected environments in a subscription
    question: Which connected environments exist across my whole subscription?
  - id: ConnectedEnvironments_ListByResourceGroup
    intent: List connected environments in a resource group
    question: What connected environments are in one resource group?
  - id: ConnectedEnvironments_Get
    intent: Get a connected environment
    question: How do I view the properties of one connected environment?
  - id: ConnectedEnvironments_CreateOrUpdate
    intent: Create or update a connected environment
    question: How do I create a new connected environment for my apps?
  - id: ConnectedEnvironments_Update
    intent: Update tags on a connected environment
    question: Can I change the tags on an existing connected environment?
  - id: ConnectedEnvironments_Delete
    intent: Delete a connected environment
    question: How do I delete a connected environment I no longer use?
  - id: ConnectedEnvironmentsCertificates_List
    intent: List certificates in a connected environment
    question: Which certificates are installed in a connected environment?
  - id: ConnectedEnvironmentsCertificates_Get
    intent: Get a certificate in a connected environment
    question: How do I view one certificate installed in a connected environment?
  phrasing_ops: 12
  slug: azure-container-apps-connectedenvironments-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ConnectedEnvironmentsStorages API from Azure Container Apps — 2 operation(s) for connectedenvironmentsstorages.
  name: Azure Container Apps Connected Environments Storages API
  phrasing_intents:
  - id: ConnectedEnvironmentsStorages_List
    intent: List storage accounts on a connected environment
    question: Which storage accounts are attached to my connected environment?
  - id: ConnectedEnvironmentsStorages_Get
    intent: Get a storage account on a connected environment
    question: How do I look up one storage account on a connected environment?
  - id: ConnectedEnvironmentsStorages_CreateOrUpdate
    intent: Create or update storage on a connected environment
    question: How do I attach a new storage account to a connected environment?
  - id: ConnectedEnvironmentsStorages_Delete
    intent: Delete a storage account from a connected environment
    question: How do I detach a storage account from a connected environment?
  phrasing_ops: 4
  slug: azure-container-apps-connectedenvironmentsstorages-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ContainerAppsAuthConfigs API from Azure Container Apps — 2 operation(s) for containerappsauthconfigs.
  name: Azure Container Apps Container Apps Auth Configs API
  phrasing_intents:
  - id: ContainerAppsAuthConfigs_ListByContainerApp
    intent: List auth configs of a container app
    question: Which authentication configs are set on my container app?
  - id: ContainerAppsAuthConfigs_Get
    intent: Get one auth config of a container app
    question: How do I read a single auth config from a container app?
  - id: ContainerAppsAuthConfigs_CreateOrUpdate
    intent: Create or update a container app auth config
    question: How do I add an auth config to a container app?
  - id: ContainerAppsAuthConfigs_Delete
    intent: Delete a container app auth config
    question: How do I remove an auth config from a container app?
  phrasing_ops: 4
  slug: azure-container-apps-containerappsauthconfigs-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ContainerAppsLabelHistory API from Azure Container Apps — 2 operation(s) for containerappslabelhistory.
  name: Azure Container Apps Container Apps Label History API
  phrasing_intents:
  - id: ContainerAppsLabelHistory_ListLabelHistory
    intent: List a container app's label history
    question: Which revisions have been tagged on my container app?
  - id: ContainerAppsLabelHistory_GetLabelHistory
    intent: Get one label's revision history
    question: What revisions are attached to a specific label on my container app?
  - id: ContainerAppsLabelHistory_DeleteLabelHistory
    intent: Delete a label's revision history
    question: Can I clear the revision history for a label?
  phrasing_ops: 3
  slug: azure-container-apps-containerappslabelhistory-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ContainerAppsRevisionReplicas API from Azure Container Apps — 2 operation(s) for containerappsrevisionreplicas.
  name: Azure Container Apps Container Apps Revision Replicas API
  phrasing_intents:
  - id: ContainerAppsRevisionReplicas_ListReplicas
    intent: List replicas of a Container App revision
    question: Which replicas are running for a revision of my Container App?
  - id: ContainerAppsRevisionReplicas_GetReplica
    intent: Get one replica of a Container App revision
    question: How do I inspect a single replica of a Container App revision?
  phrasing_ops: 2
  slug: azure-container-apps-containerappsrevisionreplicas-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ContainerAppsRevisions API from Azure Container Apps — 5 operation(s) for containerappsrevisions.
  name: Azure Container Apps Container Apps Revisions API
  phrasing_intents:
  - id: ContainerAppsRevisions_ListRevisions
    intent: List revisions of a Container App
    question: What revisions exist for my Container App?
  - id: ContainerAppsRevisions_GetRevision
    intent: Get one revision of a Container App
    question: How do I see the details of a single Container App revision?
  - id: ContainerAppsRevisions_ActivateRevision
    intent: Activate a Container App revision
    question: How do I make a Container App revision the active one?
  - id: ContainerAppsRevisions_DeactivateRevision
    intent: Deactivate a Container App revision
    question: How do I stop a Container App revision from receiving traffic?
  - id: ContainerAppsRevisions_RestartRevision
    intent: Restart a Container App revision
    question: How do I restart a Container App revision?
  phrasing_ops: 5
  slug: azure-container-apps-containerappsrevisions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ContainerAppsSessionPools API from Azure Container Apps — 3 operation(s) for containerappssessionpools.
  name: Azure Container Apps Container Apps Session Pools API
  phrasing_intents:
  - id: ContainerAppsSessionPools_ListBySubscription
    intent: List session pools in a subscription
    question: Which container app session pools exist in my subscription?
  - id: ContainerAppsSessionPools_ListByResourceGroup
    intent: List session pools in a resource group
    question: What session pools are in one resource group?
  - id: ContainerAppsSessionPools_Get
    intent: Get a session pool's properties
    question: What are the settings of a container app session pool?
  - id: ContainerAppsSessionPools_CreateOrUpdate
    intent: Create or replace a session pool
    question: How do I create a container app session pool?
  - id: ContainerAppsSessionPools_Update
    intent: Patch a session pool's tags or identity
    question: Can I patch a session pool's tags without replacing it?
  - id: ContainerAppsSessionPools_Delete
    intent: Delete a session pool
    question: How do I delete a container app session pool?
  phrasing_ops: 6
  slug: azure-container-apps-containerappssessionpools-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ContainerAppsSourceControls API from Azure Container Apps — 2 operation(s) for containerappssourcecontrols.
  name: Azure Container Apps Container Apps Source Controls API
  phrasing_intents:
  - id: ContainerAppsSourceControls_ListByContainerApp
    intent: List source controls of a container app
    question: Which source controls are configured on my container app?
  - id: ContainerAppsSourceControls_Get
    intent: Get a source control of a container app
    question: How do I read one source control setting on a container app?
  - id: ContainerAppsSourceControls_CreateOrUpdate
    intent: Create or update a container app source control
    question: How do I connect a container app to a GitHub repo for source control?
  - id: ContainerAppsSourceControls_Delete
    intent: Delete a container app source control
    question: Can I disconnect a container app from its source control?
  phrasing_ops: 4
  slug: azure-container-apps-containerappssourcecontrols-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DaprComponentResiliencyPolicies API from Azure Container Apps — 2 operation(s) for daprcomponentresiliencypolicies.
  name: Azure Container Apps Dapr Component Resiliency Policies API
  phrasing_intents:
  - id: DaprComponentResiliencyPolicies_List
    intent: List resiliency policies on a Dapr component
    question: Which resiliency policies are configured for a Dapr component?
  - id: DaprComponentResiliencyPolicies_Get
    intent: Get a Dapr component resiliency policy
    question: How do I read one resiliency policy on a Dapr component?
  - id: DaprComponentResiliencyPolicies_CreateOrUpdate
    intent: Create or update a Dapr component resiliency policy
    question: How do I set a circuit breaker policy on a Dapr component?
  - id: DaprComponentResiliencyPolicies_Delete
    intent: Delete a Dapr component resiliency policy
    question: How do I remove a resiliency policy from a Dapr component?
  phrasing_ops: 4
  slug: azure-container-apps-daprcomponentresiliencypolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DaprComponents API from Azure Container Apps — 6 operation(s) for daprcomponents.
  name: Azure Container Apps Dapr Components API
  phrasing_intents:
  - id: ConnectedEnvironmentsDaprComponents_List
    intent: List Dapr components in a connected environment
    question: Which Dapr components are configured in my connected environment?
  - id: ConnectedEnvironmentsDaprComponents_Get
    intent: Get a Dapr component in a connected environment
    question: What type and settings does one Dapr component in my connected environment have?
  - id: ConnectedEnvironmentsDaprComponents_CreateOrUpdate
    intent: Create or update a Dapr component in a connected environment
    question: How do I add a Dapr component to a connected environment?
  - id: ConnectedEnvironmentsDaprComponents_Delete
    intent: Delete a Dapr component from a connected environment
    question: Can I remove a Dapr component from my connected environment?
  - id: ConnectedEnvironmentsDaprComponents_ListSecrets
    intent: List secrets of a Dapr component in a connected environment
    question: How do I retrieve the secrets stored for a Dapr component in a connected environment?
  - id: DaprComponents_List
    intent: List Dapr components in a managed environment
    question: Which Dapr components are configured in my managed environment?
  - id: DaprComponents_Get
    intent: Get a Dapr component in a Container Apps environment
    question: Can I read the details of a Dapr component I set up in Container Apps?
  - id: DaprComponents_CreateOrUpdate
    intent: Create or update a Dapr component
    question: How do I register a new component for Dapr in Container Apps?
  phrasing_ops: 10
  slug: azure-container-apps-daprcomponents-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Diagnostics API from Azure Container Apps — 11 operation(s) for diagnostics.
  name: Azure Container Apps Diagnostics API
  phrasing_intents:
  - id: ContainerAppsDiagnostics_GetRevision
    intent: Get one revision of a Container App
    question: What does a specific revision of my Container App report?
  - id: ContainerAppsDiagnostics_ListRevisions
    intent: List revisions of a Container App
    question: Which revisions exist for my Container App?
  - id: ContainerAppsDiagnostics_GetRoot
    intent: Get a Container App's properties
    question: What are the properties of my Container App?
  - id: ContainerAppsDiagnostics_ListDetectors
    intent: List diagnostics detectors for a Container App
    question: What diagnostics detectors are available for my Container App?
  - id: ContainerAppsDiagnostics_GetDetector
    intent: Get diagnostics results for a Container App
    question: What did a Container App detector find?
  - id: Jobs_ProxyGet
    intent: Get a Container App Job's detector properties
    question: Can I read the properties of a Container App Job from a proxy path?
  - id: Jobs_ListDetectors
    intent: List diagnostics detectors for a Container App Job
    question: Which diagnostics are available for a Container App Job?
  - id: Jobs_GetDetector
    intent: Get diagnostics data from a Container App Job detector
    question: Can I fetch the diagnostics data one named detector collects for a Container App Job?
  phrasing_ops: 11
  slug: azure-container-apps-diagnostics-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DotNetComponents API from Azure Container Apps — 2 operation(s) for dotnetcomponents.
  name: Azure Container Apps Dot Net Components API
  phrasing_intents:
  - id: DotNetComponents_List
    intent: List .NET components in an environment
    question: Which .NET components are deployed in my managed environment?
  - id: DotNetComponents_Get
    intent: Get a .NET component
    question: What are the details of one .NET component in my environment?
  - id: DotNetComponents_CreateOrUpdate
    intent: Create or replace a .NET component
    question: How do I deploy a new .NET component into a managed environment?
  - id: DotNetComponents_Update
    intent: Patch a .NET component's properties
    question: Can I change just some properties of a .NET component without resending the rest?
  - id: DotNetComponents_Delete
    intent: Delete a .NET component
    question: Can I remove a .NET component from my managed environment?
  phrasing_ops: 5
  slug: azure-container-apps-dotnetcomponents-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The FunctionsExtension API from Azure Container Apps — 1 operation(s) for functionsextension.
  name: Azure Container Apps Functions Extension API
  phrasing_intents:
  - id: FunctionsExtension_InvokeFunctionsHost
    intent: Invoke a function app on a container app revision
    question: How do I call a function app hosted on a container app revision?
  phrasing_ops: 1
  slug: azure-container-apps-functionsextension-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The HttpRouteConfig API from Azure Container Apps — 2 operation(s) for httprouteconfig.
  name: Azure Container Apps HTTP Route Config API
  phrasing_intents:
  - id: HttpRouteConfig_List
    intent: List HTTP route configs in an environment
    question: Which HTTP route configs are defined in my managed environment?
  - id: HttpRouteConfig_Get
    intent: Get an HTTP route config
    question: How do I read one HTTP route config by name?
  - id: HttpRouteConfig_CreateOrUpdate
    intent: Create or update an HTTP route config
    question: How do I define a new HTTP route config for my environment?
  - id: HttpRouteConfig_Update
    intent: Update tags on an HTTP route config
    question: Can I change the tags on an HTTP route config?
  - id: HttpRouteConfig_Delete
    intent: Delete an HTTP route config
    question: How do I remove an HTTP route config from an environment?
  phrasing_ops: 5
  slug: azure-container-apps-httprouteconfig-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The JavaComponents API from Azure Container Apps — 2 operation(s) for javacomponents.
  name: Azure Container Apps Java Components API
  phrasing_intents:
  - id: JavaComponents_List
    intent: List Java components in a managed environment
    question: Which Java components are deployed in my managed environment?
  - id: JavaComponents_Get
    intent: Get a Java component
    question: What are the details of one Java component in my environment?
  - id: JavaComponents_CreateOrUpdate
    intent: Create or replace a Java component
    question: How do I deploy a new Java component to my managed environment?
  - id: JavaComponents_Update
    intent: Patch a Java component's properties
    question: Can I change just some properties of a Java component without redeploying?
  - id: JavaComponents_Delete
    intent: Delete a Java component
    question: Can I remove a Java component from my environment?
  phrasing_ops: 5
  slug: azure-container-apps-javacomponents-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The LogicApps API from Azure Container Apps — 4 operation(s) for logicapps.
  name: Azure Container Apps Logic Apps API
  phrasing_intents:
  - id: LogicApps_Get
    intent: Get a Container Apps logic app extension
    question: How do I read the extension resource for a logic app on a Container App?
  - id: LogicApps_CreateOrUpdate
    intent: Create or update a Container Apps logic app extension
    question: How do I attach a logic app extension to a Container App?
  - id: LogicApps_Delete
    intent: Delete a Container Apps logic app extension
    question: How do I detach a logic app extension from a Container App?
  - id: LogicApps_ListWorkflowsConnections
    intent: List connections used by a logic app
    question: Which connections does my Container Apps logic app use?
  - id: LogicApps_ListWorkflows
    intent: List workflows in a Container Apps logic app
    question: What workflows are defined inside my Container Apps logic app?
  - id: LogicApps_GetWorkflow
    intent: Get a Container Apps Logic App workflow
    question: Which trigger set up a Logic App workflow on my container app?
  phrasing_ops: 6
  slug: azure-container-apps-logicapps-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The MaintenanceConfigurations API from Azure Container Apps — 2 operation(s) for maintenanceconfigurations.
  name: Azure Container Apps Maintenance Configurations API
  phrasing_intents:
  - id: MaintenanceConfigurations_List
    intent: List maintenance configurations for a managed environment
    question: Which maintenance configurations are scheduled on my managed environment?
  - id: MaintenanceConfigurations_Get
    intent: Get a maintenance configuration
    question: What maintenance schedules does a specific maintenance configuration have?
  - id: MaintenanceConfigurations_CreateOrUpdate
    intent: Create or update a maintenance configuration
    question: How do I schedule maintenance windows for a managed environment?
  - id: MaintenanceConfigurations_Delete
    intent: Delete a maintenance configuration
    question: Can I remove a maintenance configuration from my environment?
  phrasing_ops: 4
  slug: azure-container-apps-maintenanceconfigurations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedCertificates API from Azure Container Apps — 2 operation(s) for managedcertificates.
  name: Azure Container Apps Managed Certificates API
  phrasing_intents:
  - id: ManagedCertificates_List
    intent: List managed certificates in an environment
    question: Which TLS certificates are managed in my Container Apps environment?
  - id: ManagedCertificates_Get
    intent: Get a managed certificate
    question: How do I view the details of one managed certificate?
  - id: ManagedCertificates_CreateOrUpdate
    intent: Create or update a managed certificate
    question: How do I upload a TLS certificate so it can be used by my apps?
  - id: ManagedCertificates_Update
    intent: Update tags on a managed certificate
    question: Can I change the tags on a managed certificate?
  - id: ManagedCertificates_Delete
    intent: Delete a managed certificate
    question: Can I remove a managed certificate I no longer use?
  phrasing_ops: 5
  slug: azure-container-apps-managedcertificates-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedEnvironments API from Azure Container Apps — 18 operation(s) for managedenvironments.
  name: Azure Container Apps Managed Environments API
  phrasing_intents:
  - id: ManagedEnvironments_ListBySubscription
    intent: List managed environments in a subscription
    question: Which managed environments exist across my whole subscription?
  - id: ManagedEnvironments_ListByResourceGroup
    intent: List managed environments in a resource group
    question: What managed environments are in one resource group?
  - id: ManagedEnvironments_Get
    intent: Get a managed environment's properties
    question: What are the details of a specific managed environment?
  - id: ManagedEnvironments_CreateOrUpdate
    intent: Create or update a managed environment
    question: How do I create a new managed environment for my apps?
  - id: ManagedEnvironments_Update
    intent: Update a managed environment's properties
    question: Can I patch an existing managed environment with a JSON Merge Patch?
  - id: ManagedEnvironments_Delete
    intent: Delete a managed environment
    question: Can I delete a managed environment that has no apps in it?
  - id: Certificates_List
    intent: List certificates in a managed environment
    question: Which TLS certificates are stored in a managed environment?
  - id: Certificates_Get
    intent: Get a certificate in a managed environment
    question: What are the details of one certificate in a managed environment?
  phrasing_ops: 29
  slug: azure-container-apps-managedenvironments-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedEnvironmentsStorages API from Azure Container Apps — 2 operation(s) for managedenvironmentsstorages.
  name: Azure Container Apps Managed Environments Storages API
  phrasing_intents:
  - id: ManagedEnvironmentsStorages_List
    intent: List storage accounts on an environment
    question: Which storage accounts are attached to my managed environment?
  - id: ManagedEnvironmentsStorages_Get
    intent: Get one storage account on an environment
    question: How do I look up a single storage mount on my environment?
  - id: ManagedEnvironmentsStorages_CreateOrUpdate
    intent: Create or update a storage account on an environment
    question: How do I attach a storage account to my managed environment?
  - id: ManagedEnvironmentsStorages_Delete
    intent: Delete a storage account from an environment
    question: How do I detach a storage account from my environment?
  phrasing_ops: 4
  slug: azure-container-apps-managedenvironmentsstorages-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateLinkResources API from Azure Container Apps — 4 operation(s) for privatelinkresources.
  name: Azure Container Apps Private Link Resources API
  phrasing_intents:
  - id: ContainerAppPrivateLinkResources_List
    intent: List private link resources for a container app
    question: Which private link groups does my Container App support?
  - id: ContainerAppPrivateLinkResources_Get
    intent: Get a private link resource for a container app
    question: How do I look up one private link group on a container app?
  - id: ManagedEnvironmentPrivateLinkResources_List
    intent: List private link resources on an environment
    question: Which private link resources can be granted access through my managed environment?
  - id: ManagedEnvironmentPrivateLinkResources_Get
    intent: Get a private link resource on an environment
    question: What target resource does a specific private link on my environment point to?
  phrasing_ops: 4
  slug: azure-container-apps-privatelinkresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SandboxGroups API from Azure Container Apps — 3 operation(s) for sandboxgroups.
  name: Azure Container Apps Sandbox Groups API
  slug: azure-container-apps-sandboxgroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Subscriptions API from Azure Container Apps — 1 operation(s) for subscriptions.
  name: Azure Container Apps Subscriptions API
  phrasing_intents:
  - id: GetCustomDomainVerificationId
    intent: Get a custom domain verification ID
    question: How do I get the verification ID for a custom domain on my subscription?
  phrasing_ops: 1
  slug: azure-container-apps-subscriptions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SupportedAgentModels API from Azure Container Apps — 1 operation(s) for supportedagentmodels.
  name: Azure Container Apps Supported Agent Models API
  phrasing_intents:
  - id: SupportedAgentModels_ListByLocation
    intent: List agent models supported in a region
    question: Which agent models can I use in a given Azure region?
  phrasing_ops: 1
  slug: azure-container-apps-supportedagentmodels-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Usages API from Azure Container Apps — 2 operation(s) for usages.
  name: Azure Container Apps Usages API
  phrasing_intents:
  - id: Usages_List
    intent: Get resource usage and limits for a region
    question: How many Azure Container Apps resources am I using in a region compared to my limits?
  - id: ManagedEnvironmentUsages_List
    intent: Get usage and limits for a managed environment
    question: How much of my managed environment's quota is used up?
  phrasing_ops: 2
  slug: azure-container-apps-usages-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VnetConnections API from Azure Container Apps — 2 operation(s) for vnetconnections.
  name: Azure Container Apps Vnet Connections API
  phrasing_intents:
  - id: VnetConnections_ListBySandboxGroup
    intent: List VNet connections on a sandbox group
    question: Which virtual network connections are attached to my sandbox group?
  - id: VnetConnections_Get
    intent: Get a VNet connection on a sandbox group
    question: What subnet and state does a VNet connection on my sandbox group have?
  - id: VnetConnections_CreateOrUpdate
    intent: Create or update a VNet connection on a sandbox group
    question: How do I attach a sandbox group to a virtual network?
  - id: VnetConnections_Delete
    intent: Delete a VNet connection from a sandbox group
    question: Can I detach a virtual network connection from a sandbox group?
  phrasing_ops: 4
  slug: azure-container-apps-vnetconnections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Container Apps API from Azure Container Apps — 17 operation(s) for container apps.
  name: Azure Container Apps Container Apps API
  phrasing_intents:
  - id: ContainerApps_ListBySubscription
    intent: List Container Apps in a subscription
    question: Which Container Apps exist across my whole subscription?
  - id: ContainerApps_ListByResourceGroup
    intent: List Container Apps in a resource group
    question: What Container Apps live in one resource group?
  - id: ContainerApps_Get
    intent: Get a Container App's properties
    question: How do I read the configuration of one Container App?
  - id: ContainerApps_CreateOrUpdate
    intent: Create or update a Container App
    question: How do I create a new container app?
  - id: ContainerApps_Update
    intent: Patch a Container App's properties
    question: Can I patch a container app's settings without replacing it?
  - id: ContainerApps_Delete
    intent: Delete a Container App
    question: How do I delete a container app?
  - id: ContainerAppsDiagnostics_GetRevision
    intent: Get a Container App revision
    question: How do I inspect one revision of a container app?
  - id: ContainerAppsDiagnostics_ListRevisions
    intent: List a Container App's revisions
    question: Which revisions exist for my container app?
  phrasing_ops: 22
  slug: azure-container-apps-container-apps-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Operations API from Azure Container Apps — 1 operation(s) for operations.
  name: Azure Container Apps Operations API
  phrasing_intents:
  - id: Operations_List
    intent: List managed identity operations
    question: Which operations does the Container Apps resource provider support?
  phrasing_ops: 1
  slug: azure-container-apps-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Private Endpoint Connections API from Azure Container Apps — 4 operation(s) for private endpoint connections.
  name: Azure Container Apps Private Endpoint Connections API
  phrasing_intents:
  - id: ContainerAppPrivateEndpointConnections_List
    intent: List private endpoint connections on a Container App
    question: Which private endpoint connections are attached to my Container App?
  - id: ContainerAppPrivateEndpointConnections_Get
    intent: Get a private endpoint connection on a Container App
    question: What state is a particular private endpoint connection on my Container App in?
  - id: ContainerAppPrivateEndpointConnections_CreateOrUpdate
    intent: Grant or update a private connection to a Container App
    question: How do I accept a private endpoint connection to my Container App?
  - id: ContainerAppPrivateEndpointConnections_Delete
    intent: Delete a private endpoint connection on a Container App
    question: Can I remove a private endpoint connection from my Container App?
  - id: ManagedEnvironmentPrivateEndpointConnections_List
    intent: List private endpoint connections on a managed environment
    question: Which private endpoint connections are attached to my managed environment?
  - id: ManagedEnvironmentPrivateEndpointConnections_Get
    intent: Get a private endpoint connection on a managed environment
    question: What state is a particular private endpoint connection on my managed environment in?
  - id: ManagedEnvironmentPrivateEndpointConnections_CreateOrUpdate
    intent: Grant a private connection to a managed environment
    question: How do I allow a private connection to a managed environment?
  - id: ManagedEnvironmentPrivateEndpointConnections_Delete
    intent: Remove a private connection from a managed environment
    question: How do I revoke a private endpoint connection from a managed environment?
  phrasing_ops: 8
  slug: azure-container-apps-private-endpoint-connections-api
arazzos:
- description: Find the most recent revision of an app, inspect it, and activate it if it is inactive.
  name: Azure Container Apps Activate Latest Revision
  slug: azure-container-apps-activate-latest-revision-workflow
- description: Read an app, then enumerate its secrets and authentication configurations for a security review.
  name: Azure Container Apps Audit App Security
  slug: azure-container-apps-audit-app-security-workflow
- description: Delete a container app and confirm it no longer appears in the resource group listing.
  name: Azure Container Apps Decommission App
  slug: azure-container-apps-decommission-app-workflow
- description: Create a managed environment, wait for it, then create a container app inside it and wait for that too.
  name: Azure Container Apps Deploy App Into New Environment
  slug: azure-container-apps-deploy-app-into-new-environment-workflow
- description: Enable the Dapr sidecar on a container app, wait for the new revision to provision, then list revisions.
  name: Azure Container Apps Enable Dapr Sidecar
  slug: azure-container-apps-enable-dapr-sidecar-workflow
- description: Create a manually triggered job, wait until it is provisioned, then start an execution.
  name: Azure Container Apps Provision and Run Job
  slug: azure-container-apps-provision-and-run-job-workflow
- description: Verify the target environment is ready, create a container app, and poll until it is provisioned.
  name: Azure Container Apps Provision Container App
  slug: azure-container-apps-provision-container-app-workflow
- description: Create a managed environment and poll its provisioning state until it reaches Succeeded.
  name: Azure Container Apps Provision Managed Environment
  slug: azure-container-apps-provision-managed-environment-workflow
- description: Restart the active revision of an app and poll its revision replicas until it is running again.
  name: Azure Container Apps Restart Active Revision
  slug: azure-container-apps-restart-active-revision-workflow
- description: Write a new secret value to an app, wait for provisioning, then list secrets to confirm it is present.
  name: Azure Container Apps Rotate and Verify Secrets
  slug: azure-container-apps-rotate-and-verify-secrets-workflow
- description: Confirm a job is provisioned and manually triggerable, then start an execution.
  name: Azure Container Apps Run Existing Job
  slug: azure-container-apps-run-existing-job-workflow
- description: List an app's revisions, shift ingress traffic to a chosen revision, then wait for the change to apply.
  name: Azure Container Apps Shift Revision Traffic
  slug: azure-container-apps-shift-revision-traffic-workflow
- description: Roll out a new image to a container app, wait for provisioning, then list the resulting revisions.
  name: Azure Container Apps Update App and List Revisions
  slug: azure-container-apps-update-app-and-list-revisions-workflow
artifact_total: 135
collections:
- collection_type: postman
  name: Azure Container Apps Authentication API
  slug: postman-azure-container-apps-authentication-api
- collection_type: postman
  name: Azure Authentication Container Apps API
  slug: postman-azure-container-apps-container-apps-api
- collection_type: postman
  name: Azure Container Apps Authentication Jobs API
  slug: postman-azure-container-apps-jobs-api
- collection_type: postman
  name: Azure Container Apps Authentication Managed Environments API
  slug: postman-azure-container-apps-managed-environments-api
- collection_type: postman
  name: Azure Container Apps Authentication Revisions API
  slug: postman-azure-container-apps-revisions-api
- collection_type: open
  name: Azure Container Apps Authentication API
  slug: open-azure-container-apps-authentication-api
- collection_type: open
  name: Azure Authentication Container Apps API
  slug: open-azure-container-apps-container-apps-api
- collection_type: open
  name: Azure Container Apps Authentication Jobs API
  slug: open-azure-container-apps-jobs-api
- collection_type: open
  name: Azure Container Apps Authentication Managed Environments API
  slug: open-azure-container-apps-managed-environments-api
- collection_type: open
  name: Azure Container Apps Authentication Revisions API
  slug: open-azure-container-apps-revisions-api
- collection_type: open
  name: Azure Container Apps API
  slug: open-azure-container-apps
common:
- group: company
  title: ''
  type: Website
  url: https://azure.microsoft.com/en-us/products/container-apps
- group: design
  href: https://artifacts.apis.io/azure-container-apps/rules/azure-container-apps-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/azure-container-apps-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/rules/azure-container-apps-rules.yml
  title: ''
  type: Spectral
  url: rules/azure-container-apps-rules.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/rules/azure-container-apps-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/azure-container-apps-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/json-ld/azure-container-apps-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/azure-container-apps-context.jsonld
- group: design
  href: https://artifacts.apis.io/azure-container-apps/vocabulary/azure-container-apps-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/azure-container-apps-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/azure-container-apps/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/data-model/azure-container-apps-data-model.yml
  title: ''
  type: DataModel
  url: data-model/azure-container-apps-data-model.yml
- group: build
  href: https://artifacts.apis.io/azure-container-apps/cli/azure-container-apps-cli.yml
  title: ''
  type: CLI
  url: cli/azure-container-apps-cli.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/conventions/azure-container-apps-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/azure-container-apps-conventions.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/conventions/azure-container-apps-conventions.yml
  title: ''
  type: Conventions
  url: conventions/azure-container-apps-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://servicetrust.microsoft.com/
- group: auth
  href: https://artifacts.apis.io/azure-container-apps/security/azure-container-apps-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/azure-container-apps-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/azure-container-apps/security/azure-container-apps-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/azure-container-apps-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/lifecycle/azure-container-apps-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/azure-container-apps-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/errors/azure-container-apps-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/azure-container-apps-problem-types.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/conformance/azure-container-apps-conformance.yml
  title: ''
  type: Conformance
  url: conformance/azure-container-apps-conformance.yml
- group: agent
  href: https://artifacts.apis.io/azure-container-apps/mcp/azure-container-apps-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/azure-container-apps-mcp.yml
- group: other
  href: https://artifacts.apis.io/azure-container-apps/hosts/azure-container-apps-hosts.yml
  title: ''
  type: Hosts
  url: hosts/azure-container-apps-hosts.yml
- group: other
  href: https://artifacts.apis.io/azure-container-apps/vendors/azure-container-apps-vendors.yml
  title: ''
  type: Vendors
  url: vendors/azure-container-apps-vendors.yml
- group: build
  href: https://artifacts.apis.io/azure-container-apps/packages/azure-container-apps-packages.yml
  title: ''
  type: SDKs
  url: packages/azure-container-apps-packages.yml
- group: build
  href: https://artifacts.apis.io/azure-container-apps/packages/azure-container-apps-packages.yml
  title: ''
  type: Packages
  url: packages/azure-container-apps-packages.yml
- group: commercial
  href: https://artifacts.apis.io/azure-container-apps/plans/azure-container-apps-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/azure-container-apps-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/azure-container-apps/rate-limits/azure-container-apps-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/azure-container-apps-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/azure-container-apps/finops/azure-container-apps-finops.yml
  title: ''
  type: FinOps
  url: finops/azure-container-apps-finops.yml
- group: other
  href: https://artifacts.apis.io/azure-container-apps/capabilities/azure-container-apps-capability-edges.yml
  title: Azure Container Apps Business Capability Map
  type: CapabilityMap
  url: capabilities/azure-container-apps-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/microsoft/azure-container-apps/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/microsoft/azure-container-apps/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/microsoft/azure-container-apps/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/microsoft/azure-container-apps/blob/main/CODE_OF_CONDUCT.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/microsoft/azure-container-apps/blob/main/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/azure-container-apps/overview
- group: agent
  href: https://artifacts.apis.io/azure-container-apps/agentic-access/azure-container-apps-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/azure-container-apps-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/azure-container-apps/security/azure-container-apps-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/azure-container-apps-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/azure-container-apps/authentication/azure-container-apps-authentication.yml
  title: ''
  type: Authentication
  url: authentication/azure-container-apps-authentication.yml
- group: auth
  href: https://artifacts.apis.io/azure-container-apps/scopes/azure-container-apps-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/azure-container-apps-scopes.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/arazzo/azure-container-apps-activate-latest-revision-workflow.yml
  title: Azure Container Apps Activate Latest Revision
  type: Arazzo
  url: arazzo/azure-container-apps-activate-latest-revision-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/arazzo/azure-container-apps-audit-app-security-workflow.yml
  title: Azure Container Apps Audit App Security
  type: Arazzo
  url: arazzo/azure-container-apps-audit-app-security-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/arazzo/azure-container-apps-decommission-app-workflow.yml
  title: Azure Container Apps Decommission App
  type: Arazzo
  url: arazzo/azure-container-apps-decommission-app-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/arazzo/azure-container-apps-deploy-app-into-new-environment-workflow.yml
  title: Azure Container Apps Deploy App Into New Environment
  type: Arazzo
  url: arazzo/azure-container-apps-deploy-app-into-new-environment-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/arazzo/azure-container-apps-enable-dapr-sidecar-workflow.yml
  title: Azure Container Apps Enable Dapr Sidecar
  type: Arazzo
  url: arazzo/azure-container-apps-enable-dapr-sidecar-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/arazzo/azure-container-apps-provision-and-run-job-workflow.yml
  title: Azure Container Apps Provision and Run Job
  type: Arazzo
  url: arazzo/azure-container-apps-provision-and-run-job-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/arazzo/azure-container-apps-provision-container-app-workflow.yml
  title: Azure Container Apps Provision Container App
  type: Arazzo
  url: arazzo/azure-container-apps-provision-container-app-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/arazzo/azure-container-apps-provision-managed-environment-workflow.yml
  title: Azure Container Apps Provision Managed Environment
  type: Arazzo
  url: arazzo/azure-container-apps-provision-managed-environment-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/arazzo/azure-container-apps-restart-active-revision-workflow.yml
  title: Azure Container Apps Restart Active Revision
  type: Arazzo
  url: arazzo/azure-container-apps-restart-active-revision-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/arazzo/azure-container-apps-rotate-and-verify-secrets-workflow.yml
  title: Azure Container Apps Rotate and Verify Secrets
  type: Arazzo
  url: arazzo/azure-container-apps-rotate-and-verify-secrets-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/arazzo/azure-container-apps-run-existing-job-workflow.yml
  title: Azure Container Apps Run Existing Job
  type: Arazzo
  url: arazzo/azure-container-apps-run-existing-job-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/arazzo/azure-container-apps-shift-revision-traffic-workflow.yml
  title: Azure Container Apps Shift Revision Traffic
  type: Arazzo
  url: arazzo/azure-container-apps-shift-revision-traffic-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/arazzo/azure-container-apps-update-app-and-list-revisions-workflow.yml
  title: Azure Container Apps Update App and List Revisions
  type: Arazzo
  url: arazzo/azure-container-apps-update-app-and-list-revisions-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/container-apps/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/container-apps/get-started
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/microsoft/azure-container-apps
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Azure
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/container-apps/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.azure.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://azure.microsoft.com/en-us/support/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: start
  title: ''
  type: Signup
  url: https://azure.microsoft.com/en-us/free/
- group: operate
  title: ''
  type: Support
  url: https://azure.microsoft.com/en-us/support/
- group: operate
  title: ''
  type: FAQ
  url: https://learn.microsoft.com/en-us/azure/container-apps/faq
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/azure-container-apps/refs/heads/main/rules/azure-container-apps-spectral-rules.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/azure-container-apps/refs/heads/main/vocabulary/azure-container-apps-vocabulary.yaml
- group: design
  title: ''
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/azure-container-apps/refs/heads/main/json-ld/azure-container-apps-context.jsonld
- group: agent
  title: ''
  type: LlmsText
  url: https://portal.azure.com/llms.txt
- group: other
  href: https://artifacts.apis.io/azure-container-apps/compliance/azure-container-apps-compliance.yml
  title: ''
  type: Attestations
  url: compliance/azure-container-apps-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/azure-container-apps/data-license/azure-container-apps-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/azure-container-apps-data-license.yml
created: '2026-03-26'
description: Azure Container Apps is a serverless container service for running microservices and containerized applications with built-in autoscaling, traffic splitting, and Dapr integration. It enables developers to deploy containers without managing complex infrastructure while supporting event-driven architectures and microservices patterns.
examples:
- key_count: 4
  name: Azure Container Apps Auth Config Example
  slug: azure-container-apps-auth-config-example
- key_count: 6
  name: Azure Container Apps Configuration Example
  slug: azure-container-apps-configuration-example
- key_count: 7
  name: Azure Container Apps Container App Example
  slug: azure-container-apps-container-app-example
- key_count: 2
  name: Azure Container Apps Container App Secret Example
  slug: azure-container-apps-container-app-secret-example
- key_count: 8
  name: Azure Container Apps Container Example
  slug: azure-container-apps-container-example
- key_count: 6
  name: Azure Container Apps Job Example
  slug: azure-container-apps-job-example
- key_count: 4
  name: Azure Container Apps Job Execution Example
  slug: azure-container-apps-job-execution-example
- key_count: 2
  name: Azure Container Apps Job Execution Template Example
  slug: azure-container-apps-job-execution-template-example
- key_count: 6
  name: Azure Container Apps Managed Environment Example
  slug: azure-container-apps-managed-environment-example
- key_count: 4
  name: Azure Container Apps Revision Example
  slug: azure-container-apps-revision-example
- key_count: 4
  name: Azure Container Apps Secret Example
  slug: azure-container-apps-secret-example
- key_count: 7
  name: Azure Container Apps Template Example
  slug: azure-container-apps-template-example
features:
- description: Run containers without managing servers or Kubernetes cluster infrastructure.
  name: Serverless Containers
- description: Automatically scale based on HTTP traffic, event messages, or custom KEDA scalers.
  name: Built-in Autoscaling
- description: Gradually shift traffic between container revisions for canary deployments and A/B testing.
  name: Traffic Splitting
- description: Built-in support for the Dapr distributed application runtime for service discovery and state management.
  name: Dapr Integration
- description: Shared networking and logging infrastructure for groups of container apps.
  name: Managed Environments
- description: Secure, ephemeral code-interpreter and custom container sessions with data-plane REST APIs.
  name: Dynamic Sessions
- description: Schedule and run containerized batch jobs on demand or on a schedule.
  name: Jobs Support
- description: Deploy AI/ML workloads on GPU-enabled container instances.
  name: GPU Support
finops:
- has_sources: true
  method: derived
  name: Azure Container Apps Finops
  primary_unit: ''
  service_category: ''
  slug: azure-container-apps-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/azure-container-apps.png
integrations:
- description: Share underlying Kubernetes infrastructure while abstracting cluster management complexity.
  name: Azure Kubernetes Service
- description: Pull container images directly from private ACR registries with managed identity.
  name: Azure Container Registry
- description: Trigger container app scaling based on Service Bus queue depth.
  name: Azure Service Bus
- description: Process streaming data from Event Hubs with auto-scaling.
  name: Azure Event Hubs
- description: Deploy container apps directly from GitHub Actions CI/CD workflows.
  name: GitHub Actions
- description: Built-in Dapr runtime support for distributed systems patterns.
  name: Dapr
- description: Native integration with Azure Monitor and Log Analytics for observability.
  name: Azure Monitor
json_schemas:
- name: AuthConfig
  property_count: 4
  slug: azure-container-apps-auth-config
- name: Configuration
  property_count: 6
  slug: azure-container-apps-configuration
- name: ContainerApp
  property_count: 7
  slug: azure-container-apps-container-app
- name: ContainerAppSecret
  property_count: 2
  slug: azure-container-apps-container-app-secret
- name: Container
  property_count: 8
  slug: azure-container-apps-container
- name: JobExecution
  property_count: 4
  slug: azure-container-apps-job-execution
- name: JobExecutionTemplate
  property_count: 2
  slug: azure-container-apps-job-execution-template
- name: Job
  property_count: 6
  slug: azure-container-apps-job
- name: ManagedEnvironment
  property_count: 6
  slug: azure-container-apps-managed-environment
- name: Revision
  property_count: 4
  slug: azure-container-apps-revision
- name: Secret
  property_count: 4
  slug: azure-container-apps-secret
- name: Template
  property_count: 7
  slug: azure-container-apps-template
json_structures:
- name: Azure Container Apps Auth Config Structure
  property_count: 4
  slug: azure-container-apps-auth-config-structure
- name: Azure Container Apps Configuration Structure
  property_count: 6
  slug: azure-container-apps-configuration-structure
- name: Azure Container Apps Container App Secret Structure
  property_count: 2
  slug: azure-container-apps-container-app-secret-structure
- name: Azure Container Apps Container App Structure
  property_count: 7
  slug: azure-container-apps-container-app-structure
- name: Azure Container Apps Container Structure
  property_count: 8
  slug: azure-container-apps-container-structure
- name: Azure Container Apps Job Execution Structure
  property_count: 4
  slug: azure-container-apps-job-execution-structure
- name: Azure Container Apps Job Execution Template Structure
  property_count: 2
  slug: azure-container-apps-job-execution-template-structure
- name: Azure Container Apps Job Structure
  property_count: 6
  slug: azure-container-apps-job-structure
- name: Azure Container Apps Managed Environment Structure
  property_count: 6
  slug: azure-container-apps-managed-environment-structure
- name: Azure Container Apps Revision Structure
  property_count: 4
  slug: azure-container-apps-revision-structure
- name: Azure Container Apps Secret Structure
  property_count: 4
  slug: azure-container-apps-secret-structure
- name: Azure Container Apps Template Structure
  property_count: 7
  slug: azure-container-apps-template-structure
jsonld:
- class_count: 13
  name: Azure Container Apps Context
  property_count: 28
  slug: azure-container-apps-context
layout: provider
mcp_servers:
- description: Microsoft ships the Azure MCP Server (@azure/mcp), a local stdio server whose README lists an "Azure Container Apps - Container hosting" area with prompts such as "List the container apps in my subscr
  name: Azure Container Apps MCP
  slug: azure-container-apps-mcp
modified: '2026-05-19'
name: Azure Container Apps
nav: Providers
network: true
overview: 'Azure Container Apps publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 37 APIs, including Jobs API, Agents API, Agents Connectors API, and 34 more. Tagged areas include Microsoft Azure, Containers, Dapr, Kubernetes, and Microservices.


  The Azure Container Apps catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Azure Container Apps'' developer surface includes CLI, authentication, developer portal, documentation, getting-started guide, pricing, signup flow, and 60 more developer resources.'
plans:
- name: Azure Container Apps Plans Pricing
  plan_count: 0
  slug: azure-container-apps-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 6
  name: Azure Container Apps Rate Limits
  slug: azure-container-apps-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Azure Container Apps — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: azure-container-apps-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Azure Container Apps API Rules
  rule_count: 60
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 14
  slug: azure-container-apps-rules
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Azure Container Apps API Rules
  rule_count: 23
  severity_counts:
    error: 7
    hint: 0
    info: 3
    warn: 13
  slug: azure-container-apps-spectral-rules
scopes:
- name: Azure Container Apps Scopes
  scope_count: 1
  slug: azure-container-apps-scopes
  summary_line: 1 scope · implicit
score:
  band: strong
  composite: 66.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: base
      contribution: 1.6
      facet: open_source
      score: 75.0
      weight: 0.1
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 59.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.04
  coverage:
    artifact_dirs: 45
    catalog_earned: 73.0
    catalog_earned_first_party: 12.0
    catalog_gap: 42.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 61.0
    developer_ergonomics: 72.7
    discoverability: 63.3
    operational_transparency: 71.4
  open_source:
    applies: true
    score: 75.0
  previous_composite: 66.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 37
    mcp: first-party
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
    score: 22.2
screenshot: https://apis.io/screenshots/azure-container-apps/azure-container-apps-2026-06-20T172841.png
security:
- kind: authentication
  name: Azure Container Apps Authentication
  slug: azure-container-apps-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Azure Container Apps Domain Security
  slug: azure-container-apps-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Azure Container Apps Vulnerability Disclosure
  slug: azure-container-apps-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Azure Container Apps Trust Center
  slug: azure-container-apps-trust-center
  summary_line: SOC 1, SOC 2, ISO 27001, FedRAMP, HIPAA
skill_count: 3
skills:
- name: azure-container-apps-deploy-container-app
  slug: azure-container-apps-deploy-container-app
  url: https://artifacts.apis.io/azure-container-apps/skills/azure-container-apps-deploy-container-app.md
- name: azure-container-apps-manage-revisions
  slug: azure-container-apps-manage-revisions
  url: https://artifacts.apis.io/azure-container-apps/skills/azure-container-apps-manage-revisions.md
- name: azure-container-apps-run-job
  slug: azure-container-apps-run-job
  url: https://artifacts.apis.io/azure-container-apps/skills/azure-container-apps-run-job.md
slug: azure-container-apps
tags:
- Microsoft Azure
- Containers
- Dapr
- Kubernetes
- Microservices
- Serverless
use_cases:
- description: Deploy and scale individual microservices independently with built-in service discovery.
  name: Microservices Architecture
- description: Host REST APIs with automatic HTTPS, custom domains, and traffic management.
  name: API Backend Deployment
- description: Process messages from Service Bus, Event Hubs, and storage queues with KEDA-based scaling.
  name: Event-Driven Processing
- description: Run AI inference workloads on GPU-enabled container instances with dynamic sessions.
  name: AI and ML Workloads
- description: Run scheduled and on-demand batch jobs without maintaining dedicated infrastructure.
  name: Background Jobs
- description: Build microservices with Dapr for pub/sub messaging, service invocation, and state management.
  name: Dapr Microservices
website: https://azure.microsoft.com/en-us/products/container-apps
---
