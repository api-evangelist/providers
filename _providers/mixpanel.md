---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 0
  name: Mixpanel Agentic Access
  operation_count: 54
  slug: mixpanel-agentic-access
  summary_line: 54 operations · 30 acting
api_count: 10
apis:
- baseURL: https://example.com/mixpanel/webhook
  baseurl_source: declared
  description: Outbound webhook surfaces delivered by Mixpanel to customer-hosted HTTPS endpoints, covering Custom Alert notifications (fired from reports configured in Project Settings) and Cohort Sync Custom Webho
  name: Mixpanel Webhooks
  slug: mixpanel-webhooks
- baseURL: https://mixpanel.com/api/app
  baseurl_source: contract
  description: Manage chart annotations for time-based markers
  name: Mixpanel Annotations API
  phrasing_intents:
  - id: listAnnotations
    intent: List annotations on a project
    question: What annotations have been added to my Mixpanel project?
  - id: createAnnotation
    intent: Add an annotation to a chart
    question: How do I mark a product launch on a Mixpanel chart?
  - id: getAnnotation
    intent: Get one annotation
    question: What date and text does a specific annotation have?
  - id: updateAnnotation
    intent: Change an annotation's date or text
    question: Can I move an annotation to a different date?
  - id: deleteAnnotation
    intent: Delete an annotation
    question: How do I remove an annotation from a chart?
  phrasing_ops: 5
  slug: mixpanel-annotations-api
- baseURL: https://mixpanel.com/api/2.0
  baseurl_source: contract
  description: Manage and query user cohorts
  name: Mixpanel Cohorts API
  phrasing_intents:
  - id: listCohorts
    intent: List cohorts in a project
    question: Which user cohorts are defined in my Mixpanel project?
  phrasing_ops: 1
  slug: mixpanel-cohorts-api
- baseURL: https://mixpanel.com/api/app
  baseurl_source: contract
  description: Manage warehouse data connections
  name: Mixpanel Connectors API
  phrasing_intents:
  - id: listWarehouseSources
    intent: List warehouse source connections
    question: Which data warehouse connections are set up for my Mixpanel project?
  - id: createWarehouseSource
    intent: Connect a data warehouse as a source
    question: How do I import data from my data warehouse into Mixpanel?
  - id: getWarehouseSource
    intent: Get a warehouse source connection
    question: What tables and schedule does a particular warehouse source use?
  - id: updateWarehouseSource
    intent: Update a warehouse source connection
    question: Can I change the import schedule of an existing warehouse source?
  - id: deleteWarehouseSource
    intent: Delete a warehouse source connection
    question: How do I stop Mixpanel importing from a warehouse source?
  phrasing_ops: 5
  slug: mixpanel-connectors-api
- baseURL: https://mixpanel.com/api/app
  baseurl_source: contract
  description: Submit and check data deletion requests
  name: Mixpanel Deletion API
  phrasing_intents:
  - id: createDeletionRequest
    intent: Delete a user's data under GDPR or CCPA
    question: How do I permanently delete a user's event and profile data under GDPR?
  - id: checkDeletionStatus
    intent: Check a data deletion request's status
    question: Has my data deletion request finished processing?
  phrasing_ops: 2
  slug: mixpanel-deletion-api
- baseURL: https://api.mixpanel.com
  baseurl_source: declared
  description: Track and import event data
  name: Mixpanel Events API
  phrasing_intents:
  - id: trackEvent
    intent: Send real-time events to Mixpanel
    question: How do I send a single event or batch of events to Mixpanel in real time?
  - id: importEvents
    intent: Bulk import events into Mixpanel
    question: How do I load past event data into Mixpanel?
  phrasing_ops: 2
  slug: mixpanel-events-api
- baseURL: https://data.mixpanel.com/api/2.0
  baseurl_source: contract
  description: Export raw event data
  name: Mixpanel Export API
  phrasing_intents:
  - id: exportRawEvents
    intent: Export raw event data for a date range
    question: How do I download every event Mixpanel received between two dates?
  phrasing_ops: 1
  slug: mixpanel-export-api
- baseURL: https://mixpanel.com/api/2.0
  baseurl_source: contract
  description: Analyze conversion funnels
  name: Mixpanel Funnels API
  phrasing_intents:
  - id: queryFunnels
    intent: Get funnel conversion rates
    question: What are the conversion rates for each step of a saved funnel?
  - id: listFunnels
    intent: List saved funnels
    question: Which funnels have I saved in this project?
  phrasing_ops: 2
  slug: mixpanel-funnels-api
- baseURL: https://api.mixpanel.com
  baseurl_source: declared
  description: Manage group analytics profiles
  name: Mixpanel Group Profiles API
  phrasing_intents:
  - id: updateGroupProfile
    intent: Create or update a group profile
    question: How do I track a company or account as a group in Mixpanel?
  phrasing_ops: 1
  slug: mixpanel-group-profiles-api
- baseURL: https://api.mixpanel.com
  baseurl_source: declared
  description: Manage user identity resolution and merging
  name: Mixpanel Identity API
  phrasing_intents:
  - id: createIdentity
    intent: Link an anonymous device ID to a known user
    question: How do I connect a user's anonymous activity to their logged-in account?
  - id: createAlias
    intent: Create an alias for a distinct ID
    question: How do I map an old distinct_id to a new one?
  - id: mergeIdentities
    intent: Merge two distinct IDs into one identity
    question: How do I combine all events and profile data for two user IDs?
  phrasing_ops: 3
  slug: mixpanel-identity-api
- baseURL: https://mixpanel.com/api/app
  baseurl_source: contract
  description: Manage and trigger warehouse import runs
  name: Mixpanel Imports API
  phrasing_intents:
  - id: listWarehouseTables
    intent: List tables configured for warehouse import
    question: Which tables are set up to import from my warehouse source?
  - id: listWarehouseRuns
    intent: List import runs for a warehouse source
    question: What import runs have happened for my warehouse source?
  - id: triggerWarehouseRun
    intent: Manually trigger a warehouse import run
    question: How do I kick off an import run for my warehouse source right now?
  phrasing_ops: 3
  slug: mixpanel-imports-api
- baseURL: https://mixpanel.com/api/2.0
  baseurl_source: contract
  description: Query event data with aggregation and breakdowns
  name: Mixpanel Insights API
  phrasing_intents:
  - id: queryInsights
    intent: Query event data with filters and breakdowns
    question: How do I get funnel or cohort results back as chartable data?
  phrasing_ops: 1
  slug: mixpanel-insights-api
- baseURL: https://api.mixpanel.com
  baseurl_source: declared
  description: Manage lookup tables for data enrichment
  name: Mixpanel Lookup Tables API
  phrasing_intents:
  - id: listLookupTables
    intent: List lookup tables
    question: Which lookup tables are defined in my project?
  - id: replaceLookupTable
    intent: Replace a lookup table
    question: How do I upload new CSV data to a lookup table?
  - id: deleteLookupTable
    intent: Delete a lookup table
    question: How do I delete a lookup table I no longer need?
  phrasing_ops: 3
  slug: mixpanel-lookup-tables-api
- baseURL: https://data.mixpanel.com/api/2.0
  baseurl_source: contract
  description: Monitor and manage pipeline execution runs
  name: Mixpanel Pipeline Runs API
  phrasing_intents:
  - id: listPipelineRuns
    intent: List a pipeline's execution history
    question: What runs have my data export pipeline completed?
  phrasing_ops: 1
  slug: mixpanel-pipeline-runs-api
- baseURL: https://data.mixpanel.com/api/2.0
  baseurl_source: contract
  description: Create and manage data export pipelines
  name: Mixpanel Pipelines API
  phrasing_intents:
  - id: listPipelines
    intent: List data export pipelines
    question: Which data export pipelines are configured in my Mixpanel project?
  - id: createPipeline
    intent: Create a data export pipeline
    question: How do I export Mixpanel data to BigQuery or Snowflake on a schedule?
  - id: updatePipeline
    intent: Update a data export pipeline
    question: Can I change the data types a pipeline exports?
  - id: deletePipeline
    intent: Delete a data export pipeline
    question: How do I permanently remove a data export pipeline?
  - id: pausePipeline
    intent: Pause a data export pipeline
    question: Can I temporarily stop a pipeline without deleting it?
  - id: unpausePipeline
    intent: Resume a paused data export pipeline
    question: How do I restart a pipeline I paused?
  phrasing_ops: 6
  slug: mixpanel-pipelines-api
- baseURL: https://mixpanel.com/api/app
  baseurl_source: contract
  description: Manage service account project access
  name: Mixpanel Project Memberships API
  phrasing_intents:
  - id: listServiceAccountProjects
    intent: List projects a service account can access
    question: Which projects does a service account have access to?
  - id: addServiceAccountToProject
    intent: Grant a service account access to a project
    question: How do I give a service account access to a project?
  - id: removeServiceAccountFromProject
    intent: Revoke a service account's access to a project
    question: How do I stop a service account from accessing a project?
  phrasing_ops: 3
  slug: mixpanel-project-memberships-api
- baseURL: https://mixpanel.com/api/2.0
  baseurl_source: contract
  description: Query retention analysis data
  name: Mixpanel Retention API
  phrasing_intents:
  - id: queryRetention
    intent: Query user retention over time
    question: How many users return after a signup event over the next 30 days?
  phrasing_ops: 1
  slug: mixpanel-retention-api
- baseURL: https://mixpanel.com/api/app
  baseurl_source: contract
  description: Submit and check data retrieval requests
  name: Mixpanel Retrieval API
  phrasing_intents:
  - id: createRetrievalRequest
    intent: Request a user's data for GDPR or CCPA
    question: How do I pull a user's data out of Mixpanel for a GDPR request?
  - id: checkRetrievalStatus
    intent: Check a data retrieval task
    question: Has my data retrieval finished?
  phrasing_ops: 2
  slug: mixpanel-retrieval-api
- baseURL: https://mixpanel.com/api/app
  baseurl_source: contract
  description: Manage Lexicon schema definitions
  name: Mixpanel Schemas API
  phrasing_intents:
  - id: listSchemas
    intent: List event, profile and group schemas
    question: What event and property schemas exist in my project?
  - id: replaceSchemas
    intent: Replace all schemas in a project
    question: How do I overwrite every schema in a project at once?
  - id: createSchemas
    intent: Create or update schemas
    question: How do I add new event or property schemas?
  - id: deleteSchemas
    intent: Delete specific schemas
    question: How do I remove a schema from my project?
  phrasing_ops: 4
  slug: mixpanel-schemas-api
- baseURL: https://mixpanel.com/api/2.0
  baseurl_source: contract
  description: Query event segmentation data over time
  name: Mixpanel Segmentation API
  phrasing_intents:
  - id: querySegmentation
    intent: Segment event counts over a date range
    question: How many times did a given event fire in my Mixpanel project last month?
  - id: querySegmentationSum
    intent: Sum a numeric property for an event
    question: What is the total value of a numeric property across an event over a period?
  - id: querySegmentationAverage
    intent: Average a numeric property for an event
    question: What is the average value of a property across an event?
  phrasing_ops: 3
  slug: mixpanel-segmentation-api
- baseURL: https://mixpanel.com/api/app
  baseurl_source: contract
  description: Manage service accounts for API access
  name: Mixpanel Service Accounts API
  phrasing_intents:
  - id: listServiceAccounts
    intent: List service accounts in an organization
    question: Which service accounts exist in my Mixpanel organization?
  - id: createServiceAccount
    intent: Create a service account
    question: How do I create a service account for an API key?
  - id: getServiceAccount
    intent: Get a service account's details
    question: What are the details of a specific service account?
  - id: deleteServiceAccount
    intent: Delete a service account
    question: How do I revoke API access for a service account?
  phrasing_ops: 4
  slug: mixpanel-service-accounts-api
- baseURL: https://api.mixpanel.com
  baseurl_source: declared
  description: Manage user profile properties
  name: Mixpanel User Profiles API
  phrasing_intents:
  - id: updateUserProfile
    intent: Set or update a user's profile
    question: How do I set a user's email or name in Mixpanel People?
  phrasing_ops: 1
  slug: mixpanel-user-profiles-api
arazzos:
- description: List project cohorts then segment an event filtered to a chosen cohort.
  name: Mixpanel Cohort-Driven Segmentation
  slug: mixpanel-cohort-driven-segmentation-workflow
- description: Find a saved funnel, query its conversion data, and annotate the chart.
  name: Mixpanel Funnel Analysis and Annotate
  slug: mixpanel-funnel-analysis-workflow
- description: Submit a GDPR/CCPA deletion request and poll its task status, branching on completion.
  name: Mixpanel GDPR Data Deletion Flow
  slug: mixpanel-gdpr-deletion-flow-workflow
- description: Submit a GDPR/CCPA retrieval request and poll for the download URL, branching on completion.
  name: Mixpanel GDPR Data Retrieval Flow
  slug: mixpanel-gdpr-retrieval-flow-workflow
- description: Set properties on a group profile and then read insights for the project.
  name: Mixpanel Update Group Profile and Query Insights
  slug: mixpanel-group-profile-and-insights-workflow
- description: Link an anonymous ID to a known user, track an event, then segment that event.
  name: Mixpanel Resolve Identity and Track
  slug: mixpanel-identity-resolve-and-track-workflow
- description: Bulk-import historical events into Mixpanel and then export the raw events back out.
  name: Mixpanel Import Events and Export Raw
  slug: mixpanel-import-and-export-workflow
- description: Refresh a lookup table's CSV contents then track an event that references the join key.
  name: Mixpanel Refresh Lookup Table and Track Enriched Event
  slug: mixpanel-lookup-table-enrichment-workflow
- description: Compute the sum and average of a numeric event property, then annotate the period.
  name: Mixpanel Numeric Metric Monitor and Annotate
  slug: mixpanel-numeric-metric-monitor-workflow
- description: Set a user's People profile and then query an engagement event for that activity.
  name: Mixpanel Update Profile and Query Engagement
  slug: mixpanel-profile-and-engage-query-workflow
- description: Mark a release on the timeline and then measure retention from that born event.
  name: Mixpanel Annotate Release and Measure Retention
  slug: mixpanel-retention-with-annotation-workflow
- description: List event schemas, create or update a schema entry, then segment the governed event.
  name: Mixpanel Schema Governance and Verify
  slug: mixpanel-schema-governance-workflow
- description: Send a live event to Mixpanel and then segment that event over a date range.
  name: Mixpanel Track Event and Segment
  slug: mixpanel-track-and-segment-workflow
- description: Create a warehouse source connection, trigger an import run, and read the run history.
  name: Mixpanel Provision Warehouse Source and Trigger Import
  slug: mixpanel-warehouse-import-run-workflow
artifact_total: 190
asyncapis:
- description: 'AsyncAPI 2.6 description of Mixpanel''s outbound webhook surfaces. Mixpanel delivers two distinct, documented webhook event streams to customer-hosted HTTPS endpoints: 1. Alert Webhooks (Custom Alerts)'
  name: Mixpanel Webhooks
  slug: mixpanel-webhooks-asyncapi
collections:
- collection_type: postman
  name: Mixpanel Annotations API
  slug: postman-mixpanel-annotations
- collection_type: postman
  name: Mixpanel Data Pipelines API
  slug: postman-mixpanel-data-pipelines
- collection_type: postman
  name: Mixpanel Event Export API
  slug: postman-mixpanel-event-export
- collection_type: postman
  name: Mixpanel GDPR and CCPA API
  slug: postman-mixpanel-gdpr-ccpa
- collection_type: postman
  name: Mixpanel Identity API
  slug: postman-mixpanel-identity
- collection_type: postman
  name: Mixpanel Ingestion API
  slug: postman-mixpanel-ingestion
- collection_type: postman
  name: Mixpanel Lexicon Schemas API
  slug: postman-mixpanel-lexicon-schemas
- collection_type: postman
  name: Mixpanel Query API
  slug: postman-mixpanel-query
- collection_type: postman
  name: Mixpanel Service Accounts API
  slug: postman-mixpanel-service-accounts
- collection_type: postman
  name: Mixpanel Warehouse Connectors API
  slug: postman-mixpanel-warehouse-connectors
- collection_type: open
  name: Mixpanel Annotations API
  slug: open-mixpanel-annotations-api
- collection_type: open
  name: Mixpanel Annotations API
  slug: open-mixpanel-annotations
- collection_type: open
  name: Mixpanel Annotations Cohorts API
  slug: open-mixpanel-cohorts-api
- collection_type: open
  name: Mixpanel Annotations Connectors API
  slug: open-mixpanel-connectors-api
- collection_type: open
  name: Mixpanel Data Pipelines API
  slug: open-mixpanel-data-pipelines
- collection_type: open
  name: Mixpanel Annotations Deletion API
  slug: open-mixpanel-deletion-api
- collection_type: open
  name: Mixpanel Event Export API
  slug: open-mixpanel-event-export
- collection_type: open
  name: Mixpanel Annotations Events API
  slug: open-mixpanel-events-api
- collection_type: open
  name: Mixpanel Annotations Export API
  slug: open-mixpanel-export-api
- collection_type: open
  name: Mixpanel Annotations Funnels API
  slug: open-mixpanel-funnels-api
- collection_type: open
  name: Mixpanel GDPR and CCPA API
  slug: open-mixpanel-gdpr-ccpa
- collection_type: open
  name: Mixpanel Annotations Group Profiles API
  slug: open-mixpanel-group-profiles-api
- collection_type: open
  name: Mixpanel Annotations Identity API
  slug: open-mixpanel-identity-api
- collection_type: open
  name: Mixpanel Identity API
  slug: open-mixpanel-identity
- collection_type: open
  name: Mixpanel Annotations Imports API
  slug: open-mixpanel-imports-api
- collection_type: open
  name: Mixpanel Ingestion API
  slug: open-mixpanel-ingestion
- collection_type: open
  name: Mixpanel Annotations Insights API
  slug: open-mixpanel-insights-api
- collection_type: open
  name: Mixpanel Lexicon Schemas API
  slug: open-mixpanel-lexicon-schemas
- collection_type: open
  name: Mixpanel Annotations Lookup Tables API
  slug: open-mixpanel-lookup-tables-api
- collection_type: open
  name: Mixpanel Annotations Pipeline Runs API
  slug: open-mixpanel-pipeline-runs-api
- collection_type: open
  name: Mixpanel Annotations Pipelines API
  slug: open-mixpanel-pipelines-api
- collection_type: open
  name: Mixpanel Annotations Project Memberships API
  slug: open-mixpanel-project-memberships-api
- collection_type: open
  name: Mixpanel Query API
  slug: open-mixpanel-query
- collection_type: open
  name: Mixpanel Annotations Retention API
  slug: open-mixpanel-retention-api
- collection_type: open
  name: Mixpanel Annotations Retrieval API
  slug: open-mixpanel-retrieval-api
- collection_type: open
  name: Mixpanel Annotations Schemas API
  slug: open-mixpanel-schemas-api
- collection_type: open
  name: Mixpanel Annotations Segmentation API
  slug: open-mixpanel-segmentation-api
- collection_type: open
  name: Mixpanel Annotations Service Accounts API
  slug: open-mixpanel-service-accounts-api
- collection_type: open
  name: Mixpanel Service Accounts API
  slug: open-mixpanel-service-accounts
- collection_type: open
  name: Mixpanel Annotations User Profiles API
  slug: open-mixpanel-user-profiles-api
- collection_type: open
  name: Mixpanel Warehouse Connectors API
  slug: open-mixpanel-warehouse-connectors
common:
- group: operate
  href: https://artifacts.apis.io/mixpanel/rate-limits/mixpanel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mixpanel-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/mixpanel/rules/mixpanel-rules.yml
  title: ''
  type: Spectral
  url: rules/mixpanel-rules.yml
- group: design
  href: https://artifacts.apis.io/mixpanel/rules/mixpanel-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/mixpanel-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/mixpanel/rules/mixpanel-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/mixpanel-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/mixpanel/vocabulary/mixpanel-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mixpanel-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mixpanel/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mixpanel/asyncapi/mixpanel-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/mixpanel-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/mixpanel/data-model/mixpanel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mixpanel-data-model.yml
- group: design
  href: https://artifacts.apis.io/mixpanel/errors/mixpanel-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mixpanel-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mixpanel/conformance/mixpanel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mixpanel-conformance.yml
- group: other
  href: https://artifacts.apis.io/mixpanel/overlays/mixpanel-annotations-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mixpanel-annotations-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mixpanel/llms/mixpanel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mixpanel-llms.txt
- group: other
  href: https://artifacts.apis.io/mixpanel/a2a/mixpanel-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mixpanel-a2a.yml
- group: agent
  href: https://artifacts.apis.io/mixpanel/well-known/mixpanel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mixpanel-well-known.yml
- group: other
  href: https://artifacts.apis.io/mixpanel/hosts/mixpanel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mixpanel-hosts.yml
- group: build
  href: https://artifacts.apis.io/mixpanel/integrations/mixpanel-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/mixpanel-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mixpanel/vendors/mixpanel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mixpanel-vendors.yml
- group: build
  href: https://artifacts.apis.io/mixpanel/packages/mixpanel-packages.yml
  title: ''
  type: SDKs
  url: packages/mixpanel-packages.yml
- group: build
  href: https://artifacts.apis.io/mixpanel/packages/mixpanel-packages.yml
  title: ''
  type: Packages
  url: packages/mixpanel-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mixpanel.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mixpanel.com/reference/overview
- group: commercial
  href: https://artifacts.apis.io/mixpanel/plans/mixpanel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mixpanel-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/mixpanel/finops/mixpanel-finops.yml
  title: ''
  type: FinOps
  url: finops/mixpanel-finops.yml
- group: other
  href: https://artifacts.apis.io/mixpanel/capabilities/mixpanel-capability-edges.yml
  title: Mixpanel Business Capability Map
  type: CapabilityMap
  url: capabilities/mixpanel-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.mixpanel.com/
- group: agent
  href: https://artifacts.apis.io/mixpanel/agentic-access/mixpanel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mixpanel-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mixpanel/security/mixpanel-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mixpanel-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mixpanel/security/mixpanel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mixpanel-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mixpanel/authentication/mixpanel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mixpanel-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/mixpanel/overview
- group: design
  href: https://artifacts.apis.io/mixpanel/arazzo/mixpanel-cohort-driven-segmentation-workflow.yml
  title: Mixpanel Cohort-Driven Segmentation
  type: Arazzo
  url: arazzo/mixpanel-cohort-driven-segmentation-workflow.yml
- group: design
  href: https://artifacts.apis.io/mixpanel/arazzo/mixpanel-funnel-analysis-workflow.yml
  title: Mixpanel Funnel Analysis and Annotate
  type: Arazzo
  url: arazzo/mixpanel-funnel-analysis-workflow.yml
- group: design
  href: https://artifacts.apis.io/mixpanel/arazzo/mixpanel-gdpr-deletion-flow-workflow.yml
  title: Mixpanel GDPR Data Deletion Flow
  type: Arazzo
  url: arazzo/mixpanel-gdpr-deletion-flow-workflow.yml
- group: design
  href: https://artifacts.apis.io/mixpanel/arazzo/mixpanel-gdpr-retrieval-flow-workflow.yml
  title: Mixpanel GDPR Data Retrieval Flow
  type: Arazzo
  url: arazzo/mixpanel-gdpr-retrieval-flow-workflow.yml
- group: design
  href: https://artifacts.apis.io/mixpanel/arazzo/mixpanel-group-profile-and-insights-workflow.yml
  title: Mixpanel Update Group Profile and Query Insights
  type: Arazzo
  url: arazzo/mixpanel-group-profile-and-insights-workflow.yml
- group: design
  href: https://artifacts.apis.io/mixpanel/arazzo/mixpanel-identity-resolve-and-track-workflow.yml
  title: Mixpanel Resolve Identity and Track
  type: Arazzo
  url: arazzo/mixpanel-identity-resolve-and-track-workflow.yml
- group: design
  href: https://artifacts.apis.io/mixpanel/arazzo/mixpanel-import-and-export-workflow.yml
  title: Mixpanel Import Events and Export Raw
  type: Arazzo
  url: arazzo/mixpanel-import-and-export-workflow.yml
- group: design
  href: https://artifacts.apis.io/mixpanel/arazzo/mixpanel-lookup-table-enrichment-workflow.yml
  title: Mixpanel Refresh Lookup Table and Track Enriched Event
  type: Arazzo
  url: arazzo/mixpanel-lookup-table-enrichment-workflow.yml
- group: design
  href: https://artifacts.apis.io/mixpanel/arazzo/mixpanel-numeric-metric-monitor-workflow.yml
  title: Mixpanel Numeric Metric Monitor and Annotate
  type: Arazzo
  url: arazzo/mixpanel-numeric-metric-monitor-workflow.yml
- group: design
  href: https://artifacts.apis.io/mixpanel/arazzo/mixpanel-profile-and-engage-query-workflow.yml
  title: Mixpanel Update Profile and Query Engagement
  type: Arazzo
  url: arazzo/mixpanel-profile-and-engage-query-workflow.yml
- group: design
  href: https://artifacts.apis.io/mixpanel/arazzo/mixpanel-retention-with-annotation-workflow.yml
  title: Mixpanel Annotate Release and Measure Retention
  type: Arazzo
  url: arazzo/mixpanel-retention-with-annotation-workflow.yml
- group: design
  href: https://artifacts.apis.io/mixpanel/arazzo/mixpanel-schema-governance-workflow.yml
  title: Mixpanel Schema Governance and Verify
  type: Arazzo
  url: arazzo/mixpanel-schema-governance-workflow.yml
- group: design
  href: https://artifacts.apis.io/mixpanel/arazzo/mixpanel-track-and-segment-workflow.yml
  title: Mixpanel Track Event and Segment
  type: Arazzo
  url: arazzo/mixpanel-track-and-segment-workflow.yml
- group: design
  href: https://artifacts.apis.io/mixpanel/arazzo/mixpanel-warehouse-import-run-workflow.yml
  title: Mixpanel Provision Warehouse Source and Trigger Import
  type: Arazzo
  url: arazzo/mixpanel-warehouse-import-run-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mixpanel-inc-
- group: start
  title: ''
  type: Portal
  url: https://developer.mixpanel.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.mixpanel.com/docs/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://developer.mixpanel.com/reference/authentication
- group: operate
  title: ''
  type: RateLimits
  url: https://developer.mixpanel.com/reference/rate-limits
- group: operate
  title: ''
  type: API Status
  url: https://www.mixpanelstatus.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.mixpanel.com/changelogs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mixpanel
- group: build
  title: ''
  type: Integrations
  url: https://mixpanel.com/partners/integrations
- group: auth
  title: ''
  type: Security
  url: https://mixpanel.com/legal/security-overview/
- group: start
  title: ''
  type: Login
  url: https://mixpanel.com/login/
- group: start
  title: ''
  type: Signup
  url: https://mixpanel.com/register/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mixpanel.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mixpanel.com/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://mixpanel.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://mixpanel.com/blog
- group: operate
  title: ''
  type: Support
  url: https://mixpanel.com/get-support
- group: design
  href: https://artifacts.apis.io/mixpanel/json-ld/mixpanel-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mixpanel-context.jsonld
- group: docs
  href: https://artifacts.apis.io/mixpanel/json-schema/mixpanel-event-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/mixpanel-event-schema.json
- group: docs
  href: https://artifacts.apis.io/mixpanel/json-schema/mixpanel-user-profile-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/mixpanel-user-profile-schema.json
- group: docs
  href: https://artifacts.apis.io/mixpanel/json-schema/mixpanel-funnel-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/mixpanel-funnel-schema.json
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/mixpanel/mcp-go
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mixpanel/ai-plugins
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.mixpanel.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/mixpanel/terms/mixpanel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mixpanel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mixpanel/privacy/mixpanel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mixpanel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mixpanel/eligibility/mixpanel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mixpanel-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mixpanel/data-license/mixpanel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mixpanel-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mixpanel/mixpanel-headless
created: '2024'
description: Mixpanel is a business analytics service company that tracks user interactions with web and mobile applications and provides tools for targeted communication with them.
features:
- 'Free: 1M events/mo, 5 saved reports, 10K replays'
- 'Growth: $0.28 per 1K events above 1M free, up to 20M'
- 'Enterprise: unlimited events, custom contract'
- Spark AI for natural-language queries (60 free/mo on Growth)
- 'Ingestion API: ~2,000 events/sec/IP recommended'
- 'Batch import: 2,000 events per request'
- 'Query API: 60 queries/hr, 5 concurrent'
- Webhooks for cohort changes and signal alerts
- OAuth 2.0 and project tokens / service accounts
- Behavioral cohorts and funnel analysis
- Web Experimentation
- Session Replay across web and mobile
- Lexicon for tracking plan governance
- Group analytics for B2B accounts
- Cohort Sync to ad platforms and CDPs
- Data residency in EU/IN regions
finops:
- has_sources: true
  method: derived
  name: Mixpanel Finops
  primary_unit: 1.5m events/month
  service_category: ''
  slug: mixpanel-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mixpanel.png
json_schemas:
- name: Annotation
  property_count: 5
  slug: mixpanel-annotation
- name: BigQueryConfig
  property_count: 3
  slug: mixpanel-bigqueryconfig
- name: Cohort
  property_count: 5
  slug: mixpanel-cohort
- name: CreateAnnotationRequest
  property_count: 2
  slug: mixpanel-create-annotation-request
- name: CreatePipelineRequest
  property_count: 10
  slug: mixpanel-create-pipeline-request
- name: CreateServiceAccountRequest
  property_count: 1
  slug: mixpanel-create-service-account-request
- name: CreateWarehouseSourceRequest
  property_count: 5
  slug: mixpanel-create-warehouse-source-request
- name: CreateAnnotationRequest
  property_count: 2
  slug: mixpanel-createannotationrequest
- name: CreatePipelineRequest
  property_count: 10
  slug: mixpanel-createpipelinerequest
- name: CreateServiceAccountRequest
  property_count: 1
  slug: mixpanel-createserviceaccountrequest
- name: CreateWarehouseSourceRequest
  property_count: 5
  slug: mixpanel-createwarehousesourcerequest
- name: ErrorResponse
  property_count: 5
  slug: mixpanel-errorresponse
- name: Mixpanel Event
  property_count: 2
  slug: mixpanel-event
- name: FunnelResponse
  property_count: 1
  slug: mixpanel-funnel-response
- name: Mixpanel Funnel
  property_count: 4
  slug: mixpanel-funnel
- name: FunnelSummary
  property_count: 2
  slug: mixpanel-funnel-summary
- name: FunnelResponse
  property_count: 1
  slug: mixpanel-funnelresponse
- name: FunnelStep
  property_count: 5
  slug: mixpanel-funnelstep
- name: FunnelSummary
  property_count: 2
  slug: mixpanel-funnelsummary
- name: GCSConfig
  property_count: 3
  slug: mixpanel-gcsconfig
- name: GroupUpdate
  property_count: 7
  slug: mixpanel-group-update
- name: GroupUpdate
  property_count: 7
  slug: mixpanel-groupupdate
- name: IdentityResponse
  property_count: 2
  slug: mixpanel-identity-response
- name: IdentityResponse
  property_count: 2
  slug: mixpanel-identityresponse
- name: ImportResponse
  property_count: 3
  slug: mixpanel-import-response
- name: ImportResponse
  property_count: 3
  slug: mixpanel-importresponse
- name: InsightsResponse
  property_count: 2
  slug: mixpanel-insights-response
- name: InsightsResponse
  property_count: 2
  slug: mixpanel-insightsresponse
- name: LookupTable
  property_count: 6
  slug: mixpanel-lookup-table
- name: LookupTable
  property_count: 6
  slug: mixpanel-lookuptable
- name: PipelineRun
  property_count: 7
  slug: mixpanel-pipeline-run
- name: Pipeline
  property_count: 10
  slug: mixpanel-pipeline
- name: PipelineRun
  property_count: 7
  slug: mixpanel-pipelinerun
- name: PrivacyRequest
  property_count: 2
  slug: mixpanel-privacy-request
- name: PrivacyRequest
  property_count: 2
  slug: mixpanel-privacyrequest
- name: ProfileUpdate
  property_count: 11
  slug: mixpanel-profile-update
- name: ProfileUpdate
  property_count: 11
  slug: mixpanel-profileupdate
- name: ProjectMembership
  property_count: 3
  slug: mixpanel-project-membership
- name: ProjectMembership
  property_count: 3
  slug: mixpanel-projectmembership
- name: PropertySchema
  property_count: 4
  slug: mixpanel-propertyschema
- name: RetentionResponse
  property_count: 0
  slug: mixpanel-retention-response
- name: RetentionResponse
  property_count: 0
  slug: mixpanel-retentionresponse
- name: S3Config
  property_count: 4
  slug: mixpanel-s3config
- name: SchemaDefinition
  property_count: 6
  slug: mixpanel-schema-definition
- name: SchemaEntry
  property_count: 6
  slug: mixpanel-schema-entry
- name: SchemaDefinition
  property_count: 6
  slug: mixpanel-schemadefinition
- name: SchemaEntry
  property_count: 6
  slug: mixpanel-schemaentry
- name: SegmentationResponse
  property_count: 1
  slug: mixpanel-segmentation-response
- name: SegmentationResponse
  property_count: 1
  slug: mixpanel-segmentationresponse
- name: ServiceAccount
  property_count: 5
  slug: mixpanel-service-account
- name: ServiceAccountWithSecret
  property_count: 6
  slug: mixpanel-service-account-with-secret
- name: ServiceAccount
  property_count: 5
  slug: mixpanel-serviceaccount
- name: ServiceAccountWithSecret
  property_count: 1
  slug: mixpanel-serviceaccountwithsecret
- name: SnowflakeConfig
  property_count: 6
  slug: mixpanel-snowflakeconfig
- name: TableConfig
  property_count: 5
  slug: mixpanel-tableconfig
- name: TaskResponse
  property_count: 3
  slug: mixpanel-task-response
- name: TaskStatus
  property_count: 2
  slug: mixpanel-task-status
- name: TaskResponse
  property_count: 3
  slug: mixpanel-taskresponse
- name: TaskStatus
  property_count: 2
  slug: mixpanel-taskstatus
- name: TrackResponse
  property_count: 2
  slug: mixpanel-track-response
- name: TrackResponse
  property_count: 2
  slug: mixpanel-trackresponse
- name: UpdatePipelineRequest
  property_count: 4
  slug: mixpanel-update-pipeline-request
- name: UpdateWarehouseSourceRequest
  property_count: 3
  slug: mixpanel-update-warehouse-source-request
- name: UpdatePipelineRequest
  property_count: 4
  slug: mixpanel-updatepipelinerequest
- name: UpdateWarehouseSourceRequest
  property_count: 3
  slug: mixpanel-updatewarehousesourcerequest
- name: Mixpanel User Profile
  property_count: 2
  slug: mixpanel-user-profile
- name: WarehouseRun
  property_count: 6
  slug: mixpanel-warehouse-run
- name: WarehouseSource
  property_count: 7
  slug: mixpanel-warehouse-source
- name: WarehouseTable
  property_count: 4
  slug: mixpanel-warehouse-table
- name: WarehouseRun
  property_count: 6
  slug: mixpanel-warehouserun
- name: WarehouseSource
  property_count: 7
  slug: mixpanel-warehousesource
- name: WarehouseTable
  property_count: 4
  slug: mixpanel-warehousetable
json_structures:
- name: Mixpanel Structure
  property_count: 0
  slug: mixpanel-structure
jsonld:
- class_count: 0
  name: Mixpanel Context
  property_count: 10
  slug: mixpanel-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at mcp.mixpanel.com over HTTP.
  name: Mixpanel MCP Server
  slug: mixpanel
modified: '2026-05-30'
name: Mixpanel
nav: Providers
network: true
overview: 'Mixpanel publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Webhooks, Annotations API, Cohorts API, and 19 more. Tagged areas include Analytics, Data Analysis, Event Tracking, Product Analytics, and User Behavior.


  The Mixpanel catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Mixpanel''s developer surface includes documentation, API reference, authentication, developer portal, getting-started guide, changelog, signup flow, and 66 more developer resources.'
plans:
- name: Mixpanel Plans Pricing
  plan_count: 17
  slug: mixpanel-plans-pricing
- name: Mixpanel Price Estimates
  plan_count: 0
  slug: mixpanel-price-estimates
random_paper: 22
rate_limits:
- limit_count: 4
  name: Mixpanel Rate Limits
  slug: mixpanel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Mixpanel — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: mixpanel-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Mixpanel — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: mixpanel-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Mixpanel API Rules
  rule_count: 68
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 14
  slug: mixpanel-rules
score:
  band: exemplar
  composite: 67.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.06
  coverage:
    artifact_dirs: 45
    catalog_earned: 79.0
    catalog_earned_first_party: 12.0
    catalog_gap: 36.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 45.5
    contract_quality: 70.8
    developer_ergonomics: 65.7
    discoverability: 71.7
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 67.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mixpanel/mixpanel-2026-06-20T185622.png
security:
- kind: authentication
  name: Mixpanel Authentication
  slug: mixpanel-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Mixpanel Domain Security
  slug: mixpanel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mixpanel Vulnerability Disclosure
  slug: mixpanel-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 9
skills:
- name: create-dashboard
  slug: create-dashboard-2
- name: create-dashboard
  slug: create-dashboard-3
- name: create-dashboard
  slug: create-dashboard
- name: deep-research
  slug: deep-research-2
- name: deep-research
  slug: deep-research-3
- name: deep-research
  slug: deep-research
- name: tracking-implementation
  slug: tracking-implementation-2
- name: tracking-implementation
  slug: tracking-implementation-3
- name: tracking-implementation
  slug: tracking-implementation
slug: mixpanel
tags:
- Analytics
- Data Analysis
- Event Tracking
- Product Analytics
- User Behavior
website: https://www.mixpanel.com/
---
