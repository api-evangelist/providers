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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 35.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 40
  human_in_the_loop: 3
  name: Amazon Athena Agentic Access
  operation_count: 70
  slug: amazon-athena-agentic-access
  summary_line: 70 operations · 40 acting · 3 human-in-the-loop
api_count: 15
apis:
- baseURL: https://athena.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for managing data catalogs
  name: Amazon Athena Data Catalogs API
  slug: amazon-athena-data-catalogs-api
- baseURL: https://athena.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for listing databases in a data catalog
  name: Amazon Athena Databases API
  slug: amazon-athena-databases-api
- baseURL: https://athena.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for creating and managing saved SQL queries
  name: Amazon Athena Named Queries API
  slug: amazon-athena-named-queries-api
- baseURL: https://athena.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for managing prepared SQL statements
  name: Amazon Athena Prepared Statements API
  slug: amazon-athena-prepared-statements-api
- baseURL: https://athena.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for running and managing SQL query executions
  name: Amazon Athena Query Executions API
  slug: amazon-athena-query-executions-api
- baseURL: https://athena.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for listing and getting table metadata
  name: Amazon Athena Table Metadata API
  slug: amazon-athena-table-metadata-api
- baseURL: https://athena.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for managing resource tags
  name: Amazon Athena Tags API
  slug: amazon-athena-tags-api
- baseURL: https://athena.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for managing Athena work groups
  name: Amazon Athena Work Groups API
  slug: amazon-athena-work-groups-api
- baseURL: https://athena.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Athena Calculation Execution API from Amazon Athena — 4 operation(s) for athena calculation execution.
  name: Amazon Athena Athena Calculation Execution API
  slug: amazon-athena-calculation-execution-api
- baseURL: https://athena.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Athena Capacity Reservation API from Amazon Athena — 6 operation(s) for athena capacity reservation.
  name: Amazon Athena Athena Capacity Reservation API
  slug: amazon-athena-capacity-reservation-api
- baseURL: https://athena.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Athena Notebook API from Amazon Athena — 5 operation(s) for athena notebook.
  name: Amazon Athena Athena Notebook API
  slug: amazon-athena-notebook-api
- baseURL: https://athena.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Athena Notebook Metadata API from Amazon Athena — 3 operation(s) for athena notebook metadata.
  name: Amazon Athena Athena Notebook Metadata API
  slug: amazon-athena-notebook-metadata-api
- baseURL: https://athena.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Athena Operations API from Amazon Athena — 17 operation(s) for athena operations.
  name: Amazon Athena Athena Operations API
  slug: amazon-athena-operations-api
- baseURL: https://athena.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Athena Session API from Amazon Athena — 3 operation(s) for athena session.
  name: Amazon Athena Athena Session API
  slug: amazon-athena-session-api
- baseURL: https://athena.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Athena System Table Configuration API from Amazon Athena — 4 operation(s) for athena system table configuration.
  name: Amazon Athena Athena System Table Configuration API
  slug: amazon-athena-system-table-configuration-api
artifact_total: 401
collections:
- collection_type: open
  name: Amazon Athena Data Catalogs API
  slug: open-amazon-athena-data-catalogs-api
- collection_type: open
  name: Amazon Athena Data Catalogs Databases API
  slug: open-amazon-athena-databases-api
- collection_type: open
  name: Amazon Athena Data Catalogs Named Queries API
  slug: open-amazon-athena-named-queries-api
- collection_type: open
  name: Amazon Athena Data Catalogs Prepared Statements API
  slug: open-amazon-athena-prepared-statements-api
- collection_type: open
  name: Amazon Athena Data Catalogs Query Executions API
  slug: open-amazon-athena-query-executions-api
- collection_type: open
  name: Amazon Athena Data Catalogs Table Metadata API
  slug: open-amazon-athena-table-metadata-api
- collection_type: open
  name: Amazon Athena Data Catalogs Tags API
  slug: open-amazon-athena-tags-api
- collection_type: open
  name: Amazon Athena Data Catalogs Work Groups API
  slug: open-amazon-athena-work-groups-api
- collection_type: open
  name: Amazon Athena API
  slug: open-amazon-athena
common:
- group: design
  href: https://artifacts.apis.io/amazon-athena/rules/amazon-athena-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-athena-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-athena/rules/amazon-athena-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-athena-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-athena/rules/amazon-athena-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-athena-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-athena/json-ld/amazon-athena-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-athena-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-athena/vocabulary/amazon-athena-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-athena-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-athena/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-athena/data-model/amazon-athena-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-athena-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-athena/cli/amazon-athena-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-athena-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-athena/conventions/amazon-athena-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-athena-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-athena/conventions/amazon-athena-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-athena-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: design
  href: https://artifacts.apis.io/amazon-athena/lifecycle/amazon-athena-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-athena-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-athena/errors/amazon-athena-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-athena-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-athena/conformance/amazon-athena-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-athena-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-athena/llms/amazon-athena-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-athena-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-athena/well-known/amazon-athena-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-athena-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-athena/well-known/amazon-athena-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-athena-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-athena/hosts/amazon-athena-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-athena-hosts.yml
- group: build
  href: https://artifacts.apis.io/amazon-athena/integrations/amazon-athena-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amazon-athena-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-athena/vendors/amazon-athena-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-athena-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-athena/packages/amazon-athena-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-athena-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-athena/packages/amazon-athena-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-athena-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.amazon.com/terms-and-agreements
- group: operate
  title: ''
  type: Support
  url: https://console.aws.amazon.com/support/home/?nc1=f_dr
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
  type: GettingStarted
  url: https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/what-is-rds
- group: docs
  title: ''
  type: Documentation
  url: https://developer.amazon.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: auth
  href: https://artifacts.apis.io/amazon-athena/security/amazon-athena-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-athena-trust-center.yml
- group: other
  href: https://artifacts.apis.io/amazon-athena/capabilities/amazon-athena-capability-edges.yml
  title: Amazon Athena Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-athena-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-athena/plans/amazon-athena-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-athena-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-athena/rate-limits/amazon-athena-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-athena-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-athena/finops/amazon-athena-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-athena-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/athena/
- group: agent
  href: https://artifacts.apis.io/amazon-athena/agentic-access/amazon-athena-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-athena-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-athena/security/amazon-athena-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-athena-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-athena/security/amazon-athena-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-athena-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-athena/authentication/amazon-athena-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-athena-authentication.yml
created: '2024-01-15'
description: Amazon Athena is an interactive query service that makes it easy to analyze data in Amazon S3 using standard SQL. Athena is serverless, so there is no infrastructure to manage, and you pay only for the queries that you run.
examples:
- key_count: 3
  name: Athena Athena Error Example
  slug: athena-athena-error-example
- key_count: 3
  name: Athena Batch Get Named Query Input Example
  slug: athena-batch-get-named-query-input-example
- key_count: 3
  name: Athena Batch Get Named Query Output Example
  slug: athena-batch-get-named-query-output-example
- key_count: 3
  name: Athena Batch Get Query Execution Input Example
  slug: athena-batch-get-query-execution-input-example
- key_count: 3
  name: Athena Batch Get Query Execution Output Example
  slug: athena-batch-get-query-execution-output-example
- key_count: 3
  name: Athena Column Example
  slug: athena-column-example
- key_count: 3
  name: Athena Column Info Example
  slug: athena-column-info-example
- key_count: 3
  name: Athena Create Data Catalog Input Example
  slug: athena-create-data-catalog-input-example
- key_count: 3
  name: Athena Create Data Catalog Output Example
  slug: athena-create-data-catalog-output-example
- key_count: 3
  name: Athena Create Named Query Input Example
  slug: athena-create-named-query-input-example
- key_count: 3
  name: Athena Create Named Query Output Example
  slug: athena-create-named-query-output-example
- key_count: 3
  name: Athena Create Prepared Statement Input Example
  slug: athena-create-prepared-statement-input-example
- key_count: 3
  name: Athena Create Prepared Statement Output Example
  slug: athena-create-prepared-statement-output-example
- key_count: 3
  name: Athena Create Work Group Input Example
  slug: athena-create-work-group-input-example
- key_count: 3
  name: Athena Create Work Group Output Example
  slug: athena-create-work-group-output-example
- key_count: 3
  name: Athena Data Catalog Example
  slug: athena-data-catalog-example
- key_count: 3
  name: Athena Data Catalog Summary Example
  slug: athena-data-catalog-summary-example
- key_count: 3
  name: Athena Database Example
  slug: athena-database-example
- key_count: 3
  name: Athena Datum Example
  slug: athena-datum-example
- key_count: 3
  name: Athena Delete Data Catalog Input Example
  slug: athena-delete-data-catalog-input-example
- key_count: 3
  name: Athena Delete Data Catalog Output Example
  slug: athena-delete-data-catalog-output-example
- key_count: 3
  name: Athena Delete Named Query Input Example
  slug: athena-delete-named-query-input-example
- key_count: 3
  name: Athena Delete Named Query Output Example
  slug: athena-delete-named-query-output-example
- key_count: 3
  name: Athena Delete Prepared Statement Input Example
  slug: athena-delete-prepared-statement-input-example
- key_count: 3
  name: Athena Delete Prepared Statement Output Example
  slug: athena-delete-prepared-statement-output-example
- key_count: 3
  name: Athena Delete Work Group Input Example
  slug: athena-delete-work-group-input-example
- key_count: 3
  name: Athena Delete Work Group Output Example
  slug: athena-delete-work-group-output-example
- key_count: 3
  name: Athena Encryption Configuration Example
  slug: athena-encryption-configuration-example
- key_count: 3
  name: Athena Engine Version Example
  slug: athena-engine-version-example
- key_count: 3
  name: Athena Get Data Catalog Input Example
  slug: athena-get-data-catalog-input-example
- key_count: 3
  name: Athena Get Data Catalog Output Example
  slug: athena-get-data-catalog-output-example
- key_count: 3
  name: Athena Get Database Input Example
  slug: athena-get-database-input-example
- key_count: 3
  name: Athena Get Database Output Example
  slug: athena-get-database-output-example
- key_count: 3
  name: Athena Get Named Query Input Example
  slug: athena-get-named-query-input-example
- key_count: 3
  name: Athena Get Named Query Output Example
  slug: athena-get-named-query-output-example
- key_count: 3
  name: Athena Get Prepared Statement Input Example
  slug: athena-get-prepared-statement-input-example
- key_count: 3
  name: Athena Get Prepared Statement Output Example
  slug: athena-get-prepared-statement-output-example
- key_count: 3
  name: Athena Get Query Execution Input Example
  slug: athena-get-query-execution-input-example
- key_count: 3
  name: Athena Get Query Execution Output Example
  slug: athena-get-query-execution-output-example
- key_count: 3
  name: Athena Get Query Results Input Example
  slug: athena-get-query-results-input-example
- key_count: 3
  name: Athena Get Query Results Output Example
  slug: athena-get-query-results-output-example
- key_count: 3
  name: Athena Get Query Runtime Statistics Input Example
  slug: athena-get-query-runtime-statistics-input-example
- key_count: 3
  name: Athena Get Query Runtime Statistics Output Example
  slug: athena-get-query-runtime-statistics-output-example
- key_count: 3
  name: Athena Get Table Metadata Input Example
  slug: athena-get-table-metadata-input-example
- key_count: 3
  name: Athena Get Table Metadata Output Example
  slug: athena-get-table-metadata-output-example
- key_count: 3
  name: Athena Get Work Group Input Example
  slug: athena-get-work-group-input-example
- key_count: 3
  name: Athena Get Work Group Output Example
  slug: athena-get-work-group-output-example
- key_count: 3
  name: Athena List Data Catalogs Input Example
  slug: athena-list-data-catalogs-input-example
- key_count: 3
  name: Athena List Data Catalogs Output Example
  slug: athena-list-data-catalogs-output-example
- key_count: 3
  name: Athena List Databases Input Example
  slug: athena-list-databases-input-example
- key_count: 3
  name: Athena List Databases Output Example
  slug: athena-list-databases-output-example
- key_count: 3
  name: Athena List Named Queries Input Example
  slug: athena-list-named-queries-input-example
- key_count: 3
  name: Athena List Named Queries Output Example
  slug: athena-list-named-queries-output-example
- key_count: 3
  name: Athena List Prepared Statements Input Example
  slug: athena-list-prepared-statements-input-example
- key_count: 3
  name: Athena List Prepared Statements Output Example
  slug: athena-list-prepared-statements-output-example
- key_count: 3
  name: Athena List Query Executions Input Example
  slug: athena-list-query-executions-input-example
- key_count: 3
  name: Athena List Query Executions Output Example
  slug: athena-list-query-executions-output-example
- key_count: 3
  name: Athena List Table Metadata Input Example
  slug: athena-list-table-metadata-input-example
- key_count: 3
  name: Athena List Table Metadata Output Example
  slug: athena-list-table-metadata-output-example
- key_count: 3
  name: Athena List Tags For Resource Input Example
  slug: athena-list-tags-for-resource-input-example
- key_count: 3
  name: Athena List Tags For Resource Output Example
  slug: athena-list-tags-for-resource-output-example
- key_count: 3
  name: Athena List Work Groups Input Example
  slug: athena-list-work-groups-input-example
- key_count: 3
  name: Athena List Work Groups Output Example
  slug: athena-list-work-groups-output-example
- key_count: 3
  name: Athena Named Query Example
  slug: athena-named-query-example
- key_count: 3
  name: Athena Prepared Statement Example
  slug: athena-prepared-statement-example
- key_count: 3
  name: Athena Prepared Statement Summary Example
  slug: athena-prepared-statement-summary-example
- key_count: 3
  name: Athena Query Execution Context Example
  slug: athena-query-execution-context-example
- key_count: 3
  name: Athena Query Execution Example
  slug: athena-query-execution-example
- key_count: 3
  name: Athena Query Execution Statistics Example
  slug: athena-query-execution-statistics-example
- key_count: 3
  name: Athena Query Execution Status Example
  slug: athena-query-execution-status-example
- key_count: 3
  name: Athena Query Runtime Statistics Example
  slug: athena-query-runtime-statistics-example
- key_count: 3
  name: Athena Query Runtime Statistics Rows Example
  slug: athena-query-runtime-statistics-rows-example
- key_count: 3
  name: Athena Query Runtime Statistics Timeline Example
  slug: athena-query-runtime-statistics-timeline-example
- key_count: 3
  name: Athena Query Stage Example
  slug: athena-query-stage-example
- key_count: 3
  name: Athena Query Stage Plan Node Example
  slug: athena-query-stage-plan-node-example
- key_count: 3
  name: Athena Result Configuration Example
  slug: athena-result-configuration-example
- key_count: 3
  name: Athena Result Configuration Updates Example
  slug: athena-result-configuration-updates-example
- key_count: 3
  name: Athena Result Set Example
  slug: athena-result-set-example
- key_count: 3
  name: Athena Result Set Metadata Example
  slug: athena-result-set-metadata-example
- key_count: 3
  name: Athena Row Example
  slug: athena-row-example
- key_count: 3
  name: Athena Start Query Execution Input Example
  slug: athena-start-query-execution-input-example
- key_count: 3
  name: Athena Start Query Execution Output Example
  slug: athena-start-query-execution-output-example
- key_count: 3
  name: Athena Stop Query Execution Input Example
  slug: athena-stop-query-execution-input-example
- key_count: 3
  name: Athena Stop Query Execution Output Example
  slug: athena-stop-query-execution-output-example
- key_count: 3
  name: Athena Table Metadata Example
  slug: athena-table-metadata-example
- key_count: 3
  name: Athena Tag Example
  slug: athena-tag-example
- key_count: 3
  name: Athena Tag Resource Input Example
  slug: athena-tag-resource-input-example
- key_count: 3
  name: Athena Tag Resource Output Example
  slug: athena-tag-resource-output-example
- key_count: 3
  name: Athena Unprocessed Named Query Id Example
  slug: athena-unprocessed-named-query-id-example
- key_count: 3
  name: Athena Unprocessed Query Execution Id Example
  slug: athena-unprocessed-query-execution-id-example
- key_count: 3
  name: Athena Untag Resource Input Example
  slug: athena-untag-resource-input-example
- key_count: 3
  name: Athena Untag Resource Output Example
  slug: athena-untag-resource-output-example
- key_count: 3
  name: Athena Update Work Group Input Example
  slug: athena-update-work-group-input-example
- key_count: 3
  name: Athena Update Work Group Output Example
  slug: athena-update-work-group-output-example
- key_count: 3
  name: Athena Work Group Configuration Example
  slug: athena-work-group-configuration-example
- key_count: 3
  name: Athena Work Group Configuration Updates Example
  slug: athena-work-group-configuration-updates-example
- key_count: 3
  name: Athena Work Group Example
  slug: athena-work-group-example
- key_count: 3
  name: Athena Work Group Summary Example
  slug: athena-work-group-summary-example
features:
- Serverless SQL query execution against Amazon S3 data
- Pay-per-query pricing with no infrastructure management
- Support for standard ANSI SQL with complex joins and window functions
- Integration with AWS Glue Data Catalog for schema management
- Named queries for saving and reusing SQL statements
- Work groups for query isolation and cost management
- Prepared statements for parameterized query execution
- Multiple data format support including Parquet, ORC, JSON, CSV
- Query result caching for improved performance and cost reduction
- Fine-grained access control with IAM and Lake Formation
finops:
- has_sources: false
  method: generated
  name: Amazon Athena Finops
  primary_unit: ''
  service_category: API
  slug: amazon-athena-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-athena.png
integrations:
- Amazon S3
- AWS Glue
- Amazon QuickSight
- AWS Lake Formation
- Amazon CloudWatch
- AWS IAM
- Amazon DynamoDB
- AWS Step Functions
- Amazon SageMaker
- Apache Spark
json_schemas:
- name: CancelCapacityReservationInput
  property_count: 1
  slug: amazon-athena-cancel-capacity-reservation-input
- name: CreateCapacityReservationInput
  property_count: 3
  slug: amazon-athena-create-capacity-reservation-input
- name: CreateNotebookInput
  property_count: 3
  slug: amazon-athena-create-notebook-input
- name: CreateSystemTableConfigurationInput
  property_count: 4
  slug: amazon-athena-create-system-table-configuration-input
- name: CreateSystemTableConfigurationOutput
  property_count: 4
  slug: amazon-athena-create-system-table-configuration-output
- name: DeleteCapacityReservationInput
  property_count: 1
  slug: amazon-athena-delete-capacity-reservation-input
- name: DeleteNotebookInput
  property_count: 1
  slug: amazon-athena-delete-notebook-input
- name: ExportNotebookInput
  property_count: 1
  slug: amazon-athena-export-notebook-input
- name: ExportNotebookOutput
  property_count: 2
  slug: amazon-athena-export-notebook-output
- name: GetCalculationExecutionResponse
  property_count: 7
  slug: amazon-athena-get-calculation-execution-response
- name: GetNotebookMetadataInput
  property_count: 1
  slug: amazon-athena-get-notebook-metadata-input
- name: GetNotebookMetadataOutput
  property_count: 1
  slug: amazon-athena-get-notebook-metadata-output
- name: GetQueryResultsInput
  property_count: 4
  slug: amazon-athena-get-query-results-input
- name: GetSessionRequest
  property_count: 1
  slug: amazon-athena-get-session-request
- name: GetSessionResponse
  property_count: 10
  slug: amazon-athena-get-session-response
- name: GetSystemTableConfigurationInput
  property_count: 1
  slug: amazon-athena-get-system-table-configuration-input
- name: GetSystemTableConfigurationOutput
  property_count: 4
  slug: amazon-athena-get-system-table-configuration-output
- name: ImportNotebookInput
  property_count: 6
  slug: amazon-athena-import-notebook-input
- name: ListCalculationExecutionsRequest
  property_count: 4
  slug: amazon-athena-list-calculation-executions-request
- name: ListCalculationExecutionsResponse
  property_count: 2
  slug: amazon-athena-list-calculation-executions-response
- name: ListCapacityReservationsInput
  property_count: 2
  slug: amazon-athena-list-capacity-reservations-input
- name: ListCapacityReservationsOutput
  property_count: 2
  slug: amazon-athena-list-capacity-reservations-output
- name: ListExecutorsRequest
  property_count: 4
  slug: amazon-athena-list-executors-request
- name: ListExecutorsResponse
  property_count: 3
  slug: amazon-athena-list-executors-response
- name: ListNotebookMetadataInput
  property_count: 4
  slug: amazon-athena-list-notebook-metadata-input
- name: ListNotebookMetadataOutput
  property_count: 2
  slug: amazon-athena-list-notebook-metadata-output
- name: ListNotebookSessionsRequest
  property_count: 3
  slug: amazon-athena-list-notebook-sessions-request
- name: ListNotebookSessionsResponse
  property_count: 2
  slug: amazon-athena-list-notebook-sessions-response
- name: ListSessionsRequest
  property_count: 4
  slug: amazon-athena-list-sessions-request
- name: ListSessionsResponse
  property_count: 2
  slug: amazon-athena-list-sessions-response
- name: Amazon Athena Query Execution
  property_count: 11
  slug: amazon-athena
- name: StartCalculationExecutionRequest
  property_count: 5
  slug: amazon-athena-start-calculation-execution-request
- name: StartCalculationExecutionResponse
  property_count: 2
  slug: amazon-athena-start-calculation-execution-response
- name: StartSessionRequest
  property_count: 10
  slug: amazon-athena-start-session-request
- name: StartSessionResponse
  property_count: 2
  slug: amazon-athena-start-session-response
- name: StopCalculationExecutionResponse
  property_count: 1
  slug: amazon-athena-stop-calculation-execution-response
- name: TerminateSessionResponse
  property_count: 1
  slug: amazon-athena-terminate-session-response
- name: UpdateCapacityReservationInput
  property_count: 2
  slug: amazon-athena-update-capacity-reservation-input
- name: UpdateNotebookInput
  property_count: 5
  slug: amazon-athena-update-notebook-input
- name: UpdateNotebookMetadataInput
  property_count: 3
  slug: amazon-athena-update-notebook-metadata-input
- name: UpdateNotebookMetadataOutput
  property_count: 0
  slug: amazon-athena-update-notebook-metadata-output
- name: UpdateSystemTableConfigurationInput
  property_count: 2
  slug: amazon-athena-update-system-table-configuration-input
- name: UpdateSystemTableConfigurationOutput
  property_count: 4
  slug: amazon-athena-update-system-table-configuration-output
- name: AthenaError
  property_count: 0
  slug: athena-athena-error
- name: BatchGetNamedQueryInput
  property_count: 0
  slug: athena-batch-get-named-query-input
- name: BatchGetNamedQueryOutput
  property_count: 0
  slug: athena-batch-get-named-query-output
- name: BatchGetQueryExecutionInput
  property_count: 0
  slug: athena-batch-get-query-execution-input
- name: BatchGetQueryExecutionOutput
  property_count: 0
  slug: athena-batch-get-query-execution-output
- name: ColumnInfo
  property_count: 0
  slug: athena-column-info
- name: Column
  property_count: 0
  slug: athena-column
- name: CreateDataCatalogInput
  property_count: 0
  slug: athena-create-data-catalog-input
- name: CreateDataCatalogOutput
  property_count: 0
  slug: athena-create-data-catalog-output
- name: CreateNamedQueryInput
  property_count: 0
  slug: athena-create-named-query-input
- name: CreateNamedQueryOutput
  property_count: 0
  slug: athena-create-named-query-output
- name: CreatePreparedStatementInput
  property_count: 0
  slug: athena-create-prepared-statement-input
- name: CreatePreparedStatementOutput
  property_count: 0
  slug: athena-create-prepared-statement-output
- name: CreateWorkGroupInput
  property_count: 0
  slug: athena-create-work-group-input
- name: CreateWorkGroupOutput
  property_count: 0
  slug: athena-create-work-group-output
- name: DataCatalog
  property_count: 0
  slug: athena-data-catalog
- name: DataCatalogSummary
  property_count: 0
  slug: athena-data-catalog-summary
- name: Database
  property_count: 0
  slug: athena-database
- name: Datum
  property_count: 0
  slug: athena-datum
- name: DeleteDataCatalogInput
  property_count: 0
  slug: athena-delete-data-catalog-input
- name: DeleteDataCatalogOutput
  property_count: 0
  slug: athena-delete-data-catalog-output
- name: DeleteNamedQueryInput
  property_count: 0
  slug: athena-delete-named-query-input
- name: DeleteNamedQueryOutput
  property_count: 0
  slug: athena-delete-named-query-output
- name: DeletePreparedStatementInput
  property_count: 0
  slug: athena-delete-prepared-statement-input
- name: DeletePreparedStatementOutput
  property_count: 0
  slug: athena-delete-prepared-statement-output
- name: DeleteWorkGroupInput
  property_count: 0
  slug: athena-delete-work-group-input
- name: DeleteWorkGroupOutput
  property_count: 0
  slug: athena-delete-work-group-output
- name: EncryptionConfiguration
  property_count: 0
  slug: athena-encryption-configuration
- name: EngineVersion
  property_count: 0
  slug: athena-engine-version
- name: GetDataCatalogInput
  property_count: 0
  slug: athena-get-data-catalog-input
- name: GetDataCatalogOutput
  property_count: 0
  slug: athena-get-data-catalog-output
- name: GetDatabaseInput
  property_count: 0
  slug: athena-get-database-input
- name: GetDatabaseOutput
  property_count: 0
  slug: athena-get-database-output
- name: GetNamedQueryInput
  property_count: 0
  slug: athena-get-named-query-input
- name: GetNamedQueryOutput
  property_count: 0
  slug: athena-get-named-query-output
- name: GetPreparedStatementInput
  property_count: 0
  slug: athena-get-prepared-statement-input
- name: GetPreparedStatementOutput
  property_count: 0
  slug: athena-get-prepared-statement-output
- name: GetQueryExecutionInput
  property_count: 0
  slug: athena-get-query-execution-input
- name: GetQueryExecutionOutput
  property_count: 0
  slug: athena-get-query-execution-output
- name: GetQueryResultsInput
  property_count: 0
  slug: athena-get-query-results-input
- name: GetQueryResultsOutput
  property_count: 0
  slug: athena-get-query-results-output
- name: GetQueryRuntimeStatisticsInput
  property_count: 0
  slug: athena-get-query-runtime-statistics-input
- name: GetQueryRuntimeStatisticsOutput
  property_count: 0
  slug: athena-get-query-runtime-statistics-output
- name: GetTableMetadataInput
  property_count: 0
  slug: athena-get-table-metadata-input
- name: GetTableMetadataOutput
  property_count: 0
  slug: athena-get-table-metadata-output
- name: GetWorkGroupInput
  property_count: 0
  slug: athena-get-work-group-input
- name: GetWorkGroupOutput
  property_count: 0
  slug: athena-get-work-group-output
- name: ListDataCatalogsInput
  property_count: 0
  slug: athena-list-data-catalogs-input
- name: ListDataCatalogsOutput
  property_count: 0
  slug: athena-list-data-catalogs-output
- name: ListDatabasesInput
  property_count: 0
  slug: athena-list-databases-input
- name: ListDatabasesOutput
  property_count: 0
  slug: athena-list-databases-output
- name: ListNamedQueriesInput
  property_count: 0
  slug: athena-list-named-queries-input
- name: ListNamedQueriesOutput
  property_count: 0
  slug: athena-list-named-queries-output
- name: ListPreparedStatementsInput
  property_count: 0
  slug: athena-list-prepared-statements-input
- name: ListPreparedStatementsOutput
  property_count: 0
  slug: athena-list-prepared-statements-output
- name: ListQueryExecutionsInput
  property_count: 0
  slug: athena-list-query-executions-input
- name: ListQueryExecutionsOutput
  property_count: 0
  slug: athena-list-query-executions-output
- name: ListTableMetadataInput
  property_count: 0
  slug: athena-list-table-metadata-input
- name: ListTableMetadataOutput
  property_count: 0
  slug: athena-list-table-metadata-output
- name: ListTagsForResourceInput
  property_count: 0
  slug: athena-list-tags-for-resource-input
- name: ListTagsForResourceOutput
  property_count: 0
  slug: athena-list-tags-for-resource-output
- name: ListWorkGroupsInput
  property_count: 0
  slug: athena-list-work-groups-input
- name: ListWorkGroupsOutput
  property_count: 0
  slug: athena-list-work-groups-output
- name: NamedQuery
  property_count: 0
  slug: athena-named-query
- name: PreparedStatement
  property_count: 0
  slug: athena-prepared-statement
- name: PreparedStatementSummary
  property_count: 0
  slug: athena-prepared-statement-summary
- name: QueryExecutionContext
  property_count: 0
  slug: athena-query-execution-context
- name: QueryExecution
  property_count: 0
  slug: athena-query-execution
- name: QueryExecutionStatistics
  property_count: 0
  slug: athena-query-execution-statistics
- name: QueryExecutionStatus
  property_count: 0
  slug: athena-query-execution-status
- name: QueryRuntimeStatisticsRows
  property_count: 0
  slug: athena-query-runtime-statistics-rows
- name: QueryRuntimeStatistics
  property_count: 0
  slug: athena-query-runtime-statistics
- name: QueryRuntimeStatisticsTimeline
  property_count: 0
  slug: athena-query-runtime-statistics-timeline
- name: QueryStagePlanNode
  property_count: 0
  slug: athena-query-stage-plan-node
- name: QueryStage
  property_count: 0
  slug: athena-query-stage
- name: ResultConfiguration
  property_count: 0
  slug: athena-result-configuration
- name: ResultConfigurationUpdates
  property_count: 0
  slug: athena-result-configuration-updates
- name: ResultSetMetadata
  property_count: 0
  slug: athena-result-set-metadata
- name: ResultSet
  property_count: 0
  slug: athena-result-set
- name: Row
  property_count: 0
  slug: athena-row
- name: StartQueryExecutionInput
  property_count: 0
  slug: athena-start-query-execution-input
- name: StartQueryExecutionOutput
  property_count: 0
  slug: athena-start-query-execution-output
- name: StopQueryExecutionInput
  property_count: 0
  slug: athena-stop-query-execution-input
- name: StopQueryExecutionOutput
  property_count: 0
  slug: athena-stop-query-execution-output
- name: TableMetadata
  property_count: 0
  slug: athena-table-metadata
- name: TagResourceInput
  property_count: 0
  slug: athena-tag-resource-input
- name: TagResourceOutput
  property_count: 0
  slug: athena-tag-resource-output
- name: Tag
  property_count: 0
  slug: athena-tag
- name: UnprocessedNamedQueryId
  property_count: 0
  slug: athena-unprocessed-named-query-id
- name: UnprocessedQueryExecutionId
  property_count: 0
  slug: athena-unprocessed-query-execution-id
- name: UntagResourceInput
  property_count: 0
  slug: athena-untag-resource-input
- name: UntagResourceOutput
  property_count: 0
  slug: athena-untag-resource-output
- name: UpdateWorkGroupInput
  property_count: 0
  slug: athena-update-work-group-input
- name: UpdateWorkGroupOutput
  property_count: 0
  slug: athena-update-work-group-output
- name: WorkGroupConfiguration
  property_count: 0
  slug: athena-work-group-configuration
- name: WorkGroupConfigurationUpdates
  property_count: 0
  slug: athena-work-group-configuration-updates
- name: WorkGroup
  property_count: 0
  slug: athena-work-group
- name: WorkGroupSummary
  property_count: 0
  slug: athena-work-group-summary
json_structures:
- name: Athena Athena Error Structure
  property_count: 0
  slug: athena-athena-error-structure
- name: Athena Batch Get Named Query Input Structure
  property_count: 0
  slug: athena-batch-get-named-query-input-structure
- name: Athena Batch Get Named Query Output Structure
  property_count: 0
  slug: athena-batch-get-named-query-output-structure
- name: Athena Batch Get Query Execution Input Structure
  property_count: 0
  slug: athena-batch-get-query-execution-input-structure
- name: Athena Batch Get Query Execution Output Structure
  property_count: 0
  slug: athena-batch-get-query-execution-output-structure
- name: Athena Column Info Structure
  property_count: 0
  slug: athena-column-info-structure
- name: Athena Column Structure
  property_count: 0
  slug: athena-column-structure
- name: Athena Create Data Catalog Input Structure
  property_count: 0
  slug: athena-create-data-catalog-input-structure
- name: Athena Create Data Catalog Output Structure
  property_count: 0
  slug: athena-create-data-catalog-output-structure
- name: Athena Create Named Query Input Structure
  property_count: 0
  slug: athena-create-named-query-input-structure
- name: Athena Create Named Query Output Structure
  property_count: 0
  slug: athena-create-named-query-output-structure
- name: Athena Create Prepared Statement Input Structure
  property_count: 0
  slug: athena-create-prepared-statement-input-structure
- name: Athena Create Prepared Statement Output Structure
  property_count: 0
  slug: athena-create-prepared-statement-output-structure
- name: Athena Create Work Group Input Structure
  property_count: 0
  slug: athena-create-work-group-input-structure
- name: Athena Create Work Group Output Structure
  property_count: 0
  slug: athena-create-work-group-output-structure
- name: Athena Data Catalog Structure
  property_count: 0
  slug: athena-data-catalog-structure
- name: Athena Data Catalog Summary Structure
  property_count: 0
  slug: athena-data-catalog-summary-structure
- name: Athena Database Structure
  property_count: 0
  slug: athena-database-structure
- name: Athena Datum Structure
  property_count: 0
  slug: athena-datum-structure
- name: Athena Delete Data Catalog Input Structure
  property_count: 0
  slug: athena-delete-data-catalog-input-structure
- name: Athena Delete Data Catalog Output Structure
  property_count: 0
  slug: athena-delete-data-catalog-output-structure
- name: Athena Delete Named Query Input Structure
  property_count: 0
  slug: athena-delete-named-query-input-structure
- name: Athena Delete Named Query Output Structure
  property_count: 0
  slug: athena-delete-named-query-output-structure
- name: Athena Delete Prepared Statement Input Structure
  property_count: 0
  slug: athena-delete-prepared-statement-input-structure
- name: Athena Delete Prepared Statement Output Structure
  property_count: 0
  slug: athena-delete-prepared-statement-output-structure
- name: Athena Delete Work Group Input Structure
  property_count: 0
  slug: athena-delete-work-group-input-structure
- name: Athena Delete Work Group Output Structure
  property_count: 0
  slug: athena-delete-work-group-output-structure
- name: Athena Encryption Configuration Structure
  property_count: 0
  slug: athena-encryption-configuration-structure
- name: Athena Engine Version Structure
  property_count: 0
  slug: athena-engine-version-structure
- name: Athena Get Data Catalog Input Structure
  property_count: 0
  slug: athena-get-data-catalog-input-structure
- name: Athena Get Data Catalog Output Structure
  property_count: 0
  slug: athena-get-data-catalog-output-structure
- name: Athena Get Database Input Structure
  property_count: 0
  slug: athena-get-database-input-structure
- name: Athena Get Database Output Structure
  property_count: 0
  slug: athena-get-database-output-structure
- name: Athena Get Named Query Input Structure
  property_count: 0
  slug: athena-get-named-query-input-structure
- name: Athena Get Named Query Output Structure
  property_count: 0
  slug: athena-get-named-query-output-structure
- name: Athena Get Prepared Statement Input Structure
  property_count: 0
  slug: athena-get-prepared-statement-input-structure
- name: Athena Get Prepared Statement Output Structure
  property_count: 0
  slug: athena-get-prepared-statement-output-structure
- name: Athena Get Query Execution Input Structure
  property_count: 0
  slug: athena-get-query-execution-input-structure
- name: Athena Get Query Execution Output Structure
  property_count: 0
  slug: athena-get-query-execution-output-structure
- name: Athena Get Query Results Input Structure
  property_count: 0
  slug: athena-get-query-results-input-structure
- name: Athena Get Query Results Output Structure
  property_count: 0
  slug: athena-get-query-results-output-structure
- name: Athena Get Query Runtime Statistics Input Structure
  property_count: 0
  slug: athena-get-query-runtime-statistics-input-structure
- name: Athena Get Query Runtime Statistics Output Structure
  property_count: 0
  slug: athena-get-query-runtime-statistics-output-structure
- name: Athena Get Table Metadata Input Structure
  property_count: 0
  slug: athena-get-table-metadata-input-structure
- name: Athena Get Table Metadata Output Structure
  property_count: 0
  slug: athena-get-table-metadata-output-structure
- name: Athena Get Work Group Input Structure
  property_count: 0
  slug: athena-get-work-group-input-structure
- name: Athena Get Work Group Output Structure
  property_count: 0
  slug: athena-get-work-group-output-structure
- name: Athena List Data Catalogs Input Structure
  property_count: 0
  slug: athena-list-data-catalogs-input-structure
- name: Athena List Data Catalogs Output Structure
  property_count: 0
  slug: athena-list-data-catalogs-output-structure
- name: Athena List Databases Input Structure
  property_count: 0
  slug: athena-list-databases-input-structure
- name: Athena List Databases Output Structure
  property_count: 0
  slug: athena-list-databases-output-structure
- name: Athena List Named Queries Input Structure
  property_count: 0
  slug: athena-list-named-queries-input-structure
- name: Athena List Named Queries Output Structure
  property_count: 0
  slug: athena-list-named-queries-output-structure
- name: Athena List Prepared Statements Input Structure
  property_count: 0
  slug: athena-list-prepared-statements-input-structure
- name: Athena List Prepared Statements Output Structure
  property_count: 0
  slug: athena-list-prepared-statements-output-structure
- name: Athena List Query Executions Input Structure
  property_count: 0
  slug: athena-list-query-executions-input-structure
- name: Athena List Query Executions Output Structure
  property_count: 0
  slug: athena-list-query-executions-output-structure
- name: Athena List Table Metadata Input Structure
  property_count: 0
  slug: athena-list-table-metadata-input-structure
- name: Athena List Table Metadata Output Structure
  property_count: 0
  slug: athena-list-table-metadata-output-structure
- name: Athena List Tags For Resource Input Structure
  property_count: 0
  slug: athena-list-tags-for-resource-input-structure
- name: Athena List Tags For Resource Output Structure
  property_count: 0
  slug: athena-list-tags-for-resource-output-structure
- name: Athena List Work Groups Input Structure
  property_count: 0
  slug: athena-list-work-groups-input-structure
- name: Athena List Work Groups Output Structure
  property_count: 0
  slug: athena-list-work-groups-output-structure
- name: Athena Named Query Structure
  property_count: 0
  slug: athena-named-query-structure
- name: Athena Prepared Statement Structure
  property_count: 0
  slug: athena-prepared-statement-structure
- name: Athena Prepared Statement Summary Structure
  property_count: 0
  slug: athena-prepared-statement-summary-structure
- name: Athena Query Execution Context Structure
  property_count: 0
  slug: athena-query-execution-context-structure
- name: Athena Query Execution Statistics Structure
  property_count: 0
  slug: athena-query-execution-statistics-structure
- name: Athena Query Execution Status Structure
  property_count: 0
  slug: athena-query-execution-status-structure
- name: Athena Query Execution Structure
  property_count: 0
  slug: athena-query-execution-structure
- name: Athena Query Runtime Statistics Rows Structure
  property_count: 0
  slug: athena-query-runtime-statistics-rows-structure
- name: Athena Query Runtime Statistics Structure
  property_count: 0
  slug: athena-query-runtime-statistics-structure
- name: Athena Query Runtime Statistics Timeline Structure
  property_count: 0
  slug: athena-query-runtime-statistics-timeline-structure
- name: Athena Query Stage Plan Node Structure
  property_count: 0
  slug: athena-query-stage-plan-node-structure
- name: Athena Query Stage Structure
  property_count: 0
  slug: athena-query-stage-structure
- name: Athena Result Configuration Structure
  property_count: 0
  slug: athena-result-configuration-structure
- name: Athena Result Configuration Updates Structure
  property_count: 0
  slug: athena-result-configuration-updates-structure
- name: Athena Result Set Metadata Structure
  property_count: 0
  slug: athena-result-set-metadata-structure
- name: Athena Result Set Structure
  property_count: 0
  slug: athena-result-set-structure
- name: Athena Row Structure
  property_count: 0
  slug: athena-row-structure
- name: Athena Start Query Execution Input Structure
  property_count: 0
  slug: athena-start-query-execution-input-structure
- name: Athena Start Query Execution Output Structure
  property_count: 0
  slug: athena-start-query-execution-output-structure
- name: Athena Stop Query Execution Input Structure
  property_count: 0
  slug: athena-stop-query-execution-input-structure
- name: Athena Stop Query Execution Output Structure
  property_count: 0
  slug: athena-stop-query-execution-output-structure
- name: Athena Table Metadata Structure
  property_count: 0
  slug: athena-table-metadata-structure
- name: Athena Tag Resource Input Structure
  property_count: 0
  slug: athena-tag-resource-input-structure
- name: Athena Tag Resource Output Structure
  property_count: 0
  slug: athena-tag-resource-output-structure
- name: Athena Tag Structure
  property_count: 0
  slug: athena-tag-structure
- name: Athena Unprocessed Named Query Id Structure
  property_count: 0
  slug: athena-unprocessed-named-query-id-structure
- name: Athena Unprocessed Query Execution Id Structure
  property_count: 0
  slug: athena-unprocessed-query-execution-id-structure
- name: Athena Untag Resource Input Structure
  property_count: 0
  slug: athena-untag-resource-input-structure
- name: Athena Untag Resource Output Structure
  property_count: 0
  slug: athena-untag-resource-output-structure
- name: Athena Update Work Group Input Structure
  property_count: 0
  slug: athena-update-work-group-input-structure
- name: Athena Update Work Group Output Structure
  property_count: 0
  slug: athena-update-work-group-output-structure
- name: Athena Work Group Configuration Structure
  property_count: 0
  slug: athena-work-group-configuration-structure
- name: Athena Work Group Configuration Updates Structure
  property_count: 0
  slug: athena-work-group-configuration-updates-structure
- name: Athena Work Group Structure
  property_count: 0
  slug: athena-work-group-structure
- name: Athena Work Group Summary Structure
  property_count: 0
  slug: athena-work-group-summary-structure
jsonld:
- class_count: 11
  name: Amazon Athena Context
  property_count: 0
  slug: amazon-athena-context
layout: provider
modified: '2026-09-16'
name: Amazon Athena
nav: Providers
network: true
overview: 'Amazon Athena is listed with 15 APIs on the [APIs.io](https://apis.io/) network, including Data Catalogs API, Databases API, Named Queries API, and 12 more. Tagged areas include Amazon Athena, SQL, Analytics, Serverless, and Amazon Web Services.


  The Amazon Athena catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Athena''s developer surface includes CLI, support, signup flow, sandbox, getting-started guide, documentation, authentication, and 36 more developer resources.'
plans:
- name: Amazon Athena Plans Pricing
  plan_count: 2
  slug: amazon-athena-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 6
  name: Amazon Athena Rate Limits
  slug: amazon-athena-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Amazon Athena — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: amazon-athena-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Amazon Athena API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: amazon-athena-rules
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Amazon Athena API Rules
  rule_count: 26
  severity_counts:
    error: 13
    hint: 0
    info: 0
    warn: 13
  slug: amazon-athena-spectral-rules
score:
  band: exemplar
  composite: 66.9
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
    base: 63.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.87
  coverage:
    artifact_dirs: 36
    catalog_earned: 81.5
    catalog_earned_first_party: 20.0
    catalog_gap: 33.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 83.0
    developer_ergonomics: 62.2
    discoverability: 91.1
    operational_transparency: 57.1
  previous_composite: 66.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: derived
    skills: derived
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
screenshot: https://apis.io/screenshots/amazon-athena/amazon-athena-2026-06-20T171608.png
security:
- kind: authentication
  name: Amazon Athena Authentication
  slug: amazon-athena-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Athena Domain Security
  slug: amazon-athena-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Athena Vulnerability Disclosure
  slug: amazon-athena-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Athena Trust Center
  slug: amazon-athena-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 2
skills:
- name: manage-workgroups
  slug: amazon-athena-manage-workgroups
  url: https://artifacts.apis.io/amazon-athena/skills/amazon-athena-manage-workgroups.md
- name: run-sql-query
  slug: amazon-athena-run-sql-query
  url: https://artifacts.apis.io/amazon-athena/skills/amazon-athena-run-sql-query.md
slug: amazon-athena
tags:
- Amazon Athena
- SQL
- Analytics
- Serverless
- Amazon Web Services
use_cases:
- Analyze log files and clickstream data stored in S3
- Run ad-hoc SQL queries on data lake without ETL
- Build serverless data pipelines and reporting solutions
- Query AWS service logs including CloudTrail, ELB, and VPC Flow Logs
- Perform cost analysis on AWS Cost and Usage Reports
- Enable self-service analytics for business intelligence teams
website: https://aws.amazon.com/athena/
---
