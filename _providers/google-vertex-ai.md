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
    idempotency: documented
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
  score: 43.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 710
  human_in_the_loop: 4
  name: Google Vertex AI Agentic Access
  operation_count: 1144
  slug: google-vertex-ai-agentic-access
  summary_line: 1144 operations · 710 acting · 4 human-in-the-loop
api_count: 28
apis:
- baseURL: https://us-central1-aiplatform.googleapis.com/v1
  baseurl_source: declared
  description: Manage training datasets
  name: Google Vertex AI Datasets API
  phrasing_intents:
  - id: aiplatform.datasets.create
    intent: Create a dataset
    question: How do I create a new dataset for training an agent?
  - id: aiplatform.datasets.list
    intent: List datasets in a location
    question: Which datasets exist in a given Vertex AI location?
  - id: aiplatform.datasets.get
    intent: Get a dataset
    question: What are the details of one dataset?
  - id: aiplatform.datasets.patch
    intent: Update a dataset
    question: Can I rename an existing dataset?
  - id: aiplatform.datasets.delete
    intent: Delete a dataset
    question: How do I delete a dataset I no longer need?
  - id: aiplatform.datasets.annotationSpecs.operations.wait
    intent: Wait for an annotation spec operation
    question: How do I wait for a long-running operation on an annotation spec to finish?
  - id: aiplatform.datasets.annotationSpecs.operations.get
    intent: Get an annotation spec operation
    question: What is the current state of an annotation spec operation?
  - id: aiplatform.datasets.annotationSpecs.operations.delete
    intent: Delete an annotation spec operation
    question: How do I clean up an old annotation spec operation?
  phrasing_ops: 36
  slug: google-vertex-ai-datasets-api
- baseURL: https://us-central1-aiplatform.googleapis.com/v1
  baseurl_source: declared
  description: Manage prediction endpoints
  name: Google Vertex AI Endpoints API
  phrasing_intents:
  - id: aiplatform.endpoints.predict
    intent: Make a synchronous prediction on an endpoint
    question: How do I send text to a deployed endpoint and get a prediction back right away?
  - id: aiplatform.endpoints.countTokens
    intent: Count tokens in text on an endpoint
    question: How many tokens would a given piece of text take up on my endpoint?
  - id: aiplatform.endpoints.streamGenerateContent
    intent: Stream content generation from an endpoint
    question: Can I stream a model's response back piece by piece from an endpoint?
  - id: aiplatform.endpoints.fetchPredictOperation
    intent: Fetch an asynchronous prediction operation
    question: How do I poll the result of a long-running prediction I started earlier?
  - id: aiplatform.endpoints.computeTokens
    intent: Compute tokens for text on an endpoint
    question: Can I get a list of the tokens a model would split a text into?
  - id: aiplatform.endpoints.generateContent
    intent: Generate content from an endpoint
    question: How do I get an endpoint to generate a long-form answer from a prompt?
  - id: aiplatform.endpoints.predictLongRunning
    intent: Start a long-running prediction
    question: Can I send a large batch of predictions to an endpoint and get the results later?
  - id: aiplatform.endpoints.operations.list
    intent: List operations on an endpoint
    question: Which long-running operations are in progress on my endpoint?
  phrasing_ops: 13
  slug: google-vertex-ai-endpoints-api
- baseURL: https://us-central1-aiplatform.googleapis.com/v1
  baseurl_source: declared
  description: Manage ML models
  name: Google Vertex AI Models API
  phrasing_intents:
  - id: aiplatform.models.operations.list
    intent: List long-running operations on a model
    question: Which long-running operations are running on a model?
  - id: aiplatform.models.operations.delete
    intent: Delete a long-running operation on a model
    question: Can I delete a long-running operation on a model?
  - id: aiplatform.models.operations.get
    intent: Get a long-running operation on a model
    question: What is the current state of a long-running operation on a model?
  - id: aiplatform.models.operations.cancel
    intent: Cancel a long-running operation on a model
    question: Can I cancel a long-running operation on a model?
  - id: aiplatform.models.operations.wait
    intent: Wait for a long-running operation on a model
    question: How do I wait until a long-running operation on a model finishes?
  - id: aiplatform.models.evaluations.operations.get
    intent: Get an evaluation operation
    question: How do I check the status of a long-running operation on an evaluation?
  - id: aiplatform.models.evaluations.operations.delete
    intent: Delete an evaluation operation
    question: Can I remove an operation record from an evaluation?
  - id: aiplatform.models.evaluations.operations.cancel
    intent: Cancel an evaluation operation
    question: Can I cancel a long-running operation on an evaluation?
  phrasing_ops: 10
  slug: google-vertex-ai-models-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The Vertex Ai Featurestores API from Google Vertex AI — 12 operation(s) for vertex ai featurestores.
  name: Google Vertex AI Vertex Ai Featurestores API
  phrasing_intents:
  - id: aiplatform.featurestores.operations.delete
    intent: Delete a featurestore operation
    question: How do I clear a finished long-running operation on a featurestore?
  - id: aiplatform.featurestores.operations.get
    intent: Get a featurestore operation
    question: How do I check the status of a long-running operation on a featurestore?
  - id: aiplatform.featurestores.operations.cancel
    intent: Cancel a featurestore operation
    question: How do I cancel a long-running operation on a featurestore?
  - id: aiplatform.featurestores.operations.wait
    intent: Wait for a featurestore operation to finish
    question: How do I wait for a featurestore operation to complete?
  - id: aiplatform.featurestores.operations.list
    intent: List operations on a featurestore
    question: Which long-running operations are running on my featurestore?
  - id: aiplatform.featurestores.entityTypes.operations.wait
    intent: Wait for an entity type operation
    question: How do I wait for an operation on a featurestore entity type?
  - id: aiplatform.featurestores.entityTypes.operations.get
    intent: Get an entity type operation
    question: How do I check the status of an operation on a featurestore entity type?
  - id: aiplatform.featurestores.entityTypes.operations.delete
    intent: Delete an entity type operation
    question: How do I remove a finished operation on a featurestore entity type?
  phrasing_ops: 15
  slug: google-vertex-ai-featurestores-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The Vertex Ai Indexes API from Google Vertex AI — 4 operation(s) for vertex ai indexes.
  name: Google Vertex AI Vertex Ai Indexes API
  phrasing_intents:
  - id: aiplatform.indexes.operations.wait
    intent: Wait for an index operation to finish
    question: How do I wait for a long-running operation on an index to complete?
  - id: aiplatform.indexes.operations.get
    intent: Get an index operation
    question: What is the current state of an operation on an index?
  - id: aiplatform.indexes.operations.delete
    intent: Delete an index operation
    question: How do I clean up an old operation record on an index?
  - id: aiplatform.indexes.operations.list
    intent: List operations on an index
    question: Which operations have run on an index?
  - id: aiplatform.indexes.operations.cancel
    intent: Cancel an index operation
    question: How do I cancel a long-running operation on an index?
  phrasing_ops: 5
  slug: google-vertex-ai-indexes-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The Vertex Ai Interactions API from Google Vertex AI — 3 operation(s) for vertex ai interactions.
  name: Google Vertex AI Vertex Ai Interactions API
  phrasing_intents:
  - id: aiplatform.interactions.getStream
    intent: Stream an interaction's events
    question: How do I stream the events of an interaction as they arrive?
  - id: aiplatform.interactions.getPoll
    intent: Poll an interaction's current state
    question: What is the current state of an interaction?
  - id: aiplatform.interactions.cancel
    intent: Cancel an interaction
    question: How do I cancel an interaction that is still running?
  phrasing_ops: 3
  slug: google-vertex-ai-interactions-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The Vertex Ai Media API from Google Vertex AI — 1 operation(s) for vertex ai media.
  name: Google Vertex AI Vertex Ai Media API
  phrasing_intents:
  - id: aiplatform.media.upload
    intent: Upload a media file to a RAG corpus
    question: How do I upload a video or audio file into a RAG corpus for retrieval?
  phrasing_ops: 1
  slug: google-vertex-ai-media-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The Vertex Ai Operations API from Google Vertex AI — 4 operation(s) for vertex ai operations.
  name: Google Vertex AI Vertex Ai Operations API
  phrasing_intents:
  - id: aiplatform.operations.wait
    intent: Wait for a long-running operation to complete
    question: How do I wait for a long-running operation to finish?
  - id: aiplatform.operations.list
    intent: List long-running operations
    question: Which long-running operations are in progress?
  - id: aiplatform.operations.delete
    intent: Delete a long-running operation
    question: How do I delete an operation I'm no longer interested in?
  - id: aiplatform.operations.get
    intent: Get a long-running operation
    question: What is the current state of a long-running operation?
  - id: aiplatform.operations.cancel
    intent: Cancel a long-running operation
    question: How do I cancel a long-running operation?
  phrasing_ops: 5
  slug: google-vertex-ai-operations-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The Vertex Ai Projects API from Google Vertex AI — 574 operation(s) for vertex ai projects.
  name: Google Vertex AI Vertex Ai Projects API
  slug: google-vertex-ai-projects-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The Vertex Ai Publishers API from Google Vertex AI — 8 operation(s) for vertex ai publishers.
  name: Google Vertex AI Vertex Ai Publishers API
  phrasing_intents:
  - id: aiplatform.publishers.models.fetchPredictOperation
    intent: Fetch an asynchronous prediction operation
    question: How do I check the status of a long-running online prediction I started?
  - id: aiplatform.publishers.models.predictLongRunning
    intent: Run a long-running prediction on a model
    question: How do I send a large batch of instances to a model and get the results later?
  - id: aiplatform.publishers.models.get
    intent: Get a publisher model
    question: What details are available for a model in the Model Garden?
  - id: aiplatform.publishers.models.streamGenerateContent
    intent: Stream content generation with a model
    question: How do I stream a long-form response from a multimodal model?
  - id: aiplatform.publishers.models.countTokens
    intent: Count the tokens a prompt would use
    question: How many tokens would my prompt use on a given model?
  - id: aiplatform.publishers.models.computeTokens
    intent: List the individual tokens for input text
    question: What tokens would a model split my text into?
  - id: aiplatform.publishers.models.predict
    intent: Make a prediction with a model
    question: How do I get a model to predict on a single instance?
  - id: aiplatform.publishers.models.generateContent
    intent: Generate content with a model
    question: How do I generate text with a multimodal model?
  phrasing_ops: 8
  slug: google-vertex-ai-publishers-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The Vertex Ai Schedules API from Google Vertex AI — 4 operation(s) for vertex ai schedules.
  name: Google Vertex AI Vertex Ai Schedules API
  phrasing_intents:
  - id: aiplatform.schedules.operations.get
    intent: Get the latest state of a schedule operation
    question: How do I check the current state of a long-running operation on a schedule?
  - id: aiplatform.schedules.operations.delete
    intent: Delete a schedule operation
    question: How do I delete a long-running operation on a schedule?
  - id: aiplatform.schedules.operations.list
    intent: List operations on a schedule
    question: Which long-running operations are running on a schedule?
  - id: aiplatform.schedules.operations.cancel
    intent: Cancel a schedule operation
    question: How do I cancel a long-running operation on a schedule?
  - id: aiplatform.schedules.operations.wait
    intent: Wait for a schedule operation to complete
    question: How do I wait until a long-running operation on a schedule finishes?
  phrasing_ops: 5
  slug: google-vertex-ai-schedules-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The Vertex Ai Skills API from Google Vertex AI — 4 operation(s) for vertex ai skills.
  name: Google Vertex AI Vertex Ai Skills API
  phrasing_intents:
  - id: aiplatform.skills.operations.list
    intent: List long-running operations on a skill
    question: Which long-running operations are in progress on my Agent Platform skill?
  - id: aiplatform.skills.operations.get
    intent: Get a long-running operation on a skill
    question: What state is a long-running operation on my skill in?
  - id: aiplatform.skills.operations.delete
    intent: Delete a long-running operation on a skill
    question: How do I clear a finished long-running operation from a skill?
  - id: aiplatform.skills.operations.cancel
    intent: Cancel a long-running operation on a skill
    question: Can I cancel a long-running operation on my Agent Platform skill?
  - id: aiplatform.skills.operations.wait
    intent: Wait for a long-running operation on a skill
    question: How do I wait for a long-running operation on my skill to finish?
  phrasing_ops: 5
  slug: google-vertex-ai-skills-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The Vertex Ai Studies API from Google Vertex AI — 8 operation(s) for vertex ai studies.
  name: Google Vertex AI Vertex Ai Studies API
  phrasing_intents:
  - id: aiplatform.studies.operations.get
    intent: Get a hyperparameter tuning study operation
    question: Has my hyperparameter tuning study finished?
  - id: aiplatform.studies.operations.delete
    intent: Delete a hyperparameter tuning study operation
    question: How do I clean up a hyperparameter tuning study operation I no longer care about?
  - id: aiplatform.studies.operations.cancel
    intent: Cancel a hyperparameter tuning study operation
    question: Can I stop a hyperparameter tuning study that is still running?
  - id: aiplatform.studies.operations.list
    intent: List hyperparameter tuning study operations
    question: Which operations belong to a hyperparameter tuning study?
  - id: aiplatform.studies.operations.wait
    intent: Wait for a hyperparameter tuning study operation
    question: How do I wait for a hyperparameter tuning study to finish?
  - id: aiplatform.studies.trials.operations.get
    intent: Get a hyperparameter tuning trial operation
    question: Has a particular trial of my hyperparameter tuning study finished?
  - id: aiplatform.studies.trials.operations.delete
    intent: Delete a hyperparameter tuning trial operation
    question: How do I clean up a hyperparameter tuning trial operation?
  - id: aiplatform.studies.trials.operations.list
    intent: List hyperparameter tuning trial operations
    question: Which operations belong to a hyperparameter tuning trial?
  phrasing_ops: 10
  slug: google-vertex-ai-studies-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The Vertex Ai Tensorboards API from Google Vertex AI — 16 operation(s) for vertex ai tensorboards.
  name: Google Vertex AI Vertex Ai Tensorboards API
  phrasing_intents:
  - id: aiplatform.tensorboards.experiments.operations.list
    intent: List long-running operations on a tensorboard experiment
    question: Which long-running operations are running on a particular tensorboard experiment?
  - id: aiplatform.tensorboards.experiments.operations.get
    intent: Get a tensorboard experiment operation
    question: Has a long-running operation on my tensorboard experiment finished?
  - id: aiplatform.tensorboards.experiments.operations.delete
    intent: Delete a tensorboard experiment operation
    question: Can I delete an operation on a tensorboard experiment so it stops being tracked?
  - id: aiplatform.tensorboards.experiments.operations.cancel
    intent: Cancel a tensorboard experiment operation
    question: Can I cancel a long-running operation on a tensorboard experiment?
  - id: aiplatform.tensorboards.experiments.operations.wait
    intent: Wait for a tensorboard experiment operation
    question: How do I wait until a long-running operation on a tensorboard experiment finishes?
  - id: aiplatform.tensorboards.experiments.runs.operations.delete
    intent: Delete a long-running run operation
    question: How do I remove an operation record on a run?
  - id: aiplatform.tensorboards.experiments.runs.operations.get
    intent: Check a long-running run operation
    question: How do I check whether an operation on a run has finished?
  - id: aiplatform.tensorboards.experiments.runs.operations.cancel
    intent: Cancel a long-running run operation
    question: How do I cancel an operation on a run that is still in progress?
  phrasing_ops: 20
  slug: google-vertex-ai-tensorboards-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The BatchPredictionJobs API from Google Vertex AI — 2 operation(s) for batchpredictionjobs.
  name: Google Vertex AI Batch Prediction Jobs API
  phrasing_intents:
  - id: aiplatform.batchPredictionJobs.create
    intent: Start a batch prediction job
    question: How do I run a batch prediction on a large dataset?
  - id: aiplatform.batchPredictionJobs.list
    intent: List batch prediction jobs
    question: Which batch prediction jobs have I run in Vertex AI?
  - id: aiplatform.batchPredictionJobs.get
    intent: Get a batch prediction job
    question: What state is one of my batch prediction jobs in?
  phrasing_ops: 3
  slug: google-vertex-ai-batchpredictionjobs-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The CustomJobs API from Google Vertex AI — 4 operation(s) for customjobs.
  name: Google Vertex AI Custom Jobs API
  phrasing_intents:
  - id: aiplatform.customJobs.operations.delete
    intent: Delete a custom job operation
    question: Can I delete a custom job operation record so it's no longer tracked?
  - id: aiplatform.customJobs.operations.get
    intent: Get a custom job operation
    question: How do I check the latest state of a long-running custom job operation?
  - id: aiplatform.customJobs.operations.cancel
    intent: Cancel a custom job operation
    question: How do I cancel a custom job that is still running?
  - id: aiplatform.customJobs.operations.list
    intent: List operations on a custom job
    question: Which operations have been run on a custom job?
  - id: aiplatform.customJobs.operations.wait
    intent: Wait for a custom job operation to finish
    question: How do I wait until a custom job operation completes?
  phrasing_ops: 5
  slug: google-vertex-ai-customjobs-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The DataLabelingJobs API from Google Vertex AI — 4 operation(s) for datalabelingjobs.
  name: Google Vertex AI Data Labeling Jobs API
  phrasing_intents:
  - id: aiplatform.dataLabelingJobs.operations.wait
    intent: Wait for a data labeling job operation
    question: How do I wait for a data labeling job operation to finish?
  - id: aiplatform.dataLabelingJobs.operations.get
    intent: Get a data labeling job operation
    question: What is the current state of a data labeling job operation?
  - id: aiplatform.dataLabelingJobs.operations.delete
    intent: Delete a data labeling job operation
    question: How do I delete a data labeling job operation?
  - id: aiplatform.dataLabelingJobs.operations.list
    intent: List operations on a data labeling job
    question: Which operations are running on a data labeling job?
  - id: aiplatform.dataLabelingJobs.operations.cancel
    intent: Cancel a data labeling job operation
    question: How do I cancel a data labeling job operation?
  phrasing_ops: 5
  slug: google-vertex-ai-datalabelingjobs-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The DeploymentResourcePools API from Google Vertex AI — 4 operation(s) for deploymentresourcepools.
  name: Google Vertex AI Deployment Resource Pools API
  phrasing_intents:
  - id: aiplatform.deploymentResourcePools.operations.list
    intent: List long-running operations on a deployment resource pool
    question: Which long-running operations have been run on my deployment resource pool?
  - id: aiplatform.deploymentResourcePools.operations.delete
    intent: Delete a long-running operation
    question: How do I clean up a completed long-running operation on a deployment resource pool?
  - id: aiplatform.deploymentResourcePools.operations.get
    intent: Get a long-running operation on a deployment resource pool
    question: Has my long-running operation on the deployment resource pool finished?
  - id: aiplatform.deploymentResourcePools.operations.cancel
    intent: Cancel a long-running operation
    question: Can I cancel a long-running operation on a deployment resource pool?
  - id: aiplatform.deploymentResourcePools.operations.wait
    intent: Wait for a long-running operation to finish
    question: How do I wait for a long-running operation on a deployment resource pool to complete?
  phrasing_ops: 5
  slug: google-vertex-ai-deploymentresourcepools-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The FeatureGroups API from Google Vertex AI — 4 operation(s) for featuregroups.
  name: Google Vertex AI Feature Groups API
  phrasing_intents:
  - id: aiplatform.featureGroups.operations.delete
    intent: Delete a feature group operation
    question: How do I clean up an old operation record on a feature group?
  - id: aiplatform.featureGroups.operations.get
    intent: Get a feature group operation
    question: How do I check the status of a long-running operation on a feature group?
  - id: aiplatform.featureGroups.operations.listWait
    intent: Wait on a feature group long-running operation (GET)
    question: How do I check whether a long-running operation on a feature group has finished?
  - id: aiplatform.featureGroups.operations.wait
    intent: Wait on a feature group long-running operation (POST)
    question: Can I POST a request to wait on a feature group operation with a timeout?
  - id: aiplatform.featureGroups.features.operations.delete
    intent: Delete a feature long-running operation
    question: How do I clean up a long-running operation for a single feature?
  - id: aiplatform.featureGroups.features.operations.get
    intent: Get a feature operation
    question: How do I check the status of an operation on a single feature?
  - id: aiplatform.featureGroups.features.operations.listWait
    intent: List feature operations matching a filter
    question: Can I list feature-level operations with a filter and page through the results?
  - id: aiplatform.featureGroups.features.operations.wait
    intent: Block until a feature operation finishes or times out
    question: Can I make a blocking call that waits for a single feature's long-running operation to finish, with a timeout?
  phrasing_ops: 8
  slug: google-vertex-ai-featuregroups-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The FeatureOnlineStores API from Google Vertex AI — 4 operation(s) for featureonlinestores.
  name: Google Vertex AI Feature Online Stores API
  phrasing_intents:
  - id: aiplatform.featureOnlineStores.operations.wait
    intent: Wait for an operation on a feature online store
    question: How do I wait for a long-running operation on a feature online store to finish?
  - id: aiplatform.featureOnlineStores.operations.listWait
    intent: List operations on a feature online store
    question: Which operations are running on my feature online store?
  - id: aiplatform.featureOnlineStores.operations.get
    intent: Get an operation on a feature online store
    question: What is the current state of a long-running operation on my feature online store?
  - id: aiplatform.featureOnlineStores.operations.delete
    intent: Delete an operation on a feature online store
    question: How do I clean up an old operation record on a feature online store?
  - id: aiplatform.featureOnlineStores.featureViews.operations.delete
    intent: Delete an operation on a feature view
    question: How do I remove an operation record for a feature view?
  - id: aiplatform.featureOnlineStores.featureViews.operations.get
    intent: Get an operation on a feature view
    question: What is the status of a long-running operation on a feature view?
  - id: aiplatform.featureOnlineStores.featureViews.operations.listWait
    intent: List operations on a feature view
    question: Which operations are running on a specific feature view?
  - id: aiplatform.featureOnlineStores.featureViews.operations.wait
    intent: Wait for an operation on a feature view
    question: How do I wait for a long-running operation on a feature view to finish?
  phrasing_ops: 8
  slug: google-vertex-ai-featureonlinestores-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The HyperparameterTuningJobs API from Google Vertex AI — 4 operation(s) for hyperparametertuningjobs.
  name: Google Vertex AI Hyperparameter Tuning Jobs API
  phrasing_intents:
  - id: aiplatform.hyperparameterTuningJobs.operations.wait
    intent: Wait for a hyperparameter tuning job operation
    question: How do I wait for a hyperparameter tuning job operation to finish?
  - id: aiplatform.hyperparameterTuningJobs.operations.list
    intent: List operations on a hyperparameter tuning job
    question: What operations have run on a hyperparameter tuning job?
  - id: aiplatform.hyperparameterTuningJobs.operations.delete
    intent: Delete a hyperparameter tuning job operation
    question: How do I delete an operation record from a hyperparameter tuning job?
  - id: aiplatform.hyperparameterTuningJobs.operations.get
    intent: Get a hyperparameter tuning job operation
    question: How do I check the latest state of a hyperparameter tuning job operation?
  - id: aiplatform.hyperparameterTuningJobs.operations.cancel
    intent: Cancel a hyperparameter tuning job operation
    question: How do I cancel a hyperparameter tuning job that is still running?
  phrasing_ops: 5
  slug: google-vertex-ai-hyperparametertuningjobs-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The IndexEndpoints API from Google Vertex AI — 4 operation(s) for indexendpoints.
  name: Google Vertex AI Index Endpoints API
  phrasing_intents:
  - id: aiplatform.indexEndpoints.operations.delete
    intent: Delete a long-running operation
    question: How do I delete a long-running operation record from an index endpoint?
  - id: aiplatform.indexEndpoints.operations.get
    intent: Get a long-running operation
    question: How do I check the status of a long-running operation on an index endpoint?
  - id: aiplatform.indexEndpoints.operations.cancel
    intent: Cancel a long-running operation
    question: How do I cancel a long-running operation on an index endpoint?
  - id: aiplatform.indexEndpoints.operations.list
    intent: List long-running operations
    question: Which long-running operations are running on an index endpoint?
  - id: aiplatform.indexEndpoints.operations.wait
    intent: Wait for an operation to finish
    question: How do I wait until a long-running operation completes?
  phrasing_ops: 5
  slug: google-vertex-ai-indexendpoints-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The MemoryBanks API from Google Vertex AI — 8 operation(s) for memorybanks.
  name: Google Vertex AI Memory Banks API
  phrasing_intents:
  - id: aiplatform.memoryBanks.operations.get
    intent: Check a long-running operation on a memory bank
    question: Has the long-running operation on my memory bank finished yet?
  - id: aiplatform.memoryBanks.operations.delete
    intent: Delete a long-running operation on a memory bank
    question: Can I delete a long-running operation on a memory bank without cancelling it?
  - id: aiplatform.memoryBanks.operations.cancel
    intent: Cancel a long-running operation on a memory bank
    question: Can I cancel a long-running operation on a memory bank?
  - id: aiplatform.memoryBanks.operations.list
    intent: List long-running operations on a memory bank
    question: Which operations belong to a memory bank?
  - id: aiplatform.memoryBanks.operations.wait
    intent: Wait for a long-running operation on a memory bank
    question: How long will I have to wait for a memory bank operation to finish?
  - id: aiplatform.memoryBanks.memories.operations.delete
    intent: Delete a long-running memory operation
    question: Can I delete a long-running operation on a memory?
  - id: aiplatform.memoryBanks.memories.operations.get
    intent: Get a long-running operation on a memory
    question: Has a long-running operation on my memory finished?
  - id: aiplatform.memoryBanks.memories.operations.cancel
    intent: Cancel a long-running memory operation
    question: How do I stop a long-running operation on a memory I created?
  phrasing_ops: 10
  slug: google-vertex-ai-memorybanks-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The MetadataStores API from Google Vertex AI — 16 operation(s) for metadatastores.
  name: Google Vertex AI Metadata Stores API
  phrasing_intents:
  - id: aiplatform.metadataStores.contexts.operations.wait
    intent: Wait on a context-level operation
    question: How do I wait for a long-running operation on a context to finish?
  - id: aiplatform.metadataStores.contexts.operations.list
    intent: List operations on a context
    question: What long-running operations are running on a context?
  - id: aiplatform.metadataStores.contexts.operations.delete
    intent: Delete a context operation
    question: How do I clear a finished long-running operation on a context?
  - id: aiplatform.metadataStores.contexts.operations.get
    intent: Get a context operation
    question: What is the current state of a long-running operation on a context?
  - id: aiplatform.metadataStores.contexts.operations.cancel
    intent: Cancel a context operation
    question: Can I stop a long-running operation on a context?
  - id: aiplatform.metadataStores.artifacts.operations.delete
    intent: Delete an artifact operation
    question: How do I remove a finished long-running operation on an artifact?
  - id: aiplatform.metadataStores.artifacts.operations.get
    intent: Get an artifact operation
    question: What is the status of a long-running operation on an artifact?
  - id: aiplatform.metadataStores.artifacts.operations.cancel
    intent: Cancel an artifact operation
    question: Can I stop a long-running operation on an artifact?
  phrasing_ops: 20
  slug: google-vertex-ai-metadatastores-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The MigratableResources API from Google Vertex AI — 4 operation(s) for migratableresources.
  name: Google Vertex AI Migratable Resources API
  phrasing_intents:
  - id: aiplatform.migratableResources.operations.wait
    intent: Wait for a migration operation to finish
    question: How do I wait for a long-running migration operation to complete?
  - id: aiplatform.migratableResources.operations.get
    intent: Get a migration operation's status
    question: What is the current state of a long-running migration operation?
  - id: aiplatform.migratableResources.operations.delete
    intent: Delete a migration operation record
    question: How do I remove the record of a finished migration operation?
  - id: aiplatform.migratableResources.operations.cancel
    intent: Cancel a migration operation
    question: How do I cancel a long-running migration operation?
  - id: aiplatform.migratableResources.operations.list
    intent: List migration operations
    question: Which operations are running on a migratable resource?
  phrasing_ops: 5
  slug: google-vertex-ai-migratableresources-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The ModelDeploymentMonitoringJobs API from Google Vertex AI — 4 operation(s) for modeldeploymentmonitoringjobs.
  name: Google Vertex AI Model Deployment Monitoring Jobs API
  phrasing_intents:
  - id: aiplatform.modelDeploymentMonitoringJobs.operations.delete
    intent: Delete a model monitoring job operation
    question: Can I delete an operation record from a model monitoring job?
  - id: aiplatform.modelDeploymentMonitoringJobs.operations.get
    intent: Check a model monitoring job operation
    question: Has my model deployment monitoring job operation finished?
  - id: aiplatform.modelDeploymentMonitoringJobs.operations.cancel
    intent: Cancel a model monitoring job operation
    question: Can I cancel a long-running operation on a model deployment monitoring job?
  - id: aiplatform.modelDeploymentMonitoringJobs.operations.wait
    intent: Wait for a model monitoring job operation
    question: How do I wait until a model deployment monitoring job operation completes?
  - id: aiplatform.modelDeploymentMonitoringJobs.operations.list
    intent: List operations on a model monitoring job
    question: Which operations belong to a model deployment monitoring job?
  phrasing_ops: 5
  slug: google-vertex-ai-modeldeploymentmonitoringjobs-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The NotebookExecutionJobs API from Google Vertex AI — 4 operation(s) for notebookexecutionjobs.
  name: Google Vertex AI Notebook Execution Jobs API
  phrasing_intents:
  - id: aiplatform.notebookExecutionJobs.operations.wait
    intent: Wait for a notebook execution job operation
    question: How do I wait for a notebook execution job operation to finish?
  - id: aiplatform.notebookExecutionJobs.operations.get
    intent: Get a notebook execution job operation
    question: How do I check the current state of a notebook execution job operation?
  - id: aiplatform.notebookExecutionJobs.operations.delete
    intent: Delete a notebook execution job operation
    question: How do I delete a notebook execution job operation?
  - id: aiplatform.notebookExecutionJobs.operations.list
    intent: List operations of a notebook execution job
    question: Which operations have been run on a notebook execution job?
  - id: aiplatform.notebookExecutionJobs.operations.cancel
    intent: Cancel a notebook execution job operation
    question: How do I cancel a notebook execution job that is still running?
  phrasing_ops: 5
  slug: google-vertex-ai-notebookexecutionjobs-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The NotebookRuntimes API from Google Vertex AI — 4 operation(s) for notebookruntimes.
  name: Google Vertex AI Notebook Runtimes API
  phrasing_intents:
  - id: aiplatform.notebookRuntimes.operations.get
    intent: Get a notebook runtime operation
    question: How do I check the status of a long-running operation on a notebook runtime?
  - id: aiplatform.notebookRuntimes.operations.delete
    intent: Delete a notebook runtime operation
    question: Can I delete a notebook runtime operation record I no longer care about?
  - id: aiplatform.notebookRuntimes.operations.cancel
    intent: Cancel a notebook runtime operation
    question: How do I cancel a long-running operation on a notebook runtime?
  - id: aiplatform.notebookRuntimes.operations.list
    intent: List operations on a notebook runtime
    question: Which long-running operations have been run on a notebook runtime?
  - id: aiplatform.notebookRuntimes.operations.wait
    intent: Wait for a notebook runtime operation to finish
    question: How do I wait until a notebook runtime operation completes?
  phrasing_ops: 5
  slug: google-vertex-ai-notebookruntimes-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The NotebookRuntimeTemplates API from Google Vertex AI — 4 operation(s) for notebookruntimetemplates.
  name: Google Vertex AI Notebook Runtime Templates API
  phrasing_intents:
  - id: aiplatform.notebookRuntimeTemplates.operations.list
    intent: List long-running operations on a notebook runtime template
    question: Which long-running operations have been run on a notebook runtime template?
  - id: aiplatform.notebookRuntimeTemplates.operations.delete
    intent: Delete a notebook runtime template operation
    question: Can I clean up an old operation on a notebook runtime template?
  - id: aiplatform.notebookRuntimeTemplates.operations.get
    intent: Get a notebook runtime template operation
    question: Has a particular operation on a notebook runtime template finished?
  - id: aiplatform.notebookRuntimeTemplates.operations.cancel
    intent: Cancel a notebook runtime template operation
    question: Can I stop a long-running operation on a notebook runtime template?
  - id: aiplatform.notebookRuntimeTemplates.operations.wait
    intent: Wait for a notebook runtime template operation to finish
    question: How do I wait until a notebook runtime template operation completes?
  phrasing_ops: 5
  slug: google-vertex-ai-notebookruntimetemplates-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The OnlineEvaluators API from Google Vertex AI — 4 operation(s) for onlineevaluators.
  name: Google Vertex AI Online Evaluators API
  phrasing_intents:
  - id: aiplatform.onlineEvaluators.operations.delete
    intent: Delete a long-running operation on an online evaluator
    question: How do I clean up a long-running operation on an online evaluator I no longer care about?
  - id: aiplatform.onlineEvaluators.operations.get
    intent: Get a long-running operation on an online evaluator
    question: How do I check the status of a long-running operation on an online evaluator?
  - id: aiplatform.onlineEvaluators.operations.cancel
    intent: Cancel a long-running operation on an online evaluator
    question: How do I cancel an evaluation that is still running on an online evaluator?
  - id: aiplatform.onlineEvaluators.operations.list
    intent: List long-running operations on an online evaluator
    question: Which long-running operations are running on my online evaluator?
  - id: aiplatform.onlineEvaluators.operations.wait
    intent: Wait for a long-running operation on an online evaluator
    question: How do I wait until an online evaluator operation finishes?
  phrasing_ops: 5
  slug: google-vertex-ai-onlineevaluators-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The PersistentResources API from Google Vertex AI — 4 operation(s) for persistentresources.
  name: Google Vertex AI Persistent Resources API
  phrasing_intents:
  - id: aiplatform.persistentResources.operations.wait
    intent: Wait for a persistent resource operation
    question: How do I wait for a long-running operation on a persistent resource to finish?
  - id: aiplatform.persistentResources.operations.list
    intent: List operations on a persistent resource
    question: Which long-running operations are in progress on my persistent resource?
  - id: aiplatform.persistentResources.operations.delete
    intent: Delete a persistent resource operation
    question: How do I remove a completed operation record from a persistent resource?
  - id: aiplatform.persistentResources.operations.get
    intent: Get a persistent resource operation
    question: What is the current state of a long-running operation on my persistent resource?
  - id: aiplatform.persistentResources.operations.cancel
    intent: Cancel a persistent resource operation
    question: How do I cancel a long-running operation on a persistent resource?
  phrasing_ops: 5
  slug: google-vertex-ai-persistentresources-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The PipelineJobs API from Google Vertex AI — 4 operation(s) for pipelinejobs.
  name: Google Vertex AI Pipeline Jobs API
  phrasing_intents:
  - id: aiplatform.pipelineJobs.operations.delete
    intent: Delete a pipeline job operation
    question: How do I delete a long-running operation on a pipeline job?
  - id: aiplatform.pipelineJobs.operations.get
    intent: Get a long-running pipeline job operation
    question: How do I check the latest state of a pipeline job operation?
  - id: aiplatform.pipelineJobs.operations.cancel
    intent: Cancel a pipeline job operation
    question: How do I cancel a pipeline job that is still running?
  - id: aiplatform.pipelineJobs.operations.wait
    intent: Wait for a pipeline job operation to finish
    question: How do I wait until a pipeline job operation completes?
  - id: aiplatform.pipelineJobs.operations.list
    intent: List operations on a pipeline job
    question: Which operations have been run on a pipeline job?
  phrasing_ops: 5
  slug: google-vertex-ai-pipelinejobs-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The RagCorpora API from Google Vertex AI — 8 operation(s) for ragcorpora.
  name: Google Vertex AI Rag Corpora API
  phrasing_intents:
  - id: aiplatform.ragCorpora.ragFiles.operations.delete
    intent: Delete a file-level operation
    question: How do I clean up an old operation on a file in my RAG corpus?
  - id: aiplatform.ragCorpora.ragFiles.operations.get
    intent: Check a file-level operation
    question: Is a long-running operation on a file in my RAG corpus done yet?
  - id: aiplatform.ragCorpora.ragFiles.operations.cancel
    intent: Cancel a file-level operation
    question: Can I stop a long-running operation on a file in my RAG corpus?
  - id: aiplatform.ragCorpora.ragFiles.operations.list
    intent: List file-level operations
    question: Which long-running operations are in progress on a file in my RAG corpus?
  - id: aiplatform.ragCorpora.ragFiles.operations.wait
    intent: Wait for a file-level operation to finish
    question: How do I wait until an operation on a file in my RAG corpus completes?
  - id: aiplatform.ragCorpora.operations.wait
    intent: Wait for a long-running operation
    question: How long does Vertex RAG wait for a long-running operation?
  - id: aiplatform.ragCorpora.operations.list
    intent: List long-running operations
    question: Which long-running operations are running on my RAG corpus?
  - id: aiplatform.ragCorpora.operations.get
    intent: Get a long-running operation
    question: What state is a long-running operation on my RAG corpus in?
  phrasing_ops: 10
  slug: google-vertex-ai-ragcorpora-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The RagEngineConfig API from Google Vertex AI — 4 operation(s) for ragengineconfig.
  name: Google Vertex AI Rag Engine Config API
  phrasing_intents:
  - id: aiplatform.ragEngineConfig.operations.wait
    intent: Wait for a long-running RAG engine config operation
    question: How do I wait for a long-running operation on a RAG engine config to finish?
  - id: aiplatform.ragEngineConfig.operations.list
    intent: List long-running RAG engine config operations
    question: Which long-running operations have been run on my RAG engine configs?
  - id: aiplatform.ragEngineConfig.operations.delete
    intent: Delete a long-running RAG engine config operation
    question: How do I delete a long-running operation on a RAG engine config?
  - id: aiplatform.ragEngineConfig.operations.get
    intent: Get a long-running RAG engine config operation
    question: What is the current state of a long-running operation on my RAG engine config?
  - id: aiplatform.ragEngineConfig.operations.cancel
    intent: Cancel a long-running RAG engine config operation
    question: Can I cancel a long-running operation on a RAG engine config?
  phrasing_ops: 5
  slug: google-vertex-ai-ragengineconfig-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The ReasoningEngines API from Google Vertex AI — 41 operation(s) for reasoningengines.
  name: Google Vertex AI Reasoning Engines API
  phrasing_intents:
  - id: aiplatform.reasoningEngines.cancelAsyncQuery
    intent: Cancel an async reasoning query
    question: How do I stop a long-running async query on a reasoning engine?
  - id: aiplatform.reasoningEngines.create
    intent: Create a reasoning engine
    question: How do I create a reasoning engine to run my reasoning workloads?
  - id: aiplatform.reasoningEngines.list
    intent: List reasoning engines in a location
    question: Which reasoning engines are available in my project's location?
  - id: aiplatform.reasoningEngines.query
    intent: Query a reasoning engine
    question: How do I send a prompt to a reasoning engine and get an answer?
  - id: aiplatform.reasoningEngines.get
    intent: Get a reasoning engine
    question: What are the details of one reasoning engine?
  - id: aiplatform.reasoningEngines.patch
    intent: Update a reasoning engine
    question: How do I rename a reasoning engine or change its description?
  - id: aiplatform.reasoningEngines.delete
    intent: Delete a reasoning engine
    question: How do I delete a reasoning engine I no longer use?
  - id: aiplatform.reasoningEngines.streamQuery
    intent: Stream queries from a reasoning engine
    question: Can I stream reasoning results back as they come in?
  phrasing_ops: 55
  slug: google-vertex-ai-reasoningengines-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The SemanticGovernancePolicies API from Google Vertex AI — 4 operation(s) for semanticgovernancepolicies.
  name: Google Vertex AI Semantic Governance Policies API
  phrasing_intents:
  - id: aiplatform.semanticGovernancePolicies.operations.wait
    intent: Wait for a semantic governance policy operation
    question: How do I wait for a long-running operation on a semantic governance policy to finish?
  - id: aiplatform.semanticGovernancePolicies.operations.get
    intent: Get a semantic governance policy operation
    question: What is the current state of a semantic governance policy operation?
  - id: aiplatform.semanticGovernancePolicies.operations.delete
    intent: Delete a semantic governance policy operation
    question: How do I clean up a finished operation on a semantic governance policy?
  - id: aiplatform.semanticGovernancePolicies.operations.cancel
    intent: Cancel a semantic governance policy operation
    question: How do I cancel a long-running operation on a semantic governance policy?
  - id: aiplatform.semanticGovernancePolicies.operations.list
    intent: List operations on a semantic governance policy
    question: Which operations have run on a semantic governance policy?
  phrasing_ops: 5
  slug: google-vertex-ai-semanticgovernancepolicies-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The ServingProfiles API from Google Vertex AI — 4 operation(s) for servingprofiles.
  name: Google Vertex AI Serving Profiles API
  phrasing_intents:
  - id: aiplatform.servingProfiles.operations.wait
    intent: Wait for a serving profile operation to complete
    question: How do I wait for a long-running operation on a serving profile to finish?
  - id: aiplatform.servingProfiles.operations.list
    intent: List operations on a serving profile
    question: Which long-running operations are running on a serving profile?
  - id: aiplatform.servingProfiles.operations.get
    intent: Get a serving profile operation
    question: What is the current state of a long-running operation on a serving profile?
  - id: aiplatform.servingProfiles.operations.delete
    intent: Delete a serving profile operation
    question: Can I delete a long-running operation on a serving profile?
  - id: aiplatform.servingProfiles.operations.cancel
    intent: Cancel a serving profile operation
    question: How do I cancel a long-running operation on a serving profile?
  phrasing_ops: 5
  slug: google-vertex-ai-servingprofiles-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The SpecialistPools API from Google Vertex AI — 4 operation(s) for specialistpools.
  name: Google Vertex AI Specialist Pools API
  phrasing_intents:
  - id: aiplatform.specialistPools.operations.wait
    intent: Wait for a specialist pool operation to complete
    question: How do I wait for a specialist pool operation to finish?
  - id: aiplatform.specialistPools.operations.delete
    intent: Delete a specialist pool operation
    question: Can I delete a specialist pool operation record?
  - id: aiplatform.specialistPools.operations.get
    intent: Get a specialist pool operation
    question: What is the current state of a specialist pool operation?
  - id: aiplatform.specialistPools.operations.cancel
    intent: Cancel a specialist pool operation
    question: Can I cancel a specialist pool operation that is still running?
  - id: aiplatform.specialistPools.operations.list
    intent: List specialist pool operations
    question: Which operations have been run on a specialist pool?
  phrasing_ops: 5
  slug: google-vertex-ai-specialistpools-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The TaskStores API from Google Vertex AI — 4 operation(s) for taskstores.
  name: Google Vertex AI Task Stores API
  phrasing_intents:
  - id: aiplatform.taskStores.operations.wait
    intent: Wait for a task store operation to finish
    question: How do I wait for a long-running operation on a task store to complete?
  - id: aiplatform.taskStores.operations.get
    intent: Get a task store operation
    question: What is the current state of a long-running operation on a task store?
  - id: aiplatform.taskStores.operations.delete
    intent: Delete a task store operation
    question: How do I delete a long-running operation record from a task store?
  - id: aiplatform.taskStores.operations.list
    intent: List operations on a task store
    question: Which long-running operations are running on my task store?
  - id: aiplatform.taskStores.operations.cancel
    intent: Cancel a task store operation
    question: How do I cancel a long-running operation on a task store?
  phrasing_ops: 5
  slug: google-vertex-ai-taskstores-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The TrainingPipelines API from Google Vertex AI — 4 operation(s) for trainingpipelines.
  name: Google Vertex AI Training Pipelines API
  phrasing_intents:
  - id: aiplatform.trainingPipelines.operations.delete
    intent: Delete a training pipeline operation
    question: How do I clean up an old training pipeline operation record?
  - id: aiplatform.trainingPipelines.operations.get
    intent: Get a training pipeline operation
    question: How do I check the status of a long-running training pipeline operation?
  - id: aiplatform.trainingPipelines.operations.cancel
    intent: Cancel a training pipeline operation
    question: How do I stop a training pipeline that is still running?
  - id: aiplatform.trainingPipelines.operations.list
    intent: List operations of a training pipeline
    question: Which operations have been run on a training pipeline?
  - id: aiplatform.trainingPipelines.operations.wait
    intent: Wait for a training pipeline operation to finish
    question: How do I pause until a training pipeline operation completes?
  phrasing_ops: 5
  slug: google-vertex-ai-trainingpipelines-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The TuningJobs API from Google Vertex AI — 4 operation(s) for tuningjobs.
  name: Google Vertex AI Tuning Jobs API
  phrasing_intents:
  - id: aiplatform.tuningJobs.operations.list
    intent: List tuning job operations
    question: What operations are running on a tuning job?
  - id: aiplatform.tuningJobs.operations.get
    intent: Get a tuning job operation
    question: Has my tuning job operation finished?
  - id: aiplatform.tuningJobs.operations.delete
    intent: Delete a tuning job operation
    question: Can I delete an operation on a tuning job?
  - id: aiplatform.tuningJobs.operations.cancel
    intent: Cancel a tuning job operation
    question: Can I cancel a tuning job that's still running?
  - id: aiplatform.tuningJobs.operations.wait
    intent: Wait for a tuning job operation
    question: How do I wait for a tuning job operation to finish?
  phrasing_ops: 5
  slug: google-vertex-ai-tuningjobs-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The V1:evaluateDataset API from Google Vertex AI — 1 operation(s) for v1:evaluatedataset.
  name: Google Vertex AI V1:evaluate Dataset API
  phrasing_intents:
  - id: aiplatform.evaluateDataset
    intent: Evaluate a dataset against metrics
    question: How do I score a dataset against a set of evaluation metrics?
  phrasing_ops: 1
  slug: google-vertex-ai-v1-evaluatedataset-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The V1:evaluateInstances API from Google Vertex AI — 1 operation(s) for v1:evaluateinstances.
  name: Google Vertex AI V1:evaluate Instances API
  phrasing_intents:
  - id: aiplatform.evaluateInstances
    intent: Evaluate model outputs against a metric
    question: How do I score a model's generated responses against a metric like ROUGE or BLEU?
  phrasing_ops: 1
  slug: google-vertex-ai-v1-evaluateinstances-api
- baseURL: https://aiplatform.googleapis.com
  baseurl_source: declared
  description: The V1:generateInstanceRubrics API from Google Vertex AI — 1 operation(s) for v1:generateinstancerubrics.
  name: Google Vertex AI V1:generate Instance Rubrics API
  phrasing_intents:
  - id: aiplatform.generateInstanceRubrics
    intent: Generate rubrics for a prompt
    question: Can I get suggested rubrics for a prompt before evaluating it?
  phrasing_ops: 1
  slug: google-vertex-ai-v1-generateinstancerubrics-api
artifact_total: 68
collections:
- collection_type: postman
  name: Google Vertex AI Datasets API
  slug: postman-google-vertex-ai-datasets-api
- collection_type: postman
  name: Google Vertex AI Datasets Endpoints API
  slug: postman-google-vertex-ai-endpoints-api
- collection_type: postman
  name: Google Vertex AI Datasets Models API
  slug: postman-google-vertex-ai-models-api
- collection_type: postman
  name: Google Vertex AI Datasets Predictions API
  slug: postman-google-vertex-ai-predictions-api
- collection_type: postman
  name: Google Vertex AI Datasets TrainingPipelines API
  slug: postman-google-vertex-ai-trainingpipelines-api
- collection_type: open
  name: Google Vertex AI Datasets API
  slug: open-google-vertex-ai-datasets-api
- collection_type: open
  name: Google Vertex AI Datasets Endpoints API
  slug: open-google-vertex-ai-endpoints-api
- collection_type: open
  name: Google Vertex AI Datasets Models API
  slug: open-google-vertex-ai-models-api
- collection_type: open
  name: Google Vertex AI Datasets Predictions API
  slug: open-google-vertex-ai-predictions-api
- collection_type: open
  name: Google Vertex AI Datasets TrainingPipelines API
  slug: open-google-vertex-ai-trainingpipelines-api
- collection_type: open
  name: Google Vertex AI API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/google-vertex-ai/rules/google-vertex-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/google-vertex-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/google-vertex-ai/rules/google-vertex-ai-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-vertex-ai-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-vertex-ai/json-ld/google-vertex-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-vertex-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-vertex-ai/vocabulary/google-vertex-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-vertex-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-vertex-ai/data-model/google-vertex-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-vertex-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-vertex-ai/cli/google-vertex-ai-cli.yml
  title: ''
  type: CLI
  url: cli/google-vertex-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-vertex-ai/changelog/google-vertex-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-vertex-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-vertex-ai/conventions/google-vertex-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/google-vertex-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-vertex-ai/conventions/google-vertex-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-vertex-ai-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/model-versions
- group: design
  href: https://artifacts.apis.io/google-vertex-ai/lifecycle/google-vertex-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-vertex-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-vertex-ai/errors/google-vertex-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-vertex-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-vertex-ai/conformance/google-vertex-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-vertex-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-vertex-ai/llms/google-vertex-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-vertex-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/google-vertex-ai/mcp/google-vertex-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/google-vertex-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/google-vertex-ai/mcp/google-vertex-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/google-vertex-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/google-vertex-ai/well-known/google-vertex-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-vertex-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/google-vertex-ai/well-known/google-vertex-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-vertex-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-vertex-ai/hosts/google-vertex-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-vertex-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-vertex-ai/integrations/google-vertex-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-vertex-ai-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/google-vertex-ai/packages/google-vertex-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/google-vertex-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/google-vertex-ai/packages/google-vertex-ai-packages.yml
  title: ''
  type: Packages
  url: packages/google-vertex-ai-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-936399807:1794453677472955
- group: operate
  href: https://artifacts.apis.io/google-vertex-ai/rate-limits/google-vertex-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-vertex-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-vertex-ai/finops/google-vertex-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/google-vertex-ai-finops.yml
- group: commercial
  href: https://artifacts.apis.io/google-vertex-ai/plans/google-vertex-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-vertex-ai-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/google-vertex-ai/capabilities/google-vertex-ai-capability-edges.yml
  title: Google Vertex AI Business Capability Map
  type: CapabilityMap
  url: capabilities/google-vertex-ai-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-vertex-ai/overview
- group: agent
  href: https://artifacts.apis.io/google-vertex-ai/agentic-access/google-vertex-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-vertex-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-vertex-ai/security/google-vertex-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-vertex-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-vertex-ai/security/google-vertex-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-vertex-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-vertex-ai/authentication/google-vertex-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-vertex-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-vertex-ai/scopes/google-vertex-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-vertex-ai-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleapis
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/vertex-ai
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/vertex-ai/docs/start/introduction-unified-platform
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/vertex-ai/docs
- group: auth
  title: ''
  type: Authentication
  url: https://docs.cloud.google.com/vertex-ai/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/vertex-ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloud.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: operate
  title: ''
  type: Support
  url: https://docs.cloud.google.com/vertex-ai/docs/support/getting-support
- group: design
  href: https://artifacts.apis.io/google-vertex-ai/json-ld/json-ld.yml
  title: ''
  type: JSONLDContext
  url: json-ld/json-ld.yml
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: company
  title: ''
  type: Blog
  url: https://docs.cloud.google.com/feeds/vertex-ai-release-notes.xml
- group: commercial
  href: https://artifacts.apis.io/google-vertex-ai/terms/google-vertex-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-vertex-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-vertex-ai/eligibility/google-vertex-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-vertex-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-vertex-ai/ai-preferences/google-vertex-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-vertex-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/google-vertex-ai/data-license/google-vertex-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-vertex-ai-data-license.yml
created: '2026-03-13'
description: Google Vertex AI is a machine learning platform that enables developers and data scientists to build, deploy, and scale ML models, including generative AI models, with pre-trained APIs, AutoML, and custom training capabilities.
finops:
- has_sources: true
  method: derived
  name: Google Vertex AI Finops
  primary_unit: hour
  service_category: ''
  slug: google-vertex-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-vertex-ai.png
jsonld:
- class_count: 120
  name: Google Vertex Ai Context
  property_count: 366
  slug: google-vertex-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at aiplatform.googleapis.com requiring OAuth; 52 tools listed.
  name: Google Vertex AI (Gemini Enterprise Agent Platform) MCP servers
  slug: google-vertex-ai-gemini-enterprise-agent-platform-mcp-servers
modified: '2026-05-19'
name: Google Vertex AI
nav: Providers
network: true
overview: 'Google Vertex AI publishes 28 API contracts, indexed on the [APIs.io](https://apis.io/) network as 44 APIs, including Datasets API, Endpoints API, Models API, and 41 more. Tagged areas include Artificial Intelligence, Generative AI, Google Cloud, Machine Learning, and ML Models.


  The Google Vertex AI catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Vertex AI''s developer surface includes CLI, changelog, sandbox, authentication, developer portal, getting-started guide, documentation, and 46 more developer resources.'
plans:
- name: Google Vertex AI Plans Pricing
  plan_count: 10
  slug: google-vertex-ai-plans-pricing
- name: Google Vertex AI Price Estimates
  plan_count: 0
  slug: google-vertex-ai-price-estimates
random_paper: 39
rate_limits:
- limit_count: 5
  name: Google Vertex AI Rate Limits
  slug: google-vertex-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Vertex AI — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-vertex-ai-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Google Vertex AI API Rules
  rule_count: 66
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 13
  slug: google-vertex-ai-rules
scopes:
- name: Google Vertex AI Scopes
  scope_count: 1
  slug: google-vertex-ai-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 74.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 17.9
      score: 38.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 68.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.21
  coverage:
    artifact_dirs: 45
    catalog_earned: 80.2
    catalog_earned_first_party: 12.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 80.2
    developer_ergonomics: 73.3
    discoverability: 80.0
    operational_transparency: 57.1
  previous_composite: 74.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 44
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 38.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/google-vertex-ai/google-vertex-ai-2026-06-20T182247.png
security:
- kind: authentication
  name: Google Vertex AI Authentication
  slug: google-vertex-ai-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Vertex AI Domain Security
  slug: google-vertex-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Vertex AI Vulnerability Disclosure
  slug: google-vertex-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-vertex-ai
tags:
- Artificial Intelligence
- Generative AI
- Google Cloud
- Machine Learning
- ML Models
website: https://www.google.com/
---
