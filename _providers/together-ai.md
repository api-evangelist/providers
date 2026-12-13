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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: full
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.9
  scored_at: '2026-12-12'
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
  - id: audio-speech
    intent: Generate speech from text
    question: How do I turn text into spoken audio with a chosen voice?
  - id: realtime-tts
    intent: Open a real-time text-to-speech WebSocket
    question: How do I stream speech back from Together as I send text over a persistent WebSocket connection?
  - id: audio-transcriptions
    intent: Transcribe audio to text
    question: How do I turn an audio file into text?
  - id: audio-translations
    intent: Translate audio into English
    question: How do I translate a non-English audio recording into English?
  - id: realtime-transcription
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
  - id: completions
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
  - id: embeddings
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
  - id: GPUClusterService_List
    intent: List GPU clusters (legacy)
    question: Which GPU clusters do I have on the legacy compute API?
  - id: GPUClusterService_Create
    intent: Create a GPU cluster (legacy)
    question: How do I create an instant GPU cluster on the legacy compute API?
  - id: GPUClusterService_Get
    intent: Get a GPU cluster (legacy)
    question: What is the status of a GPU cluster on the legacy compute API?
  - id: GPUClusterService_Update
    intent: Update a GPU cluster (legacy)
    question: Can I change the number of GPUs on a GPU cluster via the legacy compute API?
  - id: GPUClusterService_Delete
    intent: Delete a GPU cluster
    question: How do I delete a GPU cluster I no longer use?
  - id: putApiV1GpuCluster
    intent: Update a GPU cluster (v1)
    question: Can I resize a GPU cluster through the v1 API?
  - id: postApiV1GpuCluster
    intent: Create a GPU cluster (v1)
    question: How do I create a GPU cluster through the v1 API?
  - id: getApiV1GpuClusterByClusterId
    intent: Get a GPU cluster (v1)
    question: What is the status of a GPU cluster on the v1 API?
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
  - id: cancelQueueJob
    intent: Cancel a pending queued job
    question: How do I cancel a job that is still waiting in the queue?
  - id: getQueueMetrics
    intent: Get pending and running job counts for a model
    question: How many jobs are waiting and running for a given model?
  - id: getQueueJobStatus
    intent: Check the status of a queued job
    question: Has my queued job finished yet?
  - id: submitQueueJob
    intent: Submit a job to the queue
    question: How do I send a long-running request to a model asynchronously?
  phrasing_ops: 4
  slug: together-ai-queue-api
- baseURL: https://api.together.ai/v1
  baseurl_source: declared
  description: The RegionService API from Together AI — 2 operation(s) for regionservice.
  name: Together AI RegionService API
  phrasing_intents:
  - id: RegionService_List
    intent: List compute regions and driver versions
    question: Which cloud regions and driver versions are available for compute?
  - id: getApiV1Regions
    intent: List regions and driver versions (v1 API)
    question: Which regions and driver versions does the v1 regions endpoint return?
  phrasing_ops: 2
  slug: together-ai-regionservice-api
- baseURL: https://api.together.ai/v1
  baseurl_source: declared
  description: The Rerank API from Together AI — 1 operation(s) for rerank.
  name: Together AI Rerank API
  phrasing_intents:
  - id: rerank
    intent: Rerank documents by relevance to a query
    question: How do I rank a list of documents by relevance to a search query?
  phrasing_ops: 1
  slug: together-ai-rerank-api
- baseURL: https://api.together.ai/v1
  baseurl_source: declared
  description: The RL API from Together AI — 14 operation(s) for rl.
  name: Together AI RL API
  phrasing_intents:
  - id: listTrainingSessions
    intent: List RL training sessions
    question: Which reinforcement learning training sessions have I started?
  - id: startTrainingSession
    intent: Start a reinforcement learning training session
    question: How do I start a reinforcement learning session to fine-tune a base model?
  - id: getTrainingSession
    intent: Get a reinforcement learning training session
    question: What are the details of one of my RL training sessions?
  - id: stopTrainingSession
    intent: Stop a reinforcement learning training session
    question: How do I stop a reinforcement learning training session early?
  - id: getForwardBackwardOperation
    intent: Check a forward-backward pass operation
    question: Did the forward-backward pass in my RL session complete?
  - id: getOptimStepOperation
    intent: Check an optimizer step operation
    question: Has the optimizer step in my RL session finished?
  - id: GetSample
    intent: Check a sample generation operation
    question: Did the text generation pass in my RL session finish?
  - id: forwardBackward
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
  - id: SharedVolumeService_List
    intent: List shared volumes (legacy)
    question: Which shared volumes exist in my cluster?
  - id: SharedVolumeService_Update
    intent: Resize a shared volume (legacy)
    question: How do I resize an existing shared volume through the legacy cluster API?
  - id: SharedVolumeService_Create
    intent: Create a shared volume (legacy)
    question: How do I create a shared volume for my cluster?
  - id: SharedVolumeService_Get
    intent: Get a shared volume (legacy)
    question: What size and status is a shared volume?
  - id: SharedVolumeService_Delete
    intent: Delete a shared volume (legacy)
    question: How do I delete a shared volume through the legacy cluster API?
  - id: putApiV1SharedVolume
    intent: Resize a shared volume (v1)
    question: Can I resize a shared volume with the v1 API?
  - id: postApiV1SharedVolume
    intent: Create a shared volume (v1)
    question: How do I create a shared volume with the v1 API?
  - id: getApiV1SharedVolumeByVolumeId
    intent: Get a shared volume (v1)
    question: What does the v1 API return for a shared volume?
  phrasing_ops: 10
  slug: together-ai-sharedvolumeservice-api
- baseURL: https://api.together.ai/v1
  baseurl_source: declared
  description: The Video API from Together AI — 2 operation(s) for video.
  name: Together AI Video API
  phrasing_intents:
  - id: retrieveVideo
    intent: Get a generated video's metadata
    question: What is the status of a video I generated?
  - id: createVideo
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
  - id: fetchVoices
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
artifact_total: 69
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
- group: other
  href: https://artifacts.apis.io/together-ai/capabilities/together-ai-capability-edges.yml
  title: ''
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
  title: ''
  type: AgentSkills
  url: https://github.com/togethercomputer/skills
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/togethercomputer/together-storage-claude-skills
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/togethercomputer/together-cookbook
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/togethercomputer/hurdle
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
layout: provider
mcp_servers:
- description: Remote MCP server at docs.together.ai over HTTP.
  name: Together AI MCP Server
  slug: together-ai
modified: '2026-05-29'
name: Together AI
nav: Providers
network: true
overview: 'Together AI publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Audio API, Batches API, Code Interpreter API, and 25 more. Tagged areas include Artificial Intelligence, LLM, Inference, Foundation Models, and GPU.


  The Together AI catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Together AI''s developer surface includes authentication, documentation, engineering blog, and 15 more developer resources.'
plans:
- name: Together AI Plans Pricing
  plan_count: 6
  slug: together-ai-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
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
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 17.9
      score: 16.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.7
  coverage:
    artifact_dirs: 21
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.1
  facets:
    access_clarity: 6.4
    contract_governance: 11.4
    contract_quality: 63.6
    developer_ergonomics: 36.5
    discoverability: 80.0
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 28
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 16.4
  schema_version: 0.35.0
  scored_at: '2026-12-12'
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
