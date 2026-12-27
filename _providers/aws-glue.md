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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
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
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 195
  human_in_the_loop: 12
  name: AWS Glue Agentic Access
  operation_count: 307
  slug: aws-glue-agentic-access
  summary_line: 307 operations · 195 acting · 12 human-in-the-loop
api_count: 221
apis:
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The AWS Glue API API from AWS Glue — 1 operation(s) for aws glue api.
  name: AWS Glue AWS Glue API
  phrasing_intents:
  - id: TestConnection
    intent: Test a connection's credentials
    question: How do I check that my database connection credentials are valid?
  - id: BatchGetDataQualityResultV2
    intent: Get several data quality results
    question: Can I fetch the results of many data quality evaluations at once?
  - id: GetDataQualityResultV2
    intent: Get one data quality result
    question: What did a single data quality rule evaluation return?
  - id: BatchGetDataQualityRulesetEvaluationRun
    intent: Get several data quality evaluation runs
    question: Can I retrieve the details of multiple data quality evaluation runs together?
  - id: BatchGetIterableForms
    intent: Get items from an iterable form
    question: How do I fetch several items from an iterable form on a table?
  - id: ListIterableForms
    intent: List items in an iterable form
    question: What columns does a table asset have?
  - id: BatchPutDataQualityStatisticAnnotation
    intent: Annotate data quality statistics over time
    question: How do I mark datapoints as included for a data quality statistic?
  - id: ListDataQualityStatisticAnnotations
    intent: List data quality statistic annotations
    question: Which datapoints have been annotated for a data quality statistic?
  phrasing_ops: 29
  slug: aws-glue-aws-glue-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.BatchCreatePartition API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.batchcreatepartition api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.BatchCreatePartition API'
  phrasing_intents:
  - id: BatchCreatePartition
    intent: Create partitions in bulk
    question: How do I add many partitions to a table at once?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-batchcreatepartition-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.BatchDeleteConnection API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.batchdeleteconnection api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.BatchDeleteConnection API'
  phrasing_intents:
  - id: BatchDeleteConnection
    intent: Delete several connections from the Data Catalog
    question: How do I remove a batch of connection definitions from the Data Catalog?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-batchdeleteconnection-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.BatchDeletePartition API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.batchdeletepartition api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.BatchDeletePartition API'
  phrasing_intents:
  - id: BatchDeletePartition
    intent: Delete several partitions in one call
    question: Can I remove many partitions from a table in a single request?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-batchdeletepartition-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.BatchDeleteTable API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.batchdeletetable api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.BatchDeleteTable API'
  phrasing_intents:
  - id: BatchDeleteTable
    intent: Delete several tables at once
    question: How do I delete multiple tables in one call?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-batchdeletetable-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.BatchDeleteTableVersion API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.batchdeletetableversion api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.BatchDeleteTableVersion API'
  phrasing_intents:
  - id: BatchDeleteTableVersion
    intent: Delete a batch of table versions
    question: How do I remove several old versions of a table at once?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-batchdeletetableversion-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.BatchGetBlueprints API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.batchgetblueprints api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.BatchGetBlueprints API'
  phrasing_intents:
  - id: BatchGetBlueprints
    intent: Look up several blueprints at once
    question: How do I fetch several AWS Glue blueprints in one call?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-batchgetblueprints-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.BatchGetCrawlers API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.batchgetcrawlers api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.BatchGetCrawlers API'
  phrasing_intents:
  - id: BatchGetCrawlers
    intent: Get metadata for several crawlers
    question: How do I fetch the metadata for a batch of Glue crawlers by name?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-batchgetcrawlers-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.BatchGetCustomEntityTypes API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.batchgetcustomentitytypes api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.BatchGetCustomEntityTypes API'
  phrasing_intents:
  - id: BatchGetCustomEntityTypes
    intent: Get custom entity types by name
    question: How do I look up several custom entity types at once by name?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-batchgetcustomentitytypes-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.BatchGetDataQualityResult API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.batchgetdataqualityresult api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.BatchGetDataQualityResult API'
  phrasing_intents:
  - id: BatchGetDataQualityResult
    intent: Get data quality results by ID
    question: How do I fetch the data quality results for several result IDs at once?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-batchgetdataqualityresult-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.BatchGetDevEndpoints API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.batchgetdevendpoints api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.BatchGetDevEndpoints API'
  phrasing_intents:
  - id: BatchGetDevEndpoints
    intent: Look up development endpoints
    question: Can I fetch metadata for several development endpoints at once?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-batchgetdevendpoints-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.BatchGetJobs API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.batchgetjobs api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.BatchGetJobs API'
  phrasing_intents:
  - id: BatchGetJobs
    intent: Get metadata for several Glue jobs
    question: Can I fetch metadata for a batch of Glue jobs by name?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-batchgetjobs-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.BatchGetPartition API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.batchgetpartition api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.BatchGetPartition API'
  phrasing_intents:
  - id: BatchGetPartition
    intent: Get partitions in bulk
    question: How do I fetch several partitions of a table at once?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-batchgetpartition-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.BatchGetTriggers API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.batchgettriggers api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.BatchGetTriggers API'
  phrasing_intents:
  - id: BatchGetTriggers
    intent: Get metadata for several triggers
    question: Can I fetch metadata for a batch of trigger names at once?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-batchgettriggers-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.BatchGetWorkflows API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.batchgetworkflows api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.BatchGetWorkflows API'
  phrasing_intents:
  - id: BatchGetWorkflows
    intent: Get metadata for several workflows
    question: How do I fetch metadata for a batch of Glue workflows by name?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-batchgetworkflows-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.BatchStopJobRun API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.batchstopjobrun api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.BatchStopJobRun API'
  phrasing_intents:
  - id: BatchStopJobRun
    intent: Stop several job runs at once
    question: How do I stop multiple job runs of a Glue job definition in one call?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-batchstopjobrun-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.BatchUpdatePartition API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.batchupdatepartition api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.BatchUpdatePartition API'
  phrasing_intents:
  - id: BatchUpdatePartition
    intent: Update many partitions at once
    question: Can I update several partitions in one request?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-batchupdatepartition-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.CancelDataQualityRuleRecommen… API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.canceldataqualityrulerecommen….'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.CancelDataQualityRuleRecommen… API'
  phrasing_intents:
  - id: CancelDataQualityRuleRecommendationRun
    intent: Cancel a data quality rule recommendation run
    question: How do I stop a data quality rule recommendation run I started?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-canceldataqualityrulerecommen-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.CancelDataQualityRulesetEvalu… API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.canceldataqualityrulesetevalu….'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.CancelDataQualityRulesetEvalu… API'
  phrasing_intents:
  - id: CancelDataQualityRulesetEvaluationRun
    intent: Cancel a data quality ruleset evaluation
    question: How do I stop a data quality ruleset evaluation that is in progress?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-canceldataqualityrulesetevalu-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.CancelMLTaskRun API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.cancelmltaskrun api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.CancelMLTaskRun API'
  phrasing_intents:
  - id: CancelMLTaskRun
    intent: Cancel a machine learning task run
    question: How do I stop a machine learning task run that is still running?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-cancelmltaskrun-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.CancelStatement API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.cancelstatement api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.CancelStatement API'
  phrasing_intents:
  - id: CancelStatement
    intent: Cancel a running statement
    question: How do I stop a long-running statement in AWS Glue?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-cancelstatement-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.CheckSchemaVersionValidity… API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.checkschemaversionvalidity….'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.CheckSchemaVersionValidity… API'
  phrasing_intents:
  - id: CheckSchemaVersionValidity
    intent: Validate a schema definition
    question: Is this Avro or JSON schema definition valid?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-checkschemaversionvalidity-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.CreateBlueprint API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.createblueprint api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.CreateBlueprint API'
  phrasing_intents:
  - id: CreateBlueprint
    intent: Register a blueprint with Glue
    question: How do I register a new blueprint for my ETL jobs?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-createblueprint-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.CreateClassifier API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.createclassifier api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.CreateClassifier API'
  phrasing_intents:
  - id: CreateClassifier
    intent: Create a classifier
    question: How do I create a classifier to parse my data files?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-createclassifier-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.CreateConnection API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.createconnection api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.CreateConnection API'
  phrasing_intents:
  - id: CreateConnection
    intent: Create a connection to a data source
    question: How do I connect Glue to a database or data store in the Data Catalog?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-createconnection-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.CreateCrawler API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.createcrawler api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.CreateCrawler API'
  phrasing_intents:
  - id: CreateCrawler
    intent: Create a crawler
    question: How do I crawl an S3 bucket and write the table schema to the Data Catalog?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-createcrawler-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.CreateCustomEntityType API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.createcustomentitytype api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.CreateCustomEntityType API'
  phrasing_intents:
  - id: CreateCustomEntityType
    intent: Create a custom pattern for sensitive data detection
    question: How do I create a custom pattern to detect sensitive data in my data catalog?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-createcustomentitytype-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.CreateDatabase API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.createdatabase api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.CreateDatabase API'
  phrasing_intents:
  - id: CreateDatabase
    intent: Create a database in the Data Catalog
    question: How do I create a new database in AWS Glue?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-createdatabase-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.CreateDataQualityRuleset API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.createdataqualityruleset api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.CreateDataQualityRuleset API'
  phrasing_intents:
  - id: CreateDataQualityRuleset
    intent: Create a data quality ruleset
    question: How do I create a data quality ruleset for a Glue table?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-createdataqualityruleset-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.CreateDevEndpoint API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.createdevendpoint api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.CreateDevEndpoint API'
  phrasing_intents:
  - id: CreateDevEndpoint
    intent: Create a development endpoint
    question: How do I create a development endpoint for interactive Spark debugging?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-createdevendpoint-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.CreateJob API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.createjob api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.CreateJob API'
  phrasing_intents:
  - id: CreateJob
    intent: Create a job definition
    question: How do I define a new ETL job in AWS Glue?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-createjob-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.CreateMLTransform API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.createmltransform api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.CreateMLTransform API'
  phrasing_intents:
  - id: CreateMLTransform
    intent: Create a machine learning transform
    question: How do I create a machine learning transform for deduplicating data?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-createmltransform-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.CreatePartition API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.createpartition api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.CreatePartition API'
  phrasing_intents:
  - id: CreatePartition
    intent: Create a partition in a table
    question: How do I add a partition to a Glue table?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-createpartition-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.CreatePartitionIndex API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.createpartitionindex api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.CreatePartitionIndex API'
  phrasing_intents:
  - id: CreatePartitionIndex
    intent: Create a partition index on a table
    question: How do I speed up partitioned table scans by creating a partition index?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-createpartitionindex-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.CreateRegistry API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.createregistry api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.CreateRegistry API'
  phrasing_intents:
  - id: CreateRegistry
    intent: Create a schema registry
    question: How do I create a registry to hold my schemas?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-createregistry-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.CreateSchema API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.createschema api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.CreateSchema API'
  phrasing_intents:
  - id: CreateSchema
    intent: Create a schema set
    question: How do I register a new Avro or JSON schema in Glue Schema Registry?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-createschema-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.CreateScript API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.createscript api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.CreateScript API'
  phrasing_intents:
  - id: CreateScript
    intent: Generate code from a DAG
    question: How do I turn a directed acyclic graph into code?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-createscript-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.CreateSecurityConfiguration… API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.createsecurityconfiguration….'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.CreateSecurityConfiguration… API'
  phrasing_intents:
  - id: CreateSecurityConfiguration
    intent: Create a security configuration
    question: How do I encrypt data at rest in Glue with a new security configuration?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-createsecurityconfiguration-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.CreateSession API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.createsession api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.CreateSession API'
  phrasing_intents:
  - id: CreateSession
    intent: Create a Spark or Python shell session
    question: How do I start a Spark shell session in AWS Glue?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-createsession-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.CreateTable API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.createtable api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.CreateTable API'
  phrasing_intents:
  - id: CreateTable
    intent: Create a table in the Data Catalog
    question: How do I register a new table in the Glue Data Catalog?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-createtable-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.CreateTrigger API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.createtrigger api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.CreateTrigger API'
  phrasing_intents:
  - id: CreateTrigger
    intent: Create a trigger
    question: How do I start a workflow automatically when a crawler finishes?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-createtrigger-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.CreateUserDefinedFunction API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.createuserdefinedfunction api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.CreateUserDefinedFunction API'
  phrasing_intents:
  - id: CreateUserDefinedFunction
    intent: Create a user-defined function in the Data Catalog
    question: How do I add a custom UDF to a Glue database?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-createuserdefinedfunction-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.CreateWorkflow API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.createworkflow api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.CreateWorkflow API'
  phrasing_intents:
  - id: CreateWorkflow
    intent: Create a workflow
    question: How do I create a new workflow in AWS Glue?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-createworkflow-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.DeleteBlueprint API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.deleteblueprint api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.DeleteBlueprint API'
  phrasing_intents:
  - id: DeleteBlueprint
    intent: Delete a blueprint
    question: How do I delete a blueprint I no longer use?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-deleteblueprint-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.DeleteClassifier API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.deleteclassifier api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.DeleteClassifier API'
  phrasing_intents:
  - id: DeleteClassifier
    intent: Remove a classifier from the Data Catalog
    question: How do I delete a classifier I no longer use?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-deleteclassifier-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.DeleteColumnStatisticsForPart… API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.deletecolumnstatisticsforpart….'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.DeleteColumnStatisticsForPart… API'
  phrasing_intents:
  - id: DeleteColumnStatisticsForPartition
    intent: Delete column statistics for a partition
    question: How do I clear column statistics for a specific partition?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-deletecolumnstatisticsforpart-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.DeleteColumnStatisticsForTabl… API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.deletecolumnstatisticsfortabl….'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.DeleteColumnStatisticsForTabl… API'
  phrasing_intents:
  - id: DeleteColumnStatisticsForTable
    intent: Delete column statistics for a table
    question: How do I clear statistics for a column in a Glue table?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-deletecolumnstatisticsfortabl-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.DeleteConnection API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.deleteconnection api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.DeleteConnection API'
  phrasing_intents:
  - id: DeleteConnection
    intent: Delete a Data Catalog connection
    question: How do I remove a connection from the Data Catalog?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-deleteconnection-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.DeleteCrawler API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.deletecrawler api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.DeleteCrawler API'
  phrasing_intents:
  - id: DeleteCrawler
    intent: Delete a crawler
    question: Can I remove a crawler from the Data Catalog?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-deletecrawler-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.DeleteCustomEntityType API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.deletecustomentitytype api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.DeleteCustomEntityType API'
  phrasing_intents:
  - id: DeleteCustomEntityType
    intent: Delete a custom entity type
    question: How do I remove a custom pattern I created?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-deletecustomentitytype-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.DeleteDatabase API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.deletedatabase api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.DeleteDatabase API'
  phrasing_intents:
  - id: DeleteDatabase
    intent: Delete a Data Catalog database
    question: How do I remove a database from the Data Catalog?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-deletedatabase-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.DeleteDataQualityRuleset API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.deletedataqualityruleset api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.DeleteDataQualityRuleset API'
  phrasing_intents:
  - id: DeleteDataQualityRuleset
    intent: Delete a data quality ruleset
    question: How do I delete a data quality ruleset I no longer use?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-deletedataqualityruleset-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.DeleteDevEndpoint API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.deletedevendpoint api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.DeleteDevEndpoint API'
  phrasing_intents:
  - id: DeleteDevEndpoint
    intent: Delete a development endpoint
    question: How do I remove a development endpoint I no longer use?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-deletedevendpoint-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.DeleteJob API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.deletejob api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.DeleteJob API'
  phrasing_intents:
  - id: DeleteJob
    intent: Delete a job definition
    question: How do I delete a job definition I no longer use?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-deletejob-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.DeleteMLTransform API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.deletemltransform api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.DeleteMLTransform API'
  phrasing_intents:
  - id: DeleteMLTransform
    intent: Delete a machine learning transform
    question: How do I delete a machine learning transform I no longer need?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-deletemltransform-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.DeletePartition API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.deletepartition api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.DeletePartition API'
  phrasing_intents:
  - id: DeletePartition
    intent: Delete a partition from a table
    question: How do I remove a stale partition from a Glue table?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-deletepartition-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.DeletePartitionIndex API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.deletepartitionindex api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.DeletePartitionIndex API'
  phrasing_intents:
  - id: DeletePartitionIndex
    intent: Delete a partition index from a table
    question: How do I remove a partition index from a Glue table?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-deletepartitionindex-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.DeleteRegistry API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.deleteregistry api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.DeleteRegistry API'
  phrasing_intents:
  - id: DeleteRegistry
    intent: Delete a registry and all its schemas
    question: How do I delete a registry and every schema it contains?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-deleteregistry-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.DeleteResourcePolicy API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.deleteresourcepolicy api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.DeleteResourcePolicy API'
  phrasing_intents:
  - id: DeleteResourcePolicy
    intent: Delete a resource policy
    question: How do I remove a resource policy from a Glue resource?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-deleteresourcepolicy-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.DeleteSchema API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.deleteschema api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.DeleteSchema API'
  phrasing_intents:
  - id: DeleteSchema
    intent: Delete a schema set and all its versions
    question: How do I delete a schema set and every version of it?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-deleteschema-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.DeleteSchemaVersions API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.deleteschemaversions api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.DeleteSchemaVersions API'
  phrasing_intents:
  - id: DeleteSchemaVersions
    intent: Delete schema versions
    question: How do I remove old versions of a schema?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-deleteschemaversions-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.DeleteSecurityConfiguration… API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.deletesecurityconfiguration….'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.DeleteSecurityConfiguration… API'
  phrasing_intents:
  - id: DeleteSecurityConfiguration
    intent: Delete a security configuration
    question: How do I delete a security configuration from AWS Glue?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-deletesecurityconfiguration-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.DeleteSession API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.deletesession api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.DeleteSession API'
  phrasing_intents:
  - id: DeleteSession
    intent: Delete a Glue session
    question: How do I end a Spark session in AWS Glue?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-deletesession-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.DeleteTable API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.deletetable api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.DeleteTable API'
  phrasing_intents:
  - id: DeleteTable
    intent: Delete a table from the Data Catalog
    question: How do I remove a table definition from the Data Catalog?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-deletetable-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.DeleteTableVersion API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.deletetableversion api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.DeleteTableVersion API'
  phrasing_intents:
  - id: DeleteTableVersion
    intent: Delete a version of a table
    question: How do I remove an old version of a table?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-deletetableversion-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.DeleteTrigger API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.deletetrigger api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.DeleteTrigger API'
  phrasing_intents:
  - id: DeleteTrigger
    intent: Delete a trigger
    question: How do I delete a trigger I no longer need?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-deletetrigger-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.DeleteUserDefinedFunction API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.deleteuserdefinedfunction api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.DeleteUserDefinedFunction API'
  phrasing_intents:
  - id: DeleteUserDefinedFunction
    intent: Delete a user-defined function
    question: How do I remove a custom function from the Data Catalog?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-deleteuserdefinedfunction-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.DeleteWorkflow API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.deleteworkflow api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.DeleteWorkflow API'
  phrasing_intents:
  - id: DeleteWorkflow
    intent: Delete a Glue workflow
    question: How do I delete a workflow I no longer use?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-deleteworkflow-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetBlueprint API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getblueprint api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetBlueprint API'
  phrasing_intents:
  - id: GetBlueprint
    intent: Get a blueprint's details
    question: How do I look up the details of a blueprint by name?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getblueprint-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetBlueprintRun API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getblueprintrun api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetBlueprintRun API'
  phrasing_intents:
  - id: GetBlueprintRun
    intent: Get a blueprint run
    question: How do I see the details of a specific blueprint run?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getblueprintrun-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetBlueprintRuns API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getblueprintruns api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetBlueprintRuns API'
  phrasing_intents:
  - id: GetBlueprintRuns
    intent: Get runs of a blueprint
    question: How do I see the runs of a Glue blueprint?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getblueprintruns-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetCatalogImportStatus API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getcatalogimportstatus api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetCatalogImportStatus API'
  phrasing_intents:
  - id: GetCatalogImportStatus
    intent: Get the status of a data catalog import
    question: Has my data catalog import finished?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getcatalogimportstatus-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetClassifier API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getclassifier api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetClassifier API'
  phrasing_intents:
  - id: GetClassifier
    intent: Get a classifier by name
    question: How do I look up a classifier by its name?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getclassifier-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetClassifiers API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getclassifiers api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetClassifiers API'
  phrasing_intents:
  - id: GetClassifiers
    intent: List classifiers in the Data Catalog
    question: What classifiers are registered in my Data Catalog?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getclassifiers-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetColumnStatisticsForPartiti… API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getcolumnstatisticsforpartiti….'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetColumnStatisticsForPartiti… API'
  phrasing_intents:
  - id: GetColumnStatisticsForPartition
    intent: Get column statistics for a partition
    question: How do I see min, max and null counts for a partition's columns?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getcolumnstatisticsforpartiti-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetColumnStatisticsForTable… API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getcolumnstatisticsfortable….'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetColumnStatisticsForTable… API'
  phrasing_intents:
  - id: GetColumnStatisticsForTable
    intent: Get column statistics for a table
    question: How do I get statistics for specific columns in a Glue table?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getcolumnstatisticsfortable-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetConnection API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getconnection api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetConnection API'
  phrasing_intents:
  - id: GetConnection
    intent: Get a Data Catalog connection definition
    question: How do I retrieve the definition of a connection in the Data Catalog?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getconnection-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetConnections API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getconnections api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetConnections API'
  phrasing_intents:
  - id: GetConnections
    intent: List connections in the Data Catalog
    question: Which connections are defined in my Data Catalog?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getconnections-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetCrawler API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getcrawler api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetCrawler API'
  phrasing_intents:
  - id: GetCrawler
    intent: Get a crawler's metadata
    question: How do I see when a crawler last ran and what it found?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getcrawler-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetCrawlerMetrics API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getcrawlermetrics api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetCrawlerMetrics API'
  phrasing_intents:
  - id: GetCrawlerMetrics
    intent: Get metrics for crawlers
    question: How do I see how long my crawlers have been running?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getcrawlermetrics-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetCrawlers API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getcrawlers api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetCrawlers API'
  phrasing_intents:
  - id: GetCrawlers
    intent: List all crawlers
    question: Which crawlers are defined in my AWS Glue account?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getcrawlers-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetCustomEntityType API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getcustomentitytype api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetCustomEntityType API'
  phrasing_intents:
  - id: GetCustomEntityType
    intent: Get a custom pattern
    question: How do I look up the details of a custom pattern by name?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getcustomentitytype-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetDatabase API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getdatabase api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetDatabase API'
  phrasing_intents:
  - id: GetDatabase
    intent: Get a database definition
    question: How do I look up the definition of a database in AWS Glue?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getdatabase-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetDatabases API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getdatabases api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetDatabases API'
  phrasing_intents:
  - id: GetDatabases
    intent: List databases in a Data Catalog
    question: Which databases are defined in my Data Catalog?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getdatabases-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetDataCatalogEncryptionSetti… API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getdatacatalogencryptionsetti….'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetDataCatalogEncryptionSetti… API'
  phrasing_intents:
  - id: GetDataCatalogEncryptionSettings
    intent: Get the Data Catalog encryption settings
    question: Which encryption settings are configured for my Data Catalog?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getdatacatalogencryptionsetti-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetDataflowGraph API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getdataflowgraph api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetDataflowGraph API'
  phrasing_intents:
  - id: GetDataflowGraph
    intent: Transform a Python script into a dataflow graph
    question: How do I turn a Python script into a directed acyclic graph of ETL steps?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getdataflowgraph-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetDataQualityResult API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getdataqualityresult api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetDataQualityResult API'
  phrasing_intents:
  - id: GetDataQualityResult
    intent: Get a data quality rule evaluation result
    question: How do I get the outcome of a data quality rule evaluation?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getdataqualityresult-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetDataQualityRuleRecommendat… API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getdataqualityrulerecommendat….'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetDataQualityRuleRecommendat… API'
  phrasing_intents:
  - id: GetDataQualityRuleRecommendationRun
    intent: Get a data quality rule recommendation run
    question: How do I see the rules a data quality rule recommendation run generated?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getdataqualityrulerecommendat-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetDataQualityRuleset API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getdataqualityruleset api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetDataQualityRuleset API'
  phrasing_intents:
  - id: GetDataQualityRuleset
    intent: Get a data quality ruleset
    question: How do I fetch an existing data quality ruleset by name?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getdataqualityruleset-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetDataQualityRulesetEvaluati… API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getdataqualityrulesetevaluati….'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetDataQualityRulesetEvaluati… API'
  phrasing_intents:
  - id: GetDataQualityRulesetEvaluationRun
    intent: Get a data quality ruleset evaluation run
    question: How do I check the results of a data quality ruleset evaluation run?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getdataqualityrulesetevaluati-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetDevEndpoint API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getdevendpoint api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetDevEndpoint API'
  phrasing_intents:
  - id: GetDevEndpoint
    intent: Get a development endpoint
    question: What IP address does a Glue development endpoint have?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getdevendpoint-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetDevEndpoints API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getdevendpoints api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetDevEndpoints API'
  phrasing_intents:
  - id: GetDevEndpoints
    intent: List development endpoints
    question: Which development endpoints are registered in my AWS account?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getdevendpoints-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetJob API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getjob api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetJob API'
  phrasing_intents:
  - id: GetJob
    intent: Get a Glue job definition
    question: How do I look up the definition of an existing Glue job?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getjob-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetJobBookmark API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getjobbookmark api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetJobBookmark API'
  phrasing_intents:
  - id: GetJobBookmark
    intent: Get a job bookmark
    question: What did a particular job run process up to, according to its bookmark?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getjobbookmark-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetJobRun API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getjobrun api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetJobRun API'
  phrasing_intents:
  - id: GetJobRun
    intent: Get a job run's metadata
    question: How do I see the details of a specific Glue job run?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getjobrun-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetJobRuns API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getjobruns api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetJobRuns API'
  phrasing_intents:
  - id: GetJobRuns
    intent: List runs of a Glue job
    question: How do I see every run of a Glue job?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getjobruns-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetJobs API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getjobs api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetJobs API'
  phrasing_intents:
  - id: GetJobs
    intent: List all Glue job definitions
    question: Which ETL jobs are defined in my AWS Glue Data Catalog?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getjobs-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetMapping API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getmapping api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetMapping API'
  phrasing_intents:
  - id: GetMapping
    intent: Create a schema mapping
    question: How do I map a source table to target tables in Glue?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getmapping-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetMLTaskRun API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getmltaskrun api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetMLTaskRun API'
  phrasing_intents:
  - id: GetMLTaskRun
    intent: Get a machine learning task run
    question: How do I check the stats of a machine learning task run?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getmltaskrun-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetMLTaskRuns API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getmltaskruns api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetMLTaskRuns API'
  phrasing_intents:
  - id: GetMLTaskRuns
    intent: List runs of a machine learning transform
    question: How do I see the history of runs for a machine learning transform?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getmltaskruns-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetMLTransform API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getmltransform api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetMLTransform API'
  phrasing_intents:
  - id: GetMLTransform
    intent: Get a machine learning transform
    question: How do I retrieve the metadata of a machine learning transform?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getmltransform-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetMLTransforms API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getmltransforms api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetMLTransforms API'
  phrasing_intents:
  - id: GetMLTransforms
    intent: List machine learning transforms
    question: Which machine learning transforms have I created in Glue?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getmltransforms-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetPartition API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getpartition api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetPartition API'
  phrasing_intents:
  - id: GetPartition
    intent: Get a partition's details
    question: What are the details of a partition in a Glue table?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getpartition-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetPartitionIndexes API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getpartitionindexes api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetPartitionIndexes API'
  phrasing_intents:
  - id: GetPartitionIndexes
    intent: List partition indexes on a table
    question: Which partition indexes exist on a Glue table?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getpartitionindexes-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetPartitions API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getpartitions api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetPartitions API'
  phrasing_intents:
  - id: GetPartitions
    intent: Get partition values for a table
    question: How do I read the partition values of a table in AWS Glue?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getpartitions-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetPlan API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getplan api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetPlan API'
  phrasing_intents:
  - id: GetPlan
    intent: Get code to perform a mapping
    question: How do I get the code that performs a Glue mapping?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getplan-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetRegistry API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getregistry api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetRegistry API'
  phrasing_intents:
  - id: GetRegistry
    intent: Describe a registry
    question: How do I see the details of a registry?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getregistry-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetResourcePolicies API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getresourcepolicies api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetResourcePolicies API'
  phrasing_intents:
  - id: GetResourcePolicies
    intent: Get resource policies set by Resource Access Manager
    question: Which resources across my organization have resource policies set through Resource Access Manager?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getresourcepolicies-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetResourcePolicy API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getresourcepolicy api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetResourcePolicy API'
  phrasing_intents:
  - id: GetResourcePolicy
    intent: Get a resource policy
    question: How do I read the resource policy on a Glue resource?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getresourcepolicy-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetSchema API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getschema api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetSchema API'
  phrasing_intents:
  - id: GetSchema
    intent: Describe a schema in detail
    question: How do I see the full definition of a schema I registered in Glue Data Catalog?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getschema-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetSchemaByDefinition API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getschemabydefinition api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetSchemaByDefinition API'
  phrasing_intents:
  - id: GetSchemaByDefinition
    intent: Look up a schema by its definition
    question: How do I find a schema by its definition without knowing its name?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getschemabydefinition-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetSchemaVersion API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getschemaversion api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetSchemaVersion API'
  phrasing_intents:
  - id: GetSchemaVersion
    intent: Get a schema version by ID
    question: How do I fetch a specific schema version by its ID?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getschemaversion-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetSchemaVersionsDiff API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getschemaversionsdiff api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetSchemaVersionsDiff API'
  phrasing_intents:
  - id: GetSchemaVersionsDiff
    intent: Compare two schema versions
    question: How do I see the differences between two stored schema versions?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getschemaversionsdiff-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetSecurityConfiguration API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getsecurityconfiguration api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetSecurityConfiguration API'
  phrasing_intents:
  - id: GetSecurityConfiguration
    intent: Get a Glue security configuration
    question: How do I retrieve the settings of a Glue security configuration?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getsecurityconfiguration-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetSecurityConfigurations API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getsecurityconfigurations api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetSecurityConfigurations API'
  phrasing_intents:
  - id: GetSecurityConfigurations
    intent: List Glue security configurations
    question: What security configurations are set up in my AWS Glue Data Catalog?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getsecurityconfigurations-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetSession API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getsession api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetSession API'
  phrasing_intents:
  - id: GetSession
    intent: Get a Glue session
    question: How do I fetch the details of a Glue session by its ID?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getsession-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetStatement API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getstatement api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetStatement API'
  phrasing_intents:
  - id: GetStatement
    intent: Get a Glue interactive session statement
    question: How do I fetch the output of a statement I ran in a Glue interactive session?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getstatement-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetTable API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.gettable api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetTable API'
  phrasing_intents:
  - id: GetTable
    intent: Get a table definition from the Data Catalog
    question: How do I look up the definition of a table in the Data Catalog?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-gettable-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetTables API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.gettables api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetTables API'
  phrasing_intents:
  - id: GetTables
    intent: List tables in a database
    question: Which tables are defined in a Glue database?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-gettables-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetTableVersion API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.gettableversion api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetTableVersion API'
  phrasing_intents:
  - id: GetTableVersion
    intent: Get a version of a table
    question: How do I fetch an older version of a table definition?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-gettableversion-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetTableVersions API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.gettableversions api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetTableVersions API'
  phrasing_intents:
  - id: GetTableVersions
    intent: List versions of a table
    question: Which versions of a table are available to read?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-gettableversions-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetTags API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.gettags api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetTags API'
  phrasing_intents:
  - id: GetTags
    intent: Get tags on a Glue resource
    question: Which tags are attached to a Glue database or table?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-gettags-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetTrigger API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.gettrigger api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetTrigger API'
  phrasing_intents:
  - id: GetTrigger
    intent: Get a Glue trigger definition
    question: How do I see the definition of a Glue trigger?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-gettrigger-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetTriggers API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.gettriggers api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetTriggers API'
  phrasing_intents:
  - id: GetTriggers
    intent: List triggers for a job
    question: Which triggers are set up to start a particular Glue job?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-gettriggers-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetUnfilteredPartitionMetadat… API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getunfilteredpartitionmetadat….'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetUnfilteredPartitionMetadat… API'
  phrasing_intents:
  - id: GetUnfilteredPartitionMetadata
    intent: Get unfiltered partition metadata
    question: How do I get the full metadata for a partition without filtering?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getunfilteredpartitionmetadat-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetUnfilteredPartitionsMetada… API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getunfilteredpartitionsmetada….'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetUnfilteredPartitionsMetada… API'
  phrasing_intents:
  - id: GetUnfilteredPartitionsMetadata
    intent: Get unfiltered partition metadata
    question: How do I get partition metadata without filtering it first?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getunfilteredpartitionsmetada-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetUnfilteredTableMetadata… API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getunfilteredtablemetadata….'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetUnfilteredTableMetadata… API'
  phrasing_intents:
  - id: GetUnfilteredTableMetadata
    intent: Get unfiltered table metadata for a third-party engine
    question: Can a third-party analytical engine fetch a table's metadata without filtering?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getunfilteredtablemetadata-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetUserDefinedFunction API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getuserdefinedfunction api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetUserDefinedFunction API'
  phrasing_intents:
  - id: GetUserDefinedFunction
    intent: Get a user-defined function definition
    question: How do I look up the definition of a UDF in the Data Catalog?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getuserdefinedfunction-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetUserDefinedFunctions API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getuserdefinedfunctions api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetUserDefinedFunctions API'
  phrasing_intents:
  - id: GetUserDefinedFunctions
    intent: Get user-defined functions by pattern
    question: How do I look up UDFs in the Data Catalog that match a name pattern?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getuserdefinedfunctions-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetWorkflow API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getworkflow api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetWorkflow API'
  phrasing_intents:
  - id: GetWorkflow
    intent: Get a workflow's metadata
    question: How do I look up the metadata for a Glue workflow by name?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getworkflow-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetWorkflowRun API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getworkflowrun api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetWorkflowRun API'
  phrasing_intents:
  - id: GetWorkflowRun
    intent: Get a workflow run's metadata
    question: How do I see the metadata for a specific workflow run?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getworkflowrun-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetWorkflowRunProperties API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getworkflowrunproperties api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetWorkflowRunProperties API'
  phrasing_intents:
  - id: GetWorkflowRunProperties
    intent: Get workflow run properties
    question: What properties were set during a workflow run?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getworkflowrunproperties-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.GetWorkflowRuns API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.getworkflowruns api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.GetWorkflowRuns API'
  phrasing_intents:
  - id: GetWorkflowRuns
    intent: List runs of a workflow
    question: How do I see the history of runs for a Glue workflow?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-getworkflowruns-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.ImportCatalogToGlue API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.importcatalogtoglue api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.ImportCatalogToGlue API'
  phrasing_intents:
  - id: ImportCatalogToGlue
    intent: Import an Athena data catalog into Glue
    question: How do I bring an existing Athena data catalog into AWS Glue?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-importcatalogtoglue-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.ListBlueprints API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.listblueprints api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.ListBlueprints API'
  phrasing_intents:
  - id: ListBlueprints
    intent: List Glue blueprints
    question: Which ETL blueprints are available in my AWS account?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-listblueprints-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.ListCrawlers API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.listcrawlers api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.ListCrawlers API'
  phrasing_intents:
  - id: ListCrawlers
    intent: List Glue crawlers
    question: Which crawlers are registered in my AWS Glue account?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-listcrawlers-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.ListCrawls API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.listcrawls api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.ListCrawls API'
  phrasing_intents:
  - id: ListCrawls
    intent: List a crawler's runs
    question: Which runs has a crawler completed?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-listcrawls-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.ListCustomEntityTypes API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.listcustomentitytypes api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.ListCustomEntityTypes API'
  phrasing_intents:
  - id: ListCustomEntityTypes
    intent: List custom entity types
    question: Which custom entity types have I created?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-listcustomentitytypes-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.ListDataQualityResults API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.listdataqualityresults api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.ListDataQualityResults API'
  phrasing_intents:
  - id: ListDataQualityResults
    intent: List data quality execution results
    question: What data quality results have run across my account?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-listdataqualityresults-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.ListDataQualityRuleRecommenda… API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.listdataqualityrulerecommenda….'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.ListDataQualityRuleRecommenda… API'
  phrasing_intents:
  - id: ListDataQualityRuleRecommendationRuns
    intent: List data quality rule recommendation runs
    question: Which data quality rule recommendation runs have been run?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-listdataqualityrulerecommenda-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.ListDataQualityRulesetEvaluat… API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.listdataqualityrulesetevaluat….'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.ListDataQualityRulesetEvaluat… API'
  phrasing_intents:
  - id: ListDataQualityRulesetEvaluationRuns
    intent: List data quality ruleset evaluation runs
    question: Which runs have evaluated a data quality ruleset against my data source?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-listdataqualityrulesetevaluat-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.ListDataQualityRulesets API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.listdataqualityrulesets api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.ListDataQualityRulesets API'
  phrasing_intents:
  - id: ListDataQualityRulesets
    intent: List data quality rulesets
    question: Which data quality rulesets exist for my Glue tables?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-listdataqualityrulesets-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.ListDevEndpoints API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.listdevendpoints api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.ListDevEndpoints API'
  phrasing_intents:
  - id: ListDevEndpoints
    intent: List development endpoints
    question: Which development endpoints exist in my AWS account?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-listdevendpoints-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.ListJobs API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.listjobs api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.ListJobs API'
  phrasing_intents:
  - id: ListJobs
    intent: List Glue jobs
    question: Which ETL jobs are defined in my AWS Glue account?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-listjobs-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.ListMLTransforms API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.listmltransforms api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.ListMLTransforms API'
  phrasing_intents:
  - id: ListMLTransforms
    intent: List machine learning transforms
    question: Which ML transforms exist in my AWS account?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-listmltransforms-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.ListRegistries API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.listregistries api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.ListRegistries API'
  phrasing_intents:
  - id: ListRegistries
    intent: List data lake registries
    question: Which data lake registries have I created?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-listregistries-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.ListSchemas API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.listschemas api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.ListSchemas API'
  phrasing_intents:
  - id: ListSchemas
    intent: List registry schemas
    question: Which schemas are registered in my Glue Data Catalog?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-listschemas-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.ListSchemaVersions API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.listschemaversions api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.ListSchemaVersions API'
  phrasing_intents:
  - id: ListSchemaVersions
    intent: List versions of a schema
    question: What versions exist for a schema I registered in Glue Data Catalog?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-listschemaversions-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.ListSessions API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.listsessions api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.ListSessions API'
  phrasing_intents:
  - id: ListSessions
    intent: List Glue interactive sessions
    question: Which interactive sessions are running in my Glue Studio project?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-listsessions-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.ListStatements API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.liststatements api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.ListStatements API'
  phrasing_intents:
  - id: ListStatements
    intent: List statements in a session
    question: How do I see the statements that ran in a Glue interactive session?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-liststatements-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.ListTriggers API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.listtriggers api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.ListTriggers API'
  phrasing_intents:
  - id: ListTriggers
    intent: List Glue triggers
    question: Which Glue triggers exist in my account?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-listtriggers-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.ListWorkflows API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.listworkflows api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.ListWorkflows API'
  phrasing_intents:
  - id: ListWorkflows
    intent: List workflow names in the account
    question: Which workflows have I created in AWS Glue?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-listworkflows-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.PutDataCatalogEncryptionSetti… API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.putdatacatalogencryptionsetti….'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.PutDataCatalogEncryptionSetti… API'
  phrasing_intents:
  - id: PutDataCatalogEncryptionSettings
    intent: Set encryption for a data catalog
    question: How do I turn on encryption for my data catalog?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-putdatacatalogencryptionsetti-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.PutResourcePolicy API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.putresourcepolicy api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.PutResourcePolicy API'
  phrasing_intents:
  - id: PutResourcePolicy
    intent: Set a Data Catalog resource policy
    question: How do I control who can access my Data Catalog resources with a resource policy?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-putresourcepolicy-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.PutSchemaVersionMetadata API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.putschemaversionmetadata api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.PutSchemaVersionMetadata API'
  phrasing_intents:
  - id: PutSchemaVersionMetadata
    intent: Set metadata on a schema version
    question: How do I attach metadata to a specific schema version?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-putschemaversionmetadata-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.PutWorkflowRunProperties API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.putworkflowrunproperties api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.PutWorkflowRunProperties API'
  phrasing_intents:
  - id: PutWorkflowRunProperties
    intent: Set properties on a workflow run
    question: How do I attach custom properties to a specific workflow run?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-putworkflowrunproperties-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.QuerySchemaVersionMetadata… API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.queryschemaversionmetadata….'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.QuerySchemaVersionMetadata… API'
  phrasing_intents:
  - id: QuerySchemaVersionMetadata
    intent: Query schema version metadata
    question: Can I look up the metadata stored on a schema version?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-queryschemaversionmetadata-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.RegisterSchemaVersion API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.registerschemaversion api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.RegisterSchemaVersion API'
  phrasing_intents:
  - id: RegisterSchemaVersion
    intent: Register a new version of a schema
    question: How do I add a new version to an existing schema in the Glue Schema Registry?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-registerschemaversion-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.RemoveSchemaVersionMetadata… API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.removeschemaversionmetadata….'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.RemoveSchemaVersionMetadata… API'
  phrasing_intents:
  - id: RemoveSchemaVersionMetadata
    intent: Remove a key from a schema version's metadata
    question: How do I delete a metadata key from a schema version?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-removeschemaversionmetadata-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.ResetJobBookmark API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.resetjobbookmark api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.ResetJobBookmark API'
  phrasing_intents:
  - id: ResetJobBookmark
    intent: Reset a job's bookmark
    question: How do I clear a job's bookmark so it reprocesses data from the beginning?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-resetjobbookmark-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.ResumeWorkflowRun API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.resumeworkflowrun api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.ResumeWorkflowRun API'
  phrasing_intents:
  - id: ResumeWorkflowRun
    intent: Resume a partially failed workflow run
    question: How do I restart only the failed nodes of a Glue workflow run?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-resumeworkflowrun-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.RunStatement API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.runstatement api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.RunStatement API'
  phrasing_intents:
  - id: RunStatement
    intent: Run a statement in a Glue interactive session
    question: How do I run a SQL statement in an AWS Glue interactive session?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-runstatement-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.SearchTables API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.searchtables api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.SearchTables API'
  phrasing_intents:
  - id: SearchTables
    intent: Search tables in the data catalog
    question: How do I find tables in the data catalog by name or metadata?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-searchtables-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.StartBlueprintRun API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.startblueprintrun api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.StartBlueprintRun API'
  phrasing_intents:
  - id: StartBlueprintRun
    intent: Start a run of a blueprint
    question: How do I kick off a new run of a Glue blueprint?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-startblueprintrun-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.StartCrawler API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.startcrawler api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.StartCrawler API'
  phrasing_intents:
  - id: StartCrawler
    intent: Start a crawler immediately
    question: How do I kick off a crawler right now instead of waiting for its schedule?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-startcrawler-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.StartCrawlerSchedule API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.startcrawlerschedule api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.StartCrawlerSchedule API'
  phrasing_intents:
  - id: StartCrawlerSchedule
    intent: Schedule a crawler to run
    question: How do I start a crawler's schedule so it runs on its schedule?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-startcrawlerschedule-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.StartDataQualityRuleRecommend… API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.startdataqualityrulerecommend….'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.StartDataQualityRuleRecommend… API'
  phrasing_intents:
  - id: StartDataQualityRuleRecommendationRun
    intent: Recommend data quality rules from a dataset
    question: How do I get Glue Data Quality to suggest rules for a dataset I don't have rules for?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-startdataqualityrulerecommend-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.StartDataQualityRulesetEvalua… API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.startdataqualityrulesetevalua….'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.StartDataQualityRulesetEvalua… API'
  phrasing_intents:
  - id: StartDataQualityRulesetEvaluationRun
    intent: Evaluate a data quality ruleset against a table
    question: How do I test my data quality rules against a Glue table?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-startdataqualityrulesetevalua-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.StartExportLabelsTaskRun API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.startexportlabelstaskrun api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.StartExportLabelsTaskRun API'
  phrasing_intents:
  - id: StartExportLabelsTaskRun
    intent: Export all labels for a transform
    question: How do I export every label a machine learning transform has been given?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-startexportlabelstaskrun-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.StartImportLabelsTaskRun API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.startimportlabelstaskrun api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.StartImportLabelsTaskRun API'
  phrasing_intents:
  - id: StartImportLabelsTaskRun
    intent: Import labels for a machine learning transform
    question: How do I add truth examples to a machine learning transform?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-startimportlabelstaskrun-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.StartJobRun API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.startjobrun api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.StartJobRun API'
  phrasing_intents:
  - id: StartJobRun
    intent: Start a Glue job run
    question: How do I kick off a Glue ETL job from my application?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-startjobrun-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.StartMLEvaluationTaskRun API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.startmlevaluationtaskrun api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.StartMLEvaluationTaskRun API'
  phrasing_intents:
  - id: StartMLEvaluationTaskRun
    intent: Estimate a machine learning transform's quality
    question: How do I test how good my machine learning transform is?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-startmlevaluationtaskrun-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.StartMLLabelingSetGenerationT… API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.startmllabelingsetgenerationt….'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.StartMLLabelingSetGenerationT… API'
  phrasing_intents:
  - id: StartMLLabelingSetGenerationTaskRun
    intent: Generate a labeling set for a machine learning transform
    question: How do I generate questions for human labeling of a FindMatches transform?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-startmllabelingsetgenerationt-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.StartTrigger API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.starttrigger api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.StartTrigger API'
  phrasing_intents:
  - id: StartTrigger
    intent: Start a trigger
    question: How do I kick off a scheduled or event-based trigger?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-starttrigger-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.StartWorkflowRun API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.startworkflowrun api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.StartWorkflowRun API'
  phrasing_intents:
  - id: StartWorkflowRun
    intent: Start a workflow run
    question: How do I kick off a new run of a Glue workflow?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-startworkflowrun-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.StopCrawler API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.stopcrawler api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.StopCrawler API'
  phrasing_intents:
  - id: StopCrawler
    intent: Stop a running crawler
    question: How do I stop a crawler that is currently running?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-stopcrawler-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.StopCrawlerSchedule API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.stopcrawlerschedule api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.StopCrawlerSchedule API'
  phrasing_intents:
  - id: StopCrawlerSchedule
    intent: Stop a crawler's schedule
    question: How do I stop a crawler from running on its schedule?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-stopcrawlerschedule-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.StopSession API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.stopsession api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.StopSession API'
  phrasing_intents:
  - id: StopSession
    intent: Stop a Glue interactive session
    question: How do I stop an interactive session I started in AWS Glue?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-stopsession-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.StopTrigger API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.stoptrigger api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.StopTrigger API'
  phrasing_intents:
  - id: StopTrigger
    intent: Stop a trigger
    question: How do I stop a trigger that is running?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-stoptrigger-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.StopWorkflowRun API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.stopworkflowrun api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.StopWorkflowRun API'
  phrasing_intents:
  - id: StopWorkflowRun
    intent: Stop a running workflow run
    question: How do I stop a workflow run that is taking too long?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-stopworkflowrun-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.TagResource API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.tagresource api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.TagResource API'
  phrasing_intents:
  - id: TagResource
    intent: Add tags to a Glue resource
    question: How do I tag a Glue crawler or database with a key-value label?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-tagresource-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.UntagResource API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.untagresource api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.UntagResource API'
  phrasing_intents:
  - id: UntagResource
    intent: Remove tags from a resource
    question: How do I remove tags from a Glue database or table?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-untagresource-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.UpdateBlueprint API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.updateblueprint api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.UpdateBlueprint API'
  phrasing_intents:
  - id: UpdateBlueprint
    intent: Update a registered blueprint
    question: How do I change the description of a blueprint I registered?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-updateblueprint-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.UpdateClassifier API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.updateclassifier api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.UpdateClassifier API'
  phrasing_intents:
  - id: UpdateClassifier
    intent: Update a classifier
    question: How do I change the pattern a classifier uses to parse data?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-updateclassifier-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.UpdateColumnStatisticsForPart… API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.updatecolumnstatisticsforpart….'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.UpdateColumnStatisticsForPart… API'
  phrasing_intents:
  - id: UpdateColumnStatisticsForPartition
    intent: Update column statistics for a partition
    question: How do I refresh the statistics for a partitioned table column?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-updatecolumnstatisticsforpart-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.UpdateColumnStatisticsForTabl… API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.updatecolumnstatisticsfortabl….'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.UpdateColumnStatisticsForTabl… API'
  phrasing_intents:
  - id: UpdateColumnStatisticsForTable
    intent: Update column statistics for a table
    question: How do I refresh column statistics for a table in Glue?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-updatecolumnstatisticsfortabl-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.UpdateConnection API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.updateconnection api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.UpdateConnection API'
  phrasing_intents:
  - id: UpdateConnection
    intent: Update a Data Catalog connection
    question: How do I change the settings of a connection in the Data Catalog?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-updateconnection-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.UpdateCrawler API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.updatecrawler api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.UpdateCrawler API'
  phrasing_intents:
  - id: UpdateCrawler
    intent: Update a crawler
    question: How do I change the schedule or targets of an existing crawler?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-updatecrawler-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.UpdateCrawlerSchedule API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.updatecrawlerschedule api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.UpdateCrawlerSchedule API'
  phrasing_intents:
  - id: UpdateCrawlerSchedule
    intent: Update a crawler's schedule
    question: How do I change when a crawler runs by updating its schedule?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-updatecrawlerschedule-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.UpdateDatabase API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.updatedatabase api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.UpdateDatabase API'
  phrasing_intents:
  - id: UpdateDatabase
    intent: Update a database definition in the Data Catalog
    question: How do I change the definition of a database in the Data Catalog?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-updatedatabase-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.UpdateDataQualityRuleset API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.updatedataqualityruleset api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.UpdateDataQualityRuleset API'
  phrasing_intents:
  - id: UpdateDataQualityRuleset
    intent: Update a data quality ruleset
    question: How do I change the rules in a data quality ruleset?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-updatedataqualityruleset-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.UpdateDevEndpoint API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.updatedevendpoint api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.UpdateDevEndpoint API'
  phrasing_intents:
  - id: UpdateDevEndpoint
    intent: Update a development endpoint
    question: How do I rotate the public keys on a Glue development endpoint?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-updatedevendpoint-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.UpdateJob API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.updatejob api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.UpdateJob API'
  phrasing_intents:
  - id: UpdateJob
    intent: Update an existing job definition
    question: How do I change the settings of a job that already exists?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-updatejob-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.UpdateJobFromSourceControl… API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.updatejobfromsourcecontrol….'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.UpdateJobFromSourceControl… API'
  phrasing_intents:
  - id: UpdateJobFromSourceControl
    intent: Synchronize a job from source control
    question: How do I pull the latest version of a Glue job from my GitHub repo?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-updatejobfromsourcecontrol-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.UpdateMLTransform API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.updatemltransform api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.UpdateMLTransform API'
  phrasing_intents:
  - id: UpdateMLTransform
    intent: Update a machine learning transform
    question: How do I retune the algorithm parameters of an existing machine learning transform?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-updatemltransform-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.UpdatePartition API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.updatepartition api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.UpdatePartition API'
  phrasing_intents:
  - id: UpdatePartition
    intent: Update a partition
    question: How do I change the storage location of an existing partition?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-updatepartition-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.UpdateRegistry API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.updateregistry api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.UpdateRegistry API'
  phrasing_intents:
  - id: UpdateRegistry
    intent: Update a schema registry
    question: How do I change the description of a registry I already created?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-updateregistry-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.UpdateSchema API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.updateschema api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.UpdateSchema API'
  phrasing_intents:
  - id: UpdateSchema
    intent: Update a schema set's description or compatibility
    question: How do I change the description of a schema set?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-updateschema-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.UpdateSourceControlFromJob… API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.updatesourcecontrolfromjob….'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.UpdateSourceControlFromJob… API'
  phrasing_intents:
  - id: UpdateSourceControlFromJob
    intent: Synchronize a job to its source control repo
    question: How do I push a Glue job's artifacts to its configured source control repository?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-updatesourcecontrolfromjob-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.UpdateTable API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.updatetable api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.UpdateTable API'
  phrasing_intents:
  - id: UpdateTable
    intent: Update a table in the Data Catalog
    question: How do I change the definition of a table in the Data Catalog?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-updatetable-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.UpdateTrigger API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.updatetrigger api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.UpdateTrigger API'
  phrasing_intents:
  - id: UpdateTrigger
    intent: Update a trigger definition
    question: How do I change the definition of an existing trigger?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-updatetrigger-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.UpdateUserDefinedFunction API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.updateuserdefinedfunction api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.UpdateUserDefinedFunction API'
  phrasing_intents:
  - id: UpdateUserDefinedFunction
    intent: Update a user-defined function
    question: How do I change the definition of a user-defined function in the Data Catalog?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-updateuserdefinedfunction-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS Glue #X Amz Target=AWSGlue.UpdateWorkflow API API from AWS Glue — 1 operation(s) for aws glue #x amz target=awsglue.updateworkflow api.'
  name: 'AWS Glue AWS Glue #X Amz Target=AWSGlue.UpdateWorkflow API'
  phrasing_intents:
  - id: UpdateWorkflow
    intent: Update a workflow
    question: How do I change the description or default run properties of a workflow?
  phrasing_ops: 1
  slug: aws-glue-aws-glue-x-amz-target-awsglue-updateworkflow-api-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Glue Asset API from AWS Glue — 5 operation(s) for glue asset.
  name: AWS Glue Glue Asset API
  phrasing_intents:
  - id: DeleteAsset
    intent: Delete an asset from the data catalog
    question: How do I remove an asset from the Glue Data Catalog?
  - id: GetAsset
    intent: Get an asset's metadata and forms
    question: What metadata and forms are stored on a data catalog asset?
  - id: PutAsset
    intent: Create or update a data catalog asset
    question: How do I create a new asset in the Glue Data Catalog?
  - id: SearchAssets
    intent: Search data catalog assets
    question: How do I find data catalog assets by text?
  - id: UpdateAsset
    intent: Rename or redescribe a data catalog asset
    question: How do I rename an existing asset in the data catalog?
  phrasing_ops: 5
  slug: aws-glue-asset-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Glue Asset Type API from AWS Glue — 4 operation(s) for glue asset type.
  name: AWS Glue Glue Asset Type API
  phrasing_intents:
  - id: DeleteAssetType
    intent: Delete an asset type
    question: How do I remove an asset type from the Data Catalog?
  - id: GetAssetType
    intent: Get an asset type
    question: What forms does a given asset type include?
  - id: ListAssetTypes
    intent: List asset types in the Data Catalog
    question: Which asset types are defined in my Data Catalog?
  - id: PutAssetType
    intent: Create or update an asset type
    question: How do I define a new asset type with its forms?
  phrasing_ops: 4
  slug: aws-glue-asset-type-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Glue Catalog API from AWS Glue — 5 operation(s) for glue catalog.
  name: AWS Glue Glue Catalog API
  phrasing_intents:
  - id: CreateCatalog
    intent: Create a data catalog
    question: How do I create a new data catalog in Glue?
  - id: DeleteCatalog
    intent: Delete a data catalog
    question: How do I delete a data catalog I no longer need?
  - id: GetCatalog
    intent: Get a data catalog
    question: How do I look up one data catalog by its ID?
  - id: GetCatalogs
    intent: List data catalogs
    question: Which data catalogs exist in my account?
  - id: ImportCatalogToGlue
    intent: Import an Athena data catalog
    question: How do I import an existing Athena data catalog into Glue?
  - id: UpdateCatalog
    intent: Update a data catalog
    question: How do I rename or change the properties of an existing catalog?
  phrasing_ops: 6
  slug: aws-glue-catalog-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Glue Column Statistics Task Run API from AWS Glue — 5 operation(s) for glue column statistics task run.
  name: AWS Glue Glue Column Statistics Task Run API
  phrasing_intents:
  - id: GetColumnStatisticsTaskRun
    intent: Get one column statistics task run
    question: How do I see the metadata for a single column statistics task run?
  - id: GetColumnStatisticsTaskRuns
    intent: Get column stats task runs for a table
    question: How do I see all column statistics task runs for a table?
  - id: ListColumnStatisticsTaskRuns
    intent: List all column stats task runs in the account
    question: How do I list every column statistics task run across my account?
  - id: StartColumnStatisticsTaskRun
    intent: Start column statistics for a table
    question: How do I generate column statistics for a table?
  - id: StopColumnStatisticsTaskRun
    intent: Stop a column statistics task run
    question: How do I stop a column statistics task run that is still running?
  phrasing_ops: 5
  slug: aws-glue-column-statistics-task-run-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Glue Column Statistics Task Setting API from AWS Glue — 4 operation(s) for glue column statistics task setting.
  name: AWS Glue Glue Column Statistics Task Setting API
  phrasing_intents:
  - id: CreateColumnStatisticsTaskSettings
    intent: Create column statistics task settings
    question: How do I schedule column statistics for a table?
  - id: DeleteColumnStatisticsTaskSettings
    intent: Delete column statistics task settings
    question: How do I stop column statistics for a table?
  - id: GetColumnStatisticsTaskSettings
    intent: Get column statistics task settings
    question: What role and schedule are set for column statistics?
  - id: UpdateColumnStatisticsTaskSettings
    intent: Update column statistics task settings
    question: Can I change the schedule of an existing column statistics task?
  phrasing_ops: 4
  slug: aws-glue-column-statistics-task-setting-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Glue Connection Type API from AWS Glue — 4 operation(s) for glue connection type.
  name: AWS Glue Glue Connection Type API
  phrasing_intents:
  - id: DeleteConnectionType
    intent: Delete a custom connection type
    question: How do I remove a custom connection type I registered?
  - id: DescribeConnectionType
    intent: Describe a connection type's options
    question: What authentication and REST options does a connection type support?
  - id: ListConnectionTypes
    intent: List available connection types
    question: Which connection types can I use when creating a connection?
  - id: RegisterConnectionType
    intent: Register a custom connection type
    question: How do I register a custom REST-based connector?
  phrasing_ops: 4
  slug: aws-glue-connection-type-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Glue Form Type API from AWS Glue — 4 operation(s) for glue form type.
  name: AWS Glue Glue Form Type API
  phrasing_intents:
  - id: DeleteFormType
    intent: Delete a form type
    question: How do I delete a form type from the Data Catalog?
  - id: GetFormType
    intent: Get a form type
    question: How do I look up a form type by its identifier?
  - id: ListFormTypes
    intent: List form types
    question: Which form types are defined in the Data Catalog?
  - id: PutFormType
    intent: Create or update a form type
    question: How do I define a new form type for structured metadata on assets?
  phrasing_ops: 4
  slug: aws-glue-form-type-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Glue Glossary API from AWS Glue — 5 operation(s) for glue glossary.
  name: AWS Glue Glue Glossary API
  phrasing_intents:
  - id: CreateGlossary
    intent: Create a business glossary
    question: How do I create a business glossary to define data terms?
  - id: DeleteGlossary
    intent: Delete a business glossary
    question: How do I delete a business glossary?
  - id: GetGlossary
    intent: Get a business glossary
    question: What is the description of a business glossary?
  - id: ListGlossaries
    intent: List business glossaries
    question: Which business glossaries exist in my Data Catalog?
  - id: UpdateGlossary
    intent: Update a business glossary
    question: How do I rename or redescribe an existing glossary?
  phrasing_ops: 5
  slug: aws-glue-glossary-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Glue Glossary Term API from AWS Glue — 7 operation(s) for glue glossary term.
  name: AWS Glue Glue Glossary Term API
  phrasing_intents:
  - id: AssociateGlossaryTerms
    intent: Associate glossary terms with an asset
    question: How do I tag a table or column with a glossary term?
  - id: CreateGlossaryTerm
    intent: Create a glossary term
    question: How do I add a new business glossary term?
  - id: DeleteGlossaryTerm
    intent: Delete a glossary term
    question: How do I remove a term from my business glossary?
  - id: DisassociateGlossaryTerms
    intent: Remove glossary terms from an asset
    question: How do I untag an asset from a glossary term?
  - id: GetGlossaryTerm
    intent: Get a glossary term
    question: What does a particular glossary term mean?
  - id: ListGlossaryTerms
    intent: List glossary terms in a glossary
    question: Which terms are in my business glossary?
  - id: UpdateGlossaryTerm
    intent: Update a glossary term
    question: How do I change the description of an existing glossary term?
  phrasing_ops: 7
  slug: aws-glue-glossary-term-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Glue Glue Identity Center Configuration API from AWS Glue — 4 operation(s) for glue glue identity center configuration.
  name: AWS Glue Glue Glue Identity Center Configuration API
  phrasing_intents:
  - id: CreateGlueIdentityCenterConfiguration
    intent: Enable Identity Center for Glue
    question: How do I let Glue users sign in with IAM Identity Center?
  - id: DeleteGlueIdentityCenterConfiguration
    intent: Remove the Glue Identity Center integration
    question: How do I disconnect Glue from IAM Identity Center?
  - id: GetGlueIdentityCenterConfiguration
    intent: Show the Glue Identity Center configuration
    question: Which IAM Identity Center instance and application is Glue integrated with?
  - id: UpdateGlueIdentityCenterConfiguration
    intent: Update the Glue Identity Center configuration
    question: Can I change the scopes on an existing Glue Identity Center configuration?
  phrasing_ops: 4
  slug: aws-glue-glue-identity-center-configuration-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Glue Integration API from AWS Glue — 4 operation(s) for glue integration.
  name: AWS Glue Glue Integration API
  phrasing_intents:
  - id: CreateIntegration
    intent: Create a Zero-ETL integration
    question: How do I connect a source to a target with Zero-ETL?
  - id: DeleteIntegration
    intent: Delete a Zero-ETL integration
    question: How do I remove a Zero-ETL integration?
  - id: DescribeIntegrations
    intent: List Zero-ETL integrations
    question: Which Zero-ETL integrations exist in my account?
  - id: ModifyIntegration
    intent: Modify a Zero-ETL integration
    question: How do I change the data filter on an existing integration?
  phrasing_ops: 4
  slug: aws-glue-integration-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Glue Integration Resource Property API from AWS Glue — 5 operation(s) for glue integration resource property.
  name: AWS Glue Glue Integration Resource Property API
  phrasing_intents:
  - id: CreateIntegrationResourceProperty
    intent: Set source or target processing properties on a connection
    question: How do I set the role a connection uses to access a data source?
  - id: DeleteIntegrationResourceProperty
    intent: Remove source or target processing properties
    question: How do I clear the processing properties from a connection?
  - id: GetIntegrationResourceProperty
    intent: Get source or target processing properties
    question: What role does a connection currently use to access its source?
  - id: ListIntegrationResourceProperties
    intent: List source and target processing properties
    question: Which connections and databases have processing properties set?
  - id: UpdateIntegrationResourceProperty
    intent: Update source or target processing properties
    question: How do I change the role a connection uses to access its source?
  phrasing_ops: 5
  slug: aws-glue-integration-resource-property-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Glue Integration Table Property API from AWS Glue — 5 operation(s) for glue integration table property.
  name: AWS Glue Glue Integration Table Property API
  phrasing_intents:
  - id: CreateIntegrationTableProperties
    intent: Set replication properties for a source and target table
    question: How do I set filtering and partitioning properties for a table I'm replicating?
  - id: DeleteIntegrationTableProperties
    intent: Delete replication properties for a table
    question: How do I remove the override properties for a replicated table?
  - id: GetIntegrationTableProperties
    intent: Get replication properties for a table
    question: What filtering and partitioning properties are set for a replicated table?
  - id: ListIntegrationTableProperties
    intent: List replication properties across integrations
    question: Which tables have integration table properties set in my account?
  - id: UpdateIntegrationTableProperties
    intent: Update replication properties for a table
    question: How do I change the filtering or partitioning properties for a replicated table?
  phrasing_ops: 5
  slug: aws-glue-integration-table-property-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Glue Materialized View Refresh Task Run API from AWS Glue — 4 operation(s) for glue materialized view refresh task run.
  name: AWS Glue Glue Materialized View Refresh Task Run API
  phrasing_intents:
  - id: GetMaterializedViewRefreshTaskRun
    intent: Get a materialized view refresh task run
    question: How do I see the status of a materialized view refresh task run?
  - id: ListMaterializedViewRefreshTaskRuns
    intent: List materialized view refresh task runs
    question: Which materialized view refresh task runs have run in my account?
  - id: StartMaterializedViewRefreshTaskRun
    intent: Refresh a materialized view from a task
    question: How do I trigger a refresh of a materialized view from the Task Catalog?
  - id: StopMaterializedViewRefreshTaskRun
    intent: Stop a materialized view refresh task run
    question: How do I stop a materialized view refresh that is still running?
  phrasing_ops: 4
  slug: aws-glue-materialized-view-refresh-task-run-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Glue Table Optimizer API from AWS Glue — 5 operation(s) for glue table optimizer.
  name: AWS Glue Glue Table Optimizer API
  phrasing_intents:
  - id: BatchGetTableOptimizer
    intent: Look up several table optimizers at once
    question: Can I fetch the optimizer settings for several tables in one call?
  - id: CreateTableOptimizer
    intent: Create a table optimizer
    question: How do I turn on a table optimizer for a table?
  - id: DeleteTableOptimizer
    intent: Delete a table optimizer
    question: How do I stop a table optimizer from running on a table?
  - id: GetTableOptimizer
    intent: Get a table's optimizer configuration
    question: What configuration does a table optimizer have?
  - id: UpdateTableOptimizer
    intent: Update a table optimizer's configuration
    question: Can I change the settings of an existing table optimizer?
  phrasing_ops: 5
  slug: aws-glue-table-optimizer-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Glue Usage Profile API from AWS Glue — 5 operation(s) for glue usage profile.
  name: AWS Glue Glue Usage Profile API
  phrasing_intents:
  - id: CreateUsageProfile
    intent: Create a usage profile for Glue
    question: How do I create a usage profile for AWS Glue?
  - id: DeleteUsageProfile
    intent: Delete a usage profile
    question: How do I delete a Glue usage profile?
  - id: GetUsageProfile
    intent: Get a usage profile
    question: What configuration does a Glue usage profile have?
  - id: ListUsageProfiles
    intent: List Glue usage profiles
    question: Which usage profiles exist in my Glue account?
  - id: UpdateUsageProfile
    intent: Update a usage profile
    question: How do I change the configuration of an existing usage profile?
  phrasing_ops: 5
  slug: aws-glue-usage-profile-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Glue Data Quality Evaluation Config API from AWS Glue — 5 operation(s) for glue data quality evaluation config.
  name: AWS Glue Glue Data Quality Evaluation Config API
  phrasing_intents:
  - id: CreateDataQualityEvaluationConfig
    intent: Create a data quality evaluation config
    question: How do I schedule data quality checks for all tables in a database?
  - id: DeleteDataQualityEvaluationConfig
    intent: Delete a data quality evaluation config
    question: How do I stop data quality checks by deleting their config?
  - id: GetDataQualityEvaluationConfig
    intent: Get a data quality evaluation config
    question: What triggers and ruleset does a data quality config use?
  - id: ListDataQualityEvaluationConfigs
    intent: List data quality evaluation configs
    question: Which data quality evaluation configs exist in my account?
  - id: UpdateDataQualityEvaluationConfig
    intent: Update a data quality evaluation config
    question: How do I change the schedule of an existing data quality config?
  phrasing_ops: 5
  slug: aws-glue-data-quality-evaluation-config-api
- baseURL: https://glue.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Glue Job Upgrade Analysis API from AWS Glue — 3 operation(s) for glue job upgrade analysis.
  name: AWS Glue Glue Job Upgrade Analysis API
  phrasing_intents:
  - id: GetJobUpgradeAnalysis
    intent: Get a job upgrade analysis
    question: What is the status of my Glue job upgrade analysis?
  - id: StartJobUpgradeAnalysis
    intent: Resume a waiting upgrade analysis
    question: How do I resume an upgrade analysis that is waiting for consent?
  - id: StopJobUpgradeAnalysis
    intent: Stop an in-progress upgrade analysis
    question: How do I stop an upgrade analysis that is in progress?
  phrasing_ops: 3
  slug: aws-glue-job-upgrade-analysis-api
artifact_total: 415
collections:
- collection_type: open
  name: AWS Glue AWS Glue API API
  slug: open-aws-glue-aws-glue-api-api
- collection_type: open
  name: AWS Glue API
  slug: open-aws-glue
common:
- group: commercial
  href: https://artifacts.apis.io/aws-glue/finops/aws-glue-finops.yml
  title: ''
  type: FinOps
  url: finops/aws-glue-finops.yml
- group: operate
  href: https://artifacts.apis.io/aws-glue/rate-limits/aws-glue-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aws-glue-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/aws-glue/rules/aws-glue-rules.yml
  title: ''
  type: Spectral
  url: rules/aws-glue-rules.yml
- group: design
  href: https://artifacts.apis.io/aws-glue/json-ld/aws-glue-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-glue-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-glue/vocabulary/aws-glue-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aws-glue-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/aws-glue/data-model/aws-glue-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aws-glue-data-model.yml
- group: build
  href: https://artifacts.apis.io/aws-glue/cli/aws-glue-cli.yml
  title: ''
  type: CLI
  url: cli/aws-glue-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/aws-glue/errors/aws-glue-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aws-glue-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aws-glue/conformance/aws-glue-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aws-glue-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aws-glue/llms/aws-glue-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aws-glue-llms.txt
- group: agent
  href: https://artifacts.apis.io/aws-glue/mcp/aws-glue-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aws-glue-mcp.yml
- group: auth
  href: https://artifacts.apis.io/aws-glue/well-known/aws-glue-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aws-glue-security.txt
- group: auth
  href: https://artifacts.apis.io/aws-glue/well-known/aws-glue-builder-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aws-glue-builder-security.txt
- group: agent
  href: https://artifacts.apis.io/aws-glue/well-known/aws-glue-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aws-glue-well-known.yml
- group: other
  href: https://artifacts.apis.io/aws-glue/hosts/aws-glue-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aws-glue-hosts.yml
- group: other
  href: https://artifacts.apis.io/aws-glue/vendors/aws-glue-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aws-glue-vendors.yml
- group: build
  href: https://artifacts.apis.io/aws-glue/packages/aws-glue-packages.yml
  title: ''
  type: Packages
  url: packages/aws-glue-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.amazon.com/terms-and-agreements
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=builderId
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: start
  title: ''
  type: Sandbox
  url: https://console.aws.amazon.com/console/home/?nc2=h_si&src=header-signin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.amazon.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: commercial
  href: https://artifacts.apis.io/aws-glue/plans/aws-glue-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aws-glue-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/aws-glue/capabilities/aws-glue-capability-edges.yml
  title: AWS Glue Business Capability Map
  type: CapabilityMap
  url: capabilities/aws-glue-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/aws-glue/agentic-access/aws-glue-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aws-glue-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/aws-glue/security/aws-glue-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aws-glue-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/aws-glue/security/aws-glue-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aws-glue-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aws-glue/security/aws-glue-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aws-glue-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aws-glue/authentication/aws-glue-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aws-glue-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/glue/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/glue/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/glue/latest/webapi/WebAPI_Welcome.html
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/glue/pricing/
- group: auth
  title: ''
  type: Authentication
  url: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_sigv.html
- group: other
  title: ''
  type: Endpoints
  url: https://docs.aws.amazon.com/general/latest/gr/glue.html
- group: build
  title: ''
  type: CLI
  url: https://docs.aws.amazon.com/cli/latest/reference/glue/
- group: build
  title: ''
  type: SDKs
  url: https://aws.amazon.com/tools/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/big-data/feed/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/big-data/tag/aws-glue/
- group: other
  href: https://artifacts.apis.io/aws-glue/compliance/aws-glue-compliance.yml
  title: ''
  type: Attestations
  url: compliance/aws-glue-compliance.yml
created: '2026-05-11'
description: AWS Glue is a fully managed serverless extract, transform, and load (ETL) service that makes it easy to discover, prepare, and combine data for analytics, machine learning, and application development. It provides a central data catalog, crawlers for automated metadata discovery, visual and code-based job authoring, and data quality capabilities. The Glue API uses AWS Signature Version 4 (SigV4) authentication and is accessed via SDKs, the AWS CLI, or direct HTTPS calls to regional service endpoints.
finops:
- has_sources: true
  method: derived
  name: AWS Glue Finops
  primary_unit: dpu-hour
  service_category: ''
  slug: aws-glue-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aws-glue.png
json_schemas:
- name: BatchCreatePartitionRequest
  property_count: 4
  slug: aws-glue-batch-create-partition-request
- name: BatchCreatePartitionResponse
  property_count: 1
  slug: aws-glue-batch-create-partition-response
- name: BatchDeleteConnectionRequest
  property_count: 2
  slug: aws-glue-batch-delete-connection-request
- name: BatchDeleteConnectionResponse
  property_count: 2
  slug: aws-glue-batch-delete-connection-response
- name: BatchDeletePartitionRequest
  property_count: 4
  slug: aws-glue-batch-delete-partition-request
- name: BatchDeletePartitionResponse
  property_count: 1
  slug: aws-glue-batch-delete-partition-response
- name: BatchDeleteTableRequest
  property_count: 4
  slug: aws-glue-batch-delete-table-request
- name: BatchDeleteTableResponse
  property_count: 1
  slug: aws-glue-batch-delete-table-response
- name: BatchDeleteTableVersionRequest
  property_count: 4
  slug: aws-glue-batch-delete-table-version-request
- name: BatchDeleteTableVersionResponse
  property_count: 1
  slug: aws-glue-batch-delete-table-version-response
- name: BatchGetBlueprintsRequest
  property_count: 3
  slug: aws-glue-batch-get-blueprints-request
- name: BatchGetBlueprintsResponse
  property_count: 2
  slug: aws-glue-batch-get-blueprints-response
- name: BatchGetCrawlersRequest
  property_count: 1
  slug: aws-glue-batch-get-crawlers-request
- name: BatchGetCrawlersResponse
  property_count: 2
  slug: aws-glue-batch-get-crawlers-response
- name: BatchGetCustomEntityTypesRequest
  property_count: 1
  slug: aws-glue-batch-get-custom-entity-types-request
- name: BatchGetCustomEntityTypesResponse
  property_count: 2
  slug: aws-glue-batch-get-custom-entity-types-response
- name: BatchGetDataQualityResultRequest
  property_count: 1
  slug: aws-glue-batch-get-data-quality-result-request
- name: BatchGetDataQualityResultResponse
  property_count: 2
  slug: aws-glue-batch-get-data-quality-result-response
- name: BatchGetDevEndpointsRequest
  property_count: 1
  slug: aws-glue-batch-get-dev-endpoints-request
- name: BatchGetDevEndpointsResponse
  property_count: 2
  slug: aws-glue-batch-get-dev-endpoints-response
- name: BatchGetJobsRequest
  property_count: 1
  slug: aws-glue-batch-get-jobs-request
- name: BatchGetJobsResponse
  property_count: 2
  slug: aws-glue-batch-get-jobs-response
- name: BatchGetPartitionRequest
  property_count: 6
  slug: aws-glue-batch-get-partition-request
- name: BatchGetPartitionResponse
  property_count: 2
  slug: aws-glue-batch-get-partition-response
- name: BatchGetTriggersRequest
  property_count: 1
  slug: aws-glue-batch-get-triggers-request
- name: BatchGetTriggersResponse
  property_count: 2
  slug: aws-glue-batch-get-triggers-response
- name: BatchGetWorkflowsRequest
  property_count: 2
  slug: aws-glue-batch-get-workflows-request
- name: BatchGetWorkflowsResponse
  property_count: 2
  slug: aws-glue-batch-get-workflows-response
- name: BatchStopJobRunRequest
  property_count: 2
  slug: aws-glue-batch-stop-job-run-request
- name: BatchStopJobRunResponse
  property_count: 2
  slug: aws-glue-batch-stop-job-run-response
- name: BatchUpdatePartitionRequest
  property_count: 4
  slug: aws-glue-batch-update-partition-request
- name: BatchUpdatePartitionResponse
  property_count: 1
  slug: aws-glue-batch-update-partition-response
- name: CancelDataQualityRuleRecommendationRunRequest
  property_count: 1
  slug: aws-glue-cancel-data-quality-rule-recommendation-run-request
- name: CancelDataQualityRuleRecommendationRunResponse
  property_count: 0
  slug: aws-glue-cancel-data-quality-rule-recommendation-run-response
- name: CancelDataQualityRulesetEvaluationRunRequest
  property_count: 1
  slug: aws-glue-cancel-data-quality-ruleset-evaluation-run-request
- name: CancelDataQualityRulesetEvaluationRunResponse
  property_count: 0
  slug: aws-glue-cancel-data-quality-ruleset-evaluation-run-response
- name: CancelMLTaskRunRequest
  property_count: 2
  slug: aws-glue-cancel-mltask-run-request
- name: CancelMLTaskRunResponse
  property_count: 3
  slug: aws-glue-cancel-mltask-run-response
- name: CancelStatementRequest
  property_count: 3
  slug: aws-glue-cancel-statement-request
- name: CancelStatementResponse
  property_count: 0
  slug: aws-glue-cancel-statement-response
- name: CheckSchemaVersionValidityInput
  property_count: 2
  slug: aws-glue-check-schema-version-validity-input
- name: CheckSchemaVersionValidityResponse
  property_count: 2
  slug: aws-glue-check-schema-version-validity-response
- name: CreateBlueprintRequest
  property_count: 4
  slug: aws-glue-create-blueprint-request
- name: CreateBlueprintResponse
  property_count: 1
  slug: aws-glue-create-blueprint-response
- name: CreateClassifierRequest
  property_count: 4
  slug: aws-glue-create-classifier-request
- name: CreateClassifierResponse
  property_count: 0
  slug: aws-glue-create-classifier-response
- name: CreateConnectionRequest
  property_count: 3
  slug: aws-glue-create-connection-request
- name: CreateConnectionResponse
  property_count: 1
  slug: aws-glue-create-connection-response
- name: CreateCrawlerRequest
  property_count: 16
  slug: aws-glue-create-crawler-request
- name: CreateCrawlerResponse
  property_count: 0
  slug: aws-glue-create-crawler-response
- name: CreateCustomEntityTypeRequest
  property_count: 4
  slug: aws-glue-create-custom-entity-type-request
- name: CreateCustomEntityTypeResponse
  property_count: 1
  slug: aws-glue-create-custom-entity-type-response
- name: CreateDataQualityRulesetRequest
  property_count: 7
  slug: aws-glue-create-data-quality-ruleset-request
- name: CreateDataQualityRulesetResponse
  property_count: 1
  slug: aws-glue-create-data-quality-ruleset-response
- name: CreateDatabaseRequest
  property_count: 3
  slug: aws-glue-create-database-request
- name: CreateDatabaseResponse
  property_count: 0
  slug: aws-glue-create-database-response
- name: CreateDevEndpointRequest
  property_count: 15
  slug: aws-glue-create-dev-endpoint-request
- name: CreateDevEndpointResponse
  property_count: 19
  slug: aws-glue-create-dev-endpoint-response
- name: CreateJobRequest
  property_count: 25
  slug: aws-glue-create-job-request
- name: CreateJobResponse
  property_count: 1
  slug: aws-glue-create-job-response
- name: CreateMLTransformRequest
  property_count: 13
  slug: aws-glue-create-mltransform-request
- name: CreateMLTransformResponse
  property_count: 1
  slug: aws-glue-create-mltransform-response
- name: CreatePartitionIndexRequest
  property_count: 4
  slug: aws-glue-create-partition-index-request
- name: CreatePartitionIndexResponse
  property_count: 0
  slug: aws-glue-create-partition-index-response
- name: CreatePartitionRequest
  property_count: 4
  slug: aws-glue-create-partition-request
- name: CreatePartitionResponse
  property_count: 0
  slug: aws-glue-create-partition-response
- name: CreateRegistryInput
  property_count: 3
  slug: aws-glue-create-registry-input
- name: CreateRegistryResponse
  property_count: 4
  slug: aws-glue-create-registry-response
- name: CreateSchemaInput
  property_count: 7
  slug: aws-glue-create-schema-input
- name: CreateSchemaResponse
  property_count: 14
  slug: aws-glue-create-schema-response
- name: CreateScriptRequest
  property_count: 3
  slug: aws-glue-create-script-request
- name: CreateScriptResponse
  property_count: 2
  slug: aws-glue-create-script-response
- name: CreateSecurityConfigurationRequest
  property_count: 2
  slug: aws-glue-create-security-configuration-request
- name: CreateSecurityConfigurationResponse
  property_count: 2
  slug: aws-glue-create-security-configuration-response
- name: CreateSessionRequest
  property_count: 16
  slug: aws-glue-create-session-request
- name: CreateSessionResponse
  property_count: 1
  slug: aws-glue-create-session-response
- name: CreateTableRequest
  property_count: 7
  slug: aws-glue-create-table-request
- name: CreateTableResponse
  property_count: 0
  slug: aws-glue-create-table-response
- name: CreateTriggerRequest
  property_count: 10
  slug: aws-glue-create-trigger-request
- name: CreateTriggerResponse
  property_count: 1
  slug: aws-glue-create-trigger-response
- name: CreateUserDefinedFunctionRequest
  property_count: 3
  slug: aws-glue-create-user-defined-function-request
- name: CreateUserDefinedFunctionResponse
  property_count: 0
  slug: aws-glue-create-user-defined-function-response
- name: CreateWorkflowRequest
  property_count: 5
  slug: aws-glue-create-workflow-request
- name: CreateWorkflowResponse
  property_count: 1
  slug: aws-glue-create-workflow-response
- name: DeleteBlueprintRequest
  property_count: 1
  slug: aws-glue-delete-blueprint-request
- name: DeleteBlueprintResponse
  property_count: 1
  slug: aws-glue-delete-blueprint-response
- name: DeleteClassifierRequest
  property_count: 1
  slug: aws-glue-delete-classifier-request
- name: DeleteClassifierResponse
  property_count: 0
  slug: aws-glue-delete-classifier-response
- name: DeleteColumnStatisticsForPartitionRequest
  property_count: 5
  slug: aws-glue-delete-column-statistics-for-partition-request
- name: DeleteColumnStatisticsForPartitionResponse
  property_count: 0
  slug: aws-glue-delete-column-statistics-for-partition-response
- name: DeleteColumnStatisticsForTableRequest
  property_count: 4
  slug: aws-glue-delete-column-statistics-for-table-request
- name: DeleteColumnStatisticsForTableResponse
  property_count: 0
  slug: aws-glue-delete-column-statistics-for-table-response
- name: DeleteConnectionRequest
  property_count: 2
  slug: aws-glue-delete-connection-request
- name: DeleteConnectionResponse
  property_count: 0
  slug: aws-glue-delete-connection-response
- name: DeleteCrawlerRequest
  property_count: 1
  slug: aws-glue-delete-crawler-request
- name: DeleteCrawlerResponse
  property_count: 0
  slug: aws-glue-delete-crawler-response
- name: DeleteCustomEntityTypeRequest
  property_count: 1
  slug: aws-glue-delete-custom-entity-type-request
- name: DeleteCustomEntityTypeResponse
  property_count: 1
  slug: aws-glue-delete-custom-entity-type-response
- name: DeleteDataQualityRulesetRequest
  property_count: 1
  slug: aws-glue-delete-data-quality-ruleset-request
- name: DeleteDataQualityRulesetResponse
  property_count: 0
  slug: aws-glue-delete-data-quality-ruleset-response
- name: DeleteDatabaseRequest
  property_count: 2
  slug: aws-glue-delete-database-request
- name: DeleteDatabaseResponse
  property_count: 0
  slug: aws-glue-delete-database-response
- name: DeleteDevEndpointRequest
  property_count: 1
  slug: aws-glue-delete-dev-endpoint-request
- name: DeleteDevEndpointResponse
  property_count: 0
  slug: aws-glue-delete-dev-endpoint-response
- name: DeleteJobRequest
  property_count: 1
  slug: aws-glue-delete-job-request
- name: DeleteJobResponse
  property_count: 1
  slug: aws-glue-delete-job-response
- name: DeleteMLTransformRequest
  property_count: 1
  slug: aws-glue-delete-mltransform-request
- name: DeleteMLTransformResponse
  property_count: 1
  slug: aws-glue-delete-mltransform-response
- name: DeletePartitionIndexRequest
  property_count: 4
  slug: aws-glue-delete-partition-index-request
- name: DeletePartitionIndexResponse
  property_count: 0
  slug: aws-glue-delete-partition-index-response
- name: DeletePartitionRequest
  property_count: 4
  slug: aws-glue-delete-partition-request
- name: DeletePartitionResponse
  property_count: 0
  slug: aws-glue-delete-partition-response
- name: DeleteRegistryInput
  property_count: 1
  slug: aws-glue-delete-registry-input
- name: DeleteRegistryResponse
  property_count: 3
  slug: aws-glue-delete-registry-response
- name: DeleteResourcePolicyRequest
  property_count: 2
  slug: aws-glue-delete-resource-policy-request
- name: DeleteResourcePolicyResponse
  property_count: 0
  slug: aws-glue-delete-resource-policy-response
- name: DeleteSchemaInput
  property_count: 1
  slug: aws-glue-delete-schema-input
- name: DeleteSchemaResponse
  property_count: 3
  slug: aws-glue-delete-schema-response
- name: DeleteSchemaVersionsInput
  property_count: 2
  slug: aws-glue-delete-schema-versions-input
- name: DeleteSchemaVersionsResponse
  property_count: 1
  slug: aws-glue-delete-schema-versions-response
- name: DeleteSecurityConfigurationRequest
  property_count: 1
  slug: aws-glue-delete-security-configuration-request
- name: DeleteSecurityConfigurationResponse
  property_count: 0
  slug: aws-glue-delete-security-configuration-response
- name: DeleteSessionRequest
  property_count: 2
  slug: aws-glue-delete-session-request
- name: DeleteSessionResponse
  property_count: 1
  slug: aws-glue-delete-session-response
- name: DeleteTableRequest
  property_count: 4
  slug: aws-glue-delete-table-request
- name: DeleteTableResponse
  property_count: 0
  slug: aws-glue-delete-table-response
- name: DeleteTableVersionRequest
  property_count: 4
  slug: aws-glue-delete-table-version-request
- name: DeleteTableVersionResponse
  property_count: 0
  slug: aws-glue-delete-table-version-response
- name: DeleteTriggerRequest
  property_count: 1
  slug: aws-glue-delete-trigger-request
- name: DeleteTriggerResponse
  property_count: 1
  slug: aws-glue-delete-trigger-response
- name: DeleteUserDefinedFunctionRequest
  property_count: 3
  slug: aws-glue-delete-user-defined-function-request
- name: DeleteUserDefinedFunctionResponse
  property_count: 0
  slug: aws-glue-delete-user-defined-function-response
- name: DeleteWorkflowRequest
  property_count: 1
  slug: aws-glue-delete-workflow-request
- name: DeleteWorkflowResponse
  property_count: 1
  slug: aws-glue-delete-workflow-response
- name: GetBlueprintRequest
  property_count: 3
  slug: aws-glue-get-blueprint-request
- name: GetBlueprintResponse
  property_count: 1
  slug: aws-glue-get-blueprint-response
- name: GetBlueprintRunRequest
  property_count: 2
  slug: aws-glue-get-blueprint-run-request
- name: GetBlueprintRunResponse
  property_count: 1
  slug: aws-glue-get-blueprint-run-response
- name: GetBlueprintRunsRequest
  property_count: 3
  slug: aws-glue-get-blueprint-runs-request
- name: GetBlueprintRunsResponse
  property_count: 2
  slug: aws-glue-get-blueprint-runs-response
- name: GetCatalogImportStatusRequest
  property_count: 1
  slug: aws-glue-get-catalog-import-status-request
- name: GetCatalogImportStatusResponse
  property_count: 1
  slug: aws-glue-get-catalog-import-status-response
- name: GetClassifierRequest
  property_count: 1
  slug: aws-glue-get-classifier-request
- name: GetClassifierResponse
  property_count: 1
  slug: aws-glue-get-classifier-response
- name: GetClassifiersRequest
  property_count: 2
  slug: aws-glue-get-classifiers-request
- name: GetClassifiersResponse
  property_count: 2
  slug: aws-glue-get-classifiers-response
- name: GetColumnStatisticsForPartitionRequest
  property_count: 5
  slug: aws-glue-get-column-statistics-for-partition-request
- name: GetColumnStatisticsForPartitionResponse
  property_count: 2
  slug: aws-glue-get-column-statistics-for-partition-response
- name: GetColumnStatisticsForTableRequest
  property_count: 4
  slug: aws-glue-get-column-statistics-for-table-request
- name: GetColumnStatisticsForTableResponse
  property_count: 2
  slug: aws-glue-get-column-statistics-for-table-response
- name: GetConnectionRequest
  property_count: 4
  slug: aws-glue-get-connection-request
- name: GetConnectionResponse
  property_count: 1
  slug: aws-glue-get-connection-response
- name: GetConnectionsRequest
  property_count: 5
  slug: aws-glue-get-connections-request
- name: GetConnectionsResponse
  property_count: 2
  slug: aws-glue-get-connections-response
- name: GetCrawlerMetricsRequest
  property_count: 3
  slug: aws-glue-get-crawler-metrics-request
- name: GetCrawlerMetricsResponse
  property_count: 2
  slug: aws-glue-get-crawler-metrics-response
- name: GetCrawlerRequest
  property_count: 1
  slug: aws-glue-get-crawler-request
- name: GetCrawlerResponse
  property_count: 1
  slug: aws-glue-get-crawler-response
- name: GetCrawlersRequest
  property_count: 2
  slug: aws-glue-get-crawlers-request
- name: GetCrawlersResponse
  property_count: 2
  slug: aws-glue-get-crawlers-response
- name: GetCustomEntityTypeRequest
  property_count: 1
  slug: aws-glue-get-custom-entity-type-request
- name: GetCustomEntityTypeResponse
  property_count: 3
  slug: aws-glue-get-custom-entity-type-response
- name: GetDataCatalogEncryptionSettingsRequest
  property_count: 1
  slug: aws-glue-get-data-catalog-encryption-settings-request
- name: GetDataCatalogEncryptionSettingsResponse
  property_count: 1
  slug: aws-glue-get-data-catalog-encryption-settings-response
- name: GetDataCatalogExportConfigurationOutput
  property_count: 6
  slug: aws-glue-get-data-catalog-export-configuration-output
- name: GetDataQualityResultRequest
  property_count: 1
  slug: aws-glue-get-data-quality-result-request
- name: GetDataQualityResultResponse
  property_count: 17
  slug: aws-glue-get-data-quality-result-response
- name: GetDataQualityResultV2Response
  property_count: 18
  slug: aws-glue-get-data-quality-result-v2-response
- name: GetDataQualityRuleRecommendationRunRequest
  property_count: 1
  slug: aws-glue-get-data-quality-rule-recommendation-run-request
- name: GetDataQualityRuleRecommendationRunResponse
  property_count: 16
  slug: aws-glue-get-data-quality-rule-recommendation-run-response
- name: GetDatabaseRequest
  property_count: 2
  slug: aws-glue-get-database-request
- name: GetDatabaseResponse
  property_count: 1
  slug: aws-glue-get-database-response
- name: GetDatabasesRequest
  property_count: 5
  slug: aws-glue-get-databases-request
- name: GetDatabasesResponse
  property_count: 2
  slug: aws-glue-get-databases-response
- name: GetDataflowGraphRequest
  property_count: 1
  slug: aws-glue-get-dataflow-graph-request
- name: GetDataflowGraphResponse
  property_count: 2
  slug: aws-glue-get-dataflow-graph-response
- name: GetEntityRecordsRequest
  property_count: 10
  slug: aws-glue-get-entity-records-request
- name: ListEntitiesRequest
  property_count: 5
  slug: aws-glue-list-entities-request
- name: PublishDataQualityResultV2Request
  property_count: 17
  slug: aws-glue-publish-data-quality-result-v2-request
- name: PutAttachmentRequest
  property_count: 7
  slug: aws-glue-put-attachment-request
jsonld:
- class_count: 418
  name: Amazon Glue Context
  property_count: 330
  slug: amazon-glue-context
- class_count: 120
  name: Aws Glue Context
  property_count: 229
  slug: aws-glue-context
layout: provider
mcp_servers:
- description: MCP server; 19 tools listed.
  name: AWS Data Processing MCP Server (AWS Glue)
  slug: aws-data-processing-mcp-server-aws-glue
modified: '2026-09-16'
name: AWS Glue
nav: Providers
network: true
overview: 'AWS Glue is listed with 221 APIs on the [APIs.io](https://apis.io/) network, including AWS Glue API, AWS Glue #X Amz Target=AWSGlue.BatchCreatePartition API, AWS Glue #X Amz Target=AWSGlue.BatchDeleteConnection API, and 218 more. Tagged areas include Amazon Web Services, Data, Data Catalog, ETL, and Analytics.


  The AWS Glue catalog on APIs.io includes 2 JSON-LD contexts and 1 Spectral governance ruleset.


  AWS Glue''s developer surface includes CLI, signup flow, sandbox, getting-started guide, authentication, documentation, API reference, and 40 more developer resources.'
plans:
- name: AWS Glue Plans Pricing
  plan_count: 9
  slug: aws-glue-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 7
  name: AWS Glue Rate Limits
  slug: aws-glue-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: AWS Glue API Rules
  rule_count: 64
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 2
  slug: aws-glue-rules
score:
  band: exemplar
  composite: 75.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 71.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.41
  coverage:
    artifact_dirs: 37
    catalog_earned: 92.8
    catalog_earned_first_party: 24.0
    catalog_gap: 22.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 22.0
    contract_quality: 80.8
    developer_ergonomics: 79.1
    discoverability: 88.3
    operational_transparency: 57.1
  previous_composite: 75.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 221
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/aws-glue/aws-glue-2026-06-20T172756.png
security:
- kind: authentication
  name: AWS Glue Authentication
  slug: aws-glue-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: AWS Glue Domain Security
  slug: aws-glue-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AWS Glue Vulnerability Disclosure
  slug: aws-glue-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: AWS Glue Trust Center
  slug: aws-glue-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: aws-glue
tags:
- Amazon Web Services
- Data
- Data Catalog
- ETL
- Analytics
- Serverless
website: https://aws.amazon.com/glue/
---
