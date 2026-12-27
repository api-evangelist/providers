---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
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
    idempotency: derived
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 50
  human_in_the_loop: 6
  name: Amazon Kendra Agentic Access
  operation_count: 68
  slug: amazon-kendra-agentic-access
  summary_line: 68 operations · 50 acting · 6 human-in-the-loop
api_count: 15
apis:
- baseURL: https://kendra.amazonaws.com
  baseurl_source: declared
  description: Operations for managing data source connectors
  name: Amazon Kendra Data Sources API
  phrasing_intents:
  - id: CreateDataSource
    intent: Create a data source connector
    question: How do I add a SharePoint or S3 data source to my Kendra index?
  - id: DeleteDataSource
    intent: Delete a data source connector
    question: How do I remove a data source connector from my index?
  - id: DescribeDataSource
    intent: Describe a data source connector
    question: What type and status is a particular data source connector?
  - id: ListDataSources
    intent: List data source connectors
    question: Which data source connectors exist on my index?
  - id: UpdateDataSource
    intent: Update a data source connector
    question: How do I change the schedule of an existing data source?
  - id: ListDataSourceSyncJobs
    intent: List data source sync jobs
    question: What sync jobs have run for a data source connector?
  - id: StartDataSourceSyncJob
    intent: Resync a data source connector
    question: How do I force a full re-sync of my data source connector?
  phrasing_ops: 7
  slug: amazon-kendra-data-sources-api
- baseURL: https://kendra.amazonaws.com
  baseurl_source: declared
  description: Operations for managing documents in the index
  name: Amazon Kendra Documents API
  phrasing_intents:
  - id: BatchDeleteDocument
    intent: Delete documents from an index
    question: How do I remove documents from an index that were added with BatchPutDocument?
  - id: BatchPutDocument
    intent: Add documents to an index
    question: How do I add documents to an index from an S3 bucket?
  - id: BatchGetDocumentStatus
    intent: Check indexing status of documents
    question: How do I check whether my documents were successfully indexed?
  phrasing_ops: 3
  slug: amazon-kendra-documents-api
- baseURL: https://kendra.amazonaws.com
  baseurl_source: declared
  description: Operations for managing search experiences
  name: Amazon Kendra Experience API
  phrasing_intents:
  - id: CreateExperience
    intent: Create a search application experience
    question: How do I build a search application with no code?
  - id: DeleteExperience
    intent: Delete a search application experience
    question: How do I remove a search application experience?
  - id: DescribeExperience
    intent: Get a search application experience
    question: What are the settings of my search application?
  - id: ListExperiences
    intent: List search application experiences
    question: Which search applications exist on my index?
  - id: UpdateExperience
    intent: Update a search application experience
    question: How do I rename a search application?
  phrasing_ops: 5
  slug: amazon-kendra-experience-api
- baseURL: https://kendra.amazonaws.com
  baseurl_source: declared
  description: Operations for creating and managing search indexes
  name: Amazon Kendra Indexes API
  phrasing_intents:
  - id: CreateIndex
    intent: Create a Kendra index
    question: How do I create a new search index in Amazon Kendra?
  - id: DeleteIndex
    intent: Delete a Kendra index
    question: How do I delete a Kendra index?
  - id: DescribeIndex
    intent: Get information about a Kendra index
    question: What is the status of my Kendra index?
  - id: UpdateIndex
    intent: Update a Kendra index
    question: How do I change the capacity units of an existing index?
  phrasing_ops: 4
  slug: amazon-kendra-indexes-api
- baseURL: https://kendra.amazonaws.com
  baseurl_source: declared
  description: Operations for querying the search index
  name: Amazon Kendra Queries API
  phrasing_intents:
  - id: Query
    intent: Search an index for a query
    question: How do I search an index for a query and get document excerpts back?
  - id: Retrieve
    intent: Retrieve long passages for a query
    question: Can I get longer passages of text back for a query than the search query returns?
  phrasing_ops: 2
  slug: amazon-kendra-queries-api
- baseURL: https://kendra.amazonaws.com
  baseurl_source: declared
  description: Operations for query autocompletion
  name: Amazon Kendra Query Suggestions API
  phrasing_intents:
  - id: GetQuerySuggestions
    intent: Get query suggestions for a search
    question: What queries are suggested to users typing a search?
  phrasing_ops: 1
  slug: amazon-kendra-query-suggestions-api
- baseURL: https://kendra.amazonaws.com
  baseurl_source: declared
  description: Operations for managing custom synonyms
  name: Amazon Kendra Thesaurus API
  phrasing_intents:
  - id: CreateThesaurus
    intent: Create a thesaurus for an index
    question: How do I add a custom synonym list to an index?
  - id: DeleteThesaurus
    intent: Delete a thesaurus from an index
    question: How do I remove a thesaurus from an index?
  - id: DescribeThesaurus
    intent: Get information about a thesaurus
    question: What state is a thesaurus in, and when was it last updated?
  - id: UpdateThesaurus
    intent: Update an existing thesaurus
    question: Can I change the synonym file behind an existing thesaurus?
  - id: ListThesauri
    intent: List thesauri for an index
    question: Which thesauri are attached to my index?
  phrasing_ops: 5
  slug: amazon-kendra-thesaurus-api
- baseURL: https://kendra.amazonaws.com
  baseurl_source: declared
  description: Operations for managing FAQ entries
  name: Amazon Kendra FA Qs API
  phrasing_intents:
  - id: CreateFaq
    intent: Add a FAQ file to an index
    question: How do I load a CSV of frequently asked questions into an index?
  - id: DeleteFaq
    intent: Remove a FAQ from an index
    question: How do I remove a FAQ I added to an index?
  - id: DescribeFaq
    intent: Get details about a FAQ
    question: What file format and S3 path were used for a FAQ?
  - id: ListFaqs
    intent: List FAQs in an index
    question: Which FAQs are attached to my index?
  phrasing_ops: 4
  slug: amazon-kendra-faqs-api
- baseURL: https://kendra.amazonaws.com
  baseurl_source: declared
  description: The Kendra Access Control Configuration API from Amazon Kendra — 5 operation(s) for kendra access control configuration.
  name: Amazon Kendra Kendra Access Control Configuration API
  phrasing_intents:
  - id: CreateAccessControlConfiguration
    intent: Create a document access control configuration
    question: How do I restrict which users or groups can see certain documents in my index?
  - id: DeleteAccessControlConfiguration
    intent: Delete a document access control configuration
    question: How do I remove an access control configuration from my index?
  - id: DescribeAccessControlConfiguration
    intent: Get a document access control configuration
    question: What users and groups are allowed to see a particular document access configuration?
  - id: ListAccessControlConfigurations
    intent: List document access control configurations
    question: Which access control configurations exist for my index?
  - id: UpdateAccessControlConfiguration
    intent: Update a document access control configuration
    question: How do I change who has access to documents in my index?
  phrasing_ops: 5
  slug: amazon-kendra-access-control-configuration-api
- baseURL: https://kendra.amazonaws.com
  baseurl_source: declared
  description: The Kendra Data Source Sync Job API from Amazon Kendra — 3 operation(s) for kendra data source sync job.
  name: Amazon Kendra Kendra Data Source Sync Job API
  phrasing_intents:
  - id: ListDataSourceSyncJobs
    intent: List data source sync jobs
    question: What sync jobs have run for my data source connector?
  - id: StartDataSourceSyncJob
    intent: Start a data source sync job
    question: How do I kick off a full sync of my data source connector?
  - id: StopDataSourceSyncJob
    intent: Stop a running data source sync job
    question: How do I stop a data source sync job that is still running?
  phrasing_ops: 3
  slug: amazon-kendra-data-source-sync-job-api
- baseURL: https://kendra.amazonaws.com
  baseurl_source: declared
  description: The Kendra Featured Results Set API from Amazon Kendra — 5 operation(s) for kendra featured results set.
  name: Amazon Kendra Kendra Featured Results Set API
  phrasing_intents:
  - id: BatchDeleteFeaturedResultsSet
    intent: Delete several featured results sets
    question: How do I remove a batch of sets of featured results from an index?
  - id: CreateFeaturedResultsSet
    intent: Create a set of featured results
    question: How do I show specific documents at the top of search results for certain queries?
  - id: DescribeFeaturedResultsSet
    intent: Get a featured results set
    question: What queries and documents are in a particular featured results set?
  - id: ListFeaturedResultsSets
    intent: List featured results sets
    question: Which sets of featured results exist on my index?
  - id: UpdateFeaturedResultsSet
    intent: Update a featured results set
    question: How do I change the queries or documents in a featured results set?
  phrasing_ops: 5
  slug: amazon-kendra-featured-results-set-api
- baseURL: https://kendra.amazonaws.com
  baseurl_source: declared
  description: The Kendra Operations API from Amazon Kendra — 18 operation(s) for kendra operations.
  name: Amazon Kendra Kendra Operations API
  phrasing_intents:
  - id: ClearQuerySuggestions
    intent: Clear an index's query suggestions
    question: How do I reset the query suggestions on an index?
  - id: Query
    intent: Search an index with a query
    question: How do I search an index with a plain text query?
  - id: Retrieve
    intent: Retrieve long passages for a query
    question: How do I get longer semantically relevant passages for a query?
  - id: SubmitFeedback
    intent: Submit feedback on search results
    question: How do I tell Kendra which search results a user clicked on?
  - id: Rescore
    intent: Rescore search results with Kendra Intelligent Ranking
    question: How do I use Kendra Intelligent Ranking to re-rank results from a search service?
  - id: AssociateEntitiesToExperience
    intent: Grant users or groups access to a search experience
    question: How do I give users or groups access to my search application?
  - id: DisassociateEntitiesFromExperience
    intent: Revoke users' or groups' access to a search experience
    question: How do I stop users or groups from accessing my search application?
  - id: AssociatePersonasToEntities
    intent: Set personas for users or groups on an experience
    question: How do I define specific permissions for users or groups on a search experience?
  phrasing_ops: 21
  slug: amazon-kendra-operations-api
- baseURL: https://kendra.amazonaws.com
  baseurl_source: declared
  description: The Kendra Principal Mapping API from Amazon Kendra — 3 operation(s) for kendra principal mapping.
  name: Amazon Kendra Kendra Principal Mapping API
  phrasing_intents:
  - id: DeletePrincipalMapping
    intent: Remove a group from a data source
    question: How do I stop a group from accessing documents on a data source?
  - id: DescribePrincipalMapping
    intent: Check processing of group mappings
    question: Are my group mapping changes being processed?
  - id: PutPrincipalMapping
    intent: Map users to a group
    question: How do I let users see documents only their group can access?
  phrasing_ops: 3
  slug: amazon-kendra-principal-mapping-api
- baseURL: https://kendra.amazonaws.com
  baseurl_source: declared
  description: The Kendra Query Suggestions Block List API from Amazon Kendra — 5 operation(s) for kendra query suggestions block list.
  name: Amazon Kendra Kendra Query Suggestions Block List API
  phrasing_intents:
  - id: CreateQuerySuggestionsBlockList
    intent: Block offensive queries from suggestions
    question: How do I stop offensive words from showing up as search suggestions?
  - id: DeleteQuerySuggestionsBlockList
    intent: Delete a query suggestions block list
    question: How do I remove a block list from query suggestions?
  - id: DescribeQuerySuggestionsBlockList
    intent: Get a query suggestions block list
    question: What words or phrases does a block list contain?
  - id: ListQuerySuggestionsBlockLists
    intent: List query suggestions block lists
    question: Which block lists exist for query suggestions on my index?
  - id: UpdateQuerySuggestionsBlockList
    intent: Update a query suggestions block list
    question: Can I change the words a block list blocks?
  phrasing_ops: 5
  slug: amazon-kendra-query-suggestions-block-list-api
- baseURL: https://kendra.amazonaws.com
  baseurl_source: declared
  description: The Kendra Rescore Execution Plan API from Amazon Kendra — 5 operation(s) for kendra rescore execution plan.
  name: Amazon Kendra Kendra Rescore Execution Plan API
  phrasing_intents:
  - id: CreateRescoreExecutionPlan
    intent: Create a rescore execution plan
    question: How do I provision capacity for rescore API calls?
  - id: DeleteRescoreExecutionPlan
    intent: Delete a rescore execution plan
    question: How do I remove a rescore execution plan I no longer use?
  - id: DescribeRescoreExecutionPlan
    intent: Get a rescore execution plan
    question: What capacity and description does a rescore execution plan have?
  - id: ListRescoreExecutionPlans
    intent: List rescore execution plans
    question: Which rescore execution plans do I have provisioned?
  - id: UpdateRescoreExecutionPlan
    intent: Update a rescore execution plan
    question: How do I increase the capacity units on an existing rescore plan?
  phrasing_ops: 5
  slug: amazon-kendra-rescore-execution-plan-api
arazzos:
- description: Load an FAQ file from S3 into an index, wait until it is active, then query for FAQ-backed answers.
  name: Amazon Kendra Create FAQ and Query
  slug: amazon-kendra-create-faq-and-query-workflow
- description: Wait for an index to be active, create a hosted search experience on it, and confirm it via the experiences list.
  name: Amazon Kendra Create Search Experience
  slug: amazon-kendra-create-search-experience-workflow
- description: Load a custom synonym thesaurus from S3 into an index, wait until it is active, then run a synonym-aware query.
  name: Amazon Kendra Create Thesaurus and Query
  slug: amazon-kendra-create-thesaurus-and-query-workflow
- description: Directly upload documents into an index, wait until they finish indexing, then run a search query.
  name: Amazon Kendra Ingest Documents and Query
  slug: amazon-kendra-ingest-documents-and-query-workflow
- description: Create an index, wait until it is active, attach a data source, and kick off the first sync job.
  name: Amazon Kendra Provision Index and Start First Sync
  slug: amazon-kendra-provision-index-and-sync-workflow
- description: Generate type-ahead query suggestions for a partial query, then run a full search using the top suggestion.
  name: Amazon Kendra Query Suggestions then Search
  slug: amazon-kendra-query-suggestions-then-search-workflow
- description: Remove stale documents from an index, upload their refreshed versions, and wait until the new versions are indexed.
  name: Amazon Kendra Refresh Documents
  slug: amazon-kendra-refresh-documents-workflow
- description: Update a data source's sync schedule, trigger an immediate sync, and wait for that sync to succeed.
  name: Amazon Kendra Reschedule and Resync Data Source
  slug: amazon-kendra-reschedule-and-resync-data-source-workflow
- description: Confirm an index is active with DescribeIndex, then run a search query against it.
  name: Amazon Kendra Resolve Index by Name and Query
  slug: amazon-kendra-resolve-index-and-query-workflow
- description: Retrieve semantically relevant passages for a question and run a parallel ranked query to enrich a RAG context.
  name: Amazon Kendra Retrieve Passages for RAG
  slug: amazon-kendra-retrieve-passages-for-rag-workflow
- description: Start a data source sync job on an existing connector, wait for it to succeed, then query the refreshed index.
  name: Amazon Kendra Sync Data Source and Query
  slug: amazon-kendra-sync-data-source-and-query-workflow
- description: Delete a data source connector, confirm it is gone, then delete the index that owned it.
  name: Amazon Kendra Teardown Data Source and Index
  slug: amazon-kendra-teardown-data-source-and-index-workflow
artifact_total: 123
collections:
- collection_type: postman
  name: Amazon Kendra API
  slug: postman-amazon-kendra
- collection_type: open
  name: Amazon Kendra Data Sources API
  slug: open-amazon-kendra-data-sources-api
- collection_type: open
  name: Amazon Kendra Data Sources Documents API
  slug: open-amazon-kendra-documents-api
- collection_type: open
  name: Amazon Kendra Data Sources Experience API
  slug: open-amazon-kendra-experience-api
- collection_type: open
  name: Amazon Kendra Data Sources FAQs API
  slug: open-amazon-kendra-faqs-api
- collection_type: open
  name: Amazon Kendra Data Sources Indexes API
  slug: open-amazon-kendra-indexes-api
- collection_type: open
  name: Amazon Kendra Data Sources Queries API
  slug: open-amazon-kendra-queries-api
- collection_type: open
  name: Amazon Kendra Data Sources Query Suggestions API
  slug: open-amazon-kendra-query-suggestions-api
- collection_type: open
  name: Amazon Kendra Data Sources Thesaurus API
  slug: open-amazon-kendra-thesaurus-api
- collection_type: open
  name: Amazon Kendra API
  slug: open-amazon-kendra
common:
- group: design
  href: https://artifacts.apis.io/amazon-kendra/rules/amazon-kendra-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-kendra-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-kendra/rules/amazon-kendra-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-kendra-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-kendra/rules/amazon-kendra-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-kendra-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-kendra/vocabulary/amazon-kendra-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-kendra-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-kendra/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-kendra/data-model/amazon-kendra-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-kendra-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-kendra/cli/amazon-kendra-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-kendra-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-kendra/changelog/amazon-kendra-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-kendra-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-kendra/conventions/amazon-kendra-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-kendra-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-kendra/conventions/amazon-kendra-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-kendra-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/kendra/latest/dg/doc-history.html
- group: design
  href: https://artifacts.apis.io/amazon-kendra/lifecycle/amazon-kendra-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-kendra-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-kendra/errors/amazon-kendra-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-kendra-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-kendra/conformance/amazon-kendra-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-kendra-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-kendra/llms/amazon-kendra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-kendra-llms.txt
- group: build
  href: https://artifacts.apis.io/amazon-kendra/mcp/amazon-kendra-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/amazon-kendra-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/amazon-kendra/mcp/amazon-kendra-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-kendra-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-kendra/well-known/amazon-kendra-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-kendra-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-kendra/well-known/amazon-kendra-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-kendra-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-kendra/hosts/amazon-kendra-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-kendra-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-kendra/vendors/amazon-kendra-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-kendra-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-kendra/packages/amazon-kendra-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-kendra-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=builderId
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: other
  href: https://artifacts.apis.io/amazon-kendra/capabilities/amazon-kendra-capability-edges.yml
  title: Amazon Kendra Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-kendra-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/amazon-kendra/rate-limits/amazon-kendra-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-kendra-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-kendra/finops/amazon-kendra-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-kendra-finops.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-kendra/plans/amazon-kendra-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-kendra-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/kendra/
- group: agent
  href: https://artifacts.apis.io/amazon-kendra/agentic-access/amazon-kendra-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-kendra-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-kendra/security/amazon-kendra-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-kendra-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-kendra/security/amazon-kendra-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-kendra-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-kendra/security/amazon-kendra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-kendra-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-kendra/authentication/amazon-kendra-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-kendra-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-kendra/overview
- group: design
  href: https://artifacts.apis.io/amazon-kendra/arazzo/amazon-kendra-create-faq-and-query-workflow.yml
  title: Amazon Kendra Create FAQ and Query
  type: Arazzo
  url: arazzo/amazon-kendra-create-faq-and-query-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-kendra/arazzo/amazon-kendra-create-search-experience-workflow.yml
  title: Amazon Kendra Create Search Experience
  type: Arazzo
  url: arazzo/amazon-kendra-create-search-experience-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-kendra/arazzo/amazon-kendra-create-thesaurus-and-query-workflow.yml
  title: Amazon Kendra Create Thesaurus and Query
  type: Arazzo
  url: arazzo/amazon-kendra-create-thesaurus-and-query-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-kendra/arazzo/amazon-kendra-ingest-documents-and-query-workflow.yml
  title: Amazon Kendra Ingest Documents and Query
  type: Arazzo
  url: arazzo/amazon-kendra-ingest-documents-and-query-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-kendra/arazzo/amazon-kendra-provision-index-and-sync-workflow.yml
  title: Amazon Kendra Provision Index and Start First Sync
  type: Arazzo
  url: arazzo/amazon-kendra-provision-index-and-sync-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-kendra/arazzo/amazon-kendra-query-suggestions-then-search-workflow.yml
  title: Amazon Kendra Query Suggestions then Search
  type: Arazzo
  url: arazzo/amazon-kendra-query-suggestions-then-search-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-kendra/arazzo/amazon-kendra-refresh-documents-workflow.yml
  title: Amazon Kendra Refresh Documents
  type: Arazzo
  url: arazzo/amazon-kendra-refresh-documents-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-kendra/arazzo/amazon-kendra-reschedule-and-resync-data-source-workflow.yml
  title: Amazon Kendra Reschedule and Resync Data Source
  type: Arazzo
  url: arazzo/amazon-kendra-reschedule-and-resync-data-source-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-kendra/arazzo/amazon-kendra-resolve-index-and-query-workflow.yml
  title: Amazon Kendra Resolve Index by Name and Query
  type: Arazzo
  url: arazzo/amazon-kendra-resolve-index-and-query-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-kendra/arazzo/amazon-kendra-retrieve-passages-for-rag-workflow.yml
  title: Amazon Kendra Retrieve Passages for RAG
  type: Arazzo
  url: arazzo/amazon-kendra-retrieve-passages-for-rag-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-kendra/arazzo/amazon-kendra-sync-data-source-and-query-workflow.yml
  title: Amazon Kendra Sync Data Source and Query
  type: Arazzo
  url: arazzo/amazon-kendra-sync-data-source-and-query-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-kendra/arazzo/amazon-kendra-teardown-data-source-and-index-workflow.yml
  title: Amazon Kendra Teardown Data Source and Index
  type: Arazzo
  url: arazzo/amazon-kendra-teardown-data-source-and-index-workflow.yml
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/machine-learning/category/artificial-intelligence/amazon-kendra/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/kendra/home
- group: build
  title: ''
  type: CLI
  url: https://docs.aws.amazon.com/cli/latest/reference/kendra/
- group: build
  title: ''
  type: SDKs
  url: https://aws.amazon.com/tools/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aws.amazon.com/
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/kendra/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/kendra/
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/kendra/pricing/
- group: operate
  title: ''
  type: FAQ
  url: https://aws.amazon.com/kendra/faqs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: design
  href: https://artifacts.apis.io/amazon-kendra/rules/amazon-kendra-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-kendra-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-kendra/vocabulary/amazon-kendra-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-kendra-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-kendra/terms/amazon-kendra-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-kendra-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-kendra/privacy/amazon-kendra-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-kendra-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-kendra/compliance/amazon-kendra-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-kendra-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-kendra/eligibility/amazon-kendra-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-kendra-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-kendra/ai-preferences/amazon-kendra-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-kendra-ai-preferences.yml
created: '2024-01-15'
description: Amazon Kendra is an intelligent enterprise search service powered by machine learning that enables organizations to index and search across multiple data sources, delivering highly accurate and relevant answers to natural language queries.
examples:
- key_count: 6
  name: Amazon Kendra Data Source Example
  slug: amazon-kendra-data-source-example
- key_count: 6
  name: Amazon Kendra Faq Example
  slug: amazon-kendra-faq-example
- key_count: 7
  name: Amazon Kendra Index Example
  slug: amazon-kendra-index-example
- key_count: 4
  name: Amazon Kendra Query Result Example
  slug: amazon-kendra-query-result-example
features:
- description: ML-powered semantic search that understands natural language queries and context to return highly accurate answers from enterprise content.
  name: Intelligent Search
- description: Kendra Retriever API enables retrieval-augmented generation workflows with optimized passage chunking and ACL-based filtering for LLM integration.
  name: GenAI RAG Support
- description: Native connectors for Amazon S3, SharePoint, Salesforce, ServiceNow, Google Drive, Confluence, and many more data repositories.
  name: Data Source Connectors
- description: Fine-tune search results based on document freshness, authoritative sources, and custom synonyms without ML expertise.
  name: Relevance Tuning
- description: No-code visual interface to build, customize, and launch search applications with drag-and-drop components.
  name: Experience Builder
- description: Visibility into quality and usability metrics and user interaction patterns to identify content gaps.
  name: Search Analytics Dashboard
- description: Preprocessing capabilities for metadata enrichment, document classification, entity extraction, and AWS AI service integration.
  name: Custom Document Enrichment
- description: Learns from user interactions and feedback to promote preferred documents to the top of search results over time.
  name: Incremental Learning
finops:
- has_sources: true
  method: derived
  name: Amazon Kendra Finops
  primary_unit: hour
  service_category: ''
  slug: amazon-kendra-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Use Kendra GenAI indices as knowledge bases in Amazon Bedrock for building generative AI applications.
  name: Amazon Bedrock
- description: Integrate Kendra indices with Amazon Q Business for AI-powered enterprise assistant experiences.
  name: Amazon Q Business
- description: Power Lex chatbots with Kendra search for FAQ-based conversational experiences.
  name: Amazon Lex
- description: Native data source connector for indexing documents stored in Amazon S3 buckets.
  name: Amazon S3
- description: Native connector to index and search SharePoint Online and SharePoint Server content.
  name: Microsoft SharePoint
- description: Index Salesforce objects and knowledge articles for enterprise search.
  name: Salesforce
- description: Connect to ServiceNow to index knowledge base articles and service catalog items.
  name: ServiceNow
- description: Use Comprehend for entity extraction and metadata enrichment during custom document enrichment.
  name: Amazon Comprehend
json_schemas:
- name: BatchDeleteFeaturedResultsSetRequest
  property_count: 2
  slug: amazon-kendra-batch-delete-featured-results-set-request
- name: CreateAccessControlConfigurationRequest
  property_count: 6
  slug: amazon-kendra-create-access-control-configuration-request
- name: CreateFeaturedResultsSetRequest
  property_count: 8
  slug: amazon-kendra-create-featured-results-set-request
- name: CreateQuerySuggestionsBlockListRequest
  property_count: 7
  slug: amazon-kendra-create-query-suggestions-block-list-request
- name: CreateRescoreExecutionPlanRequest
  property_count: 5
  slug: amazon-kendra-create-rescore-execution-plan-request
- name: CreateRescoreExecutionPlanResponse
  property_count: 2
  slug: amazon-kendra-create-rescore-execution-plan-response
- name: DataSource
  property_count: 6
  slug: amazon-kendra-data-source
- name: DeletePrincipalMappingRequest
  property_count: 4
  slug: amazon-kendra-delete-principal-mapping-request
- name: DescribeAccessControlConfigurationRequest
  property_count: 2
  slug: amazon-kendra-describe-access-control-configuration-request
- name: DescribeAccessControlConfigurationResponse
  property_count: 5
  slug: amazon-kendra-describe-access-control-configuration-response
- name: DescribeFeaturedResultsSetResponse
  property_count: 9
  slug: amazon-kendra-describe-featured-results-set-response
- name: DescribePrincipalMappingRequest
  property_count: 3
  slug: amazon-kendra-describe-principal-mapping-request
- name: DescribePrincipalMappingResponse
  property_count: 4
  slug: amazon-kendra-describe-principal-mapping-response
- name: DescribeQuerySuggestionsBlockListRequest
  property_count: 2
  slug: amazon-kendra-describe-query-suggestions-block-list-request
- name: DescribeQuerySuggestionsBlockListResponse
  property_count: 12
  slug: amazon-kendra-describe-query-suggestions-block-list-response
- name: DescribeQuerySuggestionsConfigResponse
  property_count: 10
  slug: amazon-kendra-describe-query-suggestions-config-response
- name: DescribeRescoreExecutionPlanResponse
  property_count: 9
  slug: amazon-kendra-describe-rescore-execution-plan-response
- name: Faq
  property_count: 6
  slug: amazon-kendra-faq
- name: GetSnapshotsRequest
  property_count: 5
  slug: amazon-kendra-get-snapshots-request
- name: Index
  property_count: 7
  slug: amazon-kendra-index
- name: ListAccessControlConfigurationsRequest
  property_count: 3
  slug: amazon-kendra-list-access-control-configurations-request
- name: ListAccessControlConfigurationsResponse
  property_count: 2
  slug: amazon-kendra-list-access-control-configurations-response
- name: ListDataSourceSyncJobsRequest
  property_count: 6
  slug: amazon-kendra-list-data-source-sync-jobs-request
- name: ListDataSourceSyncJobsResponse
  property_count: 2
  slug: amazon-kendra-list-data-source-sync-jobs-response
- name: ListFeaturedResultsSetsRequest
  property_count: 3
  slug: amazon-kendra-list-featured-results-sets-request
- name: ListFeaturedResultsSetsResponse
  property_count: 2
  slug: amazon-kendra-list-featured-results-sets-response
- name: ListQuerySuggestionsBlockListsRequest
  property_count: 3
  slug: amazon-kendra-list-query-suggestions-block-lists-request
- name: ListQuerySuggestionsBlockListsResponse
  property_count: 2
  slug: amazon-kendra-list-query-suggestions-block-lists-response
- name: ListRescoreExecutionPlansRequest
  property_count: 2
  slug: amazon-kendra-list-rescore-execution-plans-request
- name: ListRescoreExecutionPlansResponse
  property_count: 2
  slug: amazon-kendra-list-rescore-execution-plans-response
- name: PutPrincipalMappingRequest
  property_count: 6
  slug: amazon-kendra-put-principal-mapping-request
- name: QueryRequest
  property_count: 15
  slug: amazon-kendra-query-request
- name: QueryResult
  property_count: 4
  slug: amazon-kendra-query-result
- name: RetrieveRequest
  property_count: 8
  slug: amazon-kendra-retrieve-request
- name: StartDataSourceSyncJobRequest
  property_count: 2
  slug: amazon-kendra-start-data-source-sync-job-request
- name: StartDataSourceSyncJobResponse
  property_count: 1
  slug: amazon-kendra-start-data-source-sync-job-response
- name: StopDataSourceSyncJobRequest
  property_count: 2
  slug: amazon-kendra-stop-data-source-sync-job-request
- name: UpdateAccessControlConfigurationRequest
  property_count: 6
  slug: amazon-kendra-update-access-control-configuration-request
- name: UpdateFeaturedResultsSetRequest
  property_count: 7
  slug: amazon-kendra-update-featured-results-set-request
- name: UpdateQuerySuggestionsBlockListRequest
  property_count: 6
  slug: amazon-kendra-update-query-suggestions-block-list-request
- name: UpdateQuerySuggestionsConfigRequest
  property_count: 7
  slug: amazon-kendra-update-query-suggestions-config-request
- name: UpdateRescoreExecutionPlanRequest
  property_count: 4
  slug: amazon-kendra-update-rescore-execution-plan-request
json_structures:
- name: Amazon Kendra Data Source Structure
  property_count: 6
  slug: amazon-kendra-data-source-structure
- name: Amazon Kendra Faq Structure
  property_count: 6
  slug: amazon-kendra-faq-structure
- name: Amazon Kendra Index Structure
  property_count: 7
  slug: amazon-kendra-index-structure
- name: Amazon Kendra Query Result Structure
  property_count: 4
  slug: amazon-kendra-query-result-structure
jsonld:
- class_count: 4
  name: Amazon Kendra Context
  property_count: 16
  slug: amazon-kendra-context
layout: provider
mcp_servers:
- description: MCP server; 2 tools listed.
  name: Amazon Kendra Index MCP Server
  slug: amazon-kendra-index-mcp-server
modified: '2026-09-16'
name: Amazon Kendra
nav: Providers
network: true
overview: 'Amazon Kendra is listed with 15 APIs on the [APIs.io](https://apis.io/) network, including Data Sources API, Documents API, Experience API, and 12 more. Tagged areas include Artificial Intelligence, Amazon Web Services, Enterprise Search, Knowledge Management, and Machine Learning.


  The Amazon Kendra catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Kendra''s developer surface includes CLI, changelog, signup flow, getting-started guide, authentication, engineering blog, support, and 65 more developer resources.'
plans:
- name: Amazon Kendra Plans Pricing
  plan_count: 10
  slug: amazon-kendra-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: Amazon Kendra Rate Limits
  slug: amazon-kendra-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Kendra — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-kendra-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Amazon Kendra API Rules
  rule_count: 66
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 3
  slug: amazon-kendra-rules
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Amazon Kendra API Rules
  rule_count: 26
  severity_counts:
    error: 10
    hint: 0
    info: 0
    warn: 16
  slug: amazon-kendra-spectral-rules
score:
  band: exemplar
  composite: 81.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 78.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 81.92
  coverage:
    artifact_dirs: 49
    catalog_earned: 93.0
    catalog_earned_first_party: 24.0
    catalog_gap: 22.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 79.3
    developer_ergonomics: 82.0
    discoverability: 88.3
    operational_transparency: 78.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 81.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/amazon-kendra/amazon-kendra-2026-06-20T171715.png
security:
- kind: authentication
  name: Amazon Kendra Authentication
  slug: amazon-kendra-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Kendra Domain Security
  slug: amazon-kendra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Kendra Vulnerability Disclosure
  slug: amazon-kendra-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Kendra Trust Center
  slug: amazon-kendra-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 2
skills:
- name: amazon-kendra-ingest-documents
  slug: amazon-kendra-ingest-documents
  url: https://artifacts.apis.io/amazon-kendra/skills/amazon-kendra-ingest-documents.md
- name: amazon-kendra-search-index
  slug: amazon-kendra-search-index
  url: https://artifacts.apis.io/amazon-kendra/skills/amazon-kendra-search-index.md
slug: amazon-kendra
tags:
- Artificial Intelligence
- Amazon Web Services
- Enterprise Search
- Knowledge Management
- Machine Learning
- Natural-Language
- Search
use_cases:
- description: Help employees find accurate answers and data-driven insights across internal knowledge bases and document repositories.
  name: Employee Productivity
- description: Power self-service chatbots and agent-assist solutions for contact centers with intelligent search.
  name: Customer Service
- description: Integrate intelligent search and conversational AI into customer-facing applications via the Kendra API.
  name: SaaS Application Integration
- description: Use Kendra GenAI indices in Amazon Q Business and Amazon Bedrock knowledge bases to build RAG applications.
  name: Generative AI Applications
- description: Index and search across multiple heterogeneous data sources to create a unified knowledge search experience.
  name: Enterprise Knowledge Management
website: https://aws.amazon.com/kendra/
---
