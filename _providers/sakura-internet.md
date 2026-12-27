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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 307
  human_in_the_loop: 4
  name: SAKURA internet Agentic Access
  operation_count: 558
  slug: sakura-internet-agentic-access
  summary_line: 558 operations · 307 acting · 4 human-in-the-loop
api_count: 20
apis:
- description: 'さくらのクラウドAPI1.1: the core SAKURA Cloud IaaS REST API for operating servers, disks, ISO images, bridges, routers, interfaces, appliances, icons, scripts, SSH keys, facilities, products, users/projects a'
  name: SAKURA Cloud API 1.1
  slug: sakura-cloud-api-1-1
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: The AI API from SAKURA internet — 3 operation(s) for ai.
  name: SAKURA internet AI API
  phrasing_intents:
  - id: list_AZ0501
    intent: 列出所有AI功能资源
    question: 我的附加组件里目前有哪些AI功能资源?
  - id: create_AZ0501
    intent: 创建AI功能资源
    question: 如何在指定区域新建一个AI功能资源?
  - id: get_AZ0501
    intent: 查看某个AI功能资源详情
    question: 我怎样查看某个资源组下AI功能资源的详细信息?
  - id: delete_AZ0501
    intent: 删除AI功能资源
    question: 如何删除不再需要的AI功能资源?
  - id: status_AZ0501
    intent: 查询AI功能资源的部署状态
    question: 我部署的AI功能资源现在是否已经就绪?
  phrasing_ops: 5
  slug: sakura-internet-ai-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: The application API from SAKURA internet — 3 operation(s) for application.
  name: SAKURA internet Application API
  phrasing_intents:
  - id: createApplication
    intent: Create an application in a cluster
    question: How do I deploy a new application to a cluster?
  - id: listApplications
    intent: List applications in an account
    question: Which applications exist in my account?
  - id: readApplication
    intent: Get an application's details
    question: What are the details of one application?
  - id: updateApplication
    intent: Set an application's active version
    question: How do I deploy a new version of an application?
  - id: deleteApplication
    intent: Delete an application
    question: How do I remove an application I no longer need?
  - id: listApplicationContainers
    intent: See where an application's containers run
    question: Which worker nodes are running my application's containers?
  phrasing_ops: 6
  slug: sakura-internet-application-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: The application_version API from SAKURA internet — 2 operation(s) for application_version.
  name: SAKURA internet Application Version API
  phrasing_intents:
  - id: createApplicationVersion
    intent: Create an application version
    question: How do I create a new version of my AppRun application?
  - id: listApplicationVersions
    intent: List an application's versions
    question: What versions exist for my AppRun application?
  - id: deleteApplicationVersion
    intent: Delete an application version
    question: Can I delete an application version that is currently deployed?
  - id: readApplicationVersion
    intent: Get an application version's details
    question: What CPU, memory and scaling does a specific application version use?
  phrasing_ops: 4
  slug: sakura-internet-application-version-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: The Audio API from SAKURA internet — 2 operation(s) for audio.
  name: SAKURA internet Audio API
  phrasing_intents:
  - id: createTranscription
    intent: Transcribe an audio file to text
    question: How do I turn an audio recording into text?
  - id: createSpeech
    intent: Generate speech from text (text-to-speech)
    question: How do I turn text into spoken audio?
  phrasing_ops: 2
  slug: sakura-internet-audio-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: 認証に関する機能
  name: SAKURA internet Auth API
  phrasing_intents:
  - id: readOrganizationPasswordPolicy
    intent: Get the organization password policy
    question: What are the minimum password length and character requirements for my organization?
  - id: updateOrganizationPasswordPolicy
    intent: Update the organization password policy
    question: How do I require a minimum password length for my organization?
  - id: readOrganizationAuthConditions
    intent: Get the organization authentication conditions
    question: Which IP ranges can users authenticate from?
  - id: updateOrganizationAuthConditions
    intent: Update the organization authentication conditions
    question: How do I restrict logins to certain IP ranges?
  - id: readAuthContext
    intent: Get the authentication context
    question: Which API key or service principal am I using?
  phrasing_ops: 5
  slug: sakura-internet-auth-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: The CDN API from SAKURA internet — 3 operation(s) for cdn.
  name: SAKURA internet CDN API
  phrasing_intents:
  - id: list_AZ0301
    intent: List CDN service resources
    question: Which CDN service resources are available on my account?
  - id: create_AZ0301
    intent: Create a CDN service resource
    question: How do I deploy a new CDN service resource?
  - id: get_AZ0301
    intent: Get a CDN service resource
    question: What region and profile is a CDN resource deployed to?
  - id: delete_AZ0301
    intent: Delete a CDN service resource
    question: How do I remove a CDN service resource?
  - id: status_AZ0301
    intent: Check a CDN service resource's status
    question: Is my CDN service resource deployed successfully?
  phrasing_ops: 5
  slug: sakura-internet-cdn-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: The certificate API from SAKURA internet — 2 operation(s) for certificate.
  name: SAKURA internet Certificate API
  phrasing_intents:
  - id: createCertificate
    intent: Install a TLS certificate
    question: How do I upload a new SSL certificate to a cluster?
  - id: listCertificates
    intent: List certificates in a cluster
    question: Which TLS certificates are installed on my cluster?
  - id: readCertificate
    intent: Get a certificate's details
    question: What certificate and key are attached to a given certificate ID?
  - id: deleteCertificate
    intent: Remove a certificate
    question: How do I remove a certificate from a cluster?
  - id: updateCertificate
    intent: Replace a certificate
    question: How do I rotate the certificate on a cluster?
  phrasing_ops: 5
  slug: sakura-internet-certificate-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: The Chat API from SAKURA internet — 2 operation(s) for chat.
  name: SAKURA internet Chat API
  phrasing_intents:
  - id: createChatCompletion
    intent: Generate a chat completion
    question: How do I get a chat model to answer a series of messages?
  - id: documents_chat
    intent: Answer a question over my documents
    question: How do I answer a question by searching my uploaded documents?
  phrasing_ops: 2
  slug: sakura-internet-chat-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: The chunks API from SAKURA internet — 2 operation(s) for chunks.
  name: SAKURA internet Chunks API
  phrasing_intents:
  - id: document_chunks_list
    intent: List a document's chunks
    question: What chunks make up a document?
  - id: document_chunks_retrieve
    intent: Get one chunk of a document
    question: How do I fetch a single chunk by its index?
  phrasing_ops: 2
  slug: sakura-internet-chunks-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: The cloudhsm API from SAKURA internet — 10 operation(s) for cloudhsm.
  name: SAKURA internet Cloudhsm API
  phrasing_intents:
  - id: listCloudHSMs
    intent: List cloud HSMs
    question: Which cloud HSMs do I have?
  - id: createCloudHSM
    intent: Create a cloud HSM
    question: How do I provision a new cloud HSM?
  - id: listCloudHSMClients
    intent: List clients of a cloud HSM
    question: Which clients are registered on a cloud HSM?
  - id: createCloudHSMClient
    intent: Register a client on a cloud HSM
    question: How do I register a new client on a cloud HSM?
  - id: readCloudHSMClient
    intent: Get a cloud HSM client
    question: What are the details of one client on a cloud HSM?
  - id: updateCloudHSMClient
    intent: Update a cloud HSM client
    question: How do I change the details of an existing HSM client?
  - id: deleteCloudHSMClient
    intent: Remove a client from a cloud HSM
    question: How do I unregister a client from a cloud HSM?
  - id: readCloudHSM
    intent: Get a cloud HSM resource
    question: What license and status does my cloud HSM vault have?
  phrasing_ops: 20
  slug: sakura-internet-cloudhsm-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: The cluster API from SAKURA internet — 12 operation(s) for cluster.
  name: SAKURA internet Cluster API
  phrasing_intents:
  - id: createCluster
    intent: Create a cluster
    question: How do I create a new cluster?
  - id: listClusters
    intent: List clusters in my account
    question: Which clusters does my account have?
  - id: readCluster
    intent: Get a cluster's details
    question: What ports and service principal does a cluster use?
  - id: deleteCluster
    intent: Delete a cluster
    question: How do I delete a cluster?
  - id: updateCluster
    intent: Update a cluster's settings
    question: How do I change the ports on an existing cluster?
  - id: createAutoScalingGroup
    intent: Create an autoscaling group
    question: How do I add an autoscaling group to a cluster?
  - id: listAutoScalingGroups
    intent: List autoscaling groups in a cluster
    question: Which autoscaling groups belong to a cluster?
  - id: readAutoScalingGroup
    intent: Get an autoscaling group's details
    question: What zone and node counts does an autoscaling group have?
  phrasing_ops: 20
  slug: sakura-internet-cluster-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: The Commonserviceitem API from SAKURA internet — 6 operation(s) for commonserviceitem.
  name: SAKURA internet Commonserviceitem API
  phrasing_intents:
  - id: listCommonServiceItems
    intent: List event bus schedules, triggers and process configs
    question: How do I see all the event bus schedules, triggers and process configurations in my account?
  - id: createCommonServiceItem
    intent: Create an event bus schedule, trigger or process config
    question: How do I create a new event bus schedule or trigger?
  - id: readCommonServiceItem
    intent: Get an event bus schedule, trigger or process config
    question: How do I read one event bus schedule or trigger by its ID?
  - id: updateCommonServiceItem
    intent: Update an event bus schedule, trigger or process config
    question: How do I change an existing event bus schedule or trigger?
  - id: deleteCommonServiceItem
    intent: Delete an event bus schedule, trigger or process config
    question: How do I delete an event bus schedule or trigger?
  - id: setProcessConfigurationSecret
    intent: Set the secret on an event bus process config
    question: How do I set the secret value on an event bus process configuration?
  - id: readMessageCount
    intent: Get the message count of a SimpleMQ queue
    question: How many messages are waiting in my SimpleMQ queue?
  - id: rotateAPIKey
    intent: Reissue the API key of a SimpleMQ queue
    question: How do I rotate the API key of a SimpleMQ queue?
  phrasing_ops: 9
  slug: sakura-internet-commonserviceitem-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: The セキュリティ API from SAKURA internet — 185 operation(s) for セキュリティ.
  name: SAKURA internet セキュリティ API
  slug: sakura-internet-default-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: The Documents API from SAKURA internet — 2 operation(s) for documents.
  name: SAKURA internet Documents API
  phrasing_intents:
  - id: documents_list
    intent: List documents in the RAG index
    question: Which documents are in my RAG index?
  - id: documents_retrieve
    intent: Get a document from the RAG index
    question: How do I fetch one document by its ID?
  - id: documents_update
    intent: Update a document in the RAG index
    question: How do I replace a document's content in the RAG index?
  - id: documents_destroy
    intent: Delete a document from the RAG index
    question: How do I remove a document from the RAG index?
  phrasing_ops: 4
  slug: sakura-internet-documents-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: The Embeddings API from SAKURA internet — 1 operation(s) for embeddings.
  name: SAKURA internet Embeddings API
  phrasing_intents:
  - id: createEmbeddings
    intent: Create embeddings for text
    question: How do I turn a piece of text into vector embeddings with AI Engine?
  phrasing_ops: 1
  slug: sakura-internet-embeddings-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: フォルダに関する機能
  name: SAKURA internet Folder API
  phrasing_intents:
  - id: createFolder
    intent: Create an IAM folder
    question: How do I create a new folder to organize my resources?
  - id: listFolders
    intent: List IAM folders
    question: Which IAM folders exist in my account?
  - id: updateFolder
    intent: Rename or redescribe an IAM folder
    question: Can I rename an existing folder?
  - id: deleteFolder
    intent: Delete an IAM folder
    question: How do I delete a folder I no longer use?
  - id: readFolder
    intent: Get an IAM folder's details
    question: What are the details of a specific IAM folder?
  - id: moveFolders
    intent: Move IAM folders under a parent
    question: Can I move several folders into another folder at once?
  phrasing_ops: 6
  slug: sakura-internet-folder-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: グループに関する機能
  name: SAKURA internet Group API
  phrasing_intents:
  - id: listGroups
    intent: List IAM groups
    question: Which user groups exist in my sakura-internet account?
  - id: createGroup
    intent: Create an IAM group
    question: How do I create a new group to organize users?
  - id: readGroup
    intent: Get an IAM group
    question: What are the details of a specific group?
  - id: updateGroup
    intent: Update an IAM group
    question: Can I rename an existing group or change its description?
  - id: deleteGroup
    intent: Delete an IAM group
    question: How do I remove a group I no longer use?
  - id: listMemberships
    intent: List a group's members
    question: Who belongs to a particular group?
  - id: updateMemberships
    intent: Set a group's members
    question: How do I change which users belong to a group?
  phrasing_ops: 7
  slug: sakura-internet-group-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: IAMポリシーに関する機能
  name: SAKURA internet Iam Policy API
  phrasing_intents:
  - id: readProjectIamPolicy
    intent: Get a project's IAM policy
    question: What roles and members are in a project's IAM policy?
  - id: updateProjectIamPolicy
    intent: Update a project's IAM policy
    question: How do I change who can access a project?
  - id: readFolderIamPolicy
    intent: Get a folder's IAM policy
    question: What access does a folder's IAM policy grant?
  - id: updateFolderIamPolicy
    intent: Update a folder's IAM policy
    question: How do I change who can access a folder?
  - id: readOrganizationIamPolicy
    intent: Get the organization IAM policy
    question: What roles and members are in the organization's IAM policy?
  - id: updateOrganizationIamPolicy
    intent: Update the organization IAM policy
    question: How do I change organization-wide IAM access?
  phrasing_ops: 6
  slug: sakura-internet-iam-policy-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: IAMロールに関する機能
  name: SAKURA internet Iam Role API
  phrasing_intents:
  - id: listIamRoles
    intent: List IAM roles
    question: Which IAM roles are available in my account?
  - id: readIamRole
    intent: Get an IAM role
    question: What are the details of one IAM role?
  phrasing_ops: 2
  slug: sakura-internet-iam-role-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: IDポリシーに関する機能
  name: SAKURA internet ID Policy API
  phrasing_intents:
  - id: readOrganizationIdPolicy
    intent: Get the organization ID policy
    question: What does the organization ID policy currently allow?
  - id: updateOrganizationIdPolicy
    intent: Update the organization ID policy
    question: How do I change who can access organization resources by ID?
  phrasing_ops: 2
  slug: sakura-internet-id-policy-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: IDロールに関する機能
  name: SAKURA internet ID Role API
  phrasing_intents:
  - id: listIdRoles
    intent: List identity provider roles
    question: Which identity provider roles are available for my account?
  - id: readIdRole
    intent: Get an identity provider role
    question: What permissions does a specific ID role grant?
  phrasing_ops: 2
  slug: sakura-internet-id-role-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: The kms-key API from SAKURA internet — 7 operation(s) for kms-key.
  name: SAKURA internet Kms Key API
  phrasing_intents:
  - id: listKeys
    intent: List KMS keys
    question: Which encryption keys are available in my KMS?
  - id: createKey
    intent: Create a KMS key
    question: How do I create a new encryption key in KMS?
  - id: readKey
    intent: Get a KMS key
    question: What attributes does a particular KMS key have?
  - id: updateKey
    intent: Update a KMS key
    question: Can I change the attributes of an existing KMS key?
  - id: deleteKey
    intent: Delete a KMS key
    question: How do I permanently remove an encryption key from KMS?
  - id: decryptDataWithKey
    intent: Decrypt data with a KMS key
    question: How do I decrypt data using a KMS key?
  - id: encryptDataWithKey
    intent: Encrypt data with a KMS key
    question: How do I encrypt data using a KMS key?
  - id: rotateKey
    intent: Rotate a KMS key
    question: How do I rotate an encryption key to a new version?
  phrasing_ops: 10
  slug: sakura-internet-kms-key-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: The limit API from SAKURA internet — 1 operation(s) for limit.
  name: SAKURA internet Limit API
  phrasing_intents:
  - id: readLimits
    intent: Get a project's resource limits
    question: What are the resource limits set on my project?
  phrasing_ops: 1
  slug: sakura-internet-limit-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: The Messages API from SAKURA internet — 1 operation(s) for messages.
  name: SAKURA internet Messages API
  phrasing_intents:
  - id: createMessage
    intent: Send a chat message to the AI model
    question: How do I send a prompt to the AI model and get a chat reply?
  phrasing_ops: 1
  slug: sakura-internet-messages-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: NoSQLの作成・ノード追加・更新・削除
  name: SAKURA internet No SQL API
  phrasing_intents:
  - id: listNosqlDatabases
    intent: List NoSQL databases
    question: Which NoSQL databases do I have?
  - id: createNosqlDatabase
    intent: Create a NoSQL database
    question: How do I create a NoSQL database?
  - id: readNosqlDatabase
    intent: Get a NoSQL database
    question: What are the settings of a NoSQL database?
  - id: updateNosqlDatabase
    intent: Update a NoSQL database
    question: Can I change the settings of an existing NoSQL database?
  - id: deleteNosqlDatabase
    intent: Delete a NoSQL database
    question: How do I delete a NoSQL database?
  - id: applyNosqlDatabaseConfig
    intent: Apply NoSQL configuration changes
    question: How do I apply pending NoSQL configuration changes?
  - id: readNosqlDatabaseStatus
    intent: Check a NoSQL database's status
    question: Is my NoSQL database running?
  phrasing_ops: 7
  slug: sakura-internet-nosql-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: The OIDC認証 API from SAKURA internet — 2 operation(s) for oidc認証.
  name: SAKURA internet OIDC認証 API
  phrasing_intents:
  - id: addOidc
    intent: Register an OIDC authentication setting
    question: How do I register an OIDC identity provider with my API gateway?
  - id: getOidc
    intent: List OIDC authentication settings
    question: Which OIDC identity providers are registered on my API gateway?
  - id: getOidcById
    intent: Get one OIDC authentication setting
    question: What issuer and client ID does a specific OIDC setting use?
  - id: updateOidc
    intent: Update an OIDC authentication setting
    question: Can I rotate the client secret on an existing OIDC setting?
  - id: deleteOidc
    intent: Delete an OIDC authentication setting
    question: How do I remove an OIDC identity provider from my gateway?
  phrasing_ops: 5
  slug: sakura-internet-oidc-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: IAM APIの組織に関する機能
  name: SAKURA internet Organization API
  phrasing_intents:
  - id: readOrganization
    intent: Get the organization
    question: What is the name of my organization?
  - id: updateOrganization
    intent: Rename the organization
    question: How do I rename my organization?
  - id: updateOrganizationServicePolicy
    intent: Update the organization service policy
    question: How do I change the organization service policy rules?
  - id: readOrganizationServicePolicy
    intent: Get the organization service policy
    question: Which service rules are configured for my organization?
  phrasing_ops: 4
  slug: sakura-internet-organization-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: プロジェクトに関する機能
  name: SAKURA internet Project API
  phrasing_intents:
  - id: listProjects
    intent: List IAM projects
    question: Which IAM projects exist in my account?
  - id: createProject
    intent: Create an IAM project
    question: How do I create a new project for organizing resources?
  - id: moveProjects
    intent: Move projects to a folder
    question: How do I move several projects into a folder at once?
  - id: readProject
    intent: Get an IAM project
    question: What are the details of one project?
  - id: updateProject
    intent: Update an IAM project
    question: How do I rename or redescribe an existing project?
  - id: deleteProject
    intent: Delete an IAM project
    question: How do I delete a project I no longer use?
  phrasing_ops: 6
  slug: sakura-internet-project-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: クラウドAPIにアクセスするためのAPIキーに関する機能。
  name: SAKURA internet Project Apikey API
  phrasing_intents:
  - id: listApiKeys
    intent: List API keys
    question: Which API keys exist for my service principal?
  - id: createApiKey
    intent: Create an API key
    question: How do I generate a new API key for a service principal?
  - id: readApiKey
    intent: Get an API key
    question: What roles and description does a particular API key have?
  - id: updateApiKey
    intent: Update an API key
    question: How do I rotate the roles on an existing API key?
  - id: deleteApiKey
    intent: Delete an API key
    question: How do I revoke an API key I no longer use?
  phrasing_ops: 5
  slug: sakura-internet-project-apikey-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: The query API from SAKURA internet — 1 operation(s) for query.
  name: SAKURA internet Query API
  phrasing_intents:
  - id: documents_query
    intent: Query documents with a vector search
    question: How do I find documents that contain a given query?
  phrasing_ops: 1
  slug: sakura-internet-query-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: The Queues API from SAKURA internet — 2 operation(s) for queues.
  name: SAKURA internet Queues API
  phrasing_intents:
  - id: sendMessage
    intent: Send a message to a queue
    question: How do I send a message to a SimpleMQ queue?
  - id: receiveMessage
    intent: Read a message from a queue
    question: How do I read a message from a SimpleMQ queue?
  - id: extendMessageTimeout
    intent: Extend a message's visibility timeout
    question: How do I keep a message from being redelivered while I work on it?
  - id: deleteMessage
    intent: Acknowledge and delete a message
    question: How do I acknowledge a message I've read so it's removed from the queue?
  phrasing_ops: 4
  slug: sakura-internet-queues-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: The Responses API from SAKURA internet — 1 operation(s) for responses.
  name: SAKURA internet Responses API
  phrasing_intents:
  - id: createResponse
    intent: Generate a model response
    question: How do I send a prompt to a model and get a generated response?
  phrasing_ops: 1
  slug: sakura-internet-responses-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: ユーザープロビジョニングに関する機能
  name: SAKURA internet SCIM API
  phrasing_intents:
  - id: listScimConfigurations
    intent: List user provisioning configurations
    question: Which SCIM user provisioning configurations exist in my account?
  - id: createScimConfiguration
    intent: Create a user provisioning configuration
    question: How do I set up SCIM user provisioning for my identity provider?
  - id: readScimConfiguration
    intent: Get a user provisioning configuration
    question: What are the settings of one SCIM provisioning configuration?
  - id: updateScimConfiguration
    intent: Rename a user provisioning configuration
    question: Can I rename an existing SCIM provisioning configuration?
  - id: deleteScimConfiguration
    intent: Delete a user provisioning configuration
    question: How do I remove a SCIM provisioning configuration?
  - id: regenerateScimConfigurationToken
    intent: Regenerate a SCIM provisioning token
    question: How do I rotate the secret token of a SCIM provisioning configuration?
  phrasing_ops: 6
  slug: sakura-internet-scim-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: The secretmanager-vault API from SAKURA internet — 4 operation(s) for secretmanager-vault.
  name: SAKURA internet Secretmanager Vault API
  phrasing_intents:
  - id: listVaults
    intent: List secret vaults
    question: Which secret vaults exist in my account?
  - id: createVault
    intent: Create a secret vault
    question: How do I create a new vault to store secrets?
  - id: readVault
    intent: Get a secret vault
    question: What are the details of one secret vault?
  - id: updateVault
    intent: Update a secret vault
    question: Can I rename or reconfigure an existing secret vault?
  - id: deleteVault
    intent: Delete a secret vault
    question: How do I permanently delete a secret vault?
  - id: listVaultSecrets
    intent: List secrets in a vault
    question: Which secrets are stored in a particular vault?
  - id: createVaultSecret
    intent: Add a secret to a vault
    question: How do I store a new password or API key in a vault?
  - id: deleteVaultSecret
    intent: Delete a secret from a vault
    question: Can I remove a secret from a vault by its name?
  phrasing_ops: 9
  slug: sakura-internet-secretmanager-vault-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: The service_class API from SAKURA internet — 2 operation(s) for service_class.
  name: SAKURA internet Service Class API
  phrasing_intents:
  - id: listLoadBalancerServiceClasses
    intent: List load balancer service classes
    question: Which load balancer service classes can I use for my AppRun clusters?
  - id: listWorkerServiceClasses
    intent: List worker node service classes
    question: What worker node service classes are available for my AppRun clusters?
  phrasing_ops: 2
  slug: sakura-internet-service-class-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: サービスポリシーに関する機能
  name: SAKURA internet Service Policy API
  phrasing_intents:
  - id: enableServicePolicy
    intent: サービスポリシーを有効化する
    question: さくらのクラウドIAMでサービスポリシーを有効にするにはどうすればいいですか?
  - id: disableServicePolicy
    intent: サービスポリシーを無効化する
    question: サービスポリシーをオフにするにはどうすればよいですか?
  - id: checkServicePolicyStatus
    intent: サービスポリシーの有効状態を確認する
    question: 今のサービスポリシーは有効になっていますか?
  - id: listServicePolicyRuleTemplates
    intent: ルールテンプレートの一覧を取得する
    question: 利用できるサービスポリシーのルールテンプレートにはどんなものがありますか?
  phrasing_ops: 4
  slug: sakura-internet-service-policy-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: サービスプリンシパルに関する機能
  name: SAKURA internet Service Principal API
  phrasing_intents:
  - id: listServicePrincipals
    intent: List service principals
    question: Which service principals exist in my project?
  - id: createServicePrincipal
    intent: Create a service principal
    question: How do I create a service principal for an application?
  - id: readServicePrincipal
    intent: Get a service principal
    question: What are the details of one service principal?
  - id: updateServicePrincipal
    intent: Update a service principal
    question: Can I rename an existing service principal?
  - id: deleteServicePrincipal
    intent: Delete a service principal
    question: How do I remove a service principal I no longer use?
  - id: issueServicePrincipalToken
    intent: Get a service principal token
    question: How does an application authenticate as a service principal?
  - id: listServicePrincipalKeys
    intent: List a service principal's keys
    question: Which keys are registered for a service principal?
  - id: uploadServicePrincipalKey
    intent: Register a public key for a service principal
    question: How do I register a user-generated public key for a service principal?
  phrasing_ops: 11
  slug: sakura-internet-service-principal-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: Service Endpoint Gateway に関する操作（一覧・取得など）をまとめたタグです。
  name: SAKURA internet Service Endpoint Gateway API
  phrasing_intents:
  - id: listServiceEndpointGateways
    intent: List service endpoint gateways
    question: Which service endpoint gateways exist in my account?
  - id: createServiceEndpointGateway
    intent: Create a service endpoint gateway
    question: How do I create a service endpoint gateway for my cloud appliances?
  - id: readServiceEndpointGateway
    intent: Get a service endpoint gateway
    question: What are the settings of one service endpoint gateway?
  - id: updateServiceEndpointGateway
    intent: Update a service endpoint gateway
    question: How do I change the settings of an existing service endpoint gateway?
  - id: deleteServiceEndpointGateway
    intent: Delete a service endpoint gateway
    question: How do I remove a service endpoint gateway I no longer use?
  - id: applyServiceEndpointGatewayConfig
    intent: Apply a service endpoint gateway's configuration
    question: How do I apply the configuration changes I made to a service endpoint gateway?
  phrasing_ops: 6
  slug: sakura-internet-serviceendpointgateway-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: SSO連携に関する機能
  name: SAKURA internet SSO API
  phrasing_intents:
  - id: listSsoProfiles
    intent: List SSO profiles
    question: Which SSO profiles are configured for single sign-on?
  - id: createSsoProfile
    intent: Create an SSO profile
    question: How do I set up single sign-on for my IdP?
  - id: readSsoProfile
    intent: Get an SSO profile
    question: What IdP settings does a given SSO profile use?
  - id: updateSsoProfile
    intent: Update an SSO profile
    question: Can I rotate the IdP certificate on an existing SSO profile?
  - id: deleteSsoProfile
    intent: Delete an SSO profile
    question: How do I remove an SSO profile I no longer use?
  - id: assignSsoProfile
    intent: Assign an SSO profile to all users
    question: How do I make an SSO profile apply to every user in my account?
  - id: unassignSsoProfile
    intent: Unassign an SSO profile from all users
    question: How do I stop an SSO profile from applying to my users?
  phrasing_ops: 7
  slug: sakura-internet-sso-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: The Tts API from SAKURA internet — 2 operation(s) for tts.
  name: SAKURA internet Tts API
  phrasing_intents:
  - id: createTtsAudioQuery
    intent: Create a TTS audio query
    question: How do I turn text into a TTS audio query before generating speech?
  - id: synthesizeTtsSpeech
    intent: Generate speech from an audio query
    question: How do I turn a TTS audio query into a WAV file?
  phrasing_ops: 2
  slug: sakura-internet-tts-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: The upload API from SAKURA internet — 1 operation(s) for upload.
  name: SAKURA internet Upload API
  phrasing_intents:
  - id: documents_upload
    intent: Upload a document for retrieval
    question: How do I upload a document so it can be retrieved later?
  phrasing_ops: 1
  slug: sakura-internet-upload-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: ユーザの2要素認証に関する機能
  name: SAKURA internet User 2fa API
  phrasing_intents:
  - id: deactivateOtp
    intent: Disable a user's OTP
    question: How do I turn off two-factor authentication for a user?
  - id: listTrustedDevices
    intent: List a user's trusted devices
    question: Which devices has a user trusted for two-factor authentication?
  - id: deleteTrustedDevice
    intent: Remove one trusted device
    question: How do I remove a single trusted device from a user?
  - id: clearTrustedDevices
    intent: Clear all trusted devices
    question: How do I clear every trusted device for a user at once?
  - id: listSecurityKeys
    intent: List a user's security keys
    question: Which security keys has a user registered?
  - id: readSecurityKey
    intent: Get one security key
    question: How do I view a single security key?
  - id: deleteSecurityKey
    intent: Delete a security key
    question: How do I remove a security key a user registered?
  phrasing_ops: 7
  slug: sakura-internet-user-2fa-api
- baseURL: https://secure.sakura.ad.jp/cloud/zone/tk1a/api/cloud/1.1/
  baseurl_source: declared
  description: ユーザに関する機能
  name: SAKURA internet User API
  phrasing_intents:
  - id: listUsers
    intent: List IAM users
    question: Which IAM users exist in my account?
  - id: createUser
    intent: Create an IAM user
    question: How do I create a new IAM user with a password?
  - id: readUser
    intent: Get an IAM user
    question: What are the details of one IAM user?
  - id: updateUser
    intent: Update an IAM user
    question: How do I change an existing IAM user's name or description?
  - id: deleteUser
    intent: Delete an IAM user
    question: How do I remove an IAM user from my account?
  - id: registerEmail
    intent: Register a mail address for a user
    question: How do I add an email address to an IAM user?
  - id: unregisterEmail
    intent: Remove a user's mail address
    question: How do I remove an email address from an IAM user?
  phrasing_ops: 7
  slug: sakura-internet-user-api
artifact_total: 161
common:
- group: other
  href: https://artifacts.apis.io/sakura-internet/capabilities/sakura-internet-capability-edges.yml
  title: SAKURA internet Business Capability Map
  type: CapabilityMap
  url: capabilities/sakura-internet-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sakura-internet/agentic-access/sakura-internet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sakura-internet-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sakura-internet/rate-limits/sakura-internet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sakura-internet-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sakura-internet/plans/sakura-internet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sakura-internet-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sakura-internet/rules/sakura-internet-rules.yml
  title: ''
  type: Spectral
  url: rules/sakura-internet-rules.yml
- group: design
  href: https://artifacts.apis.io/sakura-internet/rules/sakura-internet-phy-api-go-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sakura-internet-phy-api-go-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sakura-internet/json-ld/sakura-internet-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sakura-internet-context.jsonld
- group: design
  href: https://artifacts.apis.io/sakura-internet/vocabulary/sakura-internet-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sakura-internet-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sakura-internet/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sakura-internet/data-model/sakura-internet-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sakura-internet-data-model.yml
- group: build
  href: https://artifacts.apis.io/sakura-internet/cli/sakura-internet-cli.yml
  title: ''
  type: CLI
  url: cli/sakura-internet-cli.yml
- group: design
  href: https://artifacts.apis.io/sakura-internet/conventions/sakura-internet-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sakura-internet-conventions.yml
- group: start
  href: https://artifacts.apis.io/sakura-internet/sandbox/sakura-internet-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sakura-internet-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/sakura-internet/lifecycle/sakura-internet-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/sakura-internet-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sakura-internet/lifecycle/sakura-internet-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sakura-internet-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sakura-internet/errors/sakura-internet-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sakura-internet-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sakura-internet/conformance/sakura-internet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sakura-internet-conformance.yml
- group: other
  href: https://artifacts.apis.io/sakura-internet/overlays/sakura-internet-addon-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sakura-internet-addon-overlay.yaml
- group: build
  href: https://artifacts.apis.io/sakura-internet/mcp/sakura-internet-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/sakura-internet-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sakura-internet/mcp/sakura-internet-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sakura-internet-mcp.yml
- group: other
  href: https://artifacts.apis.io/sakura-internet/hosts/sakura-internet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sakura-internet-hosts.yml
- group: build
  href: https://artifacts.apis.io/sakura-internet/packages/sakura-internet-packages.yml
  title: ''
  type: SDKs
  url: packages/sakura-internet-packages.yml
- group: build
  href: https://artifacts.apis.io/sakura-internet/packages/sakura-internet-packages.yml
  title: ''
  type: Packages
  url: packages/sakura-internet-packages.yml
- group: auth
  href: https://artifacts.apis.io/sakura-internet/authentication/sakura-internet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sakura-internet-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sakura-internet/security/sakura-internet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sakura-internet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloud.sakura.ad.jp/
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/sacloud/phy-api-go/blob/64aa26e98ba90fc8731589c65234adbc5bea2222/.spectral.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://manual.sakura.ad.jp/api/cloud/portal/
- group: docs
  title: ''
  type: Documentation
  url: https://manual.sakura.ad.jp/cloud/
- group: docs
  title: ''
  type: APIReference
  url: https://manual.sakura.ad.jp/cloud-api/1.1/
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.sakura.ad.jp/payment/
- group: start
  title: ''
  type: SignUp
  url: https://secure.sakura.ad.jp/signup3/member-register/input.html?redirect=https://secure.sakura.ad.jp/cloud&gastep=cloud&service=cloud&is_phone_auth_required=true
- group: start
  title: ''
  type: Login
  url: https://secure.sakura.ad.jp/cloud/
- group: operate
  title: ''
  type: Support
  url: https://help.sakura.ad.jp/
- group: company
  title: ''
  type: Blog
  url: https://knowledge.sakura.ad.jp/
- group: company
  title: ''
  type: Newsroom
  url: https://cloud.sakura.ad.jp/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sakura-internet
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sacloud
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.sakura.ad.jp/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloud.sakura.ad.jp/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sakura.ad.jp/corporate/privacy/
- group: auth
  title: ''
  type: Security
  url: https://www.sakura.ad.jp/corporate/security/policy/
- group: company
  title: ''
  type: CorporateWebsite
  url: https://www.sakura.ad.jp/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/sakura_pr
- group: commercial
  href: https://artifacts.apis.io/sakura-internet/terms/sakura-internet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sakura-internet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sakura-internet/privacy/sakura-internet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sakura-internet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sakura-internet/eligibility/sakura-internet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sakura-internet-eligibility.yml
created: '2026-10-09'
description: SAKURA internet Inc. (さくらインターネット株式会社) is a Japanese internet infrastructure company operating data centers and offering hosting, domain, SSL, CDN, IoT and cloud services. Its flagship IaaS, SAKURA Cloud (さくらのクラウド), provides servers, GPU and confidential VMs, disks, object storage, load balancers, AppRun, KMS and secrets management, all controllable through the SAKURA Cloud REST API (v1.1) documented in its API portal, with open-source SDKs, Terraform provider and tooling published on GitHub under the sacloud organization.
finops:
- has_sources: true
  method: derived
  name: SAKURA internet Finops
  primary_unit: ''
  service_category: ''
  slug: sakura-internet-finops
  template: true
image: https://cloud.sakura.ad.jp/common/images/facebook_thumbs.gif
json_schemas:
- name: ActivationCreateInput
  property_count: 1
  slug: sakura-internet-activation-create-input
- name: ActivationOutput
  property_count: 3
  slug: sakura-internet-activation-output
- name: ActivationUpdateInput
  property_count: 2
  slug: sakura-internet-activation-update-input
- name: AddressListResponse
  property_count: 4
  slug: sakura-internet-address-list-response
- name: AuthConditions
  property_count: 3
  slug: sakura-internet-auth-conditions
- name: AutomatedActionInput
  property_count: 5
  slug: sakura-internet-automated-action-input
- name: AutomatedActionOutput
  property_count: 7
  slug: sakura-internet-automated-action-output
- name: BucketBillingItem
  property_count: 6
  slug: sakura-internet-bucket-billing-item
- name: BucketPenalty
  property_count: 1
  slug: sakura-internet-bucket-penalty
- name: Certificate
  property_count: 6
  slug: sakura-internet-certificate
- name: Developer message
  property_count: 2
  slug: sakura-internet-chat-completion-request-developer-message
- name: System message
  property_count: 2
  slug: sakura-internet-chat-completion-request-system-message
- name: Tool message
  property_count: 3
  slug: sakura-internet-chat-completion-request-tool-message
- name: ChatQueryRequest
  property_count: 9
  slug: sakura-internet-chat-query-request
- name: CheckDestinationStatusResponse
  property_count: 1
  slug: sakura-internet-check-destination-status-response
- name: CommonServiceItem
  property_count: 13
  slug: sakura-internet-common-service-item
- name: ConfigQueueRequest
  property_count: 1
  slug: sakura-internet-config-queue-request
- name: createApplicationBody
  property_count: 7
  slug: sakura-internet-create-application-body
- name: CreateApplicationVersionRequest
  property_count: 15
  slug: sakura-internet-create-application-version-request
- name: CreateAutoScalingGroupRequest
  property_count: 7
  slug: sakura-internet-create-auto-scaling-group-request
- name: CreateClusterRequest
  property_count: 4
  slug: sakura-internet-create-cluster-request
- name: CreateCommonServiceItemRequest
  property_count: 1
  slug: sakura-internet-create-common-service-item-request
- name: CreateInterfaceConnection
  property_count: 3
  slug: sakura-internet-create-interface-connection
- name: CreateQueueRequest
  property_count: 1
  slug: sakura-internet-create-queue-request
- name: CreateSubnetGroup
  property_count: 4
  slug: sakura-internet-create-subnet-group
- name: CreateSubnet
  property_count: 5
  slug: sakura-internet-create-subnet
- name: DatalakePostRequestBody
  property_count: 4
  slug: sakura-internet-datalake-post-request-body
- name: DdosRequestBody
  property_count: 3
  slug: sakura-internet-ddos-request-body
- name: dedicated_subnet
  property_count: 9
  slug: sakura-internet-dedicated-subnet
- name: DeploymentStatus
  property_count: 4
  slug: sakura-internet-deployment-status
- name: Document
  property_count: 10
  slug: sakura-internet-document
- name: DocumentUpload
  property_count: 8
  slug: sakura-internet-document-upload
- name: Domain
  property_count: 6
  slug: sakura-internet-domain
- name: EvaluationRule
  property_count: 4
  slug: sakura-internet-evaluation-rule
- name: GetCertificates
  property_count: 2
  slug: sakura-internet-get-certificates
- name: handler.createApplication
  property_count: 12
  slug: sakura-internet-handler-create-application
- name: handler.patchApplication
  property_count: 12
  slug: sakura-internet-handler-patch-application
- name: handler.readApplication
  property_count: 12
  slug: sakura-internet-handler-read-application
- name: handler.readVersion
  property_count: 10
  slug: sakura-internet-handler-read-version
- name: interface_port
  property_count: 9
  slug: sakura-internet-interface-port
- name: ListCommonServiceItemsResponse
  property_count: 4
  slug: sakura-internet-list-common-service-items-response
- name: ListLoadBalancerNodesResponse
  property_count: 2
  slug: sakura-internet-list-load-balancer-nodes-response
- name: ListWorkerNodesResponse
  property_count: 2
  slug: sakura-internet-list-worker-nodes-response
- name: LogStorage
  property_count: 15
  slug: sakura-internet-log-storage
- name: Message
  property_count: 7
  slug: sakura-internet-message
- name: MetricsStorage
  property_count: 12
  slug: sakura-internet-metrics-storage
- name: Models.Appliance.ApplianceApplyResponseBody
  property_count: 5
  slug: sakura-internet-models-appliance-appliance-apply-response-body
- name: Models.Appliance.CreateServiceEndpointGatewayResponseBody
  property_count: 2
  slug: sakura-internet-models-appliance-create-service-endpoint-gateway-response-body
- name: Models.Appliance.ListServiceEndpointGatewaysResponseBody
  property_count: 5
  slug: sakura-internet-models-appliance-list-service-endpoint-gateways-response-body
- name: Models.Appliance.ReadServiceEndpointGatewayInterfaceResponseBody
  property_count: 2
  slug: sakura-internet-models-appliance-read-service-endpoint-gateway-interface-response-body
- name: Models.Appliance.ReadServiceEndpointGatewayResponseBody
  property_count: 2
  slug: sakura-internet-models-appliance-read-service-endpoint-gateway-response-body
- name: Models.Appliance.UpdateServiceEndpointGatewayRequest
  property_count: 1
  slug: sakura-internet-models-appliance-update-service-endpoint-gateway-request
- name: NewMessage
  property_count: 5
  slug: sakura-internet-new-message
- name: NosqlCreateRequest
  property_count: 1
  slug: sakura-internet-nosql-create-request
- name: NosqlStatusResponse
  property_count: 2
  slug: sakura-internet-nosql-status-response
- name: Oidc
  property_count: 13
  slug: sakura-internet-oidc
- name: PaginatedCloudHSMClientList
  property_count: 5
  slug: sakura-internet-paginated-cloud-hsmclient-list
- name: PaginatedCloudHSMDocumentList
  property_count: 5
  slug: sakura-internet-paginated-cloud-hsmdocument-list
- name: PaginatedCloudHSMList
  property_count: 5
  slug: sakura-internet-paginated-cloud-hsmlist
- name: PaginatedCloudHSMSoftwareLicenseList
  property_count: 5
  slug: sakura-internet-paginated-cloud-hsmsoftware-license-list
- name: PaginatedDocumentChunkList
  property_count: 2
  slug: sakura-internet-paginated-document-chunk-list
- name: PaginatedDocumentListList
  property_count: 2
  slug: sakura-internet-paginated-document-list-list
- name: PaginatedSecretResponseList
  property_count: 5
  slug: sakura-internet-paginated-secret-response-list
- name: PaginatedVaultList
  property_count: 5
  slug: sakura-internet-paginated-vault-list
- name: patchApplicationBody
  property_count: 7
  slug: sakura-internet-patch-application-body
- name: PlanChangeReqBody
  property_count: 2
  slug: sakura-internet-plan-change-req-body
- name: PlanItem
  property_count: 5
  slug: sakura-internet-plan-item
- name: Plan
  property_count: 10
  slug: sakura-internet-plan
- name: port_channel
  property_count: 5
  slug: sakura-internet-port-channel
- name: PostCommonServiceItemRequest
  property_count: 1
  slug: sakura-internet-post-common-service-item-request
- name: private_network
  property_count: 6
  slug: sakura-internet-private-network
- name: ProjectApiKey
  property_count: 10
  slug: sakura-internet-project-api-key
- name: Project
  property_count: 8
  slug: sakura-internet-project
- name: PutCommonServiceItemRequest
  property_count: 1
  slug: sakura-internet-put-common-service-item-request
- name: QueryRequest
  property_count: 6
  slug: sakura-internet-query-request
- name: Quota
  property_count: 1
  slug: sakura-internet-quota
- name: ReadWorkerNodeResponse
  property_count: 1
  slug: sakura-internet-read-worker-node-response
- name: ReorderNotificationRoutingRequest
  property_count: 1
  slug: sakura-internet-reorder-notification-routing-request
- name: Route
  property_count: 17
  slug: sakura-internet-route
- name: SearchPostRequestBody
  property_count: 5
  slug: sakura-internet-search-post-request-body
- name: SendRequest
  property_count: 1
  slug: sakura-internet-send-request
- name: server
  property_count: 9
  slug: sakura-internet-server
- name: ServicePrincipalKey
  property_count: 7
  slug: sakura-internet-service-principal-key
- name: service
  property_count: 8
  slug: sakura-internet-service
- name: SetSecretRequest
  property_count: 1
  slug: sakura-internet-set-secret-request
- name: SpeechRequest
  property_count: 6
  slug: sakura-internet-speech-request
- name: SSOProfile
  property_count: 12
  slug: sakura-internet-ssoprofile
- name: Status
  property_count: 1
  slug: sakura-internet-status
- name: StreamingRequestBody
  property_count: 2
  slug: sakura-internet-streaming-request-body
- name: SubnetGroupListResponse
  property_count: 4
  slug: sakura-internet-subnet-group-list-response
- name: SubnetListResponse
  property_count: 4
  slug: sakura-internet-subnet-list-response
- name: TraceStorage
  property_count: 13
  slug: sakura-internet-trace-storage
- name: TtsAudioQuery
  property_count: 12
  slug: sakura-internet-tts-audio-query
- name: TtsSynthesisRequest
  property_count: 12
  slug: sakura-internet-tts-synthesis-request
- name: UpdateCommonServiceItemRequest
  property_count: 1
  slug: sakura-internet-update-common-service-item-request
- name: User
  property_count: 12
  slug: sakura-internet-user
- name: WafRequestBody
  property_count: 3
  slug: sakura-internet-waf-request-body
- name: WrappedLogStorage
  property_count: 16
  slug: sakura-internet-wrapped-log-storage
- name: WrappedMetricsStorage
  property_count: 13
  slug: sakura-internet-wrapped-metrics-storage
- name: WrappedTraceStorage
  property_count: 14
  slug: sakura-internet-wrapped-trace-storage
jsonld:
- class_count: 120
  name: Sakura Internet Context
  property_count: 192
  slug: sakura-internet-context
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 43 tools listed.
  name: SAKURA internet MCP Server
  slug: sacloud
modified: '2026-10-09'
name: SAKURA internet
nav: Providers
network: true
overview: 'SAKURA internet publishes 20 API contracts, indexed on the [APIs.io](https://apis.io/) network as 44 APIs, including AI API, Application API, Application Version API, and 41 more. Tagged areas include Company, Cloud Computing, Infrastructure-as-a-Service, Hosting, and Data Center.


  The SAKURA internet catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SAKURA internet''s developer surface includes CLI, sandbox, authentication, documentation, API reference, pricing, signup flow, and 40 more developer resources.'
plans:
- name: SAKURA internet Plans Pricing
  plan_count: 1
  slug: sakura-internet-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: SAKURA internet Rate Limits
  slug: sakura-internet-rate-limits
rules:
- authorship: provider
  effective_rule_count: 41
  extends:
  - spectral:oas
  name: SAKURA internet — phy api go rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: sakura-internet-phy-api-go-spectral-rules
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: SAKURA internet API Rules
  rule_count: 12
  severity_counts:
    error: 4
    hint: 0
    info: 3
    warn: 5
  slug: sakura-internet-rules
score:
  band: strong
  composite: 64.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.79
  coverage:
    artifact_dirs: 40
    catalog_earned: 79.3
    catalog_earned_first_party: 16.0
    catalog_gap: 35.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 28.0
    contract_quality: 78.8
    developer_ergonomics: 69.2
    discoverability: 71.7
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 64.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 67.4
      total: 43
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sakura-internet/sakura-internet-2026-10-11T125514.png
security:
- kind: authentication
  name: SAKURA internet Authentication
  slug: sakura-internet-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: SAKURA internet Domain Security
  slug: sakura-internet-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 7
skills:
- name: sakura-internet-answer-questions-over-documents
  slug: sakura-internet-answer-questions-over-documents
  url: https://artifacts.apis.io/sakura-internet/skills/sakura-internet-answer-questions-over-documents.md
- name: sakura-internet-chat-completion-with-ai-engine
  slug: sakura-internet-chat-completion-with-ai-engine
  url: https://artifacts.apis.io/sakura-internet/skills/sakura-internet-chat-completion-with-ai-engine.md
- name: sakura-internet-deploy-an-apprun-application
  slug: sakura-internet-deploy-an-apprun-application
  url: https://artifacts.apis.io/sakura-internet/skills/sakura-internet-deploy-an-apprun-application.md
- name: sakura-internet-encrypt-data-with-kms
  slug: sakura-internet-encrypt-data-with-kms
  url: https://artifacts.apis.io/sakura-internet/skills/sakura-internet-encrypt-data-with-kms.md
- name: sakura-internet-provision-a-bucket-with-scoped-keys
  slug: sakura-internet-provision-a-bucket-with-scoped-keys
  url: https://artifacts.apis.io/sakura-internet/skills/sakura-internet-provision-a-bucket-with-scoped-keys.md
- name: sakura-internet-send-a-notification
  slug: sakura-internet-send-a-notification
  url: https://artifacts.apis.io/sakura-internet/skills/sakura-internet-send-a-notification.md
- name: sakura-internet-send-and-consume-queue-messages
  slug: sakura-internet-send-and-consume-queue-messages
  url: https://artifacts.apis.io/sakura-internet/skills/sakura-internet-send-and-consume-queue-messages.md
slug: sakura-internet
tags:
- Company
- Cloud Computing
- Infrastructure-as-a-Service
- Hosting
- Data Center
- Japan
- Object Storage
- GPU
website: https://cloud.sakura.ad.jp/
---
