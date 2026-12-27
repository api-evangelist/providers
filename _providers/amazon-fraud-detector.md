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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 53
  human_in_the_loop: 0
  name: Amazon Fraud Detector Agentic Access
  operation_count: 73
  slug: amazon-fraud-detector-agentic-access
  summary_line: 73 operations · 53 acting
api_count: 18
apis:
- baseURL: https://frauddetector.amazonaws.com
  baseurl_source: declared
  description: Fraud detector configurations
  name: Amazon Fraud Detector Detectors API
  phrasing_intents:
  - id: DeleteDetector
    intent: Delete a detector
    question: How do I permanently delete a detector and its data?
  - id: DescribeDetector
    intent: List versions of a detector
    question: What versions exist for a detector?
  - id: GetDetectors
    intent: List detectors
    question: Which detectors have I created?
  - id: PutDetector
    intent: Create or update a detector
    question: How do I create a detector for an event type?
  phrasing_ops: 4
  slug: amazon-fraud-detector-detectors-api
- baseURL: https://frauddetector.amazonaws.com
  baseurl_source: declared
  description: Event schema definitions
  name: Amazon Fraud Detector Event Types API
  phrasing_intents:
  - id: DeleteEventType
    intent: Delete an event type
    question: Can I delete an event type that is still used in a detector?
  - id: GetEventTypes
    intent: List or get event types
    question: What event types are defined in my Fraud Detector?
  - id: PutEventType
    intent: Create or update an event type
    question: How do I define the variables and labels an event type uses?
  phrasing_ops: 3
  slug: amazon-fraud-detector-event-types-api
- baseURL: https://frauddetector.amazonaws.com
  baseurl_source: declared
  description: Fraud and legitimate transaction labels
  name: Amazon Fraud Detector Labels API
  phrasing_intents:
  - id: DeleteLabel
    intent: Delete a fraud label
    question: How do I remove a label from Fraud Detector?
  - id: GetLabels
    intent: List fraud labels
    question: What labels are defined in Fraud Detector?
  - id: PutLabel
    intent: Create or update a fraud label
    question: How do I define a new label for fraud detection?
  phrasing_ops: 3
  slug: amazon-fraud-detector-labels-api
- baseURL: https://frauddetector.amazonaws.com
  baseurl_source: declared
  description: ML model training and versioning
  name: Amazon Fraud Detector Models API
  phrasing_intents:
  - id: CreateModel
    intent: Create a model
    question: How do I create a model in Amazon Fraud Detector?
  - id: DeleteModel
    intent: Delete a model
    question: How do I delete a model?
  - id: GetModels
    intent: List models
    question: Which models exist in my Fraud Detector account?
  - id: UpdateModel
    intent: Update a model's description
    question: How do I change a model's description?
  phrasing_ops: 4
  slug: amazon-fraud-detector-models-api
- baseURL: https://frauddetector.amazonaws.com
  baseurl_source: declared
  description: Real-time fraud prediction
  name: Amazon Fraud Detector Predictions API
  phrasing_intents:
  - id: GetEventPrediction
    intent: Score a transaction for fraud
    question: Is a particular transaction likely to be fraudulent?
  phrasing_ops: 1
  slug: amazon-fraud-detector-predictions-api
- baseURL: https://frauddetector.amazonaws.com
  baseurl_source: declared
  description: Business logic rules for fraud decisions
  name: Amazon Fraud Detector Rules API
  phrasing_intents:
  - id: CreateRule
    intent: Create a rule for a detector
    question: How do I add a new rule to a detector?
  - id: DeleteRule
    intent: Delete a rule
    question: Can I delete a rule that a detector version still uses?
  - id: GetRules
    intent: List a detector's rules
    question: Which rules are defined for a detector?
  phrasing_ops: 3
  slug: amazon-fraud-detector-rules-api
- baseURL: https://frauddetector.amazonaws.com
  baseurl_source: declared
  description: Resource metadata labels
  name: Amazon Fraud Detector Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a resource
    question: Which tags are attached to a Fraud Detector resource?
  - id: TagResource
    intent: Tag a resource
    question: How do I tag a Fraud Detector resource?
  phrasing_ops: 2
  slug: amazon-fraud-detector-tags-api
- baseURL: https://frauddetector.amazonaws.com
  baseurl_source: declared
  description: The Fraud Detector Batch Import Job API from Amazon Fraud Detector — 4 operation(s) for fraud detector batch import job.
  name: Amazon Fraud Detector Fraud Detector Batch Import Job API
  phrasing_intents:
  - id: CancelBatchImportJob
    intent: Cancel a batch import job
    question: How do I stop a batch import job that's still running?
  - id: CreateBatchImportJob
    intent: Import batch data into Fraud Detector
    question: How do I import a large batch of event data into Fraud Detector?
  - id: DeleteBatchImportJob
    intent: Delete a batch import job record
    question: How do I remove the record of a batch import job?
  - id: GetBatchImportJobs
    intent: List or get batch import jobs
    question: Which batch import jobs have I run?
  phrasing_ops: 4
  slug: amazon-fraud-detector-batch-import-job-api
- baseURL: https://frauddetector.amazonaws.com
  baseurl_source: declared
  description: The Fraud Detector Batch Prediction Job API from Amazon Fraud Detector — 4 operation(s) for fraud detector batch prediction job.
  name: Amazon Fraud Detector Fraud Detector Batch Prediction Job API
  phrasing_intents:
  - id: CancelBatchPredictionJob
    intent: Cancel a batch prediction job
    question: How do I stop a batch prediction job that's still running?
  - id: CreateBatchPredictionJob
    intent: Run a batch prediction job
    question: How do I run a batch prediction on a large dataset stored in S3?
  - id: DeleteBatchPredictionJob
    intent: Delete a batch prediction job
    question: How do I delete a finished batch prediction job?
  - id: GetBatchPredictionJobs
    intent: List batch prediction jobs
    question: Which batch prediction jobs have I run?
  phrasing_ops: 4
  slug: amazon-fraud-detector-batch-prediction-job-api
- baseURL: https://frauddetector.amazonaws.com
  baseurl_source: declared
  description: The Fraud Detector Detector Version API from Amazon Fraud Detector — 4 operation(s) for fraud detector detector version.
  name: Amazon Fraud Detector Fraud Detector Detector Version API
  phrasing_intents:
  - id: CreateDetectorVersion
    intent: Create a detector version
    question: How do I create a new version of a detector with its own rules?
  - id: DeleteDetectorVersion
    intent: Delete a detector version
    question: Can I delete a detector version that is still active?
  - id: GetDetectorVersion
    intent: Get a detector version
    question: What models and rules are in a particular detector version?
  - id: UpdateDetectorVersion
    intent: Update a detector version
    question: Can I change the rules or models in an existing detector version?
  phrasing_ops: 4
  slug: amazon-fraud-detector-detector-version-api
- baseURL: https://frauddetector.amazonaws.com
  baseurl_source: declared
  description: The Fraud Detector Entity Type API from Amazon Fraud Detector — 3 operation(s) for fraud detector entity type.
  name: Amazon Fraud Detector Fraud Detector Entity Type API
  phrasing_intents:
  - id: DeleteEntityType
    intent: Delete an entity type
    question: Can I delete an entity type that is used in an event type?
  - id: GetEntityTypes
    intent: List entity types
    question: What entity types have I defined?
  - id: PutEntityType
    intent: Create or update an entity type
    question: How do I define a new entity type like customer or merchant?
  phrasing_ops: 3
  slug: amazon-fraud-detector-entity-type-api
- baseURL: https://frauddetector.amazonaws.com
  baseurl_source: declared
  description: The Fraud Detector Event API from Amazon Fraud Detector — 4 operation(s) for fraud detector event.
  name: Amazon Fraud Detector Fraud Detector Event API
  phrasing_intents:
  - id: DeleteEvent
    intent: Delete a stored event
    question: Can I permanently delete one event from Fraud Detector?
  - id: DeleteEventsByEventType
    intent: Delete all events of one event type
    question: How do I clear every event stored for one event type?
  - id: GetEvent
    intent: Look up a stored event
    question: What details are stored for a particular event?
  - id: SendEvent
    intent: Store events without generating predictions
    question: How do I upload historical events to Fraud Detector without triggering predictions?
  phrasing_ops: 4
  slug: amazon-fraud-detector-event-api
- baseURL: https://frauddetector.amazonaws.com
  baseurl_source: declared
  description: The Fraud Detector External Model API from Amazon Fraud Detector — 3 operation(s) for fraud detector external model.
  name: Amazon Fraud Detector Fraud Detector External Model API
  phrasing_intents:
  - id: DeleteExternalModel
    intent: Remove a SageMaker model from Fraud Detector
    question: How do I disconnect a SageMaker model from Fraud Detector?
  - id: GetExternalModels
    intent: List imported SageMaker models
    question: Which SageMaker models have I imported into Fraud Detector?
  - id: PutExternalModel
    intent: Create or update a SageMaker model endpoint
    question: How do I import a SageMaker model into Fraud Detector?
  phrasing_ops: 3
  slug: amazon-fraud-detector-external-model-api
- baseURL: https://frauddetector.amazonaws.com
  baseurl_source: declared
  description: The Fraud Detector List API from Amazon Fraud Detector — 3 operation(s) for fraud detector list.
  name: Amazon Fraud Detector Fraud Detector List API
  phrasing_intents:
  - id: CreateList
    intent: Create a list for a detector variable
    question: How do I create a list of values for a variable in my event dataset?
  - id: DeleteList
    intent: Delete a list
    question: Can I delete a list that is still used in a rule?
  - id: UpdateList
    intent: Update a list
    question: How do I add elements to an existing list?
  phrasing_ops: 3
  slug: amazon-fraud-detector-list-api
- baseURL: https://frauddetector.amazonaws.com
  baseurl_source: declared
  description: The Fraud Detector Model Version API from Amazon Fraud Detector — 5 operation(s) for fraud detector model version.
  name: Amazon Fraud Detector Fraud Detector Model Version API
  phrasing_intents:
  - id: CreateModelVersion
    intent: Create a model version from training data
    question: How do I train a new version of a custom model from my S3 training data?
  - id: DeleteModelVersion
    intent: Delete a model version
    question: Can I delete a model version that is still used by a detector version?
  - id: DescribeModelVersions
    intent: List model versions
    question: Which versions exist for my custom model?
  - id: GetModelVersion
    intent: Get a model version's details
    question: What training data and schema does a specific model version use?
  - id: UpdateModelVersion
    intent: Retrain a model version with new data
    question: How do I retrain an existing model version with updated training data?
  phrasing_ops: 5
  slug: amazon-fraud-detector-model-version-api
- baseURL: https://frauddetector.amazonaws.com
  baseurl_source: declared
  description: The Fraud Detector Operations API from Amazon Fraud Detector — 15 operation(s) for fraud detector operations.
  name: Amazon Fraud Detector Fraud Detector Operations API
  phrasing_intents:
  - id: GetDeleteEventsByEventTypeStatus
    intent: Check a batch event deletion
    question: Has my batch delete of events by event type finished?
  - id: ListEventPredictions
    intent: List past fraud predictions
    question: What fraud predictions have been made for a detector over a time range?
  - id: GetEventPredictionMetadata
    intent: Get a past fraud prediction
    question: What did a detector predict for a specific event at a given time?
  - id: GetKMSEncryptionKey
    intent: Get the KMS encryption key used for Fraud Detector
    question: Which KMS key is Fraud Detector using to encrypt content?
  - id: PutKMSEncryptionKey
    intent: Set the KMS key for encryption
    question: How do I encrypt detector content with my own KMS key?
  - id: GetListElements
    intent: List the items in a list
    question: What values are in one of my custom lists?
  - id: GetListsMetadata
    intent: List metadata for custom lists
    question: What metadata do I have for my custom lists?
  - id: TagResource
    intent: Tag a resource
    question: How do I tag a detector or model for cost tracking?
  phrasing_ops: 15
  slug: amazon-fraud-detector-operations-api
- baseURL: https://frauddetector.amazonaws.com
  baseurl_source: declared
  description: The Fraud Detector Outcome API from Amazon Fraud Detector — 3 operation(s) for fraud detector outcome.
  name: Amazon Fraud Detector Fraud Detector Outcome API
  phrasing_intents:
  - id: DeleteOutcome
    intent: Delete a custom outcome
    question: Can I delete an outcome that is still used in a rule version?
  - id: GetOutcomes
    intent: List custom outcomes
    question: What custom outcomes have I defined in Fraud Detector?
  - id: PutOutcome
    intent: Create or update a custom outcome
    question: How do I define a custom outcome like 'chargeback' or 'refund'?
  phrasing_ops: 3
  slug: amazon-fraud-detector-outcome-api
- baseURL: https://frauddetector.amazonaws.com
  baseurl_source: declared
  description: The Fraud Detector Variable API from Amazon Fraud Detector — 6 operation(s) for fraud detector variable.
  name: Amazon Fraud Detector Fraud Detector Variable API
  phrasing_intents:
  - id: BatchCreateVariable
    intent: Create several variables at once
    question: How do I create a batch of variables in one call?
  - id: BatchGetVariable
    intent: Look up several variables by name
    question: Can I fetch a list of variables by their names in one request?
  - id: CreateVariable
    intent: Create a variable
    question: How do I define a new variable for use in fraud rules?
  - id: DeleteVariable
    intent: Delete a variable
    question: How do I delete a variable I no longer use?
  - id: GetVariables
    intent: List or get a variable
    question: How do I list all my variables?
  - id: UpdateVariable
    intent: Update a variable
    question: How do I change a variable's default value?
  phrasing_ops: 6
  slug: amazon-fraud-detector-variable-api
arazzos:
- description: Create a DETECTORPL rule for a detector and read the detector's rules back to confirm it.
  name: Amazon Fraud Detector Author Rule
  slug: amazon-fraud-detector-author-rule-workflow
- description: Create fraud and legit labels, define an event type that uses them, then confirm the event type exists.
  name: Amazon Fraud Detector Bootstrap Event Type
  slug: amazon-fraud-detector-bootstrap-event-type-workflow
- description: Inspect a detector's rules and then delete the detector, branching when rules still block deletion.
  name: Amazon Fraud Detector Decommission Detector
  slug: amazon-fraud-detector-decommission-detector-workflow
- description: Define an event type, create a detector and a rule, then score a sample event against the detector.
  name: Amazon Fraud Detector Detector Pipeline
  slug: amazon-fraud-detector-detector-pipeline-workflow
- description: List models for an event type, then list detectors and tag a chosen detector with its model count.
  name: Amazon Fraud Detector Inventory Models and Detectors
  slug: amazon-fraud-detector-inventory-models-detectors-workflow
- description: Define an event type, create an ML model and a detector on top of it, then confirm the detector exists.
  name: Amazon Fraud Detector Provision Model and Detector
  slug: amazon-fraud-detector-provision-model-detector-workflow
- description: Score an event against a detector and branch on the returned model score to tag the detector accordingly.
  name: Amazon Fraud Detector Score Event and Tag
  slug: amazon-fraud-detector-score-event-and-tag-workflow
- description: Assign tags to a Fraud Detector resource and read its tags back to confirm they were applied.
  name: Amazon Fraud Detector Tag and Audit Resource
  slug: amazon-fraud-detector-tag-and-audit-resource-workflow
artifact_total: 148
collections:
- collection_type: postman
  name: Amazon Fraud Detector API
  slug: postman-amazon-fraud-detector
- collection_type: open
  name: Amazon Fraud Detector Detectors API
  slug: open-amazon-fraud-detector-detectors-api
- collection_type: open
  name: Amazon Fraud Detector Detectors Event Types API
  slug: open-amazon-fraud-detector-event-types-api
- collection_type: open
  name: Amazon Fraud Detector Detectors Labels API
  slug: open-amazon-fraud-detector-labels-api
- collection_type: open
  name: Amazon Fraud Detector Detectors Models API
  slug: open-amazon-fraud-detector-models-api
- collection_type: open
  name: Amazon Fraud Detector Detectors Predictions API
  slug: open-amazon-fraud-detector-predictions-api
- collection_type: open
  name: Amazon Fraud Detector Detectors Rules API
  slug: open-amazon-fraud-detector-rules-api
- collection_type: open
  name: Amazon Fraud Detector Detectors Tags API
  slug: open-amazon-fraud-detector-tags-api
- collection_type: open
  name: Amazon Fraud Detector API
  slug: open-amazon-fraud-detector
common:
- group: design
  href: https://artifacts.apis.io/amazon-fraud-detector/rules/amazon-fraud-detector-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-fraud-detector-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-fraud-detector/rules/amazon-fraud-detector-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-fraud-detector-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-fraud-detector/rules/amazon-fraud-detector-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-fraud-detector-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-fraud-detector/vocabulary/amazon-fraud-detector-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-fraud-detector-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-fraud-detector/data-model/amazon-fraud-detector-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-fraud-detector-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/frauddetector/latest/ug/what-is-frauddetector.html
- group: design
  href: https://artifacts.apis.io/amazon-fraud-detector/lifecycle/amazon-fraud-detector-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-fraud-detector-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-fraud-detector/errors/amazon-fraud-detector-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-fraud-detector-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-fraud-detector/conformance/amazon-fraud-detector-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-fraud-detector-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-fraud-detector/llms/amazon-fraud-detector-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-fraud-detector-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-fraud-detector/well-known/amazon-fraud-detector-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-fraud-detector-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-fraud-detector/well-known/amazon-fraud-detector-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-fraud-detector-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-fraud-detector/hosts/amazon-fraud-detector-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-fraud-detector-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-fraud-detector/vendors/amazon-fraud-detector-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-fraud-detector-vendors.yml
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
  url: https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/what-is-rds
- group: commercial
  href: https://artifacts.apis.io/amazon-fraud-detector/plans/amazon-fraud-detector-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-fraud-detector-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-fraud-detector/rate-limits/amazon-fraud-detector-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-fraud-detector-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-fraud-detector/finops/amazon-fraud-detector-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-fraud-detector-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-fraud-detector/capabilities/amazon-fraud-detector-capability-edges.yml
  title: Amazon Fraud Detector Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-fraud-detector-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/amazon-fraud-detector/agentic-access/amazon-fraud-detector-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-fraud-detector-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-fraud-detector/security/amazon-fraud-detector-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-fraud-detector-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-fraud-detector/security/amazon-fraud-detector-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-fraud-detector-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-fraud-detector/security/amazon-fraud-detector-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-fraud-detector-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-fraud-detector/authentication/amazon-fraud-detector-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-fraud-detector-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-fraud-detector/overview
- group: design
  href: https://artifacts.apis.io/amazon-fraud-detector/arazzo/amazon-fraud-detector-author-rule-workflow.yml
  title: Amazon Fraud Detector Author Rule
  type: Arazzo
  url: arazzo/amazon-fraud-detector-author-rule-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-fraud-detector/arazzo/amazon-fraud-detector-bootstrap-event-type-workflow.yml
  title: Amazon Fraud Detector Bootstrap Event Type
  type: Arazzo
  url: arazzo/amazon-fraud-detector-bootstrap-event-type-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-fraud-detector/arazzo/amazon-fraud-detector-decommission-detector-workflow.yml
  title: Amazon Fraud Detector Decommission Detector
  type: Arazzo
  url: arazzo/amazon-fraud-detector-decommission-detector-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-fraud-detector/arazzo/amazon-fraud-detector-detector-pipeline-workflow.yml
  title: Amazon Fraud Detector Detector Pipeline
  type: Arazzo
  url: arazzo/amazon-fraud-detector-detector-pipeline-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-fraud-detector/arazzo/amazon-fraud-detector-inventory-models-detectors-workflow.yml
  title: Amazon Fraud Detector Inventory Models and Detectors
  type: Arazzo
  url: arazzo/amazon-fraud-detector-inventory-models-detectors-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-fraud-detector/arazzo/amazon-fraud-detector-provision-model-detector-workflow.yml
  title: Amazon Fraud Detector Provision Model and Detector
  type: Arazzo
  url: arazzo/amazon-fraud-detector-provision-model-detector-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-fraud-detector/arazzo/amazon-fraud-detector-score-event-and-tag-workflow.yml
  title: Amazon Fraud Detector Score Event and Tag
  type: Arazzo
  url: arazzo/amazon-fraud-detector-score-event-and-tag-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-fraud-detector/arazzo/amazon-fraud-detector-tag-and-audit-resource-workflow.yml
  title: Amazon Fraud Detector Tag and Audit Resource
  type: Arazzo
  url: arazzo/amazon-fraud-detector-tag-and-audit-resource-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/fraud-detector/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/fraud-detector/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/frauddetector/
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
  url: https://console.aws.amazon.com/frauddetector/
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
  url: https://stackoverflow.com/questions/tagged/amazon-fraud-detector
- group: design
  href: https://artifacts.apis.io/amazon-fraud-detector/rules/amazon-fraud-detector-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-fraud-detector-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-fraud-detector/vocabulary/amazon-fraud-detector-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-fraud-detector-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/amazon-fraud-detector/json-ld/amazon-fraud-detector-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-fraud-detector-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-fraud-detector/terms/amazon-fraud-detector-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-fraud-detector-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-fraud-detector/privacy/amazon-fraud-detector-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-fraud-detector-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-fraud-detector/compliance/amazon-fraud-detector-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-fraud-detector-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-fraud-detector/eligibility/amazon-fraud-detector-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-fraud-detector-eligibility.yml
created: '2026-03-16'
description: Amazon Fraud Detector is a fully managed service that uses machine learning to identify potentially fraudulent activities and accurately distinguish between legitimate and high-risk transactions. It uses your data and the same technology that Amazon uses to protect its own business from fraud.
examples:
- key_count: 6
  name: Amazon Fraud Detector Detector Example
  slug: amazon-fraud-detector-detector-example
- key_count: 7
  name: Amazon Fraud Detector Event Type Example
  slug: amazon-fraud-detector-event-type-example
- key_count: 7
  name: Amazon Fraud Detector Model Example
  slug: amazon-fraud-detector-model-example
- key_count: 8
  name: Amazon Fraud Detector Rule Example
  slug: amazon-fraud-detector-rule-example
- key_count: 2
  name: Amazon Fraud Detector Tag Example
  slug: amazon-fraud-detector-tag-example
features:
- description: Automatically trains and deploys ML models using your historical transaction data without requiring ML expertise.
  name: No ML Expertise Required
- description: Returns fraud scores within milliseconds for integration into transaction approval flows.
  name: Real-Time Fraud Scoring
- description: Online Fraud Insights (OFI), Transaction Fraud Insights (TFI), and Account Takeover Insights (ATI) pre-trained model types.
  name: Pre-Built Models
- description: DETECTORPL rule language allows writing conditional logic using model scores and event variables.
  name: Rule Engine
- description: Variable importance scores explain which factors most influenced a fraud prediction.
  name: Model Explainability
- description: Uses Amazon fraud experience to provide immediate predictions even with limited historical data.
  name: Cold Start Protection
- description: Ingest historical labeled events to continuously improve model accuracy over time.
  name: Event Ingestion
finops:
- has_sources: true
  method: derived
  name: Amazon Fraud Detector Finops
  primary_unit: prediction
  service_category: ''
  slug: amazon-fraud-detector-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-fraud-detector.png
integrations:
- description: Store training datasets and export labeled event data to S3 for model training.
  name: Amazon S3
- description: Control access to detectors, models, and predictions using IAM roles and policies.
  name: AWS IAM
- description: Combine Fraud Detector with SageMaker for custom ML pipelines and model integration.
  name: Amazon SageMaker
- description: Monitor prediction volumes, model performance, and API error rates.
  name: Amazon CloudWatch
- description: Encrypt training data and model artifacts with customer-managed KMS keys.
  name: AWS KMS
- description: Route fraud detection outcomes to downstream systems for automated response workflows.
  name: Amazon EventBridge
- description: Send real-time fraud alert notifications to operations teams via SNS topics.
  name: Amazon SNS
json_schemas:
- name: BatchCreateVariableRequest
  property_count: 2
  slug: amazon-fraud-detector-batch-create-variable-request
- name: BatchGetVariableResult
  property_count: 2
  slug: amazon-fraud-detector-batch-get-variable-result
- name: CancelBatchImportJobRequest
  property_count: 1
  slug: amazon-fraud-detector-cancel-batch-import-job-request
- name: CancelBatchImportJobResult
  property_count: 0
  slug: amazon-fraud-detector-cancel-batch-import-job-result
- name: CancelBatchPredictionJobRequest
  property_count: 1
  slug: amazon-fraud-detector-cancel-batch-prediction-job-request
- name: CancelBatchPredictionJobResult
  property_count: 0
  slug: amazon-fraud-detector-cancel-batch-prediction-job-result
- name: CreateBatchImportJobRequest
  property_count: 6
  slug: amazon-fraud-detector-create-batch-import-job-request
- name: CreateBatchPredictionJobRequest
  property_count: 8
  slug: amazon-fraud-detector-create-batch-prediction-job-request
- name: CreateDetectorVersionRequest
  property_count: 7
  slug: amazon-fraud-detector-create-detector-version-request
- name: CreateDetectorVersionResult
  property_count: 3
  slug: amazon-fraud-detector-create-detector-version-result
- name: CreateListRequest
  property_count: 5
  slug: amazon-fraud-detector-create-list-request
- name: CreateListResult
  property_count: 0
  slug: amazon-fraud-detector-create-list-result
- name: CreateModelVersionRequest
  property_count: 7
  slug: amazon-fraud-detector-create-model-version-request
- name: CreateVariableRequest
  property_count: 7
  slug: amazon-fraud-detector-create-variable-request
- name: DeleteBatchImportJobRequest
  property_count: 1
  slug: amazon-fraud-detector-delete-batch-import-job-request
- name: DeleteBatchPredictionJobRequest
  property_count: 1
  slug: amazon-fraud-detector-delete-batch-prediction-job-request
- name: DeleteDetectorVersionRequest
  property_count: 2
  slug: amazon-fraud-detector-delete-detector-version-request
- name: DeleteEntityTypeRequest
  property_count: 1
  slug: amazon-fraud-detector-delete-entity-type-request
- name: DeleteEntityTypeResult
  property_count: 0
  slug: amazon-fraud-detector-delete-entity-type-result
- name: DeleteEventRequest
  property_count: 3
  slug: amazon-fraud-detector-delete-event-request
- name: DeleteEventsByEventTypeRequest
  property_count: 1
  slug: amazon-fraud-detector-delete-events-by-event-type-request
- name: DeleteEventsByEventTypeResult
  property_count: 2
  slug: amazon-fraud-detector-delete-events-by-event-type-result
- name: DeleteExternalModelRequest
  property_count: 1
  slug: amazon-fraud-detector-delete-external-model-request
- name: DeleteExternalModelResult
  property_count: 0
  slug: amazon-fraud-detector-delete-external-model-result
- name: DeleteListRequest
  property_count: 1
  slug: amazon-fraud-detector-delete-list-request
- name: DeleteListResult
  property_count: 0
  slug: amazon-fraud-detector-delete-list-result
- name: DeleteModelVersionRequest
  property_count: 3
  slug: amazon-fraud-detector-delete-model-version-request
- name: DeleteOutcomeRequest
  property_count: 1
  slug: amazon-fraud-detector-delete-outcome-request
- name: DescribeModelVersionsRequest
  property_count: 5
  slug: amazon-fraud-detector-describe-model-versions-request
- name: Detector
  property_count: 6
  slug: amazon-fraud-detector-detector
- name: EventType
  property_count: 7
  slug: amazon-fraud-detector-event-type
- name: GetBatchImportJobsRequest
  property_count: 3
  slug: amazon-fraud-detector-get-batch-import-jobs-request
- name: GetBatchImportJobsResult
  property_count: 2
  slug: amazon-fraud-detector-get-batch-import-jobs-result
- name: GetBatchPredictionJobsRequest
  property_count: 3
  slug: amazon-fraud-detector-get-batch-prediction-jobs-request
- name: GetBatchPredictionJobsResult
  property_count: 2
  slug: amazon-fraud-detector-get-batch-prediction-jobs-result
- name: GetDetectorVersionRequest
  property_count: 2
  slug: amazon-fraud-detector-get-detector-version-request
- name: GetDetectorVersionResult
  property_count: 11
  slug: amazon-fraud-detector-get-detector-version-result
- name: GetEntityTypesRequest
  property_count: 3
  slug: amazon-fraud-detector-get-entity-types-request
- name: GetEntityTypesResult
  property_count: 2
  slug: amazon-fraud-detector-get-entity-types-result
- name: GetEventPredictionMetadataRequest
  property_count: 5
  slug: amazon-fraud-detector-get-event-prediction-metadata-request
- name: GetEventPredictionMetadataResult
  property_count: 15
  slug: amazon-fraud-detector-get-event-prediction-metadata-result
- name: GetEventPredictionRequest
  property_count: 8
  slug: amazon-fraud-detector-get-event-prediction-request
- name: GetEventPredictionResult
  property_count: 3
  slug: amazon-fraud-detector-get-event-prediction-result
- name: GetEventRequest
  property_count: 2
  slug: amazon-fraud-detector-get-event-request
- name: GetEventResult
  property_count: 1
  slug: amazon-fraud-detector-get-event-result
- name: GetExternalModelsRequest
  property_count: 3
  slug: amazon-fraud-detector-get-external-models-request
- name: GetExternalModelsResult
  property_count: 2
  slug: amazon-fraud-detector-get-external-models-result
- name: GetModelVersionResult
  property_count: 9
  slug: amazon-fraud-detector-get-model-version-result
- name: GetOutcomesRequest
  property_count: 3
  slug: amazon-fraud-detector-get-outcomes-request
- name: GetOutcomesResult
  property_count: 2
  slug: amazon-fraud-detector-get-outcomes-result
- name: GetVariablesRequest
  property_count: 3
  slug: amazon-fraud-detector-get-variables-request
- name: GetVariablesResult
  property_count: 2
  slug: amazon-fraud-detector-get-variables-result
- name: ListEventPredictionsRequest
  property_count: 7
  slug: amazon-fraud-detector-list-event-predictions-request
- name: Model
  property_count: 7
  slug: amazon-fraud-detector-model
- name: PutEntityTypeRequest
  property_count: 3
  slug: amazon-fraud-detector-put-entity-type-request
- name: PutEntityTypeResult
  property_count: 0
  slug: amazon-fraud-detector-put-entity-type-result
- name: PutExternalModelRequest
  property_count: 7
  slug: amazon-fraud-detector-put-external-model-request
- name: PutExternalModelResult
  property_count: 0
  slug: amazon-fraud-detector-put-external-model-result
- name: PutOutcomeRequest
  property_count: 3
  slug: amazon-fraud-detector-put-outcome-request
- name: Rule
  property_count: 8
  slug: amazon-fraud-detector-rule
- name: SendEventRequest
  property_count: 7
  slug: amazon-fraud-detector-send-event-request
- name: Tag
  property_count: 2
  slug: amazon-fraud-detector-tag
- name: UpdateDetectorVersionRequest
  property_count: 7
  slug: amazon-fraud-detector-update-detector-version-request
- name: UpdateEventLabelRequest
  property_count: 4
  slug: amazon-fraud-detector-update-event-label-request
- name: UpdateListRequest
  property_count: 5
  slug: amazon-fraud-detector-update-list-request
- name: UpdateListResult
  property_count: 0
  slug: amazon-fraud-detector-update-list-result
- name: UpdateModelVersionRequest
  property_count: 6
  slug: amazon-fraud-detector-update-model-version-request
- name: UpdateModelVersionResult
  property_count: 4
  slug: amazon-fraud-detector-update-model-version-result
- name: UpdateModelVersionStatusRequest
  property_count: 4
  slug: amazon-fraud-detector-update-model-version-status-request
- name: UpdateRuleVersionRequest
  property_count: 6
  slug: amazon-fraud-detector-update-rule-version-request
- name: UpdateVariableRequest
  property_count: 4
  slug: amazon-fraud-detector-update-variable-request
json_structures:
- name: Amazon Fraud Detector Detector Structure
  property_count: 0
  slug: amazon-fraud-detector-detector-structure
- name: Amazon Fraud Detector Event Type Structure
  property_count: 0
  slug: amazon-fraud-detector-event-type-structure
- name: Amazon Fraud Detector Model Structure
  property_count: 0
  slug: amazon-fraud-detector-model-structure
- name: Amazon Fraud Detector Rule Structure
  property_count: 0
  slug: amazon-fraud-detector-rule-structure
- name: Amazon Fraud Detector Tag Structure
  property_count: 0
  slug: amazon-fraud-detector-tag-structure
jsonld:
- class_count: 5
  name: Amazon Fraud Detector Context
  property_count: 12
  slug: amazon-fraud-detector-context
layout: provider
modified: '2026-05-19'
name: Amazon Fraud Detector
nav: Providers
network: true
overview: 'Amazon Fraud Detector is listed with 18 APIs on the [APIs.io](https://apis.io/) network, including Detectors API, Event Types API, Labels API, and 15 more. Tagged areas include Amazon Web Services, Financial Services, Fraud Prevention, Machine Learning, and Security.


  The Amazon Fraud Detector catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Fraud Detector''s developer surface includes signup flow, getting-started guide, authentication, developer portal, documentation, support, engineering blog, and 51 more developer resources.'
plans:
- name: Amazon Fraud Detector Plans Pricing
  plan_count: 7
  slug: amazon-fraud-detector-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: Amazon Fraud Detector Rate Limits
  slug: amazon-fraud-detector-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Fraud Detector — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-fraud-detector-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Amazon Fraud Detector API Rules
  rule_count: 67
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 2
  slug: amazon-fraud-detector-rules
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Amazon Fraud Detector API Rules
  rule_count: 35
  severity_counts:
    error: 7
    hint: 0
    info: 3
    warn: 25
  slug: amazon-fraud-detector-spectral-rules
score:
  band: exemplar
  composite: 73.9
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
    base: 71.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.89
  coverage:
    artifact_dirs: 44
    catalog_earned: 87.0
    catalog_earned_first_party: 12.0
    catalog_gap: 28.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 31.8
    contract_quality: 85.2
    developer_ergonomics: 64.0
    discoverability: 91.1
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 73.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 18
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
screenshot: https://apis.io/screenshots/amazon-fraud-detector/amazon-fraud-detector-2026-06-20T171653.png
security:
- kind: authentication
  name: Amazon Fraud Detector Authentication
  slug: amazon-fraud-detector-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Fraud Detector Domain Security
  slug: amazon-fraud-detector-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Fraud Detector Vulnerability Disclosure
  slug: amazon-fraud-detector-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Fraud Detector Trust Center
  slug: amazon-fraud-detector-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-fraud-detector
tags:
- Amazon Web Services
- Financial Services
- Fraud Prevention
- Machine Learning
- Security
use_cases:
- description: Score credit card and payment transactions in real-time to block fraudulent purchases.
  name: Payment Fraud Detection
- description: Detect unauthorized login attempts and account compromise using behavioral signals.
  name: Account Takeover Prevention
- description: Identify fraudulent new account registrations at signup to prevent synthetic identity fraud.
  name: New Account Fraud
- description: Flag users abusing discount codes, referral bonuses, and promotional offers.
  name: Promotion Abuse Detection
- description: Reduce chargeback rates by blocking high-risk transactions before they complete.
  name: Chargeback Prevention
- description: Score insurance claims for fraudulent patterns in real-time during claim submission.
  name: Insurance Claims Fraud
website: https://aws.amazon.com/fraud-detector/
---
