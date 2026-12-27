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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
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
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 0
  name: Observe Agentic Access
  operation_count: 88
  slug: observeinc-agentic-access
  summary_line: 88 operations · 41 acting
api_count: 1
apis:
- description: Read-only subset of the Apache Iceberg REST Catalog protocol served under /v1/iceberg/catalog on each Observe tenant, authenticated with the same Observe API token. Implements the Apache Iceberg spec;
  name: Observe Apache Iceberg REST Catalog API
  slug: iceberg-rest-catalog
- baseURL: https://{customerid}.observeinc.com
  baseurl_source: declared
  description: Query monitor alerts. Learn more about [alerts](https://docs.observeinc.com/docs/work-with-alerts).
  name: Observe Alert API
  phrasing_intents:
  - id: GetAlert
    intent: Get a single alert by id
    question: How do I look up one alert's details by its id?
  - id: ListAlerts
    intent: List monitor alerts
    question: Which monitors fired alerts in the last 24 hours?
  phrasing_ops: 2
  slug: observeinc-alert-api
- baseURL: https://{customerid}.observeinc.com
  baseurl_source: declared
  description: The APM API from Observe — 3 operation(s) for apm.
  name: Observe APM API
  phrasing_intents:
  - id: GetApmInvocationGraph
    intent: Get the service dependency graph
    question: How do I see which services call each other over a time window?
  - id: ListApmEnvironments
    intent: List environments with telemetry
    question: Which environments have active telemetry in a time window?
  - id: ListApmServices
    intent: List services with RED metrics
    question: Which services have RED metrics for a time window?
  phrasing_ops: 3
  slug: observeinc-apm-api
- baseURL: https://{customerid}.observeinc.com
  baseurl_source: declared
  description: The Dashboards API from Observe — 2 operation(s) for dashboards.
  name: Observe Dashboards API
  phrasing_intents:
  - id: CreateDashboard
    intent: Create a dashboard
    question: How do I create a new dashboard?
  - id: ListDashboards
    intent: List dashboards
    question: Which dashboards do I have access to?
  - id: DeleteDashboard
    intent: Delete a dashboard
    question: How do I delete a dashboard?
  - id: GetDashboard
    intent: Get a dashboard
    question: How do I view a dashboard's full definition?
  - id: UpdateDashboard
    intent: Update a dashboard
    question: How do I rename a dashboard?
  phrasing_ops: 5
  slug: observeinc-dashboards-api
- baseURL: https://{customerid}.observeinc.com
  baseurl_source: declared
  description: Manage datasets. Learn more about [datasets](https://docs.observeinc.com/en/latest/content/reference/ObserveKeyConcepts.html#datasets)..
  name: Observe Dataset API
  phrasing_intents:
  - id: GetDataset
    intent: Get a dataset by ID
    question: How do I look up a dataset by its ID?
  - id: GetDatasetGraph
    intent: Get the lineage neighborhood around a dataset
    question: Which datasets feed into a given dataset or are fed by it?
  - id: GetDatasetStats
    intent: Get distinct value counts for dataset attributes
    question: How many distinct values does a column have across my datasets?
  - id: ListDatasetGraph
    intent: Get the full dataset graph
    question: Can I get every dataset and its transform and foreign-key edges in one call?
  - id: ListDatasets
    intent: List datasets
    question: Which datasets do I have read access to?
  phrasing_ops: 5
  slug: observeinc-dataset-api
- baseURL: https://{customerid}.observeinc.com
  baseurl_source: declared
  description: Legacy dataset endpoints. Will be deprecated in the future.
  name: Observe Dataset Legacy API
  phrasing_intents:
  - id: getDatasetById
    intent: Get a dataset by id (legacy)
    question: How do I look up a dataset's details by its id?
  - id: listDatasets
    intent: List datasets (legacy)
    question: Which datasets exist in my workspace?
  phrasing_ops: 2
  slug: observeinc-dataset-legacy-api
- baseURL: https://{customerid}.observeinc.com
  baseurl_source: declared
  description: Manage dataset query filters. Learn more about [dataset query filters](https://docs.observeinc.com/docs/dataset-query-filters).
  name: Observe Dataset Query Filter API
  phrasing_intents:
  - id: CreateDatasetQueryFilter
    intent: Create a dataset query filter
    question: How do I save a reusable filter on a dataset?
  - id: ListDatasetQueryFilters
    intent: List a dataset's query filters
    question: What filters are defined on a dataset?
  - id: DeleteDatasetQueryFilter
    intent: Delete a dataset query filter
    question: How do I remove a filter from a dataset?
  - id: GetDatasetQueryFilterById
    intent: Get a dataset query filter
    question: How do I look up one dataset filter by ID?
  - id: UpdateDatasetQueryFilter
    intent: Update a dataset query filter
    question: How do I rename or disable an existing dataset filter?
  phrasing_ops: 5
  slug: observeinc-dataset-query-filter-api
- baseURL: https://{customerid}.observeinc.com
  baseurl_source: declared
  description: Semantic search across Observe's built-in documentation.
  name: Observe Documentation API
  phrasing_intents:
  - id: SearchDocumentation
    intent: Search Observe documentation with a question
    question: How do I find documentation about a feature by asking a natural-language question?
  phrasing_ops: 1
  slug: observeinc-documentation-api
- baseURL: https://{customerid}.observeinc.com
  baseurl_source: declared
  description: Manage drop filters used to reduce ingest volume by dropping a configurable fraction of observations matching an OPAL predicate. Learn more about [drop filters](https://docs.observeinc.com/docs/drop-f
  name: Observe Drop Filters API
  phrasing_intents:
  - id: CreateIngestFilter
    intent: Create a drop filter
    question: How do I drop observations that match a condition?
  - id: ListIngestFilters
    intent: List drop filters
    question: Which drop filters are configured for my customer?
  - id: DeleteIngestFilter
    intent: Delete a drop filter
    question: How do I remove a drop filter?
  - id: GetIngestFilter
    intent: Get a drop filter
    question: What pipeline and drop rate does a specific drop filter use?
  - id: UpdateIngestFilter
    intent: Update a drop filter
    question: Can I change the drop rate of an existing drop filter?
  - id: ListFilterableDatasets
    intent: List datasets eligible for drop filtering
    question: Which datasets can I attach drop filters to?
  - id: ValidateIngestFilterExpression
    intent: Validate a drop filter pipeline
    question: Will my OPAL pipeline compile against the dataset schema?
  phrasing_ops: 7
  slug: observeinc-drop-filters-api
- baseURL: https://{customerid}.observeinc.com
  baseurl_source: declared
  description: Export query results from Observe.
  name: Observe Export API
  phrasing_intents:
  - id: exportQuery
    intent: Run an OPAL query and return results
    question: How do I run an OPAL query and get the results back as CSV or NDJSON?
  - id: exportQueryPage
    intent: Fetch the next page of a paginated query
    question: How do I fetch the next page of a paginated OPAL query result?
  - id: exportWorksheet
    intent: Export worksheet data
    question: How do I export the data behind a worksheet?
  phrasing_ops: 3
  slug: observeinc-export-api
- baseURL: https://{customerid}.observeinc.com
  baseurl_source: declared
  description: The Ingest Routes API from Observe — 2 operation(s) for ingest routes.
  name: Observe Ingest Routes API
  phrasing_intents:
  - id: CreateIngestRoute
    intent: Create an ingest route
    question: How do I route incoming data of a type to a destination dataset?
  - id: ListIngestRoutes
    intent: List ingest routes for a type
    question: What ingest routes are configured for a given source type?
  - id: UpdateIngestRoutePriorities
    intent: Reorder ingest routes by priority
    question: How do I change which ingest route matches incoming data first?
  - id: DeleteIngestRoute
    intent: Delete an ingest route
    question: How do I remove an ingest route?
  - id: GetIngestRoute
    intent: Get one ingest route
    question: How do I see the pipeline and destination of a single ingest route?
  - id: UpdateIngestRoute
    intent: Update an ingest route
    question: How do I change the destination of an existing ingest route?
  phrasing_ops: 6
  slug: observeinc-ingest-routes-api
- baseURL: https://{customerid}.observeinc.com
  baseurl_source: declared
  description: The Ingest Tokens API from Observe — 2 operation(s) for ingest tokens.
  name: Observe Ingest Tokens API
  phrasing_intents:
  - id: CreateIngestToken
    intent: Create an ingest token
    question: How do I get a new ingest token for my logs?
  - id: ListIngestTokens
    intent: List ingest tokens
    question: Which ingest tokens does my customer have?
  - id: DeleteIngestToken
    intent: Delete an ingest token
    question: How do I revoke an ingest token?
  - id: GetIngestToken
    intent: Get an ingest token
    question: What are the details of one ingest token?
  - id: UpdateIngestToken
    intent: Update an ingest token
    question: Can I rename an ingest token?
  phrasing_ops: 5
  slug: observeinc-ingest-tokens-api
- baseURL: https://{customerid}.observeinc.com
  baseurl_source: declared
  description: Manage api tokens. Learn more about [api tokens](https://docs.observeinc.com/en/latest/content/reference/ObserveAPIAuth.html).
  name: Observe Login API
  phrasing_intents:
  - id: generateAPIToken
    intent: Generate an API token for a local user
    question: How do I get an API token for a local user with a password?
  - id: pollDelegatedLogin
    intent: Check a pending delegated login request
    question: Has the user finished approving the delegated login request?
  - id: startDelegatedLogin
    intent: Start a delegated auth token creation flow
    question: How do I generate an auth token for an external tool through Observe?
  phrasing_ops: 3
  slug: observeinc-login-api
- baseURL: https://{customerid}.observeinc.com
  baseurl_source: declared
  description: The Metrics API from Observe — 1 operation(s) for metrics.
  name: Observe Metrics API
  phrasing_intents:
  - id: ListMetrics
    intent: List metrics
    question: Which metrics are defined or auto-discovered in my metric datasets?
  phrasing_ops: 1
  slug: observeinc-metrics-api
- baseURL: https://{customerid}.observeinc.com
  baseurl_source: declared
  description: Manage monitors. Learn more about [monitors](https://docs.observeinc.com/en/latest/content/monitors/MonitorsIntro.html).
  name: Observe Monitor API
  phrasing_intents:
  - id: createMonitor
    intent: Create a monitor
    question: How do I create a monitor with a condition and actions?
  - id: ListMonitors
    intent: List monitors
    question: Which monitors are set up in Observe?
  - id: createMonitorMuteRule
    intent: Create a monitor mute rule
    question: How do I mute a monitor for a schedule?
  - id: listMonitorMuteRules
    intent: List monitor mute rules
    question: What mute rules are on my monitors?
  - id: deleteMonitor
    intent: Delete a monitor
    question: How do I delete a monitor?
  - id: GetMonitor
    intent: Get a monitor
    question: What rule and actions define a monitor?
  - id: updateMonitor
    intent: Update a monitor
    question: Can I disable a monitor without deleting it?
  - id: deleteMonitorMuteRule
    intent: Delete a monitor mute rule
    question: How do I remove a monitor mute rule?
  phrasing_ops: 10
  slug: observeinc-monitor-api
- baseURL: https://{customerid}.observeinc.com
  baseurl_source: declared
  description: Manage monitor mute rules. Mute rules suppress alert notifications for one or more monitors during a defined time window. Learn more about [monitor mute rules](https://docs.observeinc.com/docs/mute-a-
  name: Observe Monitor Mute API
  phrasing_intents:
  - id: CreateMonitorMute
    intent: Mute monitors for a period
    question: How do I silence a set of monitors for a while?
  - id: ListMonitorMutes
    intent: List monitor mute rules
    question: Which monitors are currently muted across my fleet?
  - id: DeleteMonitorMute
    intent: Delete a monitor mute rule
    question: How do I remove a monitor mute I no longer need?
  - id: GetMonitorMute
    intent: Get a monitor mute rule
    question: What schedule and target does a specific monitor mute have?
  - id: UpdateMonitorMute
    intent: Change a monitor mute rule
    question: Can I change the schedule of an existing monitor mute?
  phrasing_ops: 5
  slug: observeinc-monitormute-api
- baseURL: https://{customerid}.observeinc.com
  baseurl_source: declared
  description: Search for object tags on objects such as dashboards, datasets, worksheets, etc.
  name: Observe Object Tags API
  phrasing_intents:
  - id: SearchObjectTagKeys
    intent: Find tag keys used across objects
    question: Which tag keys are used across dashboards, datasets and worksheets?
  - id: SearchObjectTagValues
    intent: Find values for a tag key
    question: What values are used for a particular tag key?
  phrasing_ops: 2
  slug: observeinc-objecttags-api
- baseURL: https://{customerid}.observeinc.com
  baseurl_source: declared
  description: Manage reference tables. Learn more about [reference tables](https://docs.observeinc.com/en/latest/content/reference/ReferenceTables.html).
  name: Observe Reference Tables API
  phrasing_intents:
  - id: CreateReferenceTable
    intent: Create a reference table
    question: How do I upload a CSV as a reference table?
  - id: QueryReferenceTables
    intent: List reference tables
    question: Which reference tables exist in my account?
  - id: DeleteReferenceTable
    intent: Delete a reference table
    question: How do I delete a reference table?
  - id: GetReferenceTable
    intent: Get a reference table
    question: What are the details of one reference table?
  - id: UpdateReferenceTable
    intent: Replace a reference table
    question: How do I overwrite a reference table's data?
  - id: UpdateReferenceTableMetadata
    intent: Rename or relabel a reference table
    question: Can I change the label or description of a reference table?
  phrasing_ops: 6
  slug: observeinc-referencetables-api
- baseURL: https://{customerid}.observeinc.com
  baseurl_source: declared
  description: Manage custom AI agent skills for the AI-SRE agent.
  name: Observe Skills API
  phrasing_intents:
  - id: CreateSkill
    intent: Create a skill
    question: How do I create a new skill?
  - id: ListSkills
    intent: List skills
    question: Which skills are available to me?
  - id: DeleteSkill
    intent: Delete a skill
    question: How do I delete a skill?
  - id: GetSkill
    intent: Get a skill
    question: How do I read a skill's content?
  - id: UpdateSkill
    intent: Update a skill
    question: How do I change a skill's content?
  phrasing_ops: 5
  slug: observeinc-skills-api
- baseURL: https://{customerid}.observeinc.com
  baseurl_source: declared
  description: The Tags API from Observe — 1 operation(s) for tags.
  name: Observe Tags API
  phrasing_intents:
  - id: ListDatasetTags
    intent: List dataset tags
    question: Which tags are defined across my datasets?
  phrasing_ops: 1
  slug: observeinc-tags-api
- baseURL: https://{customerid}.observeinc.com/v1/iceberg/catalog
  baseurl_source: declared
  description: Manage service accounts and api tokens. Learn more about service accounts.
  name: Observe Service Accounts API
  phrasing_intents:
  - id: CreateApiToken
    intent: Create an API token for a service account
    question: How do I issue a new API token for a service account?
  - id: ListApiTokens
    intent: List API tokens for a service account
    question: Which API tokens exist for a service account?
  - id: CreateServiceAccount
    intent: Create a service account
    question: How do I create a new service account?
  - id: ListServiceAccounts
    intent: List service accounts
    question: What service accounts exist in my organization?
  - id: DeleteApiToken
    intent: Delete an API token of a service account
    question: How do I revoke an API token from a service account?
  - id: GetApiToken
    intent: Get an API token of a service account
    question: How do I view one API token on a service account?
  - id: UpdateApiToken
    intent: Update an API token of a service account
    question: How do I rename or disable a service account's API token?
  - id: DeleteServiceAccount
    intent: Delete a service account
    question: How do I delete a service account?
  phrasing_ops: 10
  slug: observeinc-service-accounts-api
- baseURL: https://{customerid}.observeinc.com/v1/iceberg/catalog
  baseurl_source: declared
  description: The Tag Values API from Observe — 1 operation(s) for tag values.
  name: Observe Tag Values API
  phrasing_intents:
  - id: SearchTagValues
    intent: Search tag values
    question: How do I find tag values that match a text query?
  phrasing_ops: 1
  slug: observeinc-tag-values-api
artifact_total: 79
common:
- group: commercial
  href: https://artifacts.apis.io/observeinc/finops/observeinc-finops.yml
  title: ''
  type: FinOps
  url: finops/observeinc-finops.yml
- group: auth
  href: https://artifacts.apis.io/observeinc/well-known/observeinc-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/observeinc-www-security.txt
- group: auth
  href: https://artifacts.apis.io/observeinc/well-known/observeinc-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/observeinc-status-security.txt
- group: build
  href: https://artifacts.apis.io/observeinc/integrations/observeinc-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/observeinc-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/observeinc/capabilities/observeinc-capability-edges.yml
  title: Observe Business Capability Map
  type: CapabilityMap
  url: capabilities/observeinc-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/observeinc/plans/observeinc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/observeinc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/observeinc/lifecycle/observeinc-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/observeinc-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/observeinc/agentic-access/observeinc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/observeinc-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/observeinc/rate-limits/observeinc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/observeinc-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/observeinc/rules/observeinc-rules.yml
  title: ''
  type: Spectral
  url: rules/observeinc-rules.yml
- group: design
  href: https://artifacts.apis.io/observeinc/json-ld/observeinc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/observeinc-context.jsonld
- group: design
  href: https://artifacts.apis.io/observeinc/vocabulary/observeinc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/observeinc-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/observeinc/data-model/observeinc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/observeinc-data-model.yml
- group: build
  href: https://artifacts.apis.io/observeinc/cli/observeinc-cli.yml
  title: ''
  type: CLI
  url: cli/observeinc-cli.yml
- group: operate
  href: https://artifacts.apis.io/observeinc/changelog/observeinc-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/observeinc-changelog.yml
- group: design
  href: https://artifacts.apis.io/observeinc/lifecycle/observeinc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/observeinc-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/observeinc/errors/observeinc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/observeinc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/observeinc/conformance/observeinc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/observeinc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/observeinc/llms/observeinc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/observeinc-llms.txt
- group: agent
  href: https://artifacts.apis.io/observeinc/mcp/observeinc-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/observeinc-mcp.yml
- group: agent
  href: https://artifacts.apis.io/observeinc/well-known/observeinc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/observeinc-well-known.yml
- group: other
  href: https://artifacts.apis.io/observeinc/hosts/observeinc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/observeinc-hosts.yml
- group: other
  href: https://artifacts.apis.io/observeinc/vendors/observeinc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/observeinc-vendors.yml
- group: build
  href: https://artifacts.apis.io/observeinc/packages/observeinc-packages.yml
  title: ''
  type: SDKs
  url: packages/observeinc-packages.yml
- group: build
  href: https://artifacts.apis.io/observeinc/packages/observeinc-packages.yml
  title: ''
  type: Packages
  url: packages/observeinc-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.snowflake.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.snowflake.com/en/news/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.observeinc.com/docs/google-cloud-platform-quickstart-1
- group: auth
  href: https://artifacts.apis.io/observeinc/authentication/observeinc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/observeinc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/observeinc/security/observeinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/observeinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.observeinc.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.observeinc.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.observeinc.com/reference/how-you-can-interact-with-the-observe-api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.observeinc.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.snowflake.com/en/legal/privacy/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://www.snowflake.com/en/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.snowflake.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.snowflake.com/en/pricing-options/
- group: start
  title: ''
  type: SignUp
  url: https://signup.snowflake.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/observeinc
- group: company
  title: ''
  type: Blog
  url: https://www.snowflake.com/en/blog/product-and-technology/?tags=blog%2Fproduct-and-technology%2Fobservability
- group: commercial
  href: https://artifacts.apis.io/observeinc/terms/observeinc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/observeinc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/observeinc/eligibility/observeinc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/observeinc-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/observeinc/data-license/observeinc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/observeinc-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/observeinc/observe-claude-code-skill-example
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/observeinc/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/observeinc/observe-agent
created: '2026-10-13'
description: 'Observe (Observe, Inc., now "Observe by Snowflake" following its acquisition by Snowflake; www.observeinc.com redirects to snowflake.com/en/product/observe) is an observability platform for logs, metrics, traces and APM built on a data lake and the OPAL query language. Its developer surface lives on docs.observeinc.com: a tenant-scoped REST API (https://{customerid}.observeinc.com/v1, bearer "<customerid> <token>") covering monitors, datasets, ingest and API tokens, reference tables, service accounts and query export, with date-based Observe-Api-Version response versioning; a read-only Apache Iceberg REST Catalog endpoint; a tenant MCP server; a CLI; and a Terraform provider. Snowflake''s own APIs are not credited here.'
finops:
- has_sources: true
  method: derived
  name: Observe Finops
  primary_unit: ''
  service_category: ''
  slug: observeinc-finops
  template: true
image: https://www.snowflake.com/content/dam/snowflake-site/general/technical/default-og-image/snowflake-social-share.png
json_schemas:
- name: AlertResource
  property_count: 17
  slug: observeinc-alert-resource
- name: ApiTokenCreateRequest
  property_count: 4
  slug: observeinc-api-token-create-request
- name: ApiTokenObject
  property_count: 11
  slug: observeinc-api-token-resource
- name: ApmEnvironmentsListResponse
  property_count: 3
  slug: observeinc-apm-environments-list-response
- name: ApmInvocationGraphResponse
  property_count: 3
  slug: observeinc-apm-invocation-graph-response
- name: ApmServicesListResponse
  property_count: 3
  slug: observeinc-apm-services-list-response
- name: DashboardCreateRequest
  property_count: 6
  slug: observeinc-dashboard-create-request
- name: DashboardListResponse
  property_count: 3
  slug: observeinc-dashboard-list-response
- name: DashboardResource
  property_count: 12
  slug: observeinc-dashboard-resource
- name: DashboardUpdateRequest
  property_count: 6
  slug: observeinc-dashboard-update-request
- name: DatasetLegacy-Resource
  property_count: 3
  slug: observeinc-dataset-legacy-resource
- name: DatasetQueryFilter
  property_count: 14
  slug: observeinc-dataset-query-filter-resource
- name: DatasetResource
  property_count: 40
  slug: observeinc-dataset-resource
- name: DocumentationSearchRequest
  property_count: 3
  slug: observeinc-documentation-search-request
- name: DocumentationSearchResponse
  property_count: 2
  slug: observeinc-documentation-search-response
- name: IngestFiltersObject
  property_count: 14
  slug: observeinc-ingest-filters-resource
- name: IngestRoutesObject
  property_count: 12
  slug: observeinc-ingest-routes-resource
- name: IngestTokenCreateRequest
  property_count: 2
  slug: observeinc-ingest-token-create-request
- name: IngestTokenCreateResponse
  property_count: 10
  slug: observeinc-ingest-token-create-response
- name: IngestTokenListResponse
  property_count: 2
  slug: observeinc-ingest-token-list-response
- name: IngestTokenObject
  property_count: 9
  slug: observeinc-ingest-token-resource
- name: IngestTokenUpdateRequest
  property_count: 3
  slug: observeinc-ingest-token-update-request
- name: InputDefinition
  property_count: 6
  slug: observeinc-input-definition
- name: MetricListResponse
  property_count: 2
  slug: observeinc-metric-list-response
- name: MonitorMuteCreateRequest
  property_count: 5
  slug: observeinc-monitor-mute-create-request
- name: MonitorMuteListResponse
  property_count: 2
  slug: observeinc-monitor-mute-list-response
- name: MonitorMuteResource
  property_count: 12
  slug: observeinc-monitor-mute-resource
- name: MonitorMuteUpdateRequest
  property_count: 5
  slug: observeinc-monitor-mute-update-request
- name: MonitorResource
  property_count: 37
  slug: observeinc-monitor-resource
- name: ObjectTagKeysSearchResponse
  property_count: 1
  slug: observeinc-object-tag-keys-search-response
- name: ObjectTagValuesSearchResponse
  property_count: 1
  slug: observeinc-object-tag-values-search-response
- name: ParameterArray
  property_count: 0
  slug: observeinc-parameter-array
- name: ParameterValueArray
  property_count: 0
  slug: observeinc-parameter-value-array
- name: ReferenceTableMessageResponse
  property_count: 1
  slug: observeinc-reference-tables-message-response
- name: ReferenceTableMetadataPatch
  property_count: 3
  slug: observeinc-reference-tables-table-metadata-patch
- name: ReferenceTableMetadata
  property_count: 4
  slug: observeinc-reference-tables-table-metadata
- name: ReferenceTable
  property_count: 15
  slug: observeinc-reference-tables-table
- name: ServiceAccountCreateRequest
  property_count: 3
  slug: observeinc-service-account-create-request
- name: ServiceAccountListResponse
  property_count: 2
  slug: observeinc-service-account-list-response
- name: ServiceAccountObject
  property_count: 11
  slug: observeinc-service-account-resource
- name: ServiceAccountUpdateRequest
  property_count: 4
  slug: observeinc-service-account-update-request
- name: SkillCreateRequest
  property_count: 4
  slug: observeinc-skill-create-request
- name: SkillListResponse
  property_count: 2
  slug: observeinc-skill-list-response
- name: SkillResource
  property_count: 9
  slug: observeinc-skill-resource
- name: SkillUpdateRequest
  property_count: 4
  slug: observeinc-skill-update-request
- name: StagePresentationInput
  property_count: 4
  slug: observeinc-stage-presentation-input
- name: TagListResponse
  property_count: 2
  slug: observeinc-tag-list-response
- name: TagValuesResponse
  property_count: 2
  slug: observeinc-tag-values-response
jsonld:
- class_count: 120
  name: Observeinc Context
  property_count: 277
  slug: observeinc-context
layout: provider
mcp_servers:
- description: Tenant-hosted MCP server that lets AI agents investigate incidents, explore logs, metrics and traces, search Datasets, list alerts and monitors, generate OPAL queries and inspect APM service maps. OAu
  name: Observe by Snowflake MCP Server
  slug: observe-by-snowflake-mcp-server
modified: '2026-10-13'
name: Observe
nav: Providers
network: true
overview: 'Observe publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Alert API, APM API, Dashboards API, and 19 more. Tagged areas include Company, Observability, Monitoring, Logs, and Metrics.


  The Observe catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Observe''s developer surface includes CLI, changelog, getting-started guide, authentication, documentation, API reference, support, and 40 more developer resources.'
plans:
- name: Observe Plans Pricing
  plan_count: 4
  slug: observeinc-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 4
  name: Observe Rate Limits
  slug: observeinc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Observe API Rules
  rule_count: 65
  severity_counts:
    error: 42
    hint: 0
    info: 8
    warn: 15
  slug: observeinc-rules
score:
  band: exemplar
  composite: 67.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 15.1
      score: 32.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.72
  coverage:
    artifact_dirs: 39
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 76.6
    developer_ergonomics: 54.0
    discoverability: 86.7
    operational_transparency: 71.4
  previous_composite: 67.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/observeinc/observeinc-2026-11-03T140414.png
security:
- kind: authentication
  name: Observe Authentication
  slug: observeinc-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Observe Domain Security
  slug: observeinc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: observeinc
tags:
- Company
- Observability
- Monitoring
- Logs
- Metrics
- Traces
- APM
- Snowflake
website: https://www.observeinc.com
---
