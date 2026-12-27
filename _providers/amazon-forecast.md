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
  band: agent-aware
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
    idempotency: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 1
  name: Amazon Forecast Agentic Access
  operation_count: 64
  slug: amazon-forecast-agentic-access
  summary_line: 64 operations · 49 acting · 1 human-in-the-loop
api_count: 17
apis:
- baseURL: https://forecast.amazonaws.com
  baseurl_source: declared
  description: Logical groupings of related datasets
  name: Amazon Forecast Dataset Groups API
  phrasing_intents:
  - id: CreateDatasetGroup
    intent: Create a dataset group
    question: How do I group related datasets together for forecasting?
  - id: DeleteDatasetGroup
    intent: Delete a dataset group
    question: Can I delete a dataset group I no longer use?
  - id: DescribeDatasetGroup
    intent: Describe a dataset group
    question: Which datasets are in a dataset group?
  - id: ListDatasetGroups
    intent: List dataset groups
    question: What dataset groups have I created?
  - id: UpdateDatasetGroup
    intent: Replace the datasets in a dataset group
    question: Can I swap out the datasets in a dataset group?
  phrasing_ops: 5
  slug: amazon-forecast-dataset-groups-api
- baseURL: https://forecast.amazonaws.com
  baseurl_source: declared
  description: Dataset management for training data
  name: Amazon Forecast Datasets API
  phrasing_intents:
  - id: CreateDataset
    intent: Create a Forecast dataset
    question: How do I create a dataset for time-series forecasting?
  - id: DeleteDataset
    intent: Delete a Forecast dataset
    question: How do I delete a dataset I no longer need?
  - id: DescribeDataset
    intent: Describe a Forecast dataset
    question: What are the details of a dataset I created?
  - id: ListDatasets
    intent: List Forecast datasets
    question: Which datasets have I created for forecasting?
  phrasing_ops: 4
  slug: amazon-forecast-datasets-api
- baseURL: https://forecast.amazonaws.com
  baseurl_source: declared
  description: Forecast data export to S3
  name: Amazon Forecast Export Jobs API
  phrasing_intents:
  - id: CreateForecastExportJob
    intent: Export a forecast to S3
    question: How do I export a forecast to my S3 bucket?
  phrasing_ops: 1
  slug: amazon-forecast-export-jobs-api
- baseURL: https://forecast.amazonaws.com
  baseurl_source: declared
  description: Generated forecast outputs
  name: Amazon Forecast Forecasts API
  phrasing_intents:
  - id: CreateForecast
    intent: Create a forecast from a predictor
    question: How do I generate a forecast for each item in my dataset?
  - id: DeleteForecast
    intent: Delete a forecast
    question: How do I delete a forecast I no longer need?
  - id: DescribeForecast
    intent: Describe a forecast
    question: What are the properties of a forecast I created?
  - id: ListForecasts
    intent: List my forecasts
    question: Which forecasts have I created with Forecast?
  phrasing_ops: 4
  slug: amazon-forecast-forecasts-api
- baseURL: https://forecast.amazonaws.com
  baseurl_source: declared
  description: ML models trained on dataset groups
  name: Amazon Forecast Predictors API
  phrasing_intents:
  - id: CreatePredictor
    intent: Create a legacy predictor for forecasting
    question: How do I train a legacy predictor on my dataset group?
  - id: DeletePredictor
    intent: Delete a predictor
    question: How do I delete a predictor I no longer need?
  - id: DescribePredictor
    intent: Describe a legacy predictor
    question: What dataset import jobs and algorithms were used to train a legacy predictor?
  - id: ListPredictors
    intent: List predictors
    question: Which predictors have I created with the legacy CreatePredictor?
  phrasing_ops: 4
  slug: amazon-forecast-predictors-api
- baseURL: https://forecast.amazonaws.com
  baseurl_source: declared
  description: Resource metadata labels
  name: Amazon Forecast Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a Forecast resource
    question: Which tags are attached to my Forecast dataset or predictor?
  - id: TagResource
    intent: Tag a Forecast resource
    question: How do I add tags to a Forecast dataset or predictor?
  phrasing_ops: 2
  slug: amazon-forecast-tags-api
- baseURL: https://forecast.amazonaws.com
  baseurl_source: declared
  description: The Forecast Dataset Import Job API from Amazon Forecast — 4 operation(s) for forecast dataset import job.
  name: Amazon Forecast Forecast Dataset Import Job API
  phrasing_intents:
  - id: CreateDatasetImportJob
    intent: Import training data into a dataset
    question: How do I load my CSV or Parquet training data into a Forecast dataset?
  - id: DeleteDatasetImportJob
    intent: Delete a dataset import job
    question: Can I delete a dataset import job that failed to create?
  - id: DescribeDatasetImportJob
    intent: Describe a dataset import job
    question: Did my dataset import job succeed or fail?
  - id: ListDatasetImportJobs
    intent: List dataset import jobs
    question: Which dataset import jobs have I created?
  phrasing_ops: 4
  slug: amazon-forecast-dataset-import-job-api
- baseURL: https://forecast.amazonaws.com
  baseurl_source: declared
  description: The Forecast Explainability API from Amazon Forecast — 4 operation(s) for forecast explainability.
  name: Amazon Forecast Forecast Explainability API
  phrasing_intents:
  - id: CreateExplainability
    intent: Create an explainability for a predictor
    question: How do I explain why a forecast turned out the way it did?
  - id: DeleteExplainability
    intent: Delete an explainability
    question: Can I delete an explainability I no longer need?
  - id: DescribeExplainability
    intent: Describe an explainability
    question: What are the details of an explainability I created?
  - id: ListExplainabilities
    intent: List explainabilities
    question: Which explainabilities have I created?
  phrasing_ops: 4
  slug: amazon-forecast-explainability-api
- baseURL: https://forecast.amazonaws.com
  baseurl_source: declared
  description: The Forecast Explainability Export API from Amazon Forecast — 4 operation(s) for forecast explainability export.
  name: Amazon Forecast Forecast Explainability Export API
  phrasing_intents:
  - id: CreateExplainabilityExport
    intent: Export explainability results to S3
    question: How do I export the explainability results of a forecast model?
  - id: DeleteExplainabilityExport
    intent: Delete an explainability export
    question: Can I delete an explainability export I no longer need?
  - id: DescribeExplainabilityExport
    intent: Describe an explainability export
    question: What status is my explainability export in?
  - id: ListExplainabilityExports
    intent: List explainability exports
    question: Which explainability exports have I created?
  phrasing_ops: 4
  slug: amazon-forecast-explainability-export-api
- baseURL: https://forecast.amazonaws.com
  baseurl_source: declared
  description: The Forecast Forecast Export Job API from Amazon Forecast — 3 operation(s) for forecast forecast export job.
  name: Amazon Forecast Forecast Forecast Export Job API
  phrasing_intents:
  - id: CreateForecastExportJob
    intent: Export a forecast to Amazon S3
    question: How do I export a forecast to my S3 bucket?
  - id: DeleteForecastExportJob
    intent: Delete a forecast export job
    question: Can I delete a forecast export job I no longer need?
  - id: DescribeForecastExportJob
    intent: Describe a forecast export job
    question: What status is my forecast export job in?
  - id: ListForecastExportJobs
    intent: List forecast export jobs
    question: Which forecast export jobs have I created?
  phrasing_ops: 4
  slug: amazon-forecast-forecast-export-job-api
- baseURL: https://forecast.amazonaws.com
  baseurl_source: declared
  description: The Forecast Monitor API from Amazon Forecast — 4 operation(s) for forecast monitor.
  name: Amazon Forecast Forecast Monitor API
  phrasing_intents:
  - id: CreateMonitor
    intent: Create a predictor monitor
    question: How do I monitor an existing auto predictor's performance over time?
  - id: DeleteMonitor
    intent: Delete a predictor monitor
    question: How do I remove a predictor monitor I no longer need?
  - id: DescribeMonitor
    intent: Describe a predictor monitor
    question: What is the status and last evaluation of a predictor monitor?
  - id: ListMonitors
    intent: List predictor monitors
    question: Which monitors have I created for my predictors?
  phrasing_ops: 4
  slug: amazon-forecast-monitor-api
- baseURL: https://forecast.amazonaws.com
  baseurl_source: declared
  description: The Forecast Operations API from Amazon Forecast — 7 operation(s) for forecast operations.
  name: Amazon Forecast Forecast Operations API
  phrasing_intents:
  - id: ResumeResource
    intent: Resume a stopped monitor
    question: How do I restart a monitor that I stopped?
  - id: CreateAutoPredictor
    intent: Create an Amazon Forecast auto predictor
    question: How do I train a new forecasting predictor without picking algorithms myself?
  - id: DescribeAutoPredictor
    intent: Describe an auto-predictor
    question: What are the settings of a predictor created with auto-predictor?
  - id: DeleteResourceTree
    intent: Delete a predictor and its child resources
    question: How do I delete a predictor along with all its forecasts and export jobs?
  - id: GetAccuracyMetrics
    intent: Get accuracy metrics for a predictor
    question: How accurate was the model trained by my predictor?
  - id: ListMonitorEvaluations
    intent: List a monitor's evaluation results
    question: What did my predictor monitor find during each evaluation window?
  - id: ListWhatIfAnalyses
    intent: List what-if analyses
    question: Which what-if analyses have I run?
  phrasing_ops: 7
  slug: amazon-forecast-operations-api
- baseURL: https://forecast.amazonaws.com
  baseurl_source: declared
  description: The Forecast Predictor Backtest Export Job API from Amazon Forecast — 4 operation(s) for forecast predictor backtest export job.
  name: Amazon Forecast Forecast Predictor Backtest Export Job API
  phrasing_intents:
  - id: CreatePredictorBacktestExportJob
    intent: Export a predictor's backtest results
    question: How do I export the backtest forecasts and accuracy metrics of a predictor?
  - id: DeletePredictorBacktestExportJob
    intent: Delete a predictor backtest export job
    question: How do I delete a backtest export job I no longer need?
  - id: DescribePredictorBacktestExportJob
    intent: Describe a predictor backtest export job
    question: What status and accuracy metrics does a predictor backtest export job have?
  - id: ListPredictorBacktestExportJobs
    intent: List predictor backtest export jobs
    question: Which backtest export jobs have I created for a predictor?
  phrasing_ops: 4
  slug: amazon-forecast-predictor-backtest-export-job-api
- baseURL: https://forecast.amazonaws.com
  baseurl_source: declared
  description: The Forecast Resource API from Amazon Forecast — 3 operation(s) for forecast resource.
  name: Amazon Forecast Forecast Resource API
  phrasing_intents:
  - id: StopResource
    intent: Stop a Forecast resource
    question: How do I stop a dataset import job that's still running?
  - id: TagResource
    intent: Tag a Forecast resource
    question: How do I add a cost-center tag to a predictor?
  - id: UntagResource
    intent: Remove tags from a Forecast resource
    question: How do I remove a tag from a predictor?
  phrasing_ops: 3
  slug: amazon-forecast-resource-api
- baseURL: https://forecast.amazonaws.com
  baseurl_source: declared
  description: The Forecast What If Analysis API from Amazon Forecast — 3 operation(s) for forecast what if analysis.
  name: Amazon Forecast Forecast What If Analysis API
  phrasing_intents:
  - id: CreateWhatIfAnalysis
    intent: Run a what-if scenario on a forecast
    question: How do I model a sale on my baseline forecast?
  - id: DeleteWhatIfAnalysis
    intent: Delete a what-if analysis
    question: How do I delete a what-if analysis?
  - id: DescribeWhatIfAnalysis
    intent: Describe a what-if analysis
    question: What is the status of my what-if analysis?
  phrasing_ops: 3
  slug: amazon-forecast-what-if-analysis-api
- baseURL: https://forecast.amazonaws.com
  baseurl_source: declared
  description: The Forecast What If Forecast API from Amazon Forecast — 4 operation(s) for forecast what if forecast.
  name: Amazon Forecast Forecast What If Forecast API
  phrasing_intents:
  - id: CreateWhatIfForecast
    intent: Create a what-if forecast
    question: How do I create a forecast that assumes a price change?
  - id: DeleteWhatIfForecast
    intent: Delete a what-if forecast
    question: How do I delete a what-if forecast?
  - id: DescribeWhatIfForecast
    intent: Describe a what-if forecast
    question: What is the status of my what-if forecast?
  - id: ListWhatIfForecasts
    intent: List what-if forecasts
    question: Which what-if forecasts have I created?
  phrasing_ops: 4
  slug: amazon-forecast-what-if-forecast-api
- baseURL: https://forecast.amazonaws.com
  baseurl_source: declared
  description: The Forecast What If Forecast Export API from Amazon Forecast — 4 operation(s) for forecast what if forecast export.
  name: Amazon Forecast Forecast What If Forecast Export API
  phrasing_intents:
  - id: CreateWhatIfForecastExport
    intent: Export a what-if forecast to S3
    question: How do I export a what-if forecast to my S3 bucket?
  - id: DeleteWhatIfForecastExport
    intent: Delete a what-if forecast export
    question: Can I delete a what-if forecast export that failed to create?
  - id: DescribeWhatIfForecastExport
    intent: Describe a what-if forecast export
    question: When was a what-if forecast export created and last modified?
  - id: ListWhatIfForecastExports
    intent: List what-if forecast exports
    question: Which what-if forecast exports have I created?
  phrasing_ops: 4
  slug: amazon-forecast-what-if-forecast-export-api
arazzos:
- description: Create a dataset, dataset group, predictor, and forecast in a single chained pass.
  name: Amazon Forecast End to End Pipeline
  slug: amazon-forecast-end-to-end-pipeline-workflow
- description: Create a forecast, wait until ACTIVE, export it to S3, and read its tags.
  name: Amazon Forecast Export Forecast
  slug: amazon-forecast-export-forecast-workflow
- description: Create a forecast from a predictor, poll until ACTIVE, and tag it.
  name: Amazon Forecast Generate Forecast
  slug: amazon-forecast-generate-forecast-workflow
- description: Create a dataset group, wait until ACTIVE, then train a predictor on it.
  name: Amazon Forecast Group Then Train
  slug: amazon-forecast-group-then-train-workflow
- description: Train a predictor, wait until ACTIVE, then create a forecast and wait until ACTIVE.
  name: Amazon Forecast Predict and Forecast
  slug: amazon-forecast-predict-and-forecast-workflow
- description: Create a dataset group, poll the listing until it is ACTIVE, and tag it.
  name: Amazon Forecast Provision Dataset Group
  slug: amazon-forecast-provision-dataset-group-workflow
- description: Create a dataset, poll until it becomes ACTIVE, and tag it.
  name: Amazon Forecast Provision Dataset
  slug: amazon-forecast-provision-dataset-workflow
- description: Create a dataset, wait until ACTIVE, then create a dataset group containing it.
  name: Amazon Forecast Register Dataset to Group
  slug: amazon-forecast-register-dataset-to-group-workflow
- description: Create a predictor, poll the listing until it is ACTIVE, and tag it.
  name: Amazon Forecast Train Predictor
  slug: amazon-forecast-train-predictor-workflow
artifact_total: 141
collections:
- collection_type: postman
  name: Amazon Forecast API
  slug: postman-amazon-forecast
- collection_type: open
  name: Amazon Forecast Dataset Groups API
  slug: open-amazon-forecast-dataset-groups-api
- collection_type: open
  name: Amazon Forecast Dataset Groups Datasets API
  slug: open-amazon-forecast-datasets-api
- collection_type: open
  name: Amazon Forecast Dataset Groups Export Jobs API
  slug: open-amazon-forecast-export-jobs-api
- collection_type: open
  name: Amazon Forecast Dataset Groups Forecasts API
  slug: open-amazon-forecast-forecasts-api
- collection_type: open
  name: Amazon Forecast Dataset Groups Predictors API
  slug: open-amazon-forecast-predictors-api
- collection_type: open
  name: Amazon Forecast Dataset Groups Tags API
  slug: open-amazon-forecast-tags-api
- collection_type: open
  name: Amazon Forecast API
  slug: open-amazon-forecast
common:
- group: design
  href: https://artifacts.apis.io/amazon-forecast/rules/amazon-forecast-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-forecast-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-forecast/rules/amazon-forecast-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-forecast-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-forecast/rules/amazon-forecast-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-forecast-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-forecast/vocabulary/amazon-forecast-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-forecast-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-forecast/data-model/amazon-forecast-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-forecast-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-forecast/cli/amazon-forecast-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-forecast-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-forecast/changelog/amazon-forecast-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-forecast-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-forecast/conventions/amazon-forecast-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-forecast-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/forecast/latest/dg/doc-history.html
- group: design
  href: https://artifacts.apis.io/amazon-forecast/lifecycle/amazon-forecast-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-forecast-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-forecast/errors/amazon-forecast-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-forecast-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-forecast/conformance/amazon-forecast-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-forecast-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-forecast/llms/amazon-forecast-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-forecast-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-forecast/well-known/amazon-forecast-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-forecast-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon-forecast/well-known/amazon-forecast-amazon-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-forecast-amazon-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-forecast/well-known/amazon-forecast-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-forecast-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-forecast/hosts/amazon-forecast-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-forecast-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-forecast/vendors/amazon-forecast-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-forecast-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-forecast/packages/amazon-forecast-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-forecast-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-forecast/packages/amazon-forecast-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-forecast-packages.yml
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
- group: operate
  title: ''
  type: ChangeLog
  url: https://aws.amazon.com/about-aws/whats-new/2022/08/amazon-forecast-what-if-analyses/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/what-is-rds
- group: commercial
  href: https://artifacts.apis.io/amazon-forecast/plans/amazon-forecast-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-forecast-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-forecast/rate-limits/amazon-forecast-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-forecast-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-forecast/finops/amazon-forecast-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-forecast-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-forecast/capabilities/amazon-forecast-capability-edges.yml
  title: Amazon Forecast Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-forecast-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/amazon-forecast/agentic-access/amazon-forecast-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-forecast-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-forecast/security/amazon-forecast-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-forecast-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-forecast/security/amazon-forecast-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-forecast-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-forecast/security/amazon-forecast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-forecast-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-forecast/authentication/amazon-forecast-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-forecast-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-forecast/overview
- group: design
  href: https://artifacts.apis.io/amazon-forecast/arazzo/amazon-forecast-end-to-end-pipeline-workflow.yml
  title: Amazon Forecast End to End Pipeline
  type: Arazzo
  url: arazzo/amazon-forecast-end-to-end-pipeline-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-forecast/arazzo/amazon-forecast-export-forecast-workflow.yml
  title: Amazon Forecast Export Forecast
  type: Arazzo
  url: arazzo/amazon-forecast-export-forecast-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-forecast/arazzo/amazon-forecast-generate-forecast-workflow.yml
  title: Amazon Forecast Generate Forecast
  type: Arazzo
  url: arazzo/amazon-forecast-generate-forecast-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-forecast/arazzo/amazon-forecast-group-then-train-workflow.yml
  title: Amazon Forecast Group Then Train
  type: Arazzo
  url: arazzo/amazon-forecast-group-then-train-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-forecast/arazzo/amazon-forecast-predict-and-forecast-workflow.yml
  title: Amazon Forecast Predict and Forecast
  type: Arazzo
  url: arazzo/amazon-forecast-predict-and-forecast-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-forecast/arazzo/amazon-forecast-provision-dataset-group-workflow.yml
  title: Amazon Forecast Provision Dataset Group
  type: Arazzo
  url: arazzo/amazon-forecast-provision-dataset-group-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-forecast/arazzo/amazon-forecast-provision-dataset-workflow.yml
  title: Amazon Forecast Provision Dataset
  type: Arazzo
  url: arazzo/amazon-forecast-provision-dataset-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-forecast/arazzo/amazon-forecast-register-dataset-to-group-workflow.yml
  title: Amazon Forecast Register Dataset to Group
  type: Arazzo
  url: arazzo/amazon-forecast-register-dataset-to-group-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-forecast/arazzo/amazon-forecast-train-predictor-workflow.yml
  title: Amazon Forecast Train Predictor
  type: Arazzo
  url: arazzo/amazon-forecast-train-predictor-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/forecast/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/forecast/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/forecast/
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
  url: https://aws.amazon.com/blogs/machine-learning/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/forecast/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/amazon-forecast
- group: design
  href: https://artifacts.apis.io/amazon-forecast/rules/amazon-forecast-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-forecast-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-forecast/vocabulary/amazon-forecast-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-forecast-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/amazon-forecast/json-ld/amazon-forecast-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-forecast-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-forecast/terms/amazon-forecast-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-forecast-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-forecast/privacy/amazon-forecast-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-forecast-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-forecast/compliance/amazon-forecast-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-forecast-compliance.yml
created: '2026-03-16'
description: Amazon Forecast is a fully managed service that uses machine learning to deliver highly accurate forecasts. It analyzes your historical time-series data and automatically selects the right machine learning algorithms to generate accurate forecasts with no machine learning expertise required.
examples:
- key_count: 8
  name: Amazon Forecast Dataset Example
  slug: amazon-forecast-dataset-example
- key_count: 7
  name: Amazon Forecast Dataset Group Example
  slug: amazon-forecast-dataset-group-example
- key_count: 7
  name: Amazon Forecast Forecast Example
  slug: amazon-forecast-forecast-example
- key_count: 10
  name: Amazon Forecast Predictor Example
  slug: amazon-forecast-predictor-example
- key_count: 2
  name: Amazon Forecast Tag Example
  slug: amazon-forecast-tag-example
features:
- description: Automatically evaluates and selects from over 60 ML algorithms to find the best fit for your time-series data.
  name: AutoML
- description: Generates quantile forecasts (p10, p50, p90) to estimate demand uncertainty and plan inventory buffers.
  name: Probabilistic Forecasts
- description: Pre-built domain configurations for retail, workforce, traffic, and cloud capacity forecasting.
  name: Domain-Specific Models
- description: Incorporate external factors (price, promotions, holidays) as related time-series data to improve accuracy.
  name: Related Time Series
- description: Automatic tuning of model hyperparameters to maximize forecast accuracy.
  name: HPO (Hyperparameter Optimization)
- description: Forecast Explainability reports show which features most impact each individual forecast.
  name: Explainability
- description: Export forecast results to Amazon S3 in CSV format for downstream consumption.
  name: S3 Export
finops:
- has_sources: true
  method: derived
  name: Amazon Forecast Finops
  primary_unit: 1000 forecast data points
  service_category: ''
  slug: amazon-forecast-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-forecast.png
integrations:
- description: Import training datasets and export forecast results to S3.
  name: Amazon S3
- description: Transform and prepare time-series data for Forecast using AWS Glue ETL jobs.
  name: AWS Glue
- description: Combine Amazon Forecast with SageMaker for custom ML pipelines.
  name: Amazon SageMaker
- description: Control access to Forecast datasets, predictors, and forecasts with IAM policies.
  name: AWS IAM
- description: Monitor Forecast job status, errors, and API usage metrics.
  name: Amazon CloudWatch
- description: Encrypt Forecast datasets and training data with customer-managed KMS keys.
  name: AWS KMS
- description: Visualize exported forecast data in QuickSight dashboards.
  name: Amazon QuickSight
json_schemas:
- name: CreateAutoPredictorRequest
  property_count: 13
  slug: amazon-forecast-create-auto-predictor-request
- name: CreateDatasetImportJobRequest
  property_count: 10
  slug: amazon-forecast-create-dataset-import-job-request
- name: CreateExplainabilityExportRequest
  property_count: 5
  slug: amazon-forecast-create-explainability-export-request
- name: CreateExplainabilityRequest
  property_count: 9
  slug: amazon-forecast-create-explainability-request
- name: CreateForecastExportJobRequest
  property_count: 5
  slug: amazon-forecast-create-forecast-export-job-request
- name: CreateMonitorRequest
  property_count: 3
  slug: amazon-forecast-create-monitor-request
- name: CreatePredictorBacktestExportJobRequest
  property_count: 5
  slug: amazon-forecast-create-predictor-backtest-export-job-request
- name: CreateWhatIfAnalysisRequest
  property_count: 4
  slug: amazon-forecast-create-what-if-analysis-request
- name: CreateWhatIfAnalysisResponse
  property_count: 1
  slug: amazon-forecast-create-what-if-analysis-response
- name: CreateWhatIfForecastRequest
  property_count: 5
  slug: amazon-forecast-create-what-if-forecast-request
- name: DatasetGroup
  property_count: 7
  slug: amazon-forecast-dataset-group
- name: Dataset
  property_count: 8
  slug: amazon-forecast-dataset
- name: DeleteDatasetImportJobRequest
  property_count: 1
  slug: amazon-forecast-delete-dataset-import-job-request
- name: DeleteExplainabilityExportRequest
  property_count: 1
  slug: amazon-forecast-delete-explainability-export-request
- name: DeleteExplainabilityRequest
  property_count: 1
  slug: amazon-forecast-delete-explainability-request
- name: DeleteForecastExportJobRequest
  property_count: 1
  slug: amazon-forecast-delete-forecast-export-job-request
- name: DeleteMonitorRequest
  property_count: 1
  slug: amazon-forecast-delete-monitor-request
- name: DeletePredictorBacktestExportJobRequest
  property_count: 1
  slug: amazon-forecast-delete-predictor-backtest-export-job-request
- name: DeleteWhatIfAnalysisRequest
  property_count: 1
  slug: amazon-forecast-delete-what-if-analysis-request
- name: DeleteWhatIfForecastRequest
  property_count: 1
  slug: amazon-forecast-delete-what-if-forecast-request
- name: DescribeAutoPredictorResponse
  property_count: 19
  slug: amazon-forecast-describe-auto-predictor-response
- name: DescribeDatasetImportJobRequest
  property_count: 1
  slug: amazon-forecast-describe-dataset-import-job-request
- name: DescribeDatasetImportJobResponse
  property_count: 17
  slug: amazon-forecast-describe-dataset-import-job-response
- name: DescribeExplainabilityExportRequest
  property_count: 1
  slug: amazon-forecast-describe-explainability-export-request
- name: DescribeExplainabilityExportResponse
  property_count: 9
  slug: amazon-forecast-describe-explainability-export-response
- name: DescribeExplainabilityRequest
  property_count: 1
  slug: amazon-forecast-describe-explainability-request
- name: DescribeExplainabilityResponse
  property_count: 14
  slug: amazon-forecast-describe-explainability-response
- name: DescribeForecastExportJobRequest
  property_count: 1
  slug: amazon-forecast-describe-forecast-export-job-request
- name: DescribeForecastExportJobResponse
  property_count: 9
  slug: amazon-forecast-describe-forecast-export-job-response
- name: DescribeMonitorRequest
  property_count: 1
  slug: amazon-forecast-describe-monitor-request
- name: DescribeMonitorResponse
  property_count: 11
  slug: amazon-forecast-describe-monitor-response
- name: DescribePredictorBacktestExportJobRequest
  property_count: 1
  slug: amazon-forecast-describe-predictor-backtest-export-job-request
- name: DescribePredictorBacktestExportJobResponse
  property_count: 9
  slug: amazon-forecast-describe-predictor-backtest-export-job-response
- name: DescribeWhatIfAnalysisRequest
  property_count: 1
  slug: amazon-forecast-describe-what-if-analysis-request
- name: DescribeWhatIfAnalysisResponse
  property_count: 9
  slug: amazon-forecast-describe-what-if-analysis-response
- name: DescribeWhatIfForecastExportResponse
  property_count: 10
  slug: amazon-forecast-describe-what-if-forecast-export-response
- name: DescribeWhatIfForecastRequest
  property_count: 1
  slug: amazon-forecast-describe-what-if-forecast-request
- name: DescribeWhatIfForecastResponse
  property_count: 11
  slug: amazon-forecast-describe-what-if-forecast-response
- name: Forecast
  property_count: 7
  slug: amazon-forecast-forecast
- name: GetAccuracyMetricsResponse
  property_count: 4
  slug: amazon-forecast-get-accuracy-metrics-response
- name: ListDatasetImportJobsRequest
  property_count: 3
  slug: amazon-forecast-list-dataset-import-jobs-request
- name: ListDatasetImportJobsResponse
  property_count: 2
  slug: amazon-forecast-list-dataset-import-jobs-response
- name: ListExplainabilitiesRequest
  property_count: 3
  slug: amazon-forecast-list-explainabilities-request
- name: ListExplainabilitiesResponse
  property_count: 2
  slug: amazon-forecast-list-explainabilities-response
- name: ListExplainabilityExportsRequest
  property_count: 3
  slug: amazon-forecast-list-explainability-exports-request
- name: ListExplainabilityExportsResponse
  property_count: 2
  slug: amazon-forecast-list-explainability-exports-response
- name: ListForecastExportJobsRequest
  property_count: 3
  slug: amazon-forecast-list-forecast-export-jobs-request
- name: ListForecastExportJobsResponse
  property_count: 2
  slug: amazon-forecast-list-forecast-export-jobs-response
- name: ListMonitorEvaluationsRequest
  property_count: 4
  slug: amazon-forecast-list-monitor-evaluations-request
- name: ListMonitorEvaluationsResponse
  property_count: 2
  slug: amazon-forecast-list-monitor-evaluations-response
- name: ListMonitorsRequest
  property_count: 3
  slug: amazon-forecast-list-monitors-request
- name: ListMonitorsResponse
  property_count: 2
  slug: amazon-forecast-list-monitors-response
- name: ListPredictorBacktestExportJobsRequest
  property_count: 3
  slug: amazon-forecast-list-predictor-backtest-export-jobs-request
- name: ListPredictorBacktestExportJobsResponse
  property_count: 2
  slug: amazon-forecast-list-predictor-backtest-export-jobs-response
- name: ListWhatIfAnalysesRequest
  property_count: 3
  slug: amazon-forecast-list-what-if-analyses-request
- name: ListWhatIfForecastExportsRequest
  property_count: 3
  slug: amazon-forecast-list-what-if-forecast-exports-request
- name: ListWhatIfForecastsRequest
  property_count: 3
  slug: amazon-forecast-list-what-if-forecasts-request
- name: ListWhatIfForecastsResponse
  property_count: 2
  slug: amazon-forecast-list-what-if-forecasts-response
- name: Predictor
  property_count: 10
  slug: amazon-forecast-predictor
- name: StopResourceRequest
  property_count: 1
  slug: amazon-forecast-stop-resource-request
- name: TagResourceRequest
  property_count: 2
  slug: amazon-forecast-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: amazon-forecast-tag-resource-response
- name: Tag
  property_count: 2
  slug: amazon-forecast-tag
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-forecast-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-forecast-untag-resource-response
json_structures:
- name: Amazon Forecast Dataset Group Structure
  property_count: 0
  slug: amazon-forecast-dataset-group-structure
- name: Amazon Forecast Dataset Structure
  property_count: 0
  slug: amazon-forecast-dataset-structure
- name: Amazon Forecast Forecast Structure
  property_count: 0
  slug: amazon-forecast-forecast-structure
- name: Amazon Forecast Predictor Structure
  property_count: 0
  slug: amazon-forecast-predictor-structure
- name: Amazon Forecast Tag Structure
  property_count: 0
  slug: amazon-forecast-tag-structure
jsonld:
- class_count: 5
  name: Amazon Forecast Context
  property_count: 15
  slug: amazon-forecast-context
layout: provider
modified: '2026-05-19'
name: Amazon Forecast
nav: Providers
network: true
overview: 'Amazon Forecast is listed with 17 APIs on the [APIs.io](https://apis.io/) network, including Dataset Groups API, Datasets API, Export Jobs API, and 14 more. Tagged areas include Amazon Web Services, Forecasting, Machine Learning, Predictive Analytics, and Time Series.


  The Amazon Forecast catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Forecast''s developer surface includes CLI, changelog, signup flow, getting-started guide, authentication, developer portal, documentation, and 58 more developer resources.'
plans:
- name: Amazon Forecast Plans Pricing
  plan_count: 12
  slug: amazon-forecast-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: Amazon Forecast Rate Limits
  slug: amazon-forecast-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Forecast — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-forecast-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Amazon Forecast API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: amazon-forecast-rules
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Amazon Forecast API Rules
  rule_count: 35
  severity_counts:
    error: 7
    hint: 0
    info: 3
    warn: 25
  slug: amazon-forecast-spectral-rules
score:
  band: exemplar
  composite: 78.6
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
    base: 76.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.55
  coverage:
    artifact_dirs: 46
    catalog_earned: 87.0
    catalog_earned_first_party: 12.0
    catalog_gap: 28.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 85.2
    developer_ergonomics: 80.2
    discoverability: 91.1
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 78.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 17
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
screenshot: https://apis.io/screenshots/amazon-forecast/amazon-forecast-2026-06-20T171651.png
security:
- kind: authentication
  name: Amazon Forecast Authentication
  slug: amazon-forecast-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Forecast Domain Security
  slug: amazon-forecast-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Forecast Vulnerability Disclosure
  slug: amazon-forecast-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Forecast Trust Center
  slug: amazon-forecast-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-forecast
tags:
- Amazon Web Services
- Forecasting
- Machine Learning
- Predictive Analytics
- Time Series
use_cases:
- description: Predict item-level sales for inventory planning and replenishment across stores.
  name: Retail Demand Forecasting
- description: Forecast staffing needs for contact centers and seasonal workforce management.
  name: Workforce Capacity Planning
- description: Predict EC2 capacity requirements to optimize reserved instance purchases.
  name: Cloud Resource Forecasting
- description: Forecast component and raw material demand to reduce stockouts and carrying costs.
  name: Supply Chain Optimization
- description: Project revenue by product, region, and channel for financial planning.
  name: Financial Revenue Forecasting
- description: Predict electricity load and generation requirements for grid balancing.
  name: Energy Load Forecasting
website: https://aws.amazon.com/forecast/
---
