---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 131
  human_in_the_loop: 5
  name: Amazon DMS Agentic Access
  operation_count: 133
  slug: amazon-dms-agentic-access
  summary_line: 133 operations · 131 acting · 5 human-in-the-loop
api_count: 14
apis:
- baseURL: https://dms.amazonaws.com
  baseurl_source: declared
  description: Operations for managing source and target endpoints
  name: Amazon DMS Endpoints API
  phrasing_intents:
  - id: CreateEndpoint
    intent: Create a database migration endpoint
    question: How do I create an endpoint for a MySQL or Oracle source or target database?
  - id: DeleteEndpoint
    intent: Delete a database migration endpoint
    question: How do I remove an endpoint I no longer use for migrations?
  - id: DescribeEndpoints
    intent: List database migration endpoints
    question: Which endpoints do I have set up for migrations in this region?
  - id: ModifyEndpoint
    intent: Modify a database migration endpoint
    question: How do I change the username or password on an existing endpoint?
  phrasing_ops: 4
  slug: amazon-dms-endpoints-api
- baseURL: https://dms.amazonaws.com
  baseurl_source: declared
  description: Operations for managing DMS replication instances
  name: Amazon DMS Replication Instances API
  phrasing_intents:
  - id: CreateReplicationInstance
    intent: Create a replication instance
    question: How do I create a replication instance for database migration?
  - id: DeleteReplicationInstance
    intent: Delete a replication instance
    question: How do I delete a replication instance I no longer use?
  - id: DescribeReplicationInstances
    intent: List replication instances
    question: Which replication instances exist in my account?
  - id: ModifyReplicationInstance
    intent: Modify a replication instance
    question: How do I resize or change the instance class of a replication instance?
  phrasing_ops: 4
  slug: amazon-dms-replication-instances-api
- baseURL: https://dms.amazonaws.com
  baseurl_source: declared
  description: Operations for managing replication tasks
  name: Amazon DMS Replication Tasks API
  phrasing_intents:
  - id: CreateReplicationTask
    intent: Create a replication task
    question: How do I create a replication task to migrate data from a source to a target endpoint?
  - id: DeleteReplicationTask
    intent: Delete a replication task
    question: How do I delete a replication task I no longer need?
  - id: DescribeReplicationTasks
    intent: List replication tasks
    question: Which replication tasks exist in my account?
  - id: ModifyReplicationTask
    intent: Modify a replication task
    question: How do I change the table mappings of a replication task that is already created?
  - id: StartReplicationTask
    intent: Start a replication task
    question: How do I start a replication task so it begins migrating data?
  - id: StopReplicationTask
    intent: Stop a replication task
    question: How do I stop a replication task that is running?
  phrasing_ops: 6
  slug: amazon-dms-replication-tasks-api
- baseURL: https://dms.amazonaws.com
  baseurl_source: declared
  description: The AWS Database Migration Service API from Amazon DMS — 69 operation(s) for aws database migration service.
  name: Amazon DMS AWS Database Migration Service API
  phrasing_intents:
  - id: AddTagsToResource
    intent: Add tags to a DMS resource
    question: How do I tag a replication instance or migration task for cost allocation?
  - id: ListTagsForResource
    intent: List tags on a DMS resource
    question: Which tags are attached to my DMS replication instance?
  - id: RemoveTagsFromResource
    intent: Remove tags from a DMS resource
    question: How do I remove a tag from a DMS replication instance?
  - id: ApplyPendingMaintenanceAction
    intent: Apply a pending maintenance action
    question: How do I apply a pending OS or database upgrade to a replication instance?
  - id: DescribePendingMaintenanceActions
    intent: List pending maintenance actions
    question: Which maintenance actions are pending for my replication instances?
  - id: BatchStartRecommendations
    intent: Start analysis of up to 20 databases for target engines
    question: How do I get target engine recommendations for several source databases at once?
  - id: DescribeRecommendations
    intent: List target engine recommendations
    question: Which target engines does Fleet Advisor recommend for my source databases?
  - id: StartRecommendations
    intent: Start analysis of one source database for target engines
    question: How do I get target engine recommendations for a single source database?
  phrasing_ops: 69
  slug: amazon-dms-aws-database-migration-service-api
- baseURL: https://dms.amazonaws.com
  baseurl_source: declared
  description: The Dms Data Migration API from Amazon DMS — 6 operation(s) for dms data migration.
  name: Amazon DMS Dms Data Migration API
  phrasing_intents:
  - id: CreateDataMigration
    intent: Create a data migration
    question: How do I start a full-load or change-data-capture migration?
  - id: DeleteDataMigration
    intent: Delete a data migration
    question: How do I remove a data migration?
  - id: DescribeDataMigrations
    intent: List data migrations
    question: Which data migrations exist in my project?
  - id: ModifyDataMigration
    intent: Modify a data migration
    question: How do I change the source or target settings of an existing migration?
  - id: StartDataMigration
    intent: Start a data migration
    question: How do I start a migration that is already created?
  - id: StopDataMigration
    intent: Stop a data migration
    question: How do I pause a running data migration?
  phrasing_ops: 6
  slug: amazon-dms-data-migration-api
- baseURL: https://dms.amazonaws.com
  baseurl_source: declared
  description: The Dms Data Provider API from Amazon DMS — 4 operation(s) for dms data provider.
  name: Amazon DMS Dms Data Provider API
  phrasing_intents:
  - id: CreateDataProvider
    intent: Create a data provider for a database
    question: How do I store a database connection's type and settings as a data provider?
  - id: DeleteDataProvider
    intent: Delete a data provider
    question: How do I remove a data provider I no longer use?
  - id: DescribeDataProviders
    intent: List data providers
    question: Which data providers exist for my account?
  - id: ModifyDataProvider
    intent: Modify a data provider
    question: How do I change the settings of an existing data provider?
  phrasing_ops: 4
  slug: amazon-dms-data-provider-api
- baseURL: https://dms.amazonaws.com
  baseurl_source: declared
  description: The Dms Instance Profile API from Amazon DMS — 4 operation(s) for dms instance profile.
  name: Amazon DMS Dms Instance Profile API
  phrasing_intents:
  - id: CreateInstanceProfile
    intent: Create an instance profile for DMS
    question: How do I create an instance profile for Database Migration Service?
  - id: DeleteInstanceProfile
    intent: Delete an instance profile
    question: How do I delete an instance profile I no longer use?
  - id: DescribeInstanceProfiles
    intent: List DMS instance profiles
    question: Which instance profiles exist for my Database Migration Service account?
  - id: ModifyInstanceProfile
    intent: Modify an instance profile
    question: How do I change the subnet group on an existing instance profile?
  phrasing_ops: 4
  slug: amazon-dms-instance-profile-api
- baseURL: https://dms.amazonaws.com
  baseurl_source: declared
  description: The Dms Metadata Model Assessment API from Amazon DMS — 3 operation(s) for dms metadata model assessment.
  name: Amazon DMS Dms Metadata Model Assessment API
  phrasing_intents:
  - id: DescribeMetadataModelAssessments
    intent: List metadata model assessments
    question: Which metadata model assessments have been run on my migration project?
  - id: ExportMetadataModelAssessment
    intent: Export a metadata model assessment report
    question: How do I save a metadata model assessment report to S3?
  - id: StartMetadataModelAssessment
    intent: Assess source metadata models for conversion
    question: How do I assess how hard it is to convert my source tables to the target format?
  phrasing_ops: 3
  slug: amazon-dms-metadata-model-assessment-api
- baseURL: https://dms.amazonaws.com
  baseurl_source: declared
  description: The Dms Metadata Model Conversion API from Amazon DMS — 3 operation(s) for dms metadata model conversion.
  name: Amazon DMS Dms Metadata Model Conversion API
  phrasing_intents:
  - id: CancelMetadataModelConversion
    intent: Cancel a metadata model conversion
    question: How do I stop a metadata model conversion that's still in progress?
  - id: DescribeMetadataModelConversions
    intent: List metadata model conversions
    question: Which metadata model conversions have run in my migration project?
  - id: StartMetadataModelConversion
    intent: Convert source metadata models to the target format
    question: How do I convert my source database's tables and views into the target database format?
  phrasing_ops: 3
  slug: amazon-dms-metadata-model-conversion-api
- baseURL: https://dms.amazonaws.com
  baseurl_source: declared
  description: The Dms Metadata Model Creation API from Amazon DMS — 3 operation(s) for dms metadata model creation.
  name: Amazon DMS Dms Metadata Model Creation API
  phrasing_intents:
  - id: CancelMetadataModelCreation
    intent: Cancel a queued metadata model creation
    question: How do I stop a metadata model creation that's still in progress?
  - id: DescribeMetadataModelCreations
    intent: List metadata model creation requests
    question: Which metadata model creation requests have been made for a migration project?
  - id: StartMetadataModelCreation
    intent: Create a metadata model from selection rules
    question: How do I generate a metadata model for a source schema in a migration project?
  phrasing_ops: 3
  slug: amazon-dms-metadata-model-creation-api
- baseURL: https://dms.amazonaws.com
  baseurl_source: declared
  description: The Dms Migration Project API from Amazon DMS — 4 operation(s) for dms migration project.
  name: Amazon DMS Dms Migration Project API
  phrasing_intents:
  - id: CreateMigrationProject
    intent: Create a database migration project
    question: How do I set up a new database migration project in DMS?
  - id: DeleteMigrationProject
    intent: Delete a database migration project
    question: How do I delete a migration project?
  - id: DescribeMigrationProjects
    intent: List database migration projects
    question: Which database migration projects exist in my account?
  - id: ModifyMigrationProject
    intent: Modify a database migration project
    question: How do I rename or change a migration project?
  phrasing_ops: 4
  slug: amazon-dms-migration-project-api
- baseURL: https://dms.amazonaws.com
  baseurl_source: declared
  description: The Dms Operations API from Amazon DMS — 16 operation(s) for dms operations.
  name: Amazon DMS Dms Operations API
  phrasing_intents:
  - id: MoveReplicationTask
    intent: Move a replication task to another instance
    question: How do I move a replication task from one replication instance to another?
  - id: RebootReplicationInstance
    intent: Reboot a replication instance
    question: How do I reboot a replication instance?
  - id: RefreshSchemas
    intent: Refresh the schema for an endpoint
    question: How do I refresh the schema of a source endpoint?
  - id: ReloadReplicationTables
    intent: Reload tables in a Serverless replication config
    question: How do I reload target tables in a Serverless replication configuration?
  - id: ReloadTables
    intent: Reload a replication table with source data
    question: How do I push source data back into a target table that's already replicated?
  - id: DescribeConversionConfiguration
    intent: Describe a schema conversion configuration
    question: What are the settings of a schema conversion project?
  - id: ModifyConversionConfiguration
    intent: Modify a schema conversion configuration
    question: How do I change the settings of a schema conversion project?
  - id: DescribeEngineVersions
    intent: List replication engine versions
    question: Which DMS engine versions are available?
  phrasing_ops: 20
  slug: amazon-dms-operations-api
- baseURL: https://dms.amazonaws.com
  baseurl_source: declared
  description: The Dms Replication API from Amazon DMS — 3 operation(s) for dms replication.
  name: Amazon DMS Dms Replication API
  phrasing_intents:
  - id: DescribeReplications
    intent: Describe DMS Serverless replication progress
    question: How far along is my DMS Serverless replication?
  - id: StartReplication
    intent: Start a DMS Serverless replication
    question: How do I kick off a DMS Serverless replication from a config?
  - id: StopReplication
    intent: Stop a DMS Serverless replication
    question: How do I stop a DMS Serverless replication that's running?
  phrasing_ops: 3
  slug: amazon-dms-replication-api
- baseURL: https://dms.amazonaws.com
  baseurl_source: declared
  description: The Dms Replication Config API from Amazon DMS — 4 operation(s) for dms replication config.
  name: Amazon DMS Dms Replication Config API
  phrasing_intents:
  - id: CreateReplicationConfig
    intent: Create a serverless replication config
    question: How do I create a serverless replication configuration for DMS?
  - id: DeleteReplicationConfig
    intent: Delete a serverless replication config
    question: How do I delete a serverless replication configuration?
  - id: DescribeReplicationConfigs
    intent: List serverless replication configurations
    question: Which serverless replication configurations do I have?
  - id: ModifyReplicationConfig
    intent: Modify a serverless replication config
    question: Can I change the table mappings on a replication config I already created?
  phrasing_ops: 4
  slug: amazon-dms-replication-config-api
artifact_total: 340
collections:
- collection_type: postman
  name: AWS Database Migration Service Endpoints API
  slug: postman-amazon-dms-endpoints-api
- collection_type: postman
  name: AWS Database Migration Service Endpoints Replication Instances API
  slug: postman-amazon-dms-replication-instances-api
- collection_type: postman
  name: AWS Database Migration Service Endpoints Replication Tasks API
  slug: postman-amazon-dms-replication-tasks-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.AddTagsToResource API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-addtagstoresource-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.ApplyPendingMaintenanceAction API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-applypendingmaintenanceaction-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.BatchStartRecommendations API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-batchstartrecommendations-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.CancelReplicationTaskAssessmentRun API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-cancelreplicationtaskassessmentrun-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.CreateEndpoint API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-createendpoint-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.CreateEventSubscription API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-createeventsubscription-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.CreateFleetAdvisorCollector API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-createfleetadvisorcollector-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.CreateReplicationInstance API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-createreplicationinstance-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.CreateReplicationSubnetGroup API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-createreplicationsubnetgroup-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.CreateReplicationTask API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-createreplicationtask-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DeleteCertificate API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-deletecertificate-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DeleteConnection API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-deleteconnection-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DeleteEndpoint API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-deleteendpoint-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DeleteEventSubscription API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-deleteeventsubscription-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DeleteFleetAdvisorCollector API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-deletefleetadvisorcollector-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DeleteFleetAdvisorDatabases API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-deletefleetadvisordatabases-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DeleteReplicationInstance API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-deletereplicationinstance-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DeleteReplicationSubnetGroup API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-deletereplicationsubnetgroup-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DeleteReplicationTask API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-deletereplicationtask-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DeleteReplicationTaskAssessmentRun API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-deletereplicationtaskassessmentrun-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeAccountAttributes API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-describeaccountattributes-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeApplicableIndividualAssessments API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-describeapplicableindividualassessments-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeCertificates API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-describecertificates-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeConnections API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-describeconnections-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeEndpoints API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-describeendpoints-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeEndpointSettings API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-describeendpointsettings-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeEndpointTypes API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-describeendpointtypes-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeEventCategories API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-describeeventcategories-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeEvents API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-describeevents-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeEventSubscriptions API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-describeeventsubscriptions-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeFleetAdvisorCollectors API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-describefleetadvisorcollectors-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeFleetAdvisorDatabases API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-describefleetadvisordatabases-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeFleetAdvisorLsaAnalysis API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-describefleetadvisorlsaanalysis-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeFleetAdvisorSchemaObjectSummary API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-describefleetadvisorschemaobjectsummary-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeFleetAdvisorSchemas API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-describefleetadvisorschemas-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeOrderableReplicationInstances API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-describeorderablereplicationinstances-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribePendingMaintenanceActions API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-describependingmaintenanceactions-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeRecommendationLimitations API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-describerecommendationlimitations-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeRecommendations API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-describerecommendations-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeRefreshSchemasStatus API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-describerefreshschemasstatus-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeReplicationInstances API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-describereplicationinstances-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeReplicationInstanceTaskLogs API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-describereplicationinstancetasklogs-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeReplicationSubnetGroups API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-describereplicationsubnetgroups-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeReplicationTaskAssessmentResults API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-describereplicationtaskassessmentresults-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeReplicationTaskAssessmentRuns API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-describereplicationtaskassessmentruns-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeReplicationTaskIndividualAssessments API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-describereplicationtaskindividualassessments-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeReplicationTasks API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-describereplicationtasks-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeSchemas API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-describeschemas-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeTableStatistics API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-describetablestatistics-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.ImportCertificate API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-importcertificate-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.ListTagsForResource API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-listtagsforresource-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.ModifyEndpoint API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-modifyendpoint-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.ModifyEventSubscription API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-modifyeventsubscription-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.ModifyReplicationInstance API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-modifyreplicationinstance-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.ModifyReplicationSubnetGroup API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-modifyreplicationsubnetgroup-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.ModifyReplicationTask API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-modifyreplicationtask-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.MoveReplicationTask API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-movereplicationtask-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.RebootReplicationInstance API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-rebootreplicationinstance-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.RefreshSchemas API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-refreshschemas-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.ReloadTables API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-reloadtables-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.RemoveTagsFromResource API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-removetagsfromresource-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.RunFleetAdvisorLsaAnalysis API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-runfleetadvisorlsaanalysis-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.StartRecommendations API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-startrecommendations-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.StartReplicationTask API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-startreplicationtask-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.StartReplicationTaskAssessment API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-startreplicationtaskassessment-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.StartReplicationTaskAssessmentRun API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-startreplicationtaskassessmentrun-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.StopReplicationTask API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-stopreplicationtask-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.TestConnection API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-testconnection-api
- collection_type: postman
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.UpdateSubscriptionsToEventBridge API'
  slug: postman-amazon-dms-x-amz-target-amazondmsv20160101-updatesubscriptionstoeventbridge-api
- collection_type: open
  name: AWS Database Migration Service Endpoints API
  slug: open-amazon-dms-endpoints-api
- collection_type: open
  name: AWS Database Migration Service Endpoints Replication Instances API
  slug: open-amazon-dms-replication-instances-api
- collection_type: open
  name: AWS Database Migration Service Endpoints Replication Tasks API
  slug: open-amazon-dms-replication-tasks-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.AddTagsToResource API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-addtagstoresource-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.ApplyPendingMaintenanceAction API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-applypendingmaintenanceaction-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.BatchStartRecommendations API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-batchstartrecommendations-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.CancelReplicationTaskAssessmentRun API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-cancelreplicationtaskassessmentrun-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.CreateEndpoint API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-createendpoint-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.CreateEventSubscription API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-createeventsubscription-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.CreateFleetAdvisorCollector API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-createfleetadvisorcollector-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.CreateReplicationInstance API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-createreplicationinstance-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.CreateReplicationSubnetGroup API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-createreplicationsubnetgroup-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.CreateReplicationTask API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-createreplicationtask-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DeleteCertificate API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-deletecertificate-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DeleteConnection API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-deleteconnection-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DeleteEndpoint API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-deleteendpoint-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DeleteEventSubscription API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-deleteeventsubscription-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DeleteFleetAdvisorCollector API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-deletefleetadvisorcollector-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DeleteFleetAdvisorDatabases API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-deletefleetadvisordatabases-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DeleteReplicationInstance API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-deletereplicationinstance-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DeleteReplicationSubnetGroup API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-deletereplicationsubnetgroup-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DeleteReplicationTask API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-deletereplicationtask-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DeleteReplicationTaskAssessmentRun API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-deletereplicationtaskassessmentrun-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeAccountAttributes API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-describeaccountattributes-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeApplicableIndividualAssessments API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-describeapplicableindividualassessments-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeCertificates API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-describecertificates-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeConnections API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-describeconnections-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeEndpoints API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-describeendpoints-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeEndpointSettings API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-describeendpointsettings-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeEndpointTypes API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-describeendpointtypes-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeEventCategories API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-describeeventcategories-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeEvents API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-describeevents-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeEventSubscriptions API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-describeeventsubscriptions-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeFleetAdvisorCollectors API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-describefleetadvisorcollectors-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeFleetAdvisorDatabases API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-describefleetadvisordatabases-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeFleetAdvisorLsaAnalysis API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-describefleetadvisorlsaanalysis-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeFleetAdvisorSchemaObjectSummary API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-describefleetadvisorschemaobjectsummary-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeFleetAdvisorSchemas API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-describefleetadvisorschemas-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeOrderableReplicationInstances API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-describeorderablereplicationinstances-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribePendingMaintenanceActions API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-describependingmaintenanceactions-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeRecommendationLimitations API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-describerecommendationlimitations-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeRecommendations API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-describerecommendations-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeRefreshSchemasStatus API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-describerefreshschemasstatus-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeReplicationInstances API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-describereplicationinstances-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeReplicationInstanceTaskLogs API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-describereplicationinstancetasklogs-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeReplicationSubnetGroups API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-describereplicationsubnetgroups-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeReplicationTaskAssessmentResults API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-describereplicationtaskassessmentresults-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeReplicationTaskAssessmentRuns API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-describereplicationtaskassessmentruns-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeReplicationTaskIndividualAssessments API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-describereplicationtaskindividualassessments-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeReplicationTasks API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-describereplicationtasks-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeSchemas API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-describeschemas-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.DescribeTableStatistics API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-describetablestatistics-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.ImportCertificate API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-importcertificate-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.ListTagsForResource API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-listtagsforresource-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.ModifyEndpoint API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-modifyendpoint-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.ModifyEventSubscription API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-modifyeventsubscription-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.ModifyReplicationInstance API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-modifyreplicationinstance-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.ModifyReplicationSubnetGroup API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-modifyreplicationsubnetgroup-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.ModifyReplicationTask API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-modifyreplicationtask-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.MoveReplicationTask API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-movereplicationtask-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.RebootReplicationInstance API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-rebootreplicationinstance-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.RefreshSchemas API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-refreshschemas-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.ReloadTables API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-reloadtables-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.RemoveTagsFromResource API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-removetagsfromresource-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.RunFleetAdvisorLsaAnalysis API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-runfleetadvisorlsaanalysis-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.StartRecommendations API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-startrecommendations-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.StartReplicationTask API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-startreplicationtask-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.StartReplicationTaskAssessment API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-startreplicationtaskassessment-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.StartReplicationTaskAssessmentRun API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-startreplicationtaskassessmentrun-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.StopReplicationTask API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-stopreplicationtask-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.TestConnection API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-testconnection-api
- collection_type: open
  name: 'AWS Database Migration Service Endpoints #X Amz Target=AmazonDMSv20160101.UpdateSubscriptionsToEventBridge API'
  slug: open-amazon-dms-x-amz-target-amazondmsv20160101-updatesubscriptionstoeventbridge-api
- collection_type: open
  name: Amazon DMS AWS Database Migration Service API
  slug: open-amazon-dms
common:
- group: start
  title: ''
  type: Sandbox
  url: https://console.aws.amazon.com/console/home/?nc2=h_si&src=header-signin
- group: design
  href: https://artifacts.apis.io/amazon-dms/rules/amazon-dms-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-dms-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-dms/rules/amazon-dms-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-dms-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-dms/rules/amazon-dms-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-dms-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-dms/json-ld/amazon-dms-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-dms-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-dms/vocabulary/amazon-dms-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-dms-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-dms/data-model/amazon-dms-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-dms-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-dms/errors/amazon-dms-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-dms-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-dms/conformance/amazon-dms-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-dms-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-dms/llms/amazon-dms-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-dms-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-dms/well-known/amazon-dms-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-dms-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-dms/well-known/amazon-dms-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-dms-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-dms/hosts/amazon-dms-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-dms-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-dms/vendors/amazon-dms-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-dms-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-dms/packages/amazon-dms-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-dms-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-dms/packages/amazon-dms-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-dms-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/cli/latest/reference/dms/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/what-is-rds
- group: operate
  href: https://artifacts.apis.io/amazon-dms/rate-limits/amazon-dms-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-dms-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-dms/finops/amazon-dms-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-dms-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/pricing/?nc2=h_pr_hub
- group: commercial
  href: https://artifacts.apis.io/amazon-dms/plans/amazon-dms-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-dms-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/amazon-dms/capabilities/amazon-dms-capability-edges.yml
  title: Amazon DMS Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-dms-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-dms/overview
- group: agent
  href: https://artifacts.apis.io/amazon-dms/agentic-access/amazon-dms-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-dms-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-dms/security/amazon-dms-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-dms-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-dms/security/amazon-dms-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-dms-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-dms/security/amazon-dms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-dms-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-dms/authentication/amazon-dms-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-dms-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/dms/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/dms/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/dms/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/database/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: start
  title: ''
  type: Login
  url: https://signin.aws.amazon.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-dms/terms/amazon-dms-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-dms-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-dms/privacy/amazon-dms-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-dms-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-dms/compliance/amazon-dms-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-dms-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-dms/eligibility/amazon-dms-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-dms-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-dms/ai-preferences/amazon-dms-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-dms-ai-preferences.yml
created: '2024-01-15'
description: AWS Database Migration Service (AWS DMS) helps you migrate databases to AWS quickly and securely. The source database remains fully operational during the migration, minimizing downtime to applications that rely on the database. AWS DMS can migrate your data to and from the most widely used commercial and open-source databases, supporting homogeneous and heterogeneous migrations with continuous data replication.
examples:
- key_count: 3
  name: Amazon DMS Account Quota Example
  slug: amazon-dms-account-quota-example
- key_count: 1
  name: Amazon DMS Availability Zone Example
  slug: amazon-dms-availability-zone-example
- key_count: 10
  name: Amazon DMS Certificate Example
  slug: amazon-dms-certificate-example
- key_count: 13
  name: Amazon DMS Collector Response Example
  slug: amazon-dms-collector-response-example
- key_count: 6
  name: Amazon DMS Connection Example
  slug: amazon-dms-connection-example
- key_count: 7
  name: Amazon DMS Database Response Example
  slug: amazon-dms-database-response-example
- key_count: 35
  name: Amazon DMS Endpoint Example
  slug: amazon-dms-endpoint-example
- key_count: 9
  name: Amazon DMS Event Subscription Example
  slug: amazon-dms-event-subscription-example
- key_count: 6
  name: Amazon DMS Limitation Example
  slug: amazon-dms-limitation-example
- key_count: 9
  name: Amazon DMS Orderable Replication Instance Example
  slug: amazon-dms-orderable-replication-instance-example
- key_count: 6
  name: Amazon DMS Pending Maintenance Action Example
  slug: amazon-dms-pending-maintenance-action-example
- key_count: 5
  name: Amazon DMS Refresh Schemas Status Example
  slug: amazon-dms-refresh-schemas-status-example
- key_count: 25
  name: Amazon DMS Replication Instance Example
  slug: amazon-dms-replication-instance-example
- key_count: 3
  name: Amazon DMS Replication Instance Task Log Example
  slug: amazon-dms-replication-instance-task-log-example
- key_count: 6
  name: Amazon DMS Replication Subnet Group Example
  slug: amazon-dms-replication-subnet-group-example
- key_count: 7
  name: Amazon DMS Replication Task Assessment Result Example
  slug: amazon-dms-replication-task-assessment-result-example
- key_count: 12
  name: Amazon DMS Replication Task Assessment Run Example
  slug: amazon-dms-replication-task-assessment-run-example
- key_count: 19
  name: Amazon DMS Replication Task Example
  slug: amazon-dms-replication-task-example
- key_count: 11
  name: Amazon DMS Replication Task Stats Example
  slug: amazon-dms-replication-task-stats-example
- key_count: 9
  name: Amazon DMS Schema Response Example
  slug: amazon-dms-schema-response-example
- key_count: 3
  name: Amazon DMS Subnet Example
  slug: amazon-dms-subnet-example
- key_count: 5
  name: Amazon DMS Supported Endpoint Type Example
  slug: amazon-dms-supported-endpoint-type-example
- key_count: 23
  name: Amazon DMS Table Statistics Example
  slug: amazon-dms-table-statistics-example
- key_count: 3
  name: Amazon DMS Tag Example
  slug: amazon-dms-tag-example
- key_count: 2
  name: Amazon DMS Vpc Security Group Membership Example
  slug: amazon-dms-vpc-security-group-membership-example
features:
- description: Migrate between databases of the same engine type with minimal conversion
  name: Homogeneous Migration
- description: Migrate between different database engines using Schema Conversion Tool
  name: Heterogeneous Migration
- description: Continuously replicate data changes using change data capture (CDC)
  name: Continuous Data Replication
- description: Keep source database operational during migration for high availability
  name: Minimal Downtime Migration
- description: Provision replication instances across multiple Availability Zones for resilience
  name: Multi-AZ Replication
- description: Run automated assessments to identify migration issues before starting
  name: Premigration Assessment
finops:
- has_sources: true
  method: derived
  name: Amazon DMS Finops
  primary_unit: ''
  service_category: ''
  slug: amazon-dms-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-dms.png
integrations:
- description: Target Aurora MySQL and Aurora PostgreSQL for cost-efficient managed databases
  name: Amazon Aurora
- description: Migrate to RDS instances for fully managed relational database hosting
  name: Amazon RDS
- description: Migrate data warehouses or replicate transactional data for analytics
  name: Amazon Redshift
- description: Convert database schemas for heterogeneous migrations between engine types
  name: AWS Schema Conversion Tool
- description: Stream migration data to S3 for archival or downstream processing
  name: Amazon S3
json_schemas:
- name: AccountQuota
  property_count: 3
  slug: amazon-dms-account-quota
- name: AvailabilityZone
  property_count: 1
  slug: amazon-dms-availability-zone
- name: CancelMetadataModelConversionMessage
  property_count: 2
  slug: amazon-dms-cancel-metadata-model-conversion-message
- name: CancelMetadataModelConversionResponse
  property_count: 1
  slug: amazon-dms-cancel-metadata-model-conversion-response
- name: CancelMetadataModelCreationMessage
  property_count: 2
  slug: amazon-dms-cancel-metadata-model-creation-message
- name: CancelMetadataModelCreationResponse
  property_count: 1
  slug: amazon-dms-cancel-metadata-model-creation-response
- name: Certificate
  property_count: 10
  slug: amazon-dms-certificate
- name: CollectorResponse
  property_count: 13
  slug: amazon-dms-collector-response
- name: Connection
  property_count: 6
  slug: amazon-dms-connection
- name: CreateDataMigrationMessage
  property_count: 10
  slug: amazon-dms-create-data-migration-message
- name: CreateDataProviderMessage
  property_count: 6
  slug: amazon-dms-create-data-provider-message
- name: CreateDataProviderResponse
  property_count: 1
  slug: amazon-dms-create-data-provider-response
- name: CreateEndpointMessage
  property_count: 35
  slug: amazon-dms-create-endpoint-message
- name: CreateEndpointResponse
  property_count: 1
  slug: amazon-dms-create-endpoint-response
- name: CreateInstanceProfileMessage
  property_count: 9
  slug: amazon-dms-create-instance-profile-message
- name: CreateInstanceProfileResponse
  property_count: 1
  slug: amazon-dms-create-instance-profile-response
- name: CreateMigrationProjectMessage
  property_count: 8
  slug: amazon-dms-create-migration-project-message
- name: CreateReplicationConfigMessage
  property_count: 10
  slug: amazon-dms-create-replication-config-message
- name: CreateReplicationConfigResponse
  property_count: 1
  slug: amazon-dms-create-replication-config-response
- name: CreateReplicationInstanceMessage
  property_count: 17
  slug: amazon-dms-create-replication-instance-message
- name: CreateReplicationInstanceResponse
  property_count: 1
  slug: amazon-dms-create-replication-instance-response
- name: CreateReplicationTaskMessage
  property_count: 13
  slug: amazon-dms-create-replication-task-message
- name: DatabaseResponse
  property_count: 7
  slug: amazon-dms-database-response
- name: DeleteDataMigrationMessage
  property_count: 1
  slug: amazon-dms-delete-data-migration-message
- name: DeleteDataProviderMessage
  property_count: 1
  slug: amazon-dms-delete-data-provider-message
- name: DeleteEndpointMessage
  property_count: 1
  slug: amazon-dms-delete-endpoint-message
- name: DeleteInstanceProfileMessage
  property_count: 1
  slug: amazon-dms-delete-instance-profile-message
- name: DeleteMigrationProjectMessage
  property_count: 1
  slug: amazon-dms-delete-migration-project-message
- name: DeleteReplicationConfigMessage
  property_count: 1
  slug: amazon-dms-delete-replication-config-message
- name: DeleteReplicationInstanceMessage
  property_count: 1
  slug: amazon-dms-delete-replication-instance-message
- name: DeleteReplicationTaskMessage
  property_count: 1
  slug: amazon-dms-delete-replication-task-message
- name: DescribeDataMigrationsMessage
  property_count: 5
  slug: amazon-dms-describe-data-migrations-message
- name: DescribeDataMigrationsResponse
  property_count: 2
  slug: amazon-dms-describe-data-migrations-response
- name: DescribeDataProvidersMessage
  property_count: 3
  slug: amazon-dms-describe-data-providers-message
- name: DescribeDataProvidersResponse
  property_count: 2
  slug: amazon-dms-describe-data-providers-response
- name: DescribeEndpointsMessage
  property_count: 3
  slug: amazon-dms-describe-endpoints-message
- name: DescribeEndpointsResponse
  property_count: 2
  slug: amazon-dms-describe-endpoints-response
- name: DescribeExtensionPackAssociationsMessage
  property_count: 4
  slug: amazon-dms-describe-extension-pack-associations-message
- name: DescribeInstanceProfilesMessage
  property_count: 3
  slug: amazon-dms-describe-instance-profiles-message
- name: DescribeInstanceProfilesResponse
  property_count: 2
  slug: amazon-dms-describe-instance-profiles-response
- name: DescribeMetadataModelAssessmentsMessage
  property_count: 4
  slug: amazon-dms-describe-metadata-model-assessments-message
- name: DescribeMetadataModelAssessmentsResponse
  property_count: 2
  slug: amazon-dms-describe-metadata-model-assessments-response
- name: DescribeMetadataModelChildrenMessage
  property_count: 5
  slug: amazon-dms-describe-metadata-model-children-message
- name: DescribeMetadataModelConversionsMessage
  property_count: 4
  slug: amazon-dms-describe-metadata-model-conversions-message
- name: DescribeMetadataModelConversionsResponse
  property_count: 2
  slug: amazon-dms-describe-metadata-model-conversions-response
- name: DescribeMetadataModelCreationsMessage
  property_count: 4
  slug: amazon-dms-describe-metadata-model-creations-message
- name: DescribeMetadataModelCreationsResponse
  property_count: 2
  slug: amazon-dms-describe-metadata-model-creations-response
- name: DescribeMetadataModelExportsAsScriptMessage
  property_count: 4
  slug: amazon-dms-describe-metadata-model-exports-as-script-message
- name: DescribeMetadataModelExportsToTargetMessage
  property_count: 4
  slug: amazon-dms-describe-metadata-model-exports-to-target-message
- name: DescribeMetadataModelImportsMessage
  property_count: 4
  slug: amazon-dms-describe-metadata-model-imports-message
- name: DescribeMigrationProjectsMessage
  property_count: 3
  slug: amazon-dms-describe-migration-projects-message
- name: DescribeMigrationProjectsResponse
  property_count: 2
  slug: amazon-dms-describe-migration-projects-response
- name: DescribeReplicationConfigsMessage
  property_count: 3
  slug: amazon-dms-describe-replication-configs-message
- name: DescribeReplicationConfigsResponse
  property_count: 2
  slug: amazon-dms-describe-replication-configs-response
- name: DescribeReplicationInstancesMessage
  property_count: 3
  slug: amazon-dms-describe-replication-instances-message
- name: DescribeReplicationInstancesResponse
  property_count: 2
  slug: amazon-dms-describe-replication-instances-response
- name: DescribeReplicationTasksMessage
  property_count: 4
  slug: amazon-dms-describe-replication-tasks-message
- name: DescribeReplicationTasksResponse
  property_count: 2
  slug: amazon-dms-describe-replication-tasks-response
- name: DescribeReplicationsMessage
  property_count: 3
  slug: amazon-dms-describe-replications-message
- name: DescribeReplicationsResponse
  property_count: 2
  slug: amazon-dms-describe-replications-response
- name: Endpoint
  property_count: 35
  slug: amazon-dms-endpoint
- name: EventSubscription
  property_count: 9
  slug: amazon-dms-event-subscription
- name: ExportMetadataModelAssessmentMessage
  property_count: 4
  slug: amazon-dms-export-metadata-model-assessment-message
- name: ExportMetadataModelAssessmentResponse
  property_count: 2
  slug: amazon-dms-export-metadata-model-assessment-response
- name: Limitation
  property_count: 6
  slug: amazon-dms-limitation
- name: ModifyDataMigrationMessage
  property_count: 9
  slug: amazon-dms-modify-data-migration-message
- name: ModifyDataProviderMessage
  property_count: 7
  slug: amazon-dms-modify-data-provider-message
- name: ModifyEndpointMessage
  property_count: 34
  slug: amazon-dms-modify-endpoint-message
- name: ModifyInstanceProfileMessage
  property_count: 9
  slug: amazon-dms-modify-instance-profile-message
- name: ModifyMigrationProjectMessage
  property_count: 8
  slug: amazon-dms-modify-migration-project-message
- name: ModifyReplicationConfigMessage
  property_count: 9
  slug: amazon-dms-modify-replication-config-message
- name: ModifyReplicationInstanceMessage
  property_count: 13
  slug: amazon-dms-modify-replication-instance-message
- name: ModifyReplicationTaskMessage
  property_count: 9
  slug: amazon-dms-modify-replication-task-message
- name: OrderableReplicationInstance
  property_count: 9
  slug: amazon-dms-orderable-replication-instance
- name: PendingMaintenanceAction
  property_count: 6
  slug: amazon-dms-pending-maintenance-action
- name: RefreshSchemasStatus
  property_count: 5
  slug: amazon-dms-refresh-schemas-status
- name: ReplicationInstance
  property_count: 25
  slug: amazon-dms-replication-instance
- name: ReplicationInstanceTaskLog
  property_count: 3
  slug: amazon-dms-replication-instance-task-log
- name: ReplicationSubnetGroup
  property_count: 6
  slug: amazon-dms-replication-subnet-group
- name: ReplicationTaskAssessmentResult
  property_count: 7
  slug: amazon-dms-replication-task-assessment-result
- name: ReplicationTaskAssessmentRun
  property_count: 12
  slug: amazon-dms-replication-task-assessment-run
- name: ReplicationTask
  property_count: 19
  slug: amazon-dms-replication-task
- name: ReplicationTaskStats
  property_count: 11
  slug: amazon-dms-replication-task-stats
- name: SchemaResponse
  property_count: 9
  slug: amazon-dms-schema-response
- name: StartDataMigrationMessage
  property_count: 2
  slug: amazon-dms-start-data-migration-message
- name: StartMetadataModelAssessmentMessage
  property_count: 2
  slug: amazon-dms-start-metadata-model-assessment-message
- name: StartMetadataModelAssessmentResponse
  property_count: 1
  slug: amazon-dms-start-metadata-model-assessment-response
- name: StartMetadataModelConversionMessage
  property_count: 2
  slug: amazon-dms-start-metadata-model-conversion-message
- name: StartMetadataModelConversionResponse
  property_count: 1
  slug: amazon-dms-start-metadata-model-conversion-response
- name: StartMetadataModelCreationMessage
  property_count: 4
  slug: amazon-dms-start-metadata-model-creation-message
- name: StartMetadataModelCreationResponse
  property_count: 1
  slug: amazon-dms-start-metadata-model-creation-response
- name: StartMetadataModelImportMessage
  property_count: 4
  slug: amazon-dms-start-metadata-model-import-message
- name: StartReplicationMessage
  property_count: 6
  slug: amazon-dms-start-replication-message
- name: StartReplicationResponse
  property_count: 1
  slug: amazon-dms-start-replication-response
- name: StartReplicationTaskAssessmentRunMessage
  property_count: 10
  slug: amazon-dms-start-replication-task-assessment-run-message
- name: StartReplicationTaskMessage
  property_count: 5
  slug: amazon-dms-start-replication-task-message
- name: StopReplicationMessage
  property_count: 1
  slug: amazon-dms-stop-replication-message
- name: StopReplicationResponse
  property_count: 1
  slug: amazon-dms-stop-replication-response
- name: Subnet
  property_count: 3
  slug: amazon-dms-subnet
- name: SupportedEndpointType
  property_count: 5
  slug: amazon-dms-supported-endpoint-type
- name: TableStatistics
  property_count: 23
  slug: amazon-dms-table-statistics
- name: Tag
  property_count: 3
  slug: amazon-dms-tag
- name: VpcSecurityGroupMembership
  property_count: 2
  slug: amazon-dms-vpc-security-group-membership
json_structures:
- name: Amazon DMS Account Quota Structure
  property_count: 3
  slug: amazon-dms-account-quota-structure
- name: Amazon DMS Availability Zone Structure
  property_count: 1
  slug: amazon-dms-availability-zone-structure
- name: Amazon DMS Certificate Structure
  property_count: 10
  slug: amazon-dms-certificate-structure
- name: Amazon DMS Collector Response Structure
  property_count: 13
  slug: amazon-dms-collector-response-structure
- name: Amazon DMS Connection Structure
  property_count: 6
  slug: amazon-dms-connection-structure
- name: Amazon DMS Database Response Structure
  property_count: 7
  slug: amazon-dms-database-response-structure
- name: Amazon DMS Endpoint Structure
  property_count: 35
  slug: amazon-dms-endpoint-structure
- name: Amazon DMS Event Subscription Structure
  property_count: 9
  slug: amazon-dms-event-subscription-structure
- name: Amazon DMS Limitation Structure
  property_count: 6
  slug: amazon-dms-limitation-structure
- name: Amazon DMS Orderable Replication Instance Structure
  property_count: 9
  slug: amazon-dms-orderable-replication-instance-structure
- name: Amazon DMS Pending Maintenance Action Structure
  property_count: 6
  slug: amazon-dms-pending-maintenance-action-structure
- name: Amazon DMS Refresh Schemas Status Structure
  property_count: 5
  slug: amazon-dms-refresh-schemas-status-structure
- name: Amazon DMS Replication Instance Structure
  property_count: 25
  slug: amazon-dms-replication-instance-structure
- name: Amazon DMS Replication Instance Task Log Structure
  property_count: 3
  slug: amazon-dms-replication-instance-task-log-structure
- name: Amazon DMS Replication Subnet Group Structure
  property_count: 6
  slug: amazon-dms-replication-subnet-group-structure
- name: Amazon DMS Replication Task Assessment Result Structure
  property_count: 7
  slug: amazon-dms-replication-task-assessment-result-structure
- name: Amazon DMS Replication Task Assessment Run Structure
  property_count: 12
  slug: amazon-dms-replication-task-assessment-run-structure
- name: Amazon DMS Replication Task Stats Structure
  property_count: 11
  slug: amazon-dms-replication-task-stats-structure
- name: Amazon DMS Replication Task Structure
  property_count: 19
  slug: amazon-dms-replication-task-structure
- name: Amazon DMS Schema Response Structure
  property_count: 9
  slug: amazon-dms-schema-response-structure
- name: Amazon DMS Subnet Structure
  property_count: 3
  slug: amazon-dms-subnet-structure
- name: Amazon DMS Supported Endpoint Type Structure
  property_count: 5
  slug: amazon-dms-supported-endpoint-type-structure
- name: Amazon DMS Table Statistics Structure
  property_count: 23
  slug: amazon-dms-table-statistics-structure
- name: Amazon DMS Tag Structure
  property_count: 3
  slug: amazon-dms-tag-structure
- name: Amazon DMS Vpc Security Group Membership Structure
  property_count: 2
  slug: amazon-dms-vpc-security-group-membership-structure
jsonld:
- class_count: 25
  name: Amazon Dms Context
  property_count: 198
  slug: amazon-dms-context
layout: provider
modified: '2026-05-19'
name: Amazon DMS
nav: Providers
network: true
overview: 'Amazon DMS is listed with 14 APIs on the [APIs.io](https://apis.io/) network, including Endpoints API, Replication Instances API, Replication Tasks API, and 11 more. Tagged areas include Amazon Web Services, Data Replication, Database, Database Migration, and Migration.


  The Amazon DMS catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon DMS''s developer surface includes sandbox, API reference, getting-started guide, pricing, authentication, developer portal, documentation, and 43 more developer resources.'
plans:
- name: Amazon DMS Plans Pricing
  plan_count: 0
  slug: amazon-dms-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: Amazon DMS Rate Limits
  slug: amazon-dms-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon DMS — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-dms-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Amazon DMS API Rules
  rule_count: 65
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 2
  slug: amazon-dms-rules
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Amazon DMS API Rules
  rule_count: 23
  severity_counts:
    error: 11
    hint: 0
    info: 3
    warn: 9
  slug: amazon-dms-spectral-rules
score:
  band: exemplar
  composite: 69.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 65.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.49
  coverage:
    artifact_dirs: 43
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 31.8
    contract_quality: 83.6
    developer_ergonomics: 70.9
    discoverability: 91.1
    operational_transparency: 35.7
  previous_composite: 69.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: derived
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
    score: 11.1
screenshot: https://apis.io/screenshots/amazon-dms/amazon-dms-2026-06-20T171625.png
security:
- kind: authentication
  name: Amazon DMS Authentication
  slug: amazon-dms-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon DMS Domain Security
  slug: amazon-dms-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon DMS Vulnerability Disclosure
  slug: amazon-dms-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon DMS Trust Center
  slug: amazon-dms-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-dms
tags:
- Amazon Web Services
- Data Replication
- Database
- Database Migration
- Migration
use_cases:
- description: Consolidate multiple databases into a single AWS-managed database
  name: Database Consolidation
- description: Migrate from Oracle or SQL Server to open-source Aurora or PostgreSQL
  name: Cross-Engine Migration
- description: Continuously replicate production data to development environments
  name: Development and Testing
- description: Maintain synchronized database replicas across regions for failover
  name: Active-Active Replication
- description: Migrate transactional databases to analytical data warehouses like Redshift
  name: Analytics Migration
website: https://aws.amazon.com/dms/
---
