---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: verified
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.6
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 112
  human_in_the_loop: 0
  name: Microsoft Azure AI Foundry Agentic Access
  operation_count: 193
  slug: azure-ai-foundry-agentic-access
  summary_line: 193 operations · 112 acting
api_count: 9
apis:
- description: REST API for managing Foundry projects, hubs, model deployments, agents, threads, runs, and evaluations. Authentication uses Microsoft Entra ID OAuth 2.0 bearer tokens (or API keys for inference endpo
  name: Azure AI Foundry REST API
  slug: foundry-api
- baseURL: https://management.azure.com/
  baseurl_source: declared
  description: Operations operations
  name: Microsoft Azure AI Foundry Operations API
  phrasing_intents:
  - id: MiscellaneousOperations_ListOperations
    intent: List all operations
    question: What operations does Document Intelligence support?
  - id: MiscellaneousOperations_GetDocumentModelBuildOperation
    intent: Get a document model build operation
    question: How do I check the status of a document model build?
  phrasing_ops: 2
  slug: microsoft-azure-ai-foundry-operations-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The AnalyzerResults API from Microsoft Azure AI Foundry — 2 operation(s) for analyzerresults.
  name: Microsoft Azure AI Foundry Analyzer Results API
  phrasing_intents:
  - id: ContentAnalyzers_GetResult
    intent: Get a content analysis result
    question: How do I fetch the extracted content from a multimodal analysis?
  - id: ContentAnalyzers_DeleteResult
    intent: Mark a content analysis result for deletion
    question: How do I delete an analysis result I no longer need?
  - id: ContentAnalyzers_GetResultFile
    intent: Download a file from a content analysis result
    question: Can I download a specific file attached to an analysis result?
  phrasing_ops: 3
  slug: azure-ai-foundry-analyzerresults-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The Analyzers API from Microsoft Azure AI Foundry — 7 operation(s) for analyzers.
  name: Microsoft Azure AI Foundry Analyzers API
  phrasing_intents:
  - id: ContentAnalyzers_List
    intent: List analyzers
    question: Which analyzers have I created for content understanding?
  - id: ContentAnalyzers_Get
    intent: Get an analyzer's properties
    question: What configuration does a specific analyzer have?
  - id: ContentAnalyzers_CreateOrReplace
    intent: Create or replace an analyzer
    question: How do I create a new analyzer for extracting fields from documents?
  - id: ContentAnalyzers_Update
    intent: Update an analyzer's description or tags
    question: Can I change the description of an existing analyzer?
  - id: ContentAnalyzers_Delete
    intent: Delete an analyzer
    question: How do I delete an analyzer I no longer use?
  - id: ContentAnalyzers_Analyze
    intent: Extract content and fields from text
    question: How do I extract fields from a document with an analyzer?
  - id: ContentAnalyzers_AnalyzeBinary
    intent: Extract content and fields from a binary document
    question: How do I analyze a PDF or image file with an analyzer?
  - id: ContentAnalyzers_Copy
    intent: Copy an analyzer to the current location
    question: Can I copy an analyzer over to the current location?
  phrasing_ops: 10
  slug: azure-ai-foundry-analyzers-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The Assistants API from Microsoft Azure AI Foundry — 2 operation(s) for assistants.
  name: Microsoft Azure AI Foundry Assistants API
  phrasing_intents:
  - id: ListAgents
    intent: List my AI agents
    question: Which AI assistants have I created?
  - id: CreateAgent
    intent: Create an AI agent
    question: How do I create an AI assistant with a system prompt?
  - id: GetAgent
    intent: Get an AI agent
    question: What model and tools does a specific agent use?
  - id: UpdateAgent
    intent: Update an AI agent
    question: How do I change an agent's instructions or tools?
  - id: DeleteAgent
    intent: Delete an AI agent
    question: How do I delete an AI assistant I no longer use?
  phrasing_ops: 5
  slug: azure-ai-foundry-assistants-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The Connections API from Microsoft Azure AI Foundry — 3 operation(s) for connections.
  name: Microsoft Azure AI Foundry Connections API
  phrasing_intents:
  - id: Connections_List
    intent: List connections in the project
    question: Which connections are set up in my AI Foundry project?
  - id: Connections_Get
    intent: Get a connection without credentials
    question: How do I look up a connection's details without its credentials?
  - id: Connections_GetWithCredentials
    intent: Get a connection with its credentials
    question: Can I fetch a connection's credentials along with its details?
  phrasing_ops: 3
  slug: azure-ai-foundry-connections-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The Datasets API from Microsoft Azure AI Foundry — 5 operation(s) for datasets.
  name: Microsoft Azure AI Foundry Datasets API
  phrasing_intents:
  - id: Datasets_ListLatest
    intent: List the latest version of each dataset
    question: Which version of each dataset is the latest?
  - id: Datasets_ListVersions
    intent: List all versions of a dataset
    question: What versions exist for a given dataset?
  - id: Datasets_GetVersion
    intent: Get a specific dataset version
    question: How do I fetch one specific version of a dataset?
  - id: Datasets_CreateOrUpdateVersion
    intent: Create or update a dataset version
    question: How do I upload data to a dataset version?
  - id: Datasets_DeleteVersion
    intent: Delete a dataset version
    question: Can I delete an old dataset version?
  - id: Datasets_GetCredentials
    intent: Get a SAS credential for a dataset version
    question: How do I get a SAS credential to access a dataset version's storage?
  - id: Datasets_StartPendingUploadVersion
    intent: Start a pending upload for a dataset version
    question: How do I begin uploading data to a dataset version?
  phrasing_ops: 7
  slug: azure-ai-foundry-datasets-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The Defaults API from Microsoft Azure AI Foundry — 1 operation(s) for defaults.
  name: Microsoft Azure AI Foundry Defaults API
  phrasing_intents:
  - id: ContentAnalyzers_GetDefaults
    intent: Get default settings for content analyzers
    question: What default settings does my content understanding resource use?
  - id: ContentAnalyzers_UpdateDefaults
    intent: Update default settings for content analyzers
    question: How do I change the default model deployments for content analyzers?
  phrasing_ops: 2
  slug: azure-ai-foundry-defaults-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The Deployments API from Microsoft Azure AI Foundry — 2 operation(s) for deployments.
  name: Microsoft Azure AI Foundry Deployments API
  phrasing_intents:
  - id: Deployments_List
    intent: List deployed models
    question: Which models are deployed in my project?
  - id: Deployments_Get
    intent: Get a deployed model
    question: How do I look up one deployed model by name?
  phrasing_ops: 2
  slug: azure-ai-foundry-deployments-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The Detect API from Microsoft Azure AI Foundry — 1 operation(s) for detect.
  name: Microsoft Azure AI Foundry Detect API
  phrasing_intents:
  - id: FaceDetectionOperations_DetectFromUrl
    intent: Detect faces in an image from a URL
    question: How do I find the faces in an image hosted on a web server?
  phrasing_ops: 1
  slug: azure-ai-foundry-detect-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The DetectLiveness Sessions API from Microsoft Azure AI Foundry — 2 operation(s) for detectliveness sessions.
  name: Microsoft Azure AI Foundry DetectLiveness Sessions API
  phrasing_intents:
  - id: LivenessSessionOperations_CreateLivenessSession
    intent: Create a detect-liveness session for a device
    question: How do I let a client device run liveness detection without full access?
  - id: LivenessSessionOperations_GetLivenessSessionResult
    intent: Get the result of a detect-liveness session
    question: Did the liveness check pass for a session?
  - id: LivenessSessionOperations_DeleteLivenessSession
    intent: Delete a detect-liveness session
    question: How do I revoke a client's detect-liveness session?
  phrasing_ops: 3
  slug: azure-ai-foundry-detectliveness-sessions-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The DetectLivenessWithVerify Sessions API from Microsoft Azure AI Foundry — 2 operation(s) for detectlivenesswithverify sessions.
  name: Microsoft Azure AI Foundry DetectLivenessWithVerify Sessions API
  phrasing_intents:
  - id: LivenessSessionOperations_CreateLivenessWithVerifySession
    intent: Create a liveness session with face verification
    question: How do I authorize a client device to do liveness detection without full resource access?
  - id: LivenessSessionOperations_GetLivenessWithVerifySessionResult
    intent: Get a liveness session's result
    question: Did the liveness check on a session pass?
  - id: LivenessSessionOperations_DeleteLivenessWithVerifySession
    intent: Delete a liveness session
    question: How do I revoke a client's liveness session token?
  phrasing_ops: 3
  slug: azure-ai-foundry-detectlivenesswithverify-sessions-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The DocumentClassifiers:authorizeCopy API from Microsoft Azure AI Foundry — 1 operation(s) for documentclassifiers:authorizecopy.
  name: Microsoft Azure AI Foundry Document Classifiers:authorize Copy API
  phrasing_intents:
  - id: DocumentClassifiers_AuthorizeClassifierCopy
    intent: Authorize copying a document classifier
    question: How do I copy a custom document classifier to another location?
  phrasing_ops: 1
  slug: azure-ai-foundry-documentclassifiers-authorizecopy-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The Evals API from Microsoft Azure AI Foundry — 6 operation(s) for evals.
  name: Microsoft Azure AI Foundry Evals API
  phrasing_intents:
  - id: OpenAIEvals_ListEvals
    intent: List OpenAI-style evaluations
    question: Which evaluations have I created for OpenAI-style model testing?
  - id: OpenAIEvals_CreateEval
    intent: Create an OpenAI-style evaluation
    question: How do I set up a new OpenAI-style evaluation with its own data source and criteria?
  - id: OpenAIEvals_GetEval
    intent: Get an OpenAI-style evaluation
    question: What data source and criteria does a particular OpenAI-style evaluation use?
  - id: OpenAIEvals_UpdateEval
    intent: Update an OpenAI-style evaluation
    question: Can I rename an OpenAI-style evaluation I already created?
  - id: OpenAIEvals_DeleteEval
    intent: Delete an OpenAI-style evaluation
    question: How do I delete an OpenAI-style evaluation?
  - id: OpenAIEvals_ListRuns
    intent: List runs of an OpenAI-style evaluation
    question: Which runs have been run against an OpenAI-style evaluation?
  - id: OpenAIEvals_CreateEvalRun
    intent: Run an OpenAI-style evaluation
    question: How do I run an OpenAI-style evaluation on a dataset?
  - id: OpenAIEvals_GetEvalRun
    intent: Get an OpenAI-style evaluation run
    question: What is the status of a run of my OpenAI-style evaluation?
  phrasing_ops: 12
  slug: azure-ai-foundry-evals-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The Facelists API from Microsoft Azure AI Foundry — 4 operation(s) for facelists.
  name: Microsoft Azure AI Foundry Facelists API
  phrasing_intents:
  - id: FaceListOperations_GetFaceLists
    intent: List face lists
    question: Which face lists exist in my subscription?
  - id: FaceListOperations_GetFaceList
    intent: Get a face list
    question: What faces are in a particular face list?
  - id: FaceListOperations_CreateFaceList
    intent: Create a face list
    question: How do I create a face list for face similarity matching?
  - id: FaceListOperations_UpdateFaceList
    intent: Update a face list
    question: Can I rename a face list or change its user data?
  - id: FaceListOperations_DeleteFaceList
    intent: Delete a face list
    question: How do I remove a face list I no longer need?
  - id: FaceListOperations_AddFaceListFaceFromUrl
    intent: Add a face to a face list from a URL
    question: How do I add a face to a face list from an image URL?
  - id: FaceListOperations_DeleteFaceListFace
    intent: Remove a face from a face list
    question: How do I remove one face from a face list?
  phrasing_ops: 7
  slug: azure-ai-foundry-facelists-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The Files API from Microsoft Azure AI Foundry — 3 operation(s) for files.
  name: Microsoft Azure AI Foundry Files API
  phrasing_intents:
  - id: Files_ListFiles
    intent: List uploaded files
    question: Which files have I uploaded to AI Foundry?
  - id: Files_UploadFile
    intent: Upload a file for agents or vision
    question: How do I upload a file so an agent can use it?
  - id: Files_GetFile
    intent: Get a file's metadata
    question: What purpose and size does a file have?
  - id: Files_DeleteFile
    intent: Delete an uploaded file
    question: Can I delete a file I uploaded by mistake?
  - id: Files_GetFileContent
    intent: Download a file's raw content
    question: How do I download the actual bytes of an uploaded file?
  phrasing_ops: 5
  slug: azure-ai-foundry-files-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The Findsimilars API from Microsoft Azure AI Foundry — 1 operation(s) for findsimilars.
  name: Microsoft Azure AI Foundry Findsimilars API
  phrasing_intents:
  - id: FaceRecognitionOperations_FindSimilar
    intent: Find faces similar to a query face
    question: How do I find other photos of a person from a single face?
  phrasing_ops: 1
  slug: azure-ai-foundry-findsimilars-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The Group API from Microsoft Azure AI Foundry — 1 operation(s) for group.
  name: Microsoft Azure AI Foundry Group API
  phrasing_intents:
  - id: FaceRecognitionOperations_Group
    intent: Group similar faces into face groups
    question: How do I group a batch of detected faces into face groups?
  phrasing_ops: 1
  slug: azure-ai-foundry-group-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The Identify API from Microsoft Azure AI Foundry — 1 operation(s) for identify.
  name: Microsoft Azure AI Foundry Identify API
  phrasing_intents:
  - id: FaceRecognitionOperations_IdentifyFromPersonGroup
    intent: Identify faces against a person group
    question: How do I find which person in a person group a detected face matches?
  phrasing_ops: 1
  slug: azure-ai-foundry-identify-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The Imageanalysis:analyze API from Microsoft Azure AI Foundry — 1 operation(s) for imageanalysis:analyze.
  name: Microsoft Azure AI Foundry Imageanalysis:analyze API
  phrasing_intents:
  - id: AnalyzeFromImageData
    intent: Analyze an image for captions, tags and more
    question: How do I get a caption and tags for an image I upload?
  phrasing_ops: 1
  slug: azure-ai-foundry-imageanalysis-analyze-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The Indexes API from Microsoft Azure AI Foundry — 3 operation(s) for indexes.
  name: Microsoft Azure AI Foundry Indexes API
  phrasing_intents:
  - id: Indexes_ListLatest
    intent: List the latest version of each index
    question: Which index version is the latest for each index?
  - id: Indexes_ListVersions
    intent: List all versions of an index
    question: What versions exist for a given index?
  - id: Indexes_GetVersion
    intent: Get a specific index version
    question: How do I fetch one particular version of an index?
  - id: Indexes_CreateOrUpdateVersion
    intent: Create or update an index version
    question: How do I create a new version of an index?
  - id: Indexes_DeleteVersion
    intent: Delete an index version
    question: Can I delete an old version of an index?
  phrasing_ops: 5
  slug: azure-ai-foundry-indexes-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The Info API from Microsoft Azure AI Foundry — 1 operation(s) for info.
  name: Microsoft Azure AI Foundry Info API
  phrasing_intents:
  - id: MiscellaneousOperations_GetResourceDetails
    intent: Get information about the current resource
    question: What details are available about the resource I'm calling?
  phrasing_ops: 1
  slug: azure-ai-foundry-info-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The Largefacelists API from Microsoft Azure AI Foundry — 6 operation(s) for largefacelists.
  name: Microsoft Azure AI Foundry Largefacelists API
  phrasing_intents:
  - id: FaceListOperations_GetLargeFaceLists
    intent: List large face lists
    question: Which large face lists exist in my Azure AI Foundry account?
  - id: FaceListOperations_GetLargeFaceList
    intent: Get a large face list
    question: What name and recognition model does one large face list have?
  - id: FaceListOperations_CreateLargeFaceList
    intent: Create a large face list
    question: How do I create a large face list for storing celebrity faces?
  - id: FaceListOperations_UpdateLargeFaceList
    intent: Rename or update a large face list
    question: Can I rename a large face list or change its user data?
  - id: FaceListOperations_DeleteLargeFaceList
    intent: Delete a large face list
    question: How do I delete a large face list I no longer use?
  - id: FaceListOperations_GetLargeFaceListFaces
    intent: List faces in a large face list
    question: Which faces are stored in a given large face list?
  - id: FaceListOperations_AddLargeFaceListFaceFromUrl
    intent: Add a face to a large face list from a URL
    question: How do I add a celebrity's face to a large face list from an image URL?
  - id: FaceListOperations_GetLargeFaceListFace
    intent: Get a face in a large face list
    question: What user data is stored on one face in a large face list?
  phrasing_ops: 12
  slug: azure-ai-foundry-largefacelists-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The Largepersongroups API from Microsoft Azure AI Foundry — 8 operation(s) for largepersongroups.
  name: Microsoft Azure AI Foundry Largepersongroups API
  phrasing_intents:
  - id: PersonGroupOperations_GetLargePersonGroups
    intent: List large person groups
    question: Which large person groups exist in my face list?
  - id: PersonGroupOperations_GetLargePersonGroup
    intent: Get a large person group
    question: What name and recognition model does a large person group have?
  - id: PersonGroupOperations_CreateLargePersonGroup
    intent: Create a large person group
    question: How do I create a large person group for many people?
  - id: PersonGroupOperations_UpdateLargePersonGroup
    intent: Update a large person group
    question: Can I rename a large person group?
  - id: PersonGroupOperations_DeleteLargePersonGroup
    intent: Delete a large person group
    question: How do I delete a large person group?
  - id: PersonGroupOperations_GetLargePersonGroupPersons
    intent: List persons in a large person group
    question: Who is in a large person group?
  - id: PersonGroupOperations_CreateLargePersonGroupPerson
    intent: Add a person to a large person group
    question: How do I add a person to a large person group?
  - id: PersonGroupOperations_GetLargePersonGroupPerson
    intent: Get a person in a large person group
    question: What name and face features does a person in a large person group have?
  phrasing_ops: 16
  slug: azure-ai-foundry-largepersongroups-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The RadiologyInsights API from Microsoft Azure AI Foundry — 1 operation(s) for radiologyinsights.
  name: Microsoft Azure AI Foundry Radiology Insights API
  phrasing_intents:
  - id: RadiologyInsights_GetJob
    intent: Get a radiology insights job
    question: Has my radiology insights job finished processing?
  - id: RadiologyInsights_CreateJob
    intent: Create a radiology insights job
    question: How do I start a radiology insights job for a patient?
  phrasing_ops: 2
  slug: azure-ai-foundry-radiologyinsights-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The SessionImages API from Microsoft Azure AI Foundry — 1 operation(s) for sessionimages.
  name: Microsoft Azure AI Foundry Session Images API
  phrasing_intents:
  - id: LivenessSessionOperations_GetSessionImage
    intent: Get a session image from a liveness session
    question: How do I retrieve a photo stored during a liveness session?
  phrasing_ops: 1
  slug: azure-ai-foundry-sessionimages-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The Threads API from Microsoft Azure AI Foundry — 11 operation(s) for threads.
  name: Microsoft Azure AI Foundry Threads API
  phrasing_intents:
  - id: Threads_ListThreads
    intent: List my agent threads
    question: Which agent threads have I created?
  - id: Threads_CreateThread
    intent: Create an agent thread
    question: How do I start a new agent thread?
  - id: Threads_GetThread
    intent: Get an agent thread
    question: What is stored in a particular agent thread?
  - id: Threads_UpdateThread
    intent: Update an agent thread
    question: Can I change the tools a thread uses?
  - id: Threads_DeleteThread
    intent: Delete an agent thread
    question: How do I delete an agent thread?
  - id: Messages_ListMessages
    intent: List messages on a thread
    question: What messages are in a particular thread?
  - id: Messages_CreateMessage
    intent: Add a message to a thread
    question: How do I post a new message to an agent thread?
  - id: Messages_GetMessage
    intent: Get a message in a thread
    question: How do I read one message from an Assistant thread?
  phrasing_ops: 19
  slug: azure-ai-foundry-threads-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The Vector Stores API from Microsoft Azure AI Foundry — 8 operation(s) for vector stores.
  name: Microsoft Azure AI Foundry Vector Stores API
  phrasing_intents:
  - id: VectorStores_ListVectorStores
    intent: List vector stores
    question: Which vector stores exist in my AI Foundry deployment?
  - id: VectorStores_CreateVectorStore
    intent: Create a vector store
    question: How do I create a vector store to hold my embeddings?
  - id: VectorStores_GetVectorStore
    intent: Get a vector store
    question: What are the details of one vector store?
  - id: VectorStores_ModifyVectorStore
    intent: Update a vector store
    question: Can I rename an existing vector store?
  - id: VectorStores_DeleteVectorStore
    intent: Delete a vector store
    question: How do I delete a vector store I no longer use?
  - id: VectorStoreFileBatches_CreateVectorStoreFileBatch
    intent: Add files to a vector store in a batch
    question: How do I load many files into a vector store at once?
  - id: VectorStoreFileBatches_GetVectorStoreFileBatch
    intent: Get a vector store file batch
    question: What is the status of a file batch I added to a vector store?
  - id: VectorStoreFileBatches_CancelVectorStoreFileBatch
    intent: Cancel a vector store file batch
    question: Can I stop a vector store file batch that is still processing?
  phrasing_ops: 13
  slug: azure-ai-foundry-vector-stores-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The Verify API from Microsoft Azure AI Foundry — 1 operation(s) for verify.
  name: Microsoft Azure AI Foundry Verify API
  phrasing_intents:
  - id: FaceRecognitionOperations_VerifyFaceToFace
    intent: Verify two faces belong to the same person
    question: Can I check whether two face IDs match the same person?
  phrasing_ops: 1
  slug: azure-ai-foundry-verify-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The Document Classifiers API from Microsoft Azure AI Foundry — 5 operation(s) for document classifiers.
  name: Microsoft Azure AI Foundry Document Classifiers API
  phrasing_intents:
  - id: DocumentClassifiers_ListClassifiers
    intent: List document classifiers
    question: Which document classifiers have I trained?
  - id: DocumentClassifiers_GetClassifier
    intent: Get a document classifier
    question: What details are stored for one of my classifiers?
  - id: DocumentClassifiers_DeleteClassifier
    intent: Delete a document classifier
    question: How do I delete a classifier I no longer use?
  - id: DocumentClassifiers_ClassifyDocumentFromStream
    intent: Classify a document with a classifier
    question: How do I classify a form or receipt with my classifier?
  - id: DocumentClassifiers_CopyClassifierTo
    intent: Copy a classifier to another resource
    question: How do I copy a classifier to a different Azure resource?
  - id: DocumentClassifiers_GetClassifyResult
    intent: Get a classifier's classification result
    question: How do I fetch the results of a document classification?
  phrasing_ops: 6
  slug: azure-ai-foundry-document-classifiers-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The Document Classifiers:build API from Microsoft Azure AI Foundry — 1 operation(s) for document classifiers:build.
  name: Microsoft Azure AI Foundry Document Classifiers:build API
  phrasing_intents:
  - id: DocumentClassifiers_BuildClassifier
    intent: Build a custom document classifier
    question: How do I train a custom classifier on my own document types?
  phrasing_ops: 1
  slug: azure-ai-foundry-document-classifiers-build-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The Document Models API from Microsoft Azure AI Foundry — 10 operation(s) for document models.
  name: Microsoft Azure AI Foundry Document Models API
  phrasing_intents:
  - id: DocumentModels_ListModels
    intent: List custom document models
    question: Which custom document models have I trained?
  - id: DocumentModels_AnalyzeDocumentFromStream
    intent: Analyze a document with a custom model
    question: How do I extract structured data from a scanned receipt with my custom model?
  - id: DocumentModels_AnalyzeBatchDocuments
    intent: Analyze a batch of documents
    question: How do I process many invoices with my custom model at once?
  - id: DocumentModels_GetModel
    intent: Get a custom document model
    question: What details are stored on one of my custom document models?
  - id: DocumentModels_DeleteModel
    intent: Delete a custom document model
    question: How do I delete a custom document model I no longer need?
  - id: DocumentModels_CopyModelTo
    intent: Copy a custom document model to another resource
    question: How do I copy a trained document model to another Azure resource?
  - id: DocumentModels_ListAnalyzeBatchResults
    intent: List batch document analysis results
    question: Which batch analyses have I run on a model?
  - id: DocumentModels_GetAnalyzeBatchResult
    intent: Get one batch document analysis result
    question: How do I fetch the results of a single batch analysis?
  phrasing_ops: 13
  slug: azure-ai-foundry-document-models-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The Document Models:authorize Copy API from Microsoft Azure AI Foundry — 1 operation(s) for document models:authorize copy.
  name: Microsoft Azure AI Foundry Document Models:authorize Copy API
  phrasing_intents:
  - id: DocumentModels_AuthorizeModelCopy
    intent: Authorize copying a document model
    question: How do I copy a custom document model into this location?
  phrasing_ops: 1
  slug: azure-ai-foundry-document-models-authorize-copy-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The Document Models:build API from Microsoft Azure AI Foundry — 1 operation(s) for document models:build.
  name: Microsoft Azure AI Foundry Document Models:build API
  phrasing_intents:
  - id: DocumentModels_BuildModel
    intent: Build a custom document analysis model
    question: How do I train a custom model to extract data from my invoices and forms?
  phrasing_ops: 1
  slug: azure-ai-foundry-document-models-build-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The Document Models:compose API from Microsoft Azure AI Foundry — 1 operation(s) for document models:compose.
  name: Microsoft Azure AI Foundry Document Models:compose API
  phrasing_intents:
  - id: DocumentModels_ComposeModel
    intent: Compose a document model from existing models
    question: How do I combine several existing document models into one?
  phrasing_ops: 1
  slug: azure-ai-foundry-document-models-compose-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: The Person Groups API from Microsoft Azure AI Foundry — 8 operation(s) for person groups.
  name: Microsoft Azure AI Foundry Person Groups API
  phrasing_intents:
  - id: PersonGroupOperations_GetPersonGroups
    intent: List person groups
    question: Which person groups exist in my Face API subscription?
  - id: PersonGroupOperations_GetPersonGroup
    intent: Get a person group
    question: What name and user data does a person group have?
  - id: PersonGroupOperations_CreatePersonGroup
    intent: Create a person group
    question: How do I create a container for storing many people's face features?
  - id: PersonGroupOperations_UpdatePersonGroup
    intent: Update a person group
    question: Can I rename an existing person group?
  - id: PersonGroupOperations_DeletePersonGroup
    intent: Delete a person group
    question: How do I delete a person group and all its people?
  - id: PersonGroupOperations_GetPersonGroupPersons
    intent: List the people in a person group
    question: Who are the people in a given person group?
  - id: PersonGroupOperations_CreatePersonGroupPerson
    intent: Add a person to a person group
    question: How do I add a new person to a person group?
  - id: PersonGroupOperations_GetPersonGroupPerson
    intent: Get a person in a person group
    question: What name and face IDs are stored for a person in a person group?
  phrasing_ops: 16
  slug: azure-ai-foundry-person-groups-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: Chat-formatted text generation
  name: Microsoft Azure AI Foundry Chat Completions API
  slug: azure-ai-foundry-chat-completions-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: Plain text completions
  name: Microsoft Azure AI Foundry Completions API
  slug: azure-ai-foundry-completions-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: Typed decisions over one state with Microsoft-Decision-1.
  name: Microsoft Azure AI Foundry Decisions API
  slug: azure-ai-foundry-decisions-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: Vector embeddings for text
  name: Microsoft Azure AI Foundry Embeddings API
  slug: azure-ai-foundry-embeddings-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: Image generation
  name: Microsoft Azure AI Foundry Images API
  slug: azure-ai-foundry-images-api
- baseURL: https://{your-resource-name}.services.ai.azure.com
  baseurl_source: declared
  description: Model and deployment metadata
  name: Microsoft Azure AI Foundry Models API
  slug: azure-ai-foundry-models-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Workspaces operations
  name: Microsoft Azure AI Foundry Workspaces API
  slug: azure-ai-foundry-workspaces-api
artifact_total: 152
asyncapis:
- description: ''
  name: Azure Ai Foundry Webhooks
  slug: azure-ai-foundry-webhooks
collections:
- collection_type: open
  name: Azure AI Foundry Model Inference REST Chat Completions API
  slug: open-azure-ai-foundry-chat-completions-api
- collection_type: open
  name: Azure AI Foundry Model Inference REST Chat Completions API
  slug: open-azure-ai-foundry-completions-api
- collection_type: open
  name: Azure AI Foundry Model Inference REST Chat Completions Embeddings API
  slug: open-azure-ai-foundry-embeddings-api
- collection_type: open
  name: Azure AI Foundry Model Inference REST Chat Completions Images API
  slug: open-azure-ai-foundry-images-api
- collection_type: open
  name: Azure AI Foundry Model Inference REST Chat Completions Models API
  slug: open-azure-ai-foundry-models-api
- collection_type: open
  name: Azure AI Foundry Model Inference REST API
  slug: open-azure-ai-foundry
common:
- group: commercial
  href: https://artifacts.apis.io/azure-ai-foundry/finops/azure-ai-foundry-finops.yml
  title: ''
  type: FinOps
  url: finops/azure-ai-foundry-finops.yml
- group: operate
  href: https://artifacts.apis.io/azure-ai-foundry/rate-limits/azure-ai-foundry-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/azure-ai-foundry-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/azure-ai-foundry/rules/azure-ai-foundry-rules.yml
  title: ''
  type: Spectral
  url: rules/azure-ai-foundry-rules.yml
- group: design
  href: https://artifacts.apis.io/azure-ai-foundry/json-ld/azure-ai-foundry-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/azure-ai-foundry-context.jsonld
- group: design
  href: https://artifacts.apis.io/azure-ai-foundry/vocabulary/azure-ai-foundry-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/azure-ai-foundry-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/azure-ai-foundry/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/azure-ai-foundry/asyncapi/azure-ai-foundry-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/azure-ai-foundry-webhooks.yml
- group: design
  href: https://artifacts.apis.io/azure-ai-foundry/data-model/azure-ai-foundry-data-model.yml
  title: ''
  type: DataModel
  url: data-model/azure-ai-foundry-data-model.yml
- group: build
  href: https://artifacts.apis.io/azure-ai-foundry/cli/azure-ai-foundry-cli.yml
  title: ''
  type: CLI
  url: cli/azure-ai-foundry-cli.yml
- group: operate
  href: https://artifacts.apis.io/azure-ai-foundry/changelog/azure-ai-foundry-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/azure-ai-foundry-changelog.yml
- group: design
  href: https://artifacts.apis.io/azure-ai-foundry/conventions/azure-ai-foundry-conventions.yml
  title: ''
  type: Conventions
  url: conventions/azure-ai-foundry-conventions.yml
- group: design
  href: https://artifacts.apis.io/azure-ai-foundry/lifecycle/azure-ai-foundry-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/azure-ai-foundry-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/azure-ai-foundry/errors/azure-ai-foundry-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/azure-ai-foundry-error-codes.yml
- group: design
  href: https://artifacts.apis.io/azure-ai-foundry/errors/azure-ai-foundry-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/azure-ai-foundry-problem-types.yml
- group: design
  href: https://artifacts.apis.io/azure-ai-foundry/conformance/azure-ai-foundry-conformance.yml
  title: ''
  type: Conformance
  url: conformance/azure-ai-foundry-conformance.yml
- group: agent
  href: https://artifacts.apis.io/azure-ai-foundry/llms/azure-ai-foundry-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/azure-ai-foundry-llms.txt
- group: build
  href: https://artifacts.apis.io/azure-ai-foundry/mcp/azure-ai-foundry-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/azure-ai-foundry-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/azure-ai-foundry/well-known/azure-ai-foundry-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/azure-ai-foundry-www-security.txt
- group: agent
  href: https://artifacts.apis.io/azure-ai-foundry/well-known/azure-ai-foundry-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/azure-ai-foundry-well-known.yml
- group: other
  href: https://artifacts.apis.io/azure-ai-foundry/hosts/azure-ai-foundry-hosts.yml
  title: ''
  type: Hosts
  url: hosts/azure-ai-foundry-hosts.yml
- group: build
  href: https://artifacts.apis.io/azure-ai-foundry/integrations/azure-ai-foundry-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/azure-ai-foundry-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/azure-ai-foundry/vendors/azure-ai-foundry-vendors.yml
  title: ''
  type: Vendors
  url: vendors/azure-ai-foundry-vendors.yml
- group: build
  href: https://artifacts.apis.io/azure-ai-foundry/packages/azure-ai-foundry-packages.yml
  title: ''
  type: Packages
  url: packages/azure-ai-foundry-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/adaptive-cards/sdk/rendering-cards/android/getting-started
- group: commercial
  href: https://artifacts.apis.io/azure-ai-foundry/plans/azure-ai-foundry-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/azure-ai-foundry-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/azure-ai-foundry/capabilities/azure-ai-foundry-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/azure-ai-foundry-capability-edges.yml
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.azure.com/
- group: agent
  title: ''
  type: MCPServer
  url: https://github.com/Azure/ai-foundry-isv-mcp-agent
- group: agent
  href: https://artifacts.apis.io/azure-ai-foundry/agentic-access/azure-ai-foundry-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/azure-ai-foundry-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/azure-ai-foundry/security/azure-ai-foundry-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/azure-ai-foundry-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/azure-ai-foundry/security/azure-ai-foundry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/azure-ai-foundry-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/azure-ai-foundry/authentication/azure-ai-foundry-authentication.yml
  title: ''
  type: Authentication
  url: authentication/azure-ai-foundry-authentication.yml
- group: auth
  href: https://artifacts.apis.io/azure-ai-foundry/scopes/azure-ai-foundry-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/azure-ai-foundry-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/azure-ai-foundry
- group: company
  title: ''
  type: Website
  url: https://azure.microsoft.com/en-us/products/ai-foundry/
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/ai-foundry/
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/ai-foundry/
- group: start
  title: ''
  type: Signup
  url: https://azure.microsoft.com/en-us/free/
- group: agent
  title: ''
  type: LlmsText
  url: https://ai.azure.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://azure.microsoft.com/en-us/blog/feed/atom/
- group: commercial
  href: https://artifacts.apis.io/azure-ai-foundry/terms/azure-ai-foundry-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/azure-ai-foundry-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/azure-ai-foundry/eligibility/azure-ai-foundry-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/azure-ai-foundry-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/azure-ai-foundry/ai-preferences/azure-ai-foundry-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/azure-ai-foundry-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/azure-ai-foundry/data-license/azure-ai-foundry-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/azure-ai-foundry-data-license.yml
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/azure/terraform-azurerm-avm-ptn-aiml-ai-foundry
created: '2026-05-11'
description: Microsoft Azure AI Foundry (formerly Azure AI Studio) is an end-to-end platform for building, optimizing, evaluating, and governing AI applications and agents at scale. It provides access to Foundry Models (including Azure OpenAI and open-source models), the Foundry Agent Service, content safety, observability, and responsible AI tooling. The Foundry REST APIs and Azure SDKs use Microsoft Entra ID OAuth 2.0 bearer tokens or API keys for authentication.
finops:
- has_sources: true
  method: derived
  name: Microsoft Azure AI Foundry Finops
  primary_unit: ''
  service_category: ''
  slug: azure-ai-foundry-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/azure-ai-foundry.png
json_schemas:
- name: AddFaceFromUrlRequest
  property_count: 1
  slug: azure-ai-foundry-add-face-from-url-request
- name: AddFaceResult
  property_count: 1
  slug: azure-ai-foundry-add-face-result
- name: AgentDeletionStatus
  property_count: 3
  slug: azure-ai-foundry-agent-deletion-status
- name: Agent
  property_count: 13
  slug: azure-ai-foundry-agent
- name: AnalyzeBatchDocumentsRequest
  property_count: 5
  slug: azure-ai-foundry-analyze-batch-documents-request
- name: AnalyzeBatchOperation
  property_count: 7
  slug: azure-ai-foundry-analyze-batch-operation
- name: AnalyzeOperation
  property_count: 5
  slug: azure-ai-foundry-analyze-operation
- name: AnalyzeRequest
  property_count: 2
  slug: azure-ai-foundry-analyze-request
- name: AssetCredentialResponse
  property_count: 1
  slug: azure-ai-foundry-asset-credential-response
- name: AuthorizeClassifierCopyRequest
  property_count: 3
  slug: azure-ai-foundry-authorize-classifier-copy-request
- name: AuthorizeCopyRequest
  property_count: 3
  slug: azure-ai-foundry-authorize-copy-request
- name: Azure.Core.uuid
  property_count: 0
  slug: azure-ai-foundry-azure-core-uuid
- name: BuildDocumentClassifierRequest
  property_count: 5
  slug: azure-ai-foundry-build-document-classifier-request
- name: BuildDocumentModelRequest
  property_count: 8
  slug: azure-ai-foundry-build-document-model-request
- name: ChatCompletionRequest
  property_count: 12
  slug: azure-ai-foundry-chat-completion-request
- name: ChatCompletionResponse
  property_count: 6
  slug: azure-ai-foundry-chat-completion-response
- name: ClassifierCopyAuthorization
  property_count: 6
  slug: azure-ai-foundry-classifier-copy-authorization
- name: ComposeDocumentModelRequest
  property_count: 6
  slug: azure-ai-foundry-compose-document-model-request
- name: Connection
  property_count: 7
  slug: azure-ai-foundry-connection
- name: ContentAnalyzerAnalyzeOperationStatus
  property_count: 5
  slug: azure-ai-foundry-content-analyzer-analyze-operation-status
- name: ContentAnalyzerOperationStatus
  property_count: 5
  slug: azure-ai-foundry-content-analyzer-operation-status
- name: ContentAnalyzer
  property_count: 15
  slug: azure-ai-foundry-content-analyzer
- name: ContentUnderstandingDefaultsMergePatchUpdate
  property_count: 1
  slug: azure-ai-foundry-content-understanding-defaults-merge-patch-update
- name: ContentUnderstandingDefaults
  property_count: 1
  slug: azure-ai-foundry-content-understanding-defaults
- name: CopyAuthorization
  property_count: 3
  slug: azure-ai-foundry-copy-authorization
- name: CopyRequest
  property_count: 3
  slug: azure-ai-foundry-copy-request
- name: CreateAgentOptions
  property_count: 10
  slug: azure-ai-foundry-create-agent-options
- name: CreateCollectionRequest
  property_count: 3
  slug: azure-ai-foundry-create-collection-request
- name: CreateEvalRequest
  property_count: 5
  slug: azure-ai-foundry-create-eval-request
- name: CreateEvalRunRequest
  property_count: 4
  slug: azure-ai-foundry-create-eval-run-request
- name: CreateLivenessSessionContent
  property_count: 6
  slug: azure-ai-foundry-create-liveness-session-content
- name: DatasetVersion
  property_count: 9
  slug: azure-ai-foundry-dataset-version
- name: DecisionRequest
  property_count: 3
  slug: azure-ai-foundry-decision-request
- name: DecisionResponse
  property_count: 3
  slug: azure-ai-foundry-decision-response
- name: Deployment
  property_count: 2
  slug: azure-ai-foundry-deployment
- name: DocumentClassifierDetails
  property_count: 9
  slug: azure-ai-foundry-document-classifier-details
- name: DocumentIntelligenceResourceDetails
  property_count: 1
  slug: azure-ai-foundry-document-intelligence-resource-details
- name: DocumentModelBuildOperationDetails
  property_count: 11
  slug: azure-ai-foundry-document-model-build-operation-details
- name: DocumentModelDetails
  property_count: 15
  slug: azure-ai-foundry-document-model-details
- name: EvalRunOutputItem
  property_count: 10
  slug: azure-ai-foundry-eval-run-output-item
- name: EvalRun
  property_count: 17
  slug: azure-ai-foundry-eval-run
- name: Eval
  property_count: 10
  slug: azure-ai-foundry-eval
- name: FaceDetectionResult
  property_count: 5
  slug: azure-ai-foundry-face-detection-result
- name: FaceListItem
  property_count: 4
  slug: azure-ai-foundry-face-list-item
- name: FaceList
  property_count: 5
  slug: azure-ai-foundry-face-list
- name: FileDeletionStatus
  property_count: 3
  slug: azure-ai-foundry-file-deletion-status
- name: FileInfo
  property_count: 8
  slug: azure-ai-foundry-file-info
- name: FileListResponse
  property_count: 2
  slug: azure-ai-foundry-file-list-response
- name: FindSimilarResult
  property_count: 3
  slug: azure-ai-foundry-find-similar-result
- name: GroupingResult
  property_count: 2
  slug: azure-ai-foundry-grouping-result
- name: IdentificationResult
  property_count: 2
  slug: azure-ai-foundry-identification-result
- name: ImageAnalysisResult
  property_count: 9
  slug: azure-ai-foundry-image-analysis-result
- name: Index
  property_count: 6
  slug: azure-ai-foundry-index
- name: LargeFaceListFace
  property_count: 2
  slug: azure-ai-foundry-large-face-list-face
- name: LargeFaceList
  property_count: 4
  slug: azure-ai-foundry-large-face-list
- name: LargePersonGroupPersonFace
  property_count: 2
  slug: azure-ai-foundry-large-person-group-person-face
- name: LargePersonGroupPerson
  property_count: 4
  slug: azure-ai-foundry-large-person-group-person
- name: LargePersonGroup
  property_count: 4
  slug: azure-ai-foundry-large-person-group
- name: LivenessSession
  property_count: 5
  slug: azure-ai-foundry-liveness-session
- name: LivenessWithVerifySession
  property_count: 5
  slug: azure-ai-foundry-liveness-with-verify-session
- name: ModelCopyAuthorization
  property_count: 6
  slug: azure-ai-foundry-model-copy-authorization
- name: OperationList
  property_count: 2
  slug: azure-ai-foundry-operation-list
- name: PagedAnalyzeBatchOperation
  property_count: 2
  slug: azure-ai-foundry-paged-analyze-batch-operation
- name: PagedConnection
  property_count: 2
  slug: azure-ai-foundry-paged-connection
- name: PagedDatasetVersion
  property_count: 2
  slug: azure-ai-foundry-paged-dataset-version
- name: PagedDeployment
  property_count: 2
  slug: azure-ai-foundry-paged-deployment
- name: PagedDocumentClassifierDetails
  property_count: 2
  slug: azure-ai-foundry-paged-document-classifier-details
- name: PagedDocumentIntelligenceOperationDetails
  property_count: 2
  slug: azure-ai-foundry-paged-document-intelligence-operation-details
- name: PagedIndex
  property_count: 2
  slug: azure-ai-foundry-paged-index
- name: PendingUploadRequest
  property_count: 3
  slug: azure-ai-foundry-pending-upload-request
- name: PendingUploadResponse
  property_count: 4
  slug: azure-ai-foundry-pending-upload-response
- name: PersonGroupPersonFace
  property_count: 2
  slug: azure-ai-foundry-person-group-person-face
- name: PersonGroupPerson
  property_count: 4
  slug: azure-ai-foundry-person-group-person
- name: PersonGroup
  property_count: 4
  slug: azure-ai-foundry-person-group
- name: RadiologyInsightsJob
  property_count: 8
  slug: azure-ai-foundry-radiology-insights-job
- name: ResourceList
  property_count: 2
  slug: azure-ai-foundry-resource-list
- name: Resource
  property_count: 6
  slug: azure-ai-foundry-resource
- name: ThreadRun
  property_count: 28
  slug: azure-ai-foundry-thread-run
- name: TrainingResult
  property_count: 5
  slug: azure-ai-foundry-training-result
- name: UpdateAgentOptions
  property_count: 10
  slug: azure-ai-foundry-update-agent-options
- name: UpdateEvalParametersBody
  property_count: 3
  slug: azure-ai-foundry-update-eval-parameters-body
- name: UserDefinedFieldsForUpdate
  property_count: 2
  slug: azure-ai-foundry-user-defined-fields-for-update
- name: VectorStoreFileBatch
  property_count: 6
  slug: azure-ai-foundry-vector-store-file-batch
- name: VectorStoreFileDeletionStatus
  property_count: 3
  slug: azure-ai-foundry-vector-store-file-deletion-status
- name: VectorStoreFile
  property_count: 8
  slug: azure-ai-foundry-vector-store-file
- name: VectorStoreOptions
  property_count: 6
  slug: azure-ai-foundry-vector-store-options
- name: VectorStore
  property_count: 11
  slug: azure-ai-foundry-vector-store
- name: VectorStoreUpdateOptions
  property_count: 3
  slug: azure-ai-foundry-vector-store-update-options
- name: VerificationResult
  property_count: 2
  slug: azure-ai-foundry-verification-result
jsonld:
- class_count: 12
  name: Azure Ai Foundry Context
  property_count: 35
  slug: azure-ai-foundry-context
layout: provider
mcp_servers:
- description: ''
  name: Microsoft Azure AI Foundry MCP Server
  slug: ai-foundry-isv-mcp-agent
modified: '2026-05-11'
name: Microsoft Azure AI Foundry
nav: Providers
network: true
overview: 'Microsoft Azure AI Foundry publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 43 APIs, including Operations API, Analyzer Results API, Analyzers API, and 40 more. Tagged areas include Artificial Intelligence, Generative AI, AI Agents, Foundation Models, and Machine Learning.


  The Microsoft Azure AI Foundry catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Microsoft Azure AI Foundry''s developer surface includes CLI, changelog, getting-started guide, developer portal, support, authentication, documentation, and 44 more developer resources.'
plans:
- name: Microsoft Azure AI Foundry Plans Pricing
  plan_count: 0
  slug: azure-ai-foundry-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 6
  name: Microsoft Azure AI Foundry Rate Limits
  slug: azure-ai-foundry-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Microsoft Azure AI Foundry API Rules
  rule_count: 55
  severity_counts:
    error: 35
    hint: 0
    info: 6
    warn: 14
  slug: azure-ai-foundry-rules
scopes:
- name: Microsoft Azure AI Foundry Scopes
  scope_count: 3
  slug: azure-ai-foundry-scopes
  summary_line: 3 scopes · implicit/clientCredentials
score:
  band: exemplar
  composite: 67.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.91
      facet: regulatory
      mean: 17.9
      score: 37.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 62.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.95
  coverage:
    artifact_dirs: 46
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 66.2
    developer_ergonomics: 73.8
    discoverability: 90.0
    operational_transparency: 78.6
  previous_composite: 66.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 18.6
      derived: 2
      marker_coverage: 4.7
      total: 43
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 37.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/azure-ai-foundry/azure-ai-foundry-2026-06-20T172847.png
security:
- kind: authentication
  name: Microsoft Azure AI Foundry Authentication
  slug: azure-ai-foundry-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Microsoft Azure AI Foundry Domain Security
  slug: azure-ai-foundry-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Azure AI Foundry Vulnerability Disclosure
  slug: azure-ai-foundry-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: evaluate-with-openai-evals
  slug: azure-ai-foundry-evaluate-with-openai-evals
- name: run-agent-on-thread
  slug: azure-ai-foundry-run-agent-on-thread
slug: azure-ai-foundry
tags:
- Artificial Intelligence
- Generative AI
- AI Agents
- Foundation Models
- Machine Learning
- Cloud
- Microsoft Azure
- A2A
website: https://azure.microsoft.com/en-us/products/ai-foundry/
---
