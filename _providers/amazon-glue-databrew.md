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
    dry_run_mode: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 1
  name: Amazon Glue DataBrew Agentic Access
  operation_count: 44
  slug: amazon-glue-databrew-agentic-access
  summary_line: 44 operations · 28 acting · 1 human-in-the-loop
api_count: 10
apis:
- baseURL: https://databrew.amazonaws.com
  baseurl_source: declared
  description: The Datasets API from Amazon Glue DataBrew — 2 operation(s) for datasets.
  name: Amazon Glue DataBrew Datasets API
  phrasing_intents:
  - id: CreateDataset
    intent: Create a DataBrew dataset
    question: How do I create a dataset from an S3 file in DataBrew?
  - id: ListDatasets
    intent: List DataBrew datasets
    question: Which datasets exist in my DataBrew project?
  - id: DeleteDataset
    intent: Delete a DataBrew dataset
    question: How do I delete a dataset I no longer need?
  - id: DescribeDataset
    intent: Describe a DataBrew dataset
    question: What input and format does a particular dataset use?
  - id: UpdateDataset
    intent: Update a DataBrew dataset
    question: How do I change the input of an existing dataset?
  phrasing_ops: 5
  slug: amazon-glue-databrew-datasets-api
- baseURL: https://databrew.amazonaws.com
  baseurl_source: declared
  description: The Jobs API from Amazon Glue DataBrew — 6 operation(s) for jobs.
  name: Amazon Glue DataBrew Jobs API
  phrasing_intents:
  - id: DeleteJob
    intent: Delete a DataBrew job
    question: How do I delete a DataBrew job I no longer need?
  - id: DescribeJob
    intent: Get a DataBrew job definition
    question: What does a specific DataBrew job do and what recipe does it use?
  - id: ListJobs
    intent: List DataBrew jobs
    question: Which DataBrew jobs are defined in my project?
  - id: DescribeJobRun
    intent: Get a DataBrew job run
    question: What happened during a particular run of a DataBrew job?
  - id: ListJobRuns
    intent: List previous runs of a job
    question: What runs have been done for a DataBrew job in the past?
  - id: StartJobRun
    intent: Run a DataBrew job
    question: How do I kick off a DataBrew job to process a dataset?
  - id: StopJobRun
    intent: Stop a running DataBrew job run
    question: How do I stop a DataBrew job run that is still running?
  phrasing_ops: 7
  slug: amazon-glue-databrew-jobs-api
- baseURL: https://databrew.amazonaws.com
  baseurl_source: declared
  description: The Projects API from Amazon Glue DataBrew — 4 operation(s) for projects.
  name: Amazon Glue DataBrew Projects API
  phrasing_intents:
  - id: CreateProject
    intent: Create a DataBrew project
    question: How do I create a DataBrew project from an existing dataset?
  - id: ListProjects
    intent: List DataBrew projects
    question: Which DataBrew projects have I created?
  - id: DeleteProject
    intent: Delete a DataBrew project
    question: How do I delete a DataBrew project I no longer need?
  - id: DescribeProject
    intent: Describe a DataBrew project
    question: What dataset and recipe is a DataBrew project using?
  - id: UpdateProject
    intent: Update a DataBrew project
    question: Can I change the sample size of an existing DataBrew project?
  - id: SendProjectSessionAction
    intent: Apply a recipe step in a session
    question: Can I apply a single recipe step to a project in an open session?
  - id: StartProjectSession
    intent: Start an interactive DataBrew session
    question: How do I open an interactive session on a DataBrew project?
  phrasing_ops: 7
  slug: amazon-glue-databrew-projects-api
- baseURL: https://databrew.amazonaws.com
  baseurl_source: declared
  description: The Recipes API from Amazon Glue DataBrew — 5 operation(s) for recipes.
  name: Amazon Glue DataBrew Recipes API
  phrasing_intents:
  - id: CreateRecipe
    intent: Create a DataBrew recipe
    question: How do I create a recipe that cleans my dataset?
  - id: ListRecipes
    intent: List DataBrew recipes
    question: Which DataBrew recipes have I defined?
  - id: DescribeRecipe
    intent: Describe a recipe version
    question: What steps does a specific recipe version contain?
  - id: UpdateRecipe
    intent: Update a recipe's latest working version
    question: How do I change the steps in a recipe I'm still working on?
  - id: BatchDeleteRecipeVersion
    intent: Delete several recipe versions at once
    question: Can I remove multiple old recipe versions in one request?
  - id: DeleteRecipeVersion
    intent: Delete one recipe version
    question: How do I delete a single old version of a recipe?
  - id: PublishRecipe
    intent: Publish a recipe version
    question: How do I publish my latest working recipe so others can use it?
  phrasing_ops: 7
  slug: amazon-glue-databrew-recipes-api
- baseURL: https://databrew.amazonaws.com
  baseurl_source: declared
  description: The Rulesets API from Amazon Glue DataBrew — 2 operation(s) for rulesets.
  name: Amazon Glue DataBrew Rulesets API
  phrasing_intents:
  - id: CreateRuleset
    intent: Create a data quality ruleset
    question: How do I create a ruleset to validate a dataset's data quality?
  - id: ListRulesets
    intent: List data quality rulesets
    question: Which data quality rulesets exist in my account?
  - id: DeleteRuleset
    intent: Delete a ruleset
    question: How do I delete a ruleset I no longer need?
  - id: DescribeRuleset
    intent: Get a ruleset's details
    question: What rules are in a particular ruleset?
  - id: UpdateRuleset
    intent: Update a ruleset's rules
    question: How do I change the rules in an existing ruleset?
  phrasing_ops: 5
  slug: amazon-glue-databrew-rulesets-api
- baseURL: https://databrew.amazonaws.com
  baseurl_source: declared
  description: The Schedules API from Amazon Glue DataBrew — 2 operation(s) for schedules.
  name: Amazon Glue DataBrew Schedules API
  phrasing_intents:
  - id: CreateSchedule
    intent: Schedule DataBrew jobs to run
    question: How do I run a DataBrew job on a recurring schedule?
  - id: ListSchedules
    intent: List DataBrew schedules
    question: Which DataBrew jobs are scheduled to run?
  - id: DeleteSchedule
    intent: Delete a DataBrew schedule
    question: How do I stop a scheduled job from running?
  - id: DescribeSchedule
    intent: Get a DataBrew schedule
    question: What jobs and cron expression does a given schedule use?
  - id: UpdateSchedule
    intent: Change a DataBrew schedule
    question: Can I change the cron expression of an existing schedule?
  phrasing_ops: 5
  slug: amazon-glue-databrew-schedules-api
- baseURL: https://databrew.amazonaws.com
  baseurl_source: declared
  description: The Tags API from Amazon Glue DataBrew — 2 operation(s) for tags.
  name: Amazon Glue DataBrew Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a DataBrew resource
    question: Which tags are attached to a DataBrew dataset or job?
  - id: TagResource
    intent: Add tags to a DataBrew resource
    question: How do I add tags to a DataBrew dataset or job?
  - id: UntagResource
    intent: Remove tags from a DataBrew resource
    question: How do I remove tags from a DataBrew dataset or job?
  phrasing_ops: 3
  slug: amazon-glue-databrew-tags-api
- baseURL: https://databrew.amazonaws.com
  baseurl_source: declared
  description: The RecipeVersions API from Amazon Glue DataBrew — 1 operation(s) for recipeversions.
  name: Amazon Glue DataBrew Recipe Versions API
  phrasing_intents:
  - id: DeleteRecipeVersion
    intent: Delete a recipe version
    question: How do I delete an old version of a DataBrew recipe?
  - id: ListRecipeVersions
    intent: List a recipe's versions
    question: What versions exist for a DataBrew recipe?
  phrasing_ops: 2
  slug: amazon-glue-databrew-recipeversions-api
- baseURL: https://databrew.amazonaws.com
  baseurl_source: declared
  description: The Profile Jobs API from Amazon Glue DataBrew — 2 operation(s) for profile jobs.
  name: Amazon Glue DataBrew Profile Jobs API
  phrasing_intents:
  - id: CreateProfileJob
    intent: Create a profile job
    question: How do I profile a dataset to get its data profile?
  - id: UpdateProfileJob
    intent: Update a profile job
    question: How do I change the output location of an existing profile job?
  phrasing_ops: 2
  slug: amazon-glue-databrew-profile-jobs-api
- baseURL: https://databrew.amazonaws.com
  baseurl_source: declared
  description: The Recipe Jobs API from Amazon Glue DataBrew — 2 operation(s) for recipe jobs.
  name: Amazon Glue DataBrew Recipe Jobs API
  phrasing_intents:
  - id: CreateRecipeJob
    intent: Create a recipe job
    question: How do I run a DataBrew recipe on a dataset?
  - id: UpdateRecipeJob
    intent: Update a recipe job
    question: How do I change the role a recipe job runs under?
  phrasing_ops: 2
  slug: amazon-glue-databrew-recipe-jobs-api
artifact_total: 788
collections:
- collection_type: postman
  name: AWS Glue DataBrew Datasets API
  slug: postman-amazon-glue-databrew-datasets-api
- collection_type: postman
  name: AWS Glue DataBrew Datasets Jobs API
  slug: postman-amazon-glue-databrew-jobs-api
- collection_type: postman
  name: AWS Glue DataBrew Datasets ProfileJobs API
  slug: postman-amazon-glue-databrew-profilejobs-api
- collection_type: postman
  name: AWS Glue DataBrew Datasets Projects API
  slug: postman-amazon-glue-databrew-projects-api
- collection_type: postman
  name: AWS Glue DataBrew Datasets RecipeJobs API
  slug: postman-amazon-glue-databrew-recipejobs-api
- collection_type: postman
  name: AWS Glue DataBrew Datasets Recipes API
  slug: postman-amazon-glue-databrew-recipes-api
- collection_type: postman
  name: AWS Glue DataBrew Datasets RecipeVersions#name API
  slug: postman-amazon-glue-databrew-recipeversions-name-api
- collection_type: postman
  name: AWS Glue DataBrew Datasets Rulesets API
  slug: postman-amazon-glue-databrew-rulesets-api
- collection_type: postman
  name: AWS Glue DataBrew Datasets Schedules API
  slug: postman-amazon-glue-databrew-schedules-api
- collection_type: postman
  name: AWS Glue DataBrew Datasets Tags API
  slug: postman-amazon-glue-databrew-tags-api
- collection_type: open
  name: AWS Glue DataBrew Datasets API
  slug: open-amazon-glue-databrew-datasets-api
- collection_type: open
  name: AWS Glue DataBrew Datasets Jobs API
  slug: open-amazon-glue-databrew-jobs-api
- collection_type: open
  name: AWS Glue DataBrew Datasets ProfileJobs API
  slug: open-amazon-glue-databrew-profilejobs-api
- collection_type: open
  name: AWS Glue DataBrew Datasets Projects API
  slug: open-amazon-glue-databrew-projects-api
- collection_type: open
  name: AWS Glue DataBrew Datasets RecipeJobs API
  slug: open-amazon-glue-databrew-recipejobs-api
- collection_type: open
  name: AWS Glue DataBrew Datasets Recipes API
  slug: open-amazon-glue-databrew-recipes-api
- collection_type: open
  name: AWS Glue DataBrew Datasets RecipeVersions#name API
  slug: open-amazon-glue-databrew-recipeversions-name-api
- collection_type: open
  name: AWS Glue DataBrew Datasets Rulesets API
  slug: open-amazon-glue-databrew-rulesets-api
- collection_type: open
  name: AWS Glue DataBrew Datasets Schedules API
  slug: open-amazon-glue-databrew-schedules-api
- collection_type: open
  name: AWS Glue DataBrew Datasets Tags API
  slug: open-amazon-glue-databrew-tags-api
common:
- group: design
  href: https://artifacts.apis.io/amazon-glue-databrew/rules/amazon-glue-databrew-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-glue-databrew-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-glue-databrew/rules/amazon-glue-databrew-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-glue-databrew-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-glue-databrew/rules/amazon-glue-databrew-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-glue-databrew-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-glue-databrew/vocabulary/amazon-glue-databrew-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-glue-databrew-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-glue-databrew/data-model/amazon-glue-databrew-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-glue-databrew-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-glue-databrew/cli/amazon-glue-databrew-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-glue-databrew-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-glue-databrew/errors/amazon-glue-databrew-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-glue-databrew-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-glue-databrew/conformance/amazon-glue-databrew-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-glue-databrew-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-glue-databrew/llms/amazon-glue-databrew-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-glue-databrew-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-glue-databrew/well-known/amazon-glue-databrew-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-glue-databrew-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-glue-databrew/well-known/amazon-glue-databrew-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-glue-databrew-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-glue-databrew/hosts/amazon-glue-databrew-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-glue-databrew-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-glue-databrew/vendors/amazon-glue-databrew-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-glue-databrew-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-glue-databrew/packages/amazon-glue-databrew-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-glue-databrew-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-glue-databrew/packages/amazon-glue-databrew-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-glue-databrew-packages.yml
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
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/glue/pricing/
- group: operate
  href: https://artifacts.apis.io/amazon-glue-databrew/rate-limits/amazon-glue-databrew-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-glue-databrew-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-glue-databrew/finops/amazon-glue-databrew-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-glue-databrew-finops.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-glue-databrew/plans/amazon-glue-databrew-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-glue-databrew-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/amazon-glue-databrew/capabilities/amazon-glue-databrew-capability-edges.yml
  title: Amazon Glue DataBrew Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-glue-databrew-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/glue/features/databrew/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-glue-databrew/overview
- group: agent
  href: https://artifacts.apis.io/amazon-glue-databrew/agentic-access/amazon-glue-databrew-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-glue-databrew-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-glue-databrew/security/amazon-glue-databrew-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-glue-databrew-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-glue-databrew/security/amazon-glue-databrew-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-glue-databrew-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-glue-databrew/security/amazon-glue-databrew-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-glue-databrew-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-glue-databrew/authentication/amazon-glue-databrew-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-glue-databrew-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/glue/features/databrew/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/databrew/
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
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/databrew/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-glue-databrew/rules/amazon-glue-databrew-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-glue-databrew-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-glue-databrew/vocabulary/amazon-glue-databrew-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-glue-databrew-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-glue-databrew/terms/amazon-glue-databrew-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-glue-databrew-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-glue-databrew/compliance/amazon-glue-databrew-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-glue-databrew-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-glue-databrew/eligibility/amazon-glue-databrew-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-glue-databrew-eligibility.yml
created: '2026-03-16'
description: AWS Glue DataBrew is a visual data preparation tool that makes it easy for data analysts and data scientists to clean and normalize data to prepare it for analytics and machine learning. It provides over 250 pre-built transformations to automate data preparation tasks.
examples:
- key_count: 1
  name: Glue Databrew Allowed Statistics Example
  slug: glue-databrew-allowed-statistics-example
- key_count: 1
  name: Glue Databrew Batch Delete Recipe Version Request Example
  slug: glue-databrew-batch-delete-recipe-version-request-example
- key_count: 2
  name: Glue Databrew Batch Delete Recipe Version Response Example
  slug: glue-databrew-batch-delete-recipe-version-response-example
- key_count: 2
  name: Glue Databrew Column Selector Example
  slug: glue-databrew-column-selector-example
- key_count: 2
  name: Glue Databrew Column Statistics Configuration Example
  slug: glue-databrew-column-statistics-configuration-example
- key_count: 3
  name: Glue Databrew Condition Expression Example
  slug: glue-databrew-condition-expression-example
- key_count: 6
  name: Glue Databrew Create Dataset Request Example
  slug: glue-databrew-create-dataset-request-example
- key_count: 1
  name: Glue Databrew Create Dataset Response Example
  slug: glue-databrew-create-dataset-response-example
- key_count: 8
  name: Glue Databrew Create Profile Job Request Example
  slug: glue-databrew-create-profile-job-request-example
- key_count: 1
  name: Glue Databrew Create Profile Job Response Example
  slug: glue-databrew-create-profile-job-response-example
- key_count: 6
  name: Glue Databrew Create Project Request Example
  slug: glue-databrew-create-project-request-example
- key_count: 1
  name: Glue Databrew Create Project Response Example
  slug: glue-databrew-create-project-response-example
- key_count: 8
  name: Glue Databrew Create Recipe Job Request Example
  slug: glue-databrew-create-recipe-job-request-example
- key_count: 1
  name: Glue Databrew Create Recipe Job Response Example
  slug: glue-databrew-create-recipe-job-response-example
- key_count: 4
  name: Glue Databrew Create Recipe Request Example
  slug: glue-databrew-create-recipe-request-example
- key_count: 1
  name: Glue Databrew Create Recipe Response Example
  slug: glue-databrew-create-recipe-response-example
- key_count: 5
  name: Glue Databrew Create Ruleset Request Example
  slug: glue-databrew-create-ruleset-request-example
- key_count: 1
  name: Glue Databrew Create Ruleset Response Example
  slug: glue-databrew-create-ruleset-response-example
- key_count: 4
  name: Glue Databrew Create Schedule Request Example
  slug: glue-databrew-create-schedule-request-example
- key_count: 1
  name: Glue Databrew Create Schedule Response Example
  slug: glue-databrew-create-schedule-response-example
- key_count: 2
  name: Glue Databrew Csv Options Example
  slug: glue-databrew-csv-options-example
- key_count: 1
  name: Glue Databrew Csv Output Options Example
  slug: glue-databrew-csv-output-options-example
- key_count: 4
  name: Glue Databrew Data Catalog Input Definition Example
  slug: glue-databrew-data-catalog-input-definition-example
- key_count: 6
  name: Glue Databrew Data Catalog Output Example
  slug: glue-databrew-data-catalog-output-example
- key_count: 4
  name: Glue Databrew Database Input Definition Example
  slug: glue-databrew-database-input-definition-example
- key_count: 3
  name: Glue Databrew Database Output Example
  slug: glue-databrew-database-output-example
- key_count: 2
  name: Glue Databrew Database Table Output Options Example
  slug: glue-databrew-database-table-output-options-example
- key_count: 8
  name: Glue Databrew Dataset Example
  slug: glue-databrew-dataset-example
- key_count: 5
  name: Glue Databrew Dataset Parameter Example
  slug: glue-databrew-dataset-parameter-example
- key_count: 3
  name: Glue Databrew Datetime Options Example
  slug: glue-databrew-datetime-options-example
- key_count: 0
  name: Glue Databrew Delete Dataset Request Example
  slug: glue-databrew-delete-dataset-request-example
- key_count: 1
  name: Glue Databrew Delete Dataset Response Example
  slug: glue-databrew-delete-dataset-response-example
- key_count: 0
  name: Glue Databrew Delete Job Request Example
  slug: glue-databrew-delete-job-request-example
- key_count: 1
  name: Glue Databrew Delete Job Response Example
  slug: glue-databrew-delete-job-response-example
- key_count: 0
  name: Glue Databrew Delete Project Request Example
  slug: glue-databrew-delete-project-request-example
- key_count: 1
  name: Glue Databrew Delete Project Response Example
  slug: glue-databrew-delete-project-response-example
- key_count: 0
  name: Glue Databrew Delete Recipe Version Request Example
  slug: glue-databrew-delete-recipe-version-request-example
- key_count: 2
  name: Glue Databrew Delete Recipe Version Response Example
  slug: glue-databrew-delete-recipe-version-response-example
- key_count: 0
  name: Glue Databrew Delete Ruleset Request Example
  slug: glue-databrew-delete-ruleset-request-example
- key_count: 1
  name: Glue Databrew Delete Ruleset Response Example
  slug: glue-databrew-delete-ruleset-response-example
- key_count: 0
  name: Glue Databrew Delete Schedule Request Example
  slug: glue-databrew-delete-schedule-request-example
- key_count: 1
  name: Glue Databrew Delete Schedule Response Example
  slug: glue-databrew-delete-schedule-response-example
- key_count: 0
  name: Glue Databrew Describe Dataset Request Example
  slug: glue-databrew-describe-dataset-request-example
- key_count: 8
  name: Glue Databrew Describe Dataset Response Example
  slug: glue-databrew-describe-dataset-response-example
- key_count: 0
  name: Glue Databrew Describe Job Request Example
  slug: glue-databrew-describe-job-request-example
- key_count: 8
  name: Glue Databrew Describe Job Response Example
  slug: glue-databrew-describe-job-response-example
- key_count: 0
  name: Glue Databrew Describe Job Run Request Example
  slug: glue-databrew-describe-job-run-request-example
- key_count: 8
  name: Glue Databrew Describe Job Run Response Example
  slug: glue-databrew-describe-job-run-response-example
- key_count: 0
  name: Glue Databrew Describe Project Request Example
  slug: glue-databrew-describe-project-request-example
- key_count: 8
  name: Glue Databrew Describe Project Response Example
  slug: glue-databrew-describe-project-response-example
- key_count: 0
  name: Glue Databrew Describe Recipe Request Example
  slug: glue-databrew-describe-recipe-request-example
- key_count: 8
  name: Glue Databrew Describe Recipe Response Example
  slug: glue-databrew-describe-recipe-response-example
- key_count: 0
  name: Glue Databrew Describe Ruleset Request Example
  slug: glue-databrew-describe-ruleset-request-example
- key_count: 8
  name: Glue Databrew Describe Ruleset Response Example
  slug: glue-databrew-describe-ruleset-response-example
- key_count: 0
  name: Glue Databrew Describe Schedule Request Example
  slug: glue-databrew-describe-schedule-request-example
- key_count: 8
  name: Glue Databrew Describe Schedule Response Example
  slug: glue-databrew-describe-schedule-response-example
- key_count: 2
  name: Glue Databrew Entity Detector Configuration Example
  slug: glue-databrew-entity-detector-configuration-example
- key_count: 3
  name: Glue Databrew Excel Options Example
  slug: glue-databrew-excel-options-example
- key_count: 3
  name: Glue Databrew Files Limit Example
  slug: glue-databrew-files-limit-example
- key_count: 2
  name: Glue Databrew Filter Expression Example
  slug: glue-databrew-filter-expression-example
- key_count: 3
  name: Glue Databrew Format Options Example
  slug: glue-databrew-format-options-example
- key_count: 4
  name: Glue Databrew Input Example
  slug: glue-databrew-input-example
- key_count: 8
  name: Glue Databrew Job Example
  slug: glue-databrew-job-example
- key_count: 8
  name: Glue Databrew Job Run Example
  slug: glue-databrew-job-run-example
- key_count: 2
  name: Glue Databrew Job Sample Example
  slug: glue-databrew-job-sample-example
- key_count: 1
  name: Glue Databrew Json Options Example
  slug: glue-databrew-json-options-example
- key_count: 0
  name: Glue Databrew List Datasets Request Example
  slug: glue-databrew-list-datasets-request-example
- key_count: 2
  name: Glue Databrew List Datasets Response Example
  slug: glue-databrew-list-datasets-response-example
- key_count: 0
  name: Glue Databrew List Job Runs Request Example
  slug: glue-databrew-list-job-runs-request-example
- key_count: 2
  name: Glue Databrew List Job Runs Response Example
  slug: glue-databrew-list-job-runs-response-example
- key_count: 0
  name: Glue Databrew List Jobs Request Example
  slug: glue-databrew-list-jobs-request-example
- key_count: 2
  name: Glue Databrew List Jobs Response Example
  slug: glue-databrew-list-jobs-response-example
- key_count: 0
  name: Glue Databrew List Projects Request Example
  slug: glue-databrew-list-projects-request-example
- key_count: 2
  name: Glue Databrew List Projects Response Example
  slug: glue-databrew-list-projects-response-example
- key_count: 0
  name: Glue Databrew List Recipe Versions Request Example
  slug: glue-databrew-list-recipe-versions-request-example
- key_count: 2
  name: Glue Databrew List Recipe Versions Response Example
  slug: glue-databrew-list-recipe-versions-response-example
- key_count: 0
  name: Glue Databrew List Recipes Request Example
  slug: glue-databrew-list-recipes-request-example
- key_count: 2
  name: Glue Databrew List Recipes Response Example
  slug: glue-databrew-list-recipes-response-example
- key_count: 0
  name: Glue Databrew List Rulesets Request Example
  slug: glue-databrew-list-rulesets-request-example
- key_count: 2
  name: Glue Databrew List Rulesets Response Example
  slug: glue-databrew-list-rulesets-response-example
- key_count: 0
  name: Glue Databrew List Schedules Request Example
  slug: glue-databrew-list-schedules-request-example
- key_count: 2
  name: Glue Databrew List Schedules Response Example
  slug: glue-databrew-list-schedules-response-example
- key_count: 0
  name: Glue Databrew List Tags For Resource Request Example
  slug: glue-databrew-list-tags-for-resource-request-example
- key_count: 1
  name: Glue Databrew List Tags For Resource Response Example
  slug: glue-databrew-list-tags-for-resource-response-example
- key_count: 1
  name: Glue Databrew Metadata Example
  slug: glue-databrew-metadata-example
- key_count: 7
  name: Glue Databrew Output Example
  slug: glue-databrew-output-example
- key_count: 1
  name: Glue Databrew Output Format Options Example
  slug: glue-databrew-output-format-options-example
- key_count: 0
  name: Glue Databrew Parameter Map Example
  slug: glue-databrew-parameter-map-example
- key_count: 3
  name: Glue Databrew Path Options Example
  slug: glue-databrew-path-options-example
- key_count: 0
  name: Glue Databrew Path Parameters Map Example
  slug: glue-databrew-path-parameters-map-example
- key_count: 4
  name: Glue Databrew Profile Configuration Example
  slug: glue-databrew-profile-configuration-example
- key_count: 8
  name: Glue Databrew Project Example
  slug: glue-databrew-project-example
- key_count: 1
  name: Glue Databrew Publish Recipe Request Example
  slug: glue-databrew-publish-recipe-request-example
- key_count: 1
  name: Glue Databrew Publish Recipe Response Example
  slug: glue-databrew-publish-recipe-response-example
- key_count: 2
  name: Glue Databrew Recipe Action Example
  slug: glue-databrew-recipe-action-example
- key_count: 8
  name: Glue Databrew Recipe Example
  slug: glue-databrew-recipe-example
- key_count: 2
  name: Glue Databrew Recipe Reference Example
  slug: glue-databrew-recipe-reference-example
- key_count: 2
  name: Glue Databrew Recipe Step Example
  slug: glue-databrew-recipe-step-example
- key_count: 3
  name: Glue Databrew Recipe Version Error Detail Example
  slug: glue-databrew-recipe-version-error-detail-example
- key_count: 6
  name: Glue Databrew Rule Example
  slug: glue-databrew-rule-example
- key_count: 8
  name: Glue Databrew Ruleset Item Example
  slug: glue-databrew-ruleset-item-example
- key_count: 3
  name: Glue Databrew S3 Location Example
  slug: glue-databrew-s3-location-example
- key_count: 1
  name: Glue Databrew S3 Table Output Options Example
  slug: glue-databrew-s3-table-output-options-example
- key_count: 2
  name: Glue Databrew Sample Example
  slug: glue-databrew-sample-example
- key_count: 8
  name: Glue Databrew Schedule Example
  slug: glue-databrew-schedule-example
- key_count: 5
  name: Glue Databrew Send Project Session Action Request Example
  slug: glue-databrew-send-project-session-action-request-example
- key_count: 3
  name: Glue Databrew Send Project Session Action Response Example
  slug: glue-databrew-send-project-session-action-response-example
- key_count: 0
  name: Glue Databrew Start Job Run Request Example
  slug: glue-databrew-start-job-run-request-example
- key_count: 1
  name: Glue Databrew Start Job Run Response Example
  slug: glue-databrew-start-job-run-response-example
- key_count: 1
  name: Glue Databrew Start Project Session Request Example
  slug: glue-databrew-start-project-session-request-example
- key_count: 2
  name: Glue Databrew Start Project Session Response Example
  slug: glue-databrew-start-project-session-response-example
- key_count: 2
  name: Glue Databrew Statistic Override Example
  slug: glue-databrew-statistic-override-example
- key_count: 2
  name: Glue Databrew Statistics Configuration Example
  slug: glue-databrew-statistics-configuration-example
- key_count: 0
  name: Glue Databrew Stop Job Run Request Example
  slug: glue-databrew-stop-job-run-request-example
- key_count: 1
  name: Glue Databrew Stop Job Run Response Example
  slug: glue-databrew-stop-job-run-response-example
- key_count: 0
  name: Glue Databrew Tag Map Example
  slug: glue-databrew-tag-map-example
- key_count: 1
  name: Glue Databrew Tag Resource Request Example
  slug: glue-databrew-tag-resource-request-example
- key_count: 0
  name: Glue Databrew Tag Resource Response Example
  slug: glue-databrew-tag-resource-response-example
- key_count: 3
  name: Glue Databrew Threshold Example
  slug: glue-databrew-threshold-example
- key_count: 0
  name: Glue Databrew Untag Resource Request Example
  slug: glue-databrew-untag-resource-request-example
- key_count: 0
  name: Glue Databrew Untag Resource Response Example
  slug: glue-databrew-untag-resource-response-example
- key_count: 4
  name: Glue Databrew Update Dataset Request Example
  slug: glue-databrew-update-dataset-request-example
- key_count: 1
  name: Glue Databrew Update Dataset Response Example
  slug: glue-databrew-update-dataset-response-example
- key_count: 8
  name: Glue Databrew Update Profile Job Request Example
  slug: glue-databrew-update-profile-job-request-example
- key_count: 1
  name: Glue Databrew Update Profile Job Response Example
  slug: glue-databrew-update-profile-job-response-example
- key_count: 2
  name: Glue Databrew Update Project Request Example
  slug: glue-databrew-update-project-request-example
- key_count: 2
  name: Glue Databrew Update Project Response Example
  slug: glue-databrew-update-project-response-example
- key_count: 8
  name: Glue Databrew Update Recipe Job Request Example
  slug: glue-databrew-update-recipe-job-request-example
- key_count: 1
  name: Glue Databrew Update Recipe Job Response Example
  slug: glue-databrew-update-recipe-job-response-example
- key_count: 2
  name: Glue Databrew Update Recipe Request Example
  slug: glue-databrew-update-recipe-request-example
- key_count: 1
  name: Glue Databrew Update Recipe Response Example
  slug: glue-databrew-update-recipe-response-example
- key_count: 2
  name: Glue Databrew Update Ruleset Request Example
  slug: glue-databrew-update-ruleset-request-example
- key_count: 1
  name: Glue Databrew Update Ruleset Response Example
  slug: glue-databrew-update-ruleset-response-example
- key_count: 2
  name: Glue Databrew Update Schedule Request Example
  slug: glue-databrew-update-schedule-request-example
- key_count: 1
  name: Glue Databrew Update Schedule Response Example
  slug: glue-databrew-update-schedule-response-example
- key_count: 2
  name: Glue Databrew Validation Configuration Example
  slug: glue-databrew-validation-configuration-example
- key_count: 0
  name: Glue Databrew Values Map Example
  slug: glue-databrew-values-map-example
- key_count: 6
  name: Glue Databrew View Frame Example
  slug: glue-databrew-view-frame-example
features:
- description: Apply over 250 ready-to-use transformations without writing code, including filtering, normalizing, aggregating, and reformatting data.
  name: 250+ Pre-Built Transformations
- description: Interactive visual interface to explore and transform data without writing code.
  name: Visual Data Preparation Interface
- description: Save transformation steps as reusable recipes that can be versioned and shared across teams.
  name: Recipe-Based Transformations
- description: Automatically profile datasets to understand data quality, distribution, and statistics.
  name: Data Profiling
- description: Define and enforce data quality rules with rulesets to validate data before processing.
  name: Data Quality Rules
- description: Create shared projects for team-based data preparation with centralized management.
  name: Collaborative Projects
finops:
- has_sources: true
  method: derived
  name: Amazon Glue DataBrew Finops
  primary_unit: dpu-hour
  service_category: ''
  slug: amazon-glue-databrew-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-glue-databrew.png
integrations:
- description: Read input datasets from and write transformed output to S3 buckets.
  name: Amazon S3
- description: Connect to Glue Data Catalog tables as data sources.
  name: AWS Glue Data Catalog
- description: Connect to Redshift databases as data sources for preparation.
  name: Amazon Redshift
- description: Use RDS databases as input sources for DataBrew transformation.
  name: Amazon RDS
- description: Integrate with Lake Formation for secure data lake access.
  name: AWS Lake Formation
json_schemas:
- name: BatchDeleteRecipeVersionResponse
  property_count: 2
  slug: amazon-glue-databrew-batch-delete-recipe-version-response
- name: ColumnStatisticsConfigurationList
  property_count: 0
  slug: amazon-glue-databrew-column-statistics-configuration-list
- name: CreateProfileJobResponse
  property_count: 1
  slug: amazon-glue-databrew-create-profile-job-response
- name: CreateRecipeJobResponse
  property_count: 1
  slug: amazon-glue-databrew-create-recipe-job-response
- name: CreateRulesetResponse
  property_count: 1
  slug: amazon-glue-databrew-create-ruleset-response
- name: CreateScheduleResponse
  property_count: 1
  slug: amazon-glue-databrew-create-schedule-response
- name: DataCatalogOutput
  property_count: 6
  slug: amazon-glue-databrew-data-catalog-output
- name: DatabaseOutput
  property_count: 3
  slug: amazon-glue-databrew-database-output
- name: DeleteRecipeVersionResponse
  property_count: 2
  slug: amazon-glue-databrew-delete-recipe-version-response
- name: DeleteRulesetResponse
  property_count: 1
  slug: amazon-glue-databrew-delete-ruleset-response
- name: DeleteScheduleResponse
  property_count: 1
  slug: amazon-glue-databrew-delete-schedule-response
- name: DescribeJobResponse
  property_count: 24
  slug: amazon-glue-databrew-describe-job-response
- name: DescribeJobRunResponse
  property_count: 19
  slug: amazon-glue-databrew-describe-job-run-response
- name: DescribeProjectResponse
  property_count: 14
  slug: amazon-glue-databrew-describe-project-response
- name: DescribeRecipeResponse
  property_count: 13
  slug: amazon-glue-databrew-describe-recipe-response
- name: DescribeRulesetResponse
  property_count: 10
  slug: amazon-glue-databrew-describe-ruleset-response
- name: DescribeScheduleResponse
  property_count: 9
  slug: amazon-glue-databrew-describe-schedule-response
- name: EntityDetectorConfiguration
  property_count: 2
  slug: amazon-glue-databrew-entity-detector-configuration
- name: JobName
  property_count: 0
  slug: amazon-glue-databrew-job-name
- name: ListJobRunsResponse
  property_count: 2
  slug: amazon-glue-databrew-list-job-runs-response
- name: ListJobsResponse
  property_count: 2
  slug: amazon-glue-databrew-list-jobs-response
- name: ListProjectsResponse
  property_count: 2
  slug: amazon-glue-databrew-list-projects-response
- name: ListRecipeVersionsResponse
  property_count: 2
  slug: amazon-glue-databrew-list-recipe-versions-response
- name: ListRecipesResponse
  property_count: 2
  slug: amazon-glue-databrew-list-recipes-response
- name: ListRulesetsResponse
  property_count: 2
  slug: amazon-glue-databrew-list-rulesets-response
- name: ListSchedulesResponse
  property_count: 2
  slug: amazon-glue-databrew-list-schedules-response
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-glue-databrew-list-tags-for-resource-response
- name: Output
  property_count: 7
  slug: amazon-glue-databrew-output
- name: PublishRecipeResponse
  property_count: 1
  slug: amazon-glue-databrew-publish-recipe-response
- name: RecipeAction
  property_count: 2
  slug: amazon-glue-databrew-recipe-action
- name: RecipeName
  property_count: 0
  slug: amazon-glue-databrew-recipe-name
- name: RecipeStep
  property_count: 2
  slug: amazon-glue-databrew-recipe-step
- name: Rule
  property_count: 6
  slug: amazon-glue-databrew-rule
- name: SendProjectSessionActionResponse
  property_count: 3
  slug: amazon-glue-databrew-send-project-session-action-response
- name: StartJobRunResponse
  property_count: 1
  slug: amazon-glue-databrew-start-job-run-response
- name: StartProjectSessionResponse
  property_count: 2
  slug: amazon-glue-databrew-start-project-session-response
- name: StatisticsConfiguration
  property_count: 2
  slug: amazon-glue-databrew-statistics-configuration
- name: StopJobRunResponse
  property_count: 1
  slug: amazon-glue-databrew-stop-job-run-response
- name: TagResourceResponse
  property_count: 0
  slug: amazon-glue-databrew-tag-resource-response
- name: TagValue
  property_count: 0
  slug: amazon-glue-databrew-tag-value
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-glue-databrew-untag-resource-response
- name: UpdateProfileJobResponse
  property_count: 1
  slug: amazon-glue-databrew-update-profile-job-response
- name: UpdateProjectResponse
  property_count: 2
  slug: amazon-glue-databrew-update-project-response
- name: UpdateRecipeJobResponse
  property_count: 1
  slug: amazon-glue-databrew-update-recipe-job-response
- name: UpdateRulesetResponse
  property_count: 1
  slug: amazon-glue-databrew-update-ruleset-response
- name: UpdateScheduleResponse
  property_count: 1
  slug: amazon-glue-databrew-update-schedule-response
- name: ValidationConfiguration
  property_count: 2
  slug: amazon-glue-databrew-validation-configuration
- name: AccessDeniedException
  property_count: 0
  slug: glue-databrew-access-denied-exception
- name: AccountId
  property_count: 0
  slug: glue-databrew-account-id
- name: ActionId
  property_count: 0
  slug: glue-databrew-action-id
- name: AllowedStatisticList
  property_count: 0
  slug: glue-databrew-allowed-statistic-list
- name: AllowedStatistics
  property_count: 1
  slug: glue-databrew-allowed-statistics
- name: AnalyticsMode
  property_count: 0
  slug: glue-databrew-analytics-mode
- name: Arn
  property_count: 0
  slug: glue-databrew-arn
- name: AssumeControl
  property_count: 0
  slug: glue-databrew-assume-control
- name: Attempt
  property_count: 0
  slug: glue-databrew-attempt
- name: BatchDeleteRecipeVersionRequest
  property_count: 1
  slug: glue-databrew-batch-delete-recipe-version-request
- name: BatchDeleteRecipeVersionResponse
  property_count: 2
  slug: glue-databrew-batch-delete-recipe-version-response
- name: BucketOwner
  property_count: 0
  slug: glue-databrew-bucket-owner
- name: Bucket
  property_count: 0
  slug: glue-databrew-bucket
- name: CatalogId
  property_count: 0
  slug: glue-databrew-catalog-id
- name: ClientSessionId
  property_count: 0
  slug: glue-databrew-client-session-id
- name: ColumnNameList
  property_count: 0
  slug: glue-databrew-column-name-list
- name: ColumnName
  property_count: 0
  slug: glue-databrew-column-name
- name: ColumnRange
  property_count: 0
  slug: glue-databrew-column-range
- name: ColumnSelectorList
  property_count: 0
  slug: glue-databrew-column-selector-list
- name: ColumnSelector
  property_count: 2
  slug: glue-databrew-column-selector
- name: ColumnStatisticsConfigurationList
  property_count: 0
  slug: glue-databrew-column-statistics-configuration-list
- name: ColumnStatisticsConfiguration
  property_count: 2
  slug: glue-databrew-column-statistics-configuration
- name: CompressionFormat
  property_count: 0
  slug: glue-databrew-compression-format
- name: ConditionExpressionList
  property_count: 0
  slug: glue-databrew-condition-expression-list
- name: ConditionExpression
  property_count: 3
  slug: glue-databrew-condition-expression
- name: Condition
  property_count: 0
  slug: glue-databrew-condition
- name: ConditionValue
  property_count: 0
  slug: glue-databrew-condition-value
- name: ConflictException
  property_count: 0
  slug: glue-databrew-conflict-exception
- name: CreateColumn
  property_count: 0
  slug: glue-databrew-create-column
- name: CreateDatasetRequest
  property_count: 6
  slug: glue-databrew-create-dataset-request
- name: CreateDatasetResponse
  property_count: 1
  slug: glue-databrew-create-dataset-response
- name: CreateProfileJobRequest
  property_count: 14
  slug: glue-databrew-create-profile-job-request
- name: CreateProfileJobResponse
  property_count: 1
  slug: glue-databrew-create-profile-job-response
- name: CreateProjectRequest
  property_count: 6
  slug: glue-databrew-create-project-request
- name: CreateProjectResponse
  property_count: 1
  slug: glue-databrew-create-project-response
- name: CreateRecipeJobRequest
  property_count: 15
  slug: glue-databrew-create-recipe-job-request
- name: CreateRecipeJobResponse
  property_count: 1
  slug: glue-databrew-create-recipe-job-response
- name: CreateRecipeRequest
  property_count: 4
  slug: glue-databrew-create-recipe-request
- name: CreateRecipeResponse
  property_count: 1
  slug: glue-databrew-create-recipe-response
- name: CreateRulesetRequest
  property_count: 5
  slug: glue-databrew-create-ruleset-request
- name: CreateRulesetResponse
  property_count: 1
  slug: glue-databrew-create-ruleset-response
- name: CreateScheduleRequest
  property_count: 4
  slug: glue-databrew-create-schedule-request
- name: CreateScheduleResponse
  property_count: 1
  slug: glue-databrew-create-schedule-response
- name: CreatedBy
  property_count: 0
  slug: glue-databrew-created-by
- name: CronExpression
  property_count: 0
  slug: glue-databrew-cron-expression
- name: CsvOptions
  property_count: 2
  slug: glue-databrew-csv-options
- name: CsvOutputOptions
  property_count: 1
  slug: glue-databrew-csv-output-options
- name: DataCatalogInputDefinition
  property_count: 4
  slug: glue-databrew-data-catalog-input-definition
- name: DataCatalogOutputList
  property_count: 0
  slug: glue-databrew-data-catalog-output-list
- name: DataCatalogOutput
  property_count: 6
  slug: glue-databrew-data-catalog-output
- name: DatabaseInputDefinition
  property_count: 4
  slug: glue-databrew-database-input-definition
- name: DatabaseName
  property_count: 0
  slug: glue-databrew-database-name
- name: DatabaseOutputList
  property_count: 0
  slug: glue-databrew-database-output-list
- name: DatabaseOutputMode
  property_count: 0
  slug: glue-databrew-database-output-mode
- name: DatabaseOutput
  property_count: 3
  slug: glue-databrew-database-output
- name: DatabaseTableName
  property_count: 0
  slug: glue-databrew-database-table-name
- name: DatabaseTableOutputOptions
  property_count: 2
  slug: glue-databrew-database-table-output-options
- name: DatasetList
  property_count: 0
  slug: glue-databrew-dataset-list
- name: DatasetName
  property_count: 0
  slug: glue-databrew-dataset-name
- name: DatasetParameter
  property_count: 5
  slug: glue-databrew-dataset-parameter
- name: Dataset
  property_count: 13
  slug: glue-databrew-dataset
- name: Date
  property_count: 0
  slug: glue-databrew-date
- name: DatetimeFormat
  property_count: 0
  slug: glue-databrew-datetime-format
- name: DatetimeOptions
  property_count: 3
  slug: glue-databrew-datetime-options
- name: DeleteDatasetRequest
  property_count: 0
  slug: glue-databrew-delete-dataset-request
- name: DeleteDatasetResponse
  property_count: 1
  slug: glue-databrew-delete-dataset-response
- name: DeleteJobRequest
  property_count: 0
  slug: glue-databrew-delete-job-request
- name: DeleteJobResponse
  property_count: 1
  slug: glue-databrew-delete-job-response
- name: DeleteProjectRequest
  property_count: 0
  slug: glue-databrew-delete-project-request
- name: DeleteProjectResponse
  property_count: 1
  slug: glue-databrew-delete-project-response
- name: DeleteRecipeVersionRequest
  property_count: 0
  slug: glue-databrew-delete-recipe-version-request
- name: DeleteRecipeVersionResponse
  property_count: 2
  slug: glue-databrew-delete-recipe-version-response
- name: DeleteRulesetRequest
  property_count: 0
  slug: glue-databrew-delete-ruleset-request
- name: DeleteRulesetResponse
  property_count: 1
  slug: glue-databrew-delete-ruleset-response
- name: DeleteScheduleRequest
  property_count: 0
  slug: glue-databrew-delete-schedule-request
- name: DeleteScheduleResponse
  property_count: 1
  slug: glue-databrew-delete-schedule-response
- name: Delimiter
  property_count: 0
  slug: glue-databrew-delimiter
- name: DescribeDatasetRequest
  property_count: 0
  slug: glue-databrew-describe-dataset-request
- name: DescribeDatasetResponse
  property_count: 12
  slug: glue-databrew-describe-dataset-response
- name: DescribeJobRequest
  property_count: 0
  slug: glue-databrew-describe-job-request
- name: DescribeJobResponse
  property_count: 24
  slug: glue-databrew-describe-job-response
- name: DescribeJobRunRequest
  property_count: 0
  slug: glue-databrew-describe-job-run-request
- name: DescribeJobRunResponse
  property_count: 19
  slug: glue-databrew-describe-job-run-response
- name: DescribeProjectRequest
  property_count: 0
  slug: glue-databrew-describe-project-request
- name: DescribeProjectResponse
  property_count: 14
  slug: glue-databrew-describe-project-response
- name: DescribeRecipeRequest
  property_count: 0
  slug: glue-databrew-describe-recipe-request
- name: DescribeRecipeResponse
  property_count: 13
  slug: glue-databrew-describe-recipe-response
- name: DescribeRulesetRequest
  property_count: 0
  slug: glue-databrew-describe-ruleset-request
- name: DescribeRulesetResponse
  property_count: 10
  slug: glue-databrew-describe-ruleset-response
- name: DescribeScheduleRequest
  property_count: 0
  slug: glue-databrew-describe-schedule-request
- name: DescribeScheduleResponse
  property_count: 9
  slug: glue-databrew-describe-schedule-response
- name: Disabled
  property_count: 0
  slug: glue-databrew-disabled
- name: EncryptionKeyArn
  property_count: 0
  slug: glue-databrew-encryption-key-arn
- name: EncryptionMode
  property_count: 0
  slug: glue-databrew-encryption-mode
- name: EntityDetectorConfiguration
  property_count: 2
  slug: glue-databrew-entity-detector-configuration
- name: EntityTypeList
  property_count: 0
  slug: glue-databrew-entity-type-list
- name: EntityType
  property_count: 0
  slug: glue-databrew-entity-type
- name: ErrorCode
  property_count: 0
  slug: glue-databrew-error-code
- name: ExcelOptions
  property_count: 3
  slug: glue-databrew-excel-options
- name: ExecutionTime
  property_count: 0
  slug: glue-databrew-execution-time
- name: Expression
  property_count: 0
  slug: glue-databrew-expression
- name: FilesLimit
  property_count: 3
  slug: glue-databrew-files-limit
- name: FilterExpression
  property_count: 2
  slug: glue-databrew-filter-expression
- name: FormatOptions
  property_count: 3
  slug: glue-databrew-format-options
- name: GlueConnectionName
  property_count: 0
  slug: glue-databrew-glue-connection-name
- name: HeaderRow
  property_count: 0
  slug: glue-databrew-header-row
- name: HiddenColumnList
  property_count: 0
  slug: glue-databrew-hidden-column-list
- name: InputFormat
  property_count: 0
  slug: glue-databrew-input-format
- name: Input
  property_count: 4
  slug: glue-databrew-input
- name: InternalServerException
  property_count: 0
  slug: glue-databrew-internal-server-exception
- name: JobList
  property_count: 0
  slug: glue-databrew-job-list
- name: JobNameList
  property_count: 0
  slug: glue-databrew-job-name-list
- name: JobName
  property_count: 0
  slug: glue-databrew-job-name
- name: JobRunErrorMessage
  property_count: 0
  slug: glue-databrew-job-run-error-message
- name: JobRunId
  property_count: 0
  slug: glue-databrew-job-run-id
- name: JobRunList
  property_count: 0
  slug: glue-databrew-job-run-list
- name: JobRun
  property_count: 18
  slug: glue-databrew-job-run
- name: JobRunState
  property_count: 0
  slug: glue-databrew-job-run-state
- name: JobSample
  property_count: 2
  slug: glue-databrew-job-sample
- name: Job
  property_count: 24
  slug: glue-databrew-job
- name: JobSize
  property_count: 0
  slug: glue-databrew-job-size
- name: JobType
  property_count: 0
  slug: glue-databrew-job-type
- name: JsonOptions
  property_count: 1
  slug: glue-databrew-json-options
- name: Key
  property_count: 0
  slug: glue-databrew-key
- name: LastModifiedBy
  property_count: 0
  slug: glue-databrew-last-modified-by
- name: ListDatasetsRequest
  property_count: 0
  slug: glue-databrew-list-datasets-request
- name: ListDatasetsResponse
  property_count: 2
  slug: glue-databrew-list-datasets-response
- name: ListJobRunsRequest
  property_count: 0
  slug: glue-databrew-list-job-runs-request
- name: ListJobRunsResponse
  property_count: 2
  slug: glue-databrew-list-job-runs-response
- name: ListJobsRequest
  property_count: 0
  slug: glue-databrew-list-jobs-request
- name: ListJobsResponse
  property_count: 2
  slug: glue-databrew-list-jobs-response
- name: ListProjectsRequest
  property_count: 0
  slug: glue-databrew-list-projects-request
- name: ListProjectsResponse
  property_count: 2
  slug: glue-databrew-list-projects-response
- name: ListRecipeVersionsRequest
  property_count: 0
  slug: glue-databrew-list-recipe-versions-request
- name: ListRecipeVersionsResponse
  property_count: 2
  slug: glue-databrew-list-recipe-versions-response
- name: ListRecipesRequest
  property_count: 0
  slug: glue-databrew-list-recipes-request
- name: ListRecipesResponse
  property_count: 2
  slug: glue-databrew-list-recipes-response
- name: ListRulesetsRequest
  property_count: 0
  slug: glue-databrew-list-rulesets-request
- name: ListRulesetsResponse
  property_count: 2
  slug: glue-databrew-list-rulesets-response
- name: ListSchedulesRequest
  property_count: 0
  slug: glue-databrew-list-schedules-request
- name: ListSchedulesResponse
  property_count: 2
  slug: glue-databrew-list-schedules-response
- name: ListTagsForResourceRequest
  property_count: 0
  slug: glue-databrew-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: glue-databrew-list-tags-for-resource-response
- name: LocaleCode
  property_count: 0
  slug: glue-databrew-locale-code
- name: LogGroupName
  property_count: 0
  slug: glue-databrew-log-group-name
- name: LogSubscription
  property_count: 0
  slug: glue-databrew-log-subscription
- name: MaxCapacity
  property_count: 0
  slug: glue-databrew-max-capacity
- name: MaxFiles
  property_count: 0
  slug: glue-databrew-max-files
- name: MaxOutputFiles
  property_count: 0
  slug: glue-databrew-max-output-files
- name: MaxResults100
  property_count: 0
  slug: glue-databrew-max-results100
- name: MaxRetries
  property_count: 0
  slug: glue-databrew-max-retries
- name: Metadata
  property_count: 1
  slug: glue-databrew-metadata
- name: MultiLine
  property_count: 0
  slug: glue-databrew-multi-line
- name: NextToken
  property_count: 0
  slug: glue-databrew-next-token
- name: OpenedBy
  property_count: 0
  slug: glue-databrew-opened-by
- name: Operation
  property_count: 0
  slug: glue-databrew-operation
- name: Order
  property_count: 0
  slug: glue-databrew-order
- name: OrderedBy
  property_count: 0
  slug: glue-databrew-ordered-by
- name: OutputFormatOptions
  property_count: 1
  slug: glue-databrew-output-format-options
- name: OutputFormat
  property_count: 0
  slug: glue-databrew-output-format
- name: OutputList
  property_count: 0
  slug: glue-databrew-output-list
- name: Output
  property_count: 7
  slug: glue-databrew-output
- name: OverwriteOutput
  property_count: 0
  slug: glue-databrew-overwrite-output
- name: ParameterMap
  property_count: 0
  slug: glue-databrew-parameter-map
- name: ParameterName
  property_count: 0
  slug: glue-databrew-parameter-name
- name: ParameterType
  property_count: 0
  slug: glue-databrew-parameter-type
- name: ParameterValue
  property_count: 0
  slug: glue-databrew-parameter-value
- name: PathOptions
  property_count: 3
  slug: glue-databrew-path-options
- name: PathParameterName
  property_count: 0
  slug: glue-databrew-path-parameter-name
- name: PathParametersMap
  property_count: 0
  slug: glue-databrew-path-parameters-map
- name: Preview
  property_count: 0
  slug: glue-databrew-preview
- name: ProfileConfiguration
  property_count: 4
  slug: glue-databrew-profile-configuration
- name: ProjectList
  property_count: 0
  slug: glue-databrew-project-list
- name: ProjectName
  property_count: 0
  slug: glue-databrew-project-name
- name: Project
  property_count: 14
  slug: glue-databrew-project
- name: PublishRecipeRequest
  property_count: 1
  slug: glue-databrew-publish-recipe-request
- name: PublishRecipeResponse
  property_count: 1
  slug: glue-databrew-publish-recipe-response
- name: PublishedBy
  property_count: 0
  slug: glue-databrew-published-by
- name: QueryString
  property_count: 0
  slug: glue-databrew-query-string
- name: RecipeAction
  property_count: 2
  slug: glue-databrew-recipe-action
- name: RecipeDescription
  property_count: 0
  slug: glue-databrew-recipe-description
- name: RecipeErrorList
  property_count: 0
  slug: glue-databrew-recipe-error-list
- name: RecipeErrorMessage
  property_count: 0
  slug: glue-databrew-recipe-error-message
- name: RecipeList
  property_count: 0
  slug: glue-databrew-recipe-list
- name: RecipeName
  property_count: 0
  slug: glue-databrew-recipe-name
- name: RecipeReference
  property_count: 2
  slug: glue-databrew-recipe-reference
- name: Recipe
  property_count: 13
  slug: glue-databrew-recipe
- name: RecipeStepList
  property_count: 0
  slug: glue-databrew-recipe-step-list
- name: RecipeStep
  property_count: 2
  slug: glue-databrew-recipe-step
- name: RecipeVersionErrorDetail
  property_count: 3
  slug: glue-databrew-recipe-version-error-detail
- name: RecipeVersionList
  property_count: 0
  slug: glue-databrew-recipe-version-list
- name: RecipeVersion
  property_count: 0
  slug: glue-databrew-recipe-version
- name: ResourceNotFoundException
  property_count: 0
  slug: glue-databrew-resource-not-found-exception
- name: Result
  property_count: 0
  slug: glue-databrew-result
- name: RowRange
  property_count: 0
  slug: glue-databrew-row-range
- name: RuleCount
  property_count: 0
  slug: glue-databrew-rule-count
- name: RuleList
  property_count: 0
  slug: glue-databrew-rule-list
- name: RuleName
  property_count: 0
  slug: glue-databrew-rule-name
- name: Rule
  property_count: 6
  slug: glue-databrew-rule
- name: RulesetDescription
  property_count: 0
  slug: glue-databrew-ruleset-description
- name: RulesetItemList
  property_count: 0
  slug: glue-databrew-ruleset-item-list
- name: RulesetItem
  property_count: 11
  slug: glue-databrew-ruleset-item
- name: RulesetName
  property_count: 0
  slug: glue-databrew-ruleset-name
- name: S3Location
  property_count: 3
  slug: glue-databrew-s3-location
- name: S3TableOutputOptions
  property_count: 1
  slug: glue-databrew-s3-table-output-options
- name: SampleMode
  property_count: 0
  slug: glue-databrew-sample-mode
- name: Sample
  property_count: 2
  slug: glue-databrew-sample
- name: SampleSize
  property_count: 0
  slug: glue-databrew-sample-size
- name: SampleType
  property_count: 0
  slug: glue-databrew-sample-type
- name: ScheduleList
  property_count: 0
  slug: glue-databrew-schedule-list
- name: ScheduleName
  property_count: 0
  slug: glue-databrew-schedule-name
- name: Schedule
  property_count: 10
  slug: glue-databrew-schedule
- name: SendProjectSessionActionRequest
  property_count: 5
  slug: glue-databrew-send-project-session-action-request
- name: SendProjectSessionActionResponse
  property_count: 3
  slug: glue-databrew-send-project-session-action-response
- name: ServiceQuotaExceededException
  property_count: 0
  slug: glue-databrew-service-quota-exceeded-exception
- name: SessionStatus
  property_count: 0
  slug: glue-databrew-session-status
- name: SheetIndexList
  property_count: 0
  slug: glue-databrew-sheet-index-list
- name: SheetIndex
  property_count: 0
  slug: glue-databrew-sheet-index
- name: SheetNameList
  property_count: 0
  slug: glue-databrew-sheet-name-list
- name: SheetName
  property_count: 0
  slug: glue-databrew-sheet-name
- name: Source
  property_count: 0
  slug: glue-databrew-source
- name: StartColumnIndex
  property_count: 0
  slug: glue-databrew-start-column-index
- name: StartJobRunRequest
  property_count: 0
  slug: glue-databrew-start-job-run-request
- name: StartJobRunResponse
  property_count: 1
  slug: glue-databrew-start-job-run-response
- name: StartProjectSessionRequest
  property_count: 1
  slug: glue-databrew-start-project-session-request
- name: StartProjectSessionResponse
  property_count: 2
  slug: glue-databrew-start-project-session-response
- name: StartRowIndex
  property_count: 0
  slug: glue-databrew-start-row-index
- name: StartedBy
  property_count: 0
  slug: glue-databrew-started-by
- name: StatisticList
  property_count: 0
  slug: glue-databrew-statistic-list
- name: StatisticOverrideList
  property_count: 0
  slug: glue-databrew-statistic-override-list
- name: StatisticOverride
  property_count: 2
  slug: glue-databrew-statistic-override
- name: Statistic
  property_count: 0
  slug: glue-databrew-statistic
- name: StatisticsConfiguration
  property_count: 2
  slug: glue-databrew-statistics-configuration
- name: StepIndex
  property_count: 0
  slug: glue-databrew-step-index
- name: StopJobRunRequest
  property_count: 0
  slug: glue-databrew-stop-job-run-request
- name: StopJobRunResponse
  property_count: 1
  slug: glue-databrew-stop-job-run-response
- name: TableName
  property_count: 0
  slug: glue-databrew-table-name
- name: TagKeyList
  property_count: 0
  slug: glue-databrew-tag-key-list
- name: TagKey
  property_count: 0
  slug: glue-databrew-tag-key
- name: TagMap
  property_count: 0
  slug: glue-databrew-tag-map
- name: TagResourceRequest
  property_count: 1
  slug: glue-databrew-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: glue-databrew-tag-resource-response
- name: TagValue
  property_count: 0
  slug: glue-databrew-tag-value
- name: TargetColumn
  property_count: 0
  slug: glue-databrew-target-column
- name: Threshold
  property_count: 3
  slug: glue-databrew-threshold
- name: ThresholdType
  property_count: 0
  slug: glue-databrew-threshold-type
- name: ThresholdUnit
  property_count: 0
  slug: glue-databrew-threshold-unit
- name: ThresholdValue
  property_count: 0
  slug: glue-databrew-threshold-value
- name: Timeout
  property_count: 0
  slug: glue-databrew-timeout
- name: TimezoneOffset
  property_count: 0
  slug: glue-databrew-timezone-offset
- name: UntagResourceRequest
  property_count: 0
  slug: glue-databrew-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: glue-databrew-untag-resource-response
- name: UpdateDatasetRequest
  property_count: 4
  slug: glue-databrew-update-dataset-request
- name: UpdateDatasetResponse
  property_count: 1
  slug: glue-databrew-update-dataset-response
- name: UpdateProfileJobRequest
  property_count: 11
  slug: glue-databrew-update-profile-job-request
- name: UpdateProfileJobResponse
  property_count: 1
  slug: glue-databrew-update-profile-job-response
- name: UpdateProjectRequest
  property_count: 2
  slug: glue-databrew-update-project-request
- name: UpdateProjectResponse
  property_count: 2
  slug: glue-databrew-update-project-response
- name: UpdateRecipeJobRequest
  property_count: 10
  slug: glue-databrew-update-recipe-job-request
- name: UpdateRecipeJobResponse
  property_count: 1
  slug: glue-databrew-update-recipe-job-response
- name: UpdateRecipeRequest
  property_count: 2
  slug: glue-databrew-update-recipe-request
- name: UpdateRecipeResponse
  property_count: 1
  slug: glue-databrew-update-recipe-response
- name: UpdateRulesetRequest
  property_count: 2
  slug: glue-databrew-update-ruleset-request
- name: UpdateRulesetResponse
  property_count: 1
  slug: glue-databrew-update-ruleset-response
- name: UpdateScheduleRequest
  property_count: 2
  slug: glue-databrew-update-schedule-request
- name: UpdateScheduleResponse
  property_count: 1
  slug: glue-databrew-update-schedule-response
- name: ValidationConfigurationList
  property_count: 0
  slug: glue-databrew-validation-configuration-list
- name: ValidationConfiguration
  property_count: 2
  slug: glue-databrew-validation-configuration
- name: ValidationException
  property_count: 0
  slug: glue-databrew-validation-exception
- name: ValidationMode
  property_count: 0
  slug: glue-databrew-validation-mode
- name: ValueReference
  property_count: 0
  slug: glue-databrew-value-reference
- name: ValuesMap
  property_count: 0
  slug: glue-databrew-values-map
- name: ViewFrame
  property_count: 6
  slug: glue-databrew-view-frame
json_structures:
- name: Glue Databrew Access Denied Exception Structure
  property_count: 0
  slug: glue-databrew-access-denied-exception-structure
- name: Glue Databrew Account Id Structure
  property_count: 0
  slug: glue-databrew-account-id-structure
- name: Glue Databrew Action Id Structure
  property_count: 0
  slug: glue-databrew-action-id-structure
- name: Glue Databrew Allowed Statistic List Structure
  property_count: 0
  slug: glue-databrew-allowed-statistic-list-structure
- name: Glue Databrew Allowed Statistics Structure
  property_count: 1
  slug: glue-databrew-allowed-statistics-structure
- name: Glue Databrew Analytics Mode Structure
  property_count: 0
  slug: glue-databrew-analytics-mode-structure
- name: Glue Databrew Arn Structure
  property_count: 0
  slug: glue-databrew-arn-structure
- name: Glue Databrew Assume Control Structure
  property_count: 0
  slug: glue-databrew-assume-control-structure
- name: Glue Databrew Attempt Structure
  property_count: 0
  slug: glue-databrew-attempt-structure
- name: Glue Databrew Batch Delete Recipe Version Request Structure
  property_count: 1
  slug: glue-databrew-batch-delete-recipe-version-request-structure
- name: Glue Databrew Batch Delete Recipe Version Response Structure
  property_count: 2
  slug: glue-databrew-batch-delete-recipe-version-response-structure
- name: Glue Databrew Bucket Owner Structure
  property_count: 0
  slug: glue-databrew-bucket-owner-structure
- name: Glue Databrew Bucket Structure
  property_count: 0
  slug: glue-databrew-bucket-structure
- name: Glue Databrew Catalog Id Structure
  property_count: 0
  slug: glue-databrew-catalog-id-structure
- name: Glue Databrew Client Session Id Structure
  property_count: 0
  slug: glue-databrew-client-session-id-structure
- name: Glue Databrew Column Name List Structure
  property_count: 0
  slug: glue-databrew-column-name-list-structure
- name: Glue Databrew Column Name Structure
  property_count: 0
  slug: glue-databrew-column-name-structure
- name: Glue Databrew Column Range Structure
  property_count: 0
  slug: glue-databrew-column-range-structure
- name: Glue Databrew Column Selector List Structure
  property_count: 0
  slug: glue-databrew-column-selector-list-structure
- name: Glue Databrew Column Selector Structure
  property_count: 2
  slug: glue-databrew-column-selector-structure
- name: Glue Databrew Column Statistics Configuration List Structure
  property_count: 0
  slug: glue-databrew-column-statistics-configuration-list-structure
- name: Glue Databrew Column Statistics Configuration Structure
  property_count: 2
  slug: glue-databrew-column-statistics-configuration-structure
- name: Glue Databrew Compression Format Structure
  property_count: 0
  slug: glue-databrew-compression-format-structure
- name: Glue Databrew Condition Expression List Structure
  property_count: 0
  slug: glue-databrew-condition-expression-list-structure
- name: Glue Databrew Condition Expression Structure
  property_count: 3
  slug: glue-databrew-condition-expression-structure
- name: Glue Databrew Condition Structure
  property_count: 0
  slug: glue-databrew-condition-structure
- name: Glue Databrew Condition Value Structure
  property_count: 0
  slug: glue-databrew-condition-value-structure
- name: Glue Databrew Conflict Exception Structure
  property_count: 0
  slug: glue-databrew-conflict-exception-structure
- name: Glue Databrew Create Column Structure
  property_count: 0
  slug: glue-databrew-create-column-structure
- name: Glue Databrew Create Dataset Request Structure
  property_count: 6
  slug: glue-databrew-create-dataset-request-structure
- name: Glue Databrew Create Dataset Response Structure
  property_count: 1
  slug: glue-databrew-create-dataset-response-structure
- name: Glue Databrew Create Profile Job Request Structure
  property_count: 14
  slug: glue-databrew-create-profile-job-request-structure
- name: Glue Databrew Create Profile Job Response Structure
  property_count: 1
  slug: glue-databrew-create-profile-job-response-structure
- name: Glue Databrew Create Project Request Structure
  property_count: 6
  slug: glue-databrew-create-project-request-structure
- name: Glue Databrew Create Project Response Structure
  property_count: 1
  slug: glue-databrew-create-project-response-structure
- name: Glue Databrew Create Recipe Job Request Structure
  property_count: 15
  slug: glue-databrew-create-recipe-job-request-structure
- name: Glue Databrew Create Recipe Job Response Structure
  property_count: 1
  slug: glue-databrew-create-recipe-job-response-structure
- name: Glue Databrew Create Recipe Request Structure
  property_count: 4
  slug: glue-databrew-create-recipe-request-structure
- name: Glue Databrew Create Recipe Response Structure
  property_count: 1
  slug: glue-databrew-create-recipe-response-structure
- name: Glue Databrew Create Ruleset Request Structure
  property_count: 5
  slug: glue-databrew-create-ruleset-request-structure
- name: Glue Databrew Create Ruleset Response Structure
  property_count: 1
  slug: glue-databrew-create-ruleset-response-structure
- name: Glue Databrew Create Schedule Request Structure
  property_count: 4
  slug: glue-databrew-create-schedule-request-structure
- name: Glue Databrew Create Schedule Response Structure
  property_count: 1
  slug: glue-databrew-create-schedule-response-structure
- name: Glue Databrew Created By Structure
  property_count: 0
  slug: glue-databrew-created-by-structure
- name: Glue Databrew Cron Expression Structure
  property_count: 0
  slug: glue-databrew-cron-expression-structure
- name: Glue Databrew Csv Options Structure
  property_count: 2
  slug: glue-databrew-csv-options-structure
- name: Glue Databrew Csv Output Options Structure
  property_count: 1
  slug: glue-databrew-csv-output-options-structure
- name: Glue Databrew Data Catalog Input Definition Structure
  property_count: 4
  slug: glue-databrew-data-catalog-input-definition-structure
- name: Glue Databrew Data Catalog Output List Structure
  property_count: 0
  slug: glue-databrew-data-catalog-output-list-structure
- name: Glue Databrew Data Catalog Output Structure
  property_count: 6
  slug: glue-databrew-data-catalog-output-structure
- name: Glue Databrew Database Input Definition Structure
  property_count: 4
  slug: glue-databrew-database-input-definition-structure
- name: Glue Databrew Database Name Structure
  property_count: 0
  slug: glue-databrew-database-name-structure
- name: Glue Databrew Database Output List Structure
  property_count: 0
  slug: glue-databrew-database-output-list-structure
- name: Glue Databrew Database Output Mode Structure
  property_count: 0
  slug: glue-databrew-database-output-mode-structure
- name: Glue Databrew Database Output Structure
  property_count: 3
  slug: glue-databrew-database-output-structure
- name: Glue Databrew Database Table Name Structure
  property_count: 0
  slug: glue-databrew-database-table-name-structure
- name: Glue Databrew Database Table Output Options Structure
  property_count: 2
  slug: glue-databrew-database-table-output-options-structure
- name: Glue Databrew Dataset List Structure
  property_count: 0
  slug: glue-databrew-dataset-list-structure
- name: Glue Databrew Dataset Name Structure
  property_count: 0
  slug: glue-databrew-dataset-name-structure
- name: Glue Databrew Dataset Parameter Structure
  property_count: 5
  slug: glue-databrew-dataset-parameter-structure
- name: Glue Databrew Dataset Structure
  property_count: 13
  slug: glue-databrew-dataset-structure
- name: Glue Databrew Date Structure
  property_count: 0
  slug: glue-databrew-date-structure
- name: Glue Databrew Datetime Format Structure
  property_count: 0
  slug: glue-databrew-datetime-format-structure
- name: Glue Databrew Datetime Options Structure
  property_count: 3
  slug: glue-databrew-datetime-options-structure
- name: Glue Databrew Delete Dataset Request Structure
  property_count: 0
  slug: glue-databrew-delete-dataset-request-structure
- name: Glue Databrew Delete Dataset Response Structure
  property_count: 1
  slug: glue-databrew-delete-dataset-response-structure
- name: Glue Databrew Delete Job Request Structure
  property_count: 0
  slug: glue-databrew-delete-job-request-structure
- name: Glue Databrew Delete Job Response Structure
  property_count: 1
  slug: glue-databrew-delete-job-response-structure
- name: Glue Databrew Delete Project Request Structure
  property_count: 0
  slug: glue-databrew-delete-project-request-structure
- name: Glue Databrew Delete Project Response Structure
  property_count: 1
  slug: glue-databrew-delete-project-response-structure
- name: Glue Databrew Delete Recipe Version Request Structure
  property_count: 0
  slug: glue-databrew-delete-recipe-version-request-structure
- name: Glue Databrew Delete Recipe Version Response Structure
  property_count: 2
  slug: glue-databrew-delete-recipe-version-response-structure
- name: Glue Databrew Delete Ruleset Request Structure
  property_count: 0
  slug: glue-databrew-delete-ruleset-request-structure
- name: Glue Databrew Delete Ruleset Response Structure
  property_count: 1
  slug: glue-databrew-delete-ruleset-response-structure
- name: Glue Databrew Delete Schedule Request Structure
  property_count: 0
  slug: glue-databrew-delete-schedule-request-structure
- name: Glue Databrew Delete Schedule Response Structure
  property_count: 1
  slug: glue-databrew-delete-schedule-response-structure
- name: Glue Databrew Delimiter Structure
  property_count: 0
  slug: glue-databrew-delimiter-structure
- name: Glue Databrew Describe Dataset Request Structure
  property_count: 0
  slug: glue-databrew-describe-dataset-request-structure
- name: Glue Databrew Describe Dataset Response Structure
  property_count: 12
  slug: glue-databrew-describe-dataset-response-structure
- name: Glue Databrew Describe Job Request Structure
  property_count: 0
  slug: glue-databrew-describe-job-request-structure
- name: Glue Databrew Describe Job Response Structure
  property_count: 24
  slug: glue-databrew-describe-job-response-structure
- name: Glue Databrew Describe Job Run Request Structure
  property_count: 0
  slug: glue-databrew-describe-job-run-request-structure
- name: Glue Databrew Describe Job Run Response Structure
  property_count: 19
  slug: glue-databrew-describe-job-run-response-structure
- name: Glue Databrew Describe Project Request Structure
  property_count: 0
  slug: glue-databrew-describe-project-request-structure
- name: Glue Databrew Describe Project Response Structure
  property_count: 14
  slug: glue-databrew-describe-project-response-structure
- name: Glue Databrew Describe Recipe Request Structure
  property_count: 0
  slug: glue-databrew-describe-recipe-request-structure
- name: Glue Databrew Describe Recipe Response Structure
  property_count: 13
  slug: glue-databrew-describe-recipe-response-structure
- name: Glue Databrew Describe Ruleset Request Structure
  property_count: 0
  slug: glue-databrew-describe-ruleset-request-structure
- name: Glue Databrew Describe Ruleset Response Structure
  property_count: 10
  slug: glue-databrew-describe-ruleset-response-structure
- name: Glue Databrew Describe Schedule Request Structure
  property_count: 0
  slug: glue-databrew-describe-schedule-request-structure
- name: Glue Databrew Describe Schedule Response Structure
  property_count: 9
  slug: glue-databrew-describe-schedule-response-structure
- name: Glue Databrew Disabled Structure
  property_count: 0
  slug: glue-databrew-disabled-structure
- name: Glue Databrew Encryption Key Arn Structure
  property_count: 0
  slug: glue-databrew-encryption-key-arn-structure
- name: Glue Databrew Encryption Mode Structure
  property_count: 0
  slug: glue-databrew-encryption-mode-structure
- name: Glue Databrew Entity Detector Configuration Structure
  property_count: 2
  slug: glue-databrew-entity-detector-configuration-structure
- name: Glue Databrew Entity Type List Structure
  property_count: 0
  slug: glue-databrew-entity-type-list-structure
- name: Glue Databrew Entity Type Structure
  property_count: 0
  slug: glue-databrew-entity-type-structure
- name: Glue Databrew Error Code Structure
  property_count: 0
  slug: glue-databrew-error-code-structure
- name: Glue Databrew Excel Options Structure
  property_count: 3
  slug: glue-databrew-excel-options-structure
- name: Glue Databrew Execution Time Structure
  property_count: 0
  slug: glue-databrew-execution-time-structure
- name: Glue Databrew Expression Structure
  property_count: 0
  slug: glue-databrew-expression-structure
- name: Glue Databrew Files Limit Structure
  property_count: 3
  slug: glue-databrew-files-limit-structure
- name: Glue Databrew Filter Expression Structure
  property_count: 2
  slug: glue-databrew-filter-expression-structure
- name: Glue Databrew Format Options Structure
  property_count: 3
  slug: glue-databrew-format-options-structure
- name: Glue Databrew Glue Connection Name Structure
  property_count: 0
  slug: glue-databrew-glue-connection-name-structure
- name: Glue Databrew Header Row Structure
  property_count: 0
  slug: glue-databrew-header-row-structure
- name: Glue Databrew Hidden Column List Structure
  property_count: 0
  slug: glue-databrew-hidden-column-list-structure
- name: Glue Databrew Input Format Structure
  property_count: 0
  slug: glue-databrew-input-format-structure
- name: Glue Databrew Input Structure
  property_count: 4
  slug: glue-databrew-input-structure
- name: Glue Databrew Internal Server Exception Structure
  property_count: 0
  slug: glue-databrew-internal-server-exception-structure
- name: Glue Databrew Job List Structure
  property_count: 0
  slug: glue-databrew-job-list-structure
- name: Glue Databrew Job Name List Structure
  property_count: 0
  slug: glue-databrew-job-name-list-structure
- name: Glue Databrew Job Name Structure
  property_count: 0
  slug: glue-databrew-job-name-structure
- name: Glue Databrew Job Run Error Message Structure
  property_count: 0
  slug: glue-databrew-job-run-error-message-structure
- name: Glue Databrew Job Run Id Structure
  property_count: 0
  slug: glue-databrew-job-run-id-structure
- name: Glue Databrew Job Run List Structure
  property_count: 0
  slug: glue-databrew-job-run-list-structure
- name: Glue Databrew Job Run State Structure
  property_count: 0
  slug: glue-databrew-job-run-state-structure
- name: Glue Databrew Job Run Structure
  property_count: 18
  slug: glue-databrew-job-run-structure
- name: Glue Databrew Job Sample Structure
  property_count: 2
  slug: glue-databrew-job-sample-structure
- name: Glue Databrew Job Size Structure
  property_count: 0
  slug: glue-databrew-job-size-structure
- name: Glue Databrew Job Structure
  property_count: 24
  slug: glue-databrew-job-structure
- name: Glue Databrew Job Type Structure
  property_count: 0
  slug: glue-databrew-job-type-structure
- name: Glue Databrew Json Options Structure
  property_count: 1
  slug: glue-databrew-json-options-structure
- name: Glue Databrew Key Structure
  property_count: 0
  slug: glue-databrew-key-structure
- name: Glue Databrew Last Modified By Structure
  property_count: 0
  slug: glue-databrew-last-modified-by-structure
- name: Glue Databrew List Datasets Request Structure
  property_count: 0
  slug: glue-databrew-list-datasets-request-structure
- name: Glue Databrew List Datasets Response Structure
  property_count: 2
  slug: glue-databrew-list-datasets-response-structure
- name: Glue Databrew List Job Runs Request Structure
  property_count: 0
  slug: glue-databrew-list-job-runs-request-structure
- name: Glue Databrew List Job Runs Response Structure
  property_count: 2
  slug: glue-databrew-list-job-runs-response-structure
- name: Glue Databrew List Jobs Request Structure
  property_count: 0
  slug: glue-databrew-list-jobs-request-structure
- name: Glue Databrew List Jobs Response Structure
  property_count: 2
  slug: glue-databrew-list-jobs-response-structure
- name: Glue Databrew List Projects Request Structure
  property_count: 0
  slug: glue-databrew-list-projects-request-structure
- name: Glue Databrew List Projects Response Structure
  property_count: 2
  slug: glue-databrew-list-projects-response-structure
- name: Glue Databrew List Recipe Versions Request Structure
  property_count: 0
  slug: glue-databrew-list-recipe-versions-request-structure
- name: Glue Databrew List Recipe Versions Response Structure
  property_count: 2
  slug: glue-databrew-list-recipe-versions-response-structure
- name: Glue Databrew List Recipes Request Structure
  property_count: 0
  slug: glue-databrew-list-recipes-request-structure
- name: Glue Databrew List Recipes Response Structure
  property_count: 2
  slug: glue-databrew-list-recipes-response-structure
- name: Glue Databrew List Rulesets Request Structure
  property_count: 0
  slug: glue-databrew-list-rulesets-request-structure
- name: Glue Databrew List Rulesets Response Structure
  property_count: 2
  slug: glue-databrew-list-rulesets-response-structure
- name: Glue Databrew List Schedules Request Structure
  property_count: 0
  slug: glue-databrew-list-schedules-request-structure
- name: Glue Databrew List Schedules Response Structure
  property_count: 2
  slug: glue-databrew-list-schedules-response-structure
- name: Glue Databrew List Tags For Resource Request Structure
  property_count: 0
  slug: glue-databrew-list-tags-for-resource-request-structure
- name: Glue Databrew List Tags For Resource Response Structure
  property_count: 1
  slug: glue-databrew-list-tags-for-resource-response-structure
- name: Glue Databrew Locale Code Structure
  property_count: 0
  slug: glue-databrew-locale-code-structure
- name: Glue Databrew Log Group Name Structure
  property_count: 0
  slug: glue-databrew-log-group-name-structure
- name: Glue Databrew Log Subscription Structure
  property_count: 0
  slug: glue-databrew-log-subscription-structure
- name: Glue Databrew Max Capacity Structure
  property_count: 0
  slug: glue-databrew-max-capacity-structure
- name: Glue Databrew Max Files Structure
  property_count: 0
  slug: glue-databrew-max-files-structure
- name: Glue Databrew Max Output Files Structure
  property_count: 0
  slug: glue-databrew-max-output-files-structure
- name: Glue Databrew Max Results100 Structure
  property_count: 0
  slug: glue-databrew-max-results100-structure
- name: Glue Databrew Max Retries Structure
  property_count: 0
  slug: glue-databrew-max-retries-structure
- name: Glue Databrew Metadata Structure
  property_count: 1
  slug: glue-databrew-metadata-structure
- name: Glue Databrew Multi Line Structure
  property_count: 0
  slug: glue-databrew-multi-line-structure
- name: Glue Databrew Next Token Structure
  property_count: 0
  slug: glue-databrew-next-token-structure
- name: Glue Databrew Opened By Structure
  property_count: 0
  slug: glue-databrew-opened-by-structure
- name: Glue Databrew Operation Structure
  property_count: 0
  slug: glue-databrew-operation-structure
- name: Glue Databrew Order Structure
  property_count: 0
  slug: glue-databrew-order-structure
- name: Glue Databrew Ordered By Structure
  property_count: 0
  slug: glue-databrew-ordered-by-structure
- name: Glue Databrew Output Format Options Structure
  property_count: 1
  slug: glue-databrew-output-format-options-structure
- name: Glue Databrew Output Format Structure
  property_count: 0
  slug: glue-databrew-output-format-structure
- name: Glue Databrew Output List Structure
  property_count: 0
  slug: glue-databrew-output-list-structure
- name: Glue Databrew Output Structure
  property_count: 7
  slug: glue-databrew-output-structure
- name: Glue Databrew Overwrite Output Structure
  property_count: 0
  slug: glue-databrew-overwrite-output-structure
- name: Glue Databrew Parameter Map Structure
  property_count: 0
  slug: glue-databrew-parameter-map-structure
- name: Glue Databrew Parameter Name Structure
  property_count: 0
  slug: glue-databrew-parameter-name-structure
- name: Glue Databrew Parameter Type Structure
  property_count: 0
  slug: glue-databrew-parameter-type-structure
- name: Glue Databrew Parameter Value Structure
  property_count: 0
  slug: glue-databrew-parameter-value-structure
- name: Glue Databrew Path Options Structure
  property_count: 3
  slug: glue-databrew-path-options-structure
- name: Glue Databrew Path Parameter Name Structure
  property_count: 0
  slug: glue-databrew-path-parameter-name-structure
- name: Glue Databrew Path Parameters Map Structure
  property_count: 0
  slug: glue-databrew-path-parameters-map-structure
- name: Glue Databrew Preview Structure
  property_count: 0
  slug: glue-databrew-preview-structure
- name: Glue Databrew Profile Configuration Structure
  property_count: 4
  slug: glue-databrew-profile-configuration-structure
- name: Glue Databrew Project List Structure
  property_count: 0
  slug: glue-databrew-project-list-structure
- name: Glue Databrew Project Name Structure
  property_count: 0
  slug: glue-databrew-project-name-structure
- name: Glue Databrew Project Structure
  property_count: 14
  slug: glue-databrew-project-structure
- name: Glue Databrew Publish Recipe Request Structure
  property_count: 1
  slug: glue-databrew-publish-recipe-request-structure
- name: Glue Databrew Publish Recipe Response Structure
  property_count: 1
  slug: glue-databrew-publish-recipe-response-structure
- name: Glue Databrew Published By Structure
  property_count: 0
  slug: glue-databrew-published-by-structure
- name: Glue Databrew Query String Structure
  property_count: 0
  slug: glue-databrew-query-string-structure
- name: Glue Databrew Recipe Action Structure
  property_count: 2
  slug: glue-databrew-recipe-action-structure
- name: Glue Databrew Recipe Description Structure
  property_count: 0
  slug: glue-databrew-recipe-description-structure
- name: Glue Databrew Recipe Error List Structure
  property_count: 0
  slug: glue-databrew-recipe-error-list-structure
- name: Glue Databrew Recipe Error Message Structure
  property_count: 0
  slug: glue-databrew-recipe-error-message-structure
- name: Glue Databrew Recipe List Structure
  property_count: 0
  slug: glue-databrew-recipe-list-structure
- name: Glue Databrew Recipe Name Structure
  property_count: 0
  slug: glue-databrew-recipe-name-structure
- name: Glue Databrew Recipe Reference Structure
  property_count: 2
  slug: glue-databrew-recipe-reference-structure
- name: Glue Databrew Recipe Step List Structure
  property_count: 0
  slug: glue-databrew-recipe-step-list-structure
- name: Glue Databrew Recipe Step Structure
  property_count: 2
  slug: glue-databrew-recipe-step-structure
- name: Glue Databrew Recipe Structure
  property_count: 13
  slug: glue-databrew-recipe-structure
- name: Glue Databrew Recipe Version Error Detail Structure
  property_count: 3
  slug: glue-databrew-recipe-version-error-detail-structure
- name: Glue Databrew Recipe Version List Structure
  property_count: 0
  slug: glue-databrew-recipe-version-list-structure
- name: Glue Databrew Recipe Version Structure
  property_count: 0
  slug: glue-databrew-recipe-version-structure
- name: Glue Databrew Resource Not Found Exception Structure
  property_count: 0
  slug: glue-databrew-resource-not-found-exception-structure
- name: Glue Databrew Result Structure
  property_count: 0
  slug: glue-databrew-result-structure
- name: Glue Databrew Row Range Structure
  property_count: 0
  slug: glue-databrew-row-range-structure
- name: Glue Databrew Rule Count Structure
  property_count: 0
  slug: glue-databrew-rule-count-structure
- name: Glue Databrew Rule List Structure
  property_count: 0
  slug: glue-databrew-rule-list-structure
- name: Glue Databrew Rule Name Structure
  property_count: 0
  slug: glue-databrew-rule-name-structure
- name: Glue Databrew Rule Structure
  property_count: 6
  slug: glue-databrew-rule-structure
- name: Glue Databrew Ruleset Description Structure
  property_count: 0
  slug: glue-databrew-ruleset-description-structure
- name: Glue Databrew Ruleset Item List Structure
  property_count: 0
  slug: glue-databrew-ruleset-item-list-structure
- name: Glue Databrew Ruleset Item Structure
  property_count: 11
  slug: glue-databrew-ruleset-item-structure
- name: Glue Databrew Ruleset Name Structure
  property_count: 0
  slug: glue-databrew-ruleset-name-structure
- name: Glue Databrew S3 Location Structure
  property_count: 3
  slug: glue-databrew-s3-location-structure
- name: Glue Databrew S3 Table Output Options Structure
  property_count: 1
  slug: glue-databrew-s3-table-output-options-structure
- name: Glue Databrew Sample Mode Structure
  property_count: 0
  slug: glue-databrew-sample-mode-structure
- name: Glue Databrew Sample Size Structure
  property_count: 0
  slug: glue-databrew-sample-size-structure
- name: Glue Databrew Sample Structure
  property_count: 2
  slug: glue-databrew-sample-structure
- name: Glue Databrew Sample Type Structure
  property_count: 0
  slug: glue-databrew-sample-type-structure
- name: Glue Databrew Schedule List Structure
  property_count: 0
  slug: glue-databrew-schedule-list-structure
- name: Glue Databrew Schedule Name Structure
  property_count: 0
  slug: glue-databrew-schedule-name-structure
- name: Glue Databrew Schedule Structure
  property_count: 10
  slug: glue-databrew-schedule-structure
- name: Glue Databrew Send Project Session Action Request Structure
  property_count: 5
  slug: glue-databrew-send-project-session-action-request-structure
- name: Glue Databrew Send Project Session Action Response Structure
  property_count: 3
  slug: glue-databrew-send-project-session-action-response-structure
- name: Glue Databrew Service Quota Exceeded Exception Structure
  property_count: 0
  slug: glue-databrew-service-quota-exceeded-exception-structure
- name: Glue Databrew Session Status Structure
  property_count: 0
  slug: glue-databrew-session-status-structure
- name: Glue Databrew Sheet Index List Structure
  property_count: 0
  slug: glue-databrew-sheet-index-list-structure
- name: Glue Databrew Sheet Index Structure
  property_count: 0
  slug: glue-databrew-sheet-index-structure
- name: Glue Databrew Sheet Name List Structure
  property_count: 0
  slug: glue-databrew-sheet-name-list-structure
- name: Glue Databrew Sheet Name Structure
  property_count: 0
  slug: glue-databrew-sheet-name-structure
- name: Glue Databrew Source Structure
  property_count: 0
  slug: glue-databrew-source-structure
- name: Glue Databrew Start Column Index Structure
  property_count: 0
  slug: glue-databrew-start-column-index-structure
- name: Glue Databrew Start Job Run Request Structure
  property_count: 0
  slug: glue-databrew-start-job-run-request-structure
- name: Glue Databrew Start Job Run Response Structure
  property_count: 1
  slug: glue-databrew-start-job-run-response-structure
- name: Glue Databrew Start Project Session Request Structure
  property_count: 1
  slug: glue-databrew-start-project-session-request-structure
- name: Glue Databrew Start Project Session Response Structure
  property_count: 2
  slug: glue-databrew-start-project-session-response-structure
- name: Glue Databrew Start Row Index Structure
  property_count: 0
  slug: glue-databrew-start-row-index-structure
- name: Glue Databrew Started By Structure
  property_count: 0
  slug: glue-databrew-started-by-structure
- name: Glue Databrew Statistic List Structure
  property_count: 0
  slug: glue-databrew-statistic-list-structure
- name: Glue Databrew Statistic Override List Structure
  property_count: 0
  slug: glue-databrew-statistic-override-list-structure
- name: Glue Databrew Statistic Override Structure
  property_count: 2
  slug: glue-databrew-statistic-override-structure
- name: Glue Databrew Statistic Structure
  property_count: 0
  slug: glue-databrew-statistic-structure
- name: Glue Databrew Statistics Configuration Structure
  property_count: 2
  slug: glue-databrew-statistics-configuration-structure
- name: Glue Databrew Step Index Structure
  property_count: 0
  slug: glue-databrew-step-index-structure
- name: Glue Databrew Stop Job Run Request Structure
  property_count: 0
  slug: glue-databrew-stop-job-run-request-structure
- name: Glue Databrew Stop Job Run Response Structure
  property_count: 1
  slug: glue-databrew-stop-job-run-response-structure
- name: Glue Databrew Table Name Structure
  property_count: 0
  slug: glue-databrew-table-name-structure
- name: Glue Databrew Tag Key List Structure
  property_count: 0
  slug: glue-databrew-tag-key-list-structure
- name: Glue Databrew Tag Key Structure
  property_count: 0
  slug: glue-databrew-tag-key-structure
- name: Glue Databrew Tag Map Structure
  property_count: 0
  slug: glue-databrew-tag-map-structure
- name: Glue Databrew Tag Resource Request Structure
  property_count: 1
  slug: glue-databrew-tag-resource-request-structure
- name: Glue Databrew Tag Resource Response Structure
  property_count: 0
  slug: glue-databrew-tag-resource-response-structure
- name: Glue Databrew Tag Value Structure
  property_count: 0
  slug: glue-databrew-tag-value-structure
- name: Glue Databrew Target Column Structure
  property_count: 0
  slug: glue-databrew-target-column-structure
- name: Glue Databrew Threshold Structure
  property_count: 3
  slug: glue-databrew-threshold-structure
- name: Glue Databrew Threshold Type Structure
  property_count: 0
  slug: glue-databrew-threshold-type-structure
- name: Glue Databrew Threshold Unit Structure
  property_count: 0
  slug: glue-databrew-threshold-unit-structure
- name: Glue Databrew Threshold Value Structure
  property_count: 0
  slug: glue-databrew-threshold-value-structure
- name: Glue Databrew Timeout Structure
  property_count: 0
  slug: glue-databrew-timeout-structure
- name: Glue Databrew Timezone Offset Structure
  property_count: 0
  slug: glue-databrew-timezone-offset-structure
- name: Glue Databrew Untag Resource Request Structure
  property_count: 0
  slug: glue-databrew-untag-resource-request-structure
- name: Glue Databrew Untag Resource Response Structure
  property_count: 0
  slug: glue-databrew-untag-resource-response-structure
- name: Glue Databrew Update Dataset Request Structure
  property_count: 4
  slug: glue-databrew-update-dataset-request-structure
- name: Glue Databrew Update Dataset Response Structure
  property_count: 1
  slug: glue-databrew-update-dataset-response-structure
- name: Glue Databrew Update Profile Job Request Structure
  property_count: 11
  slug: glue-databrew-update-profile-job-request-structure
- name: Glue Databrew Update Profile Job Response Structure
  property_count: 1
  slug: glue-databrew-update-profile-job-response-structure
- name: Glue Databrew Update Project Request Structure
  property_count: 2
  slug: glue-databrew-update-project-request-structure
- name: Glue Databrew Update Project Response Structure
  property_count: 2
  slug: glue-databrew-update-project-response-structure
- name: Glue Databrew Update Recipe Job Request Structure
  property_count: 10
  slug: glue-databrew-update-recipe-job-request-structure
- name: Glue Databrew Update Recipe Job Response Structure
  property_count: 1
  slug: glue-databrew-update-recipe-job-response-structure
- name: Glue Databrew Update Recipe Request Structure
  property_count: 2
  slug: glue-databrew-update-recipe-request-structure
- name: Glue Databrew Update Recipe Response Structure
  property_count: 1
  slug: glue-databrew-update-recipe-response-structure
- name: Glue Databrew Update Ruleset Request Structure
  property_count: 2
  slug: glue-databrew-update-ruleset-request-structure
- name: Glue Databrew Update Ruleset Response Structure
  property_count: 1
  slug: glue-databrew-update-ruleset-response-structure
- name: Glue Databrew Update Schedule Request Structure
  property_count: 2
  slug: glue-databrew-update-schedule-request-structure
- name: Glue Databrew Update Schedule Response Structure
  property_count: 1
  slug: glue-databrew-update-schedule-response-structure
- name: Glue Databrew Validation Configuration List Structure
  property_count: 0
  slug: glue-databrew-validation-configuration-list-structure
- name: Glue Databrew Validation Configuration Structure
  property_count: 2
  slug: glue-databrew-validation-configuration-structure
- name: Glue Databrew Validation Exception Structure
  property_count: 0
  slug: glue-databrew-validation-exception-structure
- name: Glue Databrew Validation Mode Structure
  property_count: 0
  slug: glue-databrew-validation-mode-structure
- name: Glue Databrew Value Reference Structure
  property_count: 0
  slug: glue-databrew-value-reference-structure
- name: Glue Databrew Values Map Structure
  property_count: 0
  slug: glue-databrew-values-map-structure
- name: Glue Databrew View Frame Structure
  property_count: 6
  slug: glue-databrew-view-frame-structure
jsonld:
- class_count: 122
  name: Amazon Glue Databrew Context
  property_count: 152
  slug: amazon-glue-databrew-context
layout: provider
modified: '2026-09-16'
name: Amazon Glue DataBrew
nav: Providers
network: true
overview: 'Amazon Glue DataBrew is listed with 10 APIs on the [APIs.io](https://apis.io/) network, including Datasets API, Jobs API, Projects API, and 7 more. Tagged areas include Amazon Web Services, Data Analytics, Data Preparation, ETL, and Machine Learning.


  The Amazon Glue DataBrew catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Glue DataBrew''s developer surface includes CLI, signup flow, getting-started guide, pricing, authentication, developer portal, documentation, and 41 more developer resources.'
plans:
- name: Amazon Glue DataBrew Plans Pricing
  plan_count: 10
  slug: amazon-glue-databrew-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: Amazon Glue DataBrew Rate Limits
  slug: amazon-glue-databrew-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Glue DataBrew — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-glue-databrew-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Amazon Glue DataBrew API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: amazon-glue-databrew-rules
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Amazon Glue DataBrew API Rules
  rule_count: 15
  severity_counts:
    error: 5
    hint: 0
    info: 2
    warn: 8
  slug: amazon-glue-databrew-spectral-rules
score:
  band: exemplar
  composite: 76.0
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
    base: 72.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 76.0
  coverage:
    artifact_dirs: 42
    catalog_earned: 87.0
    catalog_earned_first_party: 12.0
    catalog_gap: 28.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 31.8
    contract_quality: 85.2
    developer_ergonomics: 77.9
    discoverability: 91.1
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 76.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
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
    score: 11.1
screenshot: https://apis.io/screenshots/amazon-glue-databrew/amazon-glue-databrew-2026-06-20T171658.png
security:
- kind: authentication
  name: Amazon Glue DataBrew Authentication
  slug: amazon-glue-databrew-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Glue DataBrew Domain Security
  slug: amazon-glue-databrew-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Glue DataBrew Vulnerability Disclosure
  slug: amazon-glue-databrew-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Glue DataBrew Trust Center
  slug: amazon-glue-databrew-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-glue-databrew
tags:
- Amazon Web Services
- Data Analytics
- Data Preparation
- ETL
- Machine Learning
use_cases:
- description: Clean, normalize, and transform raw data for business analytics dashboards and reports.
  name: Analytics Data Preparation
- description: Prepare and transform features from raw data for training machine learning models.
  name: Machine Learning Feature Engineering
- description: Profile datasets and apply quality rules to ensure data meets standards before processing.
  name: Data Quality Validation
- description: Automate recurring data transformation jobs as part of data pipeline workflows.
  name: ETL Pipeline Automation
website: https://aws.amazon.com/glue/features/databrew/
---
