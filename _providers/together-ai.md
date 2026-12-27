---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 56
  human_in_the_loop: 2
  name: Together AI Agentic Access
  operation_count: 116
  slug: together-ai-agentic-access
  summary_line: 116 operations · 56 acting · 2 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.together.ai/v1
  baseurl_source: declared
  description: The Audio API from Together AI — 5 operation(s) for audio.
  name: Together AI Audio API
  phrasing_intents:
  - id: postAudioSpeech
    intent: Generate speech from text
    question: How do I turn text into spoken audio with a chosen voice?
  - id: getAudioSpeechWebsocket
    intent: Open a real-time text-to-speech WebSocket
    question: How do I stream speech back from Together as I send text over a persistent WebSocket connection?
  - id: postAudioTranscriptions
    intent: Transcribe audio to text
    question: How do I turn an audio file into text?
  - id: postAudioTranslations
    intent: Translate audio into English
    question: How do I translate a non-English audio recording into English?
  - id: getRealtime
    intent: Real-time audio transcription over WebSocket
    question: Can I transcribe live audio in real time over a WebSocket?
  phrasing_ops: 5
  slug: together-ai-audio-api
- baseURL: https://api.together.ai/v1
  baseurl_source: declared
  description: The Batches API from Together AI — 3 operation(s) for batches.
  name: Together AI Batches API
  phrasing_intents:
  - id: getBatches
    intent: List my batch jobs
    question: Which batch jobs have I submitted?
  - id: postBatches
    intent: Submit a batch job
    question: How do I send a large number of requests to Together in one batch?
  - id: getBatchesById
    intent: Get a batch job
    question: What is the status of one of my batch jobs?
  - id: postBatchesByIdCancel
    intent: Cancel a batch job
    question: How do I stop a batch job that's still running?
  phrasing_ops: 4
  slug: together-ai-batches-api
- baseURL: https://api.together.ai/v1
  baseurl_source: declared
  description: The Code Interpreter API from Together AI — 2 operation(s) for code interpreter.
  name: Together AI Code Interpreter API
  phrasing_intents:
  - id: tci/execute
    intent: Run a code snippet in a session
    question: How do I run a Python snippet in the Together Code Interpreter?
  - id: sessions/list
    intent: List active code interpreter sessions
    question: Which code interpreter sessions am I currently running?
  phrasing_ops: 2
  slug: together-ai-code-interpreter-api
- baseURL: https://api.together.ai/v1
  baseurl_source: declared
  description: The Completion API from Together AI — 1 operation(s) for completion.
  name: Together AI Completion API
  phrasing_intents:
  - id: postCompletions
    intent: Generate a text completion for a prompt
    question: How do I get a model to finish a prompt I give it?
  phrasing_ops: 1
  slug: together-ai-completion-api
- baseURL: https://api.together.xyz/v1
  baseurl_source: contract
  description: The Compute API from Together AI — 6 operation(s) for compute.
  name: Together AI Compute API
  phrasing_intents:
  - id: getComputeClustersByClusterIdInstancesByInstanceIdRemediationsByRemediationId
    intent: Get a remediation on a cluster instance
    question: Has the remediation on my cluster instance finished yet?
  - id: postComputeClustersByClusterIdInstancesByInstanceIdRemediationsByRemediationIdApprove
    intent: Approve a pending remediation
    question: How do I approve a remediation that is waiting for approval?
  - id: postComputeClustersByClusterIdInstancesByInstanceIdRemediationsByRemediationIdCancel
    intent: Cancel a pending remediation
    question: Can I cancel a remediation that is still pending approval?
  - id: postComputeClustersByClusterIdInstancesByInstanceIdRemediationsByRemediationIdReject
    intent: Reject a pending remediation
    question: How do I reject a remediation that is still awaiting approval?
  - id: getComputeClustersByClusterIdInstancesByOptionalInstanceIdRemediations
    intent: List remediations for a cluster instance
    question: Which remediations have been run on a particular instance?
  - id: postComputeClustersByClusterIdInstancesByInstanceIdRemediations
    intent: Create a remediation for a cluster instance
    question: How do I trigger a remediation on a cluster instance?
  phrasing_ops: 6
  slug: together-ai-compute-api
- baseURL: https://api.together.ai/v1
  baseurl_source: declared
  description: The Deployments API from Together AI — 3 operation(s) for deployments.
  name: Together AI Deployments API
  phrasing_intents:
  - id: getDeployments
    intent: List deployments in my project
    question: Which model deployments are running in my Together project?
  - id: postDeployments
    intent: Deploy a containerized model
    question: How do I deploy a containerized model to Together AI?
  - id: deleteDeploymentsById
    intent: Delete a deployment
    question: How do I delete a deployment I no longer need?
  - id: getDeploymentsById
    intent: Get a deployment's details
    question: What GPU, CPU and memory does a specific deployment use?
  - id: patchDeploymentsById
    intent: Update a deployment's configuration
    question: Can I change the GPU type or number of GPUs on an existing deployment?
  - id: getDeploymentsByIdLogs
    intent: Get logs for a deployment
    question: Where can I see the logs from a deployed model?
  phrasing_ops: 6
  slug: together-ai-deployments-api
- baseURL: https://api.together.ai/v1
  baseurl_source: declared
  description: The DeploymentsStorage API from Together AI — 1 operation(s) for deploymentsstorage.
  name: Together AI DeploymentsStorage API
  phrasing_intents:
  - id: getDeploymentsStorageByFilename
    intent: Download a file from deployments storage
    question: How do I download a file from the deployments storage?
  phrasing_ops: 1
  slug: together-ai-deploymentsstorage-api
- baseURL: https://api.together.ai/v1
  baseurl_source: declared
  description: The DeploymentsVolumes API from Together AI — 1 operation(s) for deploymentsvolumes.
  name: Together AI DeploymentsVolumes API
  phrasing_intents:
  - id: getDeploymentsStorageVolumes
    intent: List storage volumes in my project
    question: Which storage volumes exist in my Together project?
  - id: postDeploymentsStorageVolumes
    intent: Create a storage volume for deployments
    question: How do I create a volume to preload files into my deployments?
  phrasing_ops: 2
  slug: together-ai-deploymentsvolumes-api
- baseURL: https://api.together.ai/v1
  baseurl_source: declared
  description: The Embeddings API from Together AI — 1 operation(s) for embeddings.
  name: Together AI Embeddings API
  phrasing_intents:
  - id: postEmbeddings
    intent: Create vector embeddings for text
    question: How do I turn a search phrase into a vector embedding?
  phrasing_ops: 1
  slug: together-ai-embeddings-api
- baseURL: https://api.together.ai/v1
  baseurl_source: declared
  description: The Endpoints API from Together AI — 3 operation(s) for endpoints.
  name: Together AI Endpoints API
  phrasing_intents:
  - id: listEndpoints
    intent: List my dedicated and serverless endpoints
    question: Which models am I serving on dedicated endpoints?
  - id: createEndpoint
    intent: Create a dedicated endpoint for a model
    question: How do I deploy a model on dedicated hardware that starts automatically?
  - id: getEndpoint
    intent: Get an endpoint's state and configuration
    question: Is my endpoint running or stopped?
  - id: updateEndpoint
    intent: Start, stop or resize an endpoint
    question: How do I turn off a dedicated endpoint?
  - id: deleteEndpoint
    intent: Delete an endpoint
    question: How do I permanently delete an endpoint?
  - id: availabilityZones
    intent: List available availability zones
    question: Which availability zones can I create endpoints in?
  phrasing_ops: 6
  slug: together-ai-endpoints-api
- baseURL: https://api.together.ai/v1
  baseurl_source: declared
  description: The evaluation API from Together AI — 4 operation(s) for evaluation.
  name: Together AI Evaluation API
  phrasing_intents:
  - id: createEvaluationJob
    intent: Start a model evaluation
    question: How do I benchmark a model against a dataset?
  - id: getAllEvaluationJobs
    intent: List evaluation jobs
    question: Which model evaluations have I run?
  - id: getModelList
    intent: List models available for evaluation
    question: Which models can I evaluate?
  - id: getEvaluationJobDetails
    intent: Get an evaluation job
    question: What parameters did I use in a particular evaluation?
  - id: getEvaluationJobStatusAndResults
    intent: Get an evaluation's status and results
    question: Has my evaluation finished and what did it score?
  phrasing_ops: 5
  slug: together-ai-evaluation-api
- baseURL: https://api.together.ai/v1
  baseurl_source: declared
  description: The Files API from Together AI — 4 operation(s) for files.
  name: Together AI Files API
  phrasing_intents:
  - id: getFiles
    intent: List uploaded data files
    question: Which data files have I uploaded to Together?
  - id: getFilesById
    intent: Get one uploaded file's metadata
    question: What purpose and size does a specific file have?
  - id: deleteFilesById
    intent: Delete an uploaded data file
    question: How do I delete a file I no longer need?
  - id: getFilesByIdContent
    intent: Download an uploaded file's contents
    question: Can I download the actual content of an uploaded file?
  - id: postFilesUpload
    intent: Upload a data file
    question: How do I upload a file for training?
  phrasing_ops: 5
  slug: together-ai-files-api
- baseURL: https://api.together.ai/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Fine-tuning API from Together AI — 10 operation(s) for fine-tuning.
  name: Together AI Fine-tuning API
  phrasing_intents:
  - id: postFineTunes
    intent: Start a fine-tuning job
    question: How do I fine-tune a model on my training data?
  - id: getFineTunes
    intent: List fine-tuning jobs
    question: Which fine-tuning jobs have I run on Together?
  - id: postFineTunesEstimatePrice
    intent: Estimate a fine-tuning job's cost
    question: How much will a fine-tuning job cost before I start it?
  - id: getFineTunesById
    intent: Get a fine-tuning job's metadata
    question: What's the status of one of my fine-tuning jobs?
  - id: deleteFineTunesById
    intent: Delete a fine-tuning job
    question: How do I cancel a fine-tuning job I no longer want?
  - id: getFineTunesByIdEvents
    intent: List events for a fine-tuning job
    question: What happened during the training of a fine-tuning job?
  - id: getFineTunesByIdCheckpoints
    intent: List checkpoints of a fine-tuning job
    question: Which intermediate checkpoints were saved during a training run?
  - id: getFinetuneDownload
    intent: Download a fine-tuned model
    question: How do I download the model my fine-tuning job produced?
  phrasing_ops: 12
  slug: together-ai-fine-tuning-api
- baseURL: https://api.together.ai/v1
  baseurl_source: declared
  description: The GPUClusterService API from Together AI — 5 operation(s) for gpuclusterservice.
  name: Together AI GPUClusterService API
  phrasing_intents:
  - id: putApiV1GpuCluster
    intent: Update a GPU cluster (v1)
    question: Can I resize a GPU cluster through the v1 API?
  - id: postApiV1GpuCluster
    intent: Create a GPU cluster (v1)
    question: How do I create a GPU cluster through the v1 API?
  - id: getApiV1GpuClusterByClusterId
    intent: Get a GPU cluster (v1)
    question: What is the status of a GPU cluster on the v1 API?
  - id: deleteApiV1GpuClusterByClusterId
    intent: Delete a GPU cluster (v1)
    question: How do I delete a GPU cluster through the v1 API?
  - id: getApiV1GpuClusters
    intent: List GPU clusters (v1)
    question: Which GPU clusters do I have on the v1 API?
  - id: getComputeClusters
    intent: List GPU clusters (legacy)
    question: Which GPU clusters do I have on the legacy compute API?
  - id: postComputeClusters
    intent: Create a GPU cluster (legacy)
    question: How do I create an instant GPU cluster on the legacy compute API?
  - id: getComputeClustersByClusterId
    intent: Get a GPU cluster (legacy)
    question: What is the status of a GPU cluster on the legacy compute API?
  phrasing_ops: 10
  slug: together-ai-gpuclusterservice-api
- baseURL: https://api.together.ai/v1
  baseurl_source: declared
  description: The Hardware API from Together AI — 1 operation(s) for hardware.
  name: Together AI Hardware API
  phrasing_intents:
  - id: listHardware
    intent: List hardware configurations for models
    question: Which GPU hardware is available for deploying models?
  phrasing_ops: 1
  slug: together-ai-hardware-api
- baseURL: https://api.together.ai/v1
  baseurl_source: declared
  description: The Images API from Together AI — 1 operation(s) for images.
  name: Together AI Images API
  phrasing_intents:
  - id: postImagesGenerations
    intent: Generate an image from a text prompt
    question: How do I generate an image from a text prompt with Together AI?
  phrasing_ops: 1
  slug: together-ai-images-api
- baseURL: https://api.together.ai/v1
  baseurl_source: declared
  description: The Jobs API from Together AI — 2 operation(s) for jobs.
  name: Together AI Jobs API
  phrasing_intents:
  - id: getJob
    intent: Check a job's status
    question: Has my long-running job finished yet?
  - id: listJobs
    intent: List all jobs and their statuses
    question: Which jobs have I submitted and what are their statuses?
  phrasing_ops: 2
  slug: together-ai-jobs-api
- baseURL: https://api.together.ai/v1
  baseurl_source: declared
  description: The Models API from Together AI — 1 operation(s) for models.
  name: Together AI Models API
  phrasing_intents:
  - id: models
    intent: List Together's open-source models
    question: Which open-source models does Together offer?
  - id: uploadModel
    intent: Upload a custom model or adapter
    question: How do I upload my own Hugging Face model to Together?
  phrasing_ops: 2
  slug: together-ai-models-api
- baseURL: https://api.together.ai/v1
  baseurl_source: declared
  description: The Queue API from Together AI — 4 operation(s) for queue.
  name: Together AI Queue API
  phrasing_intents:
  - id: postQueueCancel
    intent: Cancel a pending queued job
    question: How do I cancel a job that is still waiting in the queue?
  - id: getQueueMetrics
    intent: Get pending and running job counts for a model
    question: How many jobs are waiting and running for a given model?
  - id: getQueueStatus
    intent: Check the status of a queued job
    question: Has my queued job finished yet?
  - id: postQueueSubmit
    intent: Submit a job to the queue
    question: How do I send a long-running request to a model asynchronously?
  phrasing_ops: 4
  slug: together-ai-queue-api
- baseURL: https://api.together.ai/v1
  baseurl_source: declared
  description: The RegionService API from Together AI — 2 operation(s) for regionservice.
  name: Together AI RegionService API
  phrasing_intents:
  - id: getApiV1Regions
    intent: List regions and driver versions (v1 API)
    question: Which regions and driver versions does the v1 regions endpoint return?
  - id: getComputeRegions
    intent: List compute regions and driver versions
    question: Which cloud regions and driver versions are available for compute?
  phrasing_ops: 2
  slug: together-ai-regionservice-api
- baseURL: https://api.together.ai/v1
  baseurl_source: declared
  description: The Rerank API from Together AI — 1 operation(s) for rerank.
  name: Together AI Rerank API
  phrasing_intents:
  - id: postRerank
    intent: Rerank documents by relevance to a query
    question: How do I rank a list of documents by relevance to a search query?
  phrasing_ops: 1
  slug: together-ai-rerank-api
- baseURL: https://api.together.ai/v1
  baseurl_source: declared
  description: The RL API from Together AI — 14 operation(s) for rl.
  name: Together AI RL API
  phrasing_intents:
  - id: getRlTrainingSessions
    intent: List RL training sessions
    question: Which reinforcement learning training sessions have I started?
  - id: postRlTrainingSessions
    intent: Start a reinforcement learning training session
    question: How do I start a reinforcement learning session to fine-tune a base model?
  - id: getRlTrainingSessionsBySessionId
    intent: Get a reinforcement learning training session
    question: What are the details of one of my RL training sessions?
  - id: postRlTrainingSessionsBySessionIdStop
    intent: Stop a reinforcement learning training session
    question: How do I stop a reinforcement learning training session early?
  - id: getRlTrainingSessionsBySessionIdOperationsForwardBackwardByOperationId
    intent: Check a forward-backward pass operation
    question: Did the forward-backward pass in my RL session complete?
  - id: getRlTrainingSessionsBySessionIdOperationsOptimStepByOperationId
    intent: Check an optimizer step operation
    question: Has the optimizer step in my RL session finished?
  - id: getRlTrainingSessionsBySessionIdOperationsSampleByOperationId
    intent: Check a sample generation operation
    question: Did the text generation pass in my RL session finish?
  - id: postRlTrainingSessionsBySessionIdOperationsForwardBackward
    intent: Submit a forward-backward pass
    question: How do I compute gradients for a batch of RL training samples?
  phrasing_ops: 15
  slug: together-ai-rl-api
- baseURL: https://api.together.ai/v1
  baseurl_source: declared
  description: The Secrets API from Together AI — 2 operation(s) for secrets.
  name: Together AI Secrets API
  phrasing_intents:
  - id: getDeploymentsSecrets
    intent: List project secrets
    question: Which secrets are stored in my Together AI project?
  - id: postDeploymentsSecrets
    intent: Create a secret
    question: How do I store an API key as a secret?
  - id: deleteDeploymentsSecretsById
    intent: Delete a secret
    question: How do I remove a secret I no longer need?
  - id: getDeploymentsSecretsById
    intent: Get a secret by ID or name
    question: What is the value of a secret I already created?
  - id: patchDeploymentsSecretsById
    intent: Update a secret
    question: Can I rotate a secret's value?
  phrasing_ops: 5
  slug: together-ai-secrets-api
- baseURL: https://api.together.ai/v1
  baseurl_source: declared
  description: The SharedVolumeService API from Together AI — 5 operation(s) for sharedvolumeservice.
  name: Together AI SharedVolumeService API
  phrasing_intents:
  - id: putApiV1SharedVolume
    intent: Resize a shared volume (v1)
    question: Can I resize a shared volume with the v1 API?
  - id: postApiV1SharedVolume
    intent: Create a shared volume (v1)
    question: How do I create a shared volume with the v1 API?
  - id: getApiV1SharedVolumeByVolumeId
    intent: Get a shared volume (v1)
    question: What does the v1 API return for a shared volume?
  - id: deleteApiV1SharedVolumeByVolumeId
    intent: Delete a shared volume (v1)
    question: How do I delete a shared volume with the v1 API?
  - id: getApiV1SharedVolumes
    intent: List all shared volumes (v1)
    question: Which shared volumes exist in my account?
  - id: getComputeClustersStorageVolumes
    intent: List shared volumes (legacy)
    question: Which shared volumes exist in my cluster?
  - id: putComputeClustersStorageVolumes
    intent: Resize a shared volume (legacy)
    question: How do I resize an existing shared volume through the legacy cluster API?
  - id: postComputeClustersStorageVolumes
    intent: Create a shared volume (legacy)
    question: How do I create a shared volume for my cluster?
  phrasing_ops: 10
  slug: together-ai-sharedvolumeservice-api
- baseURL: https://api.together.ai/v1
  baseurl_source: declared
  description: The Video API from Together AI — 2 operation(s) for video.
  name: Together AI Video API
  phrasing_intents:
  - id: getVideosById
    intent: Get a generated video's metadata
    question: What is the status of a video I generated?
  - id: postVideos
    intent: Generate a video from a prompt
    question: How do I generate a video from a text prompt?
  phrasing_ops: 2
  slug: together-ai-video-api
- baseURL: https://api.together.ai/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Voices API from Together AI — 1 operation(s) for voices.
  name: Together AI Voices API
  phrasing_intents:
  - id: getVoices
    intent: List voices available for each model
    question: Which voices can I use with each Together model?
  phrasing_ops: 1
  slug: together-ai-voices-api
- baseURL: https://api.together.ai/v1
  baseurl_source: declared
  description: The Volumes API from Together AI — 1 operation(s) for volumes.
  name: Together AI Volumes API
  phrasing_intents:
  - id: deleteDeploymentsStorageVolumesById
    intent: Delete a storage volume
    question: How do I delete a storage volume?
  - id: getDeploymentsStorageVolumesById
    intent: Get a storage volume
    question: How do I look up a storage volume by its ID or name?
  - id: patchDeploymentsStorageVolumesById
    intent: Update a storage volume
    question: How do I rename a storage volume?
  phrasing_ops: 3
  slug: together-ai-volumes-api
- baseURL: https://api.together.ai/v1
  baseurl_source: declared
  description: The Chat Completions API from Together AI — 1 operation(s) for chat completions.
  name: Together AI Chat Completions API
  phrasing_intents:
  - id: chat-completions
    intent: Generate a chat completion
    question: How do I get a model to continue a chat conversation?
  phrasing_ops: 1
  slug: together-ai-chat-completions-api
- baseURL: https://api.together.ai
  baseurl_source: declared
  description: The ABExperimentService API from Together AI, for abexperimentservice.
  name: Together AI AB Experiment Service API
  slug: together-ai-abexperimentservice-api
- baseURL: https://api.together.ai
  baseurl_source: declared
  description: The Account API from Together AI, for account.
  name: Together AI Account API
  slug: together-ai-account-api
- baseURL: https://api.together.ai
  baseurl_source: declared
  description: The Billing API from Together AI, for billing.
  name: Together AI Billing API
  slug: together-ai-billing-api
- baseURL: https://api.together.ai
  baseurl_source: declared
  description: The CapacityService API from Together AI, for capacityservice.
  name: Together AI Capacity Service API
  slug: together-ai-capacityservice-api
- baseURL: https://api.together.ai
  baseurl_source: declared
  description: The ConfigService API from Together AI, for configservice.
  name: Together AI Config Service API
  slug: together-ai-configservice-api
- baseURL: https://api.together.ai
  baseurl_source: declared
  description: The DeploymentService API from Together AI, for deploymentservice.
  name: Together AI Deployment Service API
  slug: together-ai-deploymentservice-api
- baseURL: https://api.together.ai
  baseurl_source: declared
  description: The EndpointService API from Together AI, for endpointservice.
  name: Together AI Endpoint Service API
  slug: together-ai-endpointservice-api
- baseURL: https://api.together.ai
  baseurl_source: declared
  description: The HealthCheckService API from Together AI, for healthcheckservice.
  name: Together AI Health Check Service API
  slug: together-ai-healthcheckservice-api
- baseURL: https://api.together.ai
  baseurl_source: declared
  description: The InstanceClusterAddOnService API from Together AI, for instanceclusteraddonservice.
  name: Together AI Instance Cluster Add On Service API
  slug: together-ai-instanceclusteraddonservice-api
- baseURL: https://api.together.ai
  baseurl_source: declared
  description: The InstanceTypeService API from Together AI, for instancetypeservice.
  name: Together AI Instance Type Service API
  slug: together-ai-instancetypeservice-api
- baseURL: https://api.together.ai
  baseurl_source: declared
  description: The PlacementProfileService API from Together AI, for placementprofileservice.
  name: Together AI Placement Profile Service API
  slug: together-ai-placementprofileservice-api
- baseURL: https://api.together.ai
  baseurl_source: declared
  description: The Projects API from Together AI, for projects.
  name: Together AI Projects API
  slug: together-ai-projects-api
- baseURL: https://api.together.ai
  baseurl_source: declared
  description: The RemediationService API from Together AI, for remediationservice.
  name: Together AI Remediation Service API
  slug: together-ai-remediationservice-api
- baseURL: https://api.together.ai
  baseurl_source: declared
  description: The Responses API from Together AI, for responses.
  name: Together AI Responses API
  slug: together-ai-responses-api
- baseURL: https://api.together.ai
  baseurl_source: declared
  description: The RolloutService API from Together AI, for rolloutservice.
  name: Together AI Rollout Service API
  slug: together-ai-rolloutservice-api
- baseURL: https://api.together.ai
  baseurl_source: declared
  description: The ShadowExperimentService API from Together AI, for shadowexperimentservice.
  name: Together AI Shadow Experiment Service API
  slug: together-ai-shadowexperimentservice-api
- baseURL: https://api.together.ai
  baseurl_source: declared
  description: The Shaping API from Together AI, for shaping.
  name: Together AI Shaping API
  slug: together-ai-shaping-api
- baseURL: https://api.together.ai
  baseurl_source: declared
  description: The SupportedModelsService API from Together AI, for supportedmodelsservice.
  name: Together AI Supported Models Service API
  slug: together-ai-supportedmodelsservice-api
- baseURL: https://api.together.ai
  baseurl_source: declared
  description: The VolumeService API from Together AI, for volumeservice.
  name: Together AI Volume Service API
  slug: together-ai-volumeservice-api
artifact_total: 249
asyncapis:
- description: AsyncAPI 2.6 description of Together AI's streaming (Server-Sent Events) inference surface. Together AI exposes OpenAI-compatible HTTP endpoints that upgrade to a `text/event-stream` response when the
  name: Together AI Streaming Inference API
  slug: together-ai-asyncapi
collections:
- collection_type: open
  name: remediation.proto Audio API
  slug: open-together-ai-audio-api
- collection_type: open
  name: remediation.proto Audio Batches API
  slug: open-together-ai-batches-api
- collection_type: open
  name: remediation.proto Audio Chat API
  slug: open-together-ai-chat-api
- collection_type: open
  name: remediation.proto
  slug: open-together-ai-clusters-remediation
- collection_type: open
  name: remediation.proto Audio Code Interpreter API
  slug: open-together-ai-code-interpreter-api
- collection_type: open
  name: remediation.proto Audio Completion API
  slug: open-together-ai-completion-api
- collection_type: open
  name: remediation.proto Audio Compute API
  slug: open-together-ai-compute-api
- collection_type: open
  name: remediation.proto Audio Deployments API
  slug: open-together-ai-deployments-api
- collection_type: open
  name: remediation.proto Audio DeploymentsStorage API
  slug: open-together-ai-deploymentsstorage-api
- collection_type: open
  name: remediation.proto Audio DeploymentsVolumes API
  slug: open-together-ai-deploymentsvolumes-api
- collection_type: open
  name: remediation.proto Audio Embeddings API
  slug: open-together-ai-embeddings-api
- collection_type: open
  name: remediation.proto Audio Endpoints API
  slug: open-together-ai-endpoints-api
- collection_type: open
  name: remediation.proto Audio evaluation API
  slug: open-together-ai-evaluation-api
- collection_type: open
  name: remediation.proto Audio Files API
  slug: open-together-ai-files-api
- collection_type: open
  name: remediation.proto Audio Fine-tuning API
  slug: open-together-ai-fine-tuning-api
- collection_type: open
  name: remediation.proto Audio GPUClusterService API
  slug: open-together-ai-gpuclusterservice-api
- collection_type: open
  name: remediation.proto Audio Hardware API
  slug: open-together-ai-hardware-api
- collection_type: open
  name: remediation.proto Audio Images API
  slug: open-together-ai-images-api
- collection_type: open
  name: remediation.proto Audio Jobs API
  slug: open-together-ai-jobs-api
- collection_type: open
  name: remediation.proto Audio Models API
  slug: open-together-ai-models-api
- collection_type: open
  name: remediation.proto Audio Queue API
  slug: open-together-ai-queue-api
- collection_type: open
  name: remediation.proto Audio RegionService API
  slug: open-together-ai-regionservice-api
- collection_type: open
  name: remediation.proto Audio Rerank API
  slug: open-together-ai-rerank-api
- collection_type: open
  name: remediation.proto Audio RL API
  slug: open-together-ai-rl-api
- collection_type: open
  name: remediation.proto Audio Secrets API
  slug: open-together-ai-secrets-api
- collection_type: open
  name: remediation.proto Audio SharedVolumeService API
  slug: open-together-ai-sharedvolumeservice-api
- collection_type: open
  name: API Collection
  slug: open-together-ai-tcloud
- collection_type: open
  name: remediation.proto Audio Video API
  slug: open-together-ai-video-api
- collection_type: open
  name: remediation.proto Audio Voices API
  slug: open-together-ai-voices-api
- collection_type: open
  name: remediation.proto Audio Volumes API
  slug: open-together-ai-volumes-api
- collection_type: open
  name: Together APIs
  slug: open-together-ai
common:
- group: design
  href: https://artifacts.apis.io/together-ai/rules/together-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/together-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/together-ai/json-ld/together-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/together-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/together-ai/vocabulary/together-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/together-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/together-ai/conformance/together-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/together-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/together-ai/rules/together-ai-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/together-ai-asyncapi-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/together-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/together-ai/data-model/together-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/together-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/together-ai/cli/together-ai-cli.yml
  title: ''
  type: CLI
  url: cli/together-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/together-ai/changelog/together-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/together-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/together-ai/conventions/together-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/together-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/together-ai/conventions/together-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/together-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.together.ai/
- group: auth
  href: https://artifacts.apis.io/together-ai/security/together-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/together-ai-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/together_ai
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.together.ai/docs/deprecations
- group: operate
  title: ''
  type: StatusPage
  url: https://status.together.ai/
- group: design
  href: https://artifacts.apis.io/together-ai/lifecycle/together-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/together-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/together-ai/errors/together-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/together-ai-problem-types.yml
- group: other
  href: https://artifacts.apis.io/together-ai/overlays/together-ai-audio-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/together-ai-audio-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/together-ai/llms/together-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/together-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/together-ai/a2a/together-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/together-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/together-ai/mcp/together-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/together-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/together-ai/mcp/together-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/together-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/together-ai/well-known/together-ai-together-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/together-ai-together-security.txt
- group: auth
  href: https://artifacts.apis.io/together-ai/well-known/together-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/together-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/together-ai/well-known/together-ai-docs-together-xyz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/together-ai-docs-together-xyz-security.txt
- group: auth
  href: https://artifacts.apis.io/together-ai/well-known/together-ai-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/together-ai-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/together-ai/well-known/together-ai-api-together-xyz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/together-ai-api-together-xyz-security.txt
- group: auth
  href: https://artifacts.apis.io/together-ai/well-known/together-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/together-ai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/together-ai/well-known/together-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/together-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/together-ai/hosts/together-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/together-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/together-ai/integrations/together-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/together-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/together-ai/vendors/together-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/together-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/together-ai/packages/together-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/together-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/together-ai/packages/together-ai-packages.yml
  title: ''
  type: Packages
  url: packages/together-ai-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.together.ai/
- group: start
  title: ''
  type: Sandbox
  url: https://www.together.ai/sandbox
- group: company
  title: ''
  type: Newsroom
  url: https://www.together.ai/press
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.together.ai`
- group: other
  href: https://artifacts.apis.io/together-ai/capabilities/together-ai-capability-edges.yml
  title: Together AI Business Capability Map
  type: CapabilityMap
  url: capabilities/together-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/together-ai/agentic-access/together-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/together-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/together-ai/security/together-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/together-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/together-ai/security/together-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/together-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/together-ai/authentication/together-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/together-ai-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/togethercomputer
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/togethercomputer
- group: company
  title: ''
  type: Website
  url: https://www.together.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.together.ai/
- group: commercial
  href: https://artifacts.apis.io/together-ai/plans/together-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/together-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/together-ai/rate-limits/together-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/together-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/together-ai/finops/together-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/together-ai-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.together.ai/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.together.ai/blog/rss.xml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/togethercomputer/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/togethercomputer/together-storage-claude-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/togethercomputer/together-cookbook
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/togethercomputer/hurdle
- group: commercial
  title: ''
  type: Pricing
  url: https://www.together.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.together.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.together.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://support.together.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.together.ai/docs/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.together.ai/docs/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.together.ai/reference/chat-completions
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.together.ai/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://docs.together.ai/docs/administration/security.md
created: '2026-05-08'
description: Together AI is an AI acceleration cloud delivering fast, scalable, and reliable generative-AI infrastructure. The Together API serves open-source and proprietary foundation models for chat, embeddings, vision, audio, image and video generation, fine-tuning, code execution, and dedicated GPU compute.
finops:
- has_sources: true
  method: generated
  name: Together AI Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: together-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/together-ai.png
json_schemas:
- name: AddOnInfo
  property_count: 4
  slug: together-ai-add-on-info
- name: ApproveRemediationRequest
  property_count: 2
  slug: together-ai-approve-remediation-request
- name: AudioSpeechRequest
  property_count: 10
  slug: together-ai-audio-speech-request
- name: AudioSpeechStreamResponse
  property_count: 0
  slug: together-ai-audio-speech-stream-response
- name: AudioTranscriptionRequest
  property_count: 10
  slug: together-ai-audio-transcription-request
- name: AudioTranscriptionResponse
  property_count: 0
  slug: together-ai-audio-transcription-response
- name: AudioTranslationRequest
  property_count: 7
  slug: together-ai-audio-translation-request
- name: AudioTranslationResponse
  property_count: 0
  slug: together-ai-audio-translation-response
- name: Autoscaling
  property_count: 2
  slug: together-ai-autoscaling
- name: BatchJob
  property_count: 14
  slug: together-ai-batch-job
- name: BatchJobWithWarning
  property_count: 2
  slug: together-ai-batch-job-with-warning
- name: BillingUsageReport
  property_count: 8
  slug: together-ai-billing-usage-report
- name: ChatCompletionRequest
  property_count: 27
  slug: together-ai-chat-completion-request
- name: ChatCompletionResponse
  property_count: 8
  slug: together-ai-chat-completion-response
- name: ChatCompletionStream
  property_count: 0
  slug: together-ai-chat-completion-stream
- name: ClusterAddOnCreateRequest
  property_count: 3
  slug: together-ai-cluster-add-on-create-request
- name: ClusterAddOnDeleteResponse
  property_count: 0
  slug: together-ai-cluster-add-on-delete-response
- name: ClusterAddOnUpdateRequest
  property_count: 1
  slug: together-ai-cluster-add-on-update-request
- name: ClusterAddOnsListResponse
  property_count: 1
  slug: together-ai-cluster-add-ons-list-response
- name: CommentBody
  property_count: 1
  slug: together-ai-comment-body
- name: CompletionRequest
  property_count: 18
  slug: together-ai-completion-request
- name: CompletionResponse
  property_count: 7
  slug: together-ai-completion-response
- name: CompletionStream
  property_count: 0
  slug: together-ai-completion-stream
- name: CreateBatchRequest
  property_count: 5
  slug: together-ai-create-batch-request
- name: CreateDeploymentRequest
  property_count: 24
  slug: together-ai-create-deployment-request
- name: CreateEndpointRequest
  property_count: 9
  slug: together-ai-create-endpoint-request
- name: CreateSecretRequest
  property_count: 4
  slug: together-ai-create-secret-request
- name: Create video request
  property_count: 18
  slug: together-ai-create-video-body
- name: CreateVolumeRequest
  property_count: 3
  slug: together-ai-create-volume-request
- name: DE.ABExperiment
  property_count: 10
  slug: together-ai-de-abexperiment
- name: DE.AnalyticsData
  property_count: 5
  slug: together-ai-de-analytics-data
- name: DE.CancelRolloutRequest
  property_count: 3
  slug: together-ai-de-cancel-rollout-request
- name: DE.CreateABExperimentRequest
  property_count: 3
  slug: together-ai-de-create-abexperiment-request
- name: DE.CreateEndpointRequest
  property_count: 3
  slug: together-ai-de-create-endpoint-request
- name: DE.CreateModelRequest
  property_count: 4
  slug: together-ai-de-create-model-request
- name: DE.CreateRolloutRequest
  property_count: 10
  slug: together-ai-de-create-rollout-request
- name: DE.CreateShadowExperimentRequest
  property_count: 3
  slug: together-ai-de-create-shadow-experiment-request
- name: DE.CreateShadowExperimentTargetRequest
  property_count: 3
  slug: together-ai-de-create-shadow-experiment-target-request
- name: DE.DeleteResponse
  property_count: 0
  slug: together-ai-de-delete-response
- name: DE.Deployment
  property_count: 25
  slug: together-ai-de-deployment
- name: DE.Endpoint
  property_count: 12
  slug: together-ai-de-endpoint
- name: DE.EndpointUpdate
  property_count: 5
  slug: together-ai-de-endpoint-update
- name: DE.InferenceInstanceType
  property_count: 8
  slug: together-ai-de-inference-instance-type
- name: DE.ListABExperimentsResponse
  property_count: 3
  slug: together-ai-de-list-abexperiments-response
- name: DE.ListEndpointEventsResponse
  property_count: 3
  slug: together-ai-de-list-endpoint-events-response
- name: DE.ListFilesResponse
  property_count: 6
  slug: together-ai-de-list-files-response
- name: DE.ListInferenceInstanceTypesResponse
  property_count: 3
  slug: together-ai-de-list-inference-instance-types-response
- name: DE.ListPlacementProfilesResponse
  property_count: 3
  slug: together-ai-de-list-placement-profiles-response
- name: DE.ListProjectConfigsResponse
  property_count: 3
  slug: together-ai-de-list-project-configs-response
- name: DE.ListPublicEndpointsResponse
  property_count: 3
  slug: together-ai-de-list-public-endpoints-response
- name: DE.ListRevisionsResponseRevision
  property_count: 5
  slug: together-ai-de-list-revisions-response-revision
- name: DE.ListRolloutsResponse
  property_count: 3
  slug: together-ai-de-list-rollouts-response
- name: DE.ListSupportedModelsResponse
  property_count: 3
  slug: together-ai-de-list-supported-models-response
- name: DE.ModelConfig
  property_count: 8
  slug: together-ai-de-model-config
- name: DE.Model
  property_count: 11
  slug: together-ai-de-model
- name: DE.PauseRolloutRequest
  property_count: 2
  slug: together-ai-de-pause-rollout-request
- name: DE.PlacementProfile
  property_count: 5
  slug: together-ai-de-placement-profile
- name: DE.RemoteUpload
  property_count: 10
  slug: together-ai-de-remote-upload
- name: DE.RolloutDefaultsPreview
  property_count: 11
  slug: together-ai-de-rollout-defaults-preview
- name: DE.Rollout
  property_count: 16
  slug: together-ai-de-rollout
- name: DE.ShadowExperiment
  property_count: 12
  slug: together-ai-de-shadow-experiment
- name: DE.ShadowExperimentTarget
  property_count: 8
  slug: together-ai-de-shadow-experiment-target
- name: DE.SupportedModel
  property_count: 26
  slug: together-ai-de-supported-model
- name: DE.UpdateABExperimentRequest
  property_count: 3
  slug: together-ai-de-update-abexperiment-request
- name: DE.UpdateModelRequest
  property_count: 3
  slug: together-ai-de-update-model-request
- name: DE.UpdateShadowExperimentRequest
  property_count: 3
  slug: together-ai-de-update-shadow-experiment-request
- name: DE.UpdateShadowExperimentTargetRequest
  property_count: 4
  slug: together-ai-de-update-shadow-experiment-target-request
- name: DedicatedEndpoint
  property_count: 11
  slug: together-ai-dedicated-endpoint
- name: DeploymentListResponse
  property_count: 2
  slug: together-ai-deployment-list-response
- name: DeploymentLogs
  property_count: 1
  slug: together-ai-deployment-logs
- name: DeploymentResponseItem
  property_count: 32
  slug: together-ai-deployment-response-item
- name: EmbeddingsRequest
  property_count: 2
  slug: together-ai-embeddings-request
- name: EmbeddingsResponse
  property_count: 3
  slug: together-ai-embeddings-response
- name: EvaluationClassifyResults
  property_count: 6
  slug: together-ai-evaluation-classify-results
- name: EvaluationCompareResults
  property_count: 7
  slug: together-ai-evaluation-compare-results
- name: EvaluationJob
  property_count: 9
  slug: together-ai-evaluation-job
- name: EvaluationResponse
  property_count: 2
  slug: together-ai-evaluation-response
- name: EvaluationScoreResults
  property_count: 6
  slug: together-ai-evaluation-score-results
- name: EvaluationTypedRequest
  property_count: 2
  slug: together-ai-evaluation-typed-request
- name: EventsList
  property_count: 2
  slug: together-ai-events-list
- name: ExecuteRequest
  property_count: 4
  slug: together-ai-execute-request
- name: ExecuteResponse
  property_count: 0
  slug: together-ai-execute-response
- name: FileDeleteResponse
  property_count: 2
  slug: together-ai-file-delete-response
- name: FileList
  property_count: 1
  slug: together-ai-file-list
- name: FilePurpose
  property_count: 0
  slug: together-ai-file-purpose
- name: FileResponse
  property_count: 8
  slug: together-ai-file-response
- name: FileType
  property_count: 0
  slug: together-ai-file-type
- name: FineTuneModelLimits
  property_count: 11
  slug: together-ai-fine-tune-model-limits
- name: FinetuneResponse
  property_count: 39
  slug: together-ai-finetune-response
- name: FinetuneResponseTruncated
  property_count: 38
  slug: together-ai-finetune-response-truncated
- name: GPUClusterCapacity
  property_count: 9
  slug: together-ai-gpucluster-capacity
- name: GPUClusterCreateRequest_2
  property_count: 10
  slug: together-ai-gpucluster-create-request-2
- name: GPUClusterCreateRequest
  property_count: 20
  slug: together-ai-gpucluster-create-request
- name: GPUClusterCreateResponse
  property_count: 2
  slug: together-ai-gpucluster-create-response
- name: GPUClusterInfo_2
  property_count: 13
  slug: together-ai-gpucluster-info-2
- name: GPUClusterInfo
  property_count: 41
  slug: together-ai-gpucluster-info
- name: GPUClusterUpdateRequest
  property_count: 3
  slug: together-ai-gpucluster-update-request
- name: GPUClustersSharedVolumeCreateRequest
  property_count: 3
  slug: together-ai-gpuclusters-shared-volume-create-request
- name: GPUClustersSharedVolume
  property_count: 4
  slug: together-ai-gpuclusters-shared-volume
- name: GPUClustersSharedVolumeUpdateRequest
  property_count: 2
  slug: together-ai-gpuclusters-shared-volume-update-request
- name: GPUClustersSharedVolumes
  property_count: 1
  slug: together-ai-gpuclusters-shared-volumes
- name: HardwareWithStatus
  property_count: 6
  slug: together-ai-hardware-with-status
- name: ImageResponse
  property_count: 4
  slug: together-ai-image-response
- name: JobInfoSuccessResponse
  property_count: 7
  slug: together-ai-job-info-success-response
- name: JobsInfoSuccessResponse
  property_count: 1
  slug: together-ai-jobs-info-success-response
- name: ListAvailibilityZonesResponse
  property_count: 1
  slug: together-ai-list-availibility-zones-response
- name: ListEndpoint
  property_count: 8
  slug: together-ai-list-endpoint
- name: ListPassiveHealthCheckAlertsResponse
  property_count: 2
  slug: together-ai-list-passive-health-check-alerts-response
- name: ListProjectsResponse
  property_count: 3
  slug: together-ai-list-projects-response
- name: ListRemediationsResponse
  property_count: 3
  slug: together-ai-list-remediations-response
- name: ListSecretsResponse
  property_count: 2
  slug: together-ai-list-secrets-response
- name: ListVoicesResponse
  property_count: 1
  slug: together-ai-list-voices-response
- name: ListVolumesResponse
  property_count: 2
  slug: together-ai-list-volumes-response
- name: LoRATrainingType
  property_count: 5
  slug: together-ai-lo-ratraining-type
- name: ModelInfoList
  property_count: 0
  slug: together-ai-model-info-list
- name: ModelUploadRequest
  property_count: 7
  slug: together-ai-model-upload-request
- name: ModelUploadSuccessResponse
  property_count: 2
  slug: together-ai-model-upload-success-response
- name: QuantizationEstimate
  property_count: 4
  slug: together-ai-quantization-estimate
- name: QuantizationJob
  property_count: 9
  slug: together-ai-quantization-job
- name: QuantizationRequest
  property_count: 1
  slug: together-ai-quantization-request
- name: QueueCancelRequest
  property_count: 2
  slug: together-ai-queue-cancel-request
- name: QueueCancelResponse
  property_count: 1
  slug: together-ai-queue-cancel-response
- name: QueueJobRequest
  property_count: 4
  slug: together-ai-queue-job-request
- name: QueueJobResponse
  property_count: 2
  slug: together-ai-queue-job-response
- name: QueueJobStatusResponse
  property_count: 12
  slug: together-ai-queue-job-status-response
- name: QueueMetricsResponse
  property_count: 3
  slug: together-ai-queue-metrics-response
- name: RegionListResponse_2
  property_count: 1
  slug: together-ai-region-list-response-2
- name: RegionListResponse
  property_count: 1
  slug: together-ai-region-list-response
- name: Remediation
  property_count: 20
  slug: together-ai-remediation
- name: RerankRequest
  property_count: 6
  slug: together-ai-rerank-request
- name: RerankResponse
  property_count: 5
  slug: together-ai-rerank-response
- name: ResponsesCreateRequest
  property_count: 20
  slug: together-ai-responses-create-request
- name: ResponsesObject
  property_count: 28
  slug: together-ai-responses-object
- name: ResponsesStreamEvent
  property_count: 11
  slug: together-ai-responses-stream-event
- name: RL.ForwardBackwardOperation
  property_count: 4
  slug: together-ai-rl-forward-backward-operation
- name: RL.InferenceCheckpointOperation
  property_count: 4
  slug: together-ai-rl-inference-checkpoint-operation
- name: RL.SampleOperation
  property_count: 4
  slug: together-ai-rl-sample-operation
- name: RL.StartTrainingSessionRequest
  property_count: 4
  slug: together-ai-rl-start-training-session-request
- name: RL.TrainingCheckpointOperation
  property_count: 4
  slug: together-ai-rl-training-checkpoint-operation
- name: RL.TrainingSession
  property_count: 11
  slug: together-ai-rl-training-session
- name: SecretResponseItem
  property_count: 8
  slug: together-ai-secret-response-item
- name: SessionListResponse
  property_count: 2
  slug: together-ai-session-list-response
- name: ShapingJobsList
  property_count: 2
  slug: together-ai-shaping-jobs-list
- name: SharedVolumeCreateRequest
  property_count: 3
  slug: together-ai-shared-volume-create-request
- name: SharedVolumeInfo
  property_count: 3
  slug: together-ai-shared-volume-info
- name: SignedURLResponse
  property_count: 1
  slug: together-ai-signed-urlresponse
- name: TrainingMethodDPO
  property_count: 6
  slug: together-ai-training-method-dpo
- name: TrainingMethodSFT
  property_count: 2
  slug: together-ai-training-method-sft
- name: UpdateDeploymentRequest
  property_count: 18
  slug: together-ai-update-deployment-request
- name: UpdateSecretRequest
  property_count: 4
  slug: together-ai-update-secret-request
- name: UpdateVolumeRequest
  property_count: 3
  slug: together-ai-update-volume-request
- name: v1ListRemediationsResponse
  property_count: 3
  slug: together-ai-v1-list-remediations-response
- name: v1Remediation
  property_count: 18
  slug: together-ai-v1-remediation
- name: Video job
  property_count: 10
  slug: together-ai-video-job
- name: VolumeResponseItem
  property_count: 10
  slug: together-ai-volume-response-item
- name: WhoamiResponse
  property_count: 0
  slug: together-ai-whoami-response
jsonld:
- class_count: 120
  name: Together Ai Context
  property_count: 299
  slug: together-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.together.ai over HTTP.
  name: Together AI MCP Server
  slug: together-ai
modified: '2026-05-29'
name: Together AI
nav: Providers
network: true
overview: 'Together AI publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 47 APIs, including Audio API, Batches API, Code Interpreter API, and 44 more. Tagged areas include Artificial Intelligence, LLM, Inference, Foundation Models, and GPU.


  The Together AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Together AI''s developer surface includes CLI, changelog, sandbox, authentication, documentation, engineering blog, pricing, and 59 more developer resources.'
plans:
- name: Together AI Plans Pricing
  plan_count: 8
  slug: together-ai-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 2
  name: Together AI Rate Limits
  slug: together-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: Together AI — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 8
  slug: together-ai-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Together AI API Rules
  rule_count: 63
  severity_counts:
    error: 37
    hint: 0
    info: 6
    warn: 20
  slug: together-ai-rules
score:
  band: exemplar
  composite: 72.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.47
      facet: regulatory
      mean: 17.9
      score: 41.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.18
  coverage:
    artifact_dirs: 38
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 78.9
    developer_ergonomics: 80.8
    discoverability: 91.7
    operational_transparency: 69.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 72.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 40.4
      total: 47
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 41.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/together-ai/together-ai-2026-06-20T195434.png
security:
- kind: authentication
  name: Together AI Authentication
  slug: together-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Together AI Domain Security
  slug: together-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Together AI Vulnerability Disclosure
  slug: together-ai-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Together AI Trust Center
  slug: together-ai-trust-center
  summary_line: ISO 27001:2022
skill_count: 2
skills:
- name: together-ai-batch-inference
  slug: together-ai-batch-inference
  url: https://artifacts.apis.io/together-ai/skills/together-ai-batch-inference.md
- name: together-ai-chat-completion
  slug: together-ai-chat-completion
  url: https://artifacts.apis.io/together-ai/skills/together-ai-chat-completion.md
slug: together-ai
tags:
- Artificial Intelligence
- LLM
- Inference
- Foundation Models
- GPU
- Open Source AI
website: https://www.together.ai/
---
