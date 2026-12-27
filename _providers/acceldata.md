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
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 74
  human_in_the_loop: 0
  name: Acceldata Agentic Access
  operation_count: 149
  slug: acceldata-agentic-access
  summary_line: 149 operations · 74 acting
api_count: 3
apis:
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: Monitor and manage data quality and pipeline alerts
  name: Acceldata Alerts API
  phrasing_intents:
  - id: listAlerts
    intent: List data quality and pipeline alerts
    question: Which data quality or pipeline alerts are open right now?
  - id: acknowledgeAlert
    intent: Acknowledge an active alert
    question: How do I mark an active alert as acknowledged?
  phrasing_ops: 2
  slug: acceldata-alerts-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: Manage data quality rules and monitoring policies
  name: Acceldata Data Quality Rules API
  phrasing_intents:
  - id: getDataQualityRule
    intent: Get a data quality rule by ID or name
    question: How do I look up a data quality rule by its name?
  - id: triggerDataQualityExecution
    intent: Run a data quality rule now
    question: How do I trigger a data quality rule immediately instead of waiting for its schedule?
  - id: getDataQualityExecutions
    intent: List executions of a data quality rule
    question: Which runs of a data quality rule succeeded or failed?
  - id: updateDataQualityRule
    intent: Update a data quality rule
    question: How do I rename or disable a data quality rule?
  - id: deleteDataQualityRule
    intent: Archive a data quality rule
    question: How do I archive a data quality rule I no longer use?
  - id: unarchiveDataQualityRule
    intent: Restore an archived data quality rule
    question: How do I bring back a data quality rule that was archived?
  - id: setDataQualitySchedule
    intent: Turn a data quality rule's schedule on or off
    question: How do I pause a scheduled data quality rule?
  - id: getDataQualityItems
    intent: List items in a data quality rule
    question: What checks are configured in a data quality rule?
  phrasing_ops: 22
  slug: acceldata-data-quality-rules-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: Manage and query dataset metadata and quality metrics
  name: Acceldata Datasets API
  phrasing_intents:
  - id: listDatasets
    intent: List datasets with quality scores
    question: Which datasets have the lowest data quality scores?
  phrasing_ops: 1
  slug: acceldata-datasets-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: Query data lineage and impact analysis
  name: Acceldata Lineage API
  phrasing_intents:
  - id: getDatasetLineage
    intent: Get a dataset's data lineage
    question: Which upstream sources feed a given dataset?
  phrasing_ops: 1
  slug: acceldata-lineage-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: Monitor data pipeline job execution and health
  name: Acceldata Pipeline Jobs API
  phrasing_intents:
  - id: listPipelineJobs
    intent: List monitored data pipeline jobs
    question: Which data pipeline jobs are currently failing?
  phrasing_ops: 1
  slug: acceldata-pipeline-jobs-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: Manage roles and permissions
  name: Acceldata Roles API
  phrasing_intents:
  - id: listRoles
    intent: List roles and permissions
    question: Which roles and permissions are defined in the platform?
  phrasing_ops: 1
  slug: acceldata-roles-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: Manage users and user invitations
  name: Acceldata Users API
  phrasing_intents:
  - id: listUsers
    intent: List users in the organization
    question: Who are the users in my Acceldata organization?
  phrasing_ops: 1
  slug: acceldata-users-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: List and revoke API keys belonging to individual users or across the realm. API keys authenticate programmatic requests made on behalf of a user.
  name: Acceldata API Keys API
  phrasing_intents:
  - id: getUserApiKeys
    intent: List a user's API keys
    question: Which API keys does a particular user have?
  - id: getAllApiKeys
    intent: List all API keys in the tenant
    question: What API keys exist across the whole tenant?
  - id: deleteApiKey
    intent: Revoke an API key
    question: How do I revoke an API key that leaked?
  phrasing_ops: 3
  slug: acceldata-api-keys-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: The Asset Activity API from Acceldata — 2 operation(s) for asset activity.
  name: Acceldata Asset Activity API
  phrasing_intents:
  - id: getAssetActivity
    intent: Get upvote and downvote counts for an asset
    question: How many upvotes and downvotes has a catalog asset received?
  - id: getAssetComments
    intent: List comments on a catalog asset
    question: What comments have been left on a catalog asset?
  phrasing_ops: 2
  slug: acceldata-asset-activity-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: The Asset Configuration API from Acceldata — 1 operation(s) for asset configuration.
  name: Acceldata Asset Configuration API
  phrasing_intents:
  - id: getIncrementalStrategies
    intent: Get an asset's incremental strategies
    question: What incremental strategies are configured for an asset?
  phrasing_ops: 1
  slug: acceldata-asset-configuration-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: The Asset Metadata API from Acceldata — 1 operation(s) for asset metadata.
  name: Acceldata Asset Metadata API
  phrasing_intents:
  - id: getAssetMetadata
    intent: Get metadata for a catalog asset
    question: What data type and description does a column in my table have?
  phrasing_ops: 1
  slug: acceldata-asset-metadata-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: The Asset Sampling API from Acceldata — 2 operation(s) for asset sampling.
  name: Acceldata Asset Sampling API
  phrasing_intents:
  - id: requestAssetSampleAsync
    intent: Request a sample of an asset's data
    question: How do I get a sample of a table's rows when I don't know its schema yet?
  - id: getAssetSampleResult
    intent: Get an asset sample request's result
    question: Is my asset sample ready yet?
  phrasing_ops: 2
  slug: acceldata-asset-sampling-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: The Asset Tags & Labels API from Acceldata — 4 operation(s) for asset tags & labels.
  name: Acceldata Asset Tags & Labels API
  phrasing_intents:
  - id: getAssetTagsById
    intent: List tags on an asset
    question: Which tags are attached to a given asset?
  - id: addAssetTag
    intent: Add a tag to an asset
    question: How do I tag an asset with a new tag name?
  - id: deleteAssetTag
    intent: Remove a tag from an asset
    question: How do I untag an asset?
  - id: updateAssetLabels
    intent: Set or update an asset's labels
    question: How do I set labels on an asset?
  - id: getAssetLabels
    intent: List labels on an asset
    question: What labels are set on an asset?
  phrasing_ops: 5
  slug: acceldata-asset-tags-labels-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: The Asset Types API from Acceldata — 1 operation(s) for asset types.
  name: Acceldata Asset Types API
  phrasing_intents:
  - id: listAssetTypes
    intent: List supported asset types
    question: What asset types does the data catalog support?
  phrasing_ops: 1
  slug: acceldata-asset-types-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: The Asset UDF Variables API from Acceldata — 2 operation(s) for asset udf variables.
  name: Acceldata Asset UDF Variables API
  phrasing_intents:
  - id: createAssetUdfVariable
    intent: Add a user-defined variable to an asset
    question: How do I attach a custom field to a data asset?
  - id: getAssetUdfVariables
    intent: List an asset's user-defined variables
    question: Which user-defined fields are set on a data asset?
  - id: updateAssetUdfVariable
    intent: Update a user-defined variable on an asset
    question: How do I change the value of a user-defined field on an asset?
  - id: deleteAssetUdfVariable
    intent: Delete a user-defined variable from an asset
    question: How do I remove a custom field from a data asset?
  - id: getAssetUdfVariable
    intent: Get one UDF variable on an asset
    question: What value is stored in a specific user-defined field on an asset?
  phrasing_ops: 5
  slug: acceldata-asset-udf-variables-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: The Asset Watch API from Acceldata — 2 operation(s) for asset watch.
  name: Acceldata Asset Watch API
  phrasing_intents:
  - id: watchAsset
    intent: Watch an asset by ID
    question: How do I get notified when a catalog asset changes?
  - id: unwatchAsset
    intent: Stop watching an asset by ID
    question: How do I stop getting change notifications for an asset?
  - id: watchAssetByUid
    intent: Watch an asset by UID
    question: Can I watch a catalog asset using its unique identifier?
  - id: unwatchAssetByUid
    intent: Stop watching an asset by UID
    question: How do I stop notifications for an asset when I only have its UID?
  phrasing_ops: 4
  slug: acceldata-asset-watch-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: Assign and remove client (platform) roles for a user. Client roles determine which platform-wide actions a user can perform, independent of any domain-scoped access.
  name: Acceldata Client Roles API
  phrasing_intents:
  - id: assignClientRoles
    intent: Assign client roles to a user
    question: How do I give a user client-level roles?
  - id: removeAssignedClientRoles
    intent: Remove client roles from a user
    question: How do I take client roles away from a user?
  phrasing_ops: 2
  slug: acceldata-client-roles-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: The Custom Assets API from Acceldata — 1 operation(s) for custom assets.
  name: Acceldata Custom Assets API
  phrasing_intents:
  - id: updateSqlView
    intent: Update a SQL view custom asset
    question: How do I change the query behind an existing SQL view?
  - id: deleteSqlView
    intent: Delete a SQL view custom asset
    question: How do I delete a custom SQL view asset?
  - id: getSqlView
    intent: Get a SQL view custom asset
    question: How do I read the SQL query behind a custom SQL view asset?
  phrasing_ops: 3
  slug: acceldata-custom-assets-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: The Data Cadence Rules API from Acceldata — 3 operation(s) for data cadence rules.
  name: Acceldata Data Cadence Rules API
  phrasing_intents:
  - id: getDataCadenceRule
    intent: Get a data cadence rule
    question: How do I look up a data freshness rule by name?
  - id: getDataCadenceExecutionResult
    intent: Get a data cadence execution result
    question: What did a data freshness policy execution return?
  - id: getDataCadenceByAsset
    intent: Get the data cadence rule for an asset
    question: Which data freshness rule is set on a given asset?
  phrasing_ops: 3
  slug: acceldata-data-cadence-rules-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: The Data Drift Rules API from Acceldata — 8 operation(s) for data drift rules.
  name: Acceldata Data Drift Rules API
  phrasing_intents:
  - id: createDataDriftRule
    intent: Create a data drift rule
    question: How do I set up a rule that flags when a table's data drifts over time?
  - id: getDataDriftRule
    intent: Get a data drift rule by ID or name
    question: How do I look up a data drift rule by its numeric ID?
  - id: updateDataDriftRule
    intent: Update a data drift rule by its numeric ID
    question: Can I turn a data drift rule on or off using its numeric ID?
  - id: deleteDataDriftRule
    intent: Delete a data drift rule by ID
    question: How do I archive a data drift rule by its numeric ID?
  - id: getDataDriftExecutions
    intent: List executions of a data drift rule
    question: What has a data drift rule executed so far?
  - id: getDataDriftExecutionDetail
    intent: Get a data drift execution
    question: How do I see the details of one data drift execution?
  - id: getDataDriftExecutionResult
    intent: Get the result of a data drift execution
    question: Where do I see the summary and history of a data drift run?
  - id: updateDataDriftByName
    intent: Update a data drift rule by its policy name
    question: Can I change the thresholds of a data drift policy using its policy name?
  phrasing_ops: 11
  slug: acceldata-data-drift-rules-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: Create, retrieve, update, and delete user groups, and view the roles available to a group. Groups let administrators assign roles and permissions to multiple users at once instead of managing them ind
  name: Acceldata Group Management API
  phrasing_intents:
  - id: listGroupsSummary
    intent: List user groups (summary)
    question: Which user groups exist in my tenant?
  - id: getGroupsMetadata
    intent: Get display names for groups
    question: What display names do these group IDs have?
  - id: createGroup
    intent: Create a user group and assign it roles and members
    question: How do I create a user group with roles and domain role mappings?
  - id: listGroups
    intent: List all user groups with details
    question: What are all the user groups in my tenant?
  - id: updateGroup
    intent: Update a user group
    question: How do I add users or roles to an existing group?
  - id: deleteGroup
    intent: Delete a user group
    question: How do I delete a user group?
  - id: getGroup
    intent: Get a user group's details
    question: What roles and members does a user group have?
  - id: getGroupAvailableRoles
    intent: List roles assignable to a group
    question: Which client roles can I assign to a group?
  phrasing_ops: 8
  slug: acceldata-group-management-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: The Profile Anomaly Rules API from Acceldata — 5 operation(s) for profile anomaly rules.
  name: Acceldata Profile Anomaly Rules API
  phrasing_intents:
  - id: getProfileAnomalyRule
    intent: Get a profile anomaly rule
    question: How do I look up a data anomaly detection rule by name?
  - id: updateProfileAnomalyRule
    intent: Update a profile anomaly rule
    question: How do I change the thresholds of an existing data anomaly rule?
  - id: createProfileAnomaly
    intent: Create a profile anomaly rule
    question: How do I detect anomalies in a column's values with a new rule?
  - id: getProfileAnomalyByAsset
    intent: Get the anomaly rule for an asset
    question: Which profile anomaly rule is attached to a given asset?
  - id: getProfileAnomalyExecutionResult
    intent: Get a profile anomaly execution result
    question: What did a profile anomaly execution find when it ran?
  phrasing_ops: 5
  slug: acceldata-profile-anomaly-rules-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: Self-service account operations, such as triggering a forgot-password email for a user.
  name: Acceldata Profile Update API
  phrasing_intents:
  - id: forgotPassword
    intent: Send a password reset email
    question: How do I trigger a password reset email for a user?
  phrasing_ops: 1
  slug: acceldata-profile-update-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: The Reconciliation Rules API from Acceldata — 12 operation(s) for reconciliation rules.
  name: Acceldata Reconciliation Rules API
  phrasing_intents:
  - id: getReconciliationRule
    intent: Get a reconciliation rule
    question: How do I look up a reconciliation rule by its ID or name?
  - id: triggerReconciliationExecution
    intent: Run a reconciliation rule now
    question: How do I trigger a reconciliation rule immediately instead of waiting for its schedule?
  - id: getReconciliationExecutions
    intent: List a reconciliation rule's executions
    question: What has a reconciliation rule executed so far?
  - id: updateReconciliationRule
    intent: Update a reconciliation rule
    question: How do I change the threshold or column mappings of an existing reconciliation rule?
  - id: deleteReconciliationRule
    intent: Archive a reconciliation rule
    question: How do I archive a reconciliation rule I no longer use?
  - id: unarchiveReconciliationRule
    intent: Restore an archived reconciliation rule
    question: How do I restore a reconciliation rule that was archived?
  - id: setReconciliationSchedule
    intent: Schedule or pause a reconciliation rule
    question: How do I turn a reconciliation rule's schedule on or off?
  - id: getReconciliationExecutionDetail
    intent: Get a reconciliation execution
    question: How do I see the details of one reconciliation execution?
  phrasing_ops: 18
  slug: acceldata-reconciliation-rules-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: The Reference Assets API from Acceldata — 1 operation(s) for reference assets.
  name: Acceldata Reference Assets API
  phrasing_intents:
  - id: getInferredMetadataByAssetId
    intent: Get inferred metadata for an asset
    question: What column and schema metadata does ADOC infer for a reference asset?
  phrasing_ops: 1
  slug: acceldata-reference-assets-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: Retrieve the client roles currently assigned to a user.
  name: Acceldata Role Mapping API
  phrasing_intents:
  - id: getAssignedClientRoles
    intent: List client roles assigned to a user
    question: Which client roles are assigned to a particular user?
  phrasing_ops: 1
  slug: acceldata-role-mapping-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: The Rule Configuration API from Acceldata — 2 operation(s) for rule configuration.
  name: Acceldata Rule Configuration API
  phrasing_intents:
  - id: getRuleConfiguration
    intent: Get a policy's result storage location
    question: Where are the results and summaries of a data quality policy stored?
  - id: getRuleConfigurationByName
    intent: Get a quality rule's persistence config
    question: Where does a data quality policy write its results?
  phrasing_ops: 2
  slug: acceldata-rule-configuration-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: The Rule Tags API from Acceldata — 1 operation(s) for rule tags.
  name: Acceldata Rule Tags API
  phrasing_intents:
  - id: addRuleTag
    intent: Add a tag to a rule
    question: How do I tag a data quality rule so I can group it later?
  phrasing_ops: 1
  slug: acceldata-rule-tags-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: The Rules API from Acceldata — 2 operation(s) for rules.
  name: Acceldata Rules API
  phrasing_intents:
  - id: setRuleSchedule
    intent: Turn a policy on or off
    question: How do I pause a data quality policy without deleting it?
  - id: listRuleExecutions
    intent: List policy executions across all rule types
    question: Which data quality checks failed in the last run?
  phrasing_ops: 2
  slug: acceldata-rules-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: The Schema Drift Rules API from Acceldata — 6 operation(s) for schema drift rules.
  name: Acceldata Schema Drift Rules API
  phrasing_intents:
  - id: createSchemaDriftRule
    intent: Create a schema drift rule
    question: Can I get a rule to alert when a table's schema changes?
  - id: updateSchemaDriftRule
    intent: Update a schema drift rule by its numeric ID
    question: How do I turn off an existing schema drift rule using its ID?
  - id: deleteSchemaDriftRule
    intent: Delete a schema drift rule
    question: How do I archive a schema drift policy?
  - id: getSchemaDriftRule
    intent: Get a schema drift rule
    question: What table and notification settings does a schema drift rule use?
  - id: getSchemaDriftExecutions
    intent: List executions of a schema drift rule
    question: When did a schema drift rule last run?
  - id: getSchemaDriftExecutionResult
    intent: Get a schema drift execution result
    question: What did a schema drift execution find?
  - id: updateSchemaDriftByName
    intent: Update a schema drift rule by its name
    question: Can I change a schema drift policy when I only know its name?
  - id: deleteSchemaDriftByName
    intent: Delete a schema drift rule by its name
    question: How do I remove a schema drift policy when I only know its name?
  phrasing_ops: 10
  slug: acceldata-schema-drift-rules-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: 'Create, retrieve, update, and manage service users — non-human identities used for automated access and system-to-system integrations in place of personal user API keys. Includes assigning roles to a '
  name: Acceldata Service Users API
  phrasing_intents:
  - id: createServiceUser
    intent: Create a service user
    question: How do I create a service user for an automated client?
  - id: listServiceUsers
    intent: List service users
    question: Which service users exist in my tenant?
  - id: updateServiceUser
    intent: Enable or disable a service user
    question: How do I disable a service user that is no longer used?
  - id: getServiceUser
    intent: Get a service user
    question: What roles and status does a particular service user have?
  - id: addServiceUserRoles
    intent: Assign roles to a service user
    question: How do I give a service user feature roles?
  - id: removeServiceUserRoles
    intent: Remove roles from a service user
    question: How do I take a role away from a service user?
  - id: createServiceUserApiKey
    intent: Create an API key for a service user
    question: How do I generate an API key for a service user?
  - id: deleteServiceUserApiKey
    intent: Revoke a service user's API key
    question: How do I revoke an API key a service user no longer needs?
  phrasing_ops: 8
  slug: acceldata-service-users-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: Unified tag association endpoints (associate tags with, and read tags for, catalog entities)
  name: Acceldata Tag Associations API
  phrasing_intents:
  - id: associateTags
    intent: Associate unified tags with an entity
    question: How do I tag an asset or policy with unified tags?
  - id: getTagsForEntity
    intent: List unified tags on an entity
    question: What unified tags are attached to an asset or policy?
  phrasing_ops: 2
  slug: acceldata-tag-associations-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: Create tag keys, add values to a key, and search across tag key/value pairs.
  name: Acceldata Tags API
  phrasing_intents:
  - id: PublicTagService_CreateTag
    intent: Create a tag key
    question: How do I create a new tag key for governance or user tags?
  - id: PublicTagService_AddValuesToKey
    intent: Add values to an existing tag key
    question: How do I add new values to a tag key I already have?
  - id: PublicTagService_SearchKeyValues
    intent: Search tag key and value pairs
    question: Which tag keys and values match a given value?
  phrasing_ops: 3
  slug: acceldata-tags-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: The UDF Templates API from Acceldata — 2 operation(s) for udf templates.
  name: Acceldata UDF Templates API
  phrasing_intents:
  - id: createUdfTemplate
    intent: Create a UDF template
    question: How do I define a reusable user-defined function template with code and variables?
  - id: listUdfTemplates
    intent: List user-defined function templates
    question: Which user-defined function templates are available for my data catalog?
  - id: updateUdfTemplate
    intent: Update a UDF template's code
    question: How do I change the code of an existing UDF template?
  - id: deleteUdfTemplate
    intent: Delete a user-defined function template
    question: How do I remove a user-defined function template I no longer use?
  - id: getUdfTemplate
    intent: Get a user-defined function template
    question: What code and type does a specific UDF template have?
  phrasing_ops: 5
  slug: acceldata-udf-templates-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: The UDF Validation API from Acceldata — 2 operation(s) for udf validation.
  name: Acceldata UDF Validation API
  phrasing_intents:
  - id: validateUdfTemplateAsync
    intent: Validate a UDF template against an asset or test data
    question: How do I check that a user-defined function template is valid before saving it?
  - id: getUdfValidationResult
    intent: Get the result of a UDF template validation
    question: Has the UDF template validation I started finished yet?
  phrasing_ops: 2
  slug: acceldata-udf-validation-api
- baseURL: https://api.acceldata.app/v1
  baseurl_source: declared
  description: Create, retrieve, update, and remove users, and manage their group memberships. Users provisioned through SCIM are synced from the identity provider and have restricted edit and delete operations.
  name: Acceldata User Management API
  phrasing_intents:
  - id: listUsers
    intent: List users in the tenant
    question: Which users exist in my Acceldata tenant?
  - id: getUserCount
    intent: Count users in the tenant
    question: How many users are in my tenant?
  - id: updateUser
    intent: Update a user's details
    question: How do I change a user's email or password?
  - id: getUser
    intent: Get a user's details
    question: What are the details of a specific user?
  - id: removeUser
    intent: Remove a user from the tenant
    question: How do I disable and remove a user?
  - id: assignUserGroups
    intent: Assign groups to a user
    question: How do I put a user into a group?
  - id: removeUserGroups
    intent: Remove groups from a user
    question: How do I take a user out of a group?
  - id: getUserGroupsByUserId
    intent: List groups a user belongs to
    question: Which groups does a user belong to?
  phrasing_ops: 8
  slug: acceldata-user-management-api
arazzos:
- description: List organization users and the platform roles so access can be reviewed against defined permissions.
  name: Acceldata Access Review
  slug: acceldata-access-review-workflow
- description: Resolve a dataset, create a data quality rule on it, and confirm the rule is registered.
  name: Acceldata Create and Verify Data Quality Rule
  slug: acceldata-create-and-verify-rule-workflow
- description: List open critical alerts and acknowledge the first one when any are present.
  name: Acceldata Critical Alert Sweep
  slug: acceldata-critical-alert-sweep-workflow
- description: Resolve a dataset, list its data quality rules, and map its lineage for impact analysis.
  name: Acceldata Dataset Quality Audit
  slug: acceldata-dataset-quality-audit-workflow
- description: Resolve a dataset, review its existing rules, create a new rule, and map downstream impact.
  name: Acceldata Onboard Rule With Impact
  slug: acceldata-onboard-rule-with-impact-workflow
- description: Find failed pipeline jobs, pull related critical alerts, and acknowledge the first one.
  name: Acceldata Pipeline Failure Investigation
  slug: acceldata-pipeline-failure-investigation-workflow
- description: Resolve a dataset, pull its open alerts, and acknowledge the most severe one.
  name: Acceldata Triage Dataset Alerts
  slug: acceldata-triage-dataset-alerts-workflow
artifact_total: 198
collections:
- collection_type: postman
  name: Acceldata - Data Observability Cloud API
  slug: postman-acceldata-adoc-api
- collection_type: open
  name: Acceldata - Data Observability Cloud Alerts API
  slug: open-acceldata-alerts-api
- collection_type: open
  name: Acceldata - Data Observability Cloud Alerts Data Quality Rules API
  slug: open-acceldata-data-quality-rules-api
- collection_type: open
  name: Acceldata - Data Observability Cloud Alerts Datasets API
  slug: open-acceldata-datasets-api
- collection_type: open
  name: Acceldata - Data Observability Cloud Alerts Lineage API
  slug: open-acceldata-lineage-api
- collection_type: open
  name: Acceldata - Data Observability Cloud Alerts Pipeline Jobs API
  slug: open-acceldata-pipeline-jobs-api
- collection_type: open
  name: Acceldata - Data Observability Cloud Alerts Roles API
  slug: open-acceldata-roles-api
- collection_type: open
  name: Acceldata - Data Observability Cloud Alerts Users API
  slug: open-acceldata-users-api
common:
- group: other
  href: https://artifacts.apis.io/acceldata/overlays/acceldata-catalog-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/acceldata-catalog-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/acceldata/skills/acceldata-create-and-run-data-quality-policy.md
  title: ''
  type: AgentSkill
  url: skills/acceldata-create-and-run-data-quality-policy.md
- group: agent
  href: https://artifacts.apis.io/acceldata/skills/acceldata-discover-and-tag-assets.md
  title: ''
  type: AgentSkill
  url: skills/acceldata-discover-and-tag-assets.md
- group: other
  href: https://artifacts.apis.io/acceldata/overlays/acceldata-administration-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/acceldata-administration-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/acceldata/skills/acceldata-provision-service-user-and-api-key.md
  title: ''
  type: AgentSkill
  url: skills/acceldata-provision-service-user-and-api-key.md
- group: other
  href: https://artifacts.apis.io/acceldata/overlays/acceldata-tags-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/acceldata-tags-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/acceldata/agentic-access/acceldata-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/acceldata-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/acceldata/security/acceldata-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/acceldata-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/acceldata/security/acceldata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acceldata-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/acceldata/authentication/acceldata-authentication.yml
  title: ''
  type: Authentication
  url: authentication/acceldata-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/acceldata/overview
- group: design
  href: https://artifacts.apis.io/acceldata/arazzo/acceldata-access-review-workflow.yml
  title: Acceldata Access Review
  type: Arazzo
  url: arazzo/acceldata-access-review-workflow.yml
- group: design
  href: https://artifacts.apis.io/acceldata/arazzo/acceldata-create-and-verify-rule-workflow.yml
  title: Acceldata Create and Verify Data Quality Rule
  type: Arazzo
  url: arazzo/acceldata-create-and-verify-rule-workflow.yml
- group: design
  href: https://artifacts.apis.io/acceldata/arazzo/acceldata-critical-alert-sweep-workflow.yml
  title: Acceldata Critical Alert Sweep
  type: Arazzo
  url: arazzo/acceldata-critical-alert-sweep-workflow.yml
- group: design
  href: https://artifacts.apis.io/acceldata/arazzo/acceldata-dataset-quality-audit-workflow.yml
  title: Acceldata Dataset Quality Audit
  type: Arazzo
  url: arazzo/acceldata-dataset-quality-audit-workflow.yml
- group: design
  href: https://artifacts.apis.io/acceldata/arazzo/acceldata-onboard-rule-with-impact-workflow.yml
  title: Acceldata Onboard Rule With Impact
  type: Arazzo
  url: arazzo/acceldata-onboard-rule-with-impact-workflow.yml
- group: design
  href: https://artifacts.apis.io/acceldata/arazzo/acceldata-pipeline-failure-investigation-workflow.yml
  title: Acceldata Pipeline Failure Investigation
  type: Arazzo
  url: arazzo/acceldata-pipeline-failure-investigation-workflow.yml
- group: design
  href: https://artifacts.apis.io/acceldata/arazzo/acceldata-triage-dataset-alerts-workflow.yml
  title: Acceldata Triage Dataset Alerts
  type: Arazzo
  url: arazzo/acceldata-triage-dataset-alerts-workflow.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/acceldata-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/acceldata
- group: company
  title: ''
  type: Website
  url: https://www.acceldata.io/
- group: start
  title: ''
  type: Portal
  url: https://accounts.acceldata.app/login
- group: docs
  title: ''
  type: Documentation
  url: https://docs.acceldata.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.acceldata.io/api/introduction
- group: commercial
  title: ''
  type: Pricing
  url: https://www.acceldata.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.acceldata.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.acceldata.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.acceldata.io/terms-of-use
- group: design
  href: https://artifacts.apis.io/acceldata/rules/acceldata-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/acceldata-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/acceldata/vocabulary/acceldata-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/acceldata-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/acceldata/json-ld/acceldata-adoc-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/acceldata-adoc-api-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://www.acceldata.io/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.acceldata.io/llms.txt
- group: build
  href: https://artifacts.apis.io/acceldata/packages/acceldata-packages.yml
  title: ''
  type: Packages
  url: packages/acceldata-packages.yml
- group: build
  href: https://artifacts.apis.io/acceldata/packages/acceldata-packages.yml
  title: ''
  type: SDKs
  url: packages/acceldata-packages.yml
- group: agent
  href: https://artifacts.apis.io/acceldata/well-known/acceldata-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/acceldata-well-known.yml
- group: agent
  href: https://artifacts.apis.io/acceldata/mcp/acceldata-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/acceldata-mcp.yml
- group: build
  href: https://artifacts.apis.io/acceldata/mcp/acceldata-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/acceldata-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/acceldata/llms/acceldata-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/acceldata-llms.txt
- group: design
  href: https://artifacts.apis.io/acceldata/conformance/acceldata-conformance.yml
  title: ''
  type: Conformance
  url: conformance/acceldata-conformance.yml
- group: auth
  href: https://artifacts.apis.io/acceldata/conformance/acceldata-conformance.yml
  title: ''
  type: Compliance
  url: conformance/acceldata-conformance.yml
- group: design
  href: https://artifacts.apis.io/acceldata/errors/acceldata-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/acceldata-problem-types.yml
- group: design
  href: https://artifacts.apis.io/acceldata/lifecycle/acceldata-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/acceldata-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/acceldata/lifecycle/acceldata-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/acceldata-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/acceldata/scopes/acceldata-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/acceldata-scopes.yml
- group: design
  href: https://artifacts.apis.io/acceldata/conventions/acceldata-conventions.yml
  title: ''
  type: Conventions
  url: conventions/acceldata-conventions.yml
- group: operate
  href: https://artifacts.apis.io/acceldata/changelog/acceldata-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/acceldata-changelog.yml
- group: build
  href: https://artifacts.apis.io/acceldata/cli/acceldata-cli.yml
  title: ''
  type: CLI
  url: cli/acceldata-cli.yml
- group: design
  href: https://artifacts.apis.io/acceldata/data-model/acceldata-data-model.yml
  title: ''
  type: DataModel
  url: data-model/acceldata-data-model.yml
- group: agent
  href: https://artifacts.apis.io/acceldata/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/acceldata/plans/acceldata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/acceldata-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/acceldata/rate-limits/acceldata-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/acceldata-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/acceldata/security/acceldata-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/acceldata-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/acceldata/security/acceldata-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/acceldata-vulnerability-disclosure.yml
- group: docs
  title: ''
  type: APIReference
  url: https://documentation.acceldata.io/api
- group: start
  title: ''
  type: SignUp
  url: https://www.acceldata.io/free-trial
- group: operate
  title: ''
  type: Support
  url: https://acceldatatechnology.my.site.com/s/login/
- group: commercial
  href: https://artifacts.apis.io/acceldata/finops/acceldata-finops.yml
  title: ''
  type: FinOps
  url: finops/acceldata-finops.yml
- group: commercial
  href: https://artifacts.apis.io/acceldata/terms/acceldata-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/acceldata-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/acceldata/privacy/acceldata-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/acceldata-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/acceldata/eligibility/acceldata-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/acceldata-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/acceldata/data-license/acceldata-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/acceldata-data-license.yml
created: '2025-02-24'
description: Acceldata is an agentic data management platform that helps enterprises monitor, govern, and optimize data across cloud, lakehouse, and hybrid environments. The platform combines AI-powered agents with data observability to proactively detect issues, trace root causes, and automate remediation workflows. Key products include ADM (Agentic Data Management), ADOC (Acceldata Data Observability Cloud), Pulse for Hadoop environments, and Agent Studio for building custom AI agents. It supports integrations with Snowflake, Databricks, AWS, GCP, Azure, and Hadoop.
examples:
- key_count: 2
  name: Adoc Api Acknowledge Alert Request Example
  slug: adoc-api-acknowledge-alert-request-example
- key_count: 9
  name: Adoc Api Alert Example
  slug: adoc-api-alert-example
- key_count: 4
  name: Adoc Api Alert List Example
  slug: adoc-api-alert-list-example
- key_count: 7
  name: Adoc Api Create Data Quality Rule Request Example
  slug: adoc-api-create-data-quality-rule-request-example
- key_count: 10
  name: Adoc Api Data Quality Rule Example
  slug: adoc-api-data-quality-rule-example
- key_count: 4
  name: Adoc Api Data Quality Rule List Example
  slug: adoc-api-data-quality-rule-list-example
- key_count: 10
  name: Adoc Api Dataset Example
  slug: adoc-api-dataset-example
- key_count: 4
  name: Adoc Api Dataset List Example
  slug: adoc-api-dataset-list-example
- key_count: 3
  name: Adoc Api Error Response Example
  slug: adoc-api-error-response-example
- key_count: 3
  name: Adoc Api Lineage Graph Example
  slug: adoc-api-lineage-graph-example
- key_count: 6
  name: Adoc Api Lineage Node Example
  slug: adoc-api-lineage-node-example
- key_count: 8
  name: Adoc Api Pipeline Job Example
  slug: adoc-api-pipeline-job-example
- key_count: 4
  name: Adoc Api Pipeline Job List Example
  slug: adoc-api-pipeline-job-list-example
- key_count: 5
  name: Adoc Api Role Example
  slug: adoc-api-role-example
- key_count: 4
  name: Adoc Api Role List Example
  slug: adoc-api-role-list-example
- key_count: 8
  name: Adoc Api User Example
  slug: adoc-api-user-example
- key_count: 4
  name: Adoc Api User List Example
  slug: adoc-api-user-list-example
features:
- description: AI-powered agents that proactively detect issues, trace root causes, and automate data quality remediation workflows
  name: Agentic Data Management
- description: Multi-variate anomaly detection, column-level profiling, and proactive monitoring across all data platforms
  name: Data Quality Monitoring
- description: End-to-end data lineage visualization with schema change management and column-level impact analysis
  name: Data Lineage
- description: Real-time SLA monitoring, bottleneck identification, and root cause analysis for data pipelines
  name: Pipeline Health Monitoring
- description: Visibility into data spending, budget optimization, chargebacks, and cost forecasting across cloud environments
  name: Data Cost Management
- description: Natural language interface with contextual memory for querying data quality and observability insights
  name: Business Notebook
- description: Low-code environment for building and deploying custom AI agents for data management workflows
  name: Agent Studio
- description: Bring Your Own Large Language Model for enterprise-controlled AI inference within data operations
  name: BYOLLM Support
- description: Exabyte-scale, AI-aware processing engine supporting cloud hyperscalers and on-premises deployments
  name: xLake Reasoning Engine
finops:
- has_sources: true
  method: derived
  name: Acceldata Finops
  primary_unit: ''
  service_category: ''
  slug: acceldata-finops
  template: true
image: /assets/icons/acceldata.png
integrations:
- description: Native integration for monitoring Snowflake data quality, query performance, and cost optimization
  name: Snowflake
- description: Integration for observing Databricks lakehouse pipelines, job health, and data quality
  name: Databricks
- description: Support for AWS data services including S3, Redshift, Glue, EMR, and Athena
  name: AWS
- description: Integration with GCP data services including BigQuery, Dataflow, and Cloud Storage
  name: Google Cloud Platform
- description: Integration with Azure Synapse, Azure Data Factory, and Azure Data Lake Storage
  name: Microsoft Azure
- description: Dedicated Pulse product for Hadoop ecosystem monitoring including HDFS, YARN, Hive, and Spark
  name: Hadoop / Apache
json_schemas:
- name: AddValuesToKeyRequest
  property_count: 2
  slug: acceldata-add-values-to-key-request
- name: ApiKeyResponse
  property_count: 6
  slug: acceldata-api-key-response
- name: ApiKeysResponseObject
  property_count: 2
  slug: acceldata-api-keys-response-object
- name: io.ad.catalog.api.model.AssetActivityInfo
  property_count: 5
  slug: acceldata-asset-activity-info
- name: io.ad.catalog.api.model.AssetCommentResponse
  property_count: 1
  slug: acceldata-asset-comment-response
- name: io.ad.catalog.api.model.AssetLabelRequest
  property_count: 1
  slug: acceldata-asset-label-request
- name: io.ad.catalog.api.model.AssetTagRequest
  property_count: 2
  slug: acceldata-asset-tag-request
- name: io.ad.catalog.api.model.AssetTagResponse
  property_count: 1
  slug: acceldata-asset-tag-response
- name: io.ad.catalog.api.model.AssetTag
  property_count: 10
  slug: acceldata-asset-tag
- name: io.ad.catalog.api.model.AssetUDFVariableRequest
  property_count: 4
  slug: acceldata-asset-udfvariable-request
- name: io.ad.catalog.api.model.AssetUDFVariableResponse
  property_count: 2
  slug: acceldata-asset-udfvariable-response
- name: io.ad.catalog.api.model.AssetUDFVariable
  property_count: 6
  slug: acceldata-asset-udfvariable
- name: AssignClientRoleRequest
  property_count: 1
  slug: acceldata-assign-client-role-request
- name: AssociateTagsRequest
  property_count: 3
  slug: acceldata-associate-tags-request
- name: AssociateTagsResponse
  property_count: 2
  slug: acceldata-associate-tags-response
- name: CreateServiceUserRequest
  property_count: 2
  slug: acceldata-create-service-user-request
- name: CreateTagRequest
  property_count: 4
  slug: acceldata-create-tag-request
- name: CreateUserGroupRequest
  property_count: 6
  slug: acceldata-create-user-group-request
- name: io.ad.catalog.api.model.CustomAssetResponse
  property_count: 1
  slug: acceldata-custom-asset-response
- name: DataCadenceRule.RuleResponse
  property_count: 2
  slug: acceldata-data-cadence-rule-rule-response
- name: DataDrift.Execution
  property_count: 2
  slug: acceldata-data-drift-execution
- name: DataDrift.ExecutionsResponse
  property_count: 2
  slug: acceldata-data-drift-executions-response
- name: DataDrift.RuleRequest
  property_count: 2
  slug: acceldata-data-drift-rule-request
- name: DataDrift.RuleResponse
  property_count: 2
  slug: acceldata-data-drift-rule-response
- name: EditUserGroupRequest
  property_count: 9
  slug: acceldata-edit-user-group-request
- name: io.ad.catalog.api.model.quality.ExecutionResult
  property_count: 5
  slug: acceldata-execution-result
- name: io.ad.catalog.api.model.quality.ExecutionsResponse
  property_count: 2
  slug: acceldata-executions-response
- name: ForgotPasswordRequest
  property_count: 2
  slug: acceldata-forgot-password-request
- name: GroupDetails
  property_count: 11
  slug: acceldata-group-details
- name: GroupsListResponse
  property_count: 2
  slug: acceldata-groups-list-response
- name: io.ad.catalog.api.model.IncrementalStrategiesResponse
  property_count: 2
  slug: acceldata-incremental-strategies-response
- name: io.ad.catalog.api.model.Label
  property_count: 3
  slug: acceldata-label
- name: io.ad.catalog.api.model.quality.PolicyExecutionRequest
  property_count: 24
  slug: acceldata-policy-execution-request
- name: io.ad.catalog.api.model.quality.PolicyScheduleResponse
  property_count: 6
  slug: acceldata-policy-schedule-response
- name: ProfileAnomalyRule.RuleRequest
  property_count: 2
  slug: acceldata-profile-anomaly-rule-rule-request
- name: ProfileAnomalyRule.RuleResponse
  property_count: 2
  slug: acceldata-profile-anomaly-rule-rule-response
- name: Reconciliation.Execution
  property_count: 2
  slug: acceldata-reconciliation-execution
- name: Reconciliation.ExecutionsResponse
  property_count: 2
  slug: acceldata-reconciliation-executions-response
- name: Reconciliation.RuleRequest
  property_count: 5
  slug: acceldata-reconciliation-rule-request
- name: Reconciliation.RulesResponse
  property_count: 2
  slug: acceldata-reconciliation-rules-response
- name: io.ad.catalog.api.model.Response
  property_count: 1
  slug: acceldata-response
- name: io.ad.catalog.api.model.quality.RuleConfig
  property_count: 5
  slug: acceldata-rule-config
- name: io.ad.catalog.api.model.quality.RuleTagRequest
  property_count: 1
  slug: acceldata-rule-tag-request
- name: io.ad.catalog.api.model.quality.RuleTag
  property_count: 5
  slug: acceldata-rule-tag
- name: io.ad.torch.client.analysis.models.SampleDataApiResponse
  property_count: 6
  slug: acceldata-sample-data-api-response
- name: io.ad.catalog.api.model.quality.SampleDataWithTransformUDFsRequest
  property_count: 5
  slug: acceldata-sample-data-with-transform-udfs-request
- name: io.ad.catalog.api.model.quality.ScheduleRequest
  property_count: 3
  slug: acceldata-schedule-request
- name: SchemaDriftRule.ExecutionsResponse
  property_count: 2
  slug: acceldata-schema-drift-rule-executions-response
- name: SchemaDriftRule.RuleRequest
  property_count: 2
  slug: acceldata-schema-drift-rule-rule-request
- name: SchemaDriftRule.RuleResponse
  property_count: 2
  slug: acceldata-schema-drift-rule-rule-response
- name: SearchKeyValuesResponse
  property_count: 4
  slug: acceldata-search-key-values-response
- name: ServiceUserApiKeyRequest
  property_count: 6
  slug: acceldata-service-user-api-key-request
- name: ServiceUserListResponse
  property_count: 2
  slug: acceldata-service-user-list-response
- name: ServiceUserRolesRequest
  property_count: 3
  slug: acceldata-service-user-roles-request
- name: ServiceUser
  property_count: 12
  slug: acceldata-service-user
- name: Status
  property_count: 2
  slug: acceldata-status
- name: TagDetail
  property_count: 6
  slug: acceldata-tag-detail
- name: TagResponseProto
  property_count: 2
  slug: acceldata-tag-response-proto
- name: TagValuesResponse
  property_count: 1
  slug: acceldata-tag-values-response
- name: io.ad.catalog.api.model.UpdateSqlViewRequest
  property_count: 1
  slug: acceldata-update-sql-view-request
- name: AcknowledgeAlertRequest
  property_count: 1
  slug: adoc-api-acknowledge-alert-request
- name: AlertList
  property_count: 4
  slug: adoc-api-alert-list
- name: Alert
  property_count: 10
  slug: adoc-api-alert
- name: CreateDataQualityRuleRequest
  property_count: 6
  slug: adoc-api-create-data-quality-rule-request
- name: DataQualityRuleList
  property_count: 4
  slug: adoc-api-data-quality-rule-list
- name: DataQualityRule
  property_count: 10
  slug: adoc-api-data-quality-rule
- name: DatasetList
  property_count: 4
  slug: adoc-api-dataset-list
- name: Dataset
  property_count: 9
  slug: adoc-api-dataset
- name: ErrorResponse
  property_count: 3
  slug: adoc-api-error-response
- name: LineageGraph
  property_count: 4
  slug: adoc-api-lineage-graph
- name: LineageNode
  property_count: 3
  slug: adoc-api-lineage-node
- name: PipelineJobList
  property_count: 4
  slug: adoc-api-pipeline-job-list
- name: PipelineJob
  property_count: 8
  slug: adoc-api-pipeline-job
- name: RoleList
  property_count: 4
  slug: adoc-api-role-list
- name: Role
  property_count: 4
  slug: adoc-api-role
- name: UserList
  property_count: 4
  slug: adoc-api-user-list
- name: User
  property_count: 6
  slug: adoc-api-user
json_structures:
- name: Adoc Api Acknowledge Alert Request Structure
  property_count: 1
  slug: adoc-api-acknowledge-alert-request-structure
- name: Adoc Api Alert List Structure
  property_count: 4
  slug: adoc-api-alert-list-structure
- name: Adoc Api Alert Structure
  property_count: 10
  slug: adoc-api-alert-structure
- name: Adoc Api Create Data Quality Rule Request Structure
  property_count: 6
  slug: adoc-api-create-data-quality-rule-request-structure
- name: Adoc Api Data Quality Rule List Structure
  property_count: 4
  slug: adoc-api-data-quality-rule-list-structure
- name: Adoc Api Data Quality Rule Structure
  property_count: 10
  slug: adoc-api-data-quality-rule-structure
- name: Adoc Api Dataset List Structure
  property_count: 4
  slug: adoc-api-dataset-list-structure
- name: Adoc Api Dataset Structure
  property_count: 9
  slug: adoc-api-dataset-structure
- name: Adoc Api Error Response Structure
  property_count: 3
  slug: adoc-api-error-response-structure
- name: Adoc Api Lineage Graph Structure
  property_count: 4
  slug: adoc-api-lineage-graph-structure
- name: Adoc Api Lineage Node Structure
  property_count: 3
  slug: adoc-api-lineage-node-structure
- name: Adoc Api Pipeline Job List Structure
  property_count: 4
  slug: adoc-api-pipeline-job-list-structure
- name: Adoc Api Pipeline Job Structure
  property_count: 8
  slug: adoc-api-pipeline-job-structure
- name: Adoc Api Role List Structure
  property_count: 4
  slug: adoc-api-role-list-structure
- name: Adoc Api Role Structure
  property_count: 4
  slug: adoc-api-role-structure
- name: Adoc Api User List Structure
  property_count: 4
  slug: adoc-api-user-list-structure
- name: Adoc Api User Structure
  property_count: 6
  slug: adoc-api-user-structure
jsonld:
- class_count: 55
  name: Acceldata Adoc Api Context
  property_count: 5
  slug: acceldata-adoc-api-context
layout: provider
mcp_servers:
- description: Remote MCP server at documentation.acceldata.io; 13 tools listed.
  name: Acceldata MCP Server
  slug: acceldata-mcp-yml
modified: '2026-08-29'
name: Acceldata
nav: Providers
network: true
overview: 'Acceldata publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 36 APIs, including Alerts API, Data Quality Rules API, Datasets API, and 33 more. Tagged areas include AI Agents, Data Management, Data Observability, Data Pipeline, and Data Quality.


  The Acceldata catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Acceldata''s developer surface includes authentication, developer portal, documentation, getting-started guide, pricing, engineering blog, changelog, and 55 more developer resources.'
plans:
- name: Acceldata Plans Pricing
  plan_count: 4
  slug: acceldata-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Acceldata Rate Limits
  slug: acceldata-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Acceldata — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: acceldata-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Acceldata API Rules
  rule_count: 32
  severity_counts:
    error: 11
    hint: 0
    info: 4
    warn: 17
  slug: acceldata-spectral-rules
score:
  band: exemplar
  composite: 68.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.82
  coverage:
    artifact_dirs: 45
    catalog_earned: 78.0
    catalog_earned_first_party: 12.0
    catalog_gap: 37.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 45.5
    contract_quality: 67.4
    developer_ergonomics: 63.4
    discoverability: 80.0
    operational_transparency: 35.7
  previous_composite: 68.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 21.6
      derived: 7
      marker_coverage: 73.0
      total: 37
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/acceldata/acceldata-2026-08-17T082111.png
security:
- kind: authentication
  name: Acceldata Authentication
  slug: acceldata-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Acceldata Domain Security
  slug: acceldata-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Acceldata Vulnerability Disclosure
  slug: acceldata-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Acceldata Trust Center
  slug: acceldata-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA
skill_count: 3
skills:
- name: acceldata-create-and-run-data-quality-policy
  slug: acceldata-create-and-run-data-quality-policy
  url: https://artifacts.apis.io/acceldata/skills/acceldata-create-and-run-data-quality-policy.md
- name: acceldata-discover-and-tag-assets
  slug: acceldata-discover-and-tag-assets
  url: https://artifacts.apis.io/acceldata/skills/acceldata-discover-and-tag-assets.md
- name: acceldata-provision-service-user-and-api-key
  slug: acceldata-provision-service-user-and-api-key
  url: https://artifacts.apis.io/acceldata/skills/acceldata-provision-service-user-and-api-key.md
slug: acceldata
tags:
- AI Agents
- Data Management
- Data Observability
- Data Pipeline
- Data Quality
- Observability
use_cases:
- description: Continuously monitor and automatically remediate data quality issues across cloud and hybrid environments
  name: Data Quality Assurance
- description: Validate data completeness, consistency, and accuracy during cloud migration projects
  name: Cloud Migration Validation
- description: Ensure data pipelines produce clean, reliable, and AI-ready datasets for training and inference
  name: AI and LLM Data Readiness
- description: Identify and reduce wasteful data pipeline and infrastructure costs with granular usage analytics
  name: Cost Optimization and FinOps
- description: Automatically detect and resolve discrepancies between source and target systems across platforms
  name: Data Reconciliation
- description: Track data lineage and access patterns to support regulatory compliance and data governance programs
  name: Compliance and Data Governance
website: https://www.acceldata.io/
---
