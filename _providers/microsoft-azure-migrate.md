---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - plans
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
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
  score: 24.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 145
  human_in_the_loop: 1
  name: Azure Migrate Agentic Access
  operation_count: 355
  slug: microsoft-azure-migrate-agentic-access
  summary_line: 355 operations · 145 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: Manage discovery sites and inventory of on-premises servers, databases, and applications. Provides agentless and agent-based discovery for VMware, Hyper-V, and physical servers as a basis for assessme
  name: Azure Migrate Discovery API
  slug: azure-migrate-discovery-api
- description: Replicate, test migrate, and migrate on-premises servers including VMware, Hyper-V, and physical machines to Azure. Manages replication jobs, fabrics, and protected items used for server migration.
  name: Azure Migrate Server Migration API
  slug: azure-migrate-server-migration-api
- description: Streamline the migration of on-premises databases to Azure data platforms with minimal downtime. Supports SQL Server, MySQL, PostgreSQL, MongoDB, and Oracle source databases moving to Azure SQL, Azure
  name: Azure Database Migration Service API
  slug: azure-database-migration-service-api
- description: Discover and assess on-premises ASP.NET and Java web apps running on IIS and Tomcat for migration to Azure App Service. Returns readiness findings, configuration issues, and recommended Azure App Serv
  name: Azure Migrate Web Apps Assessment API
  slug: azure-migrate-web-apps-assessment-api
- description: Order and manage Azure Data Box devices for offline data transfer of large datasets to Azure when network bandwidth is limited or unavailable. Supports Data Box, Data Box Disk, and Data Box Heavy offe
  name: Azure Migrate Data Box API
  slug: azure-migrate-data-box-api
- description: Replicate workloads running on physical and virtual machines from a primary site to a secondary location for disaster recovery and migration. Manages recovery vaults, replication policies, protected i
  name: Azure Site Recovery API
  slug: azure-site-recovery-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AKSAssessmentOperations API from Azure Migrate — 3 operation(s) for aksassessmentoperations.
  name: Azure Migrate AKS Assessment Operations API
  phrasing_intents:
  - id: AksAssessmentOperations_ListByAssessmentProject
    intent: List AKS assessments in a project
    question: Which AKS assessments are in my Azure Migrate assessment project?
  - id: AksAssessmentOperations_Get
    intent: Get an AKS assessment
    question: What is the status of one AKS assessment in my project?
  - id: AksAssessmentOperations_Create
    intent: Create an AKS assessment
    question: How do I start an AKS assessment in an assessment project?
  - id: AksAssessmentOperations_Delete
    intent: Delete an AKS assessment
    question: Can I delete an AKS assessment from my project?
  - id: AksAssessmentOperations_DownloadUrl
    intent: Get a download link for an AKS assessment report
    question: Where do I download the results of an AKS assessment?
  phrasing_ops: 5
  slug: microsoft-azure-migrate-aksassessmentoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AKSClusterOperations API from Azure Migrate — 2 operation(s) for aksclusteroperations.
  name: Azure Migrate AKS Cluster Operations API
  phrasing_intents:
  - id: AksClusterOperations_ListByAksAssessment
    intent: List clusters in an AKS assessment
    question: Which AKS clusters were assessed in my AKS assessment?
  - id: AksClusterOperations_Get
    intent: Get one AKS cluster from an assessment
    question: What details does Azure Migrate have about one AKS cluster in an assessment?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-aksclusteroperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AKSCostDetailOperations API from Azure Migrate — 1 operation(s) for akscostdetailoperations.
  name: Azure Migrate AKS Cost Detail Operations API
  phrasing_intents:
  - id: AksCostDetailOperations_ListByAksAssessment
    intent: List cost details of an AKS assessment
    question: What does my AKS assessment cost per resource?
  phrasing_ops: 1
  slug: microsoft-azure-migrate-akscostdetailoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AKSOptionsOperations API from Azure Migrate — 2 operation(s) for aksoptionsoperations.
  name: Azure Migrate AKS Options Operations API
  phrasing_intents:
  - id: AksOptionsOperations_ListByAssessmentProject
    intent: List AKS assessment options for a project
    question: Which AKS options are configured for my Azure Migrate assessment project?
  - id: AksOptionsOperations_Get
    intent: Get an AKS assessment option
    question: What does one AKS assessment option in my project contain?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-aksoptionsoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AKSSummaryOperations API from Azure Migrate — 2 operation(s) for akssummaryoperations.
  name: Azure Migrate AKS Summary Operations API
  phrasing_intents:
  - id: AksSummaryOperations_ListByAksAssessment
    intent: List summaries of an AKS assessment
    question: What summaries exist for an AKS assessment?
  - id: AksSummaryOperations_Get
    intent: Get one summary of an AKS assessment
    question: How do I read a single summary of an AKS assessment?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-akssummaryoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AssessedMachinesOperations API from Azure Migrate — 2 operation(s) for assessedmachinesoperations.
  name: Azure Migrate Assessed Machines Operations API
  phrasing_intents:
  - id: AssessedMachinesOperations_ListByAssessment
    intent: List machines assessed in a migration assessment
    question: Which machines were assessed in my Azure Migrate assessment?
  - id: AssessedMachinesOperations_Get
    intent: Get one assessed machine
    question: What did Azure Migrate assess for a specific machine?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-assessedmachinesoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AssessedSqlDatabaseV2Operations API from Azure Migrate — 2 operation(s) for assessedsqldatabasev2operations.
  name: Azure Migrate Assessed Sql Database V2Operations API
  phrasing_intents:
  - id: AssessedSqlDatabaseV2Operations_ListBySqlAssessmentV2
    intent: List databases assessed in a SQL assessment
    question: Which databases did my SQL assessment evaluate?
  - id: AssessedSqlDatabaseV2Operations_Get
    intent: Get one assessed SQL database
    question: What does Azure Migrate report about a specific assessed database?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-assessedsqldatabasev2operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AssessedSqlInstanceV2Operations API from Azure Migrate — 2 operation(s) for assessedsqlinstancev2operations.
  name: Azure Migrate Assessed Sql Instance V2Operations API
  phrasing_intents:
  - id: AssessedSqlInstanceV2Operations_ListBySqlAssessmentV2
    intent: List assessed SQL instances in a SQL assessment
    question: Which SQL instances were assessed in my Azure Migrate SQL assessment?
  - id: AssessedSqlInstanceV2Operations_Get
    intent: Get one assessed SQL instance
    question: What are the assessment results for a specific SQL instance?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-assessedsqlinstancev2operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AssessedSqlMachinesOperations API from Azure Migrate — 2 operation(s) for assessedsqlmachinesoperations.
  name: Azure Migrate Assessed Sql Machines Operations API
  phrasing_intents:
  - id: AssessedSqlMachinesOperations_ListBySqlAssessmentV2
    intent: List SQL machines assessed in a SQL assessment
    question: Which SQL servers were assessed in my Azure Migrate SQL assessment?
  - id: AssessedSqlMachinesOperations_Get
    intent: Get an assessed SQL machine
    question: What did the assessment find for one specific SQL server?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-assessedsqlmachinesoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AssessedSqlRecommendedEntityOperations API from Azure Migrate — 2 operation(s) for assessedsqlrecommendedentityoperations.
  name: Azure Migrate Assessed Sql Recommended Entity Operations API
  phrasing_intents:
  - id: AssessedSqlRecommendedEntityOperations_ListBySqlAssessmentV2
    intent: List SQL assessment recommendations
    question: Which SQL servers were recommended for migration in my assessment?
  - id: AssessedSqlRecommendedEntityOperations_Get
    intent: Get one SQL assessment recommendation
    question: What does one SQL assessment recommendation say about a server?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-assessedsqlrecommendedentityoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AssessedWebApplicationOperations API from Azure Migrate — 2 operation(s) for assessedwebapplicationoperations.
  name: Azure Migrate Assessed Web Application Operations API
  phrasing_intents:
  - id: AssessedWebApplicationOperations_ListByAksAssessment
    intent: List web apps assessed in an AKS assessment
    question: Which web applications were assessed in my AKS migration assessment?
  - id: AssessedWebApplicationOperations_Get
    intent: Get one assessed web app
    question: What did the AKS assessment find for a specific web application?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-assessedwebapplicationoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AssessedWebAppV2Operations API from Azure Migrate — 2 operation(s) for assessedwebappv2operations.
  name: Azure Migrate Assessed Web App V2Operations API
  phrasing_intents:
  - id: AssessedWebAppV2Operations_ListByWebAppAssessmentV2
    intent: List assessed web apps in a web app assessment
    question: Which web apps were included in a given web app assessment in Azure Migrate?
  - id: AssessedWebAppV2Operations_Get
    intent: Get one assessed web app's details
    question: What did the assessment conclude for one specific web app?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-assessedwebappv2operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AssessmentOptionsOperations API from Azure Migrate — 2 operation(s) for assessmentoptionsoperations.
  name: Azure Migrate Assessment Options Operations API
  phrasing_intents:
  - id: AssessmentOptionsOperations_ListByAssessmentProject
    intent: List assessment options in a project
    question: What assessment options are configured in my Azure Migrate assessment project?
  - id: AssessmentOptionsOperations_Get
    intent: Get an assessment option
    question: How do I read one assessment option from a project?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-assessmentoptionsoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AssessmentProjectsOperations API from Azure Migrate — 3 operation(s) for assessmentprojectsoperations.
  name: Azure Migrate Assessment Projects Operations API
  phrasing_intents:
  - id: AssessmentProjectsOperations_ListBySubscription
    intent: List Azure Migrate assessment projects in a subscription
    question: Which Azure Migrate assessment projects exist across my subscription?
  - id: AssessmentProjectsOperations_ListByResourceGroup
    intent: List Azure Migrate assessment projects in a resource group
    question: What assessment projects live in one resource group?
  - id: AssessmentProjectsOperations_Get
    intent: Get an Azure Migrate assessment project
    question: How do I view the details of one assessment project?
  - id: AssessmentProjectsOperations_Create
    intent: Create an Azure Migrate assessment project
    question: How do I start a new Azure Migrate assessment project?
  - id: AssessmentProjectsOperations_Update
    intent: Update an Azure Migrate assessment project
    question: Can I change the tags on an existing assessment project?
  - id: AssessmentProjectsOperations_Delete
    intent: Delete an Azure Migrate assessment project
    question: How do I delete an Azure Migrate assessment project?
  phrasing_ops: 6
  slug: microsoft-azure-migrate-assessmentprojectsoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AssessmentProjectSummaryOperations API from Azure Migrate — 2 operation(s) for assessmentprojectsummaryoperations.
  name: Azure Migrate Assessment Project Summary Operations API
  phrasing_intents:
  - id: AssessmentProjectSummaryOperations_ListByAssessmentProject
    intent: List an assessment project's summary
    question: What summary data is available for an Azure Migrate assessment project?
  - id: AssessmentProjectSummaryOperations_Get
    intent: Get an assessment project summary
    question: How do I read one summary record of an assessment project?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-assessmentprojectsummaryoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AssessmentsOperations API from Azure Migrate — 3 operation(s) for assessmentsoperations.
  name: Azure Migrate Assessments Operations API
  phrasing_intents:
  - id: AssessmentsOperations_ListByGroup
    intent: List assessments in an assessment group
    question: Which assessments are in a particular assessment group?
  - id: AssessmentsOperations_Get
    intent: Get an assessment
    question: What are the details of one assessment?
  - id: AssessmentsOperations_Create
    intent: Create an assessment
    question: How do I create a new assessment in an assessment group?
  - id: AssessmentsOperations_Delete
    intent: Delete an assessment
    question: Can I delete an assessment?
  - id: AssessmentsOperations_DownloadUrl
    intent: Get a download URL for an assessment report
    question: Where do I download the assessment report?
  phrasing_ops: 5
  slug: microsoft-azure-migrate-assessmentsoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AvsAssessedMachinesOperations API from Azure Migrate — 2 operation(s) for avsassessedmachinesoperations.
  name: Azure Migrate Avs Assessed Machines Operations API
  phrasing_intents:
  - id: AvsAssessedMachinesOperations_ListByAvsAssessment
    intent: List machines assessed in an AVS assessment
    question: Which Hyper-V VMs on Azure VMware Solution were assessed in my AVS assessment?
  - id: AvsAssessedMachinesOperations_Get
    intent: Get one machine assessed in an AVS assessment
    question: What were the discovery results for one specific VM assessed in my AVS assessment?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-avsassessedmachinesoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AvsAssessmentOptionsOperations API from Azure Migrate — 2 operation(s) for avsassessmentoptionsoperations.
  name: Azure Migrate Avs Assessment Options Operations API
  phrasing_intents:
  - id: AvsAssessmentOptionsOperations_ListByAssessmentProject
    intent: List VMware assessment options for a project
    question: What VMware assessment options are configured for my Azure Migrate assessment project?
  - id: AvsAssessmentOptionsOperations_Get
    intent: Get VMware assessment options for a project
    question: How do I read the default AVS assessment options of a project?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-avsassessmentoptionsoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AvsAssessmentsOperations API from Azure Migrate — 3 operation(s) for avsassessmentsoperations.
  name: Azure Migrate Avs Assessments Operations API
  phrasing_intents:
  - id: AvsAssessmentsOperations_ListByGroup
    intent: List AVS assessments in a group
    question: Which Azure VMware Solution assessments exist in my assessment group?
  - id: AvsAssessmentsOperations_Get
    intent: Get an AVS assessment
    question: What are the details of one AVS assessment?
  - id: AvsAssessmentsOperations_Create
    intent: Create an AVS assessment
    question: How do I create an Azure VMware Solution assessment for a group?
  - id: AvsAssessmentsOperations_Delete
    intent: Delete an AVS assessment
    question: Can I delete an Azure VMware Solution assessment?
  - id: AvsAssessmentsOperations_DownloadUrl
    intent: Get a download URL for an AVS report
    question: Where do I download the report for an AVS assessment?
  phrasing_ops: 5
  slug: microsoft-azure-migrate-avsassessmentsoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DatabaseInstancesController API from Azure Migrate — 2 operation(s) for databaseinstancescontroller.
  name: Azure Migrate Database Instances Controller API
  phrasing_intents:
  - id: DatabaseInstancesController_ListDatabaseInstances
    intent: List database instances in a migration project
    question: Which databases are in my Azure Migrate project?
  - id: DatabaseInstancesController_GetDatabaseInstance
    intent: Get a database instance in a migration project
    question: What details are stored for one database instance in a migration project?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-databaseinstancescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DatabasesController API from Azure Migrate — 2 operation(s) for databasescontroller.
  name: Azure Migrate Databases Controller API
  phrasing_intents:
  - id: DatabasesController_ListDatabases
    intent: List databases in a migration project
    question: Which databases are registered in my Azure Migrate project?
  - id: DatabasesController_GetDatabase
    intent: Get one database in a migration project
    question: What are the details of a specific database in my migration project?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-databasescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The GroupsOperations API from Azure Migrate — 3 operation(s) for groupsoperations.
  name: Azure Migrate Groups Operations API
  phrasing_intents:
  - id: GroupsOperations_ListByAssessmentProject
    intent: List groups in an assessment project
    question: Which groups are in my Azure Migrate assessment project?
  - id: GroupsOperations_Get
    intent: Get a group in an assessment project
    question: How do I look up one group in an assessment project?
  - id: GroupsOperations_Create
    intent: Create a group in an assessment project
    question: How do I create a new group to organize machines in an assessment project?
  - id: GroupsOperations_Delete
    intent: Delete a group from an assessment project
    question: Can I delete a group from an assessment project?
  - id: GroupsOperations_UpdateMachines
    intent: Add or remove machines in a group
    question: How do I add machines to a group or remove them?
  phrasing_ops: 5
  slug: microsoft-azure-migrate-groupsoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The HypervCollectorsOperations API from Azure Migrate — 2 operation(s) for hypervcollectorsoperations.
  name: Azure Migrate Hyperv Collectors Operations API
  phrasing_intents:
  - id: HypervCollectorsOperations_ListByAssessmentProject
    intent: List Hyper-V collectors in an assessment project
    question: Which Hyper-V collectors are registered in my Azure Migrate assessment project?
  - id: HypervCollectorsOperations_Get
    intent: Get a Hyper-V collector
    question: What is the status of one Hyper-V collector in my assessment project?
  - id: HypervCollectorsOperations_Create
    intent: Create a Hyper-V collector
    question: How do I register a new Hyper-V collector with my assessment project?
  - id: HypervCollectorsOperations_Delete
    intent: Delete a Hyper-V collector
    question: Can I remove a Hyper-V collector from my assessment project?
  phrasing_ops: 4
  slug: microsoft-azure-migrate-hypervcollectorsoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ImportCollectorsOperations API from Azure Migrate — 2 operation(s) for importcollectorsoperations.
  name: Azure Migrate Import Collectors Operations API
  phrasing_intents:
  - id: ImportCollectorsOperations_ListByAssessmentProject
    intent: List import collectors in an assessment project
    question: Which import collectors have been added to my Azure Migrate assessment project?
  - id: ImportCollectorsOperations_Get
    intent: Get an import collector
    question: What properties does a specific import collector have?
  - id: ImportCollectorsOperations_Create
    intent: Create an import collector
    question: How do I add a new import collector to an assessment project?
  - id: ImportCollectorsOperations_Delete
    intent: Delete an import collector
    question: Can I remove an import collector from an assessment project?
  phrasing_ops: 4
  slug: microsoft-azure-migrate-importcollectorsoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The MachinesOperations API from Azure Migrate — 2 operation(s) for machinesoperations.
  name: Azure Migrate Machines Operations API
  phrasing_intents:
  - id: MachinesOperations_ListByAssessmentProject
    intent: List machines in an assessment project
    question: Which machines are in my Azure Migrate assessment project?
  - id: MachinesOperations_Get
    intent: Get a machine in an assessment project
    question: What are the details of one machine in my assessment project?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-machinesoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The MigrateProjectsController API from Azure Migrate — 4 operation(s) for migrateprojectscontroller.
  name: Azure Migrate Migrate Projects Controller API
  phrasing_intents:
  - id: MigrateProjectsController_RegisterTool
    intent: Register a discovery or migration tool with a project
    question: How do I connect a discovery tool to an Azure Migrate project?
  - id: MigrateProjectsController_RefreshSummary
    intent: Refresh a migrate project's summary
    question: How do I recalculate the summary of an Azure Migrate project?
  - id: MigrateProjectsController_GetMigrateProject
    intent: Get an Azure Migrate project
    question: What are the settings of a specific Azure Migrate project?
  - id: MigrateProjectsController_PutMigrateProject
    intent: Create or replace an Azure Migrate project
    question: How do I create a new Azure Migrate project?
  - id: MigrateProjectsController_DeleteMigrateProject
    intent: Delete an Azure Migrate project
    question: How do I delete an Azure Migrate project?
  - id: MigrateProjectsController_PatchMigrateProject
    intent: Update an Azure Migrate project
    question: Can I change just the tags on an Azure Migrate project?
  - id: MigrateProjectsController_GetToolRegistrationDetails
    intent: Get registration details for a tool in a project
    question: What registration details are stored for a tool in a migrate project?
  phrasing_ops: 7
  slug: microsoft-azure-migrate-migrateprojectscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateEndpointConnectionOperations API from Azure Migrate — 2 operation(s) for privateendpointconnectionoperations.
  name: Azure Migrate Private Endpoint Connection Operations API
  phrasing_intents:
  - id: PrivateEndpointConnectionOperations_ListByAssessmentProject
    intent: List private endpoint connections on an assessment project
    question: Which private endpoint connections are attached to my Azure Migrate assessment project?
  - id: PrivateEndpointConnectionOperations_Get
    intent: Get a private endpoint connection on an assessment project
    question: How do I check the approval state of one private endpoint connection on an assessment project?
  - id: PrivateEndpointConnectionOperations_Update
    intent: Create a private endpoint connection
    question: How do I create a private endpoint connection for an Azure Migrate assessment project?
  - id: PrivateEndpointConnectionOperations_Delete
    intent: Delete a private endpoint connection
    question: How do I remove an Azure Migrate private endpoint connection?
  phrasing_ops: 4
  slug: microsoft-azure-migrate-privateendpointconnectionoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateEndpointConnectionProxyController API from Azure Migrate — 3 operation(s) for privateendpointconnectionproxycontroller.
  name: Azure Migrate Private Endpoint Connection Proxy Controller API
  phrasing_intents:
  - id: PrivateEndpointConnectionProxyController_ListPrivateEndpointConnectionProxies
    intent: List private endpoint connection proxies
    question: Which private endpoint connection proxies exist in my Azure Migrate project?
  - id: PrivateEndpointConnectionProxyController_Get
    intent: Get a private endpoint connection proxy
    question: How do I look up one private endpoint connection proxy by name?
  - id: PrivateEndpointConnectionProxyController_Create
    intent: Create or update a private endpoint connection proxy
    question: How do I create a private endpoint connection proxy for a migration project?
  - id: PrivateEndpointConnectionProxyController_Delete
    intent: Delete a private endpoint connection proxy
    question: How do I remove a private endpoint connection proxy from a migration project?
  - id: PrivateEndpointConnectionProxyController_Validate
    intent: Validate a private endpoint connection proxy
    question: How do I check that a private endpoint connection proxy is valid?
  phrasing_ops: 5
  slug: microsoft-azure-migrate-privateendpointconnectionproxycontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateLinkResourceController API from Azure Migrate — 2 operation(s) for privatelinkresourcecontroller.
  name: Azure Migrate Private Link Resource Controller API
  phrasing_intents:
  - id: PrivateLinkResourceController_GetPrivateLinkResource
    intent: Get one private link resource
    question: How do I look up a single private link resource in an Azure Migrate project?
  - id: PrivateLinkResourceController_GetPrivateLinkResources
    intent: List private link resources in a migrate project
    question: Which private link resources exist under my Azure Migrate project?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-privatelinkresourcecontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateLinkResourceOperations API from Azure Migrate — 2 operation(s) for privatelinkresourceoperations.
  name: Azure Migrate Private Link Resource Operations API
  phrasing_intents:
  - id: PrivateLinkResourceOperations_ListByAssessmentProject
    intent: List private link resources for an assessment project
    question: Which private link resources are available to my Azure Migrate assessment project?
  - id: PrivateLinkResourceOperations_Get
    intent: Get one private link resource of an assessment project
    question: How do I look up a single private link resource in an assessment project?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-privatelinkresourceoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServerCollectorsOperations API from Azure Migrate — 2 operation(s) for servercollectorsoperations.
  name: Azure Migrate Server Collectors Operations API
  phrasing_intents:
  - id: ServerCollectorsOperations_ListByAssessmentProject
    intent: List server collectors in an assessment project
    question: Which server collectors are attached to my Azure Migrate assessment project?
  - id: ServerCollectorsOperations_Get
    intent: Get a server collector
    question: How do I view the details of one server collector?
  - id: ServerCollectorsOperations_Create
    intent: Create a server collector
    question: How do I add a new server collector to an assessment project?
  - id: ServerCollectorsOperations_Delete
    intent: Delete a server collector
    question: How do I remove a server collector from an assessment project?
  phrasing_ops: 4
  slug: microsoft-azure-migrate-servercollectorsoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SolutionsController API from Azure Migrate — 4 operation(s) for solutionscontroller.
  name: Azure Migrate Solutions Controller API
  phrasing_intents:
  - id: SolutionsController_GetSolution
    intent: Get a migration solution
    question: What does a particular Azure Migrate solution contain?
  - id: SolutionsController_Create
    intent: Create a migration solution
    question: How do I create a new solution in an Azure Migrate project?
  - id: SolutionsController_Update
    intent: Update a migration solution
    question: Can I change just the tags on an existing solution?
  - id: SolutionsController_DeleteSolution
    intent: Delete a migration solution
    question: How do I delete a solution from an Azure Migrate project?
  - id: SolutionsController_ListSolutions
    intent: List solutions in a migrate project
    question: Which solutions exist in my Azure Migrate project?
  - id: SolutionsController_GetConfig
    intent: Get a solution's configuration
    question: What configuration does a migration solution use?
  - id: SolutionsController_CleanupData
    intent: Clean up a solution's data
    question: How do I clean up the data stored for a migration solution?
  phrasing_ops: 7
  slug: microsoft-azure-migrate-solutionscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlAssessmentOptionsOperations API from Azure Migrate — 2 operation(s) for sqlassessmentoptionsoperations.
  name: Azure Migrate Sql Assessment Options Operations API
  phrasing_intents:
  - id: SqlAssessmentOptionsOperations_ListByAssessmentProject
    intent: List SQL assessment options for a project
    question: What SQL assessment options are configured in my Azure Migrate assessment project?
  - id: SqlAssessmentOptionsOperations_Get
    intent: Get one SQL assessment options resource
    question: How do I read a single SQL assessment options resource by name?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-sqlassessmentoptionsoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlAssessmentV2Operations API from Azure Migrate — 3 operation(s) for sqlassessmentv2operations.
  name: Azure Migrate Sql Assessment V2Operations API
  phrasing_intents:
  - id: SqlAssessmentV2Operations_ListByGroup
    intent: List SQL assessments in a group
    question: Which SQL assessments exist in one assessment group?
  - id: SqlAssessmentV2Operations_Get
    intent: Get a SQL assessment
    question: How do I read one SQL assessment's results?
  - id: SqlAssessmentV2Operations_Create
    intent: Create a SQL assessment
    question: How do I start a new SQL assessment?
  - id: SqlAssessmentV2Operations_Delete
    intent: Delete a SQL assessment
    question: How do I delete a SQL assessment?
  - id: SqlAssessmentV2Operations_DownloadUrl
    intent: Get a download URL for a SQL assessment report
    question: Where do I download the report from a SQL assessment?
  phrasing_ops: 5
  slug: microsoft-azure-migrate-sqlassessmentv2operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlAssessmentV2SummaryOperations API from Azure Migrate — 2 operation(s) for sqlassessmentv2summaryoperations.
  name: Azure Migrate Sql Assessment V2Summary Operations API
  phrasing_intents:
  - id: SqlAssessmentV2SummaryOperations_ListBySqlAssessmentV2
    intent: List summaries of a SQL assessment
    question: What summaries exist for a SQL assessment in my migration project?
  - id: SqlAssessmentV2SummaryOperations_Get
    intent: Get one SQL assessment summary
    question: What does a specific summary of a SQL assessment contain?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-sqlassessmentv2summaryoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlCollectorOperations API from Azure Migrate — 2 operation(s) for sqlcollectoroperations.
  name: Azure Migrate Sql Collector Operations API
  phrasing_intents:
  - id: SqlCollectorOperations_ListByAssessmentProject
    intent: List SQL collectors in an assessment project
    question: Which SQL collectors are set up in my Azure Migrate assessment project?
  - id: SqlCollectorOperations_Get
    intent: Get a SQL collector in an assessment project
    question: How do I view the settings of one SQL collector in a migration project?
  - id: SqlCollectorOperations_Create
    intent: Create a SQL collector in an assessment project
    question: How do I add a new SQL collector to an Azure Migrate assessment project?
  - id: SqlCollectorOperations_Delete
    intent: Delete a SQL collector from an assessment project
    question: How do I remove a SQL collector from an assessment project?
  phrasing_ops: 4
  slug: microsoft-azure-migrate-sqlcollectoroperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Subscriptions API from Azure Migrate — 2 operation(s) for subscriptions.
  name: Azure Migrate Subscriptions API
  phrasing_intents:
  - id: Projects_ListBySubscription
    intent: List Azure Migrate projects in a subscription
    question: Which Azure Migrate projects exist across my subscription?
  - id: Projects_List
    intent: List Azure Migrate projects in a resource group
    question: What Azure Migrate projects are in one resource group?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-subscriptions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualDesktopUserController API from Azure Migrate — 2 operation(s) for virtualdesktopusercontroller.
  name: Azure Migrate Virtual Desktop User Controller API
  phrasing_intents:
  - id: VirtualDesktopUserController_ListVirtualDesktopUsers
    intent: List virtual desktop users in a migrate project
    question: Which virtual desktop users are in my Azure Migrate project?
  - id: VirtualDesktopUserController_GetVirtualDesktopUser
    intent: Get a virtual desktop user in a migrate project
    question: What details are stored for one virtual desktop user in my migrate project?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-virtualdesktopusercontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VmwareCollectorsOperations API from Azure Migrate — 2 operation(s) for vmwarecollectorsoperations.
  name: Azure Migrate Vmware Collectors Operations API
  phrasing_intents:
  - id: VmwareCollectorsOperations_ListByAssessmentProject
    intent: List VMware collectors in an assessment project
    question: Which VMware collectors are registered in my Azure Migrate assessment project?
  - id: VmwareCollectorsOperations_Get
    intent: Get a VMware collector
    question: What is the status of one VMware collector in my project?
  - id: VmwareCollectorsOperations_Create
    intent: Create a VMware collector
    question: How do I register a new VMware collector with my assessment project?
  - id: VmwareCollectorsOperations_Delete
    intent: Delete a VMware collector
    question: Can I remove a VMware collector from my assessment project?
  phrasing_ops: 4
  slug: microsoft-azure-migrate-vmwarecollectorsoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WebAppAssessmentOptionsOperations API from Azure Migrate — 2 operation(s) for webappassessmentoptionsoperations.
  name: Azure Migrate Web App Assessment Options Operations API
  phrasing_intents:
  - id: WebAppAssessmentOptionsOperations_ListByAssessmentProject
    intent: List web app assessment options for a project
    question: What web app assessment options are configured for my Azure Migrate assessment project?
  - id: WebAppAssessmentOptionsOperations_Get
    intent: Get a web app assessment options set
    question: How do I read one web app assessment options set by name?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-webappassessmentoptionsoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WebAppAssessmentV2Operations API from Azure Migrate — 3 operation(s) for webappassessmentv2operations.
  name: Azure Migrate Web App Assessment V2Operations API
  phrasing_intents:
  - id: WebAppAssessmentV2Operations_ListByGroup
    intent: List web app assessments in a group
    question: Which web app assessments are in a group of my Azure Migrate assessment project?
  - id: WebAppAssessmentV2Operations_Get
    intent: Get a web app assessment
    question: What are the details of one web app assessment?
  - id: WebAppAssessmentV2Operations_Create
    intent: Create a web app assessment
    question: How do I create a web app assessment for a web app?
  - id: WebAppAssessmentV2Operations_Delete
    intent: Delete a web app assessment
    question: Can I delete a web app assessment I no longer need?
  - id: WebAppAssessmentV2Operations_DownloadUrl
    intent: Get a download URL for a web app assessment report
    question: Where do I get a link to download a web app assessment report?
  phrasing_ops: 5
  slug: microsoft-azure-migrate-webappassessmentv2operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WebAppAssessmentV2SummaryOperations API from Azure Migrate — 2 operation(s) for webappassessmentv2summaryoperations.
  name: Azure Migrate Web App Assessment V2Summary Operations API
  phrasing_intents:
  - id: WebAppAssessmentV2SummaryOperations_ListByWebAppAssessmentV2
    intent: List results of a web app assessment
    question: What are the summary results of a web app migration assessment?
  - id: WebAppAssessmentV2SummaryOperations_Get
    intent: Get one web app assessment summary
    question: How do I read a single summary of a web app assessment?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-webappassessmentv2summaryoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WebAppCollectorOperations API from Azure Migrate — 2 operation(s) for webappcollectoroperations.
  name: Azure Migrate Web App Collector Operations API
  phrasing_intents:
  - id: WebAppCollectorOperations_ListByAssessmentProject
    intent: List web app collectors in an assessment project
    question: Which web app collectors are set up for my Azure Migrate assessment project?
  - id: WebAppCollectorOperations_Get
    intent: Get a web app collector
    question: What are the details of one web app collector?
  - id: WebAppCollectorOperations_Create
    intent: Create a web app collector
    question: How do I add a web app collector to an assessment project?
  - id: WebAppCollectorOperations_Delete
    intent: Delete a web app collector
    question: How do I remove a web app collector from an assessment project?
  phrasing_ops: 4
  slug: microsoft-azure-migrate-webappcollectoroperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WebAppServicePlanV2Operations API from Azure Migrate — 2 operation(s) for webappserviceplanv2operations.
  name: Azure Migrate Web App Service Plan V2Operations API
  phrasing_intents:
  - id: WebAppServicePlanV2Operations_ListByWebAppAssessmentV2
    intent: List service plans in a web app assessment
    question: Which App Service plans are in my assessment of a web app?
  - id: WebAppServicePlanV2Operations_Get
    intent: Get a web app service plan
    question: What does one service plan in my web app assessment record?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-webappserviceplanv2operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WebSitesController API from Azure Migrate — 2 operation(s) for websitescontroller.
  name: Azure Migrate Web Sites Controller API
  phrasing_intents:
  - id: WebSitesController_ListWebSites
    intent: List websites in a migrate project
    question: Which websites are in my Azure Migrate project?
  - id: WebSitesController_GetWebSite
    intent: Get a website in a migrate project
    question: What details does Azure Migrate have for one website?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-websitescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DependencyMapController API from Azure Migrate — 5 operation(s) for dependencymapcontroller.
  name: Azure Migrate Dependency Map Controller API
  phrasing_intents:
  - id: DependencyMapController_ClientGroupMembers
    intent: List members of a client group
    question: Which machines belong to a particular client group in my VMware site?
  - id: DependencyMapController_ExportDependencies
    intent: Export agentless dependency reports
    question: How do I generate a report of discovered agentless dependencies?
  - id: DependencyMapController_GenerateCoarseMap
    intent: Generate a coarse dependency map for machines
    question: Can I get a high-level dependency map for several machines at once?
  - id: DependencyMapController_GenerateDetailedMap
    intent: Generate a detailed dependency map for a machine
    question: How do I see the full dependency tree for one machine?
  - id: DependencyMapController_ServerGroupMembers
    intent: List members of a server group
    question: Which servers are in a particular server group?
  phrasing_ops: 5
  slug: microsoft-azure-migrate-dependencymapcontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The HypervClusterController API from Azure Migrate — 2 operation(s) for hypervclustercontroller.
  name: Azure Migrate Hyperv Cluster Controller API
  phrasing_intents:
  - id: HypervClusterController_ListByHypervSite
    intent: List Hyper-V clusters in a Hyper-V site
    question: Which Hyper-V clusters are registered in my Hyper-V site?
  - id: HypervClusterController_GetCluster
    intent: Get a Hyper-V cluster
    question: What are the details of one Hyper-V cluster in my site?
  - id: HypervClusterController_CreateCluster
    intent: Create or update a Hyper-V cluster
    question: How do I register a new Hyper-V cluster with my Hyper-V site?
  - id: HypervClusterController_Delete
    intent: Delete a Hyper-V cluster
    question: How do I remove a Hyper-V cluster from my site?
  phrasing_ops: 4
  slug: microsoft-azure-migrate-hypervclustercontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The HypervDependencyMapController API from Azure Migrate — 6 operation(s) for hypervdependencymapcontroller.
  name: Azure Migrate Hyperv Dependency Map Controller API
  phrasing_intents:
  - id: HypervDependencyMapController_ClientGroupMembers
    intent: List members of a client group
    question: Which machines belong to a particular client group?
  - id: HypervDependencyMapController_ExportDependencies
    intent: Export agentless dependency report
    question: How do I generate a report of discovered agentless dependencies?
  - id: HypervDependencyMapController_GenerateCoarseMap
    intent: Generate a coarse dependency map
    question: How do I build a coarse dependency map for several machines?
  - id: HypervDependencyMapController_GenerateDetailedMap
    intent: Generate a detailed dependency map for one machine
    question: How do I get a detailed dependency map for a single machine?
  - id: HypervDependencyMapController_ServerGroupMembers
    intent: List members of a server group
    question: Which servers are in a particular server group?
  - id: HypervDependencyMapController_UpdateDependencyMapStatus
    intent: Enable or disable dependency mapping
    question: How do I turn dependency mapping on or off for machines in a site?
  phrasing_ops: 6
  slug: microsoft-azure-migrate-hypervdependencymapcontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The HypervHostController API from Azure Migrate — 2 operation(s) for hypervhostcontroller.
  name: Azure Migrate Hyperv Host Controller API
  phrasing_intents:
  - id: HypervHostController_ListByHypervSite
    intent: List Hyper-V hosts in a Hyper-V site
    question: Which Hyper-V hosts are registered in my Hyper-V site?
  - id: HypervHostController_Get
    intent: Get a Hyper-V host
    question: What properties does a specific Hyper-V host have?
  - id: HypervHostController_Create
    intent: Register a Hyper-V host in a site
    question: How do I register a new Hyper-V host into a Hyper-V site?
  - id: HypervHostController_Delete
    intent: Remove a Hyper-V host from a site
    question: How do I unregister a Hyper-V host from a site?
  phrasing_ops: 4
  slug: microsoft-azure-migrate-hypervhostcontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The HypervJobs API from Azure Migrate — 2 operation(s) for hypervjobs.
  name: Azure Migrate Hyperv Jobs API
  phrasing_intents:
  - id: HypervJobs_ListByHypervSite
    intent: List discovery jobs for a Hyper-V site
    question: Which discovery jobs have run on a Hyper-V site?
  - id: HypervJobs_Get
    intent: Get a Hyper-V discovery job
    question: What state is a particular Hyper-V discovery job in?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-hypervjobs-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The HypervJobsController API from Azure Migrate — 2 operation(s) for hypervjobscontroller.
  name: Azure Migrate Hyperv Jobs Controller API
  phrasing_intents:
  - id: HypervJobsController_ListByVmwareSite
    intent: List discovery jobs for a VMware site
    question: Which discovery jobs have run on a VMware migration site?
  - id: HypervJobsController_Get
    intent: Get a discovery job on a VMware site
    question: How do I check the status of one discovery job on a VMware site?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-hypervjobscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The HypervMachinesController API from Azure Migrate — 3 operation(s) for hypervmachinescontroller.
  name: Azure Migrate Hyperv Machines Controller API
  phrasing_intents:
  - id: HypervMachinesController_ListByHypervSite
    intent: List Hyper-V machines in a Hyper-V site
    question: Which Hyper-V machines are discovered in my Hyper-V site?
  - id: HypervMachinesController_Get
    intent: Get a Hyper-V machine
    question: How do I look up one Hyper-V machine by name?
  - id: HypervMachinesController_Update
    intent: Update a Hyper-V machine
    question: Can I change the properties of a Hyper-V machine?
  - id: HypervMachinesController_UpdateProperties
    intent: Update custom properties of Hyper-V machines
    question: How do I set custom properties on many Hyper-V machines at once?
  phrasing_ops: 4
  slug: microsoft-azure-migrate-hypervmachinescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The HypervOperationsStatusController API from Azure Migrate — 1 operation(s) for hypervoperationsstatuscontroller.
  name: Azure Migrate Hyperv Operations Status Controller API
  phrasing_intents:
  - id: HypervOperationsStatusController_GetHypervOperationsStatus
    intent: Get the status of a Hyper-V discovery operation
    question: Has the Hyper-V discovery operation on my site finished?
  phrasing_ops: 1
  slug: microsoft-azure-migrate-hypervoperationsstatuscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The HypervRunAsAccountsController API from Azure Migrate — 2 operation(s) for hypervrunasaccountscontroller.
  name: Azure Migrate Hyperv Run As Accounts Controller API
  phrasing_intents:
  - id: HypervRunAsAccountsController_ListByHypervSite
    intent: List Hyper-V run-as accounts for a site
    question: Which Hyper-V run-as accounts are configured for my discovery site?
  - id: HypervRunAsAccountsController_Get
    intent: Get a Hyper-V run-as account
    question: How do I view one Hyper-V run-as account?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-hypervrunasaccountscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The HypervSites API from Azure Migrate — 2 operation(s) for hypervsites.
  name: Azure Migrate Hyperv Sites API
  phrasing_intents:
  - id: HypervSites_ListBySubscription
    intent: List Hyper-V sites in a subscription
    question: Which Hyper-V sites have been discovered in my subscription?
  - id: HypervSites_ListByResourceGroup
    intent: List Hyper-V sites in a resource group
    question: What Hyper-V sites are in one resource group?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-hypervsites-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The HypervSitesController API from Azure Migrate — 7 operation(s) for hypervsitescontroller.
  name: Azure Migrate Hyperv Sites Controller API
  phrasing_intents:
  - id: HypervSitesController_Get
    intent: Get a Hyper-V discovery site
    question: What is the status of a Hyper-V site I discovered?
  - id: HypervSitesController_Create
    intent: Create a Hyper-V discovery site
    question: How do I register a new Hyper-V site for discovery?
  - id: HypervSitesController_Update
    intent: Update a Hyper-V discovery site
    question: Can I change the tags on an existing Hyper-V site?
  - id: HypervSitesController_Delete
    intent: Delete a Hyper-V discovery site
    question: Can I remove a Hyper-V site from discovery?
  - id: HypervSitesController_ComputeErrorSummary
    intent: Compute a Hyper-V site's error summary
    question: What errors are recorded for a Hyper-V site?
  - id: HypervSitesController_Computeusage
    intent: Get usage for a Hyper-V site
    question: How much compute usage has a Hyper-V site reported?
  - id: HypervSitesController_ExportApplications
    intent: Export discovered applications from a Hyper-V site
    question: Can I export the discovered applications from a Hyper-V site?
  - id: HypervSitesController_ExportMachineErrors
    intent: Export machine discovery errors for a Hyper-V site
    question: Which machines in a Hyper-V site had discovery errors?
  phrasing_ops: 10
  slug: microsoft-azure-migrate-hypervsitescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The HypervSoftwareInventoriesController API from Azure Migrate — 2 operation(s) for hypervsoftwareinventoriescontroller.
  name: Azure Migrate Hyperv Software Inventories Controller API
  phrasing_intents:
  - id: HypervSoftwareInventoriesController_GetMachineSoftwareInventory
    intent: Get a Hyper-V machine's software inventory
    question: What applications and roles are installed on a Hyper-V machine?
  - id: HypervSoftwareInventoriesController_ListByHypervMachine
    intent: List software inventories for a Hyper-V machine
    question: Which software inventory records exist for a Hyper-V machine?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-hypervsoftwareinventoriescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The IisWebApplicationsController API from Azure Migrate — 2 operation(s) for iiswebapplicationscontroller.
  name: Azure Migrate Iis Web Applications Controller API
  phrasing_intents:
  - id: IisWebApplicationsController_ListByWebAppSite
    intent: List IIS web apps on a web app site
    question: Which IIS web applications are running on my web app site?
  - id: IisWebApplicationsController_Get
    intent: Get an IIS web application
    question: What are the details of one IIS web application on a web app site?
  - id: IisWebApplicationsController_Update
    intent: Update tags on an IIS web application
    question: Can I change the tags on an IIS web application?
  phrasing_ops: 3
  slug: microsoft-azure-migrate-iiswebapplicationscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The IisWebServersController API from Azure Migrate — 2 operation(s) for iiswebserverscontroller.
  name: Azure Migrate Iis Web Servers Controller API
  phrasing_intents:
  - id: IisWebServersController_ListByWebAppSite
    intent: List IIS web servers in a web app site
    question: Which IIS web servers are running on my web app site?
  - id: IisWebServersController_Get
    intent: Get an IIS web server
    question: What are the details of one IIS web server in my web app site?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-iiswebserverscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ImportJobsController API from Azure Migrate — 8 operation(s) for importjobscontroller.
  name: Azure Migrate Import Jobs Controller API
  phrasing_intents:
  - id: ImportJobsController_ListDeletejobs
    intent: List delete import jobs for an import site
    question: Which machines were deleted in my import site?
  - id: ImportJobsController_GetDeletejob
    intent: Get a delete import job
    question: How do I check the status of one delete import job?
  - id: ImportJobsController_ListExportjobs
    intent: List export import jobs for an import site
    question: Which machines were exported from my import site?
  - id: ImportJobsController_GetExportjob
    intent: Get an export import job
    question: How do I check the status of one export import job?
  - id: ImportJobsController_ListImportjobs
    intent: List import jobs for an import site
    question: What import jobs have been run against an import site?
  - id: ImportJobsController_GetImportjob
    intent: Get an import job by job name
    question: How do I check whether a particular import job succeeded?
  - id: ImportJobsController_ListByImportSite
    intent: List all import jobs for an import site
    question: Can I see every import job for an import site in one list?
  - id: ImportJobsController_Get
    intent: Get an import job by subscription, site and job name
    question: Where do I find the details of an Azure Migrate import job in a given resource group?
  phrasing_ops: 8
  slug: microsoft-azure-migrate-importjobscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ImportMachinesController API from Azure Migrate — 2 operation(s) for importmachinescontroller.
  name: Azure Migrate Import Machines Controller API
  phrasing_intents:
  - id: ImportMachinesController_ListByImportSite
    intent: List machines imported into an import site
    question: Which machines have been imported into an Azure Migrate import site?
  - id: ImportMachinesController_Get
    intent: Get an imported machine
    question: How do I look up one imported machine by name?
  - id: ImportMachinesController_Delete
    intent: Delete an imported machine
    question: Can I remove a machine from an import site?
  phrasing_ops: 3
  slug: microsoft-azure-migrate-importmachinescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ImportSitesController API from Azure Migrate — 6 operation(s) for importsitescontroller.
  name: Azure Migrate Import Sites Controller API
  phrasing_intents:
  - id: ImportSitesController_ListBySubscription
    intent: List import sites in a subscription
    question: Which discovery import sites exist across my subscription?
  - id: ImportSitesController_ListByResourceGroup
    intent: List import sites in a resource group
    question: What import sites are in one resource group?
  - id: ImportSitesController_Get
    intent: Get an import site
    question: How do I look up one import site by name?
  - id: ImportSitesController_Create
    intent: Create an import site
    question: How do I create a discovery import site for a new site?
  - id: ImportSitesController_Update
    intent: Update an import site
    question: Can I change the tags on an existing import site?
  - id: ImportSitesController_Delete
    intent: Delete an import site
    question: How do I delete a discovery import site?
  - id: ImportSitesController_DeleteImportedMachines
    intent: Delete imported machines from an import site
    question: How do I clear the imported machines out of a discovery import site?
  - id: ImportSitesController_ExportUri
    intent: Get an export URI for an import site
    question: How do I get a SAS URI to export a discovery import site?
  phrasing_ops: 9
  slug: microsoft-azure-migrate-importsitescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The MasterSitesController API from Azure Migrate — 4 operation(s) for mastersitescontroller.
  name: Azure Migrate Master Sites Controller API
  phrasing_intents:
  - id: MasterSitesController_ListBySubscription
    intent: List master sites in a subscription
    question: Which discovery master sites exist across my subscription?
  - id: MasterSitesController_ListByResourceGroup
    intent: List master sites in a resource group
    question: What discovery master sites are in one resource group?
  - id: MasterSitesController_Get
    intent: Get a master site
    question: How do I look up one discovery master site by name?
  - id: MasterSitesController_Create
    intent: Create or update a master site
    question: How do I register a new discovery master site?
  - id: MasterSitesController_Update
    intent: Update a master site
    question: Can I change the tags on an existing discovery master site?
  - id: MasterSitesController_Delete
    intent: Delete a master site
    question: How do I remove a discovery master site?
  - id: MasterSitesController_ErrorSummary
    intent: Get error summary for a master site appliance
    question: What errors are reported by an appliance on a discovery master site?
  phrasing_ops: 7
  slug: microsoft-azure-migrate-mastersitescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The MasterSitesOperationsStatusController API from Azure Migrate — 1 operation(s) for mastersitesoperationsstatuscontroller.
  name: Azure Migrate Master Sites Operations Status Controller API
  phrasing_intents:
  - id: MasterSitesOperationsStatusController_GetVmwareOperationStatus
    intent: Get a VMware operation status
    question: Has the VMware migration operation on my master site finished?
  phrasing_ops: 1
  slug: microsoft-azure-migrate-mastersitesoperationsstatuscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateLinkResourcesController API from Azure Migrate — 2 operation(s) for privatelinkresourcescontroller.
  name: Azure Migrate Private Link Resources Controller API
  phrasing_intents:
  - id: PrivateLinkResourcesController_ListByMasterSite
    intent: List private link resources for an Azure Migrate master site
    question: Which private link resources are available for my Azure Migrate master site?
  - id: PrivateLinkResourcesController_Get
    intent: Get a private link resource on a master site
    question: How do I look up one private link resource on my Azure Migrate master site?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-privatelinkresourcescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The RunAsAccountsController API from Azure Migrate — 2 operation(s) for runasaccountscontroller.
  name: Azure Migrate Run As Accounts Controller API
  phrasing_intents:
  - id: RunAsAccountsController_ListByVmwareSite
    intent: List run-as accounts for a VMware site
    question: Which run-as accounts are configured for my VMware migration site?
  - id: RunAsAccountsController_Get
    intent: Get a VMware run-as account
    question: What credentials does a specific VMware run-as account use?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-runasaccountscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServerDependencyMapController API from Azure Migrate — 5 operation(s) for serverdependencymapcontroller.
  name: Azure Migrate Server Dependency Map Controller API
  phrasing_intents:
  - id: ServerDependencyMapController_ClientGroupMembers
    intent: List members of a client group
    question: Which machines belong to a particular client group?
  - id: ServerDependencyMapController_ExportDependencies
    intent: Export agentless dependency reports
    question: How do I generate a report of agentless dependencies?
  - id: ServerDependencyMapController_GenerateCoarseMap
    intent: Generate a coarse dependency map for machines
    question: Can I get a high-level dependency map for several machines?
  - id: ServerDependencyMapController_GenerateDetailedMap
    intent: Generate a detailed dependency map for one machine
    question: What dependencies does a single machine have?
  - id: ServerDependencyMapController_ServerGroupMembers
    intent: List a server group's members
    question: Which servers belong to a group in my server map?
  phrasing_ops: 5
  slug: microsoft-azure-migrate-serverdependencymapcontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServerJobsController API from Azure Migrate — 2 operation(s) for serverjobscontroller.
  name: Azure Migrate Server Jobs Controller API
  phrasing_intents:
  - id: ServerJobsController_ListByServerSiteResource
    intent: List discovery jobs for a server site
    question: Which discovery jobs have run on my server site?
  - id: ServerJobsController_Get
    intent: Get one discovery job
    question: What state is a specific discovery job in?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-serverjobscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServerOperationsStatusController API from Azure Migrate — 1 operation(s) for serveroperationsstatuscontroller.
  name: Azure Migrate Server Operations Status Controller API
  phrasing_intents:
  - id: ServerOperationsStatusController_GetServerSiteOperationsStatus
    intent: Get a server discovery operation's status
    question: Has the discovery of a server site finished?
  phrasing_ops: 1
  slug: microsoft-azure-migrate-serveroperationsstatuscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServerRunAsAccountsController API from Azure Migrate — 2 operation(s) for serverrunasaccountscontroller.
  name: Azure Migrate Server Run As Accounts Controller API
  phrasing_intents:
  - id: ServerRunAsAccountsController_ListByServerSiteResource
    intent: List run-as accounts for a server discovery site
    question: Which run-as accounts are configured for my server discovery site?
  - id: ServerRunAsAccountsController_Get
    intent: Get a run-as account for a server site
    question: What are the details of one run-as account on a server site?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-serverrunasaccountscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServersController API from Azure Migrate — 2 operation(s) for serverscontroller.
  name: Azure Migrate Servers Controller API
  phrasing_intents:
  - id: ServersController_ListByServerSiteResource
    intent: List machines in an Azure Migrate server site
    question: Which servers have been discovered in my Azure Migrate server site?
  - id: ServersController_GetMachine
    intent: Get a discovered server machine
    question: What details are stored for one discovered server?
  - id: ServersController_UpdateMachine
    intent: Update a discovered server machine
    question: Can I change the properties of a discovered server?
  - id: ServersController_DeleteMachine
    intent: Delete a discovered server machine
    question: How do I remove a discovered server from a server site?
  phrasing_ops: 4
  slug: microsoft-azure-migrate-serverscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServerSitesController API from Azure Migrate — 12 operation(s) for serversitescontroller.
  name: Azure Migrate Server Sites Controller API
  phrasing_intents:
  - id: ServerSitesController_ListBySubscription
    intent: List server sites in a subscription
    question: Which server sites are registered across my whole subscription?
  - id: ServerSitesController_ListByResourceGroup
    intent: List server sites in a resource group
    question: What server sites live in one resource group?
  - id: ServerSitesController_Get
    intent: Get a server site
    question: How do I look up one server site by name?
  - id: ServerSitesController_Create
    intent: Create a server site
    question: How do I register a new server site in a resource group?
  - id: ServerSitesController_Update
    intent: Update tags on a server site
    question: Can I change the tags on an existing server site?
  - id: ServerSitesController_Delete
    intent: Delete a server site
    question: How do I remove a server site I no longer need?
  - id: ServerSitesController_ComputeErrorSummary
    intent: Get the error summary for a server site
    question: What errors were found when discovering a server site?
  - id: ServerSitesController_Computeusage
    intent: Get usage for a server site
    question: How much usage does a server site report?
  phrasing_ops: 15
  slug: microsoft-azure-migrate-serversitescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServerSoftwareInventoriesController API from Azure Migrate — 2 operation(s) for serversoftwareinventoriescontroller.
  name: Azure Migrate Server Software Inventories Controller API
  phrasing_intents:
  - id: ServerSoftwareInventoriesController_GetMachineSoftwareInventory
    intent: Get one machine's software inventory
    question: Which applications and roles are installed on this server?
  - id: ServerSoftwareInventoriesController_ListByServer
    intent: List software inventories for a server
    question: Which software inventories exist for a discovered server?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-serversoftwareinventoriescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SitesController API from Azure Migrate — 10 operation(s) for sitescontroller.
  name: Azure Migrate Sites Controller API
  phrasing_intents:
  - id: SitesController_ListBySubscription
    intent: List VMware sites in a subscription
    question: Which VMware sites are registered in my subscription?
  - id: SitesController_ListByResourceGroup
    intent: List VMware sites in a resource group
    question: What VMware sites live in one resource group?
  - id: SitesController_Get
    intent: Get a VMware site
    question: How do I look up a single VMware site by name?
  - id: SitesController_Create
    intent: Create a VMware site
    question: How do I register a new VMware site for discovery?
  - id: SitesController_Update
    intent: Update a VMware site
    question: Can I change the tags on an existing VMware site?
  - id: SitesController_Delete
    intent: Delete a VMware site
    question: How do I remove a VMware site I no longer discover?
  - id: SitesController_ComputeErrorSummary
    intent: Compute a VMware site's error summary
    question: What errors are recorded for a VMware site?
  - id: SitesController_Computeusage
    intent: Compute a VMware site's compute usage
    question: How much compute is a VMware site using?
  phrasing_ops: 13
  slug: microsoft-azure-migrate-sitescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlAvailabilityGroupsController API from Azure Migrate — 2 operation(s) for sqlavailabilitygroupscontroller.
  name: Azure Migrate Sql Availability Groups Controller API
  phrasing_intents:
  - id: SqlAvailabilityGroupsController_ListBySqlSite
    intent: List SQL availability groups in a SQL site
    question: Which SQL availability groups exist in my SQL site?
  - id: SqlAvailabilityGroupsController_Get
    intent: Get a SQL availability group
    question: What are the details of one SQL availability group?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-sqlavailabilitygroupscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlDatabasesController API from Azure Migrate — 2 operation(s) for sqldatabasescontroller.
  name: Azure Migrate Sql Databases Controller API
  phrasing_intents:
  - id: SqlDatabasesController_ListBySqlSite
    intent: List SQL databases in a SQL site
    question: Which SQL databases are discovered in my SQL site?
  - id: SqlDatabasesController_Get
    intent: Get a SQL database in a SQL site
    question: What are the details of one SQL database in a SQL site?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-sqldatabasescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlDiscoverySiteDataSourceController API from Azure Migrate — 2 operation(s) for sqldiscoverysitedatasourcecontroller.
  name: Azure Migrate Sql Discovery Site Data Source Controller API
  phrasing_intents:
  - id: SqlDiscoverySiteDataSourceController_ListBySqlSite
    intent: List discovery data sources for a SQL site
    question: Which discovery data sources are attached to a SQL site?
  - id: SqlDiscoverySiteDataSourceController_Get
    intent: Get a discovery data source on a SQL site
    question: How do I look up one discovery data source on a SQL site?
  - id: SqlDiscoverySiteDataSourceController_Create
    intent: Add a discovery data source to a SQL site
    question: How do I add a new discovery data source to a SQL site?
  - id: SqlDiscoverySiteDataSourceController_Delete
    intent: Remove a discovery data source from a SQL site
    question: How do I remove a discovery data source from a SQL site?
  phrasing_ops: 4
  slug: microsoft-azure-migrate-sqldiscoverysitedatasourcecontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlJobsController API from Azure Migrate — 2 operation(s) for sqljobscontroller.
  name: Azure Migrate Sql Jobs Controller API
  phrasing_intents:
  - id: SqlJobsController_ListBySqlSite
    intent: List SQL discovery jobs for a SQL site
    question: What discovery jobs have run on a SQL site in my Azure Migrate master site?
  - id: SqlJobsController_Get
    intent: Get one SQL discovery job
    question: How do I check the status of a single SQL discovery job?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-sqljobscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlOperationsStatusController API from Azure Migrate — 1 operation(s) for sqloperationsstatuscontroller.
  name: Azure Migrate Sql Operations Status Controller API
  phrasing_intents:
  - id: SqlOperationsStatusController_GetSqlOperationStatus
    intent: Get the status of a SQL discovery operation
    question: Has the SQL discovery operation on my SQL site finished?
  phrasing_ops: 1
  slug: microsoft-azure-migrate-sqloperationsstatuscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlRunAsAccountsController API from Azure Migrate — 2 operation(s) for sqlrunasaccountscontroller.
  name: Azure Migrate Sql Run As Accounts Controller API
  phrasing_intents:
  - id: SqlRunAsAccountsController_ListBySqlSite
    intent: List SQL run-as accounts for a SQL site
    question: Which SQL run-as accounts are configured for a SQL Server discovery site?
  - id: SqlRunAsAccountsController_Get
    intent: Get a SQL run-as account
    question: What credentials does a specific SQL run-as account use?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-sqlrunasaccountscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlServersController API from Azure Migrate — 2 operation(s) for sqlserverscontroller.
  name: Azure Migrate Sql Servers Controller API
  phrasing_intents:
  - id: SqlServersController_ListBySqlSite
    intent: List SQL servers in an SQL site
    question: Which SQL servers are discovered in my SQL site?
  - id: SqlServersController_Get
    intent: Get an SQL server in an SQL site
    question: What is the status of one SQL server in my SQL site?
  - id: SqlServersController_Update
    intent: Update tags on an SQL server
    question: Can I change the tags on a SQL server in an SQL site?
  phrasing_ops: 3
  slug: microsoft-azure-migrate-sqlserverscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlSitesController API from Azure Migrate — 7 operation(s) for sqlsitescontroller.
  name: Azure Migrate Sql Sites Controller API
  phrasing_intents:
  - id: SqlSitesController_ListByMasterSite
    intent: List SQL sites in an Azure Migrate master site
    question: Which SQL sites are discovered in my Azure Migrate master site?
  - id: SqlSitesController_Get
    intent: Get a SQL site in a master site
    question: What are the details of one SQL site in my master site?
  - id: SqlSitesController_Create
    intent: Create a SQL site in a master site
    question: How do I add a new SQL site to my Azure Migrate master site?
  - id: SqlSitesController_Update
    intent: Update an existing SQL site
    question: Can I change the properties of a SQL site I already created?
  - id: SqlSitesController_Delete
    intent: Delete a SQL site from a master site
    question: Can I remove a SQL site from my Azure Migrate master site?
  - id: SqlSitesController_ErrorSummary
    intent: Get the error summary for a SQL site
    question: What errors have been reported for a SQL site?
  - id: SqlSitesController_ExportSqlServerErrors
    intent: Export SQL server errors for a SQL site
    question: Can I export the SQL server errors reported for a SQL site?
  - id: SqlSitesController_ExportSqlServers
    intent: Export SQL servers discovered for a SQL site
    question: Can I export the discovered SQL servers for a SQL site?
  phrasing_ops: 10
  slug: microsoft-azure-migrate-sqlsitescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The TomcatWebApplicationsController API from Azure Migrate — 2 operation(s) for tomcatwebapplicationscontroller.
  name: Azure Migrate Tomcat Web Applications Controller API
  phrasing_intents:
  - id: TomcatWebApplicationsController_ListByWebAppSite
    intent: List Tomcat web apps on a web app site
    question: Which Tomcat web applications are running on my web app site?
  - id: TomcatWebApplicationsController_Get
    intent: Get a Tomcat web application
    question: What are the details of one Tomcat web application on my web app site?
  - id: TomcatWebApplicationsController_Update
    intent: Update tags on a Tomcat web app
    question: Can I change the tags on a Tomcat web application?
  phrasing_ops: 3
  slug: microsoft-azure-migrate-tomcatwebapplicationscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The TomcatWebServersController API from Azure Migrate — 2 operation(s) for tomcatwebserverscontroller.
  name: Azure Migrate Tomcat Web Servers Controller API
  phrasing_intents:
  - id: TomcatWebServersController_ListByWebAppSite
    intent: List Tomcat web servers on a web app site
    question: Which Tomcat web servers are running on a web app site?
  - id: TomcatWebServersController_Get
    intent: Get a Tomcat web server
    question: What are the details of one Tomcat web server?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-tomcatwebserverscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VcenterController API from Azure Migrate — 2 operation(s) for vcentercontroller.
  name: Azure Migrate Vcenter Controller API
  phrasing_intents:
  - id: VcenterController_ListByVmwareSite
    intent: List vCenter controllers in a VMware site
    question: Which vCenter controllers are registered in my VMware site?
  - id: VcenterController_Get
    intent: Get a vCenter controller
    question: What are the details of one vCenter controller in my VMware site?
  - id: VcenterController_Create
    intent: Add a vCenter controller to a VMware site
    question: How do I register a new vCenter controller with my VMware site?
  - id: VcenterController_Delete
    intent: Remove a vCenter controller from a VMware site
    question: Can I remove a vCenter controller from my VMware site?
  phrasing_ops: 4
  slug: microsoft-azure-migrate-vcentercontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VmwareHostController API from Azure Migrate — 2 operation(s) for vmwarehostcontroller.
  name: Azure Migrate Vmware Host Controller API
  phrasing_intents:
  - id: VmwareHostController_ListByVmwareSite
    intent: List hosts in a VMware site
    question: Which VMware hosts are registered in my VMware site?
  - id: VmwareHostController_Get
    intent: Get a VMware host
    question: What are the details of one VMware host in my site?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-vmwarehostcontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VmwareOperationsStatus API from Azure Migrate — 1 operation(s) for vmwareoperationsstatus.
  name: Azure Migrate Vmware Operations Status API
  phrasing_intents:
  - id: VmwareOperationsStatus_GetVmwareOperationStatus
    intent: Get a VMware migration operation's status
    question: Has my VMware migration operation finished?
  phrasing_ops: 1
  slug: microsoft-azure-migrate-vmwareoperationsstatus-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VmwarePropertiesController API from Azure Migrate — 4 operation(s) for vmwarepropertiescontroller.
  name: Azure Migrate Vmware Properties Controller API
  phrasing_intents:
  - id: VmwarePropertiesController_UpdateDependencyMapStatus
    intent: Enable or disable the dependency map for VMware machines
    question: How do I turn on the dependency map for machines in a VMware site?
  - id: VmwarePropertiesController_UpdateProperties
    intent: Update VMware machine properties
    question: How do I update the properties of machines discovered in a VMware site?
  - id: VmwarePropertiesController_UpdateRunAsAccount
    intent: Associate a run-as account with VMware machines
    question: How do I associate a run-as account with machines in a VMware site?
  - id: VmwarePropertiesController_UpdateTags
    intent: Update tags on VMware machines
    question: How do I tag machines discovered in a VMware site?
  phrasing_ops: 4
  slug: microsoft-azure-migrate-vmwarepropertiescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VmwareSoftwareInventoriesController API from Azure Migrate — 2 operation(s) for vmwaresoftwareinventoriescontroller.
  name: Azure Migrate Vmware Software Inventories Controller API
  phrasing_intents:
  - id: VmwareSoftwareInventoriesController_GetMachineSoftwareInventory
    intent: Get a VMware machine's software inventory
    question: Which roles and installed applications does a discovered VMware machine have?
  - id: VmwareSoftwareInventoriesController_ListByMachineResource
    intent: List software inventories for a machine
    question: What software inventories exist for a VMware machine?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-vmwaresoftwareinventoriescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WebAppDiscoverySiteDataSourcesController API from Azure Migrate — 2 operation(s) for webappdiscoverysitedatasourcescontroller.
  name: Azure Migrate Web App Discovery Site Data Sources Controller API
  phrasing_intents:
  - id: WebAppDiscoverySiteDataSourcesController_ListByWebAppSite
    intent: List data sources discovered for a web app site
    question: Which data sources were discovered for my web app site?
  - id: WebAppDiscoverySiteDataSourcesController_Get
    intent: Get a web app discovery data source
    question: What data source is a discovered web app site using?
  - id: WebAppDiscoverySiteDataSourcesController_Create
    intent: Create or update a discovered data source for a web app site
    question: How do I add a discovered data source to a web app site?
  - id: WebAppDiscoverySiteDataSourcesController_Delete
    intent: Delete a discovered data source for a web app site
    question: How do I remove a discovered data source from a web app site?
  phrasing_ops: 4
  slug: microsoft-azure-migrate-webappdiscoverysitedatasourcescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WebAppExtendedMachinesController API from Azure Migrate — 2 operation(s) for webappextendedmachinescontroller.
  name: Azure Migrate Web App Extended Machines Controller API
  phrasing_intents:
  - id: WebAppExtendedMachinesController_ListByWebAppSite
    intent: List extended machines on a web app site
    question: Which extended machines are discovered on my Azure Migrate web app site?
  - id: WebAppExtendedMachinesController_Get
    intent: Get an extended machine on a web app site
    question: How do I look up one extended machine on a web app site?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-webappextendedmachinescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WebApplicationsController API from Azure Migrate — 1 operation(s) for webapplicationscontroller.
  name: Azure Migrate Web Applications Controller API
  phrasing_intents:
  - id: WebApplicationsController_ListByWebAppSite
    intent: List web applications on an IIS app site
    question: Which IIS web applications run on an IIS app site within my Azure Migrate discovery site?
  phrasing_ops: 1
  slug: microsoft-azure-migrate-webapplicationscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WebAppPropertiesController API from Azure Migrate — 1 operation(s) for webapppropertiescontroller.
  name: Azure Migrate Web App Properties Controller API
  phrasing_intents:
  - id: WebAppPropertiesController_UpdateProperties
    intent: Update web app properties in a site
    question: How do I change the properties of web apps in an Azure Migrate site?
  phrasing_ops: 1
  slug: microsoft-azure-migrate-webapppropertiescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WebAppRunAsAccountsController API from Azure Migrate — 2 operation(s) for webapprunasaccountscontroller.
  name: Azure Migrate Web App Run As Accounts Controller API
  phrasing_intents:
  - id: WebAppRunAsAccountsController_ListByWebAppSite
    intent: List run-as accounts for a web app
    question: Which run-as accounts are configured on my web app site?
  - id: WebAppRunAsAccountsController_Get
    intent: Get a run-as account on a web app
    question: What are the details of one run-as account on my web app?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-webapprunasaccountscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WebAppSitesController API from Azure Migrate — 6 operation(s) for webappsitescontroller.
  name: Azure Migrate Web App Sites Controller API
  phrasing_intents:
  - id: WebAppSitesController_ListByMasterSite
    intent: List web app sites in an OffAzure master site
    question: Which web apps are discovered in my OffAzure master site?
  - id: WebAppSitesController_Get
    intent: Get one web app site
    question: What are the details of a specific web app site?
  - id: WebAppSitesController_Create
    intent: Create a web app site
    question: How do I add a new web app site to an OffAzure master site?
  - id: WebAppSitesController_Update
    intent: Update an existing web app site
    question: Can I change the properties of a web app site I already created?
  - id: WebAppSitesController_Delete
    intent: Delete a web app site
    question: Can I remove a discovered web app site from a master site?
  - id: WebAppSitesController_ErrorSummary
    intent: Get error summary for a web app site
    question: What errors were reported for a web app site?
  - id: WebAppSitesController_ExportInventory
    intent: Export a web app site's inventory
    question: Can I generate a report of every web app site in an OffAzure discovery site?
  - id: WebAppSitesController_Refresh
    intent: Refresh a web app site
    question: Can I force a web app site to refresh its discovery?
  phrasing_ops: 9
  slug: microsoft-azure-migrate-webappsitescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Events Controller API from Azure Migrate — 2 operation(s) for events controller.
  name: Azure Migrate Events Controller API
  phrasing_intents:
  - id: EventsController_ListEvents
    intent: List migration events in a project
    question: What migration events have happened in my Azure Migrate project?
  - id: EventsController_GetEvent
    intent: Get one migration event
    question: What details are recorded for a specific migration event?
  - id: EventsController_Delete
    intent: Delete a migration event
    question: How do I remove a migration event from a project?
  phrasing_ops: 3
  slug: microsoft-azure-migrate-events-controller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The MachinesController API from Azure Migrate — 6 operation(s) for machinescontroller.
  name: Azure Migrate Machines Controller API
  phrasing_intents:
  - id: MachinesController_ListByVmwareSite
    intent: List machines in a VMware site
    question: Which VMs were discovered in my VMware site?
  - id: MachinesController_Get
    intent: Get a machine in a VMware site
    question: What are the details of one machine in my VMware site?
  - id: MachinesController_Update
    intent: Update a machine in a VMware site
    question: Can I rename a machine discovered in a VMware site?
  - id: MachinesController_Start
    intent: Start a machine in a VMware site
    question: How do I power on a discovered VM in a VMware site?
  - id: MachinesController_Stop
    intent: Stop a machine in a VMware site
    question: Can I shut down a discovered VM in a VMware site?
  - id: MachinesController_ListMachines
    intent: List machines in an Azure Migrate project
    question: What machines are in my Azure Migrate project?
  - id: MachinesController_GetMachine
    intent: Get a machine in an Azure Migrate project
    question: What are the details of one machine in my Migrate project?
  phrasing_ops: 7
  slug: microsoft-azure-migrate-machinescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Operations API from Azure Migrate — 2 operation(s) for operations.
  name: Azure Migrate Operations API
  phrasing_intents:
  - id: Operations_List
    intent: List Azure Migrate provider operations
    question: Which operations does the Azure Migrate resource provider support?
  - id: Operations_List
    intent: List available provider operations
    question: What operations does the Microsoft.OffAzure provider support?
  phrasing_ops: 2
  slug: microsoft-azure-migrate-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateEndpointConnectionController API from Azure Migrate — 4 operation(s) for privateendpointconnectioncontroller.
  name: Azure Migrate Private Endpoint Connection Controller API
  phrasing_intents:
  - id: PrivateEndpointConnectionController_ListByMasterSite
    intent: List private endpoint connections on an OffAzure master site
    question: Which private endpoint connections are attached to my OffAzure master site?
  - id: PrivateEndpointConnectionController_Get
    intent: Get an OffAzure master site private endpoint connection
    question: How do I view one private endpoint connection on an OffAzure master site?
  - id: PrivateEndpointConnectionController_Create
    intent: Create a private link connection to a site
    question: How do I attach a private endpoint to an Azure Migrate master site?
  - id: PrivateEndpointConnectionController_Delete
    intent: Delete an OffAzure master site private endpoint connection
    question: How do I remove a private endpoint connection from an OffAzure master site?
  - id: PrivateEndpointConnectionsController_GetPrivateEndpointConnections
    intent: List private endpoint connections on a migrate project
    question: Which private endpoint connections exist under my Azure Migrate project?
  - id: PrivateEndpointConnectionController_GetPrivateEndpointConnection
    intent: Get a private endpoint connection on a migrate project
    question: How do I view one private endpoint connection on my Azure Migrate project?
  - id: PrivateEndpointConnectionController_PutPrivateEndpointConnection
    intent: Create or update a private endpoint on a migrate project
    question: How do I create a private endpoint connection on my Azure Migrate project?
  - id: PrivateEndpointConnectionController_DeletePrivateEndpointConnection
    intent: Delete a private endpoint on a migrate project
    question: How do I remove a private endpoint connection from my Azure Migrate project?
  phrasing_ops: 8
  slug: microsoft-azure-migrate-privateendpointconnectioncontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WebServersController API from Azure Migrate — 3 operation(s) for webserverscontroller.
  name: Azure Migrate Web Servers Controller API
  phrasing_intents:
  - id: WebServersController_ListByWebAppSite
    intent: List web servers discovered for a web app site
    question: Which web servers were discovered for a web app site in my Azure Migrate project?
  - id: WebServersController_ListWebServers
    intent: List web servers in an Azure Migrate project
    question: What web servers have been discovered in my Azure Migrate project?
  - id: WebServersController_GetWebServer
    intent: Get a web server in an Azure Migrate project
    question: What details are stored for one web server in my Azure Migrate project?
  phrasing_ops: 3
  slug: microsoft-azure-migrate-webserverscontroller-api
artifact_total: 239
collections:
- collection_type: open
  name: Azure Migrate REST Operations API
  slug: open-microsoft-azure-migrate-operations-api
- collection_type: open
  name: Azure Migrate REST Operations Projects API
  slug: open-microsoft-azure-migrate-projects-api
- collection_type: open
  name: Azure Migrate REST API
  slug: open-microsoft-azure-migrate
common:
- group: other
  href: https://artifacts.apis.io/microsoft-azure-migrate/capabilities/microsoft-azure-migrate-capability-edges.yml
  title: Azure Migrate Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-azure-migrate-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-migrate/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-migrate/well-known/microsoft-azure-migrate-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-migrate-www-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-migrate/well-known/microsoft-azure-migrate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-azure-migrate-well-known.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-migrate/rules/microsoft-azure-migrate-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-migrate-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-migrate/json-ld/microsoft-azure-migrate-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-azure-migrate-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-azure-migrate/vocabulary/microsoft-azure-migrate-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-azure-migrate-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-migrate/data-model/microsoft-azure-migrate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-azure-migrate-data-model.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-migrate/conventions/microsoft-azure-migrate-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-azure-migrate-conventions.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-migrate/lifecycle/microsoft-azure-migrate-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-azure-migrate-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-migrate/errors/microsoft-azure-migrate-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-migrate-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-migrate/conformance/microsoft-azure-migrate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-azure-migrate-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-migrate/llms/microsoft-azure-migrate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-azure-migrate-llms.txt
- group: other
  href: https://artifacts.apis.io/microsoft-azure-migrate/hosts/microsoft-azure-migrate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-azure-migrate-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-migrate/vendors/microsoft-azure-migrate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-azure-migrate-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-migrate/packages/microsoft-azure-migrate-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-azure-migrate-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: company
  title: ''
  type: Blog
  url: https://azure.microsoft.com/en-us/blog/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/azure-migrate/overview
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-migrate/plans/microsoft-azure-migrate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-azure-migrate-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-migrate/rate-limits/microsoft-azure-migrate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-azure-migrate-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-migrate/finops/microsoft-azure-migrate-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-azure-migrate-finops.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-migrate/agentic-access/microsoft-azure-migrate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-azure-migrate-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-migrate/security/microsoft-azure-migrate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-azure-migrate-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-migrate/authentication/microsoft-azure-migrate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-azure-migrate-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-migrate/scopes/microsoft-azure-migrate-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-azure-migrate-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/migrate/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/migrate/migrate-services-overview
- group: auth
  title: ''
  type: Authentication
  url: https://learn.microsoft.com/en-us/azure/active-directory/develop/v2-oauth2-auth-code-flow
- group: build
  title: ''
  type: SDKs
  url: https://learn.microsoft.com/en-us/azure/developer/
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/azure-migrate/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.azure.com/
- group: operate
  title: ''
  type: Support
  url: https://azure.microsoft.com/en-us/support/options/
- group: operate
  title: ''
  type: ChangeLog
  url: https://learn.microsoft.com/en-us/azure/migrate/whats-new
- group: commercial
  title: ''
  type: TermsOfService
  url: https://azure.microsoft.com/en-us/support/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Azure
- group: company
  title: ''
  type: Website
  url: https://azure.microsoft.com/en-us/products/azure-migrate
- group: start
  title: ''
  type: Login
  url: https://portal.azure.com
- group: start
  title: ''
  type: Signup
  url: https://azure.microsoft.com/en-us/free
- group: agent
  title: ''
  type: LlmsText
  url: https://portal.azure.com/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://learn.microsoft.com/en-us/rest/api/migrate/
created: '2026-03-13'
description: Azure Migrate provides a unified platform for discovering, assessing, and migrating on-premises servers, infrastructure, applications, databases, and data to Azure. Its REST APIs enable programmatic management of migration projects, discovery, assessment, and replication workflows for VMs, databases, and web apps.
finops:
- has_sources: true
  method: derived
  name: Azure Migrate Finops
  primary_unit: ''
  service_category: ''
  slug: microsoft-azure-migrate-finops
  template: true
image: https://azure.microsoft.com/svghandler/azure-migrate/
json_schemas:
- name: AKSAssessmentListResult
  property_count: 2
  slug: microsoft-azure-migrate-aksassessment-list-result
- name: AKSAssessmentOptionsListResult
  property_count: 2
  slug: microsoft-azure-migrate-aksassessment-options-list-result
- name: AKSAssessmentOptions
  property_count: 2
  slug: microsoft-azure-migrate-aksassessment-options
- name: AKSAssessment
  property_count: 2
  slug: microsoft-azure-migrate-aksassessment
- name: AKSClusterListResult
  property_count: 2
  slug: microsoft-azure-migrate-akscluster-list-result
- name: AKSCluster
  property_count: 2
  slug: microsoft-azure-migrate-akscluster
- name: AKSCostDetailListResult
  property_count: 2
  slug: microsoft-azure-migrate-akscost-detail-list-result
- name: AKSSummaryListResult
  property_count: 2
  slug: microsoft-azure-migrate-akssummary-list-result
- name: AKSSummary
  property_count: 2
  slug: microsoft-azure-migrate-akssummary
- name: AssessedMachineListResult
  property_count: 2
  slug: microsoft-azure-migrate-assessed-machine-list-result
- name: AssessedMachine
  property_count: 1
  slug: microsoft-azure-migrate-assessed-machine
- name: AssessedSqlDatabaseV2ListResult
  property_count: 2
  slug: microsoft-azure-migrate-assessed-sql-database-v2-list-result
- name: AssessedSqlDatabaseV2
  property_count: 1
  slug: microsoft-azure-migrate-assessed-sql-database-v2
- name: AssessedSqlInstanceV2ListResult
  property_count: 2
  slug: microsoft-azure-migrate-assessed-sql-instance-v2-list-result
- name: AssessedSqlInstanceV2
  property_count: 1
  slug: microsoft-azure-migrate-assessed-sql-instance-v2
- name: AssessedSqlMachineListResult
  property_count: 2
  slug: microsoft-azure-migrate-assessed-sql-machine-list-result
- name: AssessedSqlMachine
  property_count: 1
  slug: microsoft-azure-migrate-assessed-sql-machine
- name: AssessedSqlRecommendedEntityListResult
  property_count: 2
  slug: microsoft-azure-migrate-assessed-sql-recommended-entity-list-result
- name: AssessedSqlRecommendedEntity
  property_count: 1
  slug: microsoft-azure-migrate-assessed-sql-recommended-entity
- name: AssessedWebAppV2ListResult
  property_count: 2
  slug: microsoft-azure-migrate-assessed-web-app-v2-list-result
- name: AssessedWebAppV2
  property_count: 1
  slug: microsoft-azure-migrate-assessed-web-app-v2
- name: AssessedWebApplicationListResult
  property_count: 2
  slug: microsoft-azure-migrate-assessed-web-application-list-result
- name: AssessedWebApplication
  property_count: 2
  slug: microsoft-azure-migrate-assessed-web-application
- name: AssessmentListResult
  property_count: 2
  slug: microsoft-azure-migrate-assessment-list-result
- name: AssessmentOptionsListResult
  property_count: 2
  slug: microsoft-azure-migrate-assessment-options-list-result
- name: AssessmentOptions
  property_count: 1
  slug: microsoft-azure-migrate-assessment-options
- name: AssessmentProjectListResult
  property_count: 2
  slug: microsoft-azure-migrate-assessment-project-list-result
- name: AssessmentProject
  property_count: 3
  slug: microsoft-azure-migrate-assessment-project
- name: AssessmentProjectSummaryListResult
  property_count: 2
  slug: microsoft-azure-migrate-assessment-project-summary-list-result
- name: AssessmentProjectSummary
  property_count: 1
  slug: microsoft-azure-migrate-assessment-project-summary
- name: AssessmentProjectUpdate
  property_count: 2
  slug: microsoft-azure-migrate-assessment-project-update
- name: Assessment
  property_count: 1
  slug: microsoft-azure-migrate-assessment
- name: AvsAssessedMachineListResult
  property_count: 2
  slug: microsoft-azure-migrate-avs-assessed-machine-list-result
- name: AvsAssessedMachine
  property_count: 1
  slug: microsoft-azure-migrate-avs-assessed-machine
- name: AvsAssessmentListResult
  property_count: 2
  slug: microsoft-azure-migrate-avs-assessment-list-result
- name: AvsAssessmentOptionsListResult
  property_count: 2
  slug: microsoft-azure-migrate-avs-assessment-options-list-result
- name: AvsAssessmentOptions
  property_count: 1
  slug: microsoft-azure-migrate-avs-assessment-options
- name: AvsAssessment
  property_count: 1
  slug: microsoft-azure-migrate-avs-assessment
- name: DatabaseCollection
  property_count: 2
  slug: microsoft-azure-migrate-database-collection
- name: DatabaseInstanceCollection
  property_count: 2
  slug: microsoft-azure-migrate-database-instance-collection
- name: DatabaseInstance
  property_count: 4
  slug: microsoft-azure-migrate-database-instance
- name: Database
  property_count: 4
  slug: microsoft-azure-migrate-database
- name: DependencyMapServiceMapextensionsClientGroupMembersRequest
  property_count: 6
  slug: microsoft-azure-migrate-dependency-map-service-mapextensions-client-group-members-request
- name: DependencyMapServiceMapextensionsExportDependenciesRequest
  property_count: 2
  slug: microsoft-azure-migrate-dependency-map-service-mapextensions-export-dependencies-request
- name: DependencyMapServiceMapextensionsScopeMapRequest
  property_count: 3
  slug: microsoft-azure-migrate-dependency-map-service-mapextensions-scope-map-request
- name: DependencyMapServiceMapextensionsServerGroupMembersRequest
  property_count: 4
  slug: microsoft-azure-migrate-dependency-map-service-mapextensions-server-group-members-request
- name: DependencyMapServiceMapextensionsSingleMachineDetailedMapRequest
  property_count: 4
  slug: microsoft-azure-migrate-dependency-map-service-mapextensions-single-machine-detailed-map-request
- name: DownloadUrl
  property_count: 2
  slug: microsoft-azure-migrate-download-url
- name: GroupListResult
  property_count: 2
  slug: microsoft-azure-migrate-group-list-result
- name: Group
  property_count: 1
  slug: microsoft-azure-migrate-group
- name: HypervClusterListResult
  property_count: 2
  slug: microsoft-azure-migrate-hyperv-cluster-list-result
- name: HypervCluster
  property_count: 1
  slug: microsoft-azure-migrate-hyperv-cluster
- name: HypervCollectorListResult
  property_count: 2
  slug: microsoft-azure-migrate-hyperv-collector-list-result
- name: HypervCollector
  property_count: 1
  slug: microsoft-azure-migrate-hyperv-collector
- name: HypervHostListResult
  property_count: 2
  slug: microsoft-azure-migrate-hyperv-host-list-result
- name: HypervHost
  property_count: 1
  slug: microsoft-azure-migrate-hyperv-host
- name: HypervJobListResult
  property_count: 2
  slug: microsoft-azure-migrate-hyperv-job-list-result
- name: HypervJob
  property_count: 1
  slug: microsoft-azure-migrate-hyperv-job
- name: HypervMachineListResult
  property_count: 2
  slug: microsoft-azure-migrate-hyperv-machine-list-result
- name: HypervMachine
  property_count: 1
  slug: microsoft-azure-migrate-hyperv-machine
- name: HypervMachineUpdate
  property_count: 1
  slug: microsoft-azure-migrate-hyperv-machine-update
- name: HypervRunAsAccountResourceListResult
  property_count: 2
  slug: microsoft-azure-migrate-hyperv-run-as-account-resource-list-result
- name: HypervRunAsAccountResource
  property_count: 1
  slug: microsoft-azure-migrate-hyperv-run-as-account-resource
- name: HypervSiteListResult
  property_count: 2
  slug: microsoft-azure-migrate-hyperv-site-list-result
- name: HypervSiteUsage
  property_count: 4
  slug: microsoft-azure-migrate-hyperv-site-usage
- name: ImportCollectorListResult
  property_count: 2
  slug: microsoft-azure-migrate-import-collector-list-result
- name: ImportCollector
  property_count: 1
  slug: microsoft-azure-migrate-import-collector
- name: MachineListResult
  property_count: 2
  slug: microsoft-azure-migrate-machine-list-result
- name: MachineMetadataCollection
  property_count: 1
  slug: microsoft-azure-migrate-machine-metadata-collection
- name: Machine
  property_count: 1
  slug: microsoft-azure-migrate-machine
- name: MigrateProject
  property_count: 7
  slug: microsoft-azure-migrate-migrate-project
- name: Object
  property_count: 0
  slug: microsoft-azure-migrate-object
- name: OperationList
  property_count: 2
  slug: microsoft-azure-migrate-operation-list
- name: OperationStatus
  property_count: 7
  slug: microsoft-azure-migrate-operation-status
- name: PrivateEndpointConnectionListResult
  property_count: 2
  slug: microsoft-azure-migrate-private-endpoint-connection-list-result
- name: PrivateEndpointConnectionProxyCollection
  property_count: 2
  slug: microsoft-azure-migrate-private-endpoint-connection-proxy-collection
- name: PrivateEndpointConnectionProxy
  property_count: 6
  slug: microsoft-azure-migrate-private-endpoint-connection-proxy
- name: PrivateEndpointConnection
  property_count: 1
  slug: microsoft-azure-migrate-private-endpoint-connection
- name: PrivateLinkResourceCollection
  property_count: 2
  slug: microsoft-azure-migrate-private-link-resource-collection
- name: PrivateLinkResourceListResult
  property_count: 2
  slug: microsoft-azure-migrate-private-link-resource-list-result
- name: PrivateLinkResource
  property_count: 4
  slug: microsoft-azure-migrate-private-link-resource
- name: ProjectResultList
  property_count: 2
  slug: microsoft-azure-migrate-project-result-list
- name: RefreshSummaryInput
  property_count: 1
  slug: microsoft-azure-migrate-refresh-summary-input
- name: RefreshSummaryResult
  property_count: 1
  slug: microsoft-azure-migrate-refresh-summary-result
- name: RegisterToolInput
  property_count: 1
  slug: microsoft-azure-migrate-register-tool-input
- name: RegistrationDetailsInput
  property_count: 2
  slug: microsoft-azure-migrate-registration-details-input
- name: RegistrationResult
  property_count: 1
  slug: microsoft-azure-migrate-registration-result
- name: ServerCollectorListResult
  property_count: 2
  slug: microsoft-azure-migrate-server-collector-list-result
- name: ServerCollector
  property_count: 1
  slug: microsoft-azure-migrate-server-collector
- name: SolutionConfig
  property_count: 1
  slug: microsoft-azure-migrate-solution-config
- name: Solution
  property_count: 5
  slug: microsoft-azure-migrate-solution
- name: SolutionsCollection
  property_count: 2
  slug: microsoft-azure-migrate-solutions-collection
- name: SqlAssessmentOptionsListResult
  property_count: 2
  slug: microsoft-azure-migrate-sql-assessment-options-list-result
- name: SqlAssessmentOptions
  property_count: 1
  slug: microsoft-azure-migrate-sql-assessment-options
- name: SqlAssessmentV2ListResult
  property_count: 2
  slug: microsoft-azure-migrate-sql-assessment-v2-list-result
- name: SqlAssessmentV2
  property_count: 1
  slug: microsoft-azure-migrate-sql-assessment-v2
- name: SqlAssessmentV2SummaryListResult
  property_count: 2
  slug: microsoft-azure-migrate-sql-assessment-v2-summary-list-result
- name: SqlAssessmentV2Summary
  property_count: 1
  slug: microsoft-azure-migrate-sql-assessment-v2-summary
- name: SqlCollectorListResult
  property_count: 2
  slug: microsoft-azure-migrate-sql-collector-list-result
- name: SqlCollector
  property_count: 1
  slug: microsoft-azure-migrate-sql-collector
- name: UpdateGroupBody
  property_count: 2
  slug: microsoft-azure-migrate-update-group-body
- name: UpdateMachineDepMapStatus
  property_count: 1
  slug: microsoft-azure-migrate-update-machine-dep-map-status
- name: VirtualDesktopUserCollection
  property_count: 2
  slug: microsoft-azure-migrate-virtual-desktop-user-collection
- name: VirtualDesktopUser
  property_count: 4
  slug: microsoft-azure-migrate-virtual-desktop-user
- name: VmwareCollectorListResult
  property_count: 2
  slug: microsoft-azure-migrate-vmware-collector-list-result
- name: VmwareCollector
  property_count: 1
  slug: microsoft-azure-migrate-vmware-collector
- name: VmwareJobListResult
  property_count: 2
  slug: microsoft-azure-migrate-vmware-job-list-result
- name: VmwareJob
  property_count: 1
  slug: microsoft-azure-migrate-vmware-job
- name: WebAppAssessmentOptionsListResult
  property_count: 2
  slug: microsoft-azure-migrate-web-app-assessment-options-list-result
- name: WebAppAssessmentOptions
  property_count: 1
  slug: microsoft-azure-migrate-web-app-assessment-options
- name: WebAppAssessmentV2ListResult
  property_count: 2
  slug: microsoft-azure-migrate-web-app-assessment-v2-list-result
- name: WebAppAssessmentV2
  property_count: 1
  slug: microsoft-azure-migrate-web-app-assessment-v2
- name: WebAppAssessmentV2SummaryListResult
  property_count: 2
  slug: microsoft-azure-migrate-web-app-assessment-v2-summary-list-result
- name: WebAppAssessmentV2Summary
  property_count: 1
  slug: microsoft-azure-migrate-web-app-assessment-v2-summary
- name: WebAppCollectorListResult
  property_count: 2
  slug: microsoft-azure-migrate-web-app-collector-list-result
- name: WebAppCollector
  property_count: 1
  slug: microsoft-azure-migrate-web-app-collector
- name: WebAppServicePlanV2ListResult
  property_count: 2
  slug: microsoft-azure-migrate-web-app-service-plan-v2-list-result
- name: WebAppServicePlanV2
  property_count: 1
  slug: microsoft-azure-migrate-web-app-service-plan-v2
- name: WebSiteCollection
  property_count: 2
  slug: microsoft-azure-migrate-web-site-collection
- name: WebSite
  property_count: 4
  slug: microsoft-azure-migrate-web-site
jsonld:
- class_count: 5
  name: Microsoft Azure Migrate Context
  property_count: 11
  slug: microsoft-azure-migrate-context
layout: provider
modified: '2026-11-04'
name: Azure Migrate
nav: Providers
network: true
overview: 'Azure Migrate publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 106 APIs, including AKS Assessment Operations API, AKS Cluster Operations API, AKS Cost Detail Operations API, and 103 more. Tagged areas include Cloud Migration, Database Migration, Discovery, Migration, and Replication.


  The Azure Migrate catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Azure Migrate''s developer surface includes engineering blog, authentication, developer portal, documentation, getting-started guide, pricing, support, and 36 more developer resources.'
plans:
- name: Azure Migrate Plans Pricing
  plan_count: 4
  slug: microsoft-azure-migrate-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 4
  name: Azure Migrate Rate Limits
  slug: microsoft-azure-migrate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Azure Migrate API Rules
  rule_count: 63
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 12
  slug: microsoft-azure-migrate-rules
scopes:
- name: Azure Migrate Scopes
  scope_count: 1
  slug: microsoft-azure-migrate-scopes
  summary_line: 1 scope · implicit
score:
  band: exemplar
  composite: 67.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 61.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.27
  coverage:
    artifact_dirs: 38
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 60.9
    developer_ergonomics: 65.7
    discoverability: 89.3
    operational_transparency: 71.4
  previous_composite: 67.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 100
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/microsoft-azure-migrate/microsoft-azure-migrate-2026-06-20T185423.png
security:
- kind: authentication
  name: Azure Migrate Authentication
  slug: microsoft-azure-migrate-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Azure Migrate Domain Security
  slug: microsoft-azure-migrate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: run-vm-assessment
  slug: microsoft-azure-migrate-run-vm-assessment
  url: https://artifacts.apis.io/microsoft-azure-migrate/skills/microsoft-azure-migrate-run-vm-assessment.md
slug: microsoft-azure-migrate
tags:
- Cloud Migration
- Database Migration
- Discovery
- Migration
- Replication
- Server Migration
website: https://azure.microsoft.com/en-us/products/azure-migrate
---
