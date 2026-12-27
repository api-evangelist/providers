---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 99
  human_in_the_loop: 1
  name: Google BigQuery Agentic Access
  operation_count: 171
  slug: google-bigquery-agentic-access
  summary_line: 171 operations · 99 acting · 1 human-in-the-loop
api_count: 18
apis:
- description: The BigQuery Connection API enables developers to create and manage connections between BigQuery and external data sources such as Cloud SQL, Cloud Spanner, and other databases. These connections allo
  name: BigQuery Connection API
  slug: bigquery-connection
- description: 'The BigQuery Migration API provides tools for migrating data warehouse workloads to BigQuery from other platforms. It supports assessment and planning of migration tasks, translation of SQL dialects, '
  name: BigQuery Migration API
  slug: bigquery-migration
- description: The BigQuery Reservation API allows developers to manage slot reservations and capacity commitments for BigQuery compute resources. It provides programmatic control over how compute capacity is alloca
  name: BigQuery Reservation API
  slug: bigquery-reservation
- description: 'The BigQuery Storage API provides high-throughput read and write access to BigQuery managed storage. It enables developers to read data from BigQuery tables using an efficient streaming protocol that '
  name: BigQuery Storage API
  slug: bigquery-storage
- baseURL: https://analyticshub.googleapis.com
  baseurl_source: declared
  description: The Bigquery Analyticshub Organizations API from Google BigQuery — 1 operation(s) for bigquery analyticshub organizations.
  name: Google BigQuery Bigquery Analyticshub Organizations API
  phrasing_intents:
  - id: analyticshub.organizations.locations.dataExchanges.list
    intent: List data exchanges in an organization location
    question: Which data exchanges are available in my organization's region?
  phrasing_ops: 1
  slug: google-bigquery-analyticshub-organizations-api
- baseURL: https://analyticshub.googleapis.com
  baseurl_source: declared
  description: The Bigquery Analyticshub Projects API from Google BigQuery — 24 operation(s) for bigquery analyticshub projects.
  name: Google BigQuery Bigquery Analyticshub Projects API
  phrasing_intents:
  - id: analyticshub.projects.locations.dataExchanges.get
    intent: Get a data exchange
    question: What details are stored on a data exchange I publish?
  - id: analyticshub.projects.locations.dataExchanges.patch
    intent: Update a data exchange
    question: Can I rename a data exchange I publish?
  - id: analyticshub.projects.locations.dataExchanges.delete
    intent: Delete a data exchange
    question: How do I remove a data exchange I no longer publish?
  - id: analyticshub.projects.locations.dataExchanges.create
    intent: Create a data exchange
    question: How do I publish a new data exchange?
  - id: analyticshub.projects.locations.dataExchanges.list
    intent: List data exchanges in a location
    question: Which data exchanges do I publish in a given region?
  - id: analyticshub.projects.locations.dataExchanges.setIamPolicy
    intent: Set IAM policy on a data exchange
    question: How do I grant a user access to a data exchange?
  - id: analyticshub.projects.locations.dataExchanges.listSubscriptions
    intent: List subscriptions to a data exchange
    question: Who has subscribed to my data exchange?
  - id: analyticshub.projects.locations.dataExchanges.getIamPolicy
    intent: Get IAM policy on a data exchange
    question: What permissions does a user have on my data exchange?
  phrasing_ops: 34
  slug: google-bigquery-analyticshub-projects-api
- baseURL: https://bigquery.googleapis.com
  baseurl_source: declared
  description: The Bigquery Bigquery Datasets API from Google BigQuery — 3 operation(s) for bigquery bigquery datasets.
  name: Google BigQuery Bigquery Bigquery Datasets API
  phrasing_intents:
  - id: bigquery.datasets.delete
    intent: Delete a dataset
    question: How do I delete a dataset I no longer need?
  - id: bigquery.datasets.patch
    intent: Patch a dataset's fields
    question: Can I change just a dataset's labels without resending the rest?
  - id: bigquery.datasets.update
    intent: Replace a dataset's full definition
    question: How do I overwrite every field of a dataset at once?
  - id: bigquery.datasets.get
    intent: Get a dataset
    question: What are the details of a BigQuery dataset?
  - id: bigquery.datasets.insert
    intent: Create an empty dataset
    question: How do I create a new empty dataset in a project?
  - id: bigquery.datasets.list
    intent: List a project's datasets
    question: Which datasets exist in my project?
  - id: bigquery.datasets.undelete
    intent: Restore a deleted dataset
    question: Can I restore a dataset deleted within the time travel window?
  phrasing_ops: 7
  slug: google-bigquery-bigquery-datasets-api
- baseURL: https://bigquery.googleapis.com
  baseurl_source: declared
  description: The Bigquery Bigquery Jobs API from Google BigQuery — 6 operation(s) for bigquery bigquery jobs.
  name: Google BigQuery Bigquery Bigquery Jobs API
  phrasing_intents:
  - id: bigquery.jobs.getQueryResults
    intent: Get the results of a query job
    question: How do I fetch the rows returned by a BigQuery query job?
  - id: bigquery.jobs.query
    intent: Run a synchronous SQL query
    question: How do I run a SQL query and get its results back right away?
  - id: bigquery.jobs.delete
    intent: Delete a job's metadata
    question: How do I remove the metadata of a job I no longer need?
  - id: bigquery.jobs.insert
    intent: Start an asynchronous job
    question: How do I kick off a long-running BigQuery job that runs in the background?
  - id: bigquery.jobs.list
    intent: List jobs in a project
    question: Which jobs have I started in my project over the last month?
  - id: bigquery.jobs.cancel
    intent: Cancel a running job
    question: How do I stop a long-running query before it finishes?
  - id: bigquery.jobs.get
    intent: Get a job's status
    question: Has my BigQuery job finished yet, and did it succeed?
  phrasing_ops: 7
  slug: google-bigquery-bigquery-jobs-api
- baseURL: https://bigquery.googleapis.com
  baseurl_source: declared
  description: The Bigquery Bigquery Models API from Google BigQuery — 2 operation(s) for bigquery bigquery models.
  name: Google BigQuery Bigquery Bigquery Models API
  phrasing_intents:
  - id: bigquery.models.patch
    intent: Update a trained model's metadata
    question: How do I rename a trained model or change its description?
  - id: bigquery.models.delete
    intent: Delete a trained model
    question: How do I remove a BigQuery ML model I no longer need?
  - id: bigquery.models.get
    intent: Get a trained model
    question: How do I look up a BigQuery ML model by its ID?
  - id: bigquery.models.list
    intent: List trained models in a dataset
    question: Which BigQuery ML models are in my dataset?
  phrasing_ops: 4
  slug: google-bigquery-bigquery-models-api
- baseURL: https://bigquery.googleapis.com
  baseurl_source: declared
  description: The Bigquery Bigquery Projects API from Google BigQuery — 2 operation(s) for bigquery bigquery projects.
  name: Google BigQuery Bigquery Bigquery Projects API
  phrasing_intents:
  - id: bigquery.projects.list
    intent: List projects I can access
    question: Which BigQuery projects can I see?
  - id: bigquery.projects.getServiceAccount
    intent: Get a project's KMS service account
    question: Which service account does a project use for Cloud KMS?
  phrasing_ops: 2
  slug: google-bigquery-bigquery-projects-api
- baseURL: https://bigquery.googleapis.com
  baseurl_source: declared
  description: The Bigquery Bigquery Routines API from Google BigQuery — 5 operation(s) for bigquery bigquery routines.
  name: Google BigQuery Bigquery Bigquery Routines API
  phrasing_intents:
  - id: bigquery.routines.getIamPolicy
    intent: Get a routine's IAM policy
    question: Who has access to a routine and what permissions do they hold?
  - id: bigquery.routines.get
    intent: Get a routine
    question: What type and arguments does a routine have?
  - id: bigquery.routines.update
    intent: Update a routine
    question: How do I change the body of an existing routine?
  - id: bigquery.routines.delete
    intent: Delete a routine
    question: How do I remove a routine I no longer need?
  - id: bigquery.routines.setIamPolicy
    intent: Set the IAM access policy on a routine
    question: How do I grant a service account permission on a BigQuery routine?
  - id: bigquery.routines.list
    intent: List routines in a dataset
    question: Which routines exist in my dataset?
  - id: bigquery.routines.insert
    intent: Create a routine
    question: How do I add a new function to a dataset?
  - id: bigquery.routines.testIamPermissions
    intent: Test permissions on a routine
    question: Does the current user have permission to read a routine?
  phrasing_ops: 8
  slug: google-bigquery-bigquery-routines-api
- baseURL: https://bigquery.googleapis.com
  baseurl_source: declared
  description: The Bigquery Bigquery Row Access Policies API from Google BigQuery — 5 operation(s) for bigquery bigquery row access policies.
  name: Google BigQuery Bigquery Bigquery Row Access Policies API
  phrasing_intents:
  - id: bigquery.rowAccessPolicies.update
    intent: Update a row access policy
    question: How do I change the filter predicate of an existing row access policy?
  - id: bigquery.rowAccessPolicies.delete
    intent: Delete a row access policy
    question: How do I remove a single row access policy from a table?
  - id: bigquery.rowAccessPolicies.get
    intent: Get a row access policy
    question: How do I read the filter predicate of a row access policy on a table?
  - id: bigquery.rowAccessPolicies.getIamPolicy
    intent: Get the IAM policy of a row access policy
    question: What IAM roles and members are granted on a row access policy?
  - id: bigquery.rowAccessPolicies.testIamPermissions
    intent: Test IAM permissions on a row access policy
    question: Which permissions does my account have on a row access policy?
  - id: bigquery.rowAccessPolicies.batchDelete
    intent: Delete several row access policies at once
    question: Can I remove multiple row access policies from a table in one call?
  - id: bigquery.rowAccessPolicies.insert
    intent: Create a row access policy
    question: How do I restrict who can see certain rows in a table with a row access policy?
  - id: bigquery.rowAccessPolicies.list
    intent: List row access policies on a table
    question: Which row access policies exist on my BigQuery table?
  phrasing_ops: 8
  slug: google-bigquery-bigquery-row-access-policies-api
- baseURL: https://bigquery.googleapis.com
  baseurl_source: declared
  description: The Bigquery Bigquery Tabledata API from Google BigQuery — 2 operation(s) for bigquery bigquery tabledata.
  name: Google BigQuery Bigquery Bigquery Tabledata API
  phrasing_intents:
  - id: bigquery.tabledata.insertAll
    intent: Stream rows into a table
    question: How do I stream rows into a table without a load job?
  - id: bigquery.tabledata.list
    intent: List rows of a table
    question: How do I read the rows of a table?
  phrasing_ops: 2
  slug: google-bigquery-bigquery-tabledata-api
- baseURL: https://bigquery.googleapis.com
  baseurl_source: declared
  description: The Bigquery Bigquery Tables API from Google BigQuery — 5 operation(s) for bigquery bigquery tables.
  name: Google BigQuery Bigquery Bigquery Tables API
  phrasing_intents:
  - id: bigquery.tables.list
    intent: List tables in a dataset
    question: Which tables exist in my BigQuery dataset?
  - id: bigquery.tables.insert
    intent: Create an empty table in a dataset
    question: How do I create a new empty table in a dataset?
  - id: bigquery.tables.setIamPolicy
    intent: Replace a table's access policy
    question: How do I replace the IAM policy on a table?
  - id: bigquery.tables.testIamPermissions
    intent: Check permissions on a table
    question: What permissions does my service account have on a table?
  - id: bigquery.tables.getIamPolicy
    intent: Get a table's access policy
    question: What access policy is set on a table?
  - id: bigquery.tables.update
    intent: Replace a table's metadata
    question: How do I replace a table resource's full definition with a new one?
  - id: bigquery.tables.patch
    intent: Update a table's metadata
    question: How do I rename a table or change its description?
  - id: bigquery.tables.delete
    intent: Delete a table
    question: How do I delete a table and its data?
  phrasing_ops: 9
  slug: google-bigquery-bigquery-tables-api
- baseURL: https://bigqueryconnection.googleapis.com
  baseurl_source: declared
  description: The Bigquery Bigqueryconnection Projects API from Google BigQuery — 5 operation(s) for bigquery bigqueryconnection projects.
  name: Google BigQuery Bigquery Bigqueryconnection Projects API
  phrasing_intents:
  - id: bigqueryconnection.projects.locations.connections.list
    intent: List connections in a location
    question: Which connections exist in my project's region?
  - id: bigqueryconnection.projects.locations.connections.create
    intent: Create a connection to a data source
    question: How do I connect BigQuery to an external data source?
  - id: bigqueryconnection.projects.locations.connections.get
    intent: Get a connection
    question: What are the details of one connection?
  - id: bigqueryconnection.projects.locations.connections.delete
    intent: Delete a connection and its credential
    question: Does deleting a connection also remove its stored credential?
  - id: bigqueryconnection.projects.locations.connections.patch
    intent: Update a connection
    question: Can I rename a connection or change its description?
  - id: bigqueryconnection.projects.locations.connections.testIamPermissions
    intent: Check IAM permissions on a connection
    question: What permissions does my service account have on a connection?
  - id: bigqueryconnection.projects.locations.connections.getIamPolicy
    intent: Get the IAM policy on a connection
    question: Who has access to a connection?
  - id: bigqueryconnection.projects.locations.connections.setIamPolicy
    intent: Set the IAM policy on a connection
    question: How do I grant someone access to a connection?
  phrasing_ops: 8
  slug: google-bigquery-bigqueryconnection-projects-api
- baseURL: https://bigquerydatapolicy.googleapis.com
  baseurl_source: declared
  description: The Bigquery Bigquerydatapolicy Projects API from Google BigQuery — 7 operation(s) for bigquery bigquerydatapolicy projects.
  name: Google BigQuery Bigquery Bigquerydatapolicy Projects API
  phrasing_intents:
  - id: bigquerydatapolicy.projects.locations.dataPolicies.list
    intent: List data policies in a project
    question: Which data policies exist in my project?
  - id: bigquerydatapolicy.projects.locations.dataPolicies.create
    intent: Create a data policy
    question: How do I create a data label policy for column-level security?
  - id: bigquerydatapolicy.projects.locations.dataPolicies.removeGrantees
    intent: Revoke grantees from a data policy
    question: How do I revoke access for users on a data policy?
  - id: bigquerydatapolicy.projects.locations.dataPolicies.setIamPolicy
    intent: Set the IAM policy on a data policy
    question: How do I change who can manage a data policy?
  - id: bigquerydatapolicy.projects.locations.dataPolicies.delete
    intent: Delete a data policy
    question: How do I delete a data policy?
  - id: bigquerydatapolicy.projects.locations.dataPolicies.patch
    intent: Update a data policy's metadata
    question: Can I change the grantees on an existing data policy?
  - id: bigquerydatapolicy.projects.locations.dataPolicies.get
    intent: Get a data policy
    question: What grantees and type does a data policy have?
  - id: bigquerydatapolicy.projects.locations.dataPolicies.getIamPolicy
    intent: Get the IAM policy on a data policy
    question: Who has IAM permissions on a data policy?
  phrasing_ops: 10
  slug: google-bigquery-bigquerydatapolicy-projects-api
- baseURL: https://bigquerydatatransfer.googleapis.com
  baseurl_source: declared
  description: The Bigquery Bigquerydatatransfer Projects API from Google BigQuery — 29 operation(s) for bigquery bigquerydatatransfer projects.
  name: Google BigQuery Bigquery Bigquerydatatransfer Projects API
  phrasing_intents:
  - id: bigquerydatatransfer.projects.enrollDataSources
    intent: Enroll data sources in a project
    question: How do I make a data source available for transfers in my project?
  - id: bigquerydatatransfer.projects.locations.unenrollDataSources
    intent: Unenroll data sources in a location
    question: How do I stop transfers from a data source in a specific region?
  - id: bigquerydatatransfer.projects.locations.enrollDataSources
    intent: Enroll data sources in a location
    question: Can I enroll data sources for a specific region of my project?
  - id: bigquerydatatransfer.projects.locations.list
    intent: List transfer locations
    question: Which regions support data transfer in my project?
  - id: bigquerydatatransfer.projects.locations.get
    intent: Get a transfer location
    question: What settings does a specific transfer location have?
  - id: bigquerydatatransfer.projects.locations.dataSources.list
    intent: List supported data sources
    question: Which data sources can I transfer into BigQuery?
  - id: bigquerydatatransfer.projects.locations.dataSources.checkValidCreds
    intent: Check transfer credentials
    question: Are my credentials valid for a data source transfer?
  - id: bigquerydatatransfer.projects.locations.dataSources.get
    intent: Get a data source's settings
    question: What settings does a specific data source have?
  phrasing_ops: 37
  slug: google-bigquery-bigquerydatatransfer-projects-api
- baseURL: https://bigqueryreservation.googleapis.com
  baseurl_source: declared
  description: The Bigquery Bigqueryreservation Projects API from Google BigQuery — 22 operation(s) for bigquery bigqueryreservation projects.
  name: Google BigQuery Bigquery Bigqueryreservation Projects API
  phrasing_intents:
  - id: bigqueryreservation.projects.locations.getBiReservation
    intent: Get the BI capacity reservation
    question: How much BigQuery BI capacity is reserved in my project?
  - id: bigqueryreservation.projects.locations.updateBiReservation
    intent: Update the BI capacity reservation
    question: How do I reserve more BigQuery BI capacity?
  - id: bigqueryreservation.projects.locations.searchAllAssignments
    intent: Search all capacity assignments
    question: Which reservations and capacity commitments are assigned to a given project?
  - id: bigqueryreservation.projects.locations.upgradeEdition
    intent: Upgrade reservations and commitments to a higher edition
    question: How do I upgrade my reservations to Enterprise edition?
  - id: bigqueryreservation.projects.locations.searchAssignments
    intent: 'Deprecated: Search assignments for a resource'
    question: Can I still use the deprecated search-assignments call to find assignments for a project?
  - id: bigqueryreservation.projects.locations.reservationGroups.create
    intent: Create a reservation group
    question: How do I create a reservation group for a team?
  - id: bigqueryreservation.projects.locations.reservationGroups.list
    intent: List reservation groups
    question: What reservation groups exist in my project?
  - id: bigqueryreservation.projects.locations.reservationGroups.get
    intent: Get a reservation group
    question: What are the details of one reservation group?
  phrasing_ops: 34
  slug: google-bigquery-bigqueryreservation-projects-api
artifact_total: 72
collections:
- collection_type: postman
  name: Google BigQuery Datasets API
  slug: postman-google-bigquery-datasets-api
- collection_type: postman
  name: Google BigQuery Datasets Jobs API
  slug: postman-google-bigquery-jobs-api
- collection_type: postman
  name: Google BigQuery Datasets Models API
  slug: postman-google-bigquery-models-api
- collection_type: postman
  name: Google BigQuery Datasets Projects API
  slug: postman-google-bigquery-projects-api
- collection_type: postman
  name: Google BigQuery Datasets Routines API
  slug: postman-google-bigquery-routines-api
- collection_type: postman
  name: Google BigQuery Datasets Tabledata API
  slug: postman-google-bigquery-tabledata-api
- collection_type: postman
  name: Google BigQuery Datasets Tables API
  slug: postman-google-bigquery-tables-api
- collection_type: open
  name: Google BigQuery API
  slug: open-bigquery-api
- collection_type: open
  name: Google BigQuery Datasets API
  slug: open-google-bigquery-datasets-api
- collection_type: open
  name: Google BigQuery Datasets Jobs API
  slug: open-google-bigquery-jobs-api
- collection_type: open
  name: Google BigQuery Datasets Models API
  slug: open-google-bigquery-models-api
- collection_type: open
  name: Google BigQuery Datasets Projects API
  slug: open-google-bigquery-projects-api
- collection_type: open
  name: Google BigQuery Datasets Routines API
  slug: open-google-bigquery-routines-api
- collection_type: open
  name: Google BigQuery Datasets Tabledata API
  slug: open-google-bigquery-tabledata-api
- collection_type: open
  name: Google BigQuery Datasets Tables API
  slug: open-google-bigquery-tables-api
common:
- group: auth
  href: https://artifacts.apis.io/google-bigquery/well-known/google-bigquery-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-bigquery-security.txt
- group: design
  href: https://artifacts.apis.io/google-bigquery/rules/google-bigquery-rules.yml
  title: ''
  type: Spectral
  url: rules/google-bigquery-rules.yml
- group: design
  href: https://artifacts.apis.io/google-bigquery/rules/google-bigquery-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-bigquery-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-bigquery/vocabulary/google-bigquery-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-bigquery-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-bigquery/data-model/google-bigquery-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-bigquery-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-bigquery/cli/google-bigquery-cli.yml
  title: ''
  type: CLI
  url: cli/google-bigquery-cli.yml
- group: design
  href: https://artifacts.apis.io/google-bigquery/errors/google-bigquery-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-bigquery-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-bigquery/conformance/google-bigquery-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-bigquery-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-bigquery/llms/google-bigquery-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-bigquery-llms.txt
- group: build
  href: https://artifacts.apis.io/google-bigquery/mcp/google-bigquery-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/google-bigquery-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/google-bigquery/mcp/google-bigquery-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/google-bigquery-mcp.yml
- group: agent
  href: https://artifacts.apis.io/google-bigquery/well-known/google-bigquery-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-bigquery-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-bigquery/hosts/google-bigquery-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-bigquery-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-bigquery/integrations/google-bigquery-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-bigquery-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/google-bigquery/packages/google-bigquery-packages.yml
  title: ''
  type: Packages
  url: packages/google-bigquery-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.google.com/accounts/TOS
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy?hl=en&fg=1
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-1942239337:1794444117660584
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/
- group: commercial
  href: https://artifacts.apis.io/google-bigquery/plans/google-bigquery-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-bigquery-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-bigquery/rate-limits/google-bigquery-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-bigquery-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-bigquery/finops/google-bigquery-finops.yml
  title: ''
  type: FinOps
  url: finops/google-bigquery-finops.yml
- group: other
  href: https://artifacts.apis.io/google-bigquery/capabilities/google-bigquery-capability-edges.yml
  title: Google BigQuery Business Capability Map
  type: CapabilityMap
  url: capabilities/google-bigquery-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-bigquery/overview
- group: agent
  href: https://artifacts.apis.io/google-bigquery/agentic-access/google-bigquery-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-bigquery-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-bigquery/security/google-bigquery-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-bigquery-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-bigquery/security/google-bigquery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-bigquery-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-bigquery/authentication/google-bigquery-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-bigquery-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-bigquery/scopes/google-bigquery-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-bigquery-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleapis
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/bigquery/docs/quickstarts
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/bigquery/pricing
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/bigquery/docs/authentication
- group: start
  title: ''
  type: Console
  url: https://console.cloud.google.com/bigquery
- group: build
  title: ''
  type: CLI
  url: https://cloud.google.com/bigquery/docs/reference/bq-cli-reference
- group: build
  title: ''
  type: SDKs
  url: https://cloud.google.com/bigquery/docs/reference/libraries
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/bigquery/docs/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com
- group: design
  href: https://artifacts.apis.io/google-bigquery/json-ld/google-bigquery-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-bigquery-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
created: '2026-03-13'
description: Google BigQuery is a fully managed, serverless data warehouse that enables scalable analysis over petabytes of data using SQL.
finops:
- has_sources: true
  method: derived
  name: Google BigQuery Finops
  primary_unit: gibibyte hour
  service_category: ''
  slug: google-bigquery-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-bigquery.png
json_schemas:
- name: Dataset
  property_count: 9
  slug: google-bigquery-dataset
- name: DatasetList
  property_count: 3
  slug: google-bigquery-datasetlist
- name: DatasetReference
  property_count: 2
  slug: google-bigquery-datasetreference
- name: ErrorProto
  property_count: 3
  slug: google-bigquery-errorproto
- name: Job
  property_count: 6
  slug: google-bigquery-job
- name: JobCancelResponse
  property_count: 2
  slug: google-bigquery-jobcancelresponse
- name: JobConfiguration
  property_count: 5
  slug: google-bigquery-jobconfiguration
- name: JobList
  property_count: 3
  slug: google-bigquery-joblist
- name: JobReference
  property_count: 3
  slug: google-bigquery-jobreference
- name: JobStatus
  property_count: 3
  slug: google-bigquery-jobstatus
- name: Model
  property_count: 6
  slug: google-bigquery-model
- name: ModelList
  property_count: 2
  slug: google-bigquery-modellist
- name: ProjectList
  property_count: 4
  slug: google-bigquery-projectlist
- name: Google BigQuery Query Request
  property_count: 9
  slug: google-bigquery-query
- name: QueryRequest
  property_count: 6
  slug: google-bigquery-queryrequest
- name: QueryResponse
  property_count: 8
  slug: google-bigquery-queryresponse
- name: Routine
  property_count: 6
  slug: google-bigquery-routine
- name: RoutineList
  property_count: 2
  slug: google-bigquery-routinelist
- name: Google BigQuery Table
  property_count: 14
  slug: google-bigquery-table
- name: TableDataInsertAllRequest
  property_count: 4
  slug: google-bigquery-tabledatainsertallrequest
- name: TableDataInsertAllResponse
  property_count: 2
  slug: google-bigquery-tabledatainsertallresponse
- name: TableDataList
  property_count: 4
  slug: google-bigquery-tabledatalist
- name: TableFieldSchema
  property_count: 5
  slug: google-bigquery-tablefieldschema
- name: TableList
  property_count: 4
  slug: google-bigquery-tablelist
- name: TableReference
  property_count: 3
  slug: google-bigquery-tablereference
- name: TableSchema
  property_count: 1
  slug: google-bigquery-tableschema
json_structures:
- name: Google BigQuery Structure
  property_count: 0
  slug: google-bigquery-structure
jsonld:
- class_count: 0
  name: Google Bigquery Context
  property_count: 5
  slug: google-bigquery-context
layout: provider
mcp_servers:
- description: Remote MCP server at bigquery.googleapis.com requiring OAuth; 9 tools listed.
  name: Google BigQuery MCP server
  slug: google-bigquery-mcp-server
modified: '2026-05-19'
name: Google BigQuery
nav: Providers
network: true
overview: 'Google BigQuery is listed with 18 APIs on the [APIs.io](https://apis.io/) network, including Bigquery Analyticshub Organizations API, Bigquery Analyticshub Projects API, Bigquery Bigquery Datasets API, and 15 more. Tagged areas include Analytics, Big Data, Cloud, Data Warehouse, and Serverless.


  The Google BigQuery catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google BigQuery''s developer surface includes CLI, documentation, authentication, getting-started guide, pricing, developer console, support, and 35 more developer resources.'
plans:
- name: Google BigQuery Plans Pricing
  plan_count: 17
  slug: google-bigquery-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 15
  name: Google BigQuery Rate Limits
  slug: google-bigquery-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Google BigQuery — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: google-bigquery-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Google BigQuery API Rules
  rule_count: 71
  severity_counts:
    error: 54
    hint: 0
    info: 4
    warn: 13
  slug: google-bigquery-rules
scopes:
- name: Google BigQuery Scopes
  scope_count: 2
  slug: google-bigquery-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.83
  coverage:
    artifact_dirs: 39
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 68.0
    developer_ergonomics: 57.7
    discoverability: 81.7
    operational_transparency: 35.7
  previous_composite: 60.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-bigquery/google-bigquery-2026-06-20T182029.png
security:
- kind: authentication
  name: Google BigQuery Authentication
  slug: google-bigquery-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google BigQuery Domain Security
  slug: google-bigquery-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google BigQuery Vulnerability Disclosure
  slug: google-bigquery-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-bigquery
tags:
- Analytics
- Big Data
- Cloud
- Data Warehouse
- Serverless
- SQL
website: https://www.google.com/
---
