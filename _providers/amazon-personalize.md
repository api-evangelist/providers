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
  band: agent-aware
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
    markdown_negotiation: na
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 54
  human_in_the_loop: 2
  name: Amazon Personalize Agentic Access
  operation_count: 71
  slug: amazon-personalize-agentic-access
  summary_line: 71 operations · 54 acting · 2 human-in-the-loop
api_count: 16
apis:
- baseURL: https://personalize.amazonaws.com
  baseurl_source: declared
  description: Operations for managing datasets and dataset groups
  name: Amazon Personalize Datasets API
  phrasing_intents:
  - id: CreateDataset
    intent: Create an empty dataset in a dataset group
    question: How do I create a blank dataset to import my training data into?
  - id: DeleteDataset
    intent: Delete a dataset
    question: How do I remove a dataset I no longer need?
  - id: DescribeDataset
    intent: Describe a dataset
    question: What type and schema does a given dataset use?
  - id: ListDatasets
    intent: List datasets in a dataset group
    question: Which datasets are in my dataset group?
  - id: UpdateDataset
    intent: Replace a dataset's schema
    question: Can I change the schema a dataset uses?
  - id: CreateDatasetGroup
    intent: Create a dataset group
    question: How do I create a container for my Personalize resources?
  phrasing_ops: 6
  slug: amazon-personalize-datasets-api
- baseURL: https://personalize.amazonaws.com
  baseurl_source: declared
  description: The Personalize Batch Inference Job API from Amazon Personalize — 3 operation(s) for personalize batch inference job.
  name: Amazon Personalize Personalize Batch Inference Job API
  phrasing_intents:
  - id: CreateBatchInferenceJob
    intent: Generate batch recommendations from a file
    question: How do I recommend items to a list of users from an S3 file?
  - id: DescribeBatchInferenceJob
    intent: Describe a batch inference job
    question: What status is my batch inference job in?
  - id: ListBatchInferenceJobs
    intent: List batch inference jobs for a solution version
    question: Which batch inference jobs have been run on a solution version?
  phrasing_ops: 3
  slug: amazon-personalize-batch-inference-job-api
- baseURL: https://personalize.amazonaws.com
  baseurl_source: declared
  description: The Personalize Batch Segment Job API from Amazon Personalize — 3 operation(s) for personalize batch segment job.
  name: Amazon Personalize Personalize Batch Segment Job API
  phrasing_intents:
  - id: CreateBatchSegmentJob
    intent: Generate user segments in a batch
    question: How do I create a batch job that segments users from a solution version?
  - id: DescribeBatchSegmentJob
    intent: Describe a batch segment job
    question: What status is my batch segment job in?
  - id: ListBatchSegmentJobs
    intent: List batch segment jobs for a solution version
    question: Which batch segment jobs have run against a solution version?
  phrasing_ops: 3
  slug: amazon-personalize-batch-segment-job-api
- baseURL: https://personalize.amazonaws.com
  baseurl_source: declared
  description: The Personalize Campaign API from Amazon Personalize — 5 operation(s) for personalize campaign.
  name: Amazon Personalize Personalize Campaign API
  phrasing_intents:
  - id: CreateCampaign
    intent: Deploy a solution version as a campaign
    question: How do I deploy a trained model so I can call GetRecommendations?
  - id: DeleteCampaign
    intent: Delete a campaign
    question: How do I stop a campaign from charging me while I'm not using it?
  - id: DescribeCampaign
    intent: Get a campaign's status and properties
    question: Is my campaign deployed and active yet?
  - id: ListCampaigns
    intent: List campaigns
    question: Which campaigns are using a particular solution?
  - id: UpdateCampaign
    intent: Update a campaign's model or settings
    question: How do I switch an existing campaign to a retrained solution version?
  phrasing_ops: 5
  slug: amazon-personalize-campaign-api
- baseURL: https://personalize.amazonaws.com
  baseurl_source: declared
  description: The Personalize Data Deletion Job API from Amazon Personalize — 3 operation(s) for personalize data deletion job.
  name: Amazon Personalize Personalize Data Deletion Job API
  phrasing_intents:
  - id: CreateDataDeletionJob
    intent: Delete users from a dataset group
    question: How do I delete specific users from a Personalize dataset group?
  - id: DescribeDataDeletionJob
    intent: Describe a data deletion job
    question: Has my user deletion job finished?
  - id: ListDataDeletionJobs
    intent: List data deletion jobs
    question: Which user deletion jobs have run on my dataset group?
  phrasing_ops: 3
  slug: amazon-personalize-data-deletion-job-api
- baseURL: https://personalize.amazonaws.com
  baseurl_source: declared
  description: The Personalize Dataset Export Job API from Amazon Personalize — 3 operation(s) for personalize dataset export job.
  name: Amazon Personalize Personalize Dataset Export Job API
  phrasing_intents:
  - id: CreateDatasetExportJob
    intent: Export a dataset to Amazon S3
    question: How do I export a dataset to S3 so I can train a model offline?
  - id: DescribeDatasetExportJob
    intent: Check a dataset export job's status
    question: Has my dataset export finished yet?
  - id: ListDatasetExportJobs
    intent: List dataset export jobs
    question: Which dataset export jobs exist for one dataset?
  phrasing_ops: 3
  slug: amazon-personalize-dataset-export-job-api
- baseURL: https://personalize.amazonaws.com
  baseurl_source: declared
  description: The Personalize Dataset Group API from Amazon Personalize — 4 operation(s) for personalize dataset group.
  name: Amazon Personalize Personalize Dataset Group API
  phrasing_intents:
  - id: CreateDatasetGroup
    intent: Create a dataset group for Personalize
    question: How do I create a dataset group to hold my item, user and action datasets?
  - id: DeleteDatasetGroup
    intent: Delete a dataset group
    question: How do I delete a dataset group I no longer use?
  - id: DescribeDatasetGroup
    intent: Describe a dataset group
    question: What are the details of a dataset group?
  - id: ListDatasetGroups
    intent: List dataset groups
    question: Which dataset groups do I have?
  phrasing_ops: 4
  slug: amazon-personalize-dataset-group-api
- baseURL: https://personalize.amazonaws.com
  baseurl_source: declared
  description: The Personalize Dataset Import Job API from Amazon Personalize — 3 operation(s) for personalize dataset import job.
  name: Amazon Personalize Personalize Dataset Import Job API
  phrasing_intents:
  - id: CreateDatasetImportJob
    intent: Import training data into a dataset
    question: How do I load my product catalog into a Personalize dataset?
  - id: DescribeDatasetImportJob
    intent: Check a dataset import job
    question: Has my dataset import finished?
  - id: ListDatasetImportJobs
    intent: List dataset import jobs
    question: Which import jobs have run against a dataset?
  phrasing_ops: 3
  slug: amazon-personalize-dataset-import-job-api
- baseURL: https://personalize.amazonaws.com
  baseurl_source: declared
  description: The Personalize Event Tracker API from Amazon Personalize — 4 operation(s) for personalize event tracker.
  name: Amazon Personalize Personalize Event Tracker API
  phrasing_intents:
  - id: CreateEventTracker
    intent: Create an event tracker for event data
    question: How do I start tracking user events for a dataset group?
  - id: DeleteEventTracker
    intent: Delete an event tracker
    question: How do I stop tracking events by deleting an event tracker?
  - id: DescribeEventTracker
    intent: Describe an event tracker
    question: What status is my event tracker in?
  - id: ListEventTrackers
    intent: List event trackers
    question: Which event trackers exist in my account?
  phrasing_ops: 4
  slug: amazon-personalize-event-tracker-api
- baseURL: https://personalize.amazonaws.com
  baseurl_source: declared
  description: The Personalize Filter API from Amazon Personalize — 4 operation(s) for personalize filter.
  name: Amazon Personalize Personalize Filter API
  phrasing_intents:
  - id: CreateFilter
    intent: Create a recommendation filter
    question: How do I filter which items a user sees in recommendations?
  - id: DeleteFilter
    intent: Delete a recommendation filter
    question: How do I remove a filter I no longer use?
  - id: DescribeFilter
    intent: Describe a recommendation filter
    question: What expression and properties does a filter use?
  - id: ListFilters
    intent: List filters in a dataset group
    question: Which filters exist in my dataset group?
  phrasing_ops: 4
  slug: amazon-personalize-filter-api
- baseURL: https://personalize.amazonaws.com
  baseurl_source: declared
  description: The Personalize Metric Attribution API from Amazon Personalize — 5 operation(s) for personalize metric attribution.
  name: Amazon Personalize Personalize Metric Attribution API
  phrasing_intents:
  - id: CreateMetricAttribution
    intent: Create a metric attribution
    question: How do I measure the impact of recommendations on my events?
  - id: DeleteMetricAttribution
    intent: Delete a metric attribution
    question: How do I remove a metric attribution?
  - id: DescribeMetricAttribution
    intent: Describe a metric attribution
    question: What metrics and output config does a metric attribution have?
  - id: ListMetricAttributions
    intent: List metric attributions
    question: Which metric attributions exist for a dataset group?
  - id: UpdateMetricAttribution
    intent: Update a metric attribution
    question: How do I add metrics to an existing metric attribution?
  phrasing_ops: 5
  slug: amazon-personalize-metric-attribution-api
- baseURL: https://personalize.amazonaws.com
  baseurl_source: declared
  description: The Personalize Operations API from Amazon Personalize — 10 operation(s) for personalize operations.
  name: Amazon Personalize Personalize Operations API
  phrasing_intents:
  - id: DescribeAlgorithm
    intent: Describe a recommendation algorithm
    question: What does a given Personalize algorithm do and what hyperparameters does it use?
  - id: DescribeFeatureTransformation
    intent: Describe a feature transformation
    question: How do I see the feature transformation used to prepare input data for a model?
  - id: DescribeRecipe
    intent: Describe a recipe
    question: What algorithm, hyperparameters and feature transformation make up a recipe?
  - id: ListRecipes
    intent: List available recipes
    question: Which recipes are available for creating solutions?
  - id: GetSolutionMetrics
    intent: Get metrics for a solution version
    question: How well did a trained solution version perform on its test data?
  - id: ListMetricAttributionMetrics
    intent: List metrics for metric attribution
    question: Which metrics does a metric attribution track?
  - id: ListTagsForResource
    intent: List tags on a resource
    question: What tags are attached to a Personalize resource?
  - id: StopSolutionVersionCreation
    intent: Stop a solution version creation
    question: Can I stop a solution version that is still training?
  phrasing_ops: 18
  slug: amazon-personalize-operations-api
- baseURL: https://personalize.amazonaws.com
  baseurl_source: declared
  description: The Personalize Recommender API from Amazon Personalize — 7 operation(s) for personalize recommender.
  name: Amazon Personalize Personalize Recommender API
  phrasing_intents:
  - id: CreateRecommender
    intent: Create a recommender
    question: How do I create a recommender that uses a recipe for a domain dataset group?
  - id: DeleteRecommender
    intent: Delete a recommender
    question: How do I deactivate and remove a recommender so it stops being used in GetRecommendations?
  - id: DescribeRecommender
    intent: Describe a recommender
    question: What is the status of my recommender, and why did it fail to create?
  - id: ListRecommenders
    intent: List recommenders
    question: Which recommenders exist in my domain dataset group?
  - id: StartRecommender
    intent: Start an inactive recommender
    question: How do I reactivate a recommender that is currently inactive?
  - id: StopRecommender
    intent: Stop an active recommender
    question: How do I pause billing and automatic retraining for a recommender?
  - id: UpdateRecommender
    intent: Update a recommender's configuration
    question: How do I change the columns a recommender uses for training?
  phrasing_ops: 7
  slug: amazon-personalize-recommender-api
- baseURL: https://personalize.amazonaws.com
  baseurl_source: declared
  description: The Personalize Schema API from Amazon Personalize — 4 operation(s) for personalize schema.
  name: Amazon Personalize Personalize Schema API
  phrasing_intents:
  - id: CreateSchema
    intent: Create a schema for a dataset
    question: How do I create a schema for a dataset in a domain dataset group?
  - id: DeleteSchema
    intent: Delete a schema
    question: How do I delete a schema?
  - id: DescribeSchema
    intent: Describe a schema
    question: What fields does a schema contain?
  - id: ListSchemas
    intent: List schemas
    question: Which schemas exist in my account?
  phrasing_ops: 4
  slug: amazon-personalize-schema-api
- baseURL: https://personalize.amazonaws.com
  baseurl_source: declared
  description: The Personalize Solution API from Amazon Personalize — 5 operation(s) for personalize solution.
  name: Amazon Personalize Personalize Solution API
  phrasing_intents:
  - id: CreateSolution
    intent: Create a recommendation solution
    question: How do I create a solution to train a recommendation model?
  - id: DeleteSolution
    intent: Delete a solution and its versions
    question: How do I delete a solution I'm no longer using?
  - id: DescribeSolution
    intent: Describe a solution
    question: What recipe and configuration does a solution use?
  - id: ListSolutions
    intent: List solutions in a dataset group
    question: Which solutions exist in my dataset group?
  - id: UpdateSolution
    intent: Change a solution's automatic training settings
    question: How do I change how often a solution trains automatically?
  phrasing_ops: 5
  slug: amazon-personalize-solution-api
- baseURL: https://personalize.amazonaws.com
  baseurl_source: declared
  description: The Personalize Solution Version API from Amazon Personalize — 3 operation(s) for personalize solution version.
  name: Amazon Personalize Personalize Solution Version API
  phrasing_intents:
  - id: CreateSolutionVersion
    intent: Train a new version of a solution
    question: How do I train a new version of a custom Personalize solution?
  - id: DescribeSolutionVersion
    intent: Describe a solution version
    question: What are the properties of a specific solution version?
  - id: ListSolutionVersions
    intent: List versions of a solution
    question: Which versions exist for my solution?
  phrasing_ops: 3
  slug: amazon-personalize-solution-version-api
arazzos:
- description: Create an empty Amazon Personalize dataset group for organizing training datasets.
  name: Amazon Personalize Create a Dataset Group
  slug: amazon-personalize-create-dataset-group-workflow
artifact_total: 138
collections:
- collection_type: postman
  name: Amazon Personalize API
  slug: postman-amazon-personalize
- collection_type: open
  name: Amazon Personalize Datasets API
  slug: open-amazon-personalize-datasets-api
- collection_type: open
  name: Amazon Personalize API
  slug: open-amazon-personalize
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: design
  href: https://artifacts.apis.io/amazon-personalize/rules/amazon-personalize-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-personalize-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-personalize/rules/amazon-personalize-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-personalize-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-personalize/rules/amazon-personalize-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-personalize-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-personalize/vocabulary/amazon-personalize-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-personalize-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-personalize/data-model/amazon-personalize-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-personalize-data-model.yml
- group: operate
  href: https://artifacts.apis.io/amazon-personalize/changelog/amazon-personalize-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-personalize-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-personalize/conventions/amazon-personalize-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-personalize-conventions.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: design
  href: https://artifacts.apis.io/amazon-personalize/lifecycle/amazon-personalize-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-personalize-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-personalize/errors/amazon-personalize-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-personalize-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-personalize/conformance/amazon-personalize-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-personalize-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-personalize/llms/amazon-personalize-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-personalize-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-personalize/well-known/amazon-personalize-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-personalize-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-personalize/well-known/amazon-personalize-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-personalize-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-personalize/hosts/amazon-personalize-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-personalize-hosts.yml
- group: build
  href: https://artifacts.apis.io/amazon-personalize/integrations/amazon-personalize-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amazon-personalize-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-personalize/vendors/amazon-personalize-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-personalize-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-personalize/packages/amazon-personalize-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-personalize-packages.yml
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
  type: DeveloperPortal
  url: https://developer.amazon.com/
- group: other
  href: https://artifacts.apis.io/amazon-personalize/capabilities/amazon-personalize-capability-edges.yml
  title: Amazon Personalize Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-personalize-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-personalize/plans/amazon-personalize-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-personalize-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-personalize/rate-limits/amazon-personalize-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-personalize-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-personalize/finops/amazon-personalize-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-personalize-finops.yml
- group: agent
  href: https://artifacts.apis.io/amazon-personalize/agentic-access/amazon-personalize-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-personalize-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-personalize/security/amazon-personalize-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-personalize-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-personalize/security/amazon-personalize-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-personalize-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-personalize/security/amazon-personalize-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-personalize-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-personalize/authentication/amazon-personalize-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-personalize-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-personalize/overview
- group: design
  href: https://artifacts.apis.io/amazon-personalize/arazzo/amazon-personalize-create-dataset-group-workflow.yml
  title: Amazon Personalize Create a Dataset Group
  type: Arazzo
  url: arazzo/amazon-personalize-create-dataset-group-workflow.yml
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/machine-learning/category/artificial-intelligence/amazon-personalize/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/personalize/
- group: docs
  title: ''
  type: CLI Reference
  url: https://docs.aws.amazon.com/cli/latest/reference/personalize/
- group: build
  title: ''
  type: SDKs
  url: https://aws.amazon.com/tools/
- group: operate
  title: ''
  type: Service Status
  url: https://status.aws.amazon.com/
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/personalize/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/personalize/
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/personalize/pricing/
- group: operate
  title: ''
  type: FAQ
  url: https://aws.amazon.com/personalize/faqs/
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
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/amazon-personalize
- group: build
  title: ''
  type: Code Examples
  url: https://docs.aws.amazon.com/code-library/latest/ug/personalize_code_examples.html
- group: design
  href: https://artifacts.apis.io/amazon-personalize/rules/amazon-personalize-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-personalize-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-personalize/vocabulary/amazon-personalize-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-personalize-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/amazon-personalize/json-ld/amazon-personalize-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-personalize-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-personalize/json-ld/amazon-personalize-openapi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-personalize-openapi-context.jsonld
- group: docs
  href: https://artifacts.apis.io/amazon-personalize/json-schema/amazon-personalize-schema.json
  title: Amazon Personalize
  type: JSONSchema
  url: json-schema/amazon-personalize-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-personalize/json-schema/openapi-campaign-schema.json
  title: Openapi Campaign
  type: JSONSchema
  url: json-schema/openapi-campaign-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-personalize/json-schema/openapi-create-dataset-group-request-schema.json
  title: Openapi Create Dataset Group Request
  type: JSONSchema
  url: json-schema/openapi-create-dataset-group-request-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-personalize/json-schema/openapi-dataset-group-schema.json
  title: Openapi Dataset Group
  type: JSONSchema
  url: json-schema/openapi-dataset-group-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-personalize/json-schema/openapi-solution-schema.json
  title: Openapi Solution
  type: JSONSchema
  url: json-schema/openapi-solution-schema.json
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-personalize/terms/amazon-personalize-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-personalize-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-personalize/privacy/amazon-personalize-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-personalize-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-personalize/compliance/amazon-personalize-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-personalize-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-personalize/eligibility/amazon-personalize-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-personalize-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-personalize/ai-preferences/amazon-personalize-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-personalize-ai-preferences.yml
created: '2024-01-15'
description: Amazon Personalize is a fully managed machine learning service that enables developers to create individualized recommendations for customers using their applications. Its control-plane API manages datasets, schemas, import and export jobs, solutions, campaigns, recommenders and filters, while the separate Personalize Runtime and Personalize Events APIs serve real-time recommendations and ingest interaction events, all signed with AWS Signature Version 4.
examples:
- key_count: 12
  name: Amazon Personalize Example
  slug: amazon-personalize-example
- key_count: 5
  name: Openapi Campaign Example
  slug: openapi-campaign-example
- key_count: 2
  name: Openapi Create Dataset Group Request Example
  slug: openapi-create-dataset-group-request-example
- key_count: 5
  name: Openapi Dataset Group Example
  slug: openapi-dataset-group-example
- key_count: 5
  name: Openapi Solution Example
  slug: openapi-solution-example
finops:
- has_sources: true
  method: derived
  name: Amazon Personalize Finops
  primary_unit: 1,000 recommendations
  service_category: ''
  slug: amazon-personalize-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
json_schemas:
- name: CreateBatchInferenceJobRequest
  property_count: 11
  slug: amazon-personalize-create-batch-inference-job-request
- name: CreateBatchInferenceJobResponse
  property_count: 1
  slug: amazon-personalize-create-batch-inference-job-response
- name: CreateBatchSegmentJobRequest
  property_count: 8
  slug: amazon-personalize-create-batch-segment-job-request
- name: CreateBatchSegmentJobResponse
  property_count: 1
  slug: amazon-personalize-create-batch-segment-job-response
- name: CreateCampaignRequest
  property_count: 5
  slug: amazon-personalize-create-campaign-request
- name: CreateDataDeletionJobRequest
  property_count: 5
  slug: amazon-personalize-create-data-deletion-job-request
- name: CreateDataDeletionJobResponse
  property_count: 1
  slug: amazon-personalize-create-data-deletion-job-response
- name: CreateDatasetExportJobRequest
  property_count: 6
  slug: amazon-personalize-create-dataset-export-job-request
- name: CreateDatasetExportJobResponse
  property_count: 1
  slug: amazon-personalize-create-dataset-export-job-response
- name: CreateDatasetGroupRequest
  property_count: 5
  slug: amazon-personalize-create-dataset-group-request
- name: CreateDatasetGroupResponse
  property_count: 2
  slug: amazon-personalize-create-dataset-group-response
- name: CreateDatasetImportJobRequest
  property_count: 7
  slug: amazon-personalize-create-dataset-import-job-request
- name: CreateDatasetImportJobResponse
  property_count: 1
  slug: amazon-personalize-create-dataset-import-job-response
- name: CreateEventTrackerRequest
  property_count: 3
  slug: amazon-personalize-create-event-tracker-request
- name: CreateEventTrackerResponse
  property_count: 2
  slug: amazon-personalize-create-event-tracker-response
- name: CreateFilterRequest
  property_count: 4
  slug: amazon-personalize-create-filter-request
- name: CreateFilterResponse
  property_count: 1
  slug: amazon-personalize-create-filter-response
- name: CreateMetricAttributionRequest
  property_count: 4
  slug: amazon-personalize-create-metric-attribution-request
- name: CreateRecommenderRequest
  property_count: 5
  slug: amazon-personalize-create-recommender-request
- name: CreateSchemaRequest
  property_count: 3
  slug: amazon-personalize-create-schema-request
- name: CreateSchemaResponse
  property_count: 1
  slug: amazon-personalize-create-schema-response
- name: CreateSolutionRequest
  property_count: 10
  slug: amazon-personalize-create-solution-request
- name: CreateSolutionVersionRequest
  property_count: 4
  slug: amazon-personalize-create-solution-version-request
- name: CreateSolutionVersionResponse
  property_count: 1
  slug: amazon-personalize-create-solution-version-response
- name: DeleteCampaignRequest
  property_count: 1
  slug: amazon-personalize-delete-campaign-request
- name: DeleteDatasetGroupRequest
  property_count: 1
  slug: amazon-personalize-delete-dataset-group-request
- name: DeleteEventTrackerRequest
  property_count: 1
  slug: amazon-personalize-delete-event-tracker-request
- name: DeleteFilterRequest
  property_count: 1
  slug: amazon-personalize-delete-filter-request
- name: DeleteMetricAttributionRequest
  property_count: 1
  slug: amazon-personalize-delete-metric-attribution-request
- name: DeleteRecommenderRequest
  property_count: 1
  slug: amazon-personalize-delete-recommender-request
- name: DeleteSchemaRequest
  property_count: 1
  slug: amazon-personalize-delete-schema-request
- name: DescribeBatchInferenceJobRequest
  property_count: 1
  slug: amazon-personalize-describe-batch-inference-job-request
- name: DescribeBatchInferenceJobResponse
  property_count: 1
  slug: amazon-personalize-describe-batch-inference-job-response
- name: DescribeBatchSegmentJobRequest
  property_count: 1
  slug: amazon-personalize-describe-batch-segment-job-request
- name: DescribeBatchSegmentJobResponse
  property_count: 1
  slug: amazon-personalize-describe-batch-segment-job-response
- name: DescribeCampaignRequest
  property_count: 1
  slug: amazon-personalize-describe-campaign-request
- name: DescribeDataDeletionJobRequest
  property_count: 1
  slug: amazon-personalize-describe-data-deletion-job-request
- name: DescribeDataDeletionJobResponse
  property_count: 1
  slug: amazon-personalize-describe-data-deletion-job-response
- name: DescribeDatasetExportJobRequest
  property_count: 1
  slug: amazon-personalize-describe-dataset-export-job-request
- name: DescribeDatasetExportJobResponse
  property_count: 1
  slug: amazon-personalize-describe-dataset-export-job-response
- name: DescribeDatasetGroupRequest
  property_count: 1
  slug: amazon-personalize-describe-dataset-group-request
- name: DescribeDatasetImportJobRequest
  property_count: 1
  slug: amazon-personalize-describe-dataset-import-job-request
- name: DescribeDatasetImportJobResponse
  property_count: 1
  slug: amazon-personalize-describe-dataset-import-job-response
- name: DescribeEventTrackerRequest
  property_count: 1
  slug: amazon-personalize-describe-event-tracker-request
- name: DescribeFilterRequest
  property_count: 1
  slug: amazon-personalize-describe-filter-request
- name: DescribeMetricAttributionRequest
  property_count: 1
  slug: amazon-personalize-describe-metric-attribution-request
- name: DescribeRecommenderRequest
  property_count: 1
  slug: amazon-personalize-describe-recommender-request
- name: DescribeSchemaRequest
  property_count: 1
  slug: amazon-personalize-describe-schema-request
- name: DescribeSolutionRequest
  property_count: 1
  slug: amazon-personalize-describe-solution-request
- name: DescribeSolutionVersionRequest
  property_count: 1
  slug: amazon-personalize-describe-solution-version-request
- name: DescribeSolutionVersionResponse
  property_count: 1
  slug: amazon-personalize-describe-solution-version-response
- name: GetActionRecommendationsRequest
  property_count: 5
  slug: amazon-personalize-get-action-recommendations-request
- name: GetPersonalizedRankingRequest
  property_count: 7
  slug: amazon-personalize-get-personalized-ranking-request
- name: GetRecommendationsRequest
  property_count: 10
  slug: amazon-personalize-get-recommendations-request
- name: ListBatchInferenceJobsRequest
  property_count: 3
  slug: amazon-personalize-list-batch-inference-jobs-request
- name: ListBatchInferenceJobsResponse
  property_count: 2
  slug: amazon-personalize-list-batch-inference-jobs-response
- name: ListBatchSegmentJobsRequest
  property_count: 3
  slug: amazon-personalize-list-batch-segment-jobs-request
- name: ListBatchSegmentJobsResponse
  property_count: 2
  slug: amazon-personalize-list-batch-segment-jobs-response
- name: ListCampaignsRequest
  property_count: 3
  slug: amazon-personalize-list-campaigns-request
- name: ListCampaignsResponse
  property_count: 2
  slug: amazon-personalize-list-campaigns-response
- name: ListDataDeletionJobsRequest
  property_count: 3
  slug: amazon-personalize-list-data-deletion-jobs-request
- name: ListDataDeletionJobsResponse
  property_count: 2
  slug: amazon-personalize-list-data-deletion-jobs-response
- name: ListDatasetExportJobsRequest
  property_count: 3
  slug: amazon-personalize-list-dataset-export-jobs-request
- name: ListDatasetExportJobsResponse
  property_count: 2
  slug: amazon-personalize-list-dataset-export-jobs-response
- name: ListDatasetGroupsRequest
  property_count: 2
  slug: amazon-personalize-list-dataset-groups-request
- name: ListDatasetGroupsResponse
  property_count: 2
  slug: amazon-personalize-list-dataset-groups-response
- name: ListDatasetImportJobsRequest
  property_count: 3
  slug: amazon-personalize-list-dataset-import-jobs-request
- name: ListDatasetImportJobsResponse
  property_count: 2
  slug: amazon-personalize-list-dataset-import-jobs-response
- name: ListEventTrackersRequest
  property_count: 3
  slug: amazon-personalize-list-event-trackers-request
- name: ListEventTrackersResponse
  property_count: 2
  slug: amazon-personalize-list-event-trackers-response
- name: ListFiltersRequest
  property_count: 3
  slug: amazon-personalize-list-filters-request
- name: ListFiltersResponse
  property_count: 2
  slug: amazon-personalize-list-filters-response
- name: ListMetricAttributionsRequest
  property_count: 3
  slug: amazon-personalize-list-metric-attributions-request
- name: ListMetricAttributionsResponse
  property_count: 2
  slug: amazon-personalize-list-metric-attributions-response
- name: ListRecipesRequest
  property_count: 4
  slug: amazon-personalize-list-recipes-request
- name: ListRecommendersRequest
  property_count: 3
  slug: amazon-personalize-list-recommenders-request
- name: ListRecommendersResponse
  property_count: 2
  slug: amazon-personalize-list-recommenders-response
- name: ListSchemasRequest
  property_count: 2
  slug: amazon-personalize-list-schemas-request
- name: ListSchemasResponse
  property_count: 2
  slug: amazon-personalize-list-schemas-response
- name: ListSolutionVersionsRequest
  property_count: 3
  slug: amazon-personalize-list-solution-versions-request
- name: ListSolutionVersionsResponse
  property_count: 2
  slug: amazon-personalize-list-solution-versions-response
- name: ListSolutionsRequest
  property_count: 3
  slug: amazon-personalize-list-solutions-request
- name: ListSolutionsResponse
  property_count: 2
  slug: amazon-personalize-list-solutions-response
- name: PutActionInteractionsRequest
  property_count: 2
  slug: amazon-personalize-put-action-interactions-request
- name: PutEventsRequest
  property_count: 4
  slug: amazon-personalize-put-events-request
- name: Amazon Personalize Dataset Group Definition
  property_count: 12
  slug: amazon-personalize
- name: UpdateCampaignRequest
  property_count: 4
  slug: amazon-personalize-update-campaign-request
- name: UpdateMetricAttributionRequest
  property_count: 4
  slug: amazon-personalize-update-metric-attribution-request
- name: UpdateRecommenderRequest
  property_count: 2
  slug: amazon-personalize-update-recommender-request
- name: UpdateSolutionRequest
  property_count: 4
  slug: amazon-personalize-update-solution-request
- name: UpdateSolutionResponse
  property_count: 1
  slug: amazon-personalize-update-solution-response
- name: Campaign
  property_count: 5
  slug: openapi-campaign
- name: CreateDatasetGroupRequest
  property_count: 2
  slug: openapi-create-dataset-group-request
- name: DatasetGroup
  property_count: 5
  slug: openapi-dataset-group
- name: Solution
  property_count: 5
  slug: openapi-solution
json_structures:
- name: Amazon Personalize Structure
  property_count: 12
  slug: amazon-personalize-structure
- name: Openapi Campaign Structure
  property_count: 5
  slug: openapi-campaign-structure
- name: Openapi Create Dataset Group Request Structure
  property_count: 2
  slug: openapi-create-dataset-group-request-structure
- name: Openapi Dataset Group Structure
  property_count: 5
  slug: openapi-dataset-group-structure
- name: Openapi Solution Structure
  property_count: 5
  slug: openapi-solution-structure
jsonld:
- class_count: 0
  name: Amazon Personalize Context
  property_count: 5
  slug: amazon-personalize-context
- class_count: 4
  name: Amazon Personalize Openapi Context
  property_count: 10
  slug: amazon-personalize-openapi-context
layout: provider
modified: '2026-05-19'
name: Amazon Personalize
nav: Providers
network: true
overview: 'Amazon Personalize is listed with 16 APIs on the [APIs.io](https://apis.io/) network, including Datasets API, Personalize Batch Inference Job API, Personalize Batch Segment Job API, and 13 more. Tagged areas include Artificial Intelligence, Amazon Web Services, Customer Experience, Machine Learning, and Personalization.


  The Amazon Personalize catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Amazon Personalize''s developer surface includes getting-started guide, changelog, signup flow, authentication, engineering blog, support, developer console, and 59 more developer resources.'
plans:
- name: Amazon Personalize Plans Pricing
  plan_count: 24
  slug: amazon-personalize-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 9
  name: Amazon Personalize Rate Limits
  slug: amazon-personalize-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Amazon Personalize — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: amazon-personalize-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Amazon Personalize API Rules
  rule_count: 65
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 5
  slug: amazon-personalize-rules
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Amazon Personalize API Rules
  rule_count: 25
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 13
  slug: amazon-personalize-spectral-rules
score:
  band: exemplar
  composite: 77.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 75.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.94
  coverage:
    artifact_dirs: 47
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
    developer_ergonomics: 70.9
    discoverability: 91.1
    operational_transparency: 71.4
  previous_composite: 77.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: derived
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
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-personalize/amazon-personalize-2026-06-20T171758.png
security:
- kind: authentication
  name: Amazon Personalize Authentication
  slug: amazon-personalize-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Personalize Domain Security
  slug: amazon-personalize-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Personalize Vulnerability Disclosure
  slug: amazon-personalize-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Personalize Trust Center
  slug: amazon-personalize-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-personalize
tags:
- Artificial Intelligence
- Amazon Web Services
- Customer Experience
- Machine Learning
- Personalization
- Recommendations
website: https://aws.amazon.com/personalize/
---
