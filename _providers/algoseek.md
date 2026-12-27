---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Managed ClickHouse-based columnar cloud database (AWS us-east-1) pre-loaded with two petabytes of AlgoSeek historical and near-real-time market data, queried with full SQL. Programmatic access is docu
  name: AlgoSeek ArdaDB Query Service
  slug: algoseek-ardadb-query-service
- baseURL: https://metadata-services.algoseek.com/api/v1
  baseurl_source: declared
  description: The AWSAccount API from AlgoSeek — 3 operation(s) for awsaccount.
  name: AlgoSeek AWSAccount API
  phrasing_intents:
  - id: get_aws_accounts_internal_api_v1_internal_aws_account__get
    intent: List internal AWS accounts
    question: Which AWS accounts does the internal AWS account registry know about?
  - id: create_aws_account_api_v1_internal_aws_account__post
    intent: Add an internal AWS account
    question: How do I add a new AWS account to the internal registry?
  - id: get_aws_account_internal_api_v1_internal_aws_account__aws_account_id___get
    intent: Get an internal AWS account
    question: What are the details of one AWS account in the registry?
  - id: update_aws_account_api_v1_internal_aws_account__aws_account_id___put
    intent: Update an internal AWS account
    question: How do I rename an AWS account in the registry?
  - id: delete_aws_account_api_v1_internal_aws_account__aws_account_id___delete
    intent: Delete an internal AWS account
    question: How do I remove an AWS account from the registry?
  - id: get_aws_accounts_by_text_id_internal_api_v1_internal_aws_account_text_id__text_id___get
    intent: Look up an AWS account by text id
    question: How do I find an AWS account using its text id?
  phrasing_ops: 6
  slug: algoseek-awsaccount-api
- baseURL: https://metadata-services.algoseek.com/api/v1
  baseurl_source: declared
  description: The AWSResourceType API from AlgoSeek — 3 operation(s) for awsresourcetype.
  name: AlgoSeek AWSResourceType API
  phrasing_intents:
  - id: get_aws_resource_types_internal_api_v1_internal_aws_resource_type__get
    intent: List AWS resource types
    question: Which AWS resource types are registered in the metadata API?
  - id: create_aws_resource_type_api_v1_internal_aws_resource_type__post
    intent: Add an AWS resource type
    question: How do I register a new AWS resource type?
  - id: get_aws_resource_type_internal_api_v1_internal_aws_resource_type__aws_resource_type_id___get
    intent: Get an AWS resource type
    question: What are the details of a specific AWS resource type?
  - id: update_aws_resource_type_api_v1_internal_aws_resource_type__aws_resource_type_id___put
    intent: Update an AWS resource type
    question: How do I rename an existing AWS resource type?
  - id: delete_aws_resource_type_api_v1_internal_aws_resource_type__aws_resource_type_id___delete
    intent: Delete an AWS resource type
    question: How do I remove an AWS resource type?
  - id: get_aws_resource_type_by_text_id_internal_api_v1_internal_aws_resource_type_text_id__text_id___get
    intent: Look up an AWS resource type by text ID
    question: How do I find an AWS resource type using its text ID?
  phrasing_ops: 6
  slug: algoseek-awsresourcetype-api
- baseURL: https://metadata-services.algoseek.com/api/v1
  baseurl_source: declared
  description: The BucketGroup API from AlgoSeek — 7 operation(s) for bucketgroup.
  name: AlgoSeek BucketGroup API
  phrasing_intents:
  - id: get_bucket_groups_internal_api_v1_internal_bucket_group__get
    intent: List internal bucket groups
    question: Which internal bucket groups exist for an AWS account?
  - id: create_bucket_group_api_v1_internal_bucket_group__post
    intent: Create an internal bucket group
    question: How do I create a new internal bucket group for an AWS account?
  - id: get_bucket_group_internal_api_v1_internal_bucket_group__bucket_group_id___get
    intent: Get an internal bucket group
    question: What are the details of a specific internal bucket group?
  - id: update_bucket_group_api_v1_internal_bucket_group__bucket_group_id___put
    intent: Update an internal bucket group
    question: How do I rename an existing internal bucket group?
  - id: delete_bucket_group_api_v1_internal_bucket_group__bucket_group_id___delete
    intent: Delete an internal bucket group
    question: How do I delete an internal bucket group?
  - id: get_bucket_group_by_text_id_internal_api_v1_internal_bucket_group_text_id__text_id___get
    intent: Get an internal bucket group by text id
    question: Can I find an internal bucket group using its text id?
  - id: get_ext_bucket_group_internal_api_v1_internal_bucket_group_ext__bucket_group_id___get
    intent: Get extended details of an internal bucket group
    question: Can I see extended details for an internal bucket group?
  - id: get_bucket_group_public_api_v1_public_bucket_group__bucket_group_id___get
    intent: Get a public bucket group
    question: What are the details of a public bucket group?
  phrasing_ops: 10
  slug: algoseek-bucketgroup-api
- baseURL: https://metadata-services.algoseek.com/api/v1
  baseurl_source: declared
  description: The BucketMonitoring API from AlgoSeek — 2 operation(s) for bucketmonitoring.
  name: AlgoSeek BucketMonitoring API
  phrasing_intents:
  - id: get_buckets_monitoring_internal_api_v1_internal_bucket_monitoring__get
    intent: List bucket monitoring records
    question: Which buckets are being monitored right now?
  - id: create_bucket_monitoring_api_v1_internal_bucket_monitoring__post
    intent: Add bucket monitoring
    question: How do I start monitoring a new bucket?
  - id: get_bucket_monitoring_internal_api_v1_internal_bucket_monitoring__bucket_monitoring_id___get
    intent: Get a bucket monitoring record
    question: What are the settings of one bucket monitoring record?
  - id: update_bucket_monitoring_api_v1_internal_bucket_monitoring__bucket_monitoring_id___put
    intent: Update a bucket monitoring record
    question: Can I change the timeout on an existing bucket monitor?
  - id: delete_bucket_monitoring_api_v1_internal_bucket_monitoring__bucket_monitoring_id___delete
    intent: Delete a bucket monitoring record
    question: How do I stop monitoring a bucket by removing its record?
  phrasing_ops: 5
  slug: algoseek-bucketmonitoring-api
- baseURL: https://metadata-services.algoseek.com/api/v1
  baseurl_source: declared
  description: The BucketSource API from AlgoSeek — 3 operation(s) for bucketsource.
  name: AlgoSeek BucketSource API
  phrasing_intents:
  - id: get_buckets_sources_internal_api_v1_internal_bucket_source__get
    intent: List bucket sources
    question: Which S3 bucket sources are registered in BucketSource?
  - id: create_bucket_source_api_v1_internal_bucket_source__post
    intent: Add a bucket source
    question: How do I register a new S3 bucket source?
  - id: get_bucket_source_internal_api_v1_internal_bucket_source__bucket_source_id___get
    intent: Get a bucket source
    question: What are the details of a registered bucket source?
  - id: update_bucket_source_api_v1_internal_bucket_source__bucket_source_id___put
    intent: Update a bucket source
    question: How do I deactivate a bucket source?
  - id: delete_bucket_source_api_v1_internal_bucket_source__bucket_source_id___delete
    intent: Delete a bucket source
    question: How do I remove a bucket source record?
  - id: get_ext_bucket_source_internal_api_v1_internal_bucket_source_ext__bucket_source_id___get
    intent: Get extended bucket source details
    question: Can I see extended details for a bucket source?
  phrasing_ops: 6
  slug: algoseek-bucketsource-api
- baseURL: https://metadata-services.algoseek.com/api/v1
  baseurl_source: declared
  description: The BucketUpdate API from AlgoSeek — 4 operation(s) for bucketupdate.
  name: AlgoSeek BucketUpdate API
  phrasing_intents:
  - id: get_buckets_updates_internal_api_v1_internal_bucket_update__get
    intent: List internal bucket updates
    question: Which internal bucket updates are scheduled for a given period?
  - id: create_bucket_updates_api_v1_internal_bucket_update__post
    intent: Add an internal bucket update
    question: How do I schedule a new internal bucket update?
  - id: get_bucket_updates_internal_api_v1_internal_bucket_update__bucket_updates_id___get
    intent: Get an internal bucket update
    question: What interval and expected time does an internal bucket update have?
  - id: update_bucket_updates_api_v1_internal_bucket_update__bucket_updates_id___put
    intent: Update an internal bucket update
    question: How do I change the interval of an existing internal bucket update?
  - id: delete_bucket_updates_api_v1_internal_bucket_update__bucket_updates_id___delete
    intent: Delete an internal bucket update
    question: How do I remove an internal bucket update?
  - id: get_bucket_updates_public_api_v1_public_bucket_update__bucket_updates_id___get
    intent: Get a public bucket update
    question: What does a public bucket update contain?
  - id: get_buckets_updates_public_api_v1_public_bucket_update__get
    intent: List bucket updates
    question: Which bucket updates have been published?
  phrasing_ops: 7
  slug: algoseek-bucketupdate-api
- baseURL: https://metadata-services.algoseek.com/api/v1
  baseurl_source: declared
  description: The CSVColumn API from AlgoSeek — 4 operation(s) for csvcolumn.
  name: AlgoSeek CSVColumn API
  phrasing_intents:
  - id: get_csv_columns_internal_api_v1_internal_csv_column__get
    intent: List internal CSV columns
    question: Which internal CSV columns are defined for a cloud storage?
  - id: create_csv_column_api_v1_internal_csv_column__post
    intent: Add an internal CSV column
    question: How do I add a new column definition to a cloud storage?
  - id: get_csv_column_internal_api_v1_internal_csv_column__csv_column_id___get
    intent: Get an internal CSV column
    question: What type and description does an internal CSV column have?
  - id: update_csv_column_api_v1_internal_csv_column__csv_column_id___put
    intent: Update an internal CSV column
    question: Can I rename or reorder an existing internal CSV column?
  - id: delete_csv_column_api_v1_internal_csv_column__csv_column_id___delete
    intent: Delete an internal CSV column
    question: How do I remove a column definition from a cloud storage?
  - id: get_csv_column_public_api_v1_public_csv_column__csv_column_id___get
    intent: Get a public CSV column
    question: What does a public CSV column definition say?
  - id: get_csv_columns_public_api_v1_public_csv_column__get
    intent: List public CSV columns
    question: Which public CSV columns exist for a cloud storage?
  phrasing_ops: 7
  slug: algoseek-csvcolumn-api
- baseURL: https://metadata-services.algoseek.com/api/v1
  baseurl_source: declared
  description: The DatabaseObject API from AlgoSeek — 7 operation(s) for databaseobject.
  name: AlgoSeek DatabaseObject API
  phrasing_intents:
  - id: get_database_objects_internal_api_v1_internal_database_object__get
    intent: List internal database objects
    question: Which internal database objects are active and public?
  - id: create_database_object_api_v1_internal_database_object__post
    intent: Add an internal database object
    question: How do I add a new database object to the internal catalog?
  - id: get_database_object_internal_api_v1_internal_database_object__database_object_id___get
    intent: Get an internal database object
    question: What are the details of a specific internal database object?
  - id: update_database_object_api_v1_internal_database_object__database_object_id___put
    intent: Update an internal database object
    question: How do I rename an existing internal database object?
  - id: delete_database_object_api_v1_internal_database_object__database_object_id___delete
    intent: Delete an internal database object
    question: How do I remove a database object from the internal catalog?
  - id: get_database_object_by_object_name_internal_api_v1_internal_database_object_object_name__object_name___get
    intent: Get an internal database object's metadata
    question: How do I look up the details of a database object from the internal API by its object name?
  - id: get_ext_dataset_object_internal_api_v1_internal_database_object_ext__database_object_id___get
    intent: Get extended dataset object details
    question: What extended dataset object details are available for a database object?
  - id: get_database_object_public_api_v1_public_database_object__database_object_id___get
    intent: Get a public database object
    question: Can I look up a public database object by id?
  phrasing_ops: 10
  slug: algoseek-databaseobject-api
- baseURL: https://metadata-services.algoseek.com/api/v1
  baseurl_source: declared
  description: The DatabaseTable API from AlgoSeek — 7 operation(s) for databasetable.
  name: AlgoSeek DatabaseTable API
  phrasing_intents:
  - id: get_database_tables_internal_api_v1_internal_database_table__get
    intent: List internal database tables
    question: Which internal database tables are active and public?
  - id: create_database_table_api_v1_internal_database_table__post
    intent: Add an internal database table
    question: How do I add a new internal database table with a create query?
  - id: get_database_table_internal_api_v1_internal_database_table__database_table_id___get
    intent: Get an internal database table
    question: What are the details of one internal database table?
  - id: update_database_table_api_v1_internal_database_table__database_table_id___put
    intent: Update an internal database table
    question: How do I deactivate an internal database table?
  - id: delete_database_table_api_v1_internal_database_table__database_table_id___delete
    intent: Delete an internal database table
    question: How do I delete an internal database table record?
  - id: get_database_table_by_table_name_internal_api_v1_internal_database_table_table_name__table_name___get
    intent: Get a database table from the internal API
    question: Does the internal API v1 service have a table by a given table_name?
  - id: get_ext_dataset_table_internal_api_v1_internal_database_table_ext__database_table_id___get
    intent: Get extended dataset table details
    question: What extended dataset table details can I see for a table id?
  - id: get_database_table_public_api_v1_public_database_table__database_table_id___get
    intent: Get a public database table
    question: How do I look up a public database table by id?
  phrasing_ops: 10
  slug: algoseek-databasetable-api
- baseURL: https://metadata-services.algoseek.com/api/v1
  baseurl_source: declared
  description: The DataClass API from AlgoSeek — 5 operation(s) for dataclass.
  name: AlgoSeek DataClass API
  phrasing_intents:
  - id: get_data_classes_internal_api_v1_internal_data_class__get
    intent: List internal data classes
    question: Which internal data classes are defined in the data class catalog?
  - id: create_data_class_api_v1_internal_data_class__post
    intent: Add an internal data class
    question: How do I add a new data class to the internal catalog?
  - id: get_data_class_internal_api_v1_internal_data_class__data_class_id___get
    intent: Get an internal data class
    question: What are the details of a specific internal data class?
  - id: update_data_class_api_v1_internal_data_class__data_class_id___put
    intent: Update an internal data class
    question: How do I rename or deactivate an existing internal data class?
  - id: delete_data_class_api_v1_internal_data_class__data_class_id___delete
    intent: Delete an internal data class
    question: How do I remove an internal data class from the catalog?
  - id: get_data_class_by_text_id_internal_api_v1_internal_data_class_text_id__text_id___get
    intent: Get an internal data class by text id
    question: How do I find an internal data class using its text id?
  - id: get_data_class_public_api_v1_public_data_class__data_class_id___get
    intent: Get a public data class
    question: What are the details of a public data class?
  - id: get_data_classes_public_api_v1_public_data_class__get
    intent: List public data classes
    question: Which public data classes are available?
  phrasing_ops: 8
  slug: algoseek-dataclass-api
- baseURL: https://metadata-services.algoseek.com/api/v1
  baseurl_source: declared
  description: The DataFormat API from AlgoSeek — 5 operation(s) for dataformat.
  name: AlgoSeek DataFormat API
  phrasing_intents:
  - id: get_data_formats_internal_api_v1_internal_data_format__get
    intent: List internal data formats
    question: Which internal data formats are active?
  - id: create_data_format_api_v1_internal_data_format__post
    intent: Add an internal data format
    question: How do I add a new internal data format?
  - id: get_data_format_internal_api_v1_internal_data_format__data_format_id___get
    intent: Get an internal data format
    question: What are the details of an internal data format?
  - id: update_data_format_api_v1_internal_data_format__data_format_id___put
    intent: Update an internal data format
    question: How do I rename an internal data format?
  - id: delete_data_format_api_v1_internal_data_format__data_format_id___delete
    intent: Delete an internal data format
    question: How do I delete an internal data format?
  - id: get_data_format_by_text_id_internal_api_v1_internal_data_format_text_id__text_id___get
    intent: Get an internal data format by text id
    question: How do I find an internal data format by its text id?
  - id: get_data_format_public_api_v1_public_data_format__data_format_id___get
    intent: Get a public data format
    question: What are the details of a public data format?
  - id: get_data_formats_public_api_v1_public_data_format__get
    intent: List public data formats
    question: Which public data formats are available?
  phrasing_ops: 8
  slug: algoseek-dataformat-api
- baseURL: https://metadata-services.algoseek.com/api/v1
  baseurl_source: declared
  description: The DataGroup API from AlgoSeek — 5 operation(s) for datagroup.
  name: AlgoSeek DataGroup API
  phrasing_intents:
  - id: get_data_groups_internal_api_v1_internal_data_group__get
    intent: List internal data groups
    question: Which internal data groups are active?
  - id: create_data_group_api_v1_internal_data_group__post
    intent: Create an internal data group
    question: How do I create a new internal data group?
  - id: get_data_group_internal_api_v1_internal_data_group__data_group_id___get
    intent: Get an internal data group
    question: What are the details of an internal data group?
  - id: update_data_group_api_v1_internal_data_group__data_group_id___put
    intent: Update an internal data group
    question: How do I rename an internal data group?
  - id: delete_data_group_api_v1_internal_data_group__data_group_id___delete
    intent: Delete an internal data group
    question: How do I delete an internal data group?
  - id: get_ext_data_group_internal_api_v1_internal_data_group_ext__data_group_id___get
    intent: Get extended internal data group details
    question: Can I see extended details of an internal data group?
  - id: get_data_group_public_api_v1_public_data_group__data_group_id___get
    intent: Get a public data group
    question: What are the details of a public data group?
  - id: get_data_groups_public_api_v1_public_data_group__get
    intent: List public data groups
    question: Which public data groups are available?
  phrasing_ops: 8
  slug: algoseek-datagroup-api
- baseURL: https://metadata-services.algoseek.com/api/v1
  baseurl_source: declared
  description: The DataGroupPricing API from AlgoSeek — 4 operation(s) for datagrouppricing.
  name: AlgoSeek DataGroupPricing API
  phrasing_intents:
  - id: get_data_group_pricings_internal_api_v1_internal_data_group_pricing__get
    intent: List internal data group pricing
    question: Which internal data group pricing tiers are active?
  - id: create_data_group_pricing_api_v1_internal_data_group_pricing__post
    intent: Add internal data group pricing
    question: How do I add a new internal data group pricing tier?
  - id: get_data_group_pricing_internal_api_v1_internal_data_group_pricing__data_group_pricing_id___get
    intent: Get internal data group pricing
    question: What are the terms of an internal data group pricing tier?
  - id: update_data_group_pricing_api_v1_internal_data_group_pricing__data_group_pricing_id___put
    intent: Update internal data group pricing
    question: How do I change the lease update factor on an internal data group pricing tier?
  - id: delete_data_group_pricing_api_v1_internal_data_group_pricing__data_group_pricing_id___delete
    intent: Delete internal data group pricing
    question: How do I remove an internal data group pricing tier?
  - id: get_data_group_pricing_public_api_v1_public_data_group_pricing__data_group_pricing_id___get
    intent: Get public data group pricing
    question: What does a public data group pricing tier cost?
  - id: get_data_group_pricings_public_api_v1_public_data_group_pricing__get
    intent: List public data group pricing
    question: Which public data group pricing tiers are available?
  phrasing_ops: 7
  slug: algoseek-datagrouppricing-api
- baseURL: https://metadata-services.algoseek.com/api/v1
  baseurl_source: declared
  description: The Dataset API from AlgoSeek — 10 operation(s) for dataset.
  name: AlgoSeek Dataset API
  phrasing_intents:
  - id: get_datasets_internal_api_v1_internal_dataset__get
    intent: List internal datasets
    question: Which internal datasets are available to my internal API?
  - id: create_dataset_api_v1_internal_dataset__post
    intent: Add an internal dataset
    question: How do I add a new internal dataset through the internal API?
  - id: get_dataset_internal_api_v1_internal_dataset__dataset_id___get
    intent: Get an internal dataset
    question: What are the details of a specific internal dataset?
  - id: update_dataset_api_v1_internal_dataset__dataset_id___put
    intent: Update an internal dataset
    question: How do I change the price or description of an internal dataset?
  - id: delete_dataset_api_v1_internal_dataset__dataset_id___delete
    intent: Delete an internal dataset
    question: How do I remove an internal dataset record?
  - id: get_dataset_by_text_id_internal_api_v1_internal_dataset_text_id__text_id___get
    intent: Look up a dataset by its text ID (internal)
    question: What do I know about a dataset when I only have its text ID?
  - id: get_ext_dataset_internal_api_v1_internal_dataset_ext__dataset_id___get
    intent: Get extended internal dataset details
    question: What extended details are available for an internal dataset?
  - id: get_dataset_public_api_v1_public_dataset__dataset_id___get
    intent: Get a public dataset
    question: What are the details of a public dataset?
  phrasing_ops: 13
  slug: algoseek-dataset-api
- baseURL: https://metadata-services.algoseek.com/api/v1
  baseurl_source: declared
  description: The DatasetChange API from AlgoSeek — 2 operation(s) for datasetchange.
  name: AlgoSeek DatasetChange API
  phrasing_intents:
  - id: get_list_of_dataset_changes_internal_api_v1_internal_dataset_change__get
    intent: List dataset change records
    question: Which dataset changes have been recorded?
  - id: create_dataset_change_api_v1_internal_dataset_change__post
    intent: Record a dataset change
    question: How do I record a change to a dataset's effective date?
  - id: get_dataset_change_internal_api_v1_internal_dataset_change__dataset_change_id___get
    intent: Get a dataset change record
    question: What are the details of a specific dataset change?
  - id: update_dataset_change_api_v1_internal_dataset_change__dataset_change_id___put
    intent: Update a dataset change record
    question: Can I change the effective date of an existing dataset change?
  - id: delete_dataset_change_api_v1_internal_dataset_change__dataset_change_id___delete
    intent: Delete a dataset change record
    question: How do I remove a dataset change record?
  phrasing_ops: 5
  slug: algoseek-datasetchange-api
- baseURL: https://metadata-services.algoseek.com/api/v1
  baseurl_source: declared
  description: The DataType API from AlgoSeek — 5 operation(s) for datatype.
  name: AlgoSeek DataType API
  phrasing_intents:
  - id: get_data_types_internal_api_v1_internal_data_type__get
    intent: List internal data types
    question: Which internal data types are defined in the system?
  - id: create_data_type_api_v1_internal_data_type__post
    intent: Add an internal data type
    question: How do I add a new internal data type with a text id?
  - id: get_data_type_internal_api_v1_internal_data_type__data_type_id___get
    intent: Get an internal data type
    question: What are the details of a specific internal data type?
  - id: update_data_type_api_v1_internal_data_type__data_type_id___put
    intent: Update an internal data type
    question: How do I rename an existing internal data type?
  - id: delete_data_type_api_v1_internal_data_type__data_type_id___delete
    intent: Delete an internal data type
    question: How do I remove an internal data type?
  - id: get_data_type_by_text_id_internal_api_v1_internal_data_type_text_id__text_id___get
    intent: Look up a data type by text ID
    question: How do I see the details of a data type when I already have its text ID?
  - id: get_data_type_public_api_v1_public_data_type__data_type_id___get
    intent: Get a public data type
    question: What does a public data type record contain?
  - id: get_data_types_public_api_v1_public_data_type__get
    intent: List public data types
    question: Which public data types are available?
  phrasing_ops: 8
  slug: algoseek-datatype-api
- baseURL: https://metadata-services.algoseek.com/api/v1
  baseurl_source: declared
  description: The DBObjectType API from AlgoSeek — 5 operation(s) for dbobjecttype.
  name: AlgoSeek DBObjectType API
  phrasing_intents:
  - id: get_db_object_types_internal_api_v1_internal_db_object_type__get
    intent: List internal database object types
    question: Which database object types are defined in the internal metadata?
  - id: create_db_object_type_api_v1_internal_db_object_type__post
    intent: Add an internal database object type
    question: How do I add a new database object type for internal use?
  - id: get_db_object_type_internal_api_v1_internal_db_object_type__db_object_type_id___get
    intent: Get an internal database object type
    question: What are the details of one internal database object type?
  - id: update_db_object_type_api_v1_internal_db_object_type__db_object_type_id___put
    intent: Update an internal database object type
    question: How do I rename or deactivate an internal object type?
  - id: delete_db_object_type_api_v1_internal_db_object_type__db_object_type_id___delete
    intent: Delete an internal database object type
    question: How do I remove an internal database object type?
  - id: get_db_object_type_by_text_id_internal_api_v1_internal_db_object_type_text_id__text_id___get
    intent: Get an internal object type by text id
    question: How do I find an internal database object type from its text id?
  - id: get_db_object_type_public_api_v1_public_db_object_type__db_object_type_id___get
    intent: Get a public database object type
    question: What are the details of a public database object type?
  - id: get_db_object_types_public_api_v1_public_db_object_type__get
    intent: List public database object types
    question: Which database object types are available to public users?
  phrasing_ops: 8
  slug: algoseek-dbobjecttype-api
- baseURL: https://metadata-services.algoseek.com/api/v1
  baseurl_source: declared
  description: The DeliveryMethod API from AlgoSeek — 5 operation(s) for deliverymethod.
  name: AlgoSeek DeliveryMethod API
  phrasing_intents:
  - id: get_delivery_methods_internal_api_v1_internal_delivery_method__get
    intent: List internal delivery methods
    question: Which internal delivery methods are active?
  - id: create_delivery_method_api_v1_internal_delivery_method__post
    intent: Add an internal delivery method
    question: How do I add a new delivery method for internal use?
  - id: get_delivery_method_internal_api_v1_internal_delivery_method__delivery_method_id___get
    intent: Get an internal delivery method
    question: What are the details of one internal delivery method?
  - id: update_delivery_method_api_v1_internal_delivery_method__delivery_method_id___put
    intent: Update an internal delivery method
    question: Can I rename an existing internal delivery method?
  - id: delete_delivery_method_api_v1_internal_delivery_method__delivery_method_id___delete
    intent: Delete an internal delivery method
    question: How do I remove an internal delivery method?
  - id: get_delivery_method_by_text_id_internal_api_v1_internal_delivery_method_text_id__text_id___get
    intent: Get an internal delivery method by text id
    question: How do I find an internal delivery method using its text id?
  - id: get_delivery_method_public_api_v1_public_delivery_method__delivery_method_id___get
    intent: Get a public delivery method
    question: What details are available for a public delivery method?
  - id: get_delivery_methods_public_api_v1_public_delivery_method__get
    intent: List public delivery methods
    question: Which delivery methods are available to public users?
  phrasing_ops: 8
  slug: algoseek-deliverymethod-api
- baseURL: https://metadata-services.algoseek.com/api/v1
  baseurl_source: declared
  description: The Documentation API from AlgoSeek — 5 operation(s) for documentation.
  name: AlgoSeek Documentation API
  phrasing_intents:
  - id: get_documentations_internal_api_v1_internal_documentation__get
    intent: List internal documentation
    question: Which internal documentation records are active?
  - id: create_documentation_api_v1_internal_documentation__post
    intent: Add internal documentation
    question: How do I add a new internal documentation record?
  - id: get_documentation_internal_api_v1_internal_documentation__documentation_id___get
    intent: Get internal documentation
    question: How do I view one internal documentation record?
  - id: update_documentation_api_v1_internal_documentation__documentation_id___put
    intent: Update internal documentation
    question: How do I edit an existing internal documentation record?
  - id: delete_documentation_api_v1_internal_documentation__documentation_id___delete
    intent: Delete internal documentation
    question: How do I remove an internal documentation record?
  - id: get_ext_documentation_internal_api_v1_internal_documentation_ext__documentation_id___get
    intent: Get extended documentation
    question: How do I read the extended documentation record?
  - id: get_documentation_public_api_v1_public_documentation__documentation_id___get
    intent: Get public documentation
    question: How do I read a public documentation record?
  - id: get_documentations_public_api_v1_public_documentation__get
    intent: List public documentation
    question: Which documentation records are public?
  phrasing_ops: 8
  slug: algoseek-documentation-api
- baseURL: https://metadata-services.algoseek.com/api/v1
  baseurl_source: declared
  description: The Identity API from AlgoSeek — 2 operation(s) for identity.
  name: AlgoSeek Identity API
  phrasing_intents:
  - id: get_identites_internal_api_v1_internal_identity__get
    intent: List internal identities
    question: Which internal identities exist in Algoseek?
  - id: create_identity_api_v1_internal_identity__post
    intent: Add an internal identity
    question: How do I create a new internal identity?
  - id: get_identity_internal_api_v1_internal_identity__identity_id___get
    intent: Get an internal identity
    question: What role and status does a given internal identity have?
  - id: update_identity_api_v1_internal_identity__identity_id___put
    intent: Update an internal identity
    question: How do I change an internal identity's password?
  - id: delete_identity_api_v1_internal_identity__identity_id___delete
    intent: Delete an internal identity
    question: How do I remove an internal identity?
  phrasing_ops: 5
  slug: algoseek-identity-api
- baseURL: https://metadata-services.algoseek.com/api/v1
  baseurl_source: declared
  description: The Login API from AlgoSeek — 1 operation(s) for login.
  name: AlgoSeek Login API
  phrasing_intents:
  - id: apps_access_token_api_v1_login_access_token__post
    intent: Get an access token for the Apps API
    question: How do I get an access token to call the Apps API?
  phrasing_ops: 1
  slug: algoseek-login-api
- baseURL: https://metadata-services.algoseek.com/api/v1
  baseurl_source: declared
  description: The Person API from AlgoSeek — 4 operation(s) for person.
  name: AlgoSeek Person API
  phrasing_intents:
  - id: get_persons_internal_api_v1_internal_person__get
    intent: List internal persons
    question: Which internal people are in the database?
  - id: create_person_api_v1_internal_person__post
    intent: Add an internal person
    question: How do I add a new person to the internal database?
  - id: get_person_internal_api_v1_internal_person__person_id___get
    intent: Get an internal person
    question: What are the details of a specific internal person?
  - id: update_person_api_v1_internal_person__person_id___put
    intent: Update an internal person
    question: How do I change an existing internal person's details?
  - id: delete_person_api_v1_internal_person__person_id___delete
    intent: Delete an internal person
    question: How do I remove an internal person from the database?
  - id: get_person_by_email_internal_api_v1_internal_person_email__email___get
    intent: Get an internal person by email
    question: How do I find an internal person from their email address?
  - id: get_ext_person_internal_api_v1_internal_person_ext__person_id___get
    intent: Get extended details for an internal person
    question: Can I get extended details for an internal person?
  phrasing_ops: 7
  slug: algoseek-person-api
- baseURL: https://metadata-services.algoseek.com/api/v1
  baseurl_source: declared
  description: The Region API from AlgoSeek — 5 operation(s) for region.
  name: AlgoSeek Region API
  phrasing_intents:
  - id: get_regions_internal_api_v1_internal_region__get
    intent: List internal regions
    question: Which internal regions are defined in the system?
  - id: create_region_api_v1_internal_region__post
    intent: Add an internal region
    question: How do I add a new region for internal use?
  - id: get_region_internal_api_v1_internal_region__region_id___get
    intent: Get an internal region
    question: What are the details of a specific internal region?
  - id: update_region_api_v1_internal_region__region_id___put
    intent: Update an internal region
    question: How do I rename an existing internal region?
  - id: delete_region_api_v1_internal_region__region_id___delete
    intent: Delete an internal region
    question: How do I remove a region record?
  - id: get_region_by_text_id_internal_api_v1_internal_region_text_id__text_id___get
    intent: Look up a region by its text ID
    question: How do I find a region when I only know its text ID?
  - id: get_region_public_api_v1_public_region__region_id___get
    intent: Get a public region
    question: What are the details of a public region?
  - id: get_regions_public_api_v1_public_region__get
    intent: List public regions
    question: Which regions are available to public users?
  phrasing_ops: 8
  slug: algoseek-region-api
- baseURL: https://metadata-services.algoseek.com/api/v1
  baseurl_source: declared
  description: The S3Object API from AlgoSeek — 5 operation(s) for s3object.
  name: AlgoSeek S3Object API
  phrasing_intents:
  - id: get_s3objects_internal_api_v1_internal_s3object__get
    intent: List S3 objects (internal)
    question: Which S3 objects are registered in the internal system?
  - id: create_s3object_api_v1_internal_s3object__post
    intent: Register an S3 object
    question: How do I register a new S3 object in the internal system?
  - id: get_s3object_internal_api_v1_internal_s3object__s3object_id___get
    intent: Get an internal S3 object
    question: What are the details of an internal S3 object?
  - id: update_s3object_api_v1_internal_s3object__s3object_id___put
    intent: Update an internal S3 object
    question: How do I change the details of an internal S3 object?
  - id: delete_s3object_api_v1_internal_s3object__s3object_id___delete
    intent: Delete an internal S3 object
    question: How do I remove an S3 object record from the internal system?
  - id: get_ext_s3object_internal_api_v1_internal_s3object_ext__s3object_id___get
    intent: Get an internal S3 object (external view)
    question: How do I view an internal S3 object through the external endpoint?
  - id: get_s3object_public_api_v1_public_s3object__s3object_id___get
    intent: Get a public S3 object
    question: Can I look up a public S3 object by ID?
  - id: get_s3objects_public_api_v1_public_s3object__get
    intent: List public S3 objects
    question: Which public S3 objects are registered?
  phrasing_ops: 8
  slug: algoseek-s3object-api
- baseURL: https://metadata-services.algoseek.com/api/v1
  baseurl_source: declared
  description: The SQLColumn API from AlgoSeek — 4 operation(s) for sqlcolumn.
  name: AlgoSeek SQLColumn API
  phrasing_intents:
  - id: get_sql_columns_internal_api_v1_internal_sql_column__get
    intent: List internal SQL columns
    question: Which columns are defined in our internal SQL tables?
  - id: create_sql_column_api_v1_internal_sql_column__post
    intent: Add an internal SQL column
    question: How do I add a new column to an internal SQL table?
  - id: get_sql_column_internal_api_v1_internal_sql_column__sql_column_id___get
    intent: Get an internal SQL column
    question: What data type and compression does a specific internal column have?
  - id: update_sql_column_api_v1_internal_sql_column__sql_column_id___put
    intent: Update an internal SQL column
    question: Can I rename an existing internal column?
  - id: delete_sql_column_api_v1_internal_sql_column__sql_column_id___delete
    intent: Delete an internal SQL column
    question: How do I remove a column from an internal SQL table?
  - id: get_sql_column_public_api_v1_public_sql_column__sql_column_id___get
    intent: Get a public SQL column
    question: What are the details of a column in the public SQL API?
  - id: get_sql_columns_public_api_v1_public_sql_column__get
    intent: List public SQL columns
    question: Which columns are exposed in the public SQL API?
  phrasing_ops: 7
  slug: algoseek-sqlcolumn-api
- baseURL: https://metadata-services.algoseek.com/api/v1
  baseurl_source: declared
  description: The Status API from AlgoSeek — 5 operation(s) for status.
  name: AlgoSeek Status API
  phrasing_intents:
  - id: get_statuses_internal_api_v1_internal_status__get
    intent: List internal status records
    question: Which internal status records are active?
  - id: create_status_api_v1_internal_status__post
    intent: Add an internal status record
    question: How do I add a new status record for internal use?
  - id: get_status_internal_api_v1_internal_status__status_id___get
    intent: Get an internal status record
    question: What are the details of a specific internal status record?
  - id: update_status_api_v1_internal_status__status_id___put
    intent: Update an internal status record
    question: How do I deactivate an existing internal status record?
  - id: delete_status_api_v1_internal_status__status_id___delete
    intent: Delete an internal status record
    question: How do I remove an internal status record?
  - id: get_status_by_text_id_internal_api_v1_internal_status_text_id__text_id___get
    intent: Get an internal status by text id
    question: How do I look up an internal status record by its text id?
  - id: get_status_public_api_v1_public_status__status_id___get
    intent: Get a public status record
    question: What are the details of a public status record?
  - id: get_statuses_public_api_v1_public_status__get
    intent: List public status records
    question: Which public status records are available?
  phrasing_ops: 8
  slug: algoseek-status-api
- baseURL: https://metadata-services.algoseek.com/api/v1
  baseurl_source: declared
  description: The StorageType API from AlgoSeek — 5 operation(s) for storagetype.
  name: AlgoSeek StorageType API
  phrasing_intents:
  - id: get_storage_types_internal_api_v1_internal_storage_type__get
    intent: List internal storage types
    question: Which storage types are available to internal users?
  - id: create_storage_type_api_v1_internal_storage_type__post
    intent: Add an internal storage type
    question: How do I add a new storage type for internal use?
  - id: get_storage_type_internal_api_v1_internal_storage_type__storage_type_id___get
    intent: Get an internal storage type
    question: What are the details of one internal storage type?
  - id: update_storage_type_api_v1_internal_storage_type__storage_type_id___put
    intent: Update an internal storage type
    question: How do I rename or deactivate an internal storage type?
  - id: delete_storage_type_api_v1_internal_storage_type__storage_type_id___delete
    intent: Delete an internal storage type
    question: How do I remove a storage type we no longer use?
  - id: get_storage_type_by_text_id_internal_api_v1_internal_storage_type_text_id__text_id___get
    intent: Look up a storage type by text id
    question: What type and location does a storage type with a particular text id have?
  - id: get_storage_type_public_api_v1_public_storage_type__storage_type_id___get
    intent: Get a public storage type
    question: What details are published about a storage type?
  - id: get_storage_types_public_api_v1_public_storage_type__get
    intent: List public storage types
    question: Which storage types are published for public use?
  phrasing_ops: 8
  slug: algoseek-storagetype-api
- baseURL: https://metadata-services.algoseek.com/api/v1
  baseurl_source: declared
  description: The TimeGranularity API from AlgoSeek — 5 operation(s) for timegranularity.
  name: AlgoSeek TimeGranularity API
  phrasing_intents:
  - id: get_time_granularities_internal_api_v1_internal_time_granularity__get
    intent: List internal time granularities
    question: Which internal time granularities are defined for my data?
  - id: create_time_granularity_api_v1_internal_time_granularity__post
    intent: Add an internal time granularity
    question: How do I define a new internal time granularity?
  - id: get_time_granularity_internal_api_v1_internal_time_granularity__time_granularity_id___get
    intent: Get an internal time granularity
    question: What are the details of one internal time granularity?
  - id: update_time_granularity_api_v1_internal_time_granularity__time_granularity_id___put
    intent: Update an internal time granularity
    question: Can I rename or deactivate an existing internal granularity?
  - id: delete_time_granularity_api_v1_internal_time_granularity__time_granularity_id___delete
    intent: Delete an internal time granularity
    question: How do I remove an internal time granularity?
  - id: get_time_granularity_by_text_id_internal_api_v1_internal_time_granularity_text_id__text_id___get
    intent: Look up an internal granularity by text id
    question: Can I find an internal granularity using its text id?
  - id: get_time_granularity_public_api_v1_public_time_granularity__time_granularity_id___get
    intent: Get a public time granularity
    question: What are the details of a public time granularity?
  - id: get_time_granularities_public_api_v1_public_time_granularity__get
    intent: List public time granularities
    question: Which time granularities are available to public users?
  phrasing_ops: 8
  slug: algoseek-timegranularity-api
- baseURL: https://metadata-services.algoseek.com/api/v1
  baseurl_source: declared
  description: The TTLPeriodType API from AlgoSeek — 5 operation(s) for ttlperiodtype.
  name: AlgoSeek TTLPeriodType API
  phrasing_intents:
  - id: get_ttl_period_types_internal_api_v1_internal_ttl_period_type__get
    intent: List internal TTL period types
    question: Which internal TTL period types are defined?
  - id: create_ttl_period_type_api_v1_internal_ttl_period_type__post
    intent: Add an internal TTL period type
    question: How do I add a new TTL period type for internal use?
  - id: get_ttl_period_type_internal_api_v1_internal_ttl_period_type__ttl_period_type_id___get
    intent: Get an internal TTL period type
    question: What are the details of one internal TTL period type?
  - id: update_ttl_period_type_api_v1_internal_ttl_period_type__ttl_period_type_id___put
    intent: Update an internal TTL period type
    question: How do I rename or deactivate an existing internal TTL period type?
  - id: delete_ttl_period_type_api_v1_internal_ttl_period_type__ttl_period_type_id___delete
    intent: Delete an internal TTL period type
    question: How do I remove an internal TTL period type?
  - id: get_ttl_period_type_by_text_id_internal_api_v1_internal_ttl_period_type_text_id__text_id___get
    intent: Get an internal TTL period type by text id
    question: How do I look up an internal TTL period type using its text id?
  - id: get_ttl_period_type_public_api_v1_public_ttl_period_type__ttl_period_type_id___get
    intent: Get a public TTL period type
    question: What does a public TTL period type contain?
  - id: get_ttl_period_types_public_api_v1_public_ttl_period_type__get
    intent: List public TTL period types
    question: Which TTL period types are available to public users?
  phrasing_ops: 8
  slug: algoseek-ttlperiodtype-api
- baseURL: https://metadata-services.algoseek.com/api/v1
  baseurl_source: declared
  description: The Vendor API from AlgoSeek — 4 operation(s) for vendor.
  name: AlgoSeek Vendor API
  phrasing_intents:
  - id: get_vendors_internal_api_v1_internal_vendor__get
    intent: List internal vendors
    question: Which vendors are registered in the internal vendor database?
  - id: create_vendor_api_v1_internal_vendor__post
    intent: Add an internal vendor
    question: How do I add a new vendor to the internal database?
  - id: get_vendor_internal_api_v1_internal_vendor__vendor_id___get
    intent: Get an internal vendor
    question: What are the details of one internal vendor?
  - id: update_vendor_api_v1_internal_vendor__vendor_id___put
    intent: Update an internal vendor
    question: How do I change an existing internal vendor's details?
  - id: delete_vendor_api_v1_internal_vendor__vendor_id___delete
    intent: Delete an internal vendor
    question: How do I remove a vendor from the internal database?
  - id: get_vendor_public_api_v1_public_vendor__vendor_id___get
    intent: Get a public vendor
    question: What details are available about a vendor for public use?
  - id: get_vendors_public_api_v1_public_vendor__get
    intent: List public vendors
    question: Which vendors are available to public users?
  phrasing_ops: 7
  slug: algoseek-vendor-api
- baseURL: https://metadata-services.algoseek.com/api/v1
  baseurl_source: declared
  description: The Cloud Storage API from AlgoSeek — 6 operation(s) for cloud storage.
  name: AlgoSeek Cloud Storage API
  phrasing_intents:
  - id: get_cloud_storages_internal_api_v1_internal_cloud_storage__get
    intent: List internal cloud storages
    question: Which internal cloud storages are active?
  - id: create_cloud_storage_api_v1_internal_cloud_storage__post
    intent: Add an internal cloud storage
    question: How do I add a new cloud storage to a dataset?
  - id: get_cloud_storage_internal_api_v1_internal_cloud_storage__cloud_storage_id___get
    intent: Get an internal cloud storage
    question: What are the details of an internal cloud storage?
  - id: update_cloud_storage_api_v1_internal_cloud_storage__cloud_storage_id___put
    intent: Update an internal cloud storage
    question: How do I deactivate an internal cloud storage?
  - id: delete_cloud_storage_api_v1_internal_cloud_storage__cloud_storage_id___delete
    intent: Delete an internal cloud storage
    question: How do I remove an internal cloud storage?
  - id: get_cloud_storage_by_text_id_internal_api_v1_internal_cloud_storage_text_id__text_id___get
    intent: Get an internal cloud storage by text id
    question: Can I find an internal cloud storage using its text id?
  - id: get_cloud_storage_public_api_v1_public_cloud_storage__cloud_storage_id___get
    intent: Get a public cloud storage
    question: How do I look up a public cloud storage by id?
  - id: get_cloud_storage_by_text_id_public_api_v1_public_cloud_storage_text_id__text_id___get
    intent: Get a public cloud storage by text id
    question: Can I find a public cloud storage using its text id?
  phrasing_ops: 9
  slug: algoseek-cloud-storage-api
- baseURL: https://metadata-services.algoseek.com/api/v1
  baseurl_source: declared
  description: The Health Check API from AlgoSeek — 1 operation(s) for health check.
  name: AlgoSeek Health Check API
  phrasing_intents:
  - id: healthcheck_api_v1_healthcheck__get
    intent: Check the service is up
    question: Is the service up right now?
  phrasing_ops: 1
  slug: algoseek-health-check-api
- baseURL: https://metadata-services.algoseek.com/api/v1
  baseurl_source: declared
  description: The Sample Data API from AlgoSeek — 5 operation(s) for sample data.
  name: AlgoSeek Sample Data API
  phrasing_intents:
  - id: get_samples_data_internal_api_v1_internal_sample_data__get
    intent: List internal sample data
    question: Which sample data records are active and public in the internal API?
  - id: create_sample_data_api_v1_internal_sample_data__post
    intent: Add internal sample data
    question: How do I add a new sample data record to the internal API?
  - id: get_sample_data_internal_api_v1_internal_sample_data__sample_data_id___get
    intent: Get internal sample data
    question: What are the details of an internal sample data record?
  - id: update_sample_data_api_v1_internal_sample_data__sample_data_id___put
    intent: Update internal sample data
    question: How do I rename or deactivate internal sample data?
  - id: delete_sample_data_api_v1_internal_sample_data__sample_data_id___delete
    intent: Delete internal sample data
    question: How do I remove an internal sample data record?
  - id: get_ext_sample_data_internal_api_v1_internal_sample_data_ext__sample_data_id___get
    intent: Get external sample data
    question: What does the external sample data endpoint return for a record?
  - id: get_sample_data_public_api_v1_public_sample_data__sample_data_id___get
    intent: Get public sample data
    question: Can I read a public sample data record by id?
  - id: get_samples_data_public_api_v1_public_sample_data__get
    intent: List public sample data
    question: Which public sample data records are available?
  phrasing_ops: 8
  slug: algoseek-sample-data-api
artifact_total: 76
collections:
- collection_type: open
  name: metadata-api AWSAccount API
  slug: open-algoseek-awsaccount-api
- collection_type: open
  name: metadata-api AWSAccount AWSResourceType API
  slug: open-algoseek-awsresourcetype-api
- collection_type: open
  name: metadata-api AWSAccount BucketGroup API
  slug: open-algoseek-bucketgroup-api
- collection_type: open
  name: metadata-api AWSAccount BucketMonitoring API
  slug: open-algoseek-bucketmonitoring-api
- collection_type: open
  name: metadata-api AWSAccount BucketSource API
  slug: open-algoseek-bucketsource-api
- collection_type: open
  name: metadata-api AWSAccount BucketUpdate API
  slug: open-algoseek-bucketupdate-api
- collection_type: open
  name: metadata-api AWSAccount CloudStorage API
  slug: open-algoseek-cloudstorage-api
- collection_type: open
  name: metadata-api AWSAccount CSVColumn API
  slug: open-algoseek-csvcolumn-api
- collection_type: open
  name: metadata-api AWSAccount DatabaseObject API
  slug: open-algoseek-databaseobject-api
- collection_type: open
  name: metadata-api AWSAccount DatabaseTable API
  slug: open-algoseek-databasetable-api
- collection_type: open
  name: metadata-api AWSAccount DataClass API
  slug: open-algoseek-dataclass-api
- collection_type: open
  name: metadata-api AWSAccount DataFormat API
  slug: open-algoseek-dataformat-api
- collection_type: open
  name: metadata-api AWSAccount DataGroup API
  slug: open-algoseek-datagroup-api
- collection_type: open
  name: metadata-api AWSAccount DataGroupPricing API
  slug: open-algoseek-datagrouppricing-api
- collection_type: open
  name: metadata-api AWSAccount Dataset API
  slug: open-algoseek-dataset-api
- collection_type: open
  name: metadata-api AWSAccount DatasetChange API
  slug: open-algoseek-datasetchange-api
- collection_type: open
  name: metadata-api AWSAccount DataType API
  slug: open-algoseek-datatype-api
- collection_type: open
  name: metadata-api AWSAccount DBObjectType API
  slug: open-algoseek-dbobjecttype-api
- collection_type: open
  name: metadata-api AWSAccount DeliveryMethod API
  slug: open-algoseek-deliverymethod-api
- collection_type: open
  name: metadata-api AWSAccount Documentation API
  slug: open-algoseek-documentation-api
- collection_type: open
  name: metadata-api AWSAccount Healthcheck API
  slug: open-algoseek-healthcheck-api
- collection_type: open
  name: metadata-api AWSAccount Identity API
  slug: open-algoseek-identity-api
- collection_type: open
  name: metadata-api AWSAccount Login API
  slug: open-algoseek-login-api
- collection_type: open
  name: metadata-api AWSAccount Person API
  slug: open-algoseek-person-api
- collection_type: open
  name: metadata-api AWSAccount Region API
  slug: open-algoseek-region-api
- collection_type: open
  name: metadata-api AWSAccount S3Object API
  slug: open-algoseek-s3object-api
- collection_type: open
  name: metadata-api AWSAccount SampleData API
  slug: open-algoseek-sampledata-api
- collection_type: open
  name: metadata-api AWSAccount SQLColumn API
  slug: open-algoseek-sqlcolumn-api
- collection_type: open
  name: metadata-api AWSAccount Status API
  slug: open-algoseek-status-api
- collection_type: open
  name: metadata-api AWSAccount StorageType API
  slug: open-algoseek-storagetype-api
- collection_type: open
  name: metadata-api AWSAccount TimeGranularity API
  slug: open-algoseek-timegranularity-api
- collection_type: open
  name: metadata-api AWSAccount TTLPeriodType API
  slug: open-algoseek-ttlperiodtype-api
- collection_type: open
  name: metadata-api AWSAccount Vendor API
  slug: open-algoseek-vendor-api
common:
- group: commercial
  href: https://artifacts.apis.io/algoseek/plans/algoseek-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/algoseek-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://algoseek.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://algoseek.com/feed/
- group: other
  href: https://artifacts.apis.io/algoseek/overlays/algoseek-cloudstorage-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/algoseek-cloudstorage-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/algoseek/overlays/algoseek-healthcheck-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/algoseek-healthcheck-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/algoseek/overlays/algoseek-sampledata-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/algoseek-sampledata-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/algoseek/capabilities/algoseek-capability-edges.yml
  title: AlgoSeek Business Capability Map
  type: CapabilityMap
  url: capabilities/algoseek-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/algoseek/security/algoseek-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/algoseek-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/algoseek/authentication/algoseek-authentication.yml
  title: ''
  type: Authentication
  url: authentication/algoseek-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://algoseek.com/
- group: start
  title: ''
  type: Portal
  url: https://console.algoseek.com/
- group: docs
  title: ''
  type: Documentation
  url: https://algoseek-connector.readthedocs.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/algoseekgit
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/algoseek
- group: company
  title: ''
  type: Blog
  url: https://algoseek.com/blog
- group: commercial
  title: ''
  type: Plans
  url: https://algoseek.com/financial-data/packages
- group: start
  title: ''
  type: SignUp
  url: https://console.algoseek.com/auth/register
- group: operate
  title: ''
  type: Support
  url: https://algoseek.com/contact-us
- group: build
  href: https://artifacts.apis.io/algoseek/packages/algoseek-packages.yml
  title: ''
  type: Packages
  url: packages/algoseek-packages.yml
- group: build
  href: https://artifacts.apis.io/algoseek/packages/algoseek-packages.yml
  title: ''
  type: SDKs
  url: packages/algoseek-packages.yml
- group: agent
  href: https://artifacts.apis.io/algoseek/mcp/algoseek-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/algoseek-mcp.yml
- group: agent
  href: https://artifacts.apis.io/algoseek/llms/algoseek-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/algoseek-llms.txt
- group: design
  href: https://artifacts.apis.io/algoseek/conformance/algoseek-conformance.yml
  title: ''
  type: Conformance
  url: conformance/algoseek-conformance.yml
- group: design
  href: https://artifacts.apis.io/algoseek/errors/algoseek-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/algoseek-problem-types.yml
- group: design
  href: https://artifacts.apis.io/algoseek/lifecycle/algoseek-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/algoseek-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/algoseek/conventions/algoseek-conventions.yml
  title: ''
  type: Conventions
  url: conventions/algoseek-conventions.yml
- group: operate
  href: https://artifacts.apis.io/algoseek/changelog/algoseek-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/algoseek-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/algoseekgit/algoseek-connector/blob/master/CHANGELOG.md
- group: design
  href: https://artifacts.apis.io/algoseek/components/algoseek-components.yml
  title: ''
  type: Components
  url: components/algoseek-components.yml
- group: design
  href: https://artifacts.apis.io/algoseek/data-model/algoseek-data-model.yml
  title: ''
  type: DataModel
  url: data-model/algoseek-data-model.yml
- group: agent
  href: https://artifacts.apis.io/algoseek/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://algoseek.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://algoseek.com/privacy-cookies
- group: docs
  title: ''
  type: APIReference
  url: https://metadata-services.algoseek.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://algoseek-connector.readthedocs.io/en/latest/algoseek_connector/tutorials.html
- group: commercial
  href: https://artifacts.apis.io/algoseek/terms/algoseek-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/algoseek-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/algoseek/privacy/algoseek-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/algoseek-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/algoseek/ai-preferences/algoseek-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/algoseek-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/algoseek/data-license/algoseek-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/algoseek-data-license.yml
created: '2026-07-21'
description: AlgoSeek, LLC is a New York-based financial market data vendor (spun off from a trading fund) selling historical intraday US market data - equities, ETFs, equity options with Greeks and IV, futures, futures options, and reference data (security masters, adjustment factors, IPOs, index components) - plus real-time feeds. Delivery is data-platform-first rather than API-first, through S3 flat-file buckets, the ArdaDB managed ClickHouse cloud database queried via the open-source algoseek-connector Python library, ultra-low-latency real-time feeds via colocated MultiCast/TCP, and a REST Metadata Services API with a public OpenAPI/Swagger surface. Sales-led commercially, with a customer console at console.algoseek.com.
finops:
- has_sources: true
  method: derived
  name: AlgoSeek Finops
  primary_unit: feed
  service_category: ''
  slug: algoseek-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/algoseek.png
layout: provider
modified: '2026-10-06'
name: AlgoSeek
nav: Providers
network: true
overview: 'AlgoSeek publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including AWSAccount API, AWSResourceType API, BucketGroup API, and 31 more. Tagged areas include Finance, Market Data, Stocks, Options, and Futures.


  The AlgoSeek catalog on APIs.io includes 1 Spectral governance ruleset.


  AlgoSeek''s developer surface includes engineering blog, authentication, developer portal, documentation, signup flow, support, changelog, and 32 more developer resources.'
plans:
- name: AlgoSeek Plans Pricing
  plan_count: 23
  slug: algoseek-plans-pricing
- name: AlgoSeek Price Estimates
  plan_count: 0
  slug: algoseek-price-estimates
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: AlgoSeek API Rules
  rule_count: 47
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 10
  slug: algoseek-rules
score:
  band: developing
  composite: 49.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 20.6
      score: 23.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.76
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 57.1
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 49.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 33
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/algoseek/algoseek-2026-07-22T202132.png
security:
- kind: authentication
  name: AlgoSeek Authentication
  slug: algoseek-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: AlgoSeek Domain Security
  slug: algoseek-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Authenticate and list AlgoSeek datasets
  slug: algoseek-authenticate-and-list-datasets
  url: https://artifacts.apis.io/algoseek/skills/algoseek-authenticate-and-list-datasets.md
- name: Browse data groups, pricing, and documentation
  slug: algoseek-browse-data-catalog
  url: https://artifacts.apis.io/algoseek/skills/algoseek-browse-data-catalog.md
- name: Resolve where a dataset lives (S3 and ArdaDB)
  slug: algoseek-resolve-dataset-storage
  url: https://artifacts.apis.io/algoseek/skills/algoseek-resolve-dataset-storage.md
slug: algoseek
tags:
- Finance
- Market Data
- Stocks
- Options
- Futures
- Tick Data
- Reference Data
- Real-Time
- Trading
website: https://algoseek.com/
---
