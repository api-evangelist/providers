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
    agent_card: flavored
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: full
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 34
  human_in_the_loop: 0
  name: Pinecone Agentic Access
  operation_count: 66
  slug: pinecone-agentic-access
  summary_line: 66 operations · 34 acting
api_count: 6
apis:
- baseURL: https://api.pinecone.io
  baseurl_source: declared
  description: Actions that manage API Keys.
  name: Pinecone API Keys API
  phrasing_intents:
  - id: list_project_api_keys
    intent: List API keys in a project
    question: Which API keys exist in my Pinecone project?
  - id: create_api_key
    intent: Create an API key for a project
    question: How do I create a new API key for my project?
  - id: fetch_api_key
    intent: Get an API key's details
    question: What roles does a given API key have?
  - id: delete_api_key
    intent: Delete an API key
    question: How do I revoke an API key from a project?
  - id: update_api_key
    intent: Rename or re-role an API key
    question: Can I change the name of an existing API key?
  phrasing_ops: 5
  slug: pinecone-api-keys-api
- baseURL: https://api.pinecone.io
  baseurl_source: declared
  description: The Bulk Operations API from Pinecone — 2 operation(s) for bulk operations.
  name: Pinecone Bulk Operations API
  phrasing_intents:
  - id: listBulkImports
    intent: List recent and ongoing bulk imports
    question: Which bulk import operations have been running recently?
  - id: startBulkImport
    intent: Start a bulk import of vectors
    question: How do I load vectors from object storage into an index in bulk?
  - id: describeBulkImport
    intent: Describe a bulk import operation
    question: What is the status of a bulk import I started?
  - id: cancelBulkImport
    intent: Cancel a bulk import
    question: Can I stop a bulk import that hasn't finished yet?
  phrasing_ops: 4
  slug: pinecone-bulk-operations-api
- baseURL: https://api.pinecone.io
  baseurl_source: declared
  description: Model inference
  name: Pinecone Inference API
  phrasing_intents:
  - id: embed
    intent: Generate vector embeddings for text
    question: How do I turn a batch of text into vectors for my Pinecone index?
  - id: rerank
    intent: Rerank documents by relevance to a query
    question: How do I rank a list of documents against a search query?
  - id: list_models
    intent: List hosted embedding and reranking models
    question: Which embedding and reranking models does Pinecone host?
  - id: get_model
    intent: Describe a hosted model
    question: What does a specific hosted model support, like its dimensions and vector type?
  phrasing_ops: 4
  slug: pinecone-inference-api
- baseURL: https://api.pinecone.io
  baseurl_source: declared
  description: Actions that manage Assistants
  name: Pinecone Manage Assistants API
  phrasing_intents:
  - id: list_assistants
    intent: List all assistants in a project
    question: Which assistants are defined in my Pinecone project?
  - id: create_assistant
    intent: Create an assistant
    question: How do I create a new assistant that uses a specific model?
  - id: get_assistant
    intent: Check an assistant's status
    question: Is my assistant ready to use yet?
  - id: delete_assistant
    intent: Delete an assistant
    question: How do I delete an assistant I no longer need?
  - id: update_assistant
    intent: Update an assistant's instructions
    question: Can I change the instructions an existing assistant uses?
  - id: list_files
    intent: List files in an assistant
    question: Which files have I uploaded to an assistant?
  - id: upload_file
    intent: Upload a file to an assistant
    question: How do I upload a PDF so an assistant can read it?
  - id: describe_file
    intent: Describe an uploaded assistant file
    question: What is the status and metadata of a file I uploaded to an assistant?
  phrasing_ops: 12
  slug: pinecone-manage-assistants-api
- baseURL: https://api.pinecone.io
  baseurl_source: declared
  description: Actions that manage indexes
  name: Pinecone Manage Indexes API
  phrasing_intents:
  - id: list_indexes
    intent: List vector indexes in a project
    question: Which indexes exist in my Pinecone project?
  - id: create_index
    intent: Create a regular index
    question: How do I create a new index with a cloud spec?
  - id: describe_index
    intent: Describe an index
    question: What are the details of one index?
  - id: delete_index
    intent: Delete an index
    question: How do I delete an index I no longer need?
  - id: configure_index
    intent: Configure an existing index
    question: How do I turn on deletion protection for an existing index?
  - id: list_index_backups
    intent: List backups of one index
    question: What backups exist for a single index?
  - id: create_backup
    intent: Back up an index
    question: How do I back up an index before deleting it?
  - id: list_collections
    intent: List collections in a project
    question: What collections are in my project?
  phrasing_ops: 18
  slug: pinecone-manage-indexes-api
- baseURL: https://api.pinecone.io
  baseurl_source: declared
  description: The Namespace Operations API from Pinecone — 2 operation(s) for namespace operations.
  name: Pinecone Namespace Operations API
  phrasing_intents:
  - id: listNamespacesOperation
    intent: List namespaces in a serverless index
    question: Which namespaces exist in my serverless index?
  - id: createNamespace
    intent: Create a namespace
    question: How do I create a new namespace to organize my vectors?
  - id: describeNamespace
    intent: Describe a namespace
    question: How many vectors are in a particular namespace?
  - id: deleteNamespace
    intent: Delete a namespace
    question: Is deleting a namespace reversible?
  phrasing_ops: 4
  slug: pinecone-namespace-operations-api
- baseURL: https://api.pinecone.io
  baseurl_source: declared
  description: Actions that manage organizations.
  name: Pinecone Organizations API
  phrasing_intents:
  - id: list_organizations
    intent: List organizations on my account
    question: Which organizations are associated with my account?
  - id: fetch_organization
    intent: Get an organization's details
    question: What are the details of a specific organization?
  - id: delete_organization
    intent: Delete an organization
    question: How do I delete an organization and its configuration?
  - id: update_organization
    intent: Rename an organization
    question: Can I rename an organization?
  phrasing_ops: 4
  slug: pinecone-organizations-api
- baseURL: https://api.pinecone.io
  baseurl_source: declared
  description: Actions that manage projects.
  name: Pinecone Projects API
  phrasing_intents:
  - id: list_projects
    intent: List all projects in an organization
    question: Which projects exist in my Pinecone organization?
  - id: create_project
    intent: Create a new project
    question: How do I create a new project?
  - id: fetch_project
    intent: Get a project's details
    question: What are the details of a specific project?
  - id: delete_project
    intent: Delete a project and its configuration
    question: How do I delete a project?
  - id: update_project
    intent: Update a project's configuration
    question: Can I rename a project?
  phrasing_ops: 5
  slug: pinecone-projects-api
- baseURL: https://api.pinecone.io
  baseurl_source: declared
  description: The Vector Operations API from Pinecone — 10 operation(s) for vector operations.
  name: Pinecone Vector Operations API
  phrasing_intents:
  - id: describeIndexStats
    intent: Get statistics about an index
    question: How full is my Pinecone index, and how many vectors are in each namespace?
  - id: queryVectors
    intent: Search an index with a vector
    question: How do I find the most similar vectors to a query vector?
  - id: deleteVectors
    intent: Delete vectors by ID
    question: How do I remove specific vectors from a namespace?
  - id: fetchVectors
    intent: Fetch vectors by ID
    question: How do I retrieve the vector values and metadata for a few IDs?
  - id: fetch_vectors_by_metadata
    intent: Fetch vectors matching metadata
    question: How do I pull vectors whose metadata fields match a filter?
  - id: listVectors
    intent: List vector IDs in a namespace
    question: Which vector IDs exist in a namespace?
  - id: updateVector
    intent: Update a vector's values or metadata
    question: How do I change the vector values of a single vector?
  - id: upsertVectors
    intent: Upsert vectors into a namespace
    question: How do I insert or overwrite vectors in a namespace?
  phrasing_ops: 10
  slug: pinecone-vector-operations-api
artifact_total: 237
collections:
- collection_type: postman
  name: Pinecone Admin API Keys API
  slug: postman-pinecone-api-keys-api
- collection_type: postman
  name: Pinecone Admin API Keys Bulk Operations API
  slug: postman-pinecone-bulk-operations-api
- collection_type: postman
  name: Pinecone Admin API Keys Inference API
  slug: postman-pinecone-inference-api
- collection_type: postman
  name: Pinecone Admin API Keys Manage Assistants API
  slug: postman-pinecone-manage-assistants-api
- collection_type: postman
  name: Pinecone Admin API Keys Manage Indexes API
  slug: postman-pinecone-manage-indexes-api
- collection_type: postman
  name: Pinecone Admin API Keys Namespace Operations API
  slug: postman-pinecone-namespace-operations-api
- collection_type: postman
  name: Pinecone Admin API Keys Organizations API
  slug: postman-pinecone-organizations-api
- collection_type: postman
  name: Pinecone Admin API Keys Projects API
  slug: postman-pinecone-projects-api
- collection_type: postman
  name: Pinecone Admin API Keys Vector Operations API
  slug: postman-pinecone-vector-operations-api
- collection_type: open
  name: Pinecone Admin API Keys API
  slug: open-pinecone-api-keys-api
- collection_type: open
  name: Pinecone Admin API Keys Bulk Operations API
  slug: open-pinecone-bulk-operations-api
- collection_type: open
  name: Pinecone Admin API Keys Inference API
  slug: open-pinecone-inference-api
- collection_type: open
  name: Pinecone Admin API Keys Manage Assistants API
  slug: open-pinecone-manage-assistants-api
- collection_type: open
  name: Pinecone Admin API Keys Manage Indexes API
  slug: open-pinecone-manage-indexes-api
- collection_type: open
  name: Pinecone Admin API Keys Namespace Operations API
  slug: open-pinecone-namespace-operations-api
- collection_type: open
  name: Pinecone Admin API Keys Organizations API
  slug: open-pinecone-organizations-api
- collection_type: open
  name: Pinecone Admin API Keys Projects API
  slug: open-pinecone-projects-api
- collection_type: open
  name: Pinecone Admin API Keys Vector Operations API
  slug: open-pinecone-vector-operations-api
common:
- group: operate
  href: https://artifacts.apis.io/pinecone/rate-limits/pinecone-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pinecone-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pinecone/finops/pinecone-finops.yml
  title: ''
  type: FinOps
  url: finops/pinecone-finops.yml
- group: commercial
  href: https://artifacts.apis.io/pinecone/plans/pinecone-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pinecone-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/pinecone/capabilities/pinecone-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/pinecone-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/pinecone-io/pinecone-api/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/pinecone-io/pinecone-api/releases
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/pinecone/overview
- group: other
  href: https://artifacts.apis.io/pinecone/a2a/pinecone-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/pinecone-a2a.yml
- group: agent
  href: https://artifacts.apis.io/pinecone/agentic-access/pinecone-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pinecone-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pinecone/security/pinecone-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pinecone-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pinecone/security/pinecone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pinecone-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pinecone/authentication/pinecone-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pinecone-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pinecone-io
- group: company
  title: ''
  type: Website
  url: https://www.pinecone.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pinecone.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.pinecone.io/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://www.pinecone.io/newsroom/news/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pinecone.io/guides/get-started/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pinecone.io/guides/get-started/overview
- group: other
  title: ''
  type: Glossary
  url: https://docs.pinecone.io/guides/get-started/glossary
- group: build
  title: ''
  type: Examples
  url: https://docs.pinecone.io/examples/notebooks
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.pinecone.io/release-notes/2024
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pinecone.io/
- group: start
  title: ''
  type: Login
  url: https://app.pinecone.io
- group: auth
  title: ''
  type: Security
  url: https://www.pinecone.io/security/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pinecone.io/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pinecone.io/privacy/
- group: build
  title: ''
  type: SDKs
  url: https://docs.pinecone.io/reference/pinecone-sdks
- group: other
  title: ''
  type: Repository
  url: https://github.com/pinecone-io/pinecone-api
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.pinecone.io/llms.txt
- group: other
  href: https://artifacts.apis.io/pinecone/privacy/pinecone-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pinecone-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pinecone/compliance/pinecone-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pinecone-compliance.yml
created: '2024-07-02'
description: With its vector database at the core, Pinecone is the leading knowledge platform for building accurate, secure, and scalable AI applications. The Pinecone APIs cover Database (vector storage and search), Inference (embeddings and reranking), Assistant (RAG over documents), and Admin (organization and project management).
examples:
- key_count: 6
  name: Pinecone Chat Assistant Example
  slug: pinecone-chat-assistant-example
- key_count: 6
  name: Pinecone Chat Completion Assistant Example
  slug: pinecone-chat-completion-assistant-example
- key_count: 6
  name: Pinecone Configure Index Example
  slug: pinecone-configure-index-example
- key_count: 6
  name: Pinecone Context Assistant Example
  slug: pinecone-context-assistant-example
- key_count: 6
  name: Pinecone Create Api Key Example
  slug: pinecone-create-api-key-example
- key_count: 6
  name: Pinecone Create Assistant Example
  slug: pinecone-create-assistant-example
- key_count: 6
  name: Pinecone Create Backup Example
  slug: pinecone-create-backup-example
- key_count: 6
  name: Pinecone Create Collection Example
  slug: pinecone-create-collection-example
- key_count: 6
  name: Pinecone Create Index Example
  slug: pinecone-create-index-example
- key_count: 6
  name: Pinecone Create Index For Model Example
  slug: pinecone-create-index-for-model-example
- key_count: 6
  name: Pinecone Create Index From Backup Operation Example
  slug: pinecone-create-index-from-backup-operation-example
- key_count: 6
  name: Pinecone Create Project Example
  slug: pinecone-create-project-example
- key_count: 6
  name: Pinecone Delete Api Key Example
  slug: pinecone-delete-api-key-example
- key_count: 6
  name: Pinecone Delete Assistant Example
  slug: pinecone-delete-assistant-example
- key_count: 6
  name: Pinecone Delete Backup Example
  slug: pinecone-delete-backup-example
- key_count: 6
  name: Pinecone Delete Collection Example
  slug: pinecone-delete-collection-example
- key_count: 6
  name: Pinecone Delete File Example
  slug: pinecone-delete-file-example
- key_count: 6
  name: Pinecone Delete Index Example
  slug: pinecone-delete-index-example
- key_count: 6
  name: Pinecone Delete Organization Example
  slug: pinecone-delete-organization-example
- key_count: 6
  name: Pinecone Delete Project Example
  slug: pinecone-delete-project-example
- key_count: 6
  name: Pinecone Describe Backup Example
  slug: pinecone-describe-backup-example
- key_count: 6
  name: Pinecone Describe Collection Example
  slug: pinecone-describe-collection-example
- key_count: 6
  name: Pinecone Describe File Example
  slug: pinecone-describe-file-example
- key_count: 6
  name: Pinecone Describe Index Example
  slug: pinecone-describe-index-example
- key_count: 6
  name: Pinecone Describe Restore Job Example
  slug: pinecone-describe-restore-job-example
- key_count: 6
  name: Pinecone Embed Example
  slug: pinecone-embed-example
- key_count: 6
  name: Pinecone Fetch Api Key Example
  slug: pinecone-fetch-api-key-example
- key_count: 6
  name: Pinecone Fetch Organization Example
  slug: pinecone-fetch-organization-example
- key_count: 6
  name: Pinecone Fetch Project Example
  slug: pinecone-fetch-project-example
- key_count: 6
  name: Pinecone Get Assistant Example
  slug: pinecone-get-assistant-example
- key_count: 6
  name: Pinecone Get Model Example
  slug: pinecone-get-model-example
- key_count: 6
  name: Pinecone List Assistants Example
  slug: pinecone-list-assistants-example
- key_count: 6
  name: Pinecone List Collections Example
  slug: pinecone-list-collections-example
- key_count: 6
  name: Pinecone List Files Example
  slug: pinecone-list-files-example
- key_count: 6
  name: Pinecone List Index Backups Example
  slug: pinecone-list-index-backups-example
- key_count: 6
  name: Pinecone List Indexes Example
  slug: pinecone-list-indexes-example
- key_count: 6
  name: Pinecone List Models Example
  slug: pinecone-list-models-example
- key_count: 6
  name: Pinecone List Organizations Example
  slug: pinecone-list-organizations-example
- key_count: 6
  name: Pinecone List Project Api Keys Example
  slug: pinecone-list-project-api-keys-example
- key_count: 6
  name: Pinecone List Project Backups Example
  slug: pinecone-list-project-backups-example
- key_count: 6
  name: Pinecone List Projects Example
  slug: pinecone-list-projects-example
- key_count: 6
  name: Pinecone List Restore Jobs Example
  slug: pinecone-list-restore-jobs-example
- key_count: 6
  name: Pinecone Rerank Example
  slug: pinecone-rerank-example
- key_count: 6
  name: Pinecone Update Api Key Example
  slug: pinecone-update-api-key-example
- key_count: 6
  name: Pinecone Update Organization Example
  slug: pinecone-update-organization-example
- key_count: 6
  name: Pinecone Update Project Example
  slug: pinecone-update-project-example
- key_count: 6
  name: Pinecone Upload File Example
  slug: pinecone-upload-file-example
features:
- 'Starter free: 2 GB, 2M writes, 1M reads'
- 'Builder at $20/mo flat: 10 GB, 5M writes, 2M reads'
- 'Standard $50/mo min: $0.33/GB, $4-$4.50/M writes, $16-$18/M reads'
- 'Enterprise $500/mo min: $6-$6.75/M writes, $24-$27/M reads, 99.95% SLA'
- Serverless indexes (auto-scaling)
- Pod-based (legacy) for reserved capacity
- REST and gRPC APIs
- OpenAPI spec available
- Hybrid search (dense + sparse vectors)
- Namespaces for multi-tenancy
- Bulk import from S3/GCS/Azure
- Up to 1,000 vectors per upsert request
- Dedicated Read Nodes for QPS isolation
- Backup/restore on Standard+
- SAML SSO and audit logs (Enterprise)
- Inference API for embeddings + reranking
finops:
- has_sources: true
  method: derived
  name: Pinecone Finops
  primary_unit: subscription
  service_category: ''
  slug: pinecone-finops
  template: false
image: https://kinlane-productions2.s3.amazonaws.com/apis-json-icons/introduction-pinecone-docs.png
json_schemas:
- name: APIKey
  property_count: 4
  slug: pinecone-apikey
- name: APIKeyWithSecret
  property_count: 2
  slug: pinecone-apikeywithsecret
- name: Assistant
  property_count: 7
  slug: pinecone-assistant
- name: AssistantFileModel
  property_count: 10
  slug: pinecone-assistantfilemodel
- name: BackupList
  property_count: 2
  slug: pinecone-backuplist
- name: BackupModel
  property_count: 16
  slug: pinecone-backupmodel
- name: BYOC
  property_count: 3
  slug: pinecone-byocspec
- name: BYOC
  property_count: 3
  slug: pinecone-byocspecresponse
- name: CancelImportResponse
  property_count: 0
  slug: pinecone-cancelimportresponse
- name: ChatCompletionModel
  property_count: 4
  slug: pinecone-chatcompletionmodel
- name: ChatModel
  property_count: 6
  slug: pinecone-chatmodel
- name: ChatRequest
  property_count: 8
  slug: pinecone-chatrequest
- name: ChoiceChunkModel
  property_count: 3
  slug: pinecone-choicechunkmodel
- name: ChoiceModel
  property_count: 3
  slug: pinecone-choicemodel
- name: CitationModel
  property_count: 2
  slug: pinecone-citationmodel
- name: CollectionList
  property_count: 1
  slug: pinecone-collectionlist
- name: CollectionModel
  property_count: 6
  slug: pinecone-collectionmodel
- name: ConfigureIndexRequest
  property_count: 4
  slug: pinecone-configureindexrequest
- name: ContextModel
  property_count: 3
  slug: pinecone-contextmodel
- name: ContextOptionsModel
  property_count: 4
  slug: pinecone-contextoptionsmodel
- name: ContextRequest
  property_count: 7
  slug: pinecone-contextrequest
- name: CreateAPIKeyRequest
  property_count: 2
  slug: pinecone-createapikeyrequest
- name: CreateBackupRequest
  property_count: 2
  slug: pinecone-createbackuprequest
- name: CreateCollectionRequest
  property_count: 2
  slug: pinecone-createcollectionrequest
- name: CreateIndexForModelRequest
  property_count: 8
  slug: pinecone-createindexformodelrequest
- name: CreateIndexFromBackupRequest
  property_count: 3
  slug: pinecone-createindexfrombackuprequest
- name: CreateIndexFromBackupResponse
  property_count: 2
  slug: pinecone-createindexfrombackupresponse
- name: CreateIndexRequest
  property_count: 7
  slug: pinecone-createindexrequest
- name: CreateNamespaceRequest
  property_count: 2
  slug: pinecone-createnamespacerequest
- name: CreateProjectRequest
  property_count: 3
  slug: pinecone-createprojectrequest
- name: DeleteRequest
  property_count: 4
  slug: pinecone-deleterequest
- name: DeleteResponse
  property_count: 0
  slug: pinecone-deleteresponse
- name: DeletionProtection
  property_count: 0
  slug: pinecone-deletionprotection
- name: Dense embedding
  property_count: 2
  slug: pinecone-denseembedding
- name: DescribeIndexStatsRequest
  property_count: 1
  slug: pinecone-describeindexstatsrequest
- name: Document
  property_count: 0
  slug: pinecone-document
- name: DocxReferenceModel
  property_count: 3
  slug: pinecone-docxreferencemodel
- name: Embedding
  property_count: 0
  slug: pinecone-embedding
- name: EmbeddingsList
  property_count: 4
  slug: pinecone-embeddingslist
- name: EmbedInputs
  property_count: 0
  slug: pinecone-embedinputs
- name: EmbedRequest
  property_count: 3
  slug: pinecone-embedrequest
- name: ErrorResponse
  property_count: 2
  slug: pinecone-errorresponse
- name: FetchByMetadataRequest
  property_count: 4
  slug: pinecone-fetchbymetadatarequest
- name: FetchByMetadataResponse
  property_count: 4
  slug: pinecone-fetchbymetadataresponse
- name: FetchResponse
  property_count: 3
  slug: pinecone-fetchresponse
- name: HighlightModel
  property_count: 2
  slug: pinecone-highlightmodel
- name: Hit
  property_count: 3
  slug: pinecone-hit
- name: ImageModel
  property_count: 3
  slug: pinecone-imagemodel
- name: ImportErrorMode
  property_count: 1
  slug: pinecone-importerrormode
- name: ImportModel
  property_count: 8
  slug: pinecone-importmodel
- name: IndexDescription
  property_count: 8
  slug: pinecone-indexdescription
- name: IndexList
  property_count: 1
  slug: pinecone-indexlist
- name: IndexModel
  property_count: 11
  slug: pinecone-indexmodel
- name: IndexSpec
  property_count: 0
  slug: pinecone-indexspec
- name: IndexTags
  property_count: 0
  slug: pinecone-indextags
- name: JsonReferenceModel
  property_count: 2
  slug: pinecone-jsonreferencemodel
- name: ListApiKeysResponse
  property_count: 1
  slug: pinecone-listapikeysresponse
- name: ListImportsResponse
  property_count: 2
  slug: pinecone-listimportsresponse
- name: ListItem
  property_count: 1
  slug: pinecone-listitem
- name: ListNamespacesResponse
  property_count: 3
  slug: pinecone-listnamespacesresponse
- name: ListResponse
  property_count: 4
  slug: pinecone-listresponse
- name: MarkdownReferenceModel
  property_count: 2
  slug: pinecone-markdownreferencemodel
- name: MessageModel
  property_count: 2
  slug: pinecone-messagemodel
- name: MetadataSchema
  property_count: 1
  slug: pinecone-metadataschema
- name: ModelIndexEmbed
  property_count: 7
  slug: pinecone-modelindexembed
- name: ModelInfo
  property_count: 12
  slug: pinecone-modelinfo
- name: ModelInfoList
  property_count: 1
  slug: pinecone-modelinfolist
- name: ModelInfoMetric
  property_count: 0
  slug: pinecone-modelinfometric
- name: ModelInfoSupportedMetrics
  property_count: 0
  slug: pinecone-modelinfosupportedmetrics
- name: ModelInfoSupportedParameter
  property_count: 8
  slug: pinecone-modelinfosupportedparameter
- name: MultiModalContentBlocksModel
  property_count: 0
  slug: pinecone-multimodalcontentblocksmodel
- name: MultiModalContentImageBlockModel
  property_count: 3
  slug: pinecone-multimodalcontentimageblockmodel
- name: MultiModalContentTextBlockModel
  property_count: 2
  slug: pinecone-multimodalcontenttextblockmodel
- name: MultiModalSnippetModel
  property_count: 4
  slug: pinecone-multimodalsnippetmodel
- name: NamespaceDescription
  property_count: 4
  slug: pinecone-namespacedescription
- name: NamespaceSummary
  property_count: 1
  slug: pinecone-namespacesummary
- name: Organization
  property_count: 6
  slug: pinecone-organization
- name: OrganizationList
  property_count: 1
  slug: pinecone-organizationlist
- name: Pagination
  property_count: 1
  slug: pinecone-pagination
- name: PaginationResponse
  property_count: 1
  slug: pinecone-paginationresponse
- name: PdfReferenceModel
  property_count: 3
  slug: pinecone-pdfreferencemodel
- name: Pod-based
  property_count: 7
  slug: pinecone-podspec
- name: Project
  property_count: 6
  slug: pinecone-project
- name: ProjectList
  property_count: 1
  slug: pinecone-projectlist
- name: protobufAny
  property_count: 2
  slug: pinecone-protobufany
- name: QueryRequest
  property_count: 11
  slug: pinecone-queryrequest
- name: QueryResponse
  property_count: 4
  slug: pinecone-queryresponse
- name: QueryVector
  property_count: 5
  slug: pinecone-queryvector
- name: RankedDocument
  property_count: 3
  slug: pinecone-rankeddocument
- name: ReadCapacity
  property_count: 0
  slug: pinecone-readcapacity
- name: ReadCapacityDedicatedConfig
  property_count: 3
  slug: pinecone-readcapacitydedicatedconfig
- name: Dedicated
  property_count: 2
  slug: pinecone-readcapacitydedicatedspec
- name: Dedicated
  property_count: 3
  slug: pinecone-readcapacitydedicatedspecresponse
- name: On-demand
  property_count: 1
  slug: pinecone-readcapacityondemandspec
- name: On-demand
  property_count: 2
  slug: pinecone-readcapacityondemandspecresponse
- name: ReadCapacityResponse
  property_count: 0
  slug: pinecone-readcapacityresponse
- name: ReadCapacityStatus
  property_count: 4
  slug: pinecone-readcapacitystatus
- name: ReferenceModel
  property_count: 3
  slug: pinecone-referencemodel
- name: RerankRequest
  property_count: 7
  slug: pinecone-rerankrequest
- name: RerankResult
  property_count: 3
  slug: pinecone-rerankresult
- name: RestoreJobList
  property_count: 2
  slug: pinecone-restorejoblist
- name: RestoreJobModel
  property_count: 8
  slug: pinecone-restorejobmodel
- name: rpcStatus
  property_count: 3
  slug: pinecone-rpcstatus
- name: ScalingConfigManual
  property_count: 2
  slug: pinecone-scalingconfigmanual
- name: ScoredVector
  property_count: 5
  slug: pinecone-scoredvector
- name: SearchCompletions
  property_count: 5
  slug: pinecone-searchcompletions
- name: SearchMatchTerms
  property_count: 2
  slug: pinecone-searchmatchterms
- name: SearchRecordsRequest
  property_count: 3
  slug: pinecone-searchrecordsrequest
- name: SearchRecordsResponse
  property_count: 2
  slug: pinecone-searchrecordsresponse
- name: SearchRecordsVector
  property_count: 3
  slug: pinecone-searchrecordsvector
- name: SearchUsage
  property_count: 3
  slug: pinecone-searchusage
- name: Serverless
  property_count: 5
  slug: pinecone-serverlessspec
- name: ServerlessSpecResponse
  property_count: 5
  slug: pinecone-serverlessspecresponse
- name: The query results for a single `QueryVector`
  property_count: 2
  slug: pinecone-singlequeryresults
- name: SnippetModel
  property_count: 0
  slug: pinecone-snippetmodel
- name: Sparse embedding
  property_count: 4
  slug: pinecone-sparseembedding
- name: SparseValues
  property_count: 2
  slug: pinecone-sparsevalues
- name: StartImportRequest
  property_count: 3
  slug: pinecone-startimportrequest
- name: StartImportResponse
  property_count: 1
  slug: pinecone-startimportresponse
- name: StreamChatCompletionChunkModel
  property_count: 3
  slug: pinecone-streamchatcompletionchunkmodel
- name: TextReferenceModel
  property_count: 2
  slug: pinecone-textreferencemodel
- name: TextSnippetModel
  property_count: 4
  slug: pinecone-textsnippetmodel
- name: TypedReferenceModel
  property_count: 0
  slug: pinecone-typedreferencemodel
- name: UpdateAPIKeyRequest
  property_count: 2
  slug: pinecone-updateapikeyrequest
- name: UpdateOrganizationRequest
  property_count: 1
  slug: pinecone-updateorganizationrequest
- name: UpdateProjectRequest
  property_count: 3
  slug: pinecone-updateprojectrequest
- name: UpdateRequest
  property_count: 7
  slug: pinecone-updaterequest
- name: UpdateResponse
  property_count: 1
  slug: pinecone-updateresponse
- name: UpsertRecord
  property_count: 1
  slug: pinecone-upsertrecord
- name: UpsertRequest
  property_count: 2
  slug: pinecone-upsertrequest
- name: UpsertResponse
  property_count: 1
  slug: pinecone-upsertresponse
- name: Usage
  property_count: 1
  slug: pinecone-usage
- name: UsageModel
  property_count: 3
  slug: pinecone-usagemodel
- name: Vector
  property_count: 4
  slug: pinecone-vector
- name: VectorType
  property_count: 0
  slug: pinecone-vectortype
- name: VectorValues
  property_count: 0
  slug: pinecone-vectorvalues
json_structures:
- name: Pinecone Structure
  property_count: 0
  slug: pinecone-structure
layout: provider
mcp_servers:
- description: Remote MCP server at www.pinecone.io over HTTP.
  name: Pinecone MCP Server
  slug: pinecone
modified: '2026-05-19'
name: Pinecone
nav: Providers
network: true
overview: 'Pinecone publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including API Keys API, Bulk Operations API, Inference API, and 6 more. Tagged areas include Vector Search, Artificial Intelligence, Embeddings, RAG, and Database.


  The Pinecone catalog on APIs.io includes 1 Spectral governance ruleset.


  Pinecone''s developer surface includes authentication, pricing, engineering blog, documentation, getting-started guide, code examples, changelog, and 25 more developer resources.'
plans:
- name: Pinecone Plans Pricing
  plan_count: 6
  slug: pinecone-plans-pricing
- name: Pinecone Price Estimates
  plan_count: 0
  slug: pinecone-price-estimates
random_paper: 17
rate_limits:
- limit_count: 4
  name: Pinecone Rate Limits
  slug: pinecone-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Pinecone — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: pinecone-jsonschema-spectral-rules
score:
  band: strong
  composite: 61.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 15.1
      score: 22.7
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 57.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.61
  coverage:
    artifact_dirs: 31
    catalog_earned: 61.3
    catalog_earned_first_party: 12.0
    catalog_gap: 53.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 9.8
    contract_quality: 66.4
    developer_ergonomics: 44.0
    discoverability: 81.7
    operational_transparency: 50.0
  previous_composite: 61.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 88.9
      total: 9
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/pinecone/pinecone-2026-06-20T191712.png
security:
- kind: authentication
  name: Pinecone Authentication
  slug: pinecone-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Pinecone Domain Security
  slug: pinecone-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Pinecone Trust Center
  slug: pinecone-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: pinecone
tags:
- Vector Search
- Artificial Intelligence
- Embeddings
- RAG
- Database
- A2A
website: https://www.pinecone.io/
---
