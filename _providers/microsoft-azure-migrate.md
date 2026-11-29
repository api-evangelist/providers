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
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-11-28'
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
  slug: microsoft-azure-migrate-aksassessmentoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AKSClusterOperations API from Azure Migrate — 2 operation(s) for aksclusteroperations.
  name: Azure Migrate AKS Cluster Operations API
  slug: microsoft-azure-migrate-aksclusteroperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AKSCostDetailOperations API from Azure Migrate — 1 operation(s) for akscostdetailoperations.
  name: Azure Migrate AKS Cost Detail Operations API
  slug: microsoft-azure-migrate-akscostdetailoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AKSOptionsOperations API from Azure Migrate — 2 operation(s) for aksoptionsoperations.
  name: Azure Migrate AKS Options Operations API
  slug: microsoft-azure-migrate-aksoptionsoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AKSSummaryOperations API from Azure Migrate — 2 operation(s) for akssummaryoperations.
  name: Azure Migrate AKS Summary Operations API
  slug: microsoft-azure-migrate-akssummaryoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AssessedMachinesOperations API from Azure Migrate — 2 operation(s) for assessedmachinesoperations.
  name: Azure Migrate Assessed Machines Operations API
  slug: microsoft-azure-migrate-assessedmachinesoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AssessedSqlDatabaseV2Operations API from Azure Migrate — 2 operation(s) for assessedsqldatabasev2operations.
  name: Azure Migrate Assessed Sql Database V2Operations API
  slug: microsoft-azure-migrate-assessedsqldatabasev2operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AssessedSqlInstanceV2Operations API from Azure Migrate — 2 operation(s) for assessedsqlinstancev2operations.
  name: Azure Migrate Assessed Sql Instance V2Operations API
  slug: microsoft-azure-migrate-assessedsqlinstancev2operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AssessedSqlMachinesOperations API from Azure Migrate — 2 operation(s) for assessedsqlmachinesoperations.
  name: Azure Migrate Assessed Sql Machines Operations API
  slug: microsoft-azure-migrate-assessedsqlmachinesoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AssessedSqlRecommendedEntityOperations API from Azure Migrate — 2 operation(s) for assessedsqlrecommendedentityoperations.
  name: Azure Migrate Assessed Sql Recommended Entity Operations API
  slug: microsoft-azure-migrate-assessedsqlrecommendedentityoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AssessedWebApplicationOperations API from Azure Migrate — 2 operation(s) for assessedwebapplicationoperations.
  name: Azure Migrate Assessed Web Application Operations API
  slug: microsoft-azure-migrate-assessedwebapplicationoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AssessedWebAppV2Operations API from Azure Migrate — 2 operation(s) for assessedwebappv2operations.
  name: Azure Migrate Assessed Web App V2Operations API
  slug: microsoft-azure-migrate-assessedwebappv2operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AssessmentOptionsOperations API from Azure Migrate — 2 operation(s) for assessmentoptionsoperations.
  name: Azure Migrate Assessment Options Operations API
  slug: microsoft-azure-migrate-assessmentoptionsoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AssessmentProjectsOperations API from Azure Migrate — 3 operation(s) for assessmentprojectsoperations.
  name: Azure Migrate Assessment Projects Operations API
  slug: microsoft-azure-migrate-assessmentprojectsoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AssessmentProjectSummaryOperations API from Azure Migrate — 2 operation(s) for assessmentprojectsummaryoperations.
  name: Azure Migrate Assessment Project Summary Operations API
  slug: microsoft-azure-migrate-assessmentprojectsummaryoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AssessmentsOperations API from Azure Migrate — 3 operation(s) for assessmentsoperations.
  name: Azure Migrate Assessments Operations API
  slug: microsoft-azure-migrate-assessmentsoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AvsAssessedMachinesOperations API from Azure Migrate — 2 operation(s) for avsassessedmachinesoperations.
  name: Azure Migrate Avs Assessed Machines Operations API
  slug: microsoft-azure-migrate-avsassessedmachinesoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AvsAssessmentOptionsOperations API from Azure Migrate — 2 operation(s) for avsassessmentoptionsoperations.
  name: Azure Migrate Avs Assessment Options Operations API
  slug: microsoft-azure-migrate-avsassessmentoptionsoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AvsAssessmentsOperations API from Azure Migrate — 3 operation(s) for avsassessmentsoperations.
  name: Azure Migrate Avs Assessments Operations API
  slug: microsoft-azure-migrate-avsassessmentsoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DatabaseInstancesController API from Azure Migrate — 2 operation(s) for databaseinstancescontroller.
  name: Azure Migrate Database Instances Controller API
  slug: microsoft-azure-migrate-databaseinstancescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DatabasesController API from Azure Migrate — 2 operation(s) for databasescontroller.
  name: Azure Migrate Databases Controller API
  slug: microsoft-azure-migrate-databasescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The GroupsOperations API from Azure Migrate — 3 operation(s) for groupsoperations.
  name: Azure Migrate Groups Operations API
  slug: microsoft-azure-migrate-groupsoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The HypervCollectorsOperations API from Azure Migrate — 2 operation(s) for hypervcollectorsoperations.
  name: Azure Migrate Hyperv Collectors Operations API
  slug: microsoft-azure-migrate-hypervcollectorsoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ImportCollectorsOperations API from Azure Migrate — 2 operation(s) for importcollectorsoperations.
  name: Azure Migrate Import Collectors Operations API
  slug: microsoft-azure-migrate-importcollectorsoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The MachinesOperations API from Azure Migrate — 2 operation(s) for machinesoperations.
  name: Azure Migrate Machines Operations API
  slug: microsoft-azure-migrate-machinesoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The MigrateProjectsController API from Azure Migrate — 4 operation(s) for migrateprojectscontroller.
  name: Azure Migrate Migrate Projects Controller API
  slug: microsoft-azure-migrate-migrateprojectscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateEndpointConnectionOperations API from Azure Migrate — 2 operation(s) for privateendpointconnectionoperations.
  name: Azure Migrate Private Endpoint Connection Operations API
  slug: microsoft-azure-migrate-privateendpointconnectionoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateEndpointConnectionProxyController API from Azure Migrate — 3 operation(s) for privateendpointconnectionproxycontroller.
  name: Azure Migrate Private Endpoint Connection Proxy Controller API
  slug: microsoft-azure-migrate-privateendpointconnectionproxycontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateLinkResourceController API from Azure Migrate — 2 operation(s) for privatelinkresourcecontroller.
  name: Azure Migrate Private Link Resource Controller API
  slug: microsoft-azure-migrate-privatelinkresourcecontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateLinkResourceOperations API from Azure Migrate — 2 operation(s) for privatelinkresourceoperations.
  name: Azure Migrate Private Link Resource Operations API
  slug: microsoft-azure-migrate-privatelinkresourceoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServerCollectorsOperations API from Azure Migrate — 2 operation(s) for servercollectorsoperations.
  name: Azure Migrate Server Collectors Operations API
  slug: microsoft-azure-migrate-servercollectorsoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SolutionsController API from Azure Migrate — 4 operation(s) for solutionscontroller.
  name: Azure Migrate Solutions Controller API
  slug: microsoft-azure-migrate-solutionscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlAssessmentOptionsOperations API from Azure Migrate — 2 operation(s) for sqlassessmentoptionsoperations.
  name: Azure Migrate Sql Assessment Options Operations API
  slug: microsoft-azure-migrate-sqlassessmentoptionsoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlAssessmentV2Operations API from Azure Migrate — 3 operation(s) for sqlassessmentv2operations.
  name: Azure Migrate Sql Assessment V2Operations API
  slug: microsoft-azure-migrate-sqlassessmentv2operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlAssessmentV2SummaryOperations API from Azure Migrate — 2 operation(s) for sqlassessmentv2summaryoperations.
  name: Azure Migrate Sql Assessment V2Summary Operations API
  slug: microsoft-azure-migrate-sqlassessmentv2summaryoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlCollectorOperations API from Azure Migrate — 2 operation(s) for sqlcollectoroperations.
  name: Azure Migrate Sql Collector Operations API
  slug: microsoft-azure-migrate-sqlcollectoroperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Subscriptions API from Azure Migrate — 2 operation(s) for subscriptions.
  name: Azure Migrate Subscriptions API
  slug: microsoft-azure-migrate-subscriptions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualDesktopUserController API from Azure Migrate — 2 operation(s) for virtualdesktopusercontroller.
  name: Azure Migrate Virtual Desktop User Controller API
  slug: microsoft-azure-migrate-virtualdesktopusercontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VmwareCollectorsOperations API from Azure Migrate — 2 operation(s) for vmwarecollectorsoperations.
  name: Azure Migrate Vmware Collectors Operations API
  slug: microsoft-azure-migrate-vmwarecollectorsoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WebAppAssessmentOptionsOperations API from Azure Migrate — 2 operation(s) for webappassessmentoptionsoperations.
  name: Azure Migrate Web App Assessment Options Operations API
  slug: microsoft-azure-migrate-webappassessmentoptionsoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WebAppAssessmentV2Operations API from Azure Migrate — 3 operation(s) for webappassessmentv2operations.
  name: Azure Migrate Web App Assessment V2Operations API
  slug: microsoft-azure-migrate-webappassessmentv2operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WebAppAssessmentV2SummaryOperations API from Azure Migrate — 2 operation(s) for webappassessmentv2summaryoperations.
  name: Azure Migrate Web App Assessment V2Summary Operations API
  slug: microsoft-azure-migrate-webappassessmentv2summaryoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WebAppCollectorOperations API from Azure Migrate — 2 operation(s) for webappcollectoroperations.
  name: Azure Migrate Web App Collector Operations API
  slug: microsoft-azure-migrate-webappcollectoroperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WebAppServicePlanV2Operations API from Azure Migrate — 2 operation(s) for webappserviceplanv2operations.
  name: Azure Migrate Web App Service Plan V2Operations API
  slug: microsoft-azure-migrate-webappserviceplanv2operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WebSitesController API from Azure Migrate — 2 operation(s) for websitescontroller.
  name: Azure Migrate Web Sites Controller API
  slug: microsoft-azure-migrate-websitescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DependencyMapController API from Azure Migrate — 5 operation(s) for dependencymapcontroller.
  name: Azure Migrate Dependency Map Controller API
  slug: microsoft-azure-migrate-dependencymapcontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The HypervClusterController API from Azure Migrate — 2 operation(s) for hypervclustercontroller.
  name: Azure Migrate Hyperv Cluster Controller API
  slug: microsoft-azure-migrate-hypervclustercontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The HypervDependencyMapController API from Azure Migrate — 6 operation(s) for hypervdependencymapcontroller.
  name: Azure Migrate Hyperv Dependency Map Controller API
  slug: microsoft-azure-migrate-hypervdependencymapcontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The HypervHostController API from Azure Migrate — 2 operation(s) for hypervhostcontroller.
  name: Azure Migrate Hyperv Host Controller API
  slug: microsoft-azure-migrate-hypervhostcontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The HypervJobs API from Azure Migrate — 2 operation(s) for hypervjobs.
  name: Azure Migrate Hyperv Jobs API
  slug: microsoft-azure-migrate-hypervjobs-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The HypervJobsController API from Azure Migrate — 2 operation(s) for hypervjobscontroller.
  name: Azure Migrate Hyperv Jobs Controller API
  slug: microsoft-azure-migrate-hypervjobscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The HypervMachinesController API from Azure Migrate — 3 operation(s) for hypervmachinescontroller.
  name: Azure Migrate Hyperv Machines Controller API
  slug: microsoft-azure-migrate-hypervmachinescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The HypervOperationsStatusController API from Azure Migrate — 1 operation(s) for hypervoperationsstatuscontroller.
  name: Azure Migrate Hyperv Operations Status Controller API
  slug: microsoft-azure-migrate-hypervoperationsstatuscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The HypervRunAsAccountsController API from Azure Migrate — 2 operation(s) for hypervrunasaccountscontroller.
  name: Azure Migrate Hyperv Run As Accounts Controller API
  slug: microsoft-azure-migrate-hypervrunasaccountscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The HypervSites API from Azure Migrate — 2 operation(s) for hypervsites.
  name: Azure Migrate Hyperv Sites API
  slug: microsoft-azure-migrate-hypervsites-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The HypervSitesController API from Azure Migrate — 7 operation(s) for hypervsitescontroller.
  name: Azure Migrate Hyperv Sites Controller API
  slug: microsoft-azure-migrate-hypervsitescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The HypervSoftwareInventoriesController API from Azure Migrate — 2 operation(s) for hypervsoftwareinventoriescontroller.
  name: Azure Migrate Hyperv Software Inventories Controller API
  slug: microsoft-azure-migrate-hypervsoftwareinventoriescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The IisWebApplicationsController API from Azure Migrate — 2 operation(s) for iiswebapplicationscontroller.
  name: Azure Migrate Iis Web Applications Controller API
  slug: microsoft-azure-migrate-iiswebapplicationscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The IisWebServersController API from Azure Migrate — 2 operation(s) for iiswebserverscontroller.
  name: Azure Migrate Iis Web Servers Controller API
  slug: microsoft-azure-migrate-iiswebserverscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ImportJobsController API from Azure Migrate — 8 operation(s) for importjobscontroller.
  name: Azure Migrate Import Jobs Controller API
  slug: microsoft-azure-migrate-importjobscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ImportMachinesController API from Azure Migrate — 2 operation(s) for importmachinescontroller.
  name: Azure Migrate Import Machines Controller API
  slug: microsoft-azure-migrate-importmachinescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ImportSitesController API from Azure Migrate — 6 operation(s) for importsitescontroller.
  name: Azure Migrate Import Sites Controller API
  slug: microsoft-azure-migrate-importsitescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The MasterSitesController API from Azure Migrate — 4 operation(s) for mastersitescontroller.
  name: Azure Migrate Master Sites Controller API
  slug: microsoft-azure-migrate-mastersitescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The MasterSitesOperationsStatusController API from Azure Migrate — 1 operation(s) for mastersitesoperationsstatuscontroller.
  name: Azure Migrate Master Sites Operations Status Controller API
  slug: microsoft-azure-migrate-mastersitesoperationsstatuscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateLinkResourcesController API from Azure Migrate — 2 operation(s) for privatelinkresourcescontroller.
  name: Azure Migrate Private Link Resources Controller API
  slug: microsoft-azure-migrate-privatelinkresourcescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The RunAsAccountsController API from Azure Migrate — 2 operation(s) for runasaccountscontroller.
  name: Azure Migrate Run As Accounts Controller API
  slug: microsoft-azure-migrate-runasaccountscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServerDependencyMapController API from Azure Migrate — 5 operation(s) for serverdependencymapcontroller.
  name: Azure Migrate Server Dependency Map Controller API
  slug: microsoft-azure-migrate-serverdependencymapcontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServerJobsController API from Azure Migrate — 2 operation(s) for serverjobscontroller.
  name: Azure Migrate Server Jobs Controller API
  slug: microsoft-azure-migrate-serverjobscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServerOperationsStatusController API from Azure Migrate — 1 operation(s) for serveroperationsstatuscontroller.
  name: Azure Migrate Server Operations Status Controller API
  slug: microsoft-azure-migrate-serveroperationsstatuscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServerRunAsAccountsController API from Azure Migrate — 2 operation(s) for serverrunasaccountscontroller.
  name: Azure Migrate Server Run As Accounts Controller API
  slug: microsoft-azure-migrate-serverrunasaccountscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServersController API from Azure Migrate — 2 operation(s) for serverscontroller.
  name: Azure Migrate Servers Controller API
  slug: microsoft-azure-migrate-serverscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServerSitesController API from Azure Migrate — 12 operation(s) for serversitescontroller.
  name: Azure Migrate Server Sites Controller API
  slug: microsoft-azure-migrate-serversitescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServerSoftwareInventoriesController API from Azure Migrate — 2 operation(s) for serversoftwareinventoriescontroller.
  name: Azure Migrate Server Software Inventories Controller API
  slug: microsoft-azure-migrate-serversoftwareinventoriescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SitesController API from Azure Migrate — 10 operation(s) for sitescontroller.
  name: Azure Migrate Sites Controller API
  slug: microsoft-azure-migrate-sitescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlAvailabilityGroupsController API from Azure Migrate — 2 operation(s) for sqlavailabilitygroupscontroller.
  name: Azure Migrate Sql Availability Groups Controller API
  slug: microsoft-azure-migrate-sqlavailabilitygroupscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlDatabasesController API from Azure Migrate — 2 operation(s) for sqldatabasescontroller.
  name: Azure Migrate Sql Databases Controller API
  slug: microsoft-azure-migrate-sqldatabasescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlDiscoverySiteDataSourceController API from Azure Migrate — 2 operation(s) for sqldiscoverysitedatasourcecontroller.
  name: Azure Migrate Sql Discovery Site Data Source Controller API
  slug: microsoft-azure-migrate-sqldiscoverysitedatasourcecontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlJobsController API from Azure Migrate — 2 operation(s) for sqljobscontroller.
  name: Azure Migrate Sql Jobs Controller API
  slug: microsoft-azure-migrate-sqljobscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlOperationsStatusController API from Azure Migrate — 1 operation(s) for sqloperationsstatuscontroller.
  name: Azure Migrate Sql Operations Status Controller API
  slug: microsoft-azure-migrate-sqloperationsstatuscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlRunAsAccountsController API from Azure Migrate — 2 operation(s) for sqlrunasaccountscontroller.
  name: Azure Migrate Sql Run As Accounts Controller API
  slug: microsoft-azure-migrate-sqlrunasaccountscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlServersController API from Azure Migrate — 2 operation(s) for sqlserverscontroller.
  name: Azure Migrate Sql Servers Controller API
  slug: microsoft-azure-migrate-sqlserverscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SqlSitesController API from Azure Migrate — 7 operation(s) for sqlsitescontroller.
  name: Azure Migrate Sql Sites Controller API
  slug: microsoft-azure-migrate-sqlsitescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The TomcatWebApplicationsController API from Azure Migrate — 2 operation(s) for tomcatwebapplicationscontroller.
  name: Azure Migrate Tomcat Web Applications Controller API
  slug: microsoft-azure-migrate-tomcatwebapplicationscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The TomcatWebServersController API from Azure Migrate — 2 operation(s) for tomcatwebserverscontroller.
  name: Azure Migrate Tomcat Web Servers Controller API
  slug: microsoft-azure-migrate-tomcatwebserverscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VcenterController API from Azure Migrate — 2 operation(s) for vcentercontroller.
  name: Azure Migrate Vcenter Controller API
  slug: microsoft-azure-migrate-vcentercontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VmwareHostController API from Azure Migrate — 2 operation(s) for vmwarehostcontroller.
  name: Azure Migrate Vmware Host Controller API
  slug: microsoft-azure-migrate-vmwarehostcontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VmwareOperationsStatus API from Azure Migrate — 1 operation(s) for vmwareoperationsstatus.
  name: Azure Migrate Vmware Operations Status API
  slug: microsoft-azure-migrate-vmwareoperationsstatus-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VmwarePropertiesController API from Azure Migrate — 4 operation(s) for vmwarepropertiescontroller.
  name: Azure Migrate Vmware Properties Controller API
  slug: microsoft-azure-migrate-vmwarepropertiescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VmwareSoftwareInventoriesController API from Azure Migrate — 2 operation(s) for vmwaresoftwareinventoriescontroller.
  name: Azure Migrate Vmware Software Inventories Controller API
  slug: microsoft-azure-migrate-vmwaresoftwareinventoriescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WebAppDiscoverySiteDataSourcesController API from Azure Migrate — 2 operation(s) for webappdiscoverysitedatasourcescontroller.
  name: Azure Migrate Web App Discovery Site Data Sources Controller API
  slug: microsoft-azure-migrate-webappdiscoverysitedatasourcescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WebAppExtendedMachinesController API from Azure Migrate — 2 operation(s) for webappextendedmachinescontroller.
  name: Azure Migrate Web App Extended Machines Controller API
  slug: microsoft-azure-migrate-webappextendedmachinescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WebApplicationsController API from Azure Migrate — 1 operation(s) for webapplicationscontroller.
  name: Azure Migrate Web Applications Controller API
  slug: microsoft-azure-migrate-webapplicationscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WebAppPropertiesController API from Azure Migrate — 1 operation(s) for webapppropertiescontroller.
  name: Azure Migrate Web App Properties Controller API
  slug: microsoft-azure-migrate-webapppropertiescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WebAppRunAsAccountsController API from Azure Migrate — 2 operation(s) for webapprunasaccountscontroller.
  name: Azure Migrate Web App Run As Accounts Controller API
  slug: microsoft-azure-migrate-webapprunasaccountscontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WebAppSitesController API from Azure Migrate — 6 operation(s) for webappsitescontroller.
  name: Azure Migrate Web App Sites Controller API
  slug: microsoft-azure-migrate-webappsitescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Events Controller API from Azure Migrate — 2 operation(s) for events controller.
  name: Azure Migrate Events Controller API
  slug: microsoft-azure-migrate-events-controller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The MachinesController API from Azure Migrate — 6 operation(s) for machinescontroller.
  name: Azure Migrate Machines Controller API
  slug: microsoft-azure-migrate-machinescontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Operations API from Azure Migrate — 2 operation(s) for operations.
  name: Azure Migrate Operations API
  slug: microsoft-azure-migrate-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateEndpointConnectionController API from Azure Migrate — 4 operation(s) for privateendpointconnectioncontroller.
  name: Azure Migrate Private Endpoint Connection Controller API
  slug: microsoft-azure-migrate-privateendpointconnectioncontroller-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WebServersController API from Azure Migrate — 3 operation(s) for webserverscontroller.
  name: Azure Migrate Web Servers Controller API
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


  Azure Migrate''s developer surface includes engineering blog, authentication, developer portal, documentation, getting-started guide, pricing, support, and 35 more developer resources.'
plans:
- name: Azure Migrate Plans Pricing
  plan_count: 4
  slug: microsoft-azure-migrate-plans-pricing
random_paper: 2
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
  composite: 66.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 61.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.9
  coverage:
    artifact_dirs: 34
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
    developer_ergonomics: 64.9
    discoverability: 89.3
    operational_transparency: 71.4
  previous_composite: 66.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 208
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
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
