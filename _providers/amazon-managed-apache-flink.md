---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 30.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 1
  name: Amazon Managed Service for Apache Flink Agentic Access
  operation_count: 33
  slug: amazon-managed-apache-flink-agentic-access
  summary_line: 33 operations · 28 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://kinesisanalytics.amazonaws.com
  baseurl_source: declared
  description: The Amazon Kinesis Analytics API from Amazon Managed Service for Apache Flink — 31 operation(s) for amazon kinesis analytics.
  name: Amazon Managed Service for Apache Flink Amazon Kinesis Analytics API
  phrasing_intents:
  - id: AddApplicationCloudWatchLoggingOption
    intent: Add a CloudWatch log stream to an application
    question: How do I monitor configuration errors in my Flink application with CloudWatch?
  - id: DeleteApplicationCloudWatchLoggingOption
    intent: Remove a CloudWatch log stream from an application
    question: How do I stop CloudWatch from monitoring an application's configuration errors?
  - id: AddApplicationInput
    intent: Add a streaming input to an application
    question: How do I add a streaming source to a SQL-based Flink application?
  - id: AddApplicationInputProcessingConfiguration
    intent: Add input processing to an application input
    question: How do I pre-process records on an input stream before SQL runs?
  - id: DeleteApplicationInputProcessingConfiguration
    intent: Remove input processing from an application input
    question: How do I stop pre-processing records on an input stream?
  - id: AddApplicationOutput
    intent: Add an external output destination to an application
    question: How do I send output from an in-application stream to a Kinesis stream?
  - id: DeleteApplicationOutput
    intent: Remove an external output destination from an application
    question: How do I stop an application from writing to an external destination?
  - id: AddApplicationReferenceDataSource
    intent: Add a reference data source to an application
    question: How do I load static reference data into an application?
  phrasing_ops: 31
  slug: amazon-managed-apache-flink-amazon-kinesis-analytics-api
- baseURL: https://kinesisanalytics.amazonaws.com
  baseurl_source: declared
  description: The Managed Apache Flink Operations API from Amazon Managed Service for Apache Flink — 2 operation(s) for managed apache flink operations.
  name: Amazon Managed Service for Apache Flink Managed Apache Flink Operations API
  phrasing_intents:
  - id: DiscoverInputSchema
    intent: Infer a schema from streaming input
    question: How do I infer a schema from sample records in a Kinesis stream?
  - id: RollbackApplication
    intent: Roll back a Flink application to its last version
    question: Can I go back to the previous version of a Flink application?
  - id: DescribeApplicationOperation
    intent: Describe an application operation
    question: What happened during a specific operation on my application?
  - id: ListApplicationOperations
    intent: List operations on an application
    question: Which operations have been performed on my application?
  - id: DescribeSnapshotOperation
    intent: Describe a snapshot operation
    question: What happened during a specific snapshot operation?
  - id: ListSnapshotOperations
    intent: List operations on a snapshot
    question: Which operations have been performed on a snapshot?
  phrasing_ops: 6
  slug: amazon-managed-apache-flink-operations-api
- baseURL: https://kinesisanalytics.amazonaws.com
  baseurl_source: declared
  description: The Managed Apache Flink Snapshot API from Amazon Managed Service for Apache Flink — 6 operation(s) for managed apache flink snapshot.
  name: Amazon Managed Service for Apache Flink Managed Apache Flink Snapshot API
  phrasing_intents:
  - id: CreateSnapshot
    intent: Create an enhanced snapshot of a Flink app
    question: How do I take an enhanced snapshot of a running Flink application?
  - id: DeleteSnapshot
    intent: Delete an enhanced snapshot
    question: Can I delete an enhanced snapshot independently of the Flink app that created it?
  - id: DescribeSnapshot
    intent: Describe an enhanced snapshot
    question: What status and creation time does a snapshot have?
  - id: ExportSnapshot
    intent: Export a snapshot to S3
    question: How do I export a Flink snapshot to an S3 bucket?
  - id: ImportSnapshot
    intent: Import a Flink savepoint as an enhanced snapshot
    question: How do I import a Flink savepoint from S3 as an enhanced snapshot?
  - id: ListSnapshots
    intent: List enhanced snapshots
    question: Which enhanced snapshots exist in my account?
  phrasing_ops: 6
  slug: amazon-managed-apache-flink-snapshot-api
artifact_total: 991
collections:
- collection_type: postman
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOpt'
  slug: postman-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-addapplicationcloudwatchloggingoption-api
- collection_type: postman
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationInput API'
  slug: postman-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-addapplicationinput-api
- collection_type: postman
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationInputProcessingConfi'
  slug: postman-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-addapplicationinputprocessingconfiguration-api
- collection_type: postman
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationOutput API'
  slug: postman-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-addapplicationoutput-api
- collection_type: postman
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationReferenceDataSource'
  slug: postman-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-addapplicationreferencedatasource-api
- collection_type: postman
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationVpcConfiguration API'
  slug: postman-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-addapplicationvpcconfiguration-api
- collection_type: postman
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.CreateApplication API'
  slug: postman-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-createapplication-api
- collection_type: postman
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.CreateApplicationPresignedUrl API'
  slug: postman-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-createapplicationpresignedurl-api
- collection_type: postman
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.CreateApplicationSnapshot API'
  slug: postman-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-createapplicationsnapshot-api
- collection_type: postman
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.DeleteApplication API'
  slug: postman-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-deleteapplication-api
- collection_type: postman
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.DeleteApplicationCloudWatchLogging'
  slug: postman-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-deleteapplicationcloudwatchloggingoption-api
- collection_type: postman
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.DeleteApplicationInputProcessingCo'
  slug: postman-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-deleteapplicationinputprocessingconfiguration-api
- collection_type: postman
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.DeleteApplicationOutput API'
  slug: postman-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-deleteapplicationoutput-api
- collection_type: postman
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.DeleteApplicationReferenceDataSour'
  slug: postman-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-deleteapplicationreferencedatasource-api
- collection_type: postman
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.DeleteApplicationSnapshot API'
  slug: postman-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-deleteapplicationsnapshot-api
- collection_type: postman
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.DeleteApplicationVpcConfiguration'
  slug: postman-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-deleteapplicationvpcconfiguration-api
- collection_type: postman
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.DescribeApplication API'
  slug: postman-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-describeapplication-api
- collection_type: postman
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.DescribeApplicationSnapshot API'
  slug: postman-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-describeapplicationsnapshot-api
- collection_type: postman
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.DescribeApplicationVersion API'
  slug: postman-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-describeapplicationversion-api
- collection_type: postman
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.DiscoverInputSchema API'
  slug: postman-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-discoverinputschema-api
- collection_type: postman
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.ListApplications API'
  slug: postman-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-listapplications-api
- collection_type: postman
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.ListApplicationSnapshots API'
  slug: postman-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-listapplicationsnapshots-api
- collection_type: postman
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.ListApplicationVersions API'
  slug: postman-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-listapplicationversions-api
- collection_type: postman
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.ListTagsForResource API'
  slug: postman-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-listtagsforresource-api
- collection_type: postman
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.RollbackApplication API'
  slug: postman-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-rollbackapplication-api
- collection_type: postman
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.StartApplication API'
  slug: postman-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-startapplication-api
- collection_type: postman
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.StopApplication API'
  slug: postman-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-stopapplication-api
- collection_type: postman
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.TagResource API'
  slug: postman-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-tagresource-api
- collection_type: postman
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.UntagResource API'
  slug: postman-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-untagresource-api
- collection_type: postman
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.UpdateApplication API'
  slug: postman-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-updateapplication-api
- collection_type: postman
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.UpdateApplicationMaintenanceConfig'
  slug: postman-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-updateapplicationmaintenanceconfiguration-api
- collection_type: open
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption API'
  slug: open-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-addapplicationcloudwatchloggingoption-api
- collection_type: open
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationInput API'
  slug: open-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-addapplicationinput-api
- collection_type: open
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationInputProcessingConfiguration API'
  slug: open-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-addapplicationinputprocessingconfiguration-api
- collection_type: open
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationOutput API'
  slug: open-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-addapplicationoutput-api
- collection_type: open
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationReferenceDataSource API'
  slug: open-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-addapplicationreferencedatasource-api
- collection_type: open
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationVpcConfiguration API'
  slug: open-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-addapplicationvpcconfiguration-api
- collection_type: open
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.CreateApplication API'
  slug: open-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-createapplication-api
- collection_type: open
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.CreateApplicationPresignedUrl API'
  slug: open-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-createapplicationpresignedurl-api
- collection_type: open
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.CreateApplicationSnapshot API'
  slug: open-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-createapplicationsnapshot-api
- collection_type: open
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.DeleteApplication API'
  slug: open-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-deleteapplication-api
- collection_type: open
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.DeleteApplicationCloudWatchLoggingOption API'
  slug: open-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-deleteapplicationcloudwatchloggingoption-api
- collection_type: open
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.DeleteApplicationInputProcessingConfiguration API'
  slug: open-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-deleteapplicationinputprocessingconfiguration-api
- collection_type: open
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.DeleteApplicationOutput API'
  slug: open-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-deleteapplicationoutput-api
- collection_type: open
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.DeleteApplicationReferenceDataSource API'
  slug: open-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-deleteapplicationreferencedatasource-api
- collection_type: open
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.DeleteApplicationSnapshot API'
  slug: open-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-deleteapplicationsnapshot-api
- collection_type: open
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.DeleteApplicationVpcConfiguration API'
  slug: open-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-deleteapplicationvpcconfiguration-api
- collection_type: open
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.DescribeApplication API'
  slug: open-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-describeapplication-api
- collection_type: open
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.DescribeApplicationSnapshot API'
  slug: open-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-describeapplicationsnapshot-api
- collection_type: open
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.DescribeApplicationVersion API'
  slug: open-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-describeapplicationversion-api
- collection_type: open
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.DiscoverInputSchema API'
  slug: open-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-discoverinputschema-api
- collection_type: open
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.ListApplications API'
  slug: open-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-listapplications-api
- collection_type: open
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.ListApplicationSnapshots API'
  slug: open-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-listapplicationsnapshots-api
- collection_type: open
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.ListApplicationVersions API'
  slug: open-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-listapplicationversions-api
- collection_type: open
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.ListTagsForResource API'
  slug: open-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-listtagsforresource-api
- collection_type: open
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.RollbackApplication API'
  slug: open-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-rollbackapplication-api
- collection_type: open
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.StartApplication API'
  slug: open-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-startapplication-api
- collection_type: open
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.StopApplication API'
  slug: open-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-stopapplication-api
- collection_type: open
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.TagResource API'
  slug: open-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-tagresource-api
- collection_type: open
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.UntagResource API'
  slug: open-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-untagresource-api
- collection_type: open
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.UpdateApplication API'
  slug: open-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-updateapplication-api
- collection_type: open
  name: 'Amazon Kinesis Analytics #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.AddApplicationCloudWatchLoggingOption #X Amz Target=KinesisAnalytics 20180523.UpdateApplicationMaintenanceConfiguration API'
  slug: open-amazon-managed-apache-flink-x-amz-target-kinesisanalytics-20180523-updateapplicationmaintenanceconfiguration-api
common:
- group: design
  href: https://artifacts.apis.io/amazon-managed-apache-flink/rules/amazon-managed-apache-flink-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-managed-apache-flink-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-apache-flink/rules/amazon-managed-apache-flink-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-managed-apache-flink-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-apache-flink/rules/amazon-managed-apache-flink-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-managed-apache-flink-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-apache-flink/vocabulary/amazon-managed-apache-flink-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-managed-apache-flink-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-managed-apache-flink/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-apache-flink/data-model/amazon-managed-apache-flink-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-managed-apache-flink-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-managed-apache-flink/cli/amazon-managed-apache-flink-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-managed-apache-flink-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-apache-flink/conventions/amazon-managed-apache-flink-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-managed-apache-flink-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-managed-apache-flink/lifecycle/amazon-managed-apache-flink-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-managed-apache-flink-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-apache-flink/errors/amazon-managed-apache-flink-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-managed-apache-flink-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-apache-flink/conformance/amazon-managed-apache-flink-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-managed-apache-flink-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-managed-apache-flink/llms/amazon-managed-apache-flink-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-managed-apache-flink-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-managed-apache-flink/well-known/amazon-managed-apache-flink-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-managed-apache-flink-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-managed-apache-flink/well-known/amazon-managed-apache-flink-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-managed-apache-flink-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-managed-apache-flink/hosts/amazon-managed-apache-flink-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-managed-apache-flink-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-managed-apache-flink/vendors/amazon-managed-apache-flink-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-managed-apache-flink-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-managed-apache-flink/packages/amazon-managed-apache-flink-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-managed-apache-flink-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-managed-apache-flink/packages/amazon-managed-apache-flink-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-managed-apache-flink-packages.yml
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
  url: https://docs.aws.amazon.com/cli/latest/reference/kinesisanalyticsv2/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/what-is-rds
- group: commercial
  href: https://artifacts.apis.io/amazon-managed-apache-flink/plans/amazon-managed-apache-flink-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-managed-apache-flink-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-managed-apache-flink/rate-limits/amazon-managed-apache-flink-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-managed-apache-flink-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-managed-apache-flink/finops/amazon-managed-apache-flink-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-managed-apache-flink-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-managed-apache-flink/capabilities/amazon-managed-apache-flink-capability-edges.yml
  title: Amazon Managed Service for Apache Flink Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-managed-apache-flink-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/managed-service-apache-flink/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-managed-service-for-apache-flink/overview
- group: agent
  href: https://artifacts.apis.io/amazon-managed-apache-flink/agentic-access/amazon-managed-apache-flink-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-managed-apache-flink-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-managed-apache-flink/security/amazon-managed-apache-flink-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-managed-apache-flink-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-managed-apache-flink/security/amazon-managed-apache-flink-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-managed-apache-flink-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-managed-apache-flink/security/amazon-managed-apache-flink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-managed-apache-flink-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-managed-apache-flink/authentication/amazon-managed-apache-flink-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-managed-apache-flink-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/managed-service-apache-flink/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/managed-flink/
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
  url: https://aws.amazon.com/blogs/big-data/category/analytics/amazon-managed-service-for-apache-flink/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/flink/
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
- group: design
  href: https://artifacts.apis.io/amazon-managed-apache-flink/rules/amazon-managed-apache-flink-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-managed-apache-flink-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-apache-flink/vocabulary/amazon-managed-apache-flink-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-managed-apache-flink-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/amazon-managed-apache-flink/terms/amazon-managed-apache-flink-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-managed-apache-flink-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-managed-apache-flink/compliance/amazon-managed-apache-flink-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-managed-apache-flink-compliance.yml
- group: docs
  href: https://artifacts.apis.io/amazon-managed-apache-flink/ai-preferences/amazon-managed-apache-flink-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-managed-apache-flink-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-managed-apache-flink/data-license/amazon-managed-apache-flink-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amazon-managed-apache-flink-data-license.yml
created: '2026-03-16'
description: Amazon Managed Service for Apache Flink is the easiest way to transform and analyze streaming data in real time with Apache Flink. It enables you to build sophisticated streaming analytics applications using Apache Flink with fully managed infrastructure and pay-as-you-go pricing.
examples:
- key_count: 4
  name: Amazon Managed Service for Apache Flink Add Application Cloud Watch Logging Option Request Example
  slug: amazon-managed-apache-flink-add-application-cloud-watch-logging-option-request-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Add Application Cloud Watch Logging Option Response Example
  slug: amazon-managed-apache-flink-add-application-cloud-watch-logging-option-response-example
- key_count: 4
  name: Amazon Managed Service for Apache Flink Add Application Input Processing Configuration Request Example
  slug: amazon-managed-apache-flink-add-application-input-processing-configuration-request-example
- key_count: 4
  name: Amazon Managed Service for Apache Flink Add Application Input Processing Configuration Response Example
  slug: amazon-managed-apache-flink-add-application-input-processing-configuration-response-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Add Application Input Request Example
  slug: amazon-managed-apache-flink-add-application-input-request-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Add Application Input Response Example
  slug: amazon-managed-apache-flink-add-application-input-response-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Add Application Output Request Example
  slug: amazon-managed-apache-flink-add-application-output-request-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Add Application Output Response Example
  slug: amazon-managed-apache-flink-add-application-output-response-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Add Application Reference Data Source Request Example
  slug: amazon-managed-apache-flink-add-application-reference-data-source-request-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Add Application Reference Data Source Response Example
  slug: amazon-managed-apache-flink-add-application-reference-data-source-response-example
- key_count: 4
  name: Amazon Managed Service for Apache Flink Add Application Vpc Configuration Request Example
  slug: amazon-managed-apache-flink-add-application-vpc-configuration-request-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Add Application Vpc Configuration Response Example
  slug: amazon-managed-apache-flink-add-application-vpc-configuration-response-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Application Code Configuration Description Example
  slug: amazon-managed-apache-flink-application-code-configuration-description-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Application Code Configuration Example
  slug: amazon-managed-apache-flink-application-code-configuration-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Application Code Configuration Update Example
  slug: amazon-managed-apache-flink-application-code-configuration-update-example
- key_count: 8
  name: Amazon Managed Service for Apache Flink Application Configuration Description Example
  slug: amazon-managed-apache-flink-application-configuration-description-example
- key_count: 7
  name: Amazon Managed Service for Apache Flink Application Configuration Example
  slug: amazon-managed-apache-flink-application-configuration-example
- key_count: 7
  name: Amazon Managed Service for Apache Flink Application Configuration Update Example
  slug: amazon-managed-apache-flink-application-configuration-update-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Application Description Example
  slug: amazon-managed-apache-flink-application-description-example
- key_count: 17
  name: Amazon Managed Service for Apache Flink Application Detail Example
  slug: amazon-managed-apache-flink-application-detail-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Application Maintenance Configuration Description Example
  slug: amazon-managed-apache-flink-application-maintenance-configuration-description-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Application Maintenance Configuration Update Example
  slug: amazon-managed-apache-flink-application-maintenance-configuration-update-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Application Maintenance Window End Time Example
  slug: amazon-managed-apache-flink-application-maintenance-window-end-time-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Application Maintenance Window Start Time Example
  slug: amazon-managed-apache-flink-application-maintenance-window-start-time-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Application Mode Example
  slug: amazon-managed-apache-flink-application-mode-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Application Name Example
  slug: amazon-managed-apache-flink-application-name-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Application Restore Configuration Example
  slug: amazon-managed-apache-flink-application-restore-configuration-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Application Restore Type Example
  slug: amazon-managed-apache-flink-application-restore-type-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Application Snapshot Configuration Description Example
  slug: amazon-managed-apache-flink-application-snapshot-configuration-description-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Application Snapshot Configuration Example
  slug: amazon-managed-apache-flink-application-snapshot-configuration-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Application Snapshot Configuration Update Example
  slug: amazon-managed-apache-flink-application-snapshot-configuration-update-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Application Status Example
  slug: amazon-managed-apache-flink-application-status-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Application Summaries Example
  slug: amazon-managed-apache-flink-application-summaries-example
- key_count: 6
  name: Amazon Managed Service for Apache Flink Application Summary Example
  slug: amazon-managed-apache-flink-application-summary-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Application Version Id Example
  slug: amazon-managed-apache-flink-application-version-id-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Application Version Summaries Example
  slug: amazon-managed-apache-flink-application-version-summaries-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Application Version Summary Example
  slug: amazon-managed-apache-flink-application-version-summary-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Artifact Type Example
  slug: amazon-managed-apache-flink-artifact-type-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Authorized Url Example
  slug: amazon-managed-apache-flink-authorized-url-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Base Path Example
  slug: amazon-managed-apache-flink-base-path-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Boolean Object Example
  slug: amazon-managed-apache-flink-boolean-object-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Bucket Arn Example
  slug: amazon-managed-apache-flink-bucket-arn-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Catalog Configuration Description Example
  slug: amazon-managed-apache-flink-catalog-configuration-description-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Catalog Configuration Example
  slug: amazon-managed-apache-flink-catalog-configuration-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Catalog Configuration Update Example
  slug: amazon-managed-apache-flink-catalog-configuration-update-example
- key_count: 4
  name: Amazon Managed Service for Apache Flink Checkpoint Configuration Description Example
  slug: amazon-managed-apache-flink-checkpoint-configuration-description-example
- key_count: 4
  name: Amazon Managed Service for Apache Flink Checkpoint Configuration Example
  slug: amazon-managed-apache-flink-checkpoint-configuration-example
- key_count: 4
  name: Amazon Managed Service for Apache Flink Checkpoint Configuration Update Example
  slug: amazon-managed-apache-flink-checkpoint-configuration-update-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Checkpoint Interval Example
  slug: amazon-managed-apache-flink-checkpoint-interval-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Cloud Watch Logging Option Description Example
  slug: amazon-managed-apache-flink-cloud-watch-logging-option-description-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Cloud Watch Logging Option Descriptions Example
  slug: amazon-managed-apache-flink-cloud-watch-logging-option-descriptions-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Cloud Watch Logging Option Example
  slug: amazon-managed-apache-flink-cloud-watch-logging-option-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Cloud Watch Logging Option Update Example
  slug: amazon-managed-apache-flink-cloud-watch-logging-option-update-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Cloud Watch Logging Option Updates Example
  slug: amazon-managed-apache-flink-cloud-watch-logging-option-updates-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Cloud Watch Logging Options Example
  slug: amazon-managed-apache-flink-cloud-watch-logging-options-example
- key_count: 4
  name: Amazon Managed Service for Apache Flink Code Content Description Example
  slug: amazon-managed-apache-flink-code-content-description-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Code Content Example
  slug: amazon-managed-apache-flink-code-content-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Code Content Type Example
  slug: amazon-managed-apache-flink-code-content-type-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Code Content Update Example
  slug: amazon-managed-apache-flink-code-content-update-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Code Md5 Example
  slug: amazon-managed-apache-flink-code-md5-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Code Size Example
  slug: amazon-managed-apache-flink-code-size-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Code Validation Exception Example
  slug: amazon-managed-apache-flink-code-validation-exception-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Concurrent Modification Exception Example
  slug: amazon-managed-apache-flink-concurrent-modification-exception-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Conditional Token Example
  slug: amazon-managed-apache-flink-conditional-token-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Configuration Type Example
  slug: amazon-managed-apache-flink-configuration-type-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Create Application Presigned Url Request Example
  slug: amazon-managed-apache-flink-create-application-presigned-url-request-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Create Application Presigned Url Response Example
  slug: amazon-managed-apache-flink-create-application-presigned-url-response-example
- key_count: 8
  name: Amazon Managed Service for Apache Flink Create Application Request Example
  slug: amazon-managed-apache-flink-create-application-request-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Create Application Response Example
  slug: amazon-managed-apache-flink-create-application-response-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Create Application Snapshot Request Example
  slug: amazon-managed-apache-flink-create-application-snapshot-request-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Create Application Snapshot Response Example
  slug: amazon-managed-apache-flink-create-application-snapshot-response-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Csv Mapping Parameters Example
  slug: amazon-managed-apache-flink-csv-mapping-parameters-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Custom Artifact Configuration Description Example
  slug: amazon-managed-apache-flink-custom-artifact-configuration-description-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Custom Artifact Configuration Example
  slug: amazon-managed-apache-flink-custom-artifact-configuration-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Custom Artifacts Configuration Description List Example
  slug: amazon-managed-apache-flink-custom-artifacts-configuration-description-list-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Custom Artifacts Configuration List Example
  slug: amazon-managed-apache-flink-custom-artifacts-configuration-list-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Database Arn Example
  slug: amazon-managed-apache-flink-database-arn-example
- key_count: 4
  name: Amazon Managed Service for Apache Flink Delete Application Cloud Watch Logging Option Request Example
  slug: amazon-managed-apache-flink-delete-application-cloud-watch-logging-option-request-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Delete Application Cloud Watch Logging Option Response Example
  slug: amazon-managed-apache-flink-delete-application-cloud-watch-logging-option-response-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Delete Application Input Processing Configuration Request Example
  slug: amazon-managed-apache-flink-delete-application-input-processing-configuration-request-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Delete Application Input Processing Configuration Response Example
  slug: amazon-managed-apache-flink-delete-application-input-processing-configuration-response-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Delete Application Output Request Example
  slug: amazon-managed-apache-flink-delete-application-output-request-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Delete Application Output Response Example
  slug: amazon-managed-apache-flink-delete-application-output-response-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Delete Application Reference Data Source Request Example
  slug: amazon-managed-apache-flink-delete-application-reference-data-source-request-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Delete Application Reference Data Source Response Example
  slug: amazon-managed-apache-flink-delete-application-reference-data-source-response-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Delete Application Request Example
  slug: amazon-managed-apache-flink-delete-application-request-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Delete Application Response Example
  slug: amazon-managed-apache-flink-delete-application-response-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Delete Application Snapshot Request Example
  slug: amazon-managed-apache-flink-delete-application-snapshot-request-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Delete Application Snapshot Response Example
  slug: amazon-managed-apache-flink-delete-application-snapshot-response-example
- key_count: 4
  name: Amazon Managed Service for Apache Flink Delete Application Vpc Configuration Request Example
  slug: amazon-managed-apache-flink-delete-application-vpc-configuration-request-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Delete Application Vpc Configuration Response Example
  slug: amazon-managed-apache-flink-delete-application-vpc-configuration-response-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Deploy As Application Configuration Description Example
  slug: amazon-managed-apache-flink-deploy-as-application-configuration-description-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Deploy As Application Configuration Example
  slug: amazon-managed-apache-flink-deploy-as-application-configuration-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Deploy As Application Configuration Update Example
  slug: amazon-managed-apache-flink-deploy-as-application-configuration-update-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Describe Application Request Example
  slug: amazon-managed-apache-flink-describe-application-request-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Describe Application Response Example
  slug: amazon-managed-apache-flink-describe-application-response-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Describe Application Snapshot Request Example
  slug: amazon-managed-apache-flink-describe-application-snapshot-request-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Describe Application Snapshot Response Example
  slug: amazon-managed-apache-flink-describe-application-snapshot-response-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Describe Application Version Request Example
  slug: amazon-managed-apache-flink-describe-application-version-request-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Describe Application Version Response Example
  slug: amazon-managed-apache-flink-describe-application-version-response-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Destination Schema Example
  slug: amazon-managed-apache-flink-destination-schema-example
- key_count: 5
  name: Amazon Managed Service for Apache Flink Discover Input Schema Request Example
  slug: amazon-managed-apache-flink-discover-input-schema-request-example
- key_count: 4
  name: Amazon Managed Service for Apache Flink Discover Input Schema Response Example
  slug: amazon-managed-apache-flink-discover-input-schema-response-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Environment Properties Example
  slug: amazon-managed-apache-flink-environment-properties-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Environment Property Descriptions Example
  slug: amazon-managed-apache-flink-environment-property-descriptions-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Environment Property Updates Example
  slug: amazon-managed-apache-flink-environment-property-updates-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink File Key Example
  slug: amazon-managed-apache-flink-file-key-example
- key_count: 4
  name: Amazon Managed Service for Apache Flink Flink Application Configuration Description Example
  slug: amazon-managed-apache-flink-flink-application-configuration-description-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Flink Application Configuration Example
  slug: amazon-managed-apache-flink-flink-application-configuration-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Flink Application Configuration Update Example
  slug: amazon-managed-apache-flink-flink-application-configuration-update-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Flink Run Configuration Example
  slug: amazon-managed-apache-flink-flink-run-configuration-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Glue Data Catalog Configuration Description Example
  slug: amazon-managed-apache-flink-glue-data-catalog-configuration-description-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Glue Data Catalog Configuration Example
  slug: amazon-managed-apache-flink-glue-data-catalog-configuration-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Glue Data Catalog Configuration Update Example
  slug: amazon-managed-apache-flink-glue-data-catalog-configuration-update-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Id Example
  slug: amazon-managed-apache-flink-id-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink In App Stream Name Example
  slug: amazon-managed-apache-flink-in-app-stream-name-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink In App Stream Names Example
  slug: amazon-managed-apache-flink-in-app-stream-names-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink In App Table Name Example
  slug: amazon-managed-apache-flink-in-app-table-name-example
- key_count: 9
  name: Amazon Managed Service for Apache Flink Input Description Example
  slug: amazon-managed-apache-flink-input-description-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Input Descriptions Example
  slug: amazon-managed-apache-flink-input-descriptions-example
- key_count: 6
  name: Amazon Managed Service for Apache Flink Input Example
  slug: amazon-managed-apache-flink-input-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Input Lambda Processor Description Example
  slug: amazon-managed-apache-flink-input-lambda-processor-description-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Input Lambda Processor Example
  slug: amazon-managed-apache-flink-input-lambda-processor-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Input Lambda Processor Update Example
  slug: amazon-managed-apache-flink-input-lambda-processor-update-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Input Parallelism Count Example
  slug: amazon-managed-apache-flink-input-parallelism-count-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Input Parallelism Example
  slug: amazon-managed-apache-flink-input-parallelism-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Input Parallelism Update Example
  slug: amazon-managed-apache-flink-input-parallelism-update-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Input Processing Configuration Description Example
  slug: amazon-managed-apache-flink-input-processing-configuration-description-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Input Processing Configuration Example
  slug: amazon-managed-apache-flink-input-processing-configuration-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Input Processing Configuration Update Example
  slug: amazon-managed-apache-flink-input-processing-configuration-update-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Input Schema Update Example
  slug: amazon-managed-apache-flink-input-schema-update-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Input Starting Position Configuration Example
  slug: amazon-managed-apache-flink-input-starting-position-configuration-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Input Starting Position Example
  slug: amazon-managed-apache-flink-input-starting-position-example
- key_count: 7
  name: Amazon Managed Service for Apache Flink Input Update Example
  slug: amazon-managed-apache-flink-input-update-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Input Updates Example
  slug: amazon-managed-apache-flink-input-updates-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Inputs Example
  slug: amazon-managed-apache-flink-inputs-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Invalid Application Configuration Exception Example
  slug: amazon-managed-apache-flink-invalid-application-configuration-exception-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Invalid Argument Exception Example
  slug: amazon-managed-apache-flink-invalid-argument-exception-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Invalid Request Exception Example
  slug: amazon-managed-apache-flink-invalid-request-exception-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Job Plan Description Example
  slug: amazon-managed-apache-flink-job-plan-description-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Json Mapping Parameters Example
  slug: amazon-managed-apache-flink-json-mapping-parameters-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Kinesis Analytics Arn Example
  slug: amazon-managed-apache-flink-kinesis-analytics-arn-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Kinesis Firehose Input Description Example
  slug: amazon-managed-apache-flink-kinesis-firehose-input-description-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Kinesis Firehose Input Example
  slug: amazon-managed-apache-flink-kinesis-firehose-input-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Kinesis Firehose Input Update Example
  slug: amazon-managed-apache-flink-kinesis-firehose-input-update-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Kinesis Firehose Output Description Example
  slug: amazon-managed-apache-flink-kinesis-firehose-output-description-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Kinesis Firehose Output Example
  slug: amazon-managed-apache-flink-kinesis-firehose-output-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Kinesis Firehose Output Update Example
  slug: amazon-managed-apache-flink-kinesis-firehose-output-update-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Kinesis Streams Input Description Example
  slug: amazon-managed-apache-flink-kinesis-streams-input-description-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Kinesis Streams Input Example
  slug: amazon-managed-apache-flink-kinesis-streams-input-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Kinesis Streams Input Update Example
  slug: amazon-managed-apache-flink-kinesis-streams-input-update-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Kinesis Streams Output Description Example
  slug: amazon-managed-apache-flink-kinesis-streams-output-description-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Kinesis Streams Output Example
  slug: amazon-managed-apache-flink-kinesis-streams-output-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Kinesis Streams Output Update Example
  slug: amazon-managed-apache-flink-kinesis-streams-output-update-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Lambda Output Description Example
  slug: amazon-managed-apache-flink-lambda-output-description-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Lambda Output Example
  slug: amazon-managed-apache-flink-lambda-output-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Lambda Output Update Example
  slug: amazon-managed-apache-flink-lambda-output-update-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Limit Exceeded Exception Example
  slug: amazon-managed-apache-flink-limit-exceeded-exception-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink List Application Snapshots Request Example
  slug: amazon-managed-apache-flink-list-application-snapshots-request-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink List Application Snapshots Response Example
  slug: amazon-managed-apache-flink-list-application-snapshots-response-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink List Application Versions Input Limit Example
  slug: amazon-managed-apache-flink-list-application-versions-input-limit-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink List Application Versions Request Example
  slug: amazon-managed-apache-flink-list-application-versions-request-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink List Application Versions Response Example
  slug: amazon-managed-apache-flink-list-application-versions-response-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink List Applications Input Limit Example
  slug: amazon-managed-apache-flink-list-applications-input-limit-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink List Applications Request Example
  slug: amazon-managed-apache-flink-list-applications-request-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink List Applications Response Example
  slug: amazon-managed-apache-flink-list-applications-response-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink List Snapshots Input Limit Example
  slug: amazon-managed-apache-flink-list-snapshots-input-limit-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink List Tags For Resource Request Example
  slug: amazon-managed-apache-flink-list-tags-for-resource-request-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink List Tags For Resource Response Example
  slug: amazon-managed-apache-flink-list-tags-for-resource-response-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Log Level Example
  slug: amazon-managed-apache-flink-log-level-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Log Stream Arn Example
  slug: amazon-managed-apache-flink-log-stream-arn-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Mapping Parameters Example
  slug: amazon-managed-apache-flink-mapping-parameters-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Maven Artifact Id Example
  slug: amazon-managed-apache-flink-maven-artifact-id-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Maven Group Id Example
  slug: amazon-managed-apache-flink-maven-group-id-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Maven Reference Example
  slug: amazon-managed-apache-flink-maven-reference-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Maven Version Example
  slug: amazon-managed-apache-flink-maven-version-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Metrics Level Example
  slug: amazon-managed-apache-flink-metrics-level-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Min Pause Between Checkpoints Example
  slug: amazon-managed-apache-flink-min-pause-between-checkpoints-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Monitoring Configuration Description Example
  slug: amazon-managed-apache-flink-monitoring-configuration-description-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Monitoring Configuration Example
  slug: amazon-managed-apache-flink-monitoring-configuration-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Monitoring Configuration Update Example
  slug: amazon-managed-apache-flink-monitoring-configuration-update-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Next Token Example
  slug: amazon-managed-apache-flink-next-token-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Object Version Example
  slug: amazon-managed-apache-flink-object-version-example
- key_count: 6
  name: Amazon Managed Service for Apache Flink Output Description Example
  slug: amazon-managed-apache-flink-output-description-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Output Descriptions Example
  slug: amazon-managed-apache-flink-output-descriptions-example
- key_count: 5
  name: Amazon Managed Service for Apache Flink Output Example
  slug: amazon-managed-apache-flink-output-example
- key_count: 6
  name: Amazon Managed Service for Apache Flink Output Update Example
  slug: amazon-managed-apache-flink-output-update-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Output Updates Example
  slug: amazon-managed-apache-flink-output-updates-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Outputs Example
  slug: amazon-managed-apache-flink-outputs-example
- key_count: 5
  name: Amazon Managed Service for Apache Flink Parallelism Configuration Description Example
  slug: amazon-managed-apache-flink-parallelism-configuration-description-example
- key_count: 4
  name: Amazon Managed Service for Apache Flink Parallelism Configuration Example
  slug: amazon-managed-apache-flink-parallelism-configuration-example
- key_count: 4
  name: Amazon Managed Service for Apache Flink Parallelism Configuration Update Example
  slug: amazon-managed-apache-flink-parallelism-configuration-update-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Parallelism Example
  slug: amazon-managed-apache-flink-parallelism-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Parallelism Per Kpu Example
  slug: amazon-managed-apache-flink-parallelism-per-kpu-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Parsed Input Record Example
  slug: amazon-managed-apache-flink-parsed-input-record-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Parsed Input Record Field Example
  slug: amazon-managed-apache-flink-parsed-input-record-field-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Parsed Input Records Example
  slug: amazon-managed-apache-flink-parsed-input-records-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Processed Input Record Example
  slug: amazon-managed-apache-flink-processed-input-record-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Processed Input Records Example
  slug: amazon-managed-apache-flink-processed-input-records-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Property Group Example
  slug: amazon-managed-apache-flink-property-group-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Property Groups Example
  slug: amazon-managed-apache-flink-property-groups-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Property Key Example
  slug: amazon-managed-apache-flink-property-key-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Property Map Example
  slug: amazon-managed-apache-flink-property-map-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Property Value Example
  slug: amazon-managed-apache-flink-property-value-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Raw Input Record Example
  slug: amazon-managed-apache-flink-raw-input-record-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Raw Input Records Example
  slug: amazon-managed-apache-flink-raw-input-records-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Record Column Delimiter Example
  slug: amazon-managed-apache-flink-record-column-delimiter-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Record Column Example
  slug: amazon-managed-apache-flink-record-column-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Record Column Mapping Example
  slug: amazon-managed-apache-flink-record-column-mapping-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Record Column Name Example
  slug: amazon-managed-apache-flink-record-column-name-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Record Column Sql Type Example
  slug: amazon-managed-apache-flink-record-column-sql-type-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Record Columns Example
  slug: amazon-managed-apache-flink-record-columns-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Record Encoding Example
  slug: amazon-managed-apache-flink-record-encoding-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Record Format Example
  slug: amazon-managed-apache-flink-record-format-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Record Format Type Example
  slug: amazon-managed-apache-flink-record-format-type-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Record Row Delimiter Example
  slug: amazon-managed-apache-flink-record-row-delimiter-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Record Row Path Example
  slug: amazon-managed-apache-flink-record-row-path-example
- key_count: 4
  name: Amazon Managed Service for Apache Flink Reference Data Source Description Example
  slug: amazon-managed-apache-flink-reference-data-source-description-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Reference Data Source Descriptions Example
  slug: amazon-managed-apache-flink-reference-data-source-descriptions-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Reference Data Source Example
  slug: amazon-managed-apache-flink-reference-data-source-example
- key_count: 4
  name: Amazon Managed Service for Apache Flink Reference Data Source Update Example
  slug: amazon-managed-apache-flink-reference-data-source-update-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Reference Data Source Updates Example
  slug: amazon-managed-apache-flink-reference-data-source-updates-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Reference Data Sources Example
  slug: amazon-managed-apache-flink-reference-data-sources-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Resource Arn Example
  slug: amazon-managed-apache-flink-resource-arn-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Resource In Use Exception Example
  slug: amazon-managed-apache-flink-resource-in-use-exception-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Resource Not Found Exception Example
  slug: amazon-managed-apache-flink-resource-not-found-exception-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Resource Provisioned Throughput Exceeded Exception Example
  slug: amazon-managed-apache-flink-resource-provisioned-throughput-exceeded-exception-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Role Arn Example
  slug: amazon-managed-apache-flink-role-arn-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Rollback Application Request Example
  slug: amazon-managed-apache-flink-rollback-application-request-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Rollback Application Response Example
  slug: amazon-managed-apache-flink-rollback-application-response-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Run Configuration Description Example
  slug: amazon-managed-apache-flink-run-configuration-description-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Run Configuration Example
  slug: amazon-managed-apache-flink-run-configuration-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Run Configuration Update Example
  slug: amazon-managed-apache-flink-run-configuration-update-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Runtime Environment Example
  slug: amazon-managed-apache-flink-runtime-environment-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink S3 Application Code Location Description Example
  slug: amazon-managed-apache-flink-s3-application-code-location-description-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink S3 Configuration Example
  slug: amazon-managed-apache-flink-s3-configuration-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink S3 Content Base Location Description Example
  slug: amazon-managed-apache-flink-s3-content-base-location-description-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink S3 Content Base Location Example
  slug: amazon-managed-apache-flink-s3-content-base-location-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink S3 Content Base Location Update Example
  slug: amazon-managed-apache-flink-s3-content-base-location-update-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink S3 Content Location Example
  slug: amazon-managed-apache-flink-s3-content-location-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink S3 Content Location Update Example
  slug: amazon-managed-apache-flink-s3-content-location-update-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink S3 Reference Data Source Description Example
  slug: amazon-managed-apache-flink-s3-reference-data-source-description-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink S3 Reference Data Source Example
  slug: amazon-managed-apache-flink-s3-reference-data-source-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink S3 Reference Data Source Update Example
  slug: amazon-managed-apache-flink-s3-reference-data-source-update-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Security Group Id Example
  slug: amazon-managed-apache-flink-security-group-id-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Security Group Ids Example
  slug: amazon-managed-apache-flink-security-group-ids-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Service Unavailable Exception Example
  slug: amazon-managed-apache-flink-service-unavailable-exception-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Session Expiration Duration In Seconds Example
  slug: amazon-managed-apache-flink-session-expiration-duration-in-seconds-example
- key_count: 4
  name: Amazon Managed Service for Apache Flink Snapshot Details Example
  slug: amazon-managed-apache-flink-snapshot-details-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Snapshot Name Example
  slug: amazon-managed-apache-flink-snapshot-name-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Snapshot Status Example
  slug: amazon-managed-apache-flink-snapshot-status-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Snapshot Summaries Example
  slug: amazon-managed-apache-flink-snapshot-summaries-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Source Schema Example
  slug: amazon-managed-apache-flink-source-schema-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Sql Application Configuration Description Example
  slug: amazon-managed-apache-flink-sql-application-configuration-description-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Sql Application Configuration Example
  slug: amazon-managed-apache-flink-sql-application-configuration-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Sql Application Configuration Update Example
  slug: amazon-managed-apache-flink-sql-application-configuration-update-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Sql Run Configuration Example
  slug: amazon-managed-apache-flink-sql-run-configuration-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Sql Run Configurations Example
  slug: amazon-managed-apache-flink-sql-run-configurations-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Start Application Request Example
  slug: amazon-managed-apache-flink-start-application-request-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Start Application Response Example
  slug: amazon-managed-apache-flink-start-application-response-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Stop Application Request Example
  slug: amazon-managed-apache-flink-stop-application-request-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Stop Application Response Example
  slug: amazon-managed-apache-flink-stop-application-response-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Subnet Id Example
  slug: amazon-managed-apache-flink-subnet-id-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Subnet Ids Example
  slug: amazon-managed-apache-flink-subnet-ids-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Tag Example
  slug: amazon-managed-apache-flink-tag-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Tag Key Example
  slug: amazon-managed-apache-flink-tag-key-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Tag Keys Example
  slug: amazon-managed-apache-flink-tag-keys-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Tag Resource Request Example
  slug: amazon-managed-apache-flink-tag-resource-request-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Tag Resource Response Example
  slug: amazon-managed-apache-flink-tag-resource-response-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Tag Value Example
  slug: amazon-managed-apache-flink-tag-value-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Tags Example
  slug: amazon-managed-apache-flink-tags-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Text Content Example
  slug: amazon-managed-apache-flink-text-content-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Timestamp Example
  slug: amazon-managed-apache-flink-timestamp-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Too Many Tags Exception Example
  slug: amazon-managed-apache-flink-too-many-tags-exception-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Unable To Detect Schema Exception Example
  slug: amazon-managed-apache-flink-unable-to-detect-schema-exception-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Unsupported Operation Exception Example
  slug: amazon-managed-apache-flink-unsupported-operation-exception-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Untag Resource Request Example
  slug: amazon-managed-apache-flink-untag-resource-request-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Untag Resource Response Example
  slug: amazon-managed-apache-flink-untag-resource-response-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Update Application Maintenance Configuration Request Example
  slug: amazon-managed-apache-flink-update-application-maintenance-configuration-request-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Update Application Maintenance Configuration Response Example
  slug: amazon-managed-apache-flink-update-application-maintenance-configuration-response-example
- key_count: 7
  name: Amazon Managed Service for Apache Flink Update Application Request Example
  slug: amazon-managed-apache-flink-update-application-request-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Update Application Response Example
  slug: amazon-managed-apache-flink-update-application-response-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Url Type Example
  slug: amazon-managed-apache-flink-url-type-example
- key_count: 4
  name: Amazon Managed Service for Apache Flink Vpc Configuration Description Example
  slug: amazon-managed-apache-flink-vpc-configuration-description-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Vpc Configuration Descriptions Example
  slug: amazon-managed-apache-flink-vpc-configuration-descriptions-example
- key_count: 2
  name: Amazon Managed Service for Apache Flink Vpc Configuration Example
  slug: amazon-managed-apache-flink-vpc-configuration-example
- key_count: 3
  name: Amazon Managed Service for Apache Flink Vpc Configuration Update Example
  slug: amazon-managed-apache-flink-vpc-configuration-update-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Vpc Configuration Updates Example
  slug: amazon-managed-apache-flink-vpc-configuration-updates-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Vpc Configurations Example
  slug: amazon-managed-apache-flink-vpc-configurations-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Vpc Id Example
  slug: amazon-managed-apache-flink-vpc-id-example
- key_count: 4
  name: Amazon Managed Service for Apache Flink Zeppelin Application Configuration Description Example
  slug: amazon-managed-apache-flink-zeppelin-application-configuration-description-example
- key_count: 4
  name: Amazon Managed Service for Apache Flink Zeppelin Application Configuration Example
  slug: amazon-managed-apache-flink-zeppelin-application-configuration-example
- key_count: 4
  name: Amazon Managed Service for Apache Flink Zeppelin Application Configuration Update Example
  slug: amazon-managed-apache-flink-zeppelin-application-configuration-update-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Zeppelin Monitoring Configuration Description Example
  slug: amazon-managed-apache-flink-zeppelin-monitoring-configuration-description-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Zeppelin Monitoring Configuration Example
  slug: amazon-managed-apache-flink-zeppelin-monitoring-configuration-example
- key_count: 1
  name: Amazon Managed Service for Apache Flink Zeppelin Monitoring Configuration Update Example
  slug: amazon-managed-apache-flink-zeppelin-monitoring-configuration-update-example
- key_count: 0
  name: Amazon Managed Service for Apache Flink Zip File Content Example
  slug: amazon-managed-apache-flink-zip-file-content-example
features:
- description: Run Apache Flink applications without managing infrastructure, patching, or capacity planning.
  name: Fully Managed Apache Flink
- description: Automatically scales application parallelism based on streaming data volume.
  name: Auto Scaling
- description: Create point-in-time snapshots of application state for fault tolerance and version management.
  name: Application Snapshots
- description: Deploy Flink applications within a VPC for secure access to private data sources.
  name: VPC Integration
- description: Connect to Kinesis Data Streams, Kinesis Data Firehose, MSK, and S3 as data sources.
  name: Multiple Input Sources
finops:
- has_sources: true
  method: derived
  name: Amazon Managed Service for Apache Flink Finops
  primary_unit: gb-month
  service_category: ''
  slug: amazon-managed-apache-flink-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-managed-apache-flink.png
integrations:
- description: Use Kinesis streams as input sources for Flink applications.
  name: Amazon Kinesis Data Streams
- description: Connect to managed Kafka clusters as input sources.
  name: Amazon MSK
- description: Read reference data from S3 and write output to S3 buckets.
  name: Amazon S3
- description: Monitor application metrics and logs in CloudWatch.
  name: Amazon CloudWatch
json_schemas:
- name: AddApplicationCloudWatchLoggingOptionRequest
  property_count: 4
  slug: amazon-managed-apache-flink-add-application-cloud-watch-logging-option-request
- name: AddApplicationCloudWatchLoggingOptionResponse
  property_count: 3
  slug: amazon-managed-apache-flink-add-application-cloud-watch-logging-option-response
- name: AddApplicationInputProcessingConfigurationRequest
  property_count: 4
  slug: amazon-managed-apache-flink-add-application-input-processing-configuration-request
- name: AddApplicationInputProcessingConfigurationResponse
  property_count: 4
  slug: amazon-managed-apache-flink-add-application-input-processing-configuration-response
- name: AddApplicationInputRequest
  property_count: 3
  slug: amazon-managed-apache-flink-add-application-input-request
- name: AddApplicationInputResponse
  property_count: 3
  slug: amazon-managed-apache-flink-add-application-input-response
- name: AddApplicationOutputRequest
  property_count: 3
  slug: amazon-managed-apache-flink-add-application-output-request
- name: AddApplicationOutputResponse
  property_count: 3
  slug: amazon-managed-apache-flink-add-application-output-response
- name: AddApplicationReferenceDataSourceRequest
  property_count: 3
  slug: amazon-managed-apache-flink-add-application-reference-data-source-request
- name: AddApplicationReferenceDataSourceResponse
  property_count: 3
  slug: amazon-managed-apache-flink-add-application-reference-data-source-response
- name: AddApplicationVpcConfigurationRequest
  property_count: 4
  slug: amazon-managed-apache-flink-add-application-vpc-configuration-request
- name: AddApplicationVpcConfigurationResponse
  property_count: 3
  slug: amazon-managed-apache-flink-add-application-vpc-configuration-response
- name: ApplicationCodeConfigurationDescription
  property_count: 2
  slug: amazon-managed-apache-flink-application-code-configuration-description
- name: ApplicationCodeConfiguration
  property_count: 2
  slug: amazon-managed-apache-flink-application-code-configuration
- name: ApplicationCodeConfigurationUpdate
  property_count: 2
  slug: amazon-managed-apache-flink-application-code-configuration-update
- name: ApplicationConfigurationDescription
  property_count: 8
  slug: amazon-managed-apache-flink-application-configuration-description
- name: ApplicationConfiguration
  property_count: 7
  slug: amazon-managed-apache-flink-application-configuration
- name: ApplicationConfigurationUpdate
  property_count: 7
  slug: amazon-managed-apache-flink-application-configuration-update
- name: ApplicationDescription
  property_count: 0
  slug: amazon-managed-apache-flink-application-description
- name: ApplicationDetail
  property_count: 17
  slug: amazon-managed-apache-flink-application-detail
- name: ApplicationMaintenanceConfigurationDescription
  property_count: 2
  slug: amazon-managed-apache-flink-application-maintenance-configuration-description
- name: ApplicationMaintenanceConfigurationUpdate
  property_count: 1
  slug: amazon-managed-apache-flink-application-maintenance-configuration-update
- name: ApplicationMaintenanceWindowEndTime
  property_count: 0
  slug: amazon-managed-apache-flink-application-maintenance-window-end-time
- name: ApplicationMaintenanceWindowStartTime
  property_count: 0
  slug: amazon-managed-apache-flink-application-maintenance-window-start-time
- name: ApplicationMode
  property_count: 0
  slug: amazon-managed-apache-flink-application-mode
- name: ApplicationName
  property_count: 0
  slug: amazon-managed-apache-flink-application-name
- name: ApplicationRestoreConfiguration
  property_count: 2
  slug: amazon-managed-apache-flink-application-restore-configuration
- name: ApplicationRestoreType
  property_count: 0
  slug: amazon-managed-apache-flink-application-restore-type
- name: ApplicationSnapshotConfigurationDescription
  property_count: 1
  slug: amazon-managed-apache-flink-application-snapshot-configuration-description
- name: ApplicationSnapshotConfiguration
  property_count: 1
  slug: amazon-managed-apache-flink-application-snapshot-configuration
- name: ApplicationSnapshotConfigurationUpdate
  property_count: 1
  slug: amazon-managed-apache-flink-application-snapshot-configuration-update
- name: ApplicationStatus
  property_count: 0
  slug: amazon-managed-apache-flink-application-status
- name: ApplicationSummaries
  property_count: 0
  slug: amazon-managed-apache-flink-application-summaries
- name: ApplicationSummary
  property_count: 6
  slug: amazon-managed-apache-flink-application-summary
- name: ApplicationVersionId
  property_count: 0
  slug: amazon-managed-apache-flink-application-version-id
- name: ApplicationVersionSummaries
  property_count: 0
  slug: amazon-managed-apache-flink-application-version-summaries
- name: ApplicationVersionSummary
  property_count: 2
  slug: amazon-managed-apache-flink-application-version-summary
- name: ArtifactType
  property_count: 0
  slug: amazon-managed-apache-flink-artifact-type
- name: AuthorizedUrl
  property_count: 0
  slug: amazon-managed-apache-flink-authorized-url
- name: BasePath
  property_count: 0
  slug: amazon-managed-apache-flink-base-path
- name: BooleanObject
  property_count: 0
  slug: amazon-managed-apache-flink-boolean-object
- name: BucketARN
  property_count: 0
  slug: amazon-managed-apache-flink-bucket-arn
- name: CatalogConfigurationDescription
  property_count: 1
  slug: amazon-managed-apache-flink-catalog-configuration-description
- name: CatalogConfiguration
  property_count: 1
  slug: amazon-managed-apache-flink-catalog-configuration
- name: CatalogConfigurationUpdate
  property_count: 1
  slug: amazon-managed-apache-flink-catalog-configuration-update
- name: CheckpointConfigurationDescription
  property_count: 4
  slug: amazon-managed-apache-flink-checkpoint-configuration-description
- name: CheckpointConfiguration
  property_count: 4
  slug: amazon-managed-apache-flink-checkpoint-configuration
- name: CheckpointConfigurationUpdate
  property_count: 4
  slug: amazon-managed-apache-flink-checkpoint-configuration-update
- name: CheckpointInterval
  property_count: 0
  slug: amazon-managed-apache-flink-checkpoint-interval
- name: CloudWatchLoggingOptionDescription
  property_count: 3
  slug: amazon-managed-apache-flink-cloud-watch-logging-option-description
- name: CloudWatchLoggingOptionDescriptions
  property_count: 0
  slug: amazon-managed-apache-flink-cloud-watch-logging-option-descriptions
- name: CloudWatchLoggingOption
  property_count: 1
  slug: amazon-managed-apache-flink-cloud-watch-logging-option
- name: CloudWatchLoggingOptionUpdate
  property_count: 2
  slug: amazon-managed-apache-flink-cloud-watch-logging-option-update
- name: CloudWatchLoggingOptionUpdates
  property_count: 0
  slug: amazon-managed-apache-flink-cloud-watch-logging-option-updates
- name: CloudWatchLoggingOptions
  property_count: 0
  slug: amazon-managed-apache-flink-cloud-watch-logging-options
- name: CodeContentDescription
  property_count: 4
  slug: amazon-managed-apache-flink-code-content-description
- name: CodeContent
  property_count: 3
  slug: amazon-managed-apache-flink-code-content
- name: CodeContentType
  property_count: 0
  slug: amazon-managed-apache-flink-code-content-type
- name: CodeContentUpdate
  property_count: 3
  slug: amazon-managed-apache-flink-code-content-update
- name: CodeMD5
  property_count: 0
  slug: amazon-managed-apache-flink-code-md5
- name: CodeSize
  property_count: 0
  slug: amazon-managed-apache-flink-code-size
- name: CodeValidationException
  property_count: 0
  slug: amazon-managed-apache-flink-code-validation-exception
- name: ConcurrentModificationException
  property_count: 0
  slug: amazon-managed-apache-flink-concurrent-modification-exception
- name: ConditionalToken
  property_count: 0
  slug: amazon-managed-apache-flink-conditional-token
- name: ConfigurationType
  property_count: 0
  slug: amazon-managed-apache-flink-configuration-type
- name: CreateApplicationPresignedUrlRequest
  property_count: 3
  slug: amazon-managed-apache-flink-create-application-presigned-url-request
- name: CreateApplicationPresignedUrlResponse
  property_count: 1
  slug: amazon-managed-apache-flink-create-application-presigned-url-response
- name: CreateApplicationRequest
  property_count: 8
  slug: amazon-managed-apache-flink-create-application-request
- name: CreateApplicationResponse
  property_count: 1
  slug: amazon-managed-apache-flink-create-application-response
- name: CreateApplicationSnapshotRequest
  property_count: 2
  slug: amazon-managed-apache-flink-create-application-snapshot-request
- name: CreateApplicationSnapshotResponse
  property_count: 0
  slug: amazon-managed-apache-flink-create-application-snapshot-response
- name: CreateSnapshotRequest
  property_count: 4
  slug: amazon-managed-apache-flink-create-snapshot-request
- name: CreateSnapshotResponse
  property_count: 4
  slug: amazon-managed-apache-flink-create-snapshot-response
- name: CSVMappingParameters
  property_count: 2
  slug: amazon-managed-apache-flink-csv-mapping-parameters
- name: CustomArtifactConfigurationDescription
  property_count: 3
  slug: amazon-managed-apache-flink-custom-artifact-configuration-description
- name: CustomArtifactConfiguration
  property_count: 3
  slug: amazon-managed-apache-flink-custom-artifact-configuration
- name: CustomArtifactsConfigurationDescriptionList
  property_count: 0
  slug: amazon-managed-apache-flink-custom-artifacts-configuration-description-list
- name: CustomArtifactsConfigurationList
  property_count: 0
  slug: amazon-managed-apache-flink-custom-artifacts-configuration-list
- name: DatabaseARN
  property_count: 0
  slug: amazon-managed-apache-flink-database-arn
- name: DeleteApplicationCloudWatchLoggingOptionRequest
  property_count: 4
  slug: amazon-managed-apache-flink-delete-application-cloud-watch-logging-option-request
- name: DeleteApplicationCloudWatchLoggingOptionResponse
  property_count: 3
  slug: amazon-managed-apache-flink-delete-application-cloud-watch-logging-option-response
- name: DeleteApplicationInputProcessingConfigurationRequest
  property_count: 3
  slug: amazon-managed-apache-flink-delete-application-input-processing-configuration-request
- name: DeleteApplicationInputProcessingConfigurationResponse
  property_count: 2
  slug: amazon-managed-apache-flink-delete-application-input-processing-configuration-response
- name: DeleteApplicationOutputRequest
  property_count: 3
  slug: amazon-managed-apache-flink-delete-application-output-request
- name: DeleteApplicationOutputResponse
  property_count: 2
  slug: amazon-managed-apache-flink-delete-application-output-response
- name: DeleteApplicationReferenceDataSourceRequest
  property_count: 3
  slug: amazon-managed-apache-flink-delete-application-reference-data-source-request
- name: DeleteApplicationReferenceDataSourceResponse
  property_count: 2
  slug: amazon-managed-apache-flink-delete-application-reference-data-source-response
- name: DeleteApplicationRequest
  property_count: 2
  slug: amazon-managed-apache-flink-delete-application-request
- name: DeleteApplicationResponse
  property_count: 0
  slug: amazon-managed-apache-flink-delete-application-response
- name: DeleteApplicationSnapshotRequest
  property_count: 3
  slug: amazon-managed-apache-flink-delete-application-snapshot-request
- name: DeleteApplicationSnapshotResponse
  property_count: 0
  slug: amazon-managed-apache-flink-delete-application-snapshot-response
- name: DeleteApplicationVpcConfigurationRequest
  property_count: 4
  slug: amazon-managed-apache-flink-delete-application-vpc-configuration-request
- name: DeleteApplicationVpcConfigurationResponse
  property_count: 2
  slug: amazon-managed-apache-flink-delete-application-vpc-configuration-response
- name: DeleteSnapshotResponse
  property_count: 4
  slug: amazon-managed-apache-flink-delete-snapshot-response
- name: DeployAsApplicationConfigurationDescription
  property_count: 1
  slug: amazon-managed-apache-flink-deploy-as-application-configuration-description
- name: DeployAsApplicationConfiguration
  property_count: 1
  slug: amazon-managed-apache-flink-deploy-as-application-configuration
- name: DeployAsApplicationConfigurationUpdate
  property_count: 1
  slug: amazon-managed-apache-flink-deploy-as-application-configuration-update
- name: DescribeApplicationRequest
  property_count: 2
  slug: amazon-managed-apache-flink-describe-application-request
- name: DescribeApplicationResponse
  property_count: 1
  slug: amazon-managed-apache-flink-describe-application-response
- name: DescribeApplicationSnapshotRequest
  property_count: 2
  slug: amazon-managed-apache-flink-describe-application-snapshot-request
- name: DescribeApplicationSnapshotResponse
  property_count: 1
  slug: amazon-managed-apache-flink-describe-application-snapshot-response
- name: DescribeApplicationVersionRequest
  property_count: 2
  slug: amazon-managed-apache-flink-describe-application-version-request
- name: DescribeApplicationVersionResponse
  property_count: 1
  slug: amazon-managed-apache-flink-describe-application-version-response
- name: DestinationSchema
  property_count: 1
  slug: amazon-managed-apache-flink-destination-schema
- name: DiscoverInputSchemaRequest
  property_count: 5
  slug: amazon-managed-apache-flink-discover-input-schema-request
- name: DiscoverInputSchemaResponse
  property_count: 4
  slug: amazon-managed-apache-flink-discover-input-schema-response
- name: EnvironmentProperties
  property_count: 1
  slug: amazon-managed-apache-flink-environment-properties
- name: EnvironmentPropertyDescriptions
  property_count: 1
  slug: amazon-managed-apache-flink-environment-property-descriptions
- name: EnvironmentPropertyUpdates
  property_count: 1
  slug: amazon-managed-apache-flink-environment-property-updates
- name: FileKey
  property_count: 0
  slug: amazon-managed-apache-flink-file-key
- name: FlinkApplicationConfigurationDescription
  property_count: 4
  slug: amazon-managed-apache-flink-flink-application-configuration-description
- name: FlinkApplicationConfiguration
  property_count: 3
  slug: amazon-managed-apache-flink-flink-application-configuration
- name: FlinkApplicationConfigurationUpdate
  property_count: 3
  slug: amazon-managed-apache-flink-flink-application-configuration-update
- name: FlinkRunConfiguration
  property_count: 1
  slug: amazon-managed-apache-flink-flink-run-configuration
- name: GlueDataCatalogConfigurationDescription
  property_count: 1
  slug: amazon-managed-apache-flink-glue-data-catalog-configuration-description
- name: GlueDataCatalogConfiguration
  property_count: 1
  slug: amazon-managed-apache-flink-glue-data-catalog-configuration
- name: GlueDataCatalogConfigurationUpdate
  property_count: 1
  slug: amazon-managed-apache-flink-glue-data-catalog-configuration-update
- name: Id
  property_count: 0
  slug: amazon-managed-apache-flink-id
- name: ImportSnapshotRequest
  property_count: 6
  slug: amazon-managed-apache-flink-import-snapshot-request
- name: ImportSnapshotResponse
  property_count: 4
  slug: amazon-managed-apache-flink-import-snapshot-response
- name: InAppStreamName
  property_count: 0
  slug: amazon-managed-apache-flink-in-app-stream-name
- name: InAppStreamNames
  property_count: 0
  slug: amazon-managed-apache-flink-in-app-stream-names
- name: InAppTableName
  property_count: 0
  slug: amazon-managed-apache-flink-in-app-table-name
- name: InputDescription
  property_count: 9
  slug: amazon-managed-apache-flink-input-description
- name: InputDescriptions
  property_count: 0
  slug: amazon-managed-apache-flink-input-descriptions
- name: InputLambdaProcessorDescription
  property_count: 2
  slug: amazon-managed-apache-flink-input-lambda-processor-description
- name: InputLambdaProcessor
  property_count: 1
  slug: amazon-managed-apache-flink-input-lambda-processor
- name: InputLambdaProcessorUpdate
  property_count: 1
  slug: amazon-managed-apache-flink-input-lambda-processor-update
- name: InputParallelismCount
  property_count: 0
  slug: amazon-managed-apache-flink-input-parallelism-count
- name: InputParallelism
  property_count: 1
  slug: amazon-managed-apache-flink-input-parallelism
- name: InputParallelismUpdate
  property_count: 1
  slug: amazon-managed-apache-flink-input-parallelism-update
- name: InputProcessingConfigurationDescription
  property_count: 1
  slug: amazon-managed-apache-flink-input-processing-configuration-description
- name: InputProcessingConfiguration
  property_count: 1
  slug: amazon-managed-apache-flink-input-processing-configuration
- name: InputProcessingConfigurationUpdate
  property_count: 1
  slug: amazon-managed-apache-flink-input-processing-configuration-update
- name: InputSchemaUpdate
  property_count: 3
  slug: amazon-managed-apache-flink-input-schema-update
- name: Input
  property_count: 6
  slug: amazon-managed-apache-flink-input
- name: InputStartingPositionConfiguration
  property_count: 1
  slug: amazon-managed-apache-flink-input-starting-position-configuration
- name: InputStartingPosition
  property_count: 0
  slug: amazon-managed-apache-flink-input-starting-position
- name: InputUpdate
  property_count: 7
  slug: amazon-managed-apache-flink-input-update
- name: InputUpdates
  property_count: 0
  slug: amazon-managed-apache-flink-input-updates
- name: Inputs
  property_count: 0
  slug: amazon-managed-apache-flink-inputs
- name: InvalidApplicationConfigurationException
  property_count: 0
  slug: amazon-managed-apache-flink-invalid-application-configuration-exception
- name: InvalidArgumentException
  property_count: 0
  slug: amazon-managed-apache-flink-invalid-argument-exception
- name: InvalidRequestException
  property_count: 0
  slug: amazon-managed-apache-flink-invalid-request-exception
- name: JobPlanDescription
  property_count: 0
  slug: amazon-managed-apache-flink-job-plan-description
- name: JSONMappingParameters
  property_count: 1
  slug: amazon-managed-apache-flink-json-mapping-parameters
- name: KinesisAnalyticsARN
  property_count: 0
  slug: amazon-managed-apache-flink-kinesis-analytics-arn
- name: KinesisFirehoseInputDescription
  property_count: 2
  slug: amazon-managed-apache-flink-kinesis-firehose-input-description
- name: KinesisFirehoseInput
  property_count: 1
  slug: amazon-managed-apache-flink-kinesis-firehose-input
- name: KinesisFirehoseInputUpdate
  property_count: 1
  slug: amazon-managed-apache-flink-kinesis-firehose-input-update
- name: KinesisFirehoseOutputDescription
  property_count: 2
  slug: amazon-managed-apache-flink-kinesis-firehose-output-description
- name: KinesisFirehoseOutput
  property_count: 1
  slug: amazon-managed-apache-flink-kinesis-firehose-output
- name: KinesisFirehoseOutputUpdate
  property_count: 1
  slug: amazon-managed-apache-flink-kinesis-firehose-output-update
- name: KinesisStreamsInputDescription
  property_count: 2
  slug: amazon-managed-apache-flink-kinesis-streams-input-description
- name: KinesisStreamsInput
  property_count: 1
  slug: amazon-managed-apache-flink-kinesis-streams-input
- name: KinesisStreamsInputUpdate
  property_count: 1
  slug: amazon-managed-apache-flink-kinesis-streams-input-update
- name: KinesisStreamsOutputDescription
  property_count: 2
  slug: amazon-managed-apache-flink-kinesis-streams-output-description
- name: KinesisStreamsOutput
  property_count: 1
  slug: amazon-managed-apache-flink-kinesis-streams-output
- name: KinesisStreamsOutputUpdate
  property_count: 1
  slug: amazon-managed-apache-flink-kinesis-streams-output-update
- name: LambdaOutputDescription
  property_count: 2
  slug: amazon-managed-apache-flink-lambda-output-description
- name: LambdaOutput
  property_count: 1
  slug: amazon-managed-apache-flink-lambda-output
- name: LambdaOutputUpdate
  property_count: 1
  slug: amazon-managed-apache-flink-lambda-output-update
- name: LimitExceededException
  property_count: 0
  slug: amazon-managed-apache-flink-limit-exceeded-exception
- name: ListApplicationOperationsRequest
  property_count: 5
  slug: amazon-managed-apache-flink-list-application-operations-request
- name: ListApplicationOperationsResponse
  property_count: 2
  slug: amazon-managed-apache-flink-list-application-operations-response
- name: ListApplicationSnapshotsRequest
  property_count: 3
  slug: amazon-managed-apache-flink-list-application-snapshots-request
- name: ListApplicationSnapshotsResponse
  property_count: 2
  slug: amazon-managed-apache-flink-list-application-snapshots-response
- name: ListApplicationVersionsInputLimit
  property_count: 0
  slug: amazon-managed-apache-flink-list-application-versions-input-limit
- name: ListApplicationVersionsRequest
  property_count: 3
  slug: amazon-managed-apache-flink-list-application-versions-request
- name: ListApplicationVersionsResponse
  property_count: 2
  slug: amazon-managed-apache-flink-list-application-versions-response
- name: ListApplicationsInputLimit
  property_count: 0
  slug: amazon-managed-apache-flink-list-applications-input-limit
- name: ListApplicationsRequest
  property_count: 2
  slug: amazon-managed-apache-flink-list-applications-request
- name: ListApplicationsResponse
  property_count: 2
  slug: amazon-managed-apache-flink-list-applications-response
- name: ListSnapshotsInputLimit
  property_count: 0
  slug: amazon-managed-apache-flink-list-snapshots-input-limit
- name: ListSnapshotsRequest
  property_count: 6
  slug: amazon-managed-apache-flink-list-snapshots-request
- name: ListTagsForResourceRequest
  property_count: 1
  slug: amazon-managed-apache-flink-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-managed-apache-flink-list-tags-for-resource-response
- name: LogLevel
  property_count: 0
  slug: amazon-managed-apache-flink-log-level
- name: LogStreamARN
  property_count: 0
  slug: amazon-managed-apache-flink-log-stream-arn
- name: MappingParameters
  property_count: 2
  slug: amazon-managed-apache-flink-mapping-parameters
- name: MavenArtifactId
  property_count: 0
  slug: amazon-managed-apache-flink-maven-artifact-id
- name: MavenGroupId
  property_count: 0
  slug: amazon-managed-apache-flink-maven-group-id
- name: MavenReference
  property_count: 3
  slug: amazon-managed-apache-flink-maven-reference
- name: MavenVersion
  property_count: 0
  slug: amazon-managed-apache-flink-maven-version
- name: MetricsLevel
  property_count: 0
  slug: amazon-managed-apache-flink-metrics-level
- name: MinPauseBetweenCheckpoints
  property_count: 0
  slug: amazon-managed-apache-flink-min-pause-between-checkpoints
- name: MonitoringConfigurationDescription
  property_count: 3
  slug: amazon-managed-apache-flink-monitoring-configuration-description
- name: MonitoringConfiguration
  property_count: 3
  slug: amazon-managed-apache-flink-monitoring-configuration
- name: MonitoringConfigurationUpdate
  property_count: 3
  slug: amazon-managed-apache-flink-monitoring-configuration-update
- name: NextToken
  property_count: 0
  slug: amazon-managed-apache-flink-next-token
- name: ObjectVersion
  property_count: 0
  slug: amazon-managed-apache-flink-object-version
- name: OutputDescription
  property_count: 6
  slug: amazon-managed-apache-flink-output-description
- name: OutputDescriptions
  property_count: 0
  slug: amazon-managed-apache-flink-output-descriptions
- name: Output
  property_count: 5
  slug: amazon-managed-apache-flink-output
- name: OutputUpdate
  property_count: 6
  slug: amazon-managed-apache-flink-output-update
- name: OutputUpdates
  property_count: 0
  slug: amazon-managed-apache-flink-output-updates
- name: Outputs
  property_count: 0
  slug: amazon-managed-apache-flink-outputs
- name: ParallelismConfigurationDescription
  property_count: 5
  slug: amazon-managed-apache-flink-parallelism-configuration-description
- name: ParallelismConfiguration
  property_count: 4
  slug: amazon-managed-apache-flink-parallelism-configuration
- name: ParallelismConfigurationUpdate
  property_count: 4
  slug: amazon-managed-apache-flink-parallelism-configuration-update
- name: ParallelismPerKPU
  property_count: 0
  slug: amazon-managed-apache-flink-parallelism-per-kpu
- name: Parallelism
  property_count: 0
  slug: amazon-managed-apache-flink-parallelism
- name: ParsedInputRecordField
  property_count: 0
  slug: amazon-managed-apache-flink-parsed-input-record-field
- name: ParsedInputRecord
  property_count: 0
  slug: amazon-managed-apache-flink-parsed-input-record
- name: ParsedInputRecords
  property_count: 0
  slug: amazon-managed-apache-flink-parsed-input-records
- name: ProcessedInputRecord
  property_count: 0
  slug: amazon-managed-apache-flink-processed-input-record
- name: ProcessedInputRecords
  property_count: 0
  slug: amazon-managed-apache-flink-processed-input-records
- name: PropertyGroup
  property_count: 2
  slug: amazon-managed-apache-flink-property-group
- name: PropertyGroups
  property_count: 0
  slug: amazon-managed-apache-flink-property-groups
- name: PropertyKey
  property_count: 0
  slug: amazon-managed-apache-flink-property-key
- name: PropertyMap
  property_count: 0
  slug: amazon-managed-apache-flink-property-map
- name: PropertyValue
  property_count: 0
  slug: amazon-managed-apache-flink-property-value
- name: RawInputRecord
  property_count: 0
  slug: amazon-managed-apache-flink-raw-input-record
- name: RawInputRecords
  property_count: 0
  slug: amazon-managed-apache-flink-raw-input-records
- name: RecordColumnDelimiter
  property_count: 0
  slug: amazon-managed-apache-flink-record-column-delimiter
- name: RecordColumnMapping
  property_count: 0
  slug: amazon-managed-apache-flink-record-column-mapping
- name: RecordColumnName
  property_count: 0
  slug: amazon-managed-apache-flink-record-column-name
- name: RecordColumn
  property_count: 3
  slug: amazon-managed-apache-flink-record-column
- name: RecordColumnSqlType
  property_count: 0
  slug: amazon-managed-apache-flink-record-column-sql-type
- name: RecordColumns
  property_count: 0
  slug: amazon-managed-apache-flink-record-columns
- name: RecordEncoding
  property_count: 0
  slug: amazon-managed-apache-flink-record-encoding
- name: RecordFormat
  property_count: 2
  slug: amazon-managed-apache-flink-record-format
- name: RecordFormatType
  property_count: 0
  slug: amazon-managed-apache-flink-record-format-type
- name: RecordRowDelimiter
  property_count: 0
  slug: amazon-managed-apache-flink-record-row-delimiter
- name: RecordRowPath
  property_count: 0
  slug: amazon-managed-apache-flink-record-row-path
- name: ReferenceDataSourceDescription
  property_count: 4
  slug: amazon-managed-apache-flink-reference-data-source-description
- name: ReferenceDataSourceDescriptions
  property_count: 0
  slug: amazon-managed-apache-flink-reference-data-source-descriptions
- name: ReferenceDataSource
  property_count: 3
  slug: amazon-managed-apache-flink-reference-data-source
- name: ReferenceDataSourceUpdate
  property_count: 4
  slug: amazon-managed-apache-flink-reference-data-source-update
- name: ReferenceDataSourceUpdates
  property_count: 0
  slug: amazon-managed-apache-flink-reference-data-source-updates
- name: ReferenceDataSources
  property_count: 0
  slug: amazon-managed-apache-flink-reference-data-sources
- name: ResourceARN
  property_count: 0
  slug: amazon-managed-apache-flink-resource-arn
- name: ResourceInUseException
  property_count: 0
  slug: amazon-managed-apache-flink-resource-in-use-exception
- name: ResourceNotFoundException
  property_count: 0
  slug: amazon-managed-apache-flink-resource-not-found-exception
- name: ResourceProvisionedThroughputExceededException
  property_count: 0
  slug: amazon-managed-apache-flink-resource-provisioned-throughput-exceeded-exception
- name: RoleARN
  property_count: 0
  slug: amazon-managed-apache-flink-role-arn
- name: RollbackApplicationRequest
  property_count: 2
  slug: amazon-managed-apache-flink-rollback-application-request
- name: RollbackApplicationResponse
  property_count: 1
  slug: amazon-managed-apache-flink-rollback-application-response
- name: RunConfigurationDescription
  property_count: 2
  slug: amazon-managed-apache-flink-run-configuration-description
- name: RunConfiguration
  property_count: 3
  slug: amazon-managed-apache-flink-run-configuration
- name: RunConfigurationUpdate
  property_count: 2
  slug: amazon-managed-apache-flink-run-configuration-update
- name: RuntimeEnvironment
  property_count: 0
  slug: amazon-managed-apache-flink-runtime-environment
- name: S3ApplicationCodeLocationDescription
  property_count: 3
  slug: amazon-managed-apache-flink-s3-application-code-location-description
- name: S3Configuration
  property_count: 2
  slug: amazon-managed-apache-flink-s3-configuration
- name: S3ContentBaseLocationDescription
  property_count: 2
  slug: amazon-managed-apache-flink-s3-content-base-location-description
- name: S3ContentBaseLocation
  property_count: 2
  slug: amazon-managed-apache-flink-s3-content-base-location
- name: S3ContentBaseLocationUpdate
  property_count: 2
  slug: amazon-managed-apache-flink-s3-content-base-location-update
- name: S3ContentLocation
  property_count: 3
  slug: amazon-managed-apache-flink-s3-content-location
- name: S3ContentLocationUpdate
  property_count: 3
  slug: amazon-managed-apache-flink-s3-content-location-update
- name: S3ReferenceDataSourceDescription
  property_count: 3
  slug: amazon-managed-apache-flink-s3-reference-data-source-description
- name: S3ReferenceDataSource
  property_count: 2
  slug: amazon-managed-apache-flink-s3-reference-data-source
- name: S3ReferenceDataSourceUpdate
  property_count: 2
  slug: amazon-managed-apache-flink-s3-reference-data-source-update
- name: SecurityGroupId
  property_count: 0
  slug: amazon-managed-apache-flink-security-group-id
- name: SecurityGroupIds
  property_count: 0
  slug: amazon-managed-apache-flink-security-group-ids
- name: ServiceUnavailableException
  property_count: 0
  slug: amazon-managed-apache-flink-service-unavailable-exception
- name: SessionExpirationDurationInSeconds
  property_count: 0
  slug: amazon-managed-apache-flink-session-expiration-duration-in-seconds
- name: SnapshotDetails
  property_count: 4
  slug: amazon-managed-apache-flink-snapshot-details
- name: SnapshotName
  property_count: 0
  slug: amazon-managed-apache-flink-snapshot-name
- name: SnapshotStatus
  property_count: 0
  slug: amazon-managed-apache-flink-snapshot-status
- name: SnapshotSummaries
  property_count: 0
  slug: amazon-managed-apache-flink-snapshot-summaries
- name: SourceSchema
  property_count: 3
  slug: amazon-managed-apache-flink-source-schema
- name: SqlApplicationConfigurationDescription
  property_count: 3
  slug: amazon-managed-apache-flink-sql-application-configuration-description
- name: SqlApplicationConfiguration
  property_count: 3
  slug: amazon-managed-apache-flink-sql-application-configuration
- name: SqlApplicationConfigurationUpdate
  property_count: 3
  slug: amazon-managed-apache-flink-sql-application-configuration-update
- name: SqlRunConfiguration
  property_count: 2
  slug: amazon-managed-apache-flink-sql-run-configuration
- name: SqlRunConfigurations
  property_count: 0
  slug: amazon-managed-apache-flink-sql-run-configurations
- name: StartApplicationRequest
  property_count: 2
  slug: amazon-managed-apache-flink-start-application-request
- name: StartApplicationResponse
  property_count: 0
  slug: amazon-managed-apache-flink-start-application-response
- name: StopApplicationRequest
  property_count: 2
  slug: amazon-managed-apache-flink-stop-application-request
- name: StopApplicationResponse
  property_count: 0
  slug: amazon-managed-apache-flink-stop-application-response
- name: SubnetId
  property_count: 0
  slug: amazon-managed-apache-flink-subnet-id
- name: SubnetIds
  property_count: 0
  slug: amazon-managed-apache-flink-subnet-ids
- name: TagKey
  property_count: 0
  slug: amazon-managed-apache-flink-tag-key
- name: TagKeys
  property_count: 0
  slug: amazon-managed-apache-flink-tag-keys
- name: TagResourceRequest
  property_count: 2
  slug: amazon-managed-apache-flink-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: amazon-managed-apache-flink-tag-resource-response
- name: Tag
  property_count: 2
  slug: amazon-managed-apache-flink-tag
- name: TagValue
  property_count: 0
  slug: amazon-managed-apache-flink-tag-value
- name: Tags
  property_count: 0
  slug: amazon-managed-apache-flink-tags
- name: TextContent
  property_count: 0
  slug: amazon-managed-apache-flink-text-content
- name: Timestamp
  property_count: 0
  slug: amazon-managed-apache-flink-timestamp
- name: TooManyTagsException
  property_count: 0
  slug: amazon-managed-apache-flink-too-many-tags-exception
- name: UnableToDetectSchemaException
  property_count: 0
  slug: amazon-managed-apache-flink-unable-to-detect-schema-exception
- name: UnsupportedOperationException
  property_count: 0
  slug: amazon-managed-apache-flink-unsupported-operation-exception
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-managed-apache-flink-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-managed-apache-flink-untag-resource-response
- name: UpdateApplicationMaintenanceConfigurationRequest
  property_count: 2
  slug: amazon-managed-apache-flink-update-application-maintenance-configuration-request
- name: UpdateApplicationMaintenanceConfigurationResponse
  property_count: 2
  slug: amazon-managed-apache-flink-update-application-maintenance-configuration-response
- name: UpdateApplicationRequest
  property_count: 7
  slug: amazon-managed-apache-flink-update-application-request
- name: UpdateApplicationResponse
  property_count: 1
  slug: amazon-managed-apache-flink-update-application-response
- name: UrlType
  property_count: 0
  slug: amazon-managed-apache-flink-url-type
- name: VpcConfigurationDescription
  property_count: 4
  slug: amazon-managed-apache-flink-vpc-configuration-description
- name: VpcConfigurationDescriptions
  property_count: 0
  slug: amazon-managed-apache-flink-vpc-configuration-descriptions
- name: VpcConfiguration
  property_count: 2
  slug: amazon-managed-apache-flink-vpc-configuration
- name: VpcConfigurationUpdate
  property_count: 3
  slug: amazon-managed-apache-flink-vpc-configuration-update
- name: VpcConfigurationUpdates
  property_count: 0
  slug: amazon-managed-apache-flink-vpc-configuration-updates
- name: VpcConfigurations
  property_count: 0
  slug: amazon-managed-apache-flink-vpc-configurations
- name: VpcId
  property_count: 0
  slug: amazon-managed-apache-flink-vpc-id
- name: ZeppelinApplicationConfigurationDescription
  property_count: 4
  slug: amazon-managed-apache-flink-zeppelin-application-configuration-description
- name: ZeppelinApplicationConfiguration
  property_count: 4
  slug: amazon-managed-apache-flink-zeppelin-application-configuration
- name: ZeppelinApplicationConfigurationUpdate
  property_count: 4
  slug: amazon-managed-apache-flink-zeppelin-application-configuration-update
- name: ZeppelinMonitoringConfigurationDescription
  property_count: 1
  slug: amazon-managed-apache-flink-zeppelin-monitoring-configuration-description
- name: ZeppelinMonitoringConfiguration
  property_count: 1
  slug: amazon-managed-apache-flink-zeppelin-monitoring-configuration
- name: ZeppelinMonitoringConfigurationUpdate
  property_count: 1
  slug: amazon-managed-apache-flink-zeppelin-monitoring-configuration-update
- name: ZipFileContent
  property_count: 0
  slug: amazon-managed-apache-flink-zip-file-content
json_structures:
- name: Amazon Managed Service for Apache Flink Add Application Cloud Watch Logging Option Request Structure
  property_count: 4
  slug: amazon-managed-apache-flink-add-application-cloud-watch-logging-option-request-structure
- name: Amazon Managed Service for Apache Flink Add Application Cloud Watch Logging Option Response Structure
  property_count: 3
  slug: amazon-managed-apache-flink-add-application-cloud-watch-logging-option-response-structure
- name: Amazon Managed Service for Apache Flink Add Application Input Processing Configuration Request Structure
  property_count: 4
  slug: amazon-managed-apache-flink-add-application-input-processing-configuration-request-structure
- name: Amazon Managed Service for Apache Flink Add Application Input Processing Configuration Response Structure
  property_count: 4
  slug: amazon-managed-apache-flink-add-application-input-processing-configuration-response-structure
- name: Amazon Managed Service for Apache Flink Add Application Input Request Structure
  property_count: 3
  slug: amazon-managed-apache-flink-add-application-input-request-structure
- name: Amazon Managed Service for Apache Flink Add Application Input Response Structure
  property_count: 3
  slug: amazon-managed-apache-flink-add-application-input-response-structure
- name: Amazon Managed Service for Apache Flink Add Application Output Request Structure
  property_count: 3
  slug: amazon-managed-apache-flink-add-application-output-request-structure
- name: Amazon Managed Service for Apache Flink Add Application Output Response Structure
  property_count: 3
  slug: amazon-managed-apache-flink-add-application-output-response-structure
- name: Amazon Managed Service for Apache Flink Add Application Reference Data Source Request Structure
  property_count: 3
  slug: amazon-managed-apache-flink-add-application-reference-data-source-request-structure
- name: Amazon Managed Service for Apache Flink Add Application Reference Data Source Response Structure
  property_count: 3
  slug: amazon-managed-apache-flink-add-application-reference-data-source-response-structure
- name: Amazon Managed Service for Apache Flink Add Application Vpc Configuration Request Structure
  property_count: 4
  slug: amazon-managed-apache-flink-add-application-vpc-configuration-request-structure
- name: Amazon Managed Service for Apache Flink Add Application Vpc Configuration Response Structure
  property_count: 3
  slug: amazon-managed-apache-flink-add-application-vpc-configuration-response-structure
- name: Amazon Managed Service for Apache Flink Application Code Configuration Description Structure
  property_count: 2
  slug: amazon-managed-apache-flink-application-code-configuration-description-structure
- name: Amazon Managed Service for Apache Flink Application Code Configuration Structure
  property_count: 2
  slug: amazon-managed-apache-flink-application-code-configuration-structure
- name: Amazon Managed Service for Apache Flink Application Code Configuration Update Structure
  property_count: 2
  slug: amazon-managed-apache-flink-application-code-configuration-update-structure
- name: Amazon Managed Service for Apache Flink Application Configuration Description Structure
  property_count: 8
  slug: amazon-managed-apache-flink-application-configuration-description-structure
- name: Amazon Managed Service for Apache Flink Application Configuration Structure
  property_count: 7
  slug: amazon-managed-apache-flink-application-configuration-structure
- name: Amazon Managed Service for Apache Flink Application Configuration Update Structure
  property_count: 7
  slug: amazon-managed-apache-flink-application-configuration-update-structure
- name: Amazon Managed Service for Apache Flink Application Description Structure
  property_count: 0
  slug: amazon-managed-apache-flink-application-description-structure
- name: Amazon Managed Service for Apache Flink Application Detail Structure
  property_count: 17
  slug: amazon-managed-apache-flink-application-detail-structure
- name: Amazon Managed Service for Apache Flink Application Maintenance Configuration Description Structure
  property_count: 2
  slug: amazon-managed-apache-flink-application-maintenance-configuration-description-structure
- name: Amazon Managed Service for Apache Flink Application Maintenance Configuration Update Structure
  property_count: 1
  slug: amazon-managed-apache-flink-application-maintenance-configuration-update-structure
- name: Amazon Managed Service for Apache Flink Application Maintenance Window End Time Structure
  property_count: 0
  slug: amazon-managed-apache-flink-application-maintenance-window-end-time-structure
- name: Amazon Managed Service for Apache Flink Application Maintenance Window Start Time Structure
  property_count: 0
  slug: amazon-managed-apache-flink-application-maintenance-window-start-time-structure
- name: Amazon Managed Service for Apache Flink Application Mode Structure
  property_count: 0
  slug: amazon-managed-apache-flink-application-mode-structure
- name: Amazon Managed Service for Apache Flink Application Name Structure
  property_count: 0
  slug: amazon-managed-apache-flink-application-name-structure
- name: Amazon Managed Service for Apache Flink Application Restore Configuration Structure
  property_count: 2
  slug: amazon-managed-apache-flink-application-restore-configuration-structure
- name: Amazon Managed Service for Apache Flink Application Restore Type Structure
  property_count: 0
  slug: amazon-managed-apache-flink-application-restore-type-structure
- name: Amazon Managed Service for Apache Flink Application Snapshot Configuration Description Structure
  property_count: 1
  slug: amazon-managed-apache-flink-application-snapshot-configuration-description-structure
- name: Amazon Managed Service for Apache Flink Application Snapshot Configuration Structure
  property_count: 1
  slug: amazon-managed-apache-flink-application-snapshot-configuration-structure
- name: Amazon Managed Service for Apache Flink Application Snapshot Configuration Update Structure
  property_count: 1
  slug: amazon-managed-apache-flink-application-snapshot-configuration-update-structure
- name: Amazon Managed Service for Apache Flink Application Status Structure
  property_count: 0
  slug: amazon-managed-apache-flink-application-status-structure
- name: Amazon Managed Service for Apache Flink Application Summaries Structure
  property_count: 0
  slug: amazon-managed-apache-flink-application-summaries-structure
- name: Amazon Managed Service for Apache Flink Application Summary Structure
  property_count: 6
  slug: amazon-managed-apache-flink-application-summary-structure
- name: Amazon Managed Service for Apache Flink Application Version Id Structure
  property_count: 0
  slug: amazon-managed-apache-flink-application-version-id-structure
- name: Amazon Managed Service for Apache Flink Application Version Summaries Structure
  property_count: 0
  slug: amazon-managed-apache-flink-application-version-summaries-structure
- name: Amazon Managed Service for Apache Flink Application Version Summary Structure
  property_count: 2
  slug: amazon-managed-apache-flink-application-version-summary-structure
- name: Amazon Managed Service for Apache Flink Artifact Type Structure
  property_count: 0
  slug: amazon-managed-apache-flink-artifact-type-structure
- name: Amazon Managed Service for Apache Flink Authorized Url Structure
  property_count: 0
  slug: amazon-managed-apache-flink-authorized-url-structure
- name: Amazon Managed Service for Apache Flink Base Path Structure
  property_count: 0
  slug: amazon-managed-apache-flink-base-path-structure
- name: Amazon Managed Service for Apache Flink Boolean Object Structure
  property_count: 0
  slug: amazon-managed-apache-flink-boolean-object-structure
- name: Amazon Managed Service for Apache Flink Bucket Arn Structure
  property_count: 0
  slug: amazon-managed-apache-flink-bucket-arn-structure
- name: Amazon Managed Service for Apache Flink Catalog Configuration Description Structure
  property_count: 1
  slug: amazon-managed-apache-flink-catalog-configuration-description-structure
- name: Amazon Managed Service for Apache Flink Catalog Configuration Structure
  property_count: 1
  slug: amazon-managed-apache-flink-catalog-configuration-structure
- name: Amazon Managed Service for Apache Flink Catalog Configuration Update Structure
  property_count: 1
  slug: amazon-managed-apache-flink-catalog-configuration-update-structure
- name: Amazon Managed Service for Apache Flink Checkpoint Configuration Description Structure
  property_count: 4
  slug: amazon-managed-apache-flink-checkpoint-configuration-description-structure
- name: Amazon Managed Service for Apache Flink Checkpoint Configuration Structure
  property_count: 4
  slug: amazon-managed-apache-flink-checkpoint-configuration-structure
- name: Amazon Managed Service for Apache Flink Checkpoint Configuration Update Structure
  property_count: 4
  slug: amazon-managed-apache-flink-checkpoint-configuration-update-structure
- name: Amazon Managed Service for Apache Flink Checkpoint Interval Structure
  property_count: 0
  slug: amazon-managed-apache-flink-checkpoint-interval-structure
- name: Amazon Managed Service for Apache Flink Cloud Watch Logging Option Description Structure
  property_count: 3
  slug: amazon-managed-apache-flink-cloud-watch-logging-option-description-structure
- name: Amazon Managed Service for Apache Flink Cloud Watch Logging Option Descriptions Structure
  property_count: 0
  slug: amazon-managed-apache-flink-cloud-watch-logging-option-descriptions-structure
- name: Amazon Managed Service for Apache Flink Cloud Watch Logging Option Structure
  property_count: 1
  slug: amazon-managed-apache-flink-cloud-watch-logging-option-structure
- name: Amazon Managed Service for Apache Flink Cloud Watch Logging Option Update Structure
  property_count: 2
  slug: amazon-managed-apache-flink-cloud-watch-logging-option-update-structure
- name: Amazon Managed Service for Apache Flink Cloud Watch Logging Option Updates Structure
  property_count: 0
  slug: amazon-managed-apache-flink-cloud-watch-logging-option-updates-structure
- name: Amazon Managed Service for Apache Flink Cloud Watch Logging Options Structure
  property_count: 0
  slug: amazon-managed-apache-flink-cloud-watch-logging-options-structure
- name: Amazon Managed Service for Apache Flink Code Content Description Structure
  property_count: 4
  slug: amazon-managed-apache-flink-code-content-description-structure
- name: Amazon Managed Service for Apache Flink Code Content Structure
  property_count: 3
  slug: amazon-managed-apache-flink-code-content-structure
- name: Amazon Managed Service for Apache Flink Code Content Type Structure
  property_count: 0
  slug: amazon-managed-apache-flink-code-content-type-structure
- name: Amazon Managed Service for Apache Flink Code Content Update Structure
  property_count: 3
  slug: amazon-managed-apache-flink-code-content-update-structure
- name: Amazon Managed Service for Apache Flink Code Md5 Structure
  property_count: 0
  slug: amazon-managed-apache-flink-code-md5-structure
- name: Amazon Managed Service for Apache Flink Code Size Structure
  property_count: 0
  slug: amazon-managed-apache-flink-code-size-structure
- name: Amazon Managed Service for Apache Flink Code Validation Exception Structure
  property_count: 0
  slug: amazon-managed-apache-flink-code-validation-exception-structure
- name: Amazon Managed Service for Apache Flink Concurrent Modification Exception Structure
  property_count: 0
  slug: amazon-managed-apache-flink-concurrent-modification-exception-structure
- name: Amazon Managed Service for Apache Flink Conditional Token Structure
  property_count: 0
  slug: amazon-managed-apache-flink-conditional-token-structure
- name: Amazon Managed Service for Apache Flink Configuration Type Structure
  property_count: 0
  slug: amazon-managed-apache-flink-configuration-type-structure
- name: Amazon Managed Service for Apache Flink Create Application Presigned Url Request Structure
  property_count: 3
  slug: amazon-managed-apache-flink-create-application-presigned-url-request-structure
- name: Amazon Managed Service for Apache Flink Create Application Presigned Url Response Structure
  property_count: 1
  slug: amazon-managed-apache-flink-create-application-presigned-url-response-structure
- name: Amazon Managed Service for Apache Flink Create Application Request Structure
  property_count: 8
  slug: amazon-managed-apache-flink-create-application-request-structure
- name: Amazon Managed Service for Apache Flink Create Application Response Structure
  property_count: 1
  slug: amazon-managed-apache-flink-create-application-response-structure
- name: Amazon Managed Service for Apache Flink Create Application Snapshot Request Structure
  property_count: 2
  slug: amazon-managed-apache-flink-create-application-snapshot-request-structure
- name: Amazon Managed Service for Apache Flink Create Application Snapshot Response Structure
  property_count: 0
  slug: amazon-managed-apache-flink-create-application-snapshot-response-structure
- name: Amazon Managed Service for Apache Flink Csv Mapping Parameters Structure
  property_count: 2
  slug: amazon-managed-apache-flink-csv-mapping-parameters-structure
- name: Amazon Managed Service for Apache Flink Custom Artifact Configuration Description Structure
  property_count: 3
  slug: amazon-managed-apache-flink-custom-artifact-configuration-description-structure
- name: Amazon Managed Service for Apache Flink Custom Artifact Configuration Structure
  property_count: 3
  slug: amazon-managed-apache-flink-custom-artifact-configuration-structure
- name: Amazon Managed Service for Apache Flink Custom Artifacts Configuration Description List Structure
  property_count: 0
  slug: amazon-managed-apache-flink-custom-artifacts-configuration-description-list-structure
- name: Amazon Managed Service for Apache Flink Custom Artifacts Configuration List Structure
  property_count: 0
  slug: amazon-managed-apache-flink-custom-artifacts-configuration-list-structure
- name: Amazon Managed Service for Apache Flink Database Arn Structure
  property_count: 0
  slug: amazon-managed-apache-flink-database-arn-structure
- name: Amazon Managed Service for Apache Flink Delete Application Cloud Watch Logging Option Request Structure
  property_count: 4
  slug: amazon-managed-apache-flink-delete-application-cloud-watch-logging-option-request-structure
- name: Amazon Managed Service for Apache Flink Delete Application Cloud Watch Logging Option Response Structure
  property_count: 3
  slug: amazon-managed-apache-flink-delete-application-cloud-watch-logging-option-response-structure
- name: Amazon Managed Service for Apache Flink Delete Application Input Processing Configuration Request Structure
  property_count: 3
  slug: amazon-managed-apache-flink-delete-application-input-processing-configuration-request-structure
- name: Amazon Managed Service for Apache Flink Delete Application Input Processing Configuration Response Structure
  property_count: 2
  slug: amazon-managed-apache-flink-delete-application-input-processing-configuration-response-structure
- name: Amazon Managed Service for Apache Flink Delete Application Output Request Structure
  property_count: 3
  slug: amazon-managed-apache-flink-delete-application-output-request-structure
- name: Amazon Managed Service for Apache Flink Delete Application Output Response Structure
  property_count: 2
  slug: amazon-managed-apache-flink-delete-application-output-response-structure
- name: Amazon Managed Service for Apache Flink Delete Application Reference Data Source Request Structure
  property_count: 3
  slug: amazon-managed-apache-flink-delete-application-reference-data-source-request-structure
- name: Amazon Managed Service for Apache Flink Delete Application Reference Data Source Response Structure
  property_count: 2
  slug: amazon-managed-apache-flink-delete-application-reference-data-source-response-structure
- name: Amazon Managed Service for Apache Flink Delete Application Request Structure
  property_count: 2
  slug: amazon-managed-apache-flink-delete-application-request-structure
- name: Amazon Managed Service for Apache Flink Delete Application Response Structure
  property_count: 0
  slug: amazon-managed-apache-flink-delete-application-response-structure
- name: Amazon Managed Service for Apache Flink Delete Application Snapshot Request Structure
  property_count: 3
  slug: amazon-managed-apache-flink-delete-application-snapshot-request-structure
- name: Amazon Managed Service for Apache Flink Delete Application Snapshot Response Structure
  property_count: 0
  slug: amazon-managed-apache-flink-delete-application-snapshot-response-structure
- name: Amazon Managed Service for Apache Flink Delete Application Vpc Configuration Request Structure
  property_count: 4
  slug: amazon-managed-apache-flink-delete-application-vpc-configuration-request-structure
- name: Amazon Managed Service for Apache Flink Delete Application Vpc Configuration Response Structure
  property_count: 2
  slug: amazon-managed-apache-flink-delete-application-vpc-configuration-response-structure
- name: Amazon Managed Service for Apache Flink Deploy As Application Configuration Description Structure
  property_count: 1
  slug: amazon-managed-apache-flink-deploy-as-application-configuration-description-structure
- name: Amazon Managed Service for Apache Flink Deploy As Application Configuration Structure
  property_count: 1
  slug: amazon-managed-apache-flink-deploy-as-application-configuration-structure
- name: Amazon Managed Service for Apache Flink Deploy As Application Configuration Update Structure
  property_count: 1
  slug: amazon-managed-apache-flink-deploy-as-application-configuration-update-structure
- name: Amazon Managed Service for Apache Flink Describe Application Request Structure
  property_count: 2
  slug: amazon-managed-apache-flink-describe-application-request-structure
- name: Amazon Managed Service for Apache Flink Describe Application Response Structure
  property_count: 1
  slug: amazon-managed-apache-flink-describe-application-response-structure
- name: Amazon Managed Service for Apache Flink Describe Application Snapshot Request Structure
  property_count: 2
  slug: amazon-managed-apache-flink-describe-application-snapshot-request-structure
- name: Amazon Managed Service for Apache Flink Describe Application Snapshot Response Structure
  property_count: 1
  slug: amazon-managed-apache-flink-describe-application-snapshot-response-structure
- name: Amazon Managed Service for Apache Flink Describe Application Version Request Structure
  property_count: 2
  slug: amazon-managed-apache-flink-describe-application-version-request-structure
- name: Amazon Managed Service for Apache Flink Describe Application Version Response Structure
  property_count: 1
  slug: amazon-managed-apache-flink-describe-application-version-response-structure
- name: Amazon Managed Service for Apache Flink Destination Schema Structure
  property_count: 1
  slug: amazon-managed-apache-flink-destination-schema-structure
- name: Amazon Managed Service for Apache Flink Discover Input Schema Request Structure
  property_count: 5
  slug: amazon-managed-apache-flink-discover-input-schema-request-structure
- name: Amazon Managed Service for Apache Flink Discover Input Schema Response Structure
  property_count: 4
  slug: amazon-managed-apache-flink-discover-input-schema-response-structure
- name: Amazon Managed Service for Apache Flink Environment Properties Structure
  property_count: 1
  slug: amazon-managed-apache-flink-environment-properties-structure
- name: Amazon Managed Service for Apache Flink Environment Property Descriptions Structure
  property_count: 1
  slug: amazon-managed-apache-flink-environment-property-descriptions-structure
- name: Amazon Managed Service for Apache Flink Environment Property Updates Structure
  property_count: 1
  slug: amazon-managed-apache-flink-environment-property-updates-structure
- name: Amazon Managed Service for Apache Flink File Key Structure
  property_count: 0
  slug: amazon-managed-apache-flink-file-key-structure
- name: Amazon Managed Service for Apache Flink Flink Application Configuration Description Structure
  property_count: 4
  slug: amazon-managed-apache-flink-flink-application-configuration-description-structure
- name: Amazon Managed Service for Apache Flink Flink Application Configuration Structure
  property_count: 3
  slug: amazon-managed-apache-flink-flink-application-configuration-structure
- name: Amazon Managed Service for Apache Flink Flink Application Configuration Update Structure
  property_count: 3
  slug: amazon-managed-apache-flink-flink-application-configuration-update-structure
- name: Amazon Managed Service for Apache Flink Flink Run Configuration Structure
  property_count: 1
  slug: amazon-managed-apache-flink-flink-run-configuration-structure
- name: Amazon Managed Service for Apache Flink Glue Data Catalog Configuration Description Structure
  property_count: 1
  slug: amazon-managed-apache-flink-glue-data-catalog-configuration-description-structure
- name: Amazon Managed Service for Apache Flink Glue Data Catalog Configuration Structure
  property_count: 1
  slug: amazon-managed-apache-flink-glue-data-catalog-configuration-structure
- name: Amazon Managed Service for Apache Flink Glue Data Catalog Configuration Update Structure
  property_count: 1
  slug: amazon-managed-apache-flink-glue-data-catalog-configuration-update-structure
- name: Amazon Managed Service for Apache Flink Id Structure
  property_count: 0
  slug: amazon-managed-apache-flink-id-structure
- name: Amazon Managed Service for Apache Flink In App Stream Name Structure
  property_count: 0
  slug: amazon-managed-apache-flink-in-app-stream-name-structure
- name: Amazon Managed Service for Apache Flink In App Stream Names Structure
  property_count: 0
  slug: amazon-managed-apache-flink-in-app-stream-names-structure
- name: Amazon Managed Service for Apache Flink In App Table Name Structure
  property_count: 0
  slug: amazon-managed-apache-flink-in-app-table-name-structure
- name: Amazon Managed Service for Apache Flink Input Description Structure
  property_count: 9
  slug: amazon-managed-apache-flink-input-description-structure
- name: Amazon Managed Service for Apache Flink Input Descriptions Structure
  property_count: 0
  slug: amazon-managed-apache-flink-input-descriptions-structure
- name: Amazon Managed Service for Apache Flink Input Lambda Processor Description Structure
  property_count: 2
  slug: amazon-managed-apache-flink-input-lambda-processor-description-structure
- name: Amazon Managed Service for Apache Flink Input Lambda Processor Structure
  property_count: 1
  slug: amazon-managed-apache-flink-input-lambda-processor-structure
- name: Amazon Managed Service for Apache Flink Input Lambda Processor Update Structure
  property_count: 1
  slug: amazon-managed-apache-flink-input-lambda-processor-update-structure
- name: Amazon Managed Service for Apache Flink Input Parallelism Count Structure
  property_count: 0
  slug: amazon-managed-apache-flink-input-parallelism-count-structure
- name: Amazon Managed Service for Apache Flink Input Parallelism Structure
  property_count: 1
  slug: amazon-managed-apache-flink-input-parallelism-structure
- name: Amazon Managed Service for Apache Flink Input Parallelism Update Structure
  property_count: 1
  slug: amazon-managed-apache-flink-input-parallelism-update-structure
- name: Amazon Managed Service for Apache Flink Input Processing Configuration Description Structure
  property_count: 1
  slug: amazon-managed-apache-flink-input-processing-configuration-description-structure
- name: Amazon Managed Service for Apache Flink Input Processing Configuration Structure
  property_count: 1
  slug: amazon-managed-apache-flink-input-processing-configuration-structure
- name: Amazon Managed Service for Apache Flink Input Processing Configuration Update Structure
  property_count: 1
  slug: amazon-managed-apache-flink-input-processing-configuration-update-structure
- name: Amazon Managed Service for Apache Flink Input Schema Update Structure
  property_count: 3
  slug: amazon-managed-apache-flink-input-schema-update-structure
- name: Amazon Managed Service for Apache Flink Input Starting Position Configuration Structure
  property_count: 1
  slug: amazon-managed-apache-flink-input-starting-position-configuration-structure
- name: Amazon Managed Service for Apache Flink Input Starting Position Structure
  property_count: 0
  slug: amazon-managed-apache-flink-input-starting-position-structure
- name: Amazon Managed Service for Apache Flink Input Structure
  property_count: 6
  slug: amazon-managed-apache-flink-input-structure
- name: Amazon Managed Service for Apache Flink Input Update Structure
  property_count: 7
  slug: amazon-managed-apache-flink-input-update-structure
- name: Amazon Managed Service for Apache Flink Input Updates Structure
  property_count: 0
  slug: amazon-managed-apache-flink-input-updates-structure
- name: Amazon Managed Service for Apache Flink Inputs Structure
  property_count: 0
  slug: amazon-managed-apache-flink-inputs-structure
- name: Amazon Managed Service for Apache Flink Invalid Application Configuration Exception Structure
  property_count: 0
  slug: amazon-managed-apache-flink-invalid-application-configuration-exception-structure
- name: Amazon Managed Service for Apache Flink Invalid Argument Exception Structure
  property_count: 0
  slug: amazon-managed-apache-flink-invalid-argument-exception-structure
- name: Amazon Managed Service for Apache Flink Invalid Request Exception Structure
  property_count: 0
  slug: amazon-managed-apache-flink-invalid-request-exception-structure
- name: Amazon Managed Service for Apache Flink Job Plan Description Structure
  property_count: 0
  slug: amazon-managed-apache-flink-job-plan-description-structure
- name: Amazon Managed Service for Apache Flink Json Mapping Parameters Structure
  property_count: 1
  slug: amazon-managed-apache-flink-json-mapping-parameters-structure
- name: Amazon Managed Service for Apache Flink Kinesis Analytics Arn Structure
  property_count: 0
  slug: amazon-managed-apache-flink-kinesis-analytics-arn-structure
- name: Amazon Managed Service for Apache Flink Kinesis Firehose Input Description Structure
  property_count: 2
  slug: amazon-managed-apache-flink-kinesis-firehose-input-description-structure
- name: Amazon Managed Service for Apache Flink Kinesis Firehose Input Structure
  property_count: 1
  slug: amazon-managed-apache-flink-kinesis-firehose-input-structure
- name: Amazon Managed Service for Apache Flink Kinesis Firehose Input Update Structure
  property_count: 1
  slug: amazon-managed-apache-flink-kinesis-firehose-input-update-structure
- name: Amazon Managed Service for Apache Flink Kinesis Firehose Output Description Structure
  property_count: 2
  slug: amazon-managed-apache-flink-kinesis-firehose-output-description-structure
- name: Amazon Managed Service for Apache Flink Kinesis Firehose Output Structure
  property_count: 1
  slug: amazon-managed-apache-flink-kinesis-firehose-output-structure
- name: Amazon Managed Service for Apache Flink Kinesis Firehose Output Update Structure
  property_count: 1
  slug: amazon-managed-apache-flink-kinesis-firehose-output-update-structure
- name: Amazon Managed Service for Apache Flink Kinesis Streams Input Description Structure
  property_count: 2
  slug: amazon-managed-apache-flink-kinesis-streams-input-description-structure
- name: Amazon Managed Service for Apache Flink Kinesis Streams Input Structure
  property_count: 1
  slug: amazon-managed-apache-flink-kinesis-streams-input-structure
- name: Amazon Managed Service for Apache Flink Kinesis Streams Input Update Structure
  property_count: 1
  slug: amazon-managed-apache-flink-kinesis-streams-input-update-structure
- name: Amazon Managed Service for Apache Flink Kinesis Streams Output Description Structure
  property_count: 2
  slug: amazon-managed-apache-flink-kinesis-streams-output-description-structure
- name: Amazon Managed Service for Apache Flink Kinesis Streams Output Structure
  property_count: 1
  slug: amazon-managed-apache-flink-kinesis-streams-output-structure
- name: Amazon Managed Service for Apache Flink Kinesis Streams Output Update Structure
  property_count: 1
  slug: amazon-managed-apache-flink-kinesis-streams-output-update-structure
- name: Amazon Managed Service for Apache Flink Lambda Output Description Structure
  property_count: 2
  slug: amazon-managed-apache-flink-lambda-output-description-structure
- name: Amazon Managed Service for Apache Flink Lambda Output Structure
  property_count: 1
  slug: amazon-managed-apache-flink-lambda-output-structure
- name: Amazon Managed Service for Apache Flink Lambda Output Update Structure
  property_count: 1
  slug: amazon-managed-apache-flink-lambda-output-update-structure
- name: Amazon Managed Service for Apache Flink Limit Exceeded Exception Structure
  property_count: 0
  slug: amazon-managed-apache-flink-limit-exceeded-exception-structure
- name: Amazon Managed Service for Apache Flink List Application Snapshots Request Structure
  property_count: 3
  slug: amazon-managed-apache-flink-list-application-snapshots-request-structure
- name: Amazon Managed Service for Apache Flink List Application Snapshots Response Structure
  property_count: 2
  slug: amazon-managed-apache-flink-list-application-snapshots-response-structure
- name: Amazon Managed Service for Apache Flink List Application Versions Input Limit Structure
  property_count: 0
  slug: amazon-managed-apache-flink-list-application-versions-input-limit-structure
- name: Amazon Managed Service for Apache Flink List Application Versions Request Structure
  property_count: 3
  slug: amazon-managed-apache-flink-list-application-versions-request-structure
- name: Amazon Managed Service for Apache Flink List Application Versions Response Structure
  property_count: 2
  slug: amazon-managed-apache-flink-list-application-versions-response-structure
- name: Amazon Managed Service for Apache Flink List Applications Input Limit Structure
  property_count: 0
  slug: amazon-managed-apache-flink-list-applications-input-limit-structure
- name: Amazon Managed Service for Apache Flink List Applications Request Structure
  property_count: 2
  slug: amazon-managed-apache-flink-list-applications-request-structure
- name: Amazon Managed Service for Apache Flink List Applications Response Structure
  property_count: 2
  slug: amazon-managed-apache-flink-list-applications-response-structure
- name: Amazon Managed Service for Apache Flink List Snapshots Input Limit Structure
  property_count: 0
  slug: amazon-managed-apache-flink-list-snapshots-input-limit-structure
- name: Amazon Managed Service for Apache Flink List Tags For Resource Request Structure
  property_count: 1
  slug: amazon-managed-apache-flink-list-tags-for-resource-request-structure
- name: Amazon Managed Service for Apache Flink List Tags For Resource Response Structure
  property_count: 1
  slug: amazon-managed-apache-flink-list-tags-for-resource-response-structure
- name: Amazon Managed Service for Apache Flink Log Level Structure
  property_count: 0
  slug: amazon-managed-apache-flink-log-level-structure
- name: Amazon Managed Service for Apache Flink Log Stream Arn Structure
  property_count: 0
  slug: amazon-managed-apache-flink-log-stream-arn-structure
- name: Amazon Managed Service for Apache Flink Mapping Parameters Structure
  property_count: 2
  slug: amazon-managed-apache-flink-mapping-parameters-structure
- name: Amazon Managed Service for Apache Flink Maven Artifact Id Structure
  property_count: 0
  slug: amazon-managed-apache-flink-maven-artifact-id-structure
- name: Amazon Managed Service for Apache Flink Maven Group Id Structure
  property_count: 0
  slug: amazon-managed-apache-flink-maven-group-id-structure
- name: Amazon Managed Service for Apache Flink Maven Reference Structure
  property_count: 3
  slug: amazon-managed-apache-flink-maven-reference-structure
- name: Amazon Managed Service for Apache Flink Maven Version Structure
  property_count: 0
  slug: amazon-managed-apache-flink-maven-version-structure
- name: Amazon Managed Service for Apache Flink Metrics Level Structure
  property_count: 0
  slug: amazon-managed-apache-flink-metrics-level-structure
- name: Amazon Managed Service for Apache Flink Min Pause Between Checkpoints Structure
  property_count: 0
  slug: amazon-managed-apache-flink-min-pause-between-checkpoints-structure
- name: Amazon Managed Service for Apache Flink Monitoring Configuration Description Structure
  property_count: 3
  slug: amazon-managed-apache-flink-monitoring-configuration-description-structure
- name: Amazon Managed Service for Apache Flink Monitoring Configuration Structure
  property_count: 3
  slug: amazon-managed-apache-flink-monitoring-configuration-structure
- name: Amazon Managed Service for Apache Flink Monitoring Configuration Update Structure
  property_count: 3
  slug: amazon-managed-apache-flink-monitoring-configuration-update-structure
- name: Amazon Managed Service for Apache Flink Next Token Structure
  property_count: 0
  slug: amazon-managed-apache-flink-next-token-structure
- name: Amazon Managed Service for Apache Flink Object Version Structure
  property_count: 0
  slug: amazon-managed-apache-flink-object-version-structure
- name: Amazon Managed Service for Apache Flink Output Description Structure
  property_count: 6
  slug: amazon-managed-apache-flink-output-description-structure
- name: Amazon Managed Service for Apache Flink Output Descriptions Structure
  property_count: 0
  slug: amazon-managed-apache-flink-output-descriptions-structure
- name: Amazon Managed Service for Apache Flink Output Structure
  property_count: 5
  slug: amazon-managed-apache-flink-output-structure
- name: Amazon Managed Service for Apache Flink Output Update Structure
  property_count: 6
  slug: amazon-managed-apache-flink-output-update-structure
- name: Amazon Managed Service for Apache Flink Output Updates Structure
  property_count: 0
  slug: amazon-managed-apache-flink-output-updates-structure
- name: Amazon Managed Service for Apache Flink Outputs Structure
  property_count: 0
  slug: amazon-managed-apache-flink-outputs-structure
- name: Amazon Managed Service for Apache Flink Parallelism Configuration Description Structure
  property_count: 5
  slug: amazon-managed-apache-flink-parallelism-configuration-description-structure
- name: Amazon Managed Service for Apache Flink Parallelism Configuration Structure
  property_count: 4
  slug: amazon-managed-apache-flink-parallelism-configuration-structure
- name: Amazon Managed Service for Apache Flink Parallelism Configuration Update Structure
  property_count: 4
  slug: amazon-managed-apache-flink-parallelism-configuration-update-structure
- name: Amazon Managed Service for Apache Flink Parallelism Per Kpu Structure
  property_count: 0
  slug: amazon-managed-apache-flink-parallelism-per-kpu-structure
- name: Amazon Managed Service for Apache Flink Parallelism Structure
  property_count: 0
  slug: amazon-managed-apache-flink-parallelism-structure
- name: Amazon Managed Service for Apache Flink Parsed Input Record Field Structure
  property_count: 0
  slug: amazon-managed-apache-flink-parsed-input-record-field-structure
- name: Amazon Managed Service for Apache Flink Parsed Input Record Structure
  property_count: 0
  slug: amazon-managed-apache-flink-parsed-input-record-structure
- name: Amazon Managed Service for Apache Flink Parsed Input Records Structure
  property_count: 0
  slug: amazon-managed-apache-flink-parsed-input-records-structure
- name: Amazon Managed Service for Apache Flink Processed Input Record Structure
  property_count: 0
  slug: amazon-managed-apache-flink-processed-input-record-structure
- name: Amazon Managed Service for Apache Flink Processed Input Records Structure
  property_count: 0
  slug: amazon-managed-apache-flink-processed-input-records-structure
- name: Amazon Managed Service for Apache Flink Property Group Structure
  property_count: 2
  slug: amazon-managed-apache-flink-property-group-structure
- name: Amazon Managed Service for Apache Flink Property Groups Structure
  property_count: 0
  slug: amazon-managed-apache-flink-property-groups-structure
- name: Amazon Managed Service for Apache Flink Property Key Structure
  property_count: 0
  slug: amazon-managed-apache-flink-property-key-structure
- name: Amazon Managed Service for Apache Flink Property Map Structure
  property_count: 0
  slug: amazon-managed-apache-flink-property-map-structure
- name: Amazon Managed Service for Apache Flink Property Value Structure
  property_count: 0
  slug: amazon-managed-apache-flink-property-value-structure
- name: Amazon Managed Service for Apache Flink Raw Input Record Structure
  property_count: 0
  slug: amazon-managed-apache-flink-raw-input-record-structure
- name: Amazon Managed Service for Apache Flink Raw Input Records Structure
  property_count: 0
  slug: amazon-managed-apache-flink-raw-input-records-structure
- name: Amazon Managed Service for Apache Flink Record Column Delimiter Structure
  property_count: 0
  slug: amazon-managed-apache-flink-record-column-delimiter-structure
- name: Amazon Managed Service for Apache Flink Record Column Mapping Structure
  property_count: 0
  slug: amazon-managed-apache-flink-record-column-mapping-structure
- name: Amazon Managed Service for Apache Flink Record Column Name Structure
  property_count: 0
  slug: amazon-managed-apache-flink-record-column-name-structure
- name: Amazon Managed Service for Apache Flink Record Column Sql Type Structure
  property_count: 0
  slug: amazon-managed-apache-flink-record-column-sql-type-structure
- name: Amazon Managed Service for Apache Flink Record Column Structure
  property_count: 3
  slug: amazon-managed-apache-flink-record-column-structure
- name: Amazon Managed Service for Apache Flink Record Columns Structure
  property_count: 0
  slug: amazon-managed-apache-flink-record-columns-structure
- name: Amazon Managed Service for Apache Flink Record Encoding Structure
  property_count: 0
  slug: amazon-managed-apache-flink-record-encoding-structure
- name: Amazon Managed Service for Apache Flink Record Format Structure
  property_count: 2
  slug: amazon-managed-apache-flink-record-format-structure
- name: Amazon Managed Service for Apache Flink Record Format Type Structure
  property_count: 0
  slug: amazon-managed-apache-flink-record-format-type-structure
- name: Amazon Managed Service for Apache Flink Record Row Delimiter Structure
  property_count: 0
  slug: amazon-managed-apache-flink-record-row-delimiter-structure
- name: Amazon Managed Service for Apache Flink Record Row Path Structure
  property_count: 0
  slug: amazon-managed-apache-flink-record-row-path-structure
- name: Amazon Managed Service for Apache Flink Reference Data Source Description Structure
  property_count: 4
  slug: amazon-managed-apache-flink-reference-data-source-description-structure
- name: Amazon Managed Service for Apache Flink Reference Data Source Descriptions Structure
  property_count: 0
  slug: amazon-managed-apache-flink-reference-data-source-descriptions-structure
- name: Amazon Managed Service for Apache Flink Reference Data Source Structure
  property_count: 3
  slug: amazon-managed-apache-flink-reference-data-source-structure
- name: Amazon Managed Service for Apache Flink Reference Data Source Update Structure
  property_count: 4
  slug: amazon-managed-apache-flink-reference-data-source-update-structure
- name: Amazon Managed Service for Apache Flink Reference Data Source Updates Structure
  property_count: 0
  slug: amazon-managed-apache-flink-reference-data-source-updates-structure
- name: Amazon Managed Service for Apache Flink Reference Data Sources Structure
  property_count: 0
  slug: amazon-managed-apache-flink-reference-data-sources-structure
- name: Amazon Managed Service for Apache Flink Resource Arn Structure
  property_count: 0
  slug: amazon-managed-apache-flink-resource-arn-structure
- name: Amazon Managed Service for Apache Flink Resource In Use Exception Structure
  property_count: 0
  slug: amazon-managed-apache-flink-resource-in-use-exception-structure
- name: Amazon Managed Service for Apache Flink Resource Not Found Exception Structure
  property_count: 0
  slug: amazon-managed-apache-flink-resource-not-found-exception-structure
- name: Amazon Managed Service for Apache Flink Resource Provisioned Throughput Exceeded Exception Structure
  property_count: 0
  slug: amazon-managed-apache-flink-resource-provisioned-throughput-exceeded-exception-structure
- name: Amazon Managed Service for Apache Flink Role Arn Structure
  property_count: 0
  slug: amazon-managed-apache-flink-role-arn-structure
- name: Amazon Managed Service for Apache Flink Rollback Application Request Structure
  property_count: 2
  slug: amazon-managed-apache-flink-rollback-application-request-structure
- name: Amazon Managed Service for Apache Flink Rollback Application Response Structure
  property_count: 1
  slug: amazon-managed-apache-flink-rollback-application-response-structure
- name: Amazon Managed Service for Apache Flink Run Configuration Description Structure
  property_count: 2
  slug: amazon-managed-apache-flink-run-configuration-description-structure
- name: Amazon Managed Service for Apache Flink Run Configuration Structure
  property_count: 3
  slug: amazon-managed-apache-flink-run-configuration-structure
- name: Amazon Managed Service for Apache Flink Run Configuration Update Structure
  property_count: 2
  slug: amazon-managed-apache-flink-run-configuration-update-structure
- name: Amazon Managed Service for Apache Flink Runtime Environment Structure
  property_count: 0
  slug: amazon-managed-apache-flink-runtime-environment-structure
- name: Amazon Managed Service for Apache Flink S3 Application Code Location Description Structure
  property_count: 3
  slug: amazon-managed-apache-flink-s3-application-code-location-description-structure
- name: Amazon Managed Service for Apache Flink S3 Configuration Structure
  property_count: 2
  slug: amazon-managed-apache-flink-s3-configuration-structure
- name: Amazon Managed Service for Apache Flink S3 Content Base Location Description Structure
  property_count: 2
  slug: amazon-managed-apache-flink-s3-content-base-location-description-structure
- name: Amazon Managed Service for Apache Flink S3 Content Base Location Structure
  property_count: 2
  slug: amazon-managed-apache-flink-s3-content-base-location-structure
- name: Amazon Managed Service for Apache Flink S3 Content Base Location Update Structure
  property_count: 2
  slug: amazon-managed-apache-flink-s3-content-base-location-update-structure
- name: Amazon Managed Service for Apache Flink S3 Content Location Structure
  property_count: 3
  slug: amazon-managed-apache-flink-s3-content-location-structure
- name: Amazon Managed Service for Apache Flink S3 Content Location Update Structure
  property_count: 3
  slug: amazon-managed-apache-flink-s3-content-location-update-structure
- name: Amazon Managed Service for Apache Flink S3 Reference Data Source Description Structure
  property_count: 3
  slug: amazon-managed-apache-flink-s3-reference-data-source-description-structure
- name: Amazon Managed Service for Apache Flink S3 Reference Data Source Structure
  property_count: 2
  slug: amazon-managed-apache-flink-s3-reference-data-source-structure
- name: Amazon Managed Service for Apache Flink S3 Reference Data Source Update Structure
  property_count: 2
  slug: amazon-managed-apache-flink-s3-reference-data-source-update-structure
- name: Amazon Managed Service for Apache Flink Security Group Id Structure
  property_count: 0
  slug: amazon-managed-apache-flink-security-group-id-structure
- name: Amazon Managed Service for Apache Flink Security Group Ids Structure
  property_count: 0
  slug: amazon-managed-apache-flink-security-group-ids-structure
- name: Amazon Managed Service for Apache Flink Service Unavailable Exception Structure
  property_count: 0
  slug: amazon-managed-apache-flink-service-unavailable-exception-structure
- name: Amazon Managed Service for Apache Flink Session Expiration Duration In Seconds Structure
  property_count: 0
  slug: amazon-managed-apache-flink-session-expiration-duration-in-seconds-structure
- name: Amazon Managed Service for Apache Flink Snapshot Details Structure
  property_count: 4
  slug: amazon-managed-apache-flink-snapshot-details-structure
- name: Amazon Managed Service for Apache Flink Snapshot Name Structure
  property_count: 0
  slug: amazon-managed-apache-flink-snapshot-name-structure
- name: Amazon Managed Service for Apache Flink Snapshot Status Structure
  property_count: 0
  slug: amazon-managed-apache-flink-snapshot-status-structure
- name: Amazon Managed Service for Apache Flink Snapshot Summaries Structure
  property_count: 0
  slug: amazon-managed-apache-flink-snapshot-summaries-structure
- name: Amazon Managed Service for Apache Flink Source Schema Structure
  property_count: 3
  slug: amazon-managed-apache-flink-source-schema-structure
- name: Amazon Managed Service for Apache Flink Sql Application Configuration Description Structure
  property_count: 3
  slug: amazon-managed-apache-flink-sql-application-configuration-description-structure
- name: Amazon Managed Service for Apache Flink Sql Application Configuration Structure
  property_count: 3
  slug: amazon-managed-apache-flink-sql-application-configuration-structure
- name: Amazon Managed Service for Apache Flink Sql Application Configuration Update Structure
  property_count: 3
  slug: amazon-managed-apache-flink-sql-application-configuration-update-structure
- name: Amazon Managed Service for Apache Flink Sql Run Configuration Structure
  property_count: 2
  slug: amazon-managed-apache-flink-sql-run-configuration-structure
- name: Amazon Managed Service for Apache Flink Sql Run Configurations Structure
  property_count: 0
  slug: amazon-managed-apache-flink-sql-run-configurations-structure
- name: Amazon Managed Service for Apache Flink Start Application Request Structure
  property_count: 2
  slug: amazon-managed-apache-flink-start-application-request-structure
- name: Amazon Managed Service for Apache Flink Start Application Response Structure
  property_count: 0
  slug: amazon-managed-apache-flink-start-application-response-structure
- name: Amazon Managed Service for Apache Flink Stop Application Request Structure
  property_count: 2
  slug: amazon-managed-apache-flink-stop-application-request-structure
- name: Amazon Managed Service for Apache Flink Stop Application Response Structure
  property_count: 0
  slug: amazon-managed-apache-flink-stop-application-response-structure
- name: Amazon Managed Service for Apache Flink Subnet Id Structure
  property_count: 0
  slug: amazon-managed-apache-flink-subnet-id-structure
- name: Amazon Managed Service for Apache Flink Subnet Ids Structure
  property_count: 0
  slug: amazon-managed-apache-flink-subnet-ids-structure
- name: Amazon Managed Service for Apache Flink Tag Key Structure
  property_count: 0
  slug: amazon-managed-apache-flink-tag-key-structure
- name: Amazon Managed Service for Apache Flink Tag Keys Structure
  property_count: 0
  slug: amazon-managed-apache-flink-tag-keys-structure
- name: Amazon Managed Service for Apache Flink Tag Resource Request Structure
  property_count: 2
  slug: amazon-managed-apache-flink-tag-resource-request-structure
- name: Amazon Managed Service for Apache Flink Tag Resource Response Structure
  property_count: 0
  slug: amazon-managed-apache-flink-tag-resource-response-structure
- name: Amazon Managed Service for Apache Flink Tag Structure
  property_count: 2
  slug: amazon-managed-apache-flink-tag-structure
- name: Amazon Managed Service for Apache Flink Tag Value Structure
  property_count: 0
  slug: amazon-managed-apache-flink-tag-value-structure
- name: Amazon Managed Service for Apache Flink Tags Structure
  property_count: 0
  slug: amazon-managed-apache-flink-tags-structure
- name: Amazon Managed Service for Apache Flink Text Content Structure
  property_count: 0
  slug: amazon-managed-apache-flink-text-content-structure
- name: Amazon Managed Service for Apache Flink Timestamp Structure
  property_count: 0
  slug: amazon-managed-apache-flink-timestamp-structure
- name: Amazon Managed Service for Apache Flink Too Many Tags Exception Structure
  property_count: 0
  slug: amazon-managed-apache-flink-too-many-tags-exception-structure
- name: Amazon Managed Service for Apache Flink Unable To Detect Schema Exception Structure
  property_count: 0
  slug: amazon-managed-apache-flink-unable-to-detect-schema-exception-structure
- name: Amazon Managed Service for Apache Flink Unsupported Operation Exception Structure
  property_count: 0
  slug: amazon-managed-apache-flink-unsupported-operation-exception-structure
- name: Amazon Managed Service for Apache Flink Untag Resource Request Structure
  property_count: 2
  slug: amazon-managed-apache-flink-untag-resource-request-structure
- name: Amazon Managed Service for Apache Flink Untag Resource Response Structure
  property_count: 0
  slug: amazon-managed-apache-flink-untag-resource-response-structure
- name: Amazon Managed Service for Apache Flink Update Application Maintenance Configuration Request Structure
  property_count: 2
  slug: amazon-managed-apache-flink-update-application-maintenance-configuration-request-structure
- name: Amazon Managed Service for Apache Flink Update Application Maintenance Configuration Response Structure
  property_count: 2
  slug: amazon-managed-apache-flink-update-application-maintenance-configuration-response-structure
- name: Amazon Managed Service for Apache Flink Update Application Request Structure
  property_count: 7
  slug: amazon-managed-apache-flink-update-application-request-structure
- name: Amazon Managed Service for Apache Flink Update Application Response Structure
  property_count: 1
  slug: amazon-managed-apache-flink-update-application-response-structure
- name: Amazon Managed Service for Apache Flink Url Type Structure
  property_count: 0
  slug: amazon-managed-apache-flink-url-type-structure
- name: Amazon Managed Service for Apache Flink Vpc Configuration Description Structure
  property_count: 4
  slug: amazon-managed-apache-flink-vpc-configuration-description-structure
- name: Amazon Managed Service for Apache Flink Vpc Configuration Descriptions Structure
  property_count: 0
  slug: amazon-managed-apache-flink-vpc-configuration-descriptions-structure
- name: Amazon Managed Service for Apache Flink Vpc Configuration Structure
  property_count: 2
  slug: amazon-managed-apache-flink-vpc-configuration-structure
- name: Amazon Managed Service for Apache Flink Vpc Configuration Update Structure
  property_count: 3
  slug: amazon-managed-apache-flink-vpc-configuration-update-structure
- name: Amazon Managed Service for Apache Flink Vpc Configuration Updates Structure
  property_count: 0
  slug: amazon-managed-apache-flink-vpc-configuration-updates-structure
- name: Amazon Managed Service for Apache Flink Vpc Configurations Structure
  property_count: 0
  slug: amazon-managed-apache-flink-vpc-configurations-structure
- name: Amazon Managed Service for Apache Flink Vpc Id Structure
  property_count: 0
  slug: amazon-managed-apache-flink-vpc-id-structure
- name: Amazon Managed Service for Apache Flink Zeppelin Application Configuration Description Structure
  property_count: 4
  slug: amazon-managed-apache-flink-zeppelin-application-configuration-description-structure
- name: Amazon Managed Service for Apache Flink Zeppelin Application Configuration Structure
  property_count: 4
  slug: amazon-managed-apache-flink-zeppelin-application-configuration-structure
- name: Amazon Managed Service for Apache Flink Zeppelin Application Configuration Update Structure
  property_count: 4
  slug: amazon-managed-apache-flink-zeppelin-application-configuration-update-structure
- name: Amazon Managed Service for Apache Flink Zeppelin Monitoring Configuration Description Structure
  property_count: 1
  slug: amazon-managed-apache-flink-zeppelin-monitoring-configuration-description-structure
- name: Amazon Managed Service for Apache Flink Zeppelin Monitoring Configuration Structure
  property_count: 1
  slug: amazon-managed-apache-flink-zeppelin-monitoring-configuration-structure
- name: Amazon Managed Service for Apache Flink Zeppelin Monitoring Configuration Update Structure
  property_count: 1
  slug: amazon-managed-apache-flink-zeppelin-monitoring-configuration-update-structure
- name: Amazon Managed Service for Apache Flink Zip File Content Structure
  property_count: 0
  slug: amazon-managed-apache-flink-zip-file-content-structure
jsonld:
- class_count: 182
  name: Amazon Managed Apache Flink Context
  property_count: 153
  slug: amazon-managed-apache-flink-context
layout: provider
modified: '2026-09-16'
name: Amazon Managed Service for Apache Flink
nav: Providers
network: true
overview: 'Amazon Managed Service for Apache Flink is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Amazon Kinesis Analytics API, Managed Apache Flink Operations API, and Managed Apache Flink Snapshot API. Tagged areas include Apache Flink, Amazon Web Services, Big Data, Real-Time Processing, and Streaming Analytics.


  The Amazon Managed Service for Apache Flink catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Managed Service for Apache Flink''s developer surface includes CLI, API reference, getting-started guide, authentication, developer portal, documentation, support, and 45 more developer resources.'
plans:
- name: Amazon Managed Service for Apache Flink Plans Pricing
  plan_count: 3
  slug: amazon-managed-apache-flink-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 8
  name: Amazon Managed Service for Apache Flink Rate Limits
  slug: amazon-managed-apache-flink-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Managed Service for Apache Flink — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-managed-apache-flink-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Amazon Managed Service for Apache Flink API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: amazon-managed-apache-flink-rules
- authorship: generated
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: Amazon Managed Service for Apache Flink API Rules
  rule_count: 21
  severity_counts:
    error: 7
    hint: 0
    info: 4
    warn: 10
  slug: amazon-managed-apache-flink-spectral-rules
score:
  band: exemplar
  composite: 79.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 76.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.98
  coverage:
    artifact_dirs: 46
    catalog_earned: 96.0
    catalog_earned_first_party: 24.0
    catalog_gap: 19.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 81.5
    developer_ergonomics: 85.0
    discoverability: 91.1
    operational_transparency: 57.1
  previous_composite: 79.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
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
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-managed-apache-flink/amazon-managed-apache-flink-2026-06-20T171732.png
security:
- kind: authentication
  name: Amazon Managed Service for Apache Flink Authentication
  slug: amazon-managed-apache-flink-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Managed Service for Apache Flink Domain Security
  slug: amazon-managed-apache-flink-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Managed Service for Apache Flink Vulnerability Disclosure
  slug: amazon-managed-apache-flink-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Managed Service for Apache Flink Trust Center
  slug: amazon-managed-apache-flink-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 2
skills:
- name: deploy-flink-application
  slug: amazon-managed-apache-flink-deploy-application
  url: https://artifacts.apis.io/amazon-managed-apache-flink/skills/amazon-managed-apache-flink-deploy-application.md
- name: update-and-rollback-flink-application
  slug: amazon-managed-apache-flink-update-and-rollback
  url: https://artifacts.apis.io/amazon-managed-apache-flink/skills/amazon-managed-apache-flink-update-and-rollback.md
slug: amazon-managed-apache-flink
tags:
- Apache Flink
- Amazon Web Services
- Big Data
- Real-Time Processing
- Streaming Analytics
use_cases:
- description: Build streaming analytics pipelines to analyze data as it arrives from IoT devices, logs, or transactions.
  name: Real-Time Analytics
- description: Process and transform event streams for real-time dashboards and operational monitoring.
  name: Event-Driven Processing
- description: Detect anomalies in streaming data for fraud detection and security monitoring.
  name: Anomaly Detection
- description: Build real-time ETL pipelines to transform and enrich streaming data before loading to destinations.
  name: ETL Pipelines
website: https://aws.amazon.com/managed-service-apache-flink/
---
