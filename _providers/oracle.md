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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4261
  human_in_the_loop: 161
  name: Oracle Agentic Access
  operation_count: 7770
  slug: oracle-agentic-access
  summary_line: 7770 operations · 4261 acting · 161 human-in-the-loop
api_count: 161
apis:
- description: REST APIs for Oracle Autonomous Database.
  name: Oracle Database REST APIs
  slug: oracle-database-rest-apis
- description: APIs for Oracle Integration Cloud services.
  name: Oracle Integration Cloud API
  slug: oracle-integration-cloud-api
- description: REST APIs for Oracle Fusion Applications.
  name: Oracle Fusion Cloud Applications API
  slug: oracle-fusion-cloud-applications-api
- description: REST APIs for viewing and managing data stored in Oracle Fusion Cloud Financials, including ERP processes, integrations, payables, receivables, general ledger, and fixed assets.
  name: Oracle Fusion Cloud Financials REST API
  slug: oracle-fusion-cloud-financials-rest-api
- description: REST APIs for viewing and managing human capital management data including workers, talent management, payroll, recruiting, benefits, and workforce compensation in Oracle Fusion Cloud HCM.
  name: Oracle Fusion Cloud HCM REST API
  slug: oracle-fusion-cloud-hcm-rest-api
- description: REST APIs for managing sales and service data in Oracle Fusion Cloud Customer Experience, including accounts, contacts, opportunities, leads, cases, interactions, and service requests.
  name: Oracle Fusion Cloud CX Sales and Service REST API
  slug: oracle-fusion-cloud-cx-sales-and-service-rest-api
- description: REST APIs for viewing and managing supply chain management data in Oracle Fusion Cloud SCM, including inventory, manufacturing, order management, procurement, and logistics.
  name: Oracle Fusion Cloud SCM REST API
  slug: oracle-fusion-cloud-scm-rest-api
- description: REST APIs for managing procurement data in Oracle Fusion Cloud including purchase orders, purchase requisitions, suppliers, sourcing, and change orders.
  name: Oracle Fusion Cloud Procurement REST API
  slug: oracle-fusion-cloud-procurement-rest-api
- description: REST APIs for Oracle Content Management.
  name: Oracle Content Management API
  slug: oracle-content-management-api
- description: Fully managed service providing customizable large language models for chat, text generation, summarization, reranking, and text embeddings, accessible via REST API and SDKs.
  name: OCI Generative AI API
  slug: oci-generative-ai-api
- description: Serverless AI service for image analysis and document understanding, supporting object detection, image classification, text recognition, and document analysis via pretrained and custom models.
  name: OCI AI Vision API
  slug: oci-ai-vision-api
- description: Serverless cloud AI service for sophisticated text analysis at scale, including sentiment analysis, named entity recognition, key phrase extraction, language detection, text classification, translatio
  name: OCI AI Language API
  slug: oci-ai-language-api
- description: AI service for converting audio and media files to accurate text transcriptions in JSON and SRT formats using automatic speech recognition, with support for real-time transcription, speaker diarizatio
  name: OCI AI Speech API
  slug: oci-ai-speech-api
- description: Service for creating managed API gateways that publish APIs with private or public endpoints, routing traffic from API clients to back-end services with authentication, rate limiting, CORS, and reques
  name: OCI API Gateway
  slug: oci-api-gateway
- description: Fully managed Kubernetes service for deploying and managing containerized applications, supporting virtual nodes for serverless operation, managed nodes, and self-managed nodes with GPU and high-perfo
  name: OCI Container Engine for Kubernetes API
  slug: oci-container-engine-for-kubernetes-api
- description: Fully managed, serverless Functions-as-a-Service platform built on the open source Fn Project engine, supporting Java, Python, Node, Go, Ruby, C#, and custom Docker containers with automatic scaling a
  name: OCI Functions API
  slug: oci-functions-api
- description: End-to-end CI/CD platform for building, testing, and deploying software on Oracle Cloud, with private Git repositories, build pipelines, and deployment strategies including blue-green and canary deplo
  name: OCI DevOps API
  slug: oci-devops-api
- description: Fully managed serverless platform for data science teams to build, train, deploy, and manage machine learning models with notebook sessions, jobs, pipelines, and model deployment as HTTP endpoints.
  name: OCI Data Science API
  slug: oci-data-science-api
- description: REST APIs for automating processes and programmatically accessing Oracle Analytics Cloud features including workbooks, datasets, data flows, connections, snapshots, and semantic models.
  name: Oracle Analytics Cloud REST API
  slug: oracle-analytics-cloud-rest-api
- description: REST APIs for managing Oracle Digital Assistant instances, skills, digital assistants, channels, conversation logs, and dynamic entities for building conversational AI experiences.
  name: Oracle Digital Assistant REST API
  slug: oracle-digital-assistant-rest-api
- description: REST APIs for managing identities, groups, policies, and access to Oracle Cloud Infrastructure resources, including SCIM 2.0 compliant identity domain endpoints for user and application management.
  name: OCI Identity and Access Management API
  slug: oci-identity-and-access-management-api
- description: REST APIs for managing scalable and durable object storage in Oracle Cloud Infrastructure, including bucket management, object upload and download, multipart uploads, and pre-authenticated requests.
  name: OCI Object Storage API
  slug: oci-object-storage-api
- description: APIs for actively and passively monitoring cloud resources using metrics and alarms, with support for custom metrics, metric aggregation, and alarm notifications across 80+ OCI services.
  name: OCI Monitoring API
  slug: oci-monitoring-api
- description: Publish and subscribe messaging service for setting up communication channels using topics and subscriptions, delivering messages via email, SMS, HTTPS endpoints, Slack, PagerDuty, and OCI Functions.
  name: OCI Notifications API
  slug: oci-notifications-api
- description: Managed messaging service for ingesting and consuming high-volume data streams in real time, compatible with the Apache Kafka API for seamless integration with existing Kafka applications.
  name: OCI Streaming API
  slug: oci-streaming-api
- description: Serverless messaging service for decoupling application components with reliable message delivery, supporting RESTful API with Open API specification and STOMP protocol for publishing and consuming me
  name: OCI Queue API
  slug: oci-queue-api
- description: APIs for managing encryption keys and secrets to securely access Oracle Cloud Infrastructure resources, with support for hardware security modules, external key management, and secret lifecycle manage
  name: OCI Vault API
  slug: oci-vault-api
- description: APIs for centralized log management across Oracle Cloud Infrastructure, enabling ingestion, search, and analysis of logs from OCI resources, custom applications, and on-premises environments.
  name: OCI Logging API
  slug: oci-logging-api
- description: REST APIs for provisioning, managing, and operating Oracle Autonomous Databases including serverless and dedicated infrastructure options, with built-in Oracle REST Data Services for developing RESTfu
  name: OCI Autonomous Database REST API
  slug: oci-autonomous-database-rest-api
- description: APIs for managing MySQL Database Service with HeatWave in-memory query accelerator on Oracle Cloud Infrastructure, supporting database system provisioning, backups, and REST endpoint configuration.
  name: OCI MySQL HeatWave API
  slug: oci-mysql-heatwave-api
- description: APIs for tracking resource changes across Oracle Cloud Infrastructure by defining rules that match emitted events and triggering actions such as invoking functions, publishing to streams, or sending n
  name: OCI Events API
  slug: oci-events-api
- description: 'Cloud-based log analytics service for indexing, enriching, and aggregating log data from applications and infrastructure, with machine learning powered insights and REST API based log collection from '
  name: OCI Logging Analytics API
  slug: oci-logging-analytics-api
- description: REST APIs for automating business processes in Oracle Cloud Infrastructure, enabling workflow design, task management, and process orchestration.
  name: Oracle Cloud Infrastructure Process Automation API
  slug: oracle-cloud-infrastructure-process-automation-api
- description: REST APIs for managing virtual cloud networks, subnets, security lists, route tables, internet gateways, NAT gateways, service gateways, and other networking resources in Oracle Cloud Infrastructure.
  name: OCI Networking API
  slug: oci-networking-api
- description: REST APIs for provisioning and managing block storage volumes that can be attached to compute instances, including volume backups, volume groups, boot volumes, and cross-region replication.
  name: OCI Block Volume API
  slug: oci-block-volume-api
- description: REST APIs for managing durable, scalable, and secure network file systems that can be connected to from any compute instance in a virtual cloud network, supporting NFS protocol and snapshots.
  name: OCI File Storage API
  slug: oci-file-storage-api
- description: REST APIs for managing load balancers that distribute traffic across backend servers, supporting HTTP, HTTPS, and TCP protocols with features including SSL termination, session persistence, and health
  name: OCI Load Balancer API
  slug: oci-load-balancer-api
- description: REST APIs for managing DNS zones, records, steering policies, and resolvers in Oracle Cloud Infrastructure, with support for DNSSEC, traffic management, and health checks.
  name: OCI DNS API
  slug: oci-dns-api
- description: 'REST APIs for managing web application firewall policies that protect applications from malicious and unwanted internet traffic, supporting protection against SQL injection, cross-site scripting, and '
  name: OCI Web Application Firewall API
  slug: oci-web-application-firewall-api
- description: REST APIs for sending high-volume and application-generated emails through Oracle Cloud Infrastructure, with support for SMTP and HTTPS submission, email domain management, DKIM configuration, and sup
  name: OCI Email Delivery API
  slug: oci-email-delivery-api
- description: REST APIs for managing Docker container images in Oracle Cloud Infrastructure Container Registry, a managed Docker v2 compliant registry service for storing, sharing, and managing container images.
  name: OCI Container Registry API
  slug: oci-container-registry-api
- description: REST APIs for organizing data integration projects, creating data flows, pipelines, and tasks to extract, transform, and load data across cloud and on-premises data sources.
  name: OCI Data Integration API
  slug: oci-data-integration-api
- description: REST APIs for running Apache Spark applications at any scale without deploying or managing infrastructure, with fully managed Spark clusters for batch processing, streaming, and machine learning workl
  name: OCI Data Flow API
  slug: oci-data-flow-api
- description: REST APIs for managing a metadata catalog of data assets, enabling data discovery, governance, and understanding of data lineage across Oracle Cloud and external data sources.
  name: OCI Data Catalog API
  slug: oci-data-catalog-api
- description: REST APIs for managing OCI Search Service with OpenSearch, a managed service for building in-application search solutions enabling full-text search, log analytics, and real-time application monitoring
  name: OCI Search with OpenSearch API
  slug: oci-search-with-opensearch-api
- description: REST APIs for automating infrastructure provisioning using Terraform configurations in Oracle Cloud Infrastructure, with support for stacks, jobs, drift detection, and resource discovery.
  name: OCI Resource Manager API
  slug: oci-resource-manager-api
- description: REST APIs for managing bastion sessions that provide restricted and time-limited access to target resources in private subnets that cannot otherwise be reached from the internet.
  name: OCI Bastion API
  slug: oci-bastion-api
- description: REST APIs for Oracle Application Express (APEX), a low-code development platform for building scalable and secure enterprise applications with RESTful web services and REST-enabled SQL.
  name: Oracle APEX REST API
  slug: oracle-apex-rest-api
- description: REST APIs for managing Oracle Visual Builder resources including applications, business objects, data import and export, and tenant-level credentials for building web and mobile applications.
  name: Oracle Visual Builder REST API
  slug: oracle-visual-builder-rest-api
- description: REST APIs and schema documentation for Oracle Customer Experience for Industries, providing industry-specific solutions for communications, media, utilities, and financial services.
  name: Oracle CX for Industries API
  slug: oracle-cx-for-industries-api
- description: Manage instance console connections for troubleshooting
  name: Oracle Console Connections API
  slug: oracle-console-connections-api
- description: Manage compute images used to launch instances
  name: Oracle Images API
  slug: oracle-images-api
- description: Manage compute instances including launch, terminate, and lifecycle operations
  name: Oracle Instances API
  slug: oracle-instances-api
- description: List available compute shapes that define CPU, memory, and networking resources
  name: Oracle Shapes API
  slug: oracle-shapes-api
- description: Manage virtual network interface card attachments for instances
  name: Oracle VNIC Attachments API
  slug: oracle-vnic-attachments-api
- description: Manage block volume attachments for instances
  name: Oracle Volume Attachments API
  slug: oracle-volume-attachments-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The accessGovernanceCP API from Oracle — 10 operation(s) for accessgovernancecp.
  name: Oracle Access Governance CP API
  phrasing_intents:
  - id: ListGovernanceInstances
    intent: List governance instances in a compartment
    question: Which governance instances exist in my tenancy?
  - id: CreateGovernanceInstance
    intent: Create a governance instance
    question: How do I create a governance instance for identity governance?
  - id: GetGovernanceInstanceConfiguration
    intent: Get the governance instance tenancy configuration
    question: What is the tenancy-wide governance instance configuration?
  - id: UpdateGovernanceInstanceConfiguration
    intent: Update the governance instance tenancy configuration
    question: How do I change the sender email for governance instance notifications?
  - id: DeleteGovernanceInstance
    intent: Delete a governance instance
    question: How do I delete a governance instance I no longer need?
  - id: GetGovernanceInstance
    intent: Get a governance instance
    question: How do I look up one governance instance by OCID?
  - id: UpdateGovernanceInstance
    intent: Update a governance instance
    question: Can I change the license type of an existing governance instance?
  - id: AddGovernanceInstanceLock
    intent: Lock a governance instance
    question: How do I lock a governance instance so it can't be changed?
  phrasing_ops: 15
  slug: oracle-accessgovernancecp-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The Account API from Oracle — 2 operation(s) for account.
  name: Oracle Account API
  phrasing_intents:
  - id: GetLaunchEligibility
    intent: Check if a PIC image can be launched
    question: Is my tenancy eligible to launch a pre-installed container image?
  - id: GetThirdPartyPaidListingEligibility
    intent: Check eligibility for third-party paid listings
    question: Can my tenancy see third-party paid listings?
  phrasing_ops: 2
  slug: oracle-account-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The AiDataPlatform API from Oracle — 7 operation(s) for aidataplatform.
  name: Oracle AI Data Platform API
  phrasing_intents:
  - id: ListWorkRequests
    intent: List work requests in a compartment
    question: Which asynchronous work requests have been run in my compartment?
  - id: CancelWorkRequest
    intent: Cancel a work request
    question: Can I cancel a work request that is still running?
  - id: GetWorkRequest
    intent: Get the status of a work request
    question: Has my long-running work request finished yet?
  - id: ListWorkRequestErrors
    intent: List errors for a work request
    question: What errors occurred during a work request?
  - id: ListWorkRequestLogs
    intent: List logs for a work request
    question: Can I read the log output of a work request?
  - id: ListAiDataPlatforms
    intent: List AI data platforms
    question: Which AI data platforms exist in my compartment?
  - id: CreateAiDataPlatform
    intent: Create an AI data platform
    question: How do I create an AI data platform in a compartment?
  - id: DeleteAiDataPlatform
    intent: Delete an AI data platform
    question: How do I delete an AI data platform?
  phrasing_ops: 11
  slug: oracle-aidataplatform-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The AIServiceDocument API from Oracle — 19 operation(s) for aiservicedocument.
  name: Oracle AI Service Document API
  phrasing_intents:
  - id: AnalyzeDocument
    intent: Analyze a document with Document AI
    question: How do I extract text and data from a scanned invoice with Document AI?
  - id: GetModelType
    intent: Get a document model's capabilities
    question: What versions and capabilities does a Document AI model type have?
  - id: ListModels
    intent: List document models in a compartment
    question: Which Document AI models exist in my compartment?
  - id: CreateModel
    intent: Create a document model
    question: How do I train a custom document model on my invoices?
  - id: DeleteModel
    intent: Delete a document model
    question: How do I delete a trained document model?
  - id: GetModel
    intent: Get a document model
    question: What are the details of one trained document model?
  - id: PatchModel
    intent: Patch selected fields of a document model
    question: Can I change just a model's description without a full update?
  - id: UpdateModel
    intent: Update a document model's metadata
    question: Can I rename an existing document model?
  phrasing_ops: 27
  slug: oracle-aiservicedocument-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: API operations for language(NLP)
  name: Oracle AI Service Language API
  phrasing_intents:
  - id: BatchDetectDominantLanguage
    intent: Detect the dominant language of text
    question: How do I find which language a piece of text is in?
  - id: BatchDetectHealthEntity
    intent: Extract health entities from text
    question: Can I extract medical terms like drugs and conditions from clinical text?
  - id: BatchDetectLanguageEntities
    intent: Extract named entities from text
    question: How do I pull out people, places and organizations from a document?
  - id: BatchDetectLanguageKeyPhrases
    intent: Extract key phrases from text
    question: Which phrases best summarize a long document?
  - id: BatchDetectLanguagePiiEntities
    intent: Extract PII and PHI from text
    question: How do I redact personal data like phone numbers and emails from text?
  - id: BatchDetectLanguageSentiments
    intent: Analyze sentiment at sentence or aspect level
    question: How do I get sentiment per sentence instead of per document?
  - id: BatchDetectLanguageTextClassification
    intent: Classify text into pre-defined categories
    question: How do I automatically categorize customer feedback into topics?
  - id: BatchLanguageTranslation
    intent: Translate text to another language
    question: How do I translate a batch of documents into another language?
  phrasing_ops: 44
  slug: oracle-aiservicelanguage-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The AIServiceSpeech API from Oracle — 13 operation(s) for aiservicespeech.
  name: Oracle AI Service Speech API
  phrasing_intents:
  - id: CreateRealtimeSessionToken
    intent: Get a token for a real-time session
    question: How do I get an auth token to start a real-time transcription session?
  - id: SynthesizeSpeech
    intent: Convert text into speech
    question: How do I turn text into spoken audio with a custom voice?
  - id: ListCustomizations
    intent: List speech customizations
    question: Which custom speech models have I trained?
  - id: CreateCustomization
    intent: Train a custom speech model
    question: How do I train a custom speech model on my own audio?
  - id: DeleteCustomization
    intent: Delete a speech customization
    question: How do I delete a custom speech model I trained?
  - id: GetCustomization
    intent: Get a speech customization
    question: What state is my custom speech model in?
  - id: UpdateCustomization
    intent: Update a speech customization
    question: Can I change the training data of a custom speech model?
  - id: ChangeCustomizationCompartment
    intent: Move a speech customization to another compartment
    question: Can I move a custom speech model to a different compartment?
  phrasing_ops: 19
  slug: oracle-aiservicespeech-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The AIServiceVision API from Oracle — 35 operation(s) for aiservicevision.
  name: Oracle AI Service Vision API
  phrasing_intents:
  - id: AnalyzeDocument
    intent: Analyze a document image
    question: How do I extract text and tables from a scanned invoice image?
  - id: AnalyzeImage
    intent: Analyze an image for objects and scenes
    question: How do I detect objects in a photo with Vision?
  - id: CreateDocumentJob
    intent: Start a batch job to analyze many documents
    question: How do I analyze thousands of invoices in one batch?
  - id: GetDocumentJob
    intent: Get a batch document job
    question: Has my batch document job finished?
  - id: CancelDocumentJob
    intent: Cancel a batch document job
    question: How do I stop a document batch job that is still running?
  - id: CreateImageJob
    intent: Start a batch job to analyze many images
    question: How do I detect objects across a whole folder of photos?
  - id: GetImageJob
    intent: Get a batch image job
    question: Has my batch image job finished?
  - id: CancelImageJob
    intent: Cancel a batch image job
    question: How do I stop an image batch job that is still running?
  phrasing_ops: 54
  slug: oracle-aiservicevision-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The analytics API from Oracle — 17 operation(s) for analytics.
  name: Oracle Analytics API
  phrasing_intents:
  - id: ListAnalyticsInstances
    intent: List Analytics instances
    question: Which Analytics instances are running in my compartment?
  - id: CreateAnalyticsInstance
    intent: Create an Analytics instance
    question: How do I provision a new Analytics instance for my analytics workloads?
  - id: DeleteAnalyticsInstance
    intent: Delete an Analytics instance
    question: Can I remove an Analytics Cloud instance I no longer need?
  - id: GetAnalyticsInstance
    intent: Get an Analytics instance
    question: What are the details of one Analytics instance?
  - id: UpdateAnalyticsInstance
    intent: Update an Analytics instance
    question: How do I change the email notification address on an Analytics instance?
  - id: ChangeAnalyticsInstanceCompartment
    intent: Move an Analytics instance to another compartment
    question: How do I move an Analytics instance into a different compartment?
  - id: ChangeAnalyticsInstanceNetworkEndpoint
    intent: Change an Analytics instance's network endpoint
    question: How do I change the network endpoint of an Analytics instance?
  - id: ScaleAnalyticsInstance
    intent: Scale an Analytics instance up or down
    question: How do I scale an Analytics instance to more OLPU capacity?
  phrasing_ops: 24
  slug: oracle-analytics-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The announcement API from Oracle — 4 operation(s) for announcement.
  name: Oracle Announcement API
  phrasing_intents:
  - id: ListAnnouncements
    intent: List announcements for a compartment
    question: What announcements are affecting a particular service or platform in my tenancy?
  - id: GetAnnouncement
    intent: Get an announcement
    question: What does a specific announcement say and when does it expire?
  - id: GetAnnouncementCompartment
    intent: Get the compartment of an announcement
    question: Which compartment does an announcement belong to?
  - id: GetAnnouncementUserStatus
    intent: Check whether I've read an announcement
    question: Have I already acknowledged a particular announcement?
  - id: UpdateAnnouncementUserStatus
    intent: Mark an announcement as read
    question: How do I mark an announcement as acknowledged?
  phrasing_ops: 5
  slug: oracle-announcement-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The announcementsPreferences API from Oracle — 2 operation(s) for announcementspreferences.
  name: Oracle Announcements Preferences API
  phrasing_intents:
  - id: ListAnnouncementsPreferences
    intent: List email announcement preferences
    question: Which email preferences does my tenancy have for receiving announcements?
  - id: CreateAnnouncementsPreference
    intent: Set email preferences for announcements
    question: How do I stop receiving informational announcements by email?
  - id: GetAnnouncementsPreference
    intent: Get an announcement email preference
    question: What type and time zone are set for one announcement preference?
  - id: UpdateAnnouncementsPreference
    intent: Update an announcement email preference
    question: How do I change the time zone on an existing announcement preference?
  phrasing_ops: 4
  slug: oracle-announcementspreferences-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The announcementSubscription API from Oracle — 5 operation(s) for announcementsubscription.
  name: Oracle Announcement Subscription API
  phrasing_intents:
  - id: ListAnnouncementSubscriptions
    intent: List announcement subscriptions
    question: Which announcement subscriptions exist in my compartment?
  - id: CreateAnnouncementSubscription
    intent: Subscribe to announcements by topic
    question: How do I get Oracle announcements pushed to a Notifications topic?
  - id: DeleteAnnouncementSubscription
    intent: Delete an announcement subscription
    question: How do I stop receiving announcements by deleting a subscription?
  - id: GetAnnouncementSubscription
    intent: Get an announcement subscription
    question: What filters and topic does a specific announcement subscription use?
  - id: UpdateAnnouncementSubscription
    intent: Change an announcement subscription's topic or filters
    question: How do I change the Notifications topic an announcement subscription sends to?
  - id: ChangeAnnouncementSubscriptionCompartment
    intent: Move an announcement subscription to another compartment
    question: How do I move an announcement subscription to a different compartment?
  - id: CreateFilterGroup
    intent: Add a filter group to an announcement subscription
    question: How do I group announcement filters together in an existing subscription?
  - id: DeleteFilterGroup
    intent: Delete a filter group from an announcement subscription
    question: How do I remove a filter group from an announcement subscription?
  phrasing_ops: 9
  slug: oracle-announcementsubscription-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The apiGateway API from Oracle — 18 operation(s) for apigateway.
  name: Oracle API Gateway API
  phrasing_intents:
  - id: ListApis
    intent: List APIs in a compartment
    question: Which APIs are defined in my compartment?
  - id: CreateApi
    intent: Create an API
    question: How do I import an OpenAPI specification into a new API?
  - id: DeleteApi
    intent: Delete an API
    question: How do I delete an API?
  - id: GetApi
    intent: Get an API
    question: What is the specification of a particular API?
  - id: UpdateApi
    intent: Update an API
    question: How do I change the specification of an existing API?
  - id: AddApiLock
    intent: Lock an API
    question: How do I lock an API so it can't be changed?
  - id: ChangeApiCompartment
    intent: Move an API to another compartment
    question: How do I move an API to a different compartment?
  - id: RemoveApiLock
    intent: Remove a lock from an API
    question: How do I unlock an API so I can edit it?
  phrasing_ops: 27
  slug: oracle-apigateway-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The apiMetadata API from Oracle — 3 operation(s) for apimetadata.
  name: Oracle API Metadata API
  phrasing_intents:
  - id: ListApiMetadata
    intent: List API metadata entries
    question: Which API metadata entries exist in a compartment?
  - id: ListApiMetadataByEntityTypes
    intent: Group API metadata by entity type
    question: How are API metadata entries grouped by entity type?
  - id: GetApiMetadata
    intent: Get an API metadata entry
    question: What are the details of one API metadata entry?
  phrasing_ops: 3
  slug: oracle-apimetadata-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The apmDomain API from Oracle — 11 operation(s) for apmdomain.
  name: Oracle Apm Domain API
  phrasing_intents:
  - id: ListApmDomains
    intent: List APM domains in a compartment
    question: Which Application Performance Monitoring domains exist in my compartment?
  - id: CreateApmDomain
    intent: Create an APM domain
    question: How do I create a new Application Performance Monitoring domain?
  - id: DeleteApmDomain
    intent: Delete an APM domain
    question: How do I delete an Application Performance Monitoring domain?
  - id: GetApmDomain
    intent: Get an APM domain
    question: What are the details of one APM domain?
  - id: UpdateApmDomain
    intent: Update an APM domain
    question: How do I rename an existing APM domain?
  - id: ChangeApmDomainCompartment
    intent: Move an APM domain to another compartment
    question: How do I move an APM domain into a different compartment?
  - id: GenerateDataKeys
    intent: Generate new data keys for an APM domain
    question: How do I generate fresh data keys for an APM domain?
  - id: RemoveDataKeys
    intent: Remove data keys from an APM domain
    question: How do I revoke data keys so agents can no longer upload to an APM domain?
  phrasing_ops: 14
  slug: oracle-apmdomain-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The apmSynthetic API from Oracle — 13 operation(s) for apmsynthetic.
  name: Oracle Apm Synthetic API
  phrasing_intents:
  - id: ListDedicatedVantagePoints
    intent: List dedicated vantage points
    question: Which dedicated vantage points are registered in my APM domain?
  - id: CreateDedicatedVantagePoint
    intent: Register a dedicated vantage point
    question: How do I register a dedicated vantage point in an APM domain?
  - id: DeleteDedicatedVantagePoint
    intent: Deregister a dedicated vantage point
    question: How do I deregister a dedicated vantage point?
  - id: GetDedicatedVantagePoint
    intent: Get a dedicated vantage point
    question: What are the details of one dedicated vantage point?
  - id: UpdateDedicatedVantagePoint
    intent: Update a dedicated vantage point
    question: Can I change the status of a dedicated vantage point?
  - id: ListMonitors
    intent: List monitors in an APM domain
    question: Which monitors are configured in my APM domain?
  - id: CreateMonitor
    intent: Create a monitor
    question: How do I create a browser or REST monitor that runs on dedicated vantage points?
  - id: DeleteMonitor
    intent: Delete a monitor
    question: How do I delete a monitor?
  phrasing_ops: 28
  slug: oracle-apmsynthetic-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The applicationDependencyManagement API from Oracle — 24 operation(s) for applicationdependencymanagement.
  name: Oracle Application Dependency Management API
  phrasing_intents:
  - id: ListKnowledgeBases
    intent: List vulnerability knowledge bases
    question: Which knowledge bases hold my dependency vulnerability data?
  - id: CreateKnowledgeBase
    intent: Create a knowledge base for application dependencies
    question: How do I create a knowledge base for tracking application dependencies?
  - id: DeleteKnowledgeBase
    intent: Delete a knowledge base
    question: How do I delete a knowledge base?
  - id: GetKnowledgeBase
    intent: Get a knowledge base
    question: What are the details of one knowledge base?
  - id: UpdateKnowledgeBase
    intent: Update a knowledge base
    question: Can I rename a knowledge base?
  - id: ChangeKnowledgeBaseCompartment
    intent: Move a knowledge base to another compartment
    question: Can I move a knowledge base to a different compartment?
  - id: ListRemediationRecipes
    intent: List remediation recipes
    question: Which remediation recipes are set up for fixing dependencies?
  - id: CreateRemediationRecipe
    intent: Create a remediation recipe
    question: How do I create a recipe that auto-remediates vulnerable dependencies?
  phrasing_ops: 37
  slug: oracle-applicationdependencymanagement-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The appmgmtControl API from Oracle — 8 operation(s) for appmgmtcontrol.
  name: Oracle Appmgmt Control API
  phrasing_intents:
  - id: ListMonitoredInstances
    intent: List monitored instances in a compartment
    question: Which compute instances are being monitored in my compartment?
  - id: GetMonitoredInstance
    intent: Get details of one monitored instance
    question: What are the details of a specific monitored instance?
  - id: ActivateMonitoringPlugin
    intent: Activate the Resource Monitoring plugin on an instance
    question: How do I turn on resource monitoring for a compute instance?
  - id: PublishTopProcessesMetrics
    intent: Start collecting top CPU and memory processes
    question: Can I start collecting top processes for a monitored instance?
  - id: ListWorkRequests
    intent: List asynchronous work requests in a compartment
    question: What long-running work requests are in progress in my compartment?
  - id: GetWorkRequest
    intent: Check the status of a work request
    question: Has my long-running work request finished?
  - id: ListWorkRequestErrors
    intent: List errors from a work request
    question: Which errors occurred during a work request?
  - id: ListWorkRequestLogs
    intent: List logs from a work request
    question: Where can I read the log output of a work request?
  phrasing_ops: 8
  slug: oracle-appmgmtcontrol-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The approvalTemplate API from Oracle — 3 operation(s) for approvaltemplate.
  name: Oracle Approval Template API
  phrasing_intents:
  - id: ListApprovalTemplates
    intent: List approval templates
    question: Which approval templates are defined in my compartment?
  - id: CreateApprovalTemplate
    intent: Create an approval template
    question: How do I create a new approval template for a lockbox?
  - id: DeleteApprovalTemplate
    intent: Delete an approval template
    question: How do I delete an approval template I no longer use?
  - id: GetApprovalTemplate
    intent: Get an approval template
    question: What approver levels does a given approval template have?
  - id: UpdateApprovalTemplate
    intent: Update an approval template
    question: Can I change the approver levels on an existing approval template?
  - id: ChangeApprovalTemplateCompartment
    intent: Move an approval template to another compartment
    question: Can I move an approval template into a different compartment?
  phrasing_ops: 6
  slug: oracle-approvaltemplate-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The artifacts API from Oracle — 17 operation(s) for artifacts.
  name: Oracle Artifacts API
  phrasing_intents:
  - id: GetContainerConfiguration
    intent: Get the container image configuration
    question: What container image settings are configured for my compartment?
  - id: UpdateContainerConfiguration
    intent: Update the container image configuration
    question: How do I change the container image configuration for a compartment?
  - id: ListContainerImageSignatures
    intent: List signatures on container images
    question: Which signatures have been uploaded for a container image?
  - id: CreateContainerImageSignature
    intent: Upload a signature to a container image
    question: How do I sign a container image with a KMS key?
  - id: DeleteContainerImageSignature
    intent: Delete a container image signature
    question: How do I remove a signature from a container image?
  - id: GetContainerImageSignature
    intent: Get a container image signature
    question: What metadata is stored for one container image signature?
  - id: UpdateContainerImageSignature
    intent: Update a container image signature
    question: Can I change the tags on an existing container image signature?
  - id: ListContainerImages
    intent: List container images in a compartment
    question: Which container images exist in my compartment?
  phrasing_ops: 33
  slug: oracle-artifacts-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The attributes API from Oracle — 8 operation(s) for attributes.
  name: Oracle Attributes API
  phrasing_intents:
  - id: BulkActivateAttribute
    intent: Activate attributes in an APM Domain
    question: How do I turn on attribute collection for a set of attributes in an APM Domain?
  - id: PutToggleAutoActivate
    intent: Turn autoactivation on or off for a data key type
    question: How do I stop autoactivation of private data keys in my APM Domain?
  - id: BulkDeActivateAttribute
    intent: Deactivate attributes in an APM Domain
    question: How do I stop collecting certain attributes in my APM Domain?
  - id: BulkPinAttribute
    intent: Pin attributes in an APM Domain
    question: How do I make attributes stay collected and not autoactivate?
  - id: BulkUnpinAttribute
    intent: Unpin attributes in an APM Domain
    question: How do I unpin attributes so they can autoactivate again?
  - id: BulkUpdateAttribute
    intent: Update properties of attributes in an APM Domain
    question: How do I change the properties of several attributes at once?
  - id: BulkUpdateAttributeNotes
    intent: Add or edit notes on attributes
    question: How do I annotate attributes with notes that survive deactivation?
  - id: GetStatusAutoActivate
    intent: Check autoactivation status for a data key type
    question: Is autoactivation turned on for private data keys in my APM Domain?
  phrasing_ops: 8
  slug: oracle-attributes-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: Autoscaling Service
  name: Oracle Auto Scaling API
  phrasing_intents:
  - id: ListAutoScalingConfigurations
    intent: List autoscaling configurations
    question: Which autoscaling configurations exist in my compartment?
  - id: CreateAutoScalingConfiguration
    intent: Create an autoscaling configuration
    question: How do I set up autoscaling for an instance pool?
  - id: DeleteAutoScalingConfiguration
    intent: Delete an autoscaling configuration
    question: How do I remove an autoscaling configuration I no longer need?
  - id: GetAutoScalingConfiguration
    intent: Get an autoscaling configuration
    question: What policies and settings does one autoscaling configuration have?
  - id: UpdateAutoScalingConfiguration
    intent: Update an autoscaling configuration
    question: Can I change the name or cooldown of an existing autoscaling config?
  - id: ChangeAutoScalingConfigurationCompartment
    intent: Move an autoscaling config to another compartment
    question: Can I move an autoscaling configuration into a different compartment?
  - id: ListAutoScalingPolicies
    intent: List policies of an autoscaling config
    question: What scaling policies are attached to an autoscaling configuration?
  - id: CreateAutoScalingPolicy
    intent: Add a policy to an autoscaling config
    question: How do I add a schedule-based or threshold-based policy to an autoscaling config?
  phrasing_ops: 11
  slug: oracle-autoscaling-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The bastion API from Oracle — 9 operation(s) for bastion.
  name: Oracle Bastion API
  phrasing_intents:
  - id: ListBastions
    intent: List bastions in a compartment
    question: Which bastions are set up in my compartment for secure access?
  - id: CreateBastion
    intent: Create a bastion
    question: How do I set up a bastion so I can reach private resources?
  - id: DeleteBastion
    intent: Delete a bastion
    question: How do I tear down a bastion I no longer need?
  - id: GetBastion
    intent: Get a bastion
    question: What are the details of one bastion?
  - id: UpdateBastion
    intent: Update a bastion
    question: Can I change the maximum session time on an existing bastion?
  - id: ChangeBastionCompartment
    intent: Move a bastion to another compartment
    question: Can I move a bastion into a different compartment?
  - id: ListSessions
    intent: List sessions on a bastion
    question: Which sessions are open on a bastion?
  - id: CreateSession
    intent: Create a bastion session
    question: How do I let a user connect to a target resource through a bastion?
  phrasing_ops: 15
  slug: oracle-bastion-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The batchComputing API from Oracle — 29 operation(s) for batchcomputing.
  name: Oracle Batch Computing API
  phrasing_intents:
  - id: ListBatchContextShapes
    intent: List shapes allowed for batch contexts
    question: Which compute shapes can I use when creating a batch context?
  - id: ListBatchContexts
    intent: List batch contexts
    question: Which batch contexts exist in my compartment?
  - id: CreateBatchContext
    intent: Create a batch context
    question: How do I create a batch context for running my jobs?
  - id: DeleteBatchContext
    intent: Delete a batch context
    question: How do I delete a batch context?
  - id: GetBatchContext
    intent: Get a batch context
    question: What fleets and network does a batch context use?
  - id: UpdateBatchContext
    intent: Update a batch context
    question: Can I change the description or display name of a batch context?
  - id: ChangeBatchContextCompartment
    intent: Move a batch context to another compartment
    question: Can I move a batch context into a different compartment?
  - id: StartBatchContext
    intent: Activate a batch context
    question: How do I start a batch context so it accepts new jobs?
  phrasing_ops: 44
  slug: oracle-batchcomputing-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The bds API from Oracle — 74 operation(s) for bds.
  name: Oracle Bds API
  phrasing_intents:
  - id: CreateBdsCapacityReport
    intent: Create a Big Data Service capacity report
    question: How do I generate a capacity report for my Big Data Service clusters?
  - id: ListBdsClusterVersions
    intent: List Big Data Service cluster versions
    question: Which Hadoop and BDS versions can I create a cluster with?
  - id: ListBdsInstances
    intent: List Big Data Service clusters in a compartment
    question: Which Big Data Service clusters exist in my compartment?
  - id: CreateBdsInstance
    intent: Create a Big Data Service cluster
    question: How do I spin up a new Big Data Service cluster?
  - id: DeleteBdsInstance
    intent: Delete a Big Data Service cluster
    question: How do I tear down a Big Data Service cluster?
  - id: GetBdsInstance
    intent: View a Big Data Service cluster
    question: What is the configuration of one Big Data Service cluster?
  - id: UpdateBdsInstance
    intent: Update a Big Data Service cluster
    question: Can I rename a Big Data Service cluster or change its network config?
  - id: AddBlockStorage
    intent: Add block storage to worker nodes
    question: How do I add more block storage to my worker nodes?
  phrasing_ops: 97
  slug: oracle-bds-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The billingSchedule API from Oracle — 1 operation(s) for billingschedule.
  name: Oracle Billing Schedule API
  phrasing_intents:
  - id: ListBillingSchedules
    intent: List billing schedules for a subscription
    question: What billing schedules are set up for my subscription?
  phrasing_ops: 1
  slug: oracle-billingschedule-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The blockchainPlatform API from Oracle — 15 operation(s) for blockchainplatform.
  name: Oracle Blockchain Platform API
  phrasing_intents:
  - id: ListBlockchainPlatforms
    intent: List blockchain platforms in a compartment
    question: Which blockchain platforms exist in my compartment?
  - id: CreateBlockchainPlatform
    intent: Create a blockchain platform instance
    question: How do I spin up a new blockchain platform instance?
  - id: DeleteBlockchainPlatform
    intent: Delete a blockchain platform
    question: How do I delete a blockchain platform I no longer need?
  - id: GetBlockchainPlatform
    intent: Get a blockchain platform
    question: What shape and role does a blockchain platform have?
  - id: UpdateBlockchainPlatform
    intent: Update a blockchain platform
    question: Can I change the storage size of an existing blockchain platform?
  - id: ChangeBlockchainPlatformCompartment
    intent: Move a blockchain platform to another compartment
    question: Can I move a blockchain platform into a different compartment?
  - id: ScaleBlockchainPlatform
    intent: Scale a blockchain platform's peers and OSNs
    question: How do I add more peers or OSNs to an existing blockchain platform?
  - id: PreviewScaleBlockchainPlatform
    intent: Preview scaling a blockchain platform
    question: What would happen to my platform if I added peers or OSNs?
  phrasing_ops: 25
  slug: oracle-blockchainplatform-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The blockstorage API from Oracle — 33 operation(s) for blockstorage.
  name: Oracle Blockstorage API
  phrasing_intents:
  - id: ListBlockVolumeReplicas
    intent: List block volume replicas
    question: Which block volume replicas exist in an availability domain?
  - id: GetBlockVolumeReplica
    intent: Get a block volume replica
    question: What is the status of a block volume replica?
  - id: ListBootVolumeBackups
    intent: List boot volume backups
    question: Which boot volume backups exist in a compartment?
  - id: CreateBootVolumeBackup
    intent: Back up a boot volume
    question: How do I back up a boot volume?
  - id: DeleteBootVolumeBackup
    intent: Delete a boot volume backup
    question: How do I delete a boot volume backup?
  - id: GetBootVolumeBackup
    intent: Get a boot volume backup
    question: What state is a boot volume backup in?
  - id: UpdateBootVolumeBackup
    intent: Rename or retag a boot volume backup
    question: Can I rename a boot volume backup?
  - id: ChangeBootVolumeBackupCompartment
    intent: Move a boot volume backup to another compartment
    question: Can I move a boot volume backup into a different compartment?
  phrasing_ops: 60
  slug: oracle-blockstorage-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The budget API from Oracle — 4 operation(s) for budget.
  name: Oracle Budget API
  phrasing_intents:
  - id: ListBudgets
    intent: List budgets in a compartment
    question: Which budgets are set up in my compartment?
  - id: CreateBudget
    intent: Create a budget
    question: How do I set a monthly spending budget for a compartment?
  - id: DeleteBudget
    intent: Delete a budget
    question: How do I remove a budget I no longer need?
  - id: GetBudget
    intent: Get a budget
    question: What amount and reset period does a particular budget have?
  - id: UpdateBudget
    intent: Update a budget
    question: Can I change the amount of an existing budget?
  - id: ListAlertRules
    intent: List alert rules for a budget
    question: What alert rules are attached to a budget?
  - id: CreateAlertRule
    intent: Create an alert rule on a budget
    question: How do I get an email when a budget hits a certain percentage?
  - id: DeleteAlertRule
    intent: Delete an alert rule
    question: How do I stop a budget alert from firing?
  phrasing_ops: 10
  slug: oracle-budget-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The byol API from Oracle — 4 operation(s) for byol.
  name: Oracle Byol API
  phrasing_intents:
  - id: ListByols
    intent: List Bring-You-Own-License (BYOL) licenses
    question: Which VMware licenses have I brought my own for in a compartment?
  - id: CreateByol
    intent: Bring your own VMware license to Oracle Cloud
    question: How do I register a VMware license I already own for Oracle Cloud VMware Solution?
  - id: DeleteByol
    intent: Delete a Bring-You-Own-License (BYOL)
    question: How do I remove a BYOL I no longer use?
  - id: GetByol
    intent: Get a Bring-You-Own-License (BYOL)
    question: What are the details of one of my BYOL licenses?
  - id: UpdateByol
    intent: Update a Bring-You-Own-License (BYOL)
    question: Can I change the term end date of a BYOL I already brought?
  - id: ChangeByolCompartment
    intent: Move a BYOL to another compartment
    question: Can I move a BYOL into a different compartment?
  - id: RetrieveByolRealmAllocations
    intent: Check realm-wide allocation of a BYOL
    question: How much of my BYOL has been allocated across the VMware realm?
  phrasing_ops: 7
  slug: oracle-byol-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The byolAllocation API from Oracle — 3 operation(s) for byolallocation.
  name: Oracle Byol Allocation API
  phrasing_intents:
  - id: ListByolAllocations
    intent: List BYOL allocations in a compartment
    question: Which Oracle Cloud VMware Solution BYOL allocations exist in my compartment?
  - id: CreateByolAllocation
    intent: Allocate licensed units from a BYOL
    question: How do I allocate licensed units from my Bring-Your-Own-License?
  - id: DeleteByolAllocation
    intent: Delete a BYOL allocation
    question: How do I remove a BYOL allocation I no longer need?
  - id: GetByolAllocation
    intent: Get a BYOL allocation
    question: What are the details of a specific BYOL allocation?
  - id: UpdateByolAllocation
    intent: Change a BYOL allocation
    question: Can I change the number of units allocated in a BYOL allocation?
  - id: ChangeByolAllocationCompartment
    intent: Move a BYOL allocation to another compartment
    question: Can I move a BYOL allocation into a different compartment?
  phrasing_ops: 6
  slug: oracle-byolallocation-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The cancelEnrichmentJob API from Oracle — 1 operation(s) for cancelenrichmentjob.
  name: Oracle Cancel Enrichment Job API
  phrasing_intents:
  - id: CancelEnrichmentJob
    intent: Cancel an enrichment job
    question: How do I stop an enrichment job that's still running?
  phrasing_ops: 1
  slug: oracle-cancelenrichmentjob-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The capacityManagement API from Oracle — 9 operation(s) for capacitymanagement.
  name: Oracle Capacity Management API
  phrasing_intents:
  - id: ListOccOverviews
    intent: Get a capacity overview for a time period
    question: How much capacity is available in a namespace over a given time interval?
  - id: ListOccAvailabilityCatalogs
    intent: List availability catalogs
    question: Which availability catalogs are available in a compartment for capacity requests?
  - id: GetOccAvailabilityCatalog
    intent: Get an availability catalog
    question: What does a specific availability catalog contain?
  - id: GetOccAvailabilityCatalogContent
    intent: Export an availability catalog as CSV
    question: Can I download an availability catalog as a CSV file?
  - id: ListOccAvailabilities
    intent: List capacity availabilities in a catalog
    question: Which resources are available in an availability catalog?
  - id: ListOccCapacityRequests
    intent: List capacity requests
    question: What capacity requests have been made in a compartment?
  - id: CreateOccCapacityRequest
    intent: Request capacity for a region and availability domain
    question: How do I request capacity for a new region and availability domain?
  - id: DeleteOccCapacityRequest
    intent: Delete a capacity request
    question: Can I delete a capacity request I no longer need?
  phrasing_ops: 13
  slug: oracle-capacitymanagement-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: Certificates Service Retrieval API
  name: Oracle Certificates API
  phrasing_intents:
  - id: GetCaBundle
    intent: Get a certificate authority bundle
    question: How do I download the CA bundle for a certificate authority?
  - id: GetCertificateAuthorityBundle
    intent: Get a certificate authority bundle by stage or version
    question: How do I get the certificate authority bundle for a specific stage?
  - id: ListCertificateAuthorityBundleVersions
    intent: List all certificate authority bundle versions
    question: Which versions of a certificate authority bundle exist?
  - id: GetCertificateBundle
    intent: Get a certificate bundle
    question: How do I download a certificate bundle for a certificate?
  - id: ListCertificateBundleVersions
    intent: List versions of a certificate bundle
    question: What versions does my certificate bundle have?
  phrasing_ops: 5
  slug: oracle-certificates-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: Certificates Service Management API
  name: Oracle Certificates Management API
  phrasing_intents:
  - id: ListAssociations
    intent: List certificate associations
    question: Which certificates are associated with a given resource?
  - id: GetAssociation
    intent: Get a certificate association
    question: What does a specific certificate association record contain?
  - id: ListCaBundles
    intent: List certificate authority bundles
    question: What CA bundles are available in my compartment?
  - id: CreateCaBundle
    intent: Create a certificate authority bundle
    question: How do I bundle several certificates together for use with a certificate authority?
  - id: DeleteCaBundle
    intent: Delete a certificate authority bundle
    question: How do I remove a CA bundle I no longer need?
  - id: GetCaBundle
    intent: Get a certificate authority bundle
    question: What certificates are included in a CA bundle?
  - id: UpdateCaBundle
    intent: Update a certificate authority bundle
    question: Can I rotate the certificates in an existing CA bundle?
  - id: ChangeCaBundleCompartment
    intent: Move a CA bundle to another compartment
    question: Can I move a certificate authority bundle to a different compartment?
  phrasing_ops: 32
  slug: oracle-certificatesmanagement-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The channels API from Oracle — 6 operation(s) for channels.
  name: Oracle Channels API
  phrasing_intents:
  - id: ListChannels
    intent: List replication channels
    question: Which replication channels exist in my MySQL Database Service?
  - id: CreateChannel
    intent: Create a replication channel
    question: How do I set up replication from a source to a target database?
  - id: DeleteChannel
    intent: Delete a replication channel
    question: How do I remove a replication channel I no longer need?
  - id: GetChannel
    intent: Get a replication channel
    question: What source and target does a specific replication channel use?
  - id: UpdateChannel
    intent: Update a replication channel
    question: Can I change the source or target of an existing replication channel?
  - id: GenerateChannelStatus
    intent: Collect a replication channel's status
    question: Can I kick off a fresh collection of a channel's status?
  - id: ResetChannel
    intent: Reset a replication channel
    question: How do I purge a replication channel's cached data and start over?
  - id: ResumeChannel
    intent: Resume a replication channel
    question: How do I restart a replication channel that stopped due to an error?
  phrasing_ops: 9
  slug: oracle-channels-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: Cloud Account Resource.
  name: Oracle Cloud Account Resource API
  phrasing_intents:
  - id: resource_MSCloudAccountResource_get_GET
    intent: Get a cloud account
    question: How do I look up a cloud account by its ID?
  phrasing_ops: 1
  slug: oracle-cloudaccountresource-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: Cloud Account Resource collection.
  name: Oracle Cloud Accounts Resource API
  phrasing_intents:
  - id: resource_MSCloudAccountsResource_get_GET
    intent: List cloud accounts
    question: Which cloud accounts exist in my identity domain?
  phrasing_ops: 1
  slug: oracle-cloudaccountsresource-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The cloudGuard API from Oracle — 101 operation(s) for cloudguard.
  name: Oracle Cloud Guard API
  slug: oracle-cloudguard-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The cluster API from Oracle — 2 operation(s) for cluster.
  name: Oracle Cluster API
  phrasing_intents:
  - id: ListClusters
    intent: List clusters in an SDDC
    question: Which clusters exist in my software-defined data center?
  - id: CreateCluster
    intent: Create a vSphere cluster in an SDDC
    question: How do I create a vSphere cluster in my software-defined data center?
  - id: DeleteCluster
    intent: Delete a cluster and its resources
    question: What happens to the Compute instances when I delete a cluster?
  - id: GetCluster
    intent: Get a cluster's information
    question: What are the details of a specific cluster?
  - id: UpdateCluster
    intent: Update a cluster's settings
    question: Can I change the display name of an existing cluster?
  phrasing_ops: 5
  slug: oracle-cluster-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The ClusterPlacementGroupsCP API from Oracle — 9 operation(s) for clusterplacementgroupscp.
  name: Oracle Cluster Placement Groups CP API
  phrasing_intents:
  - id: ListClusterPlacementGroups
    intent: List cluster placement groups
    question: Which cluster placement groups exist in my compartment?
  - id: CreateClusterPlacementGroup
    intent: Create a cluster placement group
    question: How do I create a cluster placement group that limits where I can place instances?
  - id: DeleteClusterPlacementGroup
    intent: Delete a cluster placement group
    question: How do I delete a cluster placement group I no longer use?
  - id: GetClusterPlacementGroup
    intent: Get a cluster placement group
    question: What type and state is a particular cluster placement group?
  - id: UpdateClusterPlacementGroup
    intent: Update a cluster placement group
    question: Can I change the description of an existing cluster placement group?
  - id: ActivateClusterPlacementGroup
    intent: Activate a deactivated cluster placement group
    question: How do I reactivate a cluster placement group that was deactivated?
  - id: ChangeClusterPlacementGroupCompartment
    intent: Move a cluster placement group to another compartment
    question: How do I move a cluster placement group to a different compartment?
  - id: DeactivateClusterPlacementGroup
    intent: Deactivate a cluster placement group
    question: How do I stop new resources being created in a cluster placement group?
  phrasing_ops: 13
  slug: oracle-clusterplacementgroupscp-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The commitment API from Oracle — 2 operation(s) for commitment.
  name: Oracle Commitment API
  phrasing_intents:
  - id: ListCommitments
    intent: List commitments for a service
    question: Which commitments have I earned for a subscribed service?
  - id: GetCommitment
    intent: Get a commitment's details
    question: What are the details of one commitment?
  phrasing_ops: 2
  slug: oracle-commitment-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The common API from Oracle — 4 operation(s) for common.
  name: Oracle Common API
  phrasing_intents:
  - id: ListWorkRequests
    intent: List asynchronous work requests
    question: Which long-running work requests are in progress in my compartment?
  - id: CancelWorkRequest
    intent: Cancel a work request
    question: How do I cancel a long-running work request I started by mistake?
  - id: GetWorkRequest
    intent: Get the status of a work request
    question: Has my long-running work request finished yet?
  - id: ListWorkRequestErrors
    intent: List errors from a work request
    question: What errors did my work request hit?
  - id: ListWorkRequestLogs
    intent: List logs from a work request
    question: Can I read the log output of a work request?
  phrasing_ops: 5
  slug: oracle-common-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The compute API from Oracle — 82 operation(s) for compute.
  name: Oracle Compute API
  slug: oracle-compute-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The computeCloudAtCustomer API from Oracle — 6 operation(s) for computecloudatcustomer.
  name: Oracle Compute Cloud At Customer API
  phrasing_intents:
  - id: ListCccInfrastructures
    intent: List Compute Cloud@Customer infrastructures
    question: Which Compute Cloud@Customer infrastructures exist in my compartment?
  - id: CreateCccInfrastructure
    intent: Create a Compute Cloud@Customer infrastructure
    question: How do I set up a Compute Cloud@Customer infrastructure in my subnet?
  - id: DeleteCccInfrastructure
    intent: Delete a Compute Cloud@Customer infrastructure
    question: How do I remove a Compute Cloud@Customer infrastructure?
  - id: GetCccInfrastructure
    intent: Get a Compute Cloud@Customer infrastructure
    question: What subnet and connection state does a Compute Cloud@Customer infrastructure use?
  - id: UpdateCccInfrastructure
    intent: Update a Compute Cloud@Customer infrastructure
    question: Can I change the subnet a Compute Cloud@Customer infrastructure uses?
  - id: ChangeCccInfrastructureCompartment
    intent: Move a CCC infrastructure to another compartment
    question: Can I move a Compute Cloud@Customer infrastructure into a different compartment?
  - id: ListCccUpgradeSchedules
    intent: List Compute Cloud@Customer upgrade schedules
    question: Which upgrade schedules are set up for my Compute Cloud@Customer infrastructures?
  - id: CreateCccUpgradeSchedule
    intent: Create a Compute Cloud@Customer upgrade schedule
    question: How do I schedule preferred upgrade times for a Compute Cloud@Customer infrastructure?
  phrasing_ops: 12
  slug: oracle-computecloudatcustomer-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The computedUsage API from Oracle — 3 operation(s) for computedusage.
  name: Oracle Computed Usage API
  phrasing_intents:
  - id: ListAggregatedComputedUsages
    intent: List aggregated computed usage
    question: How much has a subscription used across all parent products?
  - id: ListComputedUsages
    intent: List computed usage line items with costs
    question: How do I see the individual computed usage line items and their cost for a subscription?
  - id: GetComputedUsage
    intent: Get a computed usage item
    question: How do I look up one computed usage item by its ID?
  phrasing_ops: 3
  slug: oracle-computedusage-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The computeInstanceAgent API from Oracle — 4 operation(s) for computeinstanceagent.
  name: Oracle Compute Instance Agent API
  phrasing_intents:
  - id: ListInstanceAgentCommandExecutions
    intent: List executions of instance agent commands
    question: Which commands did Oracle Cloud Agent run on my instance and did they succeed?
  - id: ListInstanceAgentCommands
    intent: List instance agent commands in a compartment
    question: What commands have been issued to Oracle Cloud Agent in a compartment?
  - id: CreateInstanceAgentCommand
    intent: Schedule a command to run on an instance
    question: How do I run a script on a Linux or Windows instance managed by Oracle Cloud Agent?
  - id: CancelInstanceAgentCommand
    intent: Cancel a scheduled instance agent command
    question: Can I stop a command that is still waiting to run on my instance?
  - id: GetInstanceAgentCommand
    intent: Get an instance agent command
    question: What content and target does a scheduled instance agent command have?
  - id: GetInstanceAgentCommandExecution
    intent: Check the status of a command on an instance
    question: Has the command I scheduled on my instance actually run yet?
  phrasing_ops: 6
  slug: oracle-computeinstanceagent-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The computeManagement API from Oracle — 23 operation(s) for computemanagement.
  name: Oracle Compute Management API
  phrasing_intents:
  - id: ListClusterNetworks
    intent: List cluster networks with instance pools
    question: Which HPC or GPU cluster networks with instance pools exist in my compartment?
  - id: CreateClusterNetwork
    intent: Create a cluster network with instance pools
    question: How do I create a high-performance cluster network for HPC or GPU workloads?
  - id: TerminateClusterNetwork
    intent: Delete a cluster network with instance pools
    question: Does deleting a cluster network also delete its instances and instance pools?
  - id: GetClusterNetwork
    intent: Get a cluster network with instance pools
    question: What instance pools and placement does a cluster network have?
  - id: UpdateClusterNetwork
    intent: Update a cluster network with instance pools
    question: Can I rename a cluster network or change its instance pools?
  - id: ChangeClusterNetworkCompartment
    intent: Move a cluster network to another compartment
    question: Can I move a cluster network into a different compartment?
  - id: ListClusterNetworkInstances
    intent: List instances in a cluster network
    question: Which instances are running in a cluster network?
  - id: ListInstanceConfigurations
    intent: List instance configurations
    question: What instance configurations exist in a compartment?
  phrasing_ops: 33
  slug: oracle-computemanagement-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The config API from Oracle — 9 operation(s) for config.
  name: Oracle Config API
  phrasing_intents:
  - id: CopyConfiguration
    intent: Copy configurations from one APM domain to another
    question: How do I copy an array of configurations from a source APM domain to a target domain?
  - id: ExportConfiguration
    intent: Export configurations from an APM domain
    question: How do I export all the configurations in an APM domain?
  - id: ImportConfiguration
    intent: Import configurations into an APM domain
    question: How do I import configuration items and their dependencies into a domain?
  - id: RetrieveNamespaceMetrics
    intent: Get all metrics for an APM namespace
    question: What metrics are available for a given APM namespace?
  - id: RetrieveNamespaces
    intent: List all APM namespaces
    question: Which namespaces are available in my APM domain?
  - id: Test
    intent: Test a data processing operation
    question: How do I test a data processing operation against sample input?
  - id: ValidateSpanFilterPattern
    intent: Validate a span filter pattern
    question: Is this span filter expression syntactically valid?
  - id: ListConfigs
    intent: List configuration items in an APM domain
    question: What configuration items exist in my APM domain?
  phrasing_ops: 12
  slug: oracle-config-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: API operations for working with the container engine service.
  name: Oracle Container Engine API
  phrasing_intents:
  - id: ListAddonOptions
    intent: List addons supported for a Kubernetes version
    question: Which add-ons can I install on a given Kubernetes version?
  - id: GetClusterOptions
    intent: Get cluster options for a cluster option set
    question: What options are available for a specific cluster option set?
  - id: ListClusters
    intent: List Kubernetes clusters in a compartment
    question: Which Kubernetes clusters exist in my compartment?
  - id: CreateCluster
    intent: Create a new Kubernetes cluster
    question: How do I create a new Kubernetes cluster in a compartment?
  - id: DeleteCluster
    intent: Delete a Kubernetes cluster
    question: How do I delete a Kubernetes cluster?
  - id: GetCluster
    intent: Get details of a Kubernetes cluster
    question: What are the details of a specific Kubernetes cluster?
  - id: UpdateCluster
    intent: Update a Kubernetes cluster's details
    question: How do I rename an existing Kubernetes cluster?
  - id: CompleteCredentialRotation
    intent: Retire old credential versions after a rotation
    question: How do I finish rotating credentials and drop the old ones out of a cluster?
  phrasing_ops: 50
  slug: oracle-containerengine-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The containerInstance API from Oracle — 14 operation(s) for containerinstance.
  name: Oracle Container Instance API
  phrasing_intents:
  - id: ListContainerInstanceShapes
    intent: List shapes available for container instances
    question: Which VM shapes can I use when creating a container instance?
  - id: ListContainerInstances
    intent: List container instances in a compartment
    question: Which container instances are running in my compartment?
  - id: CreateContainerInstance
    intent: Create a container instance
    question: How do I deploy containers on a container instance?
  - id: DeleteContainerInstance
    intent: Delete a container instance
    question: What happens to the containers when I delete a container instance?
  - id: GetContainerInstance
    intent: Get a container instance
    question: What shape and lifecycle state is a container instance in?
  - id: UpdateContainerInstance
    intent: Update a container instance
    question: Can I rename a container instance or change its tags?
  - id: ChangeContainerInstanceCompartment
    intent: Move a container instance to another compartment
    question: Can I move a container instance into a different compartment?
  - id: RestartContainerInstance
    intent: Restart a container instance
    question: Can I restart a container instance without recreating it?
  phrasing_ops: 18
  slug: oracle-containerinstance-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The costAd API from Oracle — 9 operation(s) for costad.
  name: Oracle Cost Ad API
  phrasing_intents:
  - id: ListCostAlertSubscriptions
    intent: List cost alert subscriptions
    question: Which cost alert subscriptions exist in my compartment?
  - id: CreateCostAlertSubscription
    intent: Create a cost alert subscription
    question: How do I get notified when a budget is breached?
  - id: DeleteCostAlertSubscription
    intent: Delete a cost alert subscription
    question: How do I stop getting cost alert notifications by deleting the subscription?
  - id: GetCostAlertSubscription
    intent: Get a cost alert subscription
    question: What channels and type does a cost alert subscription use?
  - id: UpdateCostAlertSubscription
    intent: Update a cost alert subscription
    question: Can I add notification channels to an existing cost alert subscription?
  - id: SummarizeCostAnomalyEventAnalytics
    intent: Summarize cost anomaly events
    question: What is the total cost impact of anomalies in a region over a time period?
  - id: ListCostAnomalyEvents
    intent: List cost anomaly events
    question: Which cost anomalies happened in a region over a time period?
  - id: GetCostAnomalyEvent
    intent: Get a cost anomaly event
    question: What details are recorded for one cost anomaly event?
  phrasing_ops: 16
  slug: oracle-costad-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The dashboard API from Oracle — 3 operation(s) for dashboard.
  name: Oracle Dashboard API
  phrasing_intents:
  - id: ListDashboards
    intent: List dashboards in a group
    question: Which dashboards belong to a particular dashboard group?
  - id: CreateDashboard
    intent: Create a dashboard in a group
    question: How do I create a new dashboard inside a dashboard group?
  - id: DeleteDashboard
    intent: Delete a dashboard
    question: How do I remove a dashboard I no longer use?
  - id: GetDashboard
    intent: Get a dashboard's details
    question: What are the details of one dashboard?
  - id: UpdateDashboard
    intent: Update a dashboard's details
    question: How do I rename or redescribe an existing dashboard?
  - id: ChangeDashboardGroup
    intent: Move a dashboard to another group
    question: How do I move a dashboard into a different dashboard group?
  phrasing_ops: 6
  slug: oracle-dashboard-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The dashboardGroup API from Oracle — 3 operation(s) for dashboardgroup.
  name: Oracle Dashboard Group API
  phrasing_intents:
  - id: ListDashboardGroups
    intent: List dashboard groups in a compartment
    question: Which dashboard groups exist in my compartment?
  - id: CreateDashboardGroup
    intent: Create a dashboard group
    question: How do I create a new dashboard group?
  - id: DeleteDashboardGroup
    intent: Delete a dashboard group
    question: How do I delete a dashboard group?
  - id: GetDashboardGroup
    intent: Get a dashboard group
    question: What are the details of a specific dashboard group?
  - id: UpdateDashboardGroup
    intent: Update a dashboard group
    question: How do I rename an existing dashboard group?
  - id: ChangeDashboardGroupCompartment
    intent: Move a dashboard group to another compartment
    question: How do I move a dashboard group into a different compartment?
  phrasing_ops: 6
  slug: oracle-dashboardgroup-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The dashxApis API from Oracle — 12 operation(s) for dashxapis.
  name: Oracle Dashx APIS API
  phrasing_intents:
  - id: ListManagementDashboards
    intent: List dashboards in a compartment
    question: Which dashboards exist in my compartment?
  - id: CreateManagementDashboard
    intent: Create a dashboard
    question: How do I create a dashboard with tiles and a data source?
  - id: ExportDashboard
    intent: Export dashboards and saved searches
    question: Can I export my dashboards and their saved searches to a file?
  - id: ImportDashboard
    intent: Import dashboards and saved searches
    question: How do I import dashboards I exported earlier?
  - id: DeleteManagementDashboard
    intent: Delete a dashboard
    question: How do I delete a dashboard?
  - id: GetManagementDashboard
    intent: Get a dashboard and its saved searches
    question: What tiles and saved searches are in a dashboard?
  - id: UpdateManagementDashboard
    intent: Update a dashboard
    question: How do I rename a dashboard or change its tiles?
  - id: ChangeManagementDashboardsCompartment
    intent: Move a dashboard to another compartment
    question: How do I move a dashboard to a different compartment?
  phrasing_ops: 18
  slug: oracle-dashxapis-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The database API from Oracle — 308 operation(s) for database.
  name: Oracle Database API
  slug: oracle-database-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: Use the table of contents and search tool to explore the Database Migration API.
  name: Oracle Database Migration API
  phrasing_intents:
  - id: ListAssessmentObjectTypes
    intent: List object types an assessment can include or exclude
    question: Which object types can I include or exclude in a database migration assessment?
  - id: ListAssessments
    intent: List database migration assessments
    question: What database migration assessments have I created?
  - id: CreateAssessment
    intent: Create a database migration assessment
    question: How do I assess a source database before migrating it?
  - id: DeleteAssessment
    intent: Delete a database migration assessment
    question: How do I delete a database migration assessment?
  - id: GetAssessment
    intent: Get a database migration assessment
    question: What are the details of a specific database migration assessment?
  - id: UpdateAssessment
    intent: Update a database migration assessment
    question: Can I change the acceptable downtime on an existing assessment?
  - id: AddAssessmentObjects
    intent: Include or exclude object types in an assessment
    question: How do I add object types to an assessment's include or exclude list?
  - id: ChangeAssessmentCompartment
    intent: Move a database migration assessment to another compartment
    question: Can I move an assessment to a different compartment?
  phrasing_ops: 69
  slug: oracle-databasemigration-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The databaseRecovery API from Oracle — 20 operation(s) for databaserecovery.
  name: Oracle Database Recovery API
  phrasing_intents:
  - id: ListLongTermBackups
    intent: List long-term backups of a protected database
    question: Which long-term backups exist for a protected database?
  - id: CreateLongTermBackup
    intent: Create a long-term backup of a protected database
    question: How do I back up a protected database to long-term storage?
  - id: DeleteLongTermBackup
    intent: Delete a long-term backup
    question: How do I delete a long-term backup?
  - id: GetLongTermBackup
    intent: Get a long-term backup
    question: What is the state of a long-term backup?
  - id: UpdateLongTermBackup
    intent: Update a long-term backup
    question: Can I change the retention period of a long-term backup?
  - id: CancelLongTermBackup
    intent: Cancel a scheduled long-term backup
    question: Can I stop a long-term backup that is still being created?
  - id: ListProtectedDatabases
    intent: List protected databases in a compartment
    question: Which databases are protected by Recovery Service?
  - id: CreateProtectedDatabase
    intent: Protect a database with Recovery Service
    question: How do I protect a database so it can be recovered from long-term backups?
  phrasing_ops: 32
  slug: oracle-databaserecovery-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The databaseTools API from Oracle — 46 operation(s) for databasetools.
  name: Oracle Database Tools API
  phrasing_intents:
  - id: ListDatabaseToolsConnections
    intent: List database tools connections
    question: Which database tools connections exist in my compartment?
  - id: CreateDatabaseToolsConnection
    intent: Create a database tools connection
    question: How do I create a database tools connection to a database?
  - id: DeleteDatabaseToolsConnection
    intent: Delete a database tools connection
    question: How do I delete a database tools connection?
  - id: GetDatabaseToolsConnection
    intent: Get a database tools connection
    question: What type and state is a specific database tools connection?
  - id: UpdateDatabaseToolsConnection
    intent: Update a database tools connection
    question: How do I rename an existing database tools connection?
  - id: AddDatabaseToolsConnectionLock
    intent: Lock a database tools connection
    question: How do I put a lock on a database tools connection?
  - id: ChangeDatabaseToolsConnectionCompartment
    intent: Move a database tools connection to another compartment
    question: How do I move a database tools connection to a different compartment?
  - id: RemoveDatabaseToolsConnectionLock
    intent: Remove the lock from a database tools connection
    question: How do I remove a lock from a database tools connection?
  phrasing_ops: 67
  slug: oracle-databasetools-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The databaseToolsRuntime API from Oracle — 25 operation(s) for databasetoolsruntime.
  name: Oracle Database Tools Runtime API
  phrasing_intents:
  - id: ExecuteSqlDatabaseToolsConnection
    intent: Run SQL on a database tools connection
    question: How do I run SQL statements against a database through a Database Tools connection?
  - id: ValidateDatabaseToolsConnection
    intent: Validate a database tools connection
    question: How do I check that a database tools connection actually works?
  - id: ListCredentials
    intent: List credentials on a database tools connection
    question: Which credentials are defined on a database tools connection?
  - id: CreateCredential
    intent: Create a credential on a database tools connection
    question: How do I create a new database user credential through a tools connection?
  - id: DeleteCredential
    intent: Delete a credential from a database tools connection
    question: How do I remove a credential from a database tools connection?
  - id: GetCredential
    intent: Get a credential on a database tools connection
    question: What type is a credential on a database tools connection?
  - id: UpdateCredential
    intent: Update a credential on a database tools connection
    question: How do I change the type of an existing credential on a tools connection?
  - id: ListCredentialExecuteGrantees
    intent: List who a credential can be executed by
    question: Which users have the EXECUTE privilege on a credential?
  phrasing_ops: 44
  slug: oracle-databasetoolsruntime-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The DataFlow API from Oracle — 26 operation(s) for dataflow.
  name: Oracle Data Flow API
  phrasing_intents:
  - id: ListApplications
    intent: List Data Flow applications
    question: Which Spark applications are running in my compartment?
  - id: CreateApplication
    intent: Create a Spark application
    question: How do I upload a JAR and run a Spark job without managing servers?
  - id: DeleteApplication
    intent: Delete a Spark application
    question: How do I remove a Spark application I no longer need?
  - id: GetApplication
    intent: Get a Spark application
    question: What are the settings of one Spark application?
  - id: UpdateApplication
    intent: Update a Spark application
    question: Can I change the number of executors on an existing application?
  - id: CascadingDeleteApplication
    intent: Delete an application and its runs
    question: Can I delete an application and terminate all its runs at once?
  - id: ChangeApplicationCompartment
    intent: Move an application to another compartment
    question: How do I move a Spark application into a different compartment?
  - id: ListPools
    intent: List Data Flow pools
    question: Which application pools exist in my compartment?
  phrasing_ops: 43
  slug: oracle-dataflow-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The datainfracc API from Oracle — 32 operation(s) for datainfracc.
  name: Oracle Datainfracc API
  phrasing_intents:
  - id: ListInfrastructures
    intent: List Data Infrastructure Cloud@Customer infrastructures
    question: Which Data Infrastructure Cloud@Customer infrastructures exist in my compartment?
  - id: CreateInfrastructure
    intent: Create a Data Infrastructure
    question: How do I set up a new Data Infrastructure for my Oracle Database Cloud service?
  - id: DeleteInfrastructure
    intent: Delete a Data Infrastructure Cloud@Customer infrastructure
    question: How do I delete a Data Infrastructure Cloud@Customer infrastructure?
  - id: GetInfrastructure
    intent: Get a Data Infrastructure Cloud@Customer infrastructure
    question: What are the details of one Data Infrastructure Cloud@Customer infrastructure?
  - id: UpdateInfrastructure
    intent: Update a Data Infrastructure Cloud@Customer infrastructure
    question: How do I change the DNS servers on an existing Data Infrastructure Cloud@Customer infrastructure?
  - id: ActivateInfrastructure
    intent: Activate a Data Infrastructure Cloud@Customer infrastructure
    question: How do I activate a Data Infrastructure Cloud@Customer infrastructure after it is built?
  - id: ChangeInfrastructureCompartment
    intent: Move a Data Infrastructure to another compartment
    question: Can I move a Data Infrastructure into a different compartment?
  - id: DownloadInfrastructureConfigFile
    intent: Download a Data Infrastructure's config file
    question: Where do I get the configuration file for a Data Infrastructure Cloud@Customer?
  phrasing_ops: 42
  slug: oracle-datainfracc-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The dataLabelingManagement API from Oracle — 13 operation(s) for datalabelingmanagement.
  name: Oracle Data Labeling Management API
  phrasing_intents:
  - id: ListAnnotationFormats
    intent: List annotation formats for labeling
    question: Which annotation formats can I use for labeling data?
  - id: ListDatasets
    intent: List datasets in a compartment
    question: What datasets exist in my compartment?
  - id: CreateDataset
    intent: Create a labeled dataset
    question: How do I create a dataset for labeling records?
  - id: DeleteDataset
    intent: Delete a labeled dataset
    question: How do I delete a labeled dataset I no longer need?
  - id: GetDataset
    intent: Get a labeled dataset
    question: How do I look up one labeled dataset by its ID?
  - id: UpdateDataset
    intent: Update a labeled dataset
    question: Can I change the labeling instructions on an existing dataset?
  - id: AddDatasetLabels
    intent: Add labels to a dataset
    question: How do I add more labels to a dataset's label set?
  - id: ChangeDatasetCompartment
    intent: Move a labeled dataset to another compartment
    question: Can I move a labeled dataset into a different compartment?
  phrasing_ops: 16
  slug: oracle-datalabelingmanagement-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The dataMaskingActivity API from Oracle — 2 operation(s) for datamaskingactivity.
  name: Oracle Data Masking Activity API
  phrasing_intents:
  - id: ListDataMaskingActivities
    intent: List data masking activities in a Fusion environment
    question: Which data masking activities have run in my Fusion environment?
  - id: CreateDataMaskingActivity
    intent: Start a data masking activity
    question: How do I start masking data in a Fusion environment?
  - id: GetDataMaskingActivity
    intent: Get a data masking activity
    question: What is the status of one data masking run?
  phrasing_ops: 3
  slug: oracle-datamaskingactivity-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The dataplane API from Oracle — 2 operation(s) for dataplane.
  name: Oracle Dataplane API
  phrasing_intents:
  - id: GenerateScopedAccessToken
    intent: Generate a scoped-access security token
    question: How do I get a security token scoped to a specific database compartment?
  - id: GenerateUserSecurityToken
    intent: Generate a user principal session token
    question: How do I exchange my API key for a short-lived user session token?
  phrasing_ops: 2
  slug: oracle-dataplane-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The dataSafe API from Oracle — 258 operation(s) for datasafe.
  name: Oracle Data Safe API
  slug: oracle-datasafe-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The dataScience API from Oracle — 99 operation(s) for datascience.
  name: Oracle Data Science API
  slug: oracle-datascience-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The datastore API from Oracle — 4 operation(s) for datastore.
  name: Oracle Datastore API
  phrasing_intents:
  - id: ListDatastores
    intent: List datastores in a compartment
    question: Which datastores are in a given SDDC compartment?
  - id: CreateDatastore
    intent: Create a datastore from block volumes
    question: How do I create a datastore from a list of block volumes?
  - id: DeleteDatastore
    intent: Delete a datastore
    question: How do I delete a datastore?
  - id: GetDatastore
    intent: Get a datastore's information
    question: What are the details of one datastore?
  - id: UpdateDatastore
    intent: Rename or retag a datastore
    question: Can I rename an existing datastore?
  - id: AddBlockVolumeToDatastore
    intent: Add a block volume to a datastore
    question: How do I add an existing block volume to a datastore?
  - id: ChangeDatastoreCompartment
    intent: Move a datastore to another compartment
    question: How do I move a datastore into a different compartment?
  phrasing_ops: 7
  slug: oracle-datastore-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The datastoreCluster API from Oracle — 9 operation(s) for datastorecluster.
  name: Oracle Datastore Cluster API
  phrasing_intents:
  - id: ListDatastoreClusters
    intent: List datastore clusters
    question: Which datastore clusters exist in my SDDC?
  - id: CreateDatastoreCluster
    intent: Create a datastore cluster
    question: How do I create a datastore cluster for my SDDC?
  - id: DeleteDatastoreCluster
    intent: Delete a datastore cluster
    question: How do I delete a datastore cluster?
  - id: GetDatastoreCluster
    intent: Get a datastore cluster
    question: What are the details of one datastore cluster?
  - id: UpdateDatastoreCluster
    intent: Rename or retag a datastore cluster
    question: Can I rename a datastore cluster?
  - id: AddDatastoreToDatastoreCluster
    intent: Add datastores to a datastore cluster
    question: Can I add more datastores to an existing datastore cluster?
  - id: AttachDatastoreClusterToCluster
    intent: Attach a datastore cluster to a VMware cluster
    question: How do I attach a datastore cluster to a VMware cluster?
  - id: AttachDatastoreClusterToEsxiHost
    intent: Attach a datastore cluster to an ESXi host
    question: Can I attach a datastore cluster directly to an ESXi host?
  phrasing_ops: 12
  slug: oracle-datastorecluster-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The dbBackups API from Oracle — 7 operation(s) for dbbackups.
  name: Oracle Db Backups API
  phrasing_intents:
  - id: ListBackups
    intent: List backups of a DB System
    question: Which backups exist for my MySQL DB System?
  - id: CreateBackup
    intent: Create a backup of a DB System
    question: How do I back up my MySQL DB System?
  - id: CopyBackup
    intent: Copy a DB System backup to another region
    question: Can I copy a backup from one region to another?
  - id: DeleteBackup
    intent: Delete a DB System backup
    question: How do I delete a backup I no longer need?
  - id: GetBackup
    intent: Get a DB System backup
    question: What are the details of a specific backup?
  - id: UpdateBackup
    intent: Update a backup's metadata
    question: Can I rename or retag an existing backup?
  - id: CancelBackupDeletion
    intent: Cancel a scheduled backup deletion
    question: Can I undo a backup deletion that is scheduled?
  - id: ChangeBackupCompartment
    intent: Move a backup to another compartment
    question: Can I move a backup into a different compartment?
  phrasing_ops: 10
  slug: oracle-dbbackups-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The dbManagement API from Oracle — 231 operation(s) for dbmanagement.
  name: Oracle Db Management API
  slug: oracle-dbmanagement-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The DbMulticloudAwsProvider API from Oracle — 9 operation(s) for dbmulticloudawsprovider.
  name: Oracle Db Multicloud Aws Provider API
  phrasing_intents:
  - id: ListOracleDbAwsIdentityConnectors
    intent: List AWS identity connectors for Oracle DB
    question: Which AWS identity connectors exist for my Oracle Database Cloud service?
  - id: CreateOracleDbAwsIdentityConnector
    intent: Create an AWS identity connector for Oracle DB
    question: How do I connect an Oracle Database Cloud service to an AWS account?
  - id: DeleteOracleDbAwsIdentityConnector
    intent: Delete an AWS identity connector
    question: How do I remove an AWS identity connector I no longer use?
  - id: GetOracleDbAwsIdentityConnector
    intent: Get an AWS identity connector
    question: What are the details of one AWS identity connector?
  - id: UpdateOracleDbAwsIdentityConnector
    intent: Update an AWS identity connector
    question: Can I change the AWS location or service role of an existing identity connector?
  - id: ChangeOracleDbAwsIdentityConnectorCompartment
    intent: Move an AWS identity connector to another compartment
    question: Can I move an AWS identity connector into a different compartment?
  - id: RefreshOracleDbAwsIdentityConnector
    intent: Refresh an AWS identity connector
    question: How do I refresh an AWS identity connector to pick up new credentials?
  - id: ListOracleDbAwsKeys
    intent: List AWS keys for Oracle DB
    question: Which AWS keys are registered for my Oracle Database Cloud service?
  phrasing_ops: 15
  slug: oracle-dbmulticloudawsprovider-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The DbMulticloudGCPProvider API from Oracle — 11 operation(s) for dbmulticloudgcpprovider.
  name: Oracle Db Multicloud GCP Provider API
  phrasing_intents:
  - id: ListOracleDbGcpIdentityConnectors
    intent: List Oracle DB GCP Identity Connectors
    question: Which Oracle DB GCP Identity Connectors exist in my compartment?
  - id: CreateOracleDbGcpIdentityConnector
    intent: Create an Oracle DB GCP Identity Connector
    question: How do I connect my Oracle DB to Google Cloud with an identity connector?
  - id: DeleteOracleDbGcpIdentityConnector
    intent: Delete an Oracle DB GCP Identity Connector
    question: How do I remove an Oracle DB GCP Identity Connector?
  - id: GetOracleDbGcpIdentityConnector
    intent: Get an Oracle DB GCP Identity Connector
    question: What are the details of one Oracle DB GCP Identity Connector?
  - id: UpdateOracleDbGcpIdentityConnector
    intent: Update an Oracle DB GCP Identity Connector
    question: Can I change the GCP location on an existing identity connector?
  - id: ChangeOracleDbGcpIdentityConnectorCompartment
    intent: Move an identity connector to another compartment
    question: Can I move an Oracle DB GCP Identity Connector into a different compartment?
  - id: RefreshOracleDbGcpIdentityConnector
    intent: Refresh an Oracle DB GCP Identity Connector
    question: How do I refresh an Oracle DB GCP Identity Connector's details from GCP?
  - id: ListOracleDbGcpKeys
    intent: List Oracle DB Google Cloud Keys
    question: Which Google Cloud keys are available in my compartment?
  phrasing_ops: 17
  slug: oracle-dbmulticloudgcpprovider-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The dbSystem API from Oracle — 16 operation(s) for dbsystem.
  name: Oracle Db System API
  phrasing_intents:
  - id: ListDbSystems
    intent: List MySQL DB Systems in a compartment
    question: Which MySQL DB Systems are running in my compartment?
  - id: CreateDbSystem
    intent: Create and launch a MySQL DB System
    question: How do I launch a new MySQL DB System in my compartment?
  - id: DeleteDbSystem
    intent: Delete a MySQL DB System
    question: How do I delete a MySQL DB System and all its resources?
  - id: GetDbSystem
    intent: Get a MySQL DB System
    question: How do I see the details of one MySQL DB System?
  - id: UpdateDbSystem
    intent: Update a MySQL DB System
    question: How do I change the admin password of an existing MySQL DB System?
  - id: ControlledUpdateDbSystem
    intent: Update selected MySQL instances
    question: How do I upgrade only the secondary MySQL instances of a DB System?
  - id: GenerateDbSystemStatus
    intent: Collect DB System status
    question: How do I check the current status of a MySQL DB System?
  - id: RestartDbSystem
    intent: Restart a MySQL DB System
    question: How do I restart a MySQL DB System?
  phrasing_ops: 21
  slug: oracle-dbsystem-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The delegateAccessControl API from Oracle — 20 operation(s) for delegateaccesscontrol.
  name: Oracle Delegate Access Control API
  phrasing_intents:
  - id: ListDelegatedResourceAccessRequests
    intent: List delegated access requests
    question: Which delegated access requests have been made for a resource?
  - id: GetDelegatedResourceAccessRequest
    intent: Get a delegated access request
    question: What are the details of one delegated access request?
  - id: ApproveDelegatedResourceAccessRequest
    intent: Approve a delegated access request
    question: How do I approve a delegated access request from a service provider?
  - id: RejectDelegatedResourceAccessRequest
    intent: Reject a delegated access request
    question: How do I turn down a delegated access request?
  - id: RevokeDelegatedResourceAccessRequest
    intent: Revoke an approved delegated access request
    question: How do I cancel a delegated access request that was already approved?
  - id: ServiceProviderInteractionRequest
    intent: Ask the operator for more info on a request
    question: How do I ask the service provider to clarify a delegated access request?
  - id: GetDelegatedResourceAccessRequestAuditLogReport
    intent: Get the audit log for a request
    question: Where can I see the audit trail for a delegated access request?
  - id: ListDelegatedResourceAccessRequestHistories
    intent: List the history of a request
    question: What has happened to a delegated access request over time?
  phrasing_ops: 26
  slug: oracle-delegateaccesscontrol-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The demandSignal API from Oracle — 7 operation(s) for demandsignal.
  name: Oracle Demand Signal API
  phrasing_intents:
  - id: ListOccmDemandSignalCatalogResources
    intent: List demand signal catalog resources
    question: Which demand signal catalog resources exist in my compartment?
  - id: ListOccmDemandSignalDeliveries
    intent: List demand signal deliveries
    question: What demand signals have been delivered in my compartment?
  - id: ListOccmDemandSignalItems
    intent: List resources demanded in a demand signal
    question: What resources are included in a particular demand signal?
  - id: CreateOccmDemandSignalItem
    intent: Request an OCI resource through a demand signal
    question: How do I request a specific OCI resource through a demand signal?
  - id: BulkCreateOccmDemandSignalItem
    intent: Bulk create demand signal items
    question: Can I create many demand signal items in one call?
  - id: DeleteOccmDemandSignalItem
    intent: Delete a demand signal item
    question: How do I remove a resource request from a demand signal?
  - id: GetOccmDemandSignalItem
    intent: Get a demand signal item
    question: What quantity and properties does one demand signal item have?
  - id: UpdateOccmDemandSignalItem
    intent: Update a demand signal item
    question: Can I change the quantity or delivery date of a demand signal item?
  phrasing_ops: 13
  slug: oracle-demandsignal-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The deployment API from Oracle — 5 operation(s) for deployment.
  name: Oracle Deployment API
  phrasing_intents:
  - id: ListDeployments
    intent: List API Gateway deployments
    question: Which deployments exist in my compartment?
  - id: CreateDeployment
    intent: Deploy an API on a gateway
    question: How do I deploy an API specification onto an API Gateway?
  - id: DeleteDeployment
    intent: Delete an API Gateway deployment
    question: How do I delete a provisioned deployment?
  - id: GetDeployment
    intent: Get an API Gateway deployment
    question: What configuration does a particular deployment have?
  - id: UpdateDeployment
    intent: Update an API Gateway deployment
    question: How do I change the API specification of an existing deployment?
  - id: AddDeploymentLock
    intent: Lock an API Gateway deployment
    question: How do I prevent changes to a deployment with a lock?
  - id: ChangeDeploymentCompartment
    intent: Move an API Gateway deployment to another compartment
    question: How do I move a deployment to a different compartment?
  - id: RemoveDeploymentLock
    intent: Remove a lock from an API Gateway deployment
    question: How do I unlock a deployment so I can change it?
  phrasing_ops: 8
  slug: oracle-deployment-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The desktopService API from Oracle — 15 operation(s) for desktopservice.
  name: Oracle Desktop Service API
  phrasing_intents:
  - id: ListDesktopPools
    intent: List desktop pools
    question: Which desktop pools exist in my compartment?
  - id: CreateDesktopPool
    intent: Create a desktop pool
    question: How do I create a desktop pool with a start and stop schedule?
  - id: DeleteDesktopPool
    intent: Delete a desktop pool
    question: What happens to users' desktops when I delete a desktop pool?
  - id: GetDesktopPool
    intent: Get a desktop pool
    question: What are the configuration and state of a desktop pool?
  - id: UpdateDesktopPool
    intent: Update a desktop pool
    question: How do I change the start and stop times of a desktop pool?
  - id: ChangeDesktopPoolCompartment
    intent: Move a desktop pool to another compartment
    question: How do I move a desktop pool into a different compartment?
  - id: StartDesktopPool
    intent: Start a desktop pool
    question: How do I make a desktop pool available to users again?
  - id: StopDesktopPool
    intent: Stop a desktop pool
    question: How do I stop a desktop pool so users lose access?
  phrasing_ops: 21
  slug: oracle-desktopservice-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The diagnosability API from Oracle — 4 operation(s) for diagnosability.
  name: Oracle Diagnosability API
  phrasing_intents:
  - id: SummarizeAlertLogCounts
    intent: Count alert logs for a database
    question: How many alert logs has a managed database generated?
  - id: ListAlertLogs
    intent: List alert logs for a database
    question: What alert logs are showing up on my managed database?
  - id: SummarizeAttentionLogCounts
    intent: Count attention logs for a database
    question: How many attention logs has a managed database generated?
  - id: ListAttentionLogs
    intent: List attention logs for a database
    question: What attention logs are showing up on my managed database?
  phrasing_ops: 4
  slug: oracle-diagnosability-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The discovery API from Oracle — 8 operation(s) for discovery.
  name: Oracle Discovery API
  phrasing_intents:
  - id: ListAssetSources
    intent: List asset sources in a compartment
    question: Which asset sources are configured in my compartment?
  - id: CreateAssetSource
    intent: Create an asset source
    question: How do I set up a new asset source to discover inventory?
  - id: DeleteAssetSource
    intent: Delete an asset source
    question: How do I remove an asset source I no longer discover?
  - id: GetAssetSource
    intent: Get an asset source
    question: What type and schedule does a particular asset source use?
  - id: UpdateAssetSource
    intent: Update an asset source
    question: Can I change the discovery schedule on an existing asset source?
  - id: ChangeAssetSourceCompartment
    intent: Move an asset source to another compartment
    question: Can I move an asset source into a different compartment?
  - id: ListAssetSourceConnections
    intent: List connections to an asset source
    question: Which connections are known for an asset source?
  - id: RefreshAssetSource
    intent: Start metadata sync for an asset source
    question: How do I kick off a metadata sync for an asset source?
  phrasing_ops: 14
  slug: oracle-discovery-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The DistributedAutonomousDbService API from Oracle — 20 operation(s) for distributedautonomousdbservice.
  name: Oracle Distributed Autonomous Db Service API
  phrasing_intents:
  - id: ListDistributedAutonomousDatabases
    intent: List distributed autonomous databases
    question: Which globally distributed autonomous databases exist in my compartment?
  - id: CreateDistributedAutonomousDatabase
    intent: Create a distributed autonomous database
    question: How do I create a globally distributed autonomous database with shards and a catalog?
  - id: DeleteDistributedAutonomousDatabase
    intent: Terminate a distributed autonomous database
    question: How do I delete a distributed autonomous database?
  - id: GetDistributedAutonomousDatabase
    intent: Get a distributed autonomous database
    question: What are the details of one distributed autonomous database?
  - id: PatchDistributedAutonomousDatabase
    intent: Add, remove or update shards in a global autonomous database
    question: Can I add or remove shards from a globally distributed autonomous database in one patch?
  - id: UpdateDistributedAutonomousDatabase
    intent: Rename or retag a distributed autonomous database
    question: Can I rename a distributed autonomous database?
  - id: AddDistributedAutonomousDatabaseGdsControlNode
    intent: Add a Global Service Manager control node
    question: How do I add a new Global Service Manager control node to a distributed autonomous database?
  - id: ChangeDistributedAutonomousDatabaseCompartment
    intent: Move a global autonomous database to another compartment
    question: How do I move a globally distributed autonomous database and its resources into a different compartment?
  phrasing_ops: 24
  slug: oracle-distributedautonomousdbservice-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The DistributedDbPrivateEndpointService API from Oracle — 4 operation(s) for distributeddbprivateendpointservice.
  name: Oracle Distributed Db Private Endpoint Service API
  phrasing_intents:
  - id: ListDistributedDatabasePrivateEndpoints
    intent: List private endpoints for distributed databases
    question: Which private endpoints exist for my distributed databases?
  - id: CreateDistributedDatabasePrivateEndpoint
    intent: Create a private endpoint for a distributed database
    question: How do I create a private endpoint so a distributed database can be accessed privately?
  - id: DeleteDistributedDatabasePrivateEndpoint
    intent: Delete a distributed database private endpoint
    question: How do I delete a distributed database private endpoint?
  - id: GetDistributedDatabasePrivateEndpoint
    intent: Get a distributed database private endpoint
    question: What subnet and security groups does a distributed database private endpoint use?
  - id: UpdateDistributedDatabasePrivateEndpoint
    intent: Update a distributed database private endpoint
    question: Can I change the display name or security groups of a distributed database private endpoint?
  - id: ChangeDistributedDatabasePrivateEndpointCompartment
    intent: Move a private endpoint to another compartment
    question: How do I move a distributed database private endpoint to a different compartment?
  - id: ReinstateProxyInstance
    intent: Reinstate the proxy instance of a private endpoint
    question: Can I bring back the proxy instance of a distributed database private endpoint?
  phrasing_ops: 7
  slug: oracle-distributeddbprivateendpointservice-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The DistributedDbService API from Oracle — 18 operation(s) for distributeddbservice.
  name: Oracle Distributed Db Service API
  phrasing_intents:
  - id: ListDistributedDatabases
    intent: List globally distributed databases
    question: Which globally distributed databases exist in my compartment?
  - id: CreateDistributedDatabase
    intent: Create a globally distributed database
    question: How do I create a globally distributed database with shards and a catalog?
  - id: DeleteDistributedDatabase
    intent: Terminate a globally distributed database
    question: How do I delete a globally distributed database?
  - id: GetDistributedDatabase
    intent: Get a globally distributed database
    question: What are the details of one globally distributed database?
  - id: PatchDistributedDatabase
    intent: Add, remove or update shards in a distributed database
    question: Can I add a shard to an existing globally distributed database?
  - id: UpdateDistributedDatabase
    intent: Rename or retag a globally distributed database
    question: Can I rename a globally distributed database?
  - id: AddDistributedDatabaseGdsControlNode
    intent: Add a Global Service Manager control node
    question: How do I add a new Global Service Manager control node to a distributed database?
  - id: ChangeDistributedDatabaseCompartment
    intent: Move a distributed database to another compartment
    question: Can I move a globally distributed database and its resources to a different compartment?
  phrasing_ops: 22
  slug: oracle-distributeddbservice-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The DistributedDbWorkRequestService API from Oracle — 4 operation(s) for distributeddbworkrequestservice.
  name: Oracle Distributed Db Work Request Service API
  phrasing_intents:
  - id: ListWorkRequests
    intent: List asynchronous work requests
    question: Which long-running work requests are in progress in my compartment?
  - id: GetWorkRequest
    intent: Get a work request's status
    question: Has my long-running work request finished?
  - id: ListWorkRequestErrors
    intent: List errors from a work request
    question: What errors occurred during a long-running work request?
  - id: ListWorkRequestLogs
    intent: List logs from a work request
    question: Can I read the log output of a long-running work request?
  phrasing_ops: 4
  slug: oracle-distributeddbworkrequestservice-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The ${dkim-tag} API from Oracle — 2 operation(s) for ${dkim-tag}.
  name: Oracle ${dkim Tag} API
  phrasing_intents:
  - id: ListDkims
    intent: List DKIM keys for an email domain
    question: Which DKIM keys are set up for my email domain?
  - id: CreateDkim
    intent: Create a DKIM key for an email domain
    question: How do I add a DKIM key so my domain can sign emails?
  - id: DeleteDkim
    intent: Delete a DKIM key
    question: What happens to outgoing mail if I delete the active DKIM key?
  - id: GetDkim
    intent: Get a DKIM key
    question: What selector and status does a specific DKIM key have?
  - id: UpdateDkim
    intent: Update a DKIM key
    question: Can I change the description of an existing DKIM key?
  phrasing_ops: 5
  slug: oracle-dkim-tag-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The dns API from Oracle — 27 operation(s) for dns.
  name: Oracle Dns API
  phrasing_intents:
  - id: CreateZoneFromZoneFile
    intent: Create a zone from a zone file
    question: How do I import a BIND zone file into DNS as a new zone?
  - id: ListResolvers
    intent: List DNS resolvers
    question: Which DNS resolvers exist in my compartment?
  - id: GetResolver
    intent: Get a DNS resolver
    question: What are the rules and attached views of a DNS resolver?
  - id: UpdateResolver
    intent: Update a DNS resolver
    question: How do I change the rules on an existing DNS resolver?
  - id: ChangeResolverCompartment
    intent: Move a DNS resolver to another compartment
    question: How do I move a DNS resolver into a different compartment?
  - id: ListResolverEndpoints
    intent: List endpoints of a DNS resolver
    question: Which endpoints does a DNS resolver listen on?
  - id: CreateResolverEndpoint
    intent: Add an endpoint to a DNS resolver
    question: How do I add a new listening endpoint to a DNS resolver?
  - id: DeleteResolverEndpoint
    intent: Delete a DNS resolver endpoint
    question: How do I remove an endpoint from a DNS resolver?
  phrasing_ops: 54
  slug: oracle-dns-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The domain API from Oracle — 2 operation(s) for domain.
  name: Oracle Domain API
  phrasing_intents:
  - id: ListDomains
    intent: List domains
    question: Which domains exist in my compartment?
  - id: CreateDomain
    intent: Register a domain
    question: How do I claim a domain name for my tenancy?
  - id: DeleteDomain
    intent: Release a domain
    question: How do I release a domain so another tenancy can claim it?
  - id: GetDomain
    intent: Get a domain's details
    question: What is the status of a domain?
  - id: UpdateDomain
    intent: Update a domain
    question: How do I change the tags on a domain?
  phrasing_ops: 5
  slug: oracle-domain-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The domainGovernance API from Oracle — 2 operation(s) for domaingovernance.
  name: Oracle Domain Governance API
  phrasing_intents:
  - id: ListDomainGovernances
    intent: List domain governance entities
    question: Which domains have governance enabled in my tenancy?
  - id: CreateDomainGovernance
    intent: Add governance to a claimed domain
    question: How do I turn on governance for a domain I already claimed?
  - id: DeleteDomainGovernance
    intent: Remove governance from a domain
    question: How do I remove governance from a domain I no longer manage?
  - id: GetDomainGovernance
    intent: Get a domain governance entity
    question: What ONS subscription and topic does a domain governance use?
  - id: UpdateDomainGovernance
    intent: Update a domain governance entity
    question: Can I change the email used to notify the governance subscriber?
  phrasing_ops: 5
  slug: oracle-domaingovernance-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The dynamicSet API from Oracle — 9 operation(s) for dynamicset.
  name: Oracle Dynamic Set API
  phrasing_intents:
  - id: ListDynamicSets
    intent: List dynamic sets
    question: Which dynamic sets exist in a compartment?
  - id: CreateDynamicSet
    intent: Create a dynamic set
    question: How do I group instances by a rule into a dynamic set?
  - id: PreviewManagedInstances
    intent: Preview which instances a dynamic set matches
    question: Which instances would a dynamic set include if I applied it?
  - id: DeleteDynamicSet
    intent: Delete a dynamic set
    question: How do I delete a dynamic set?
  - id: GetDynamicSet
    intent: Get a dynamic set
    question: What matching rule and status does a dynamic set have?
  - id: UpdateDynamicSet
    intent: Update a dynamic set
    question: Can I change the matching rule of an existing dynamic set?
  - id: ChangeDynamicSetCompartment
    intent: Move a dynamic set to another compartment
    question: Can I move a dynamic set into a different compartment?
  - id: InstallPackagesOnDynamicSet
    intent: Install packages on a dynamic set
    question: How do I install specific software packages on all instances in a dynamic set?
  phrasing_ops: 12
  slug: oracle-dynamicset-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The Ekm API from Oracle — 2 operation(s) for ekm.
  name: Oracle Ekm API
  phrasing_intents:
  - id: ListEkmsPrivateEndpoints
    intent: List external key manager private endpoints
    question: Which external key manager private endpoints exist in my compartment?
  - id: CreateEkmsPrivateEndpoint
    intent: Create an external key manager private endpoint
    question: How do I connect to an external key manager from a private subnet?
  - id: DeleteEkmsPrivateEndpoint
    intent: Delete an external key manager private endpoint
    question: How do I remove an external key manager private endpoint?
  - id: GetEkmsPrivateEndpoint
    intent: Get an external key manager private endpoint
    question: What IP and subnet does a specific EKMS private endpoint use?
  - id: UpdateEkmsPrivateEndpoint
    intent: Update an external key manager private endpoint
    question: Can I rename an existing EKMS private endpoint?
  phrasing_ops: 5
  slug: oracle-ekm-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The ${email-configuration-tag} API from Oracle — 1 operation(s) for ${email-configuration-tag}.
  name: Oracle ${email Configuration Tag} API
  phrasing_intents:
  - id: GetEmailConfiguration
    intent: Get the email delivery configuration
    question: What email configuration is set up in my compartment?
  phrasing_ops: 1
  slug: oracle-email-configuration-tag-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The ${email-domain-tag} API from Oracle — 5 operation(s) for ${email-domain-tag}.
  name: Oracle ${email Domain Tag} API
  phrasing_intents:
  - id: ListEmailDomains
    intent: List email domains
    question: Which email domains are set up for sending mail in my compartment?
  - id: CreateEmailDomain
    intent: Create an email domain
    question: How do I add a new domain so I can send mail through Email Delivery?
  - id: DeleteEmailDomain
    intent: Delete an email domain
    question: How do I remove a domain I no longer send mail from?
  - id: GetEmailDomain
    intent: Get an email domain
    question: What are the details of one email domain?
  - id: UpdateEmailDomain
    intent: Update an email domain
    question: How do I change the description of an existing email domain?
  - id: AddEmailDomainLock
    intent: Lock an email domain
    question: How do I prevent anyone from deleting an email domain?
  - id: ChangeEmailDomainCompartment
    intent: Move an email domain to another compartment
    question: How do I move an email domain into a different compartment?
  - id: RemoveEmailDomainLock
    intent: Remove a lock from an email domain
    question: How do I unlock a domain so I can delete it?
  phrasing_ops: 8
  slug: oracle-email-domain-tag-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The ${email-ippool-tag} API from Oracle — 8 operation(s) for ${email-ippool-tag}.
  name: Oracle ${email Ippool Tag} API
  phrasing_intents:
  - id: ListEmailIpPools
    intent: List email IP pools
    question: Which email IP pools are available in my compartment?
  - id: CreateEmailIpPool
    intent: Create an email IP pool
    question: How do I create a pool of IP addresses for sending email?
  - id: DeleteEmailIpPool
    intent: Delete an email IP pool
    question: How do I delete an email IP pool I no longer use?
  - id: GetEmailIpPool
    intent: Get an email IP pool
    question: What are the details of one email IP pool?
  - id: UpdateEmailIpPool
    intent: Update an email IP pool
    question: Can I change the description or drain period of an email IP pool?
  - id: AddEmailOutboundIp
    intent: Add outbound IPs to an email pool
    question: Can I add more public IPs to an existing email IP pool?
  - id: AddEmailIpPoolLock
    intent: Lock an email IP pool
    question: How do I prevent accidental deletion of an email IP pool?
  - id: ChangeEmailIpPoolCompartment
    intent: Move an email IP pool to another compartment
    question: Can I move an email IP pool into a different compartment?
  phrasing_ops: 11
  slug: oracle-email-ippool-tag-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The ${email-return-path-tag} API from Oracle — 4 operation(s) for ${email-return-path-tag}.
  name: Oracle ${email Return Path Tag} API
  phrasing_intents:
  - id: ListEmailReturnPaths
    intent: List email return paths
    question: Which subdomains are set up as return paths for my email domain?
  - id: CreateEmailReturnPath
    intent: Create an email return path
    question: How do I add a new subdomain return path to my email domain?
  - id: DeleteEmailReturnPath
    intent: Delete an email return path
    question: How do I remove a subdomain return path from my email domain?
  - id: GetEmailReturnPath
    intent: Get an email return path
    question: What are the details of a specific email return path?
  - id: UpdateEmailReturnPath
    intent: Update an email return path
    question: Can I change the description of an existing email return path?
  - id: AddReturnPathLock
    intent: Lock an email return path
    question: Can I prevent changes to a return path by adding a lock?
  - id: RemoveReturnPathLock
    intent: Remove a lock from an email return path
    question: How do I unlock a return path so I can change it?
  phrasing_ops: 7
  slug: oracle-email-return-path-tag-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The esxiHost API from Oracle — 8 operation(s) for esxihost.
  name: Oracle Esxi Host API
  phrasing_intents:
  - id: ListEsxiHosts
    intent: List ESXi hosts in an SDDC
    question: Which ESXi hosts are in my VMware Cloud on Oracle SDDC?
  - id: CreateEsxiHost
    intent: Add an ESXi host to an SDDC
    question: How do I add another ESXi host to my SDDC?
  - id: DeleteEsxiHost
    intent: Delete an ESXi host from an SDDC
    question: How do I remove an ESXi host from my SDDC?
  - id: GetEsxiHost
    intent: Get an ESXi host's information
    question: What is the shape and state of a particular ESXi host?
  - id: UpdateEsxiHost
    intent: Rename or retag an ESXi host
    question: Can I rename an existing ESXi host?
  - id: AcknowledgeEsxiHostLicenseReplacement
    intent: Acknowledge a license replacement on an ESXi host
    question: How do I acknowledge that the licenses on an ESXi host were replaced?
  - id: IncreaseHostOcpuCount
    intent: Scale up an ESXi host's OCPU count
    question: Can I increase the number of OCPUs on an existing ESXi host?
  - id: SwapBilling
    intent: Swap billing between two active ESXi hosts
    question: Can I swap the billing of two active ESXi hosts?
  phrasing_ops: 11
  slug: oracle-esxihost-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The event API from Oracle — 5 operation(s) for event.
  name: Oracle Event API
  phrasing_intents:
  - id: ListEvents
    intent: List OS Management Hub events
    question: Which OS Management Hub events happened in a compartment?
  - id: DeleteEvent
    intent: Delete an OS Management Hub event
    question: Can I delete an OS Management Hub event?
  - id: GetEvent
    intent: Get an OS Management Hub event
    question: What details are recorded for a specific OS Management Hub event?
  - id: UpdateEvent
    intent: Update tags on an OS Management Hub event
    question: Can I change the free-form tags on an OS Management Hub event?
  - id: ChangeEventCompartment
    intent: Move an OS Management Hub event to another compartment
    question: Can I move an OS Management Hub event into a different compartment?
  - id: ImportEventContent
    intent: Upload event content to an OS Management Hub event
    question: Can I upload a ZIP archive of event content from an instance?
  - id: DeleteEventContent
    intent: Delete an OS Management Hub event's content archive
    question: Can I remove the content ZIP archive from an OS Management Hub event?
  - id: GetEventContent
    intent: Download additional event information as a ZIP
    question: Can I get the extra details attached to an OS Management Hub event?
  phrasing_ops: 8
  slug: oracle-event-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The events API from Oracle — 3 operation(s) for events.
  name: Oracle Events API
  phrasing_intents:
  - id: ListRules
    intent: List event rules in a compartment
    question: Which event rules are set up in my compartment?
  - id: CreateRule
    intent: Create an event rule
    question: How do I create a rule that runs actions when an event happens?
  - id: DeleteRule
    intent: Delete an event rule
    question: How do I delete an event rule I no longer need?
  - id: GetRule
    intent: Get an event rule
    question: What condition and actions does a particular rule have?
  - id: UpdateRule
    intent: Update an event rule
    question: How do I change the condition or actions of an existing rule?
  - id: ChangeRuleCompartment
    intent: Move an event rule to another compartment
    question: How do I move a rule into a different compartment?
  phrasing_ops: 6
  slug: oracle-events-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The fleetAppsManagement API from Oracle — 21 operation(s) for fleetappsmanagement.
  name: Oracle Fleet Apps Management API
  phrasing_intents:
  - id: ListAnnouncements
    intent: List Fleet Application Management announcements
    question: What announcements has Fleet Application Management posted in my tenancy?
  - id: ListFleets
    intent: List fleets in a compartment
    question: Which fleets exist in my tenancy?
  - id: CreateFleet
    intent: Create a fleet
    question: How do I create a new fleet to manage my targets?
  - id: CheckResourceTagging
    intent: Check whether tags can be added to resources
    question: Can Fleet Application Management tags be added to a set of resources?
  - id: DeleteFleet
    intent: Delete a fleet
    question: How do I delete a fleet I no longer manage?
  - id: GetFleet
    intent: Get a fleet's details
    question: What are the details of a specific fleet?
  - id: UpdateFleet
    intent: Update a fleet
    question: How do I change the notification preferences on an existing fleet?
  - id: ChangeFleetCompartment
    intent: Move a fleet to another compartment
    question: How do I move a fleet into a different compartment?
  phrasing_ops: 33
  slug: oracle-fleetappsmanagement-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The fleetAppsManagementAdmin API from Oracle — 15 operation(s) for fleetappsmanagementadmin.
  name: Oracle Fleet Apps Management Admin API
  phrasing_intents:
  - id: ListCompliancePolicies
    intent: List compliance policies
    question: Which compliance policies exist in my compartment?
  - id: GetCompliancePolicy
    intent: Get a compliance policy
    question: What does a specific compliance policy check?
  - id: ListCompliancePolicyRules
    intent: List compliance policy rules
    question: Which rules belong to a compliance policy?
  - id: CreateCompliancePolicyRule
    intent: Add a rule to a compliance policy
    question: How do I add a rule that checks a specific product version?
  - id: DeleteCompliancePolicyRule
    intent: Delete a compliance policy rule
    question: How do I remove a rule from a compliance policy?
  - id: GetCompliancePolicyRule
    intent: Get a compliance policy rule
    question: What does a compliance policy rule check for?
  - id: UpdateCompliancePolicyRule
    intent: Update a compliance policy rule
    question: Can I change the product version a compliance policy rule checks?
  - id: ListOnboardingPolicies
    intent: List onboarding policies
    question: What onboarding policies exist for Fleet Application Management?
  phrasing_ops: 27
  slug: oracle-fleetappsmanagementadmin-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The fleetAppsManagementCatalog API from Oracle — 6 operation(s) for fleetappsmanagementcatalog.
  name: Oracle Fleet Apps Management Catalog API
  phrasing_intents:
  - id: ListCatalogItems
    intent: List catalog items in a compartment
    question: What catalog items are available in a compartment?
  - id: CreateCatalogItem
    intent: Create a catalog item
    question: How do I add a new catalog item to a compartment?
  - id: DeleteCatalogItem
    intent: Delete a catalog item
    question: How do I remove a catalog item from a compartment?
  - id: GetCatalogItem
    intent: Get a catalog item
    question: What source type and version does a catalog item use?
  - id: UpdateCatalogItem
    intent: Update a catalog item
    question: How do I rename a catalog item or change its description?
  - id: ChangeCatalogItemCompartment
    intent: Move a catalog item to another compartment
    question: How do I move a catalog item into a different compartment?
  - id: CloneCatalogItem
    intent: Clone a catalog item into another compartment
    question: How do I copy a catalog item into a different compartment?
  - id: ConfigureCatalogItem
    intent: Configure a catalog item from an object storage bucket
    question: How do I configure a catalog item from variables stored in Object Storage?
  phrasing_ops: 9
  slug: oracle-fleetappsmanagementcatalog-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The fleetAppsManagementMaintenanceWindow API from Oracle — 2 operation(s) for fleetappsmanagementmaintenancewindow.
  name: Oracle Fleet Apps Management Maintenance Window API
  phrasing_intents:
  - id: ListMaintenanceWindows
    intent: List maintenance windows
    question: Which maintenance windows are set up in a compartment?
  - id: CreateMaintenanceWindow
    intent: Create a maintenance window
    question: How do I schedule a maintenance window for patching?
  - id: DeleteMaintenanceWindow
    intent: Delete a maintenance window
    question: How do I remove a maintenance window?
  - id: GetMaintenanceWindow
    intent: Get a maintenance window
    question: What are the start time and duration of a maintenance window?
  - id: UpdateMaintenanceWindow
    intent: Update a maintenance window
    question: Can I change the start time of an existing maintenance window?
  phrasing_ops: 5
  slug: oracle-fleetappsmanagementmaintenancewindow-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The fleetAppsManagementOperations API from Oracle — 27 operation(s) for fleetappsmanagementoperations.
  name: Oracle Fleet Apps Management Operations API
  phrasing_intents:
  - id: SummarizeComplianceRecordCounts
    intent: Summarize compliance records by state
    question: How many of my targets are non-compliant right now?
  - id: ListComplianceRecords
    intent: List compliance records for a fleet
    question: Which targets in my fleet are failing compliance?
  - id: ExportComplianceReport
    intent: Generate a compliance report
    question: Can I export a compliance report for a fleet?
  - id: ListInstalledPatches
    intent: List installed patches on a target
    question: Which patches are installed on a particular target?
  - id: ListInventoryRecords
    intent: List inventory records for a fleet
    question: What inventory records exist for a fleet?
  - id: SummarizeManagedEntityCounts
    intent: Summarize managed entities in a compartment
    question: How many managed entities are in my compartment?
  - id: ListPatches
    intent: List patches in a compartment
    question: Which patches are available in a compartment?
  - id: CreatePatch
    intent: Create a new patch
    question: How do I create a new patch for a product?
  phrasing_ops: 35
  slug: oracle-fleetappsmanagementoperations-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The fleetAppsManagementProvision API from Oracle — 3 operation(s) for fleetappsmanagementprovision.
  name: Oracle Fleet Apps Management Provision API
  phrasing_intents:
  - id: ListProvisions
    intent: List application provisioning requests
    question: Which application provisioning requests exist in my fleet?
  - id: CreateProvision
    intent: Provision an application in a fleet
    question: How do I provision an application into a fleet?
  - id: DeleteProvision
    intent: Delete a provisioning request
    question: How do I delete a provision I no longer need?
  - id: GetProvision
    intent: Get a provisioning request
    question: What state is a particular provision in?
  - id: UpdateProvision
    intent: Update a provisioning request
    question: Can I change the description of an existing provision?
  - id: ChangeProvisionCompartment
    intent: Move a provision to another compartment
    question: Can I move a provision into a different compartment?
  phrasing_ops: 6
  slug: oracle-fleetappsmanagementprovision-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The fleetAppsManagementRunbooks API from Oracle — 21 operation(s) for fleetappsmanagementrunbooks.
  name: Oracle Fleet Apps Management Runbooks API
  phrasing_intents:
  - id: ListRunbookVersions
    intent: List versions of a runbook
    question: Which versions exist for a Fleet Application Management runbook?
  - id: CreateRunbookVersion
    intent: Create a new version of a runbook
    question: How do I add a new workflow version to an existing runbook?
  - id: ImportRunbookVersion
    intent: Import a runbook version from content
    question: Can I import a runbook version from a file or repository?
  - id: DeleteRunbookVersion
    intent: Delete a runbook version
    question: Can I remove an old version of a runbook?
  - id: GetRunbookVersion
    intent: Get a runbook version
    question: What tasks and groups does a specific runbook version contain?
  - id: UpdateRunbookVersion
    intent: Update a runbook version
    question: Can I change the tasks or groups in an existing runbook version?
  - id: ExportRunbookVersion
    intent: Export a runbook version
    question: Can I export a specific version of a runbook?
  - id: ListRunbooks
    intent: List runbooks in a compartment
    question: Which runbooks exist in my compartment?
  phrasing_ops: 30
  slug: oracle-fleetappsmanagementrunbooks-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The fleetAppsManagementWorkRequest API from Oracle — 4 operation(s) for fleetappsmanagementworkrequest.
  name: Oracle Fleet Apps Management Work Request API
  phrasing_intents:
  - id: ListWorkRequests
    intent: List fleet work requests
    question: Which fleet work requests are in progress in my compartment?
  - id: GetWorkRequest
    intent: Get a fleet work request
    question: What is the status of a specific fleet work request?
  - id: ListWorkRequestErrors
    intent: List errors for a fleet work request
    question: Where can I see the errors that stopped a fleet work request?
  - id: ListWorkRequestLogs
    intent: List logs for a fleet work request
    question: Can I read the log output of a fleet work request?
  phrasing_ops: 4
  slug: oracle-fleetappsmanagementworkrequest-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: Use the table of contents and search tool to explore the Exadata Fleet Update API.
  name: Oracle Fleet Software Update API
  phrasing_intents:
  - id: ListFsuActions
    intent: List Exadata Fleet Update Actions
    question: Which fleet software update actions exist in my compartment?
  - id: CreateFsuAction
    intent: Create an Exadata Fleet Update Action
    question: How do I create a fleet software update action for a collection?
  - id: DeleteFsuAction
    intent: Delete an Exadata Fleet Update Action
    question: How do I delete a fleet update action I no longer need?
  - id: GetFsuAction
    intent: Get an Exadata Fleet Update Action
    question: What is the status of a fleet update action?
  - id: UpdateFsuAction
    intent: Update an Exadata Fleet Update Action
    question: Can I rename an existing fleet update action?
  - id: CancelFsuAction
    intent: Cancel a scheduled fleet update action
    question: Can I cancel a fleet update action that hasn't started yet?
  - id: ChangeFsuActionCompartment
    intent: Move a fleet update action to another compartment
    question: How do I move a fleet update action into a different compartment?
  - id: ResumeFsuAction
    intent: Resume a paused fleet update action
    question: Can I resume a fleet update action that is waiting on batches?
  phrasing_ops: 46
  slug: oracle-fleetsoftwareupdate-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The functionsInvoke API from Oracle — 1 operation(s) for functionsinvoke.
  name: Oracle Functions Invoke API
  phrasing_intents:
  - id: InvokeFunction
    intent: Invoke a function
    question: How do I run a function and get its result back?
  phrasing_ops: 1
  slug: oracle-functionsinvoke-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The functionsManagement API from Oracle — 10 operation(s) for functionsmanagement.
  name: Oracle Functions Management API
  phrasing_intents:
  - id: ListApplications
    intent: List OCI Functions applications
    question: Which OCI Functions applications exist in my compartment?
  - id: CreateApplication
    intent: Create an OCI Functions application
    question: How do I create a new application to hold my functions?
  - id: DeleteApplication
    intent: Delete an OCI Functions application
    question: How do I delete an application I no longer need?
  - id: GetApplication
    intent: Get an OCI Functions application
    question: What shape and subnets does a given application use?
  - id: UpdateApplication
    intent: Update a Functions application
    question: How do I change the image policy of an existing Functions app?
  - id: ChangeApplicationCompartment
    intent: Move an application to another compartment
    question: How do I move an application into a different compartment?
  - id: ListFunctions
    intent: List functions in an application
    question: Which functions are deployed in a given application?
  - id: CreateFunction
    intent: Create a function in an application
    question: How do I deploy a new function into an existing application?
  phrasing_ops: 16
  slug: oracle-functionsmanagement-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The fusionEnvironment API from Oracle — 13 operation(s) for fusionenvironment.
  name: Oracle Fusion Environment API
  phrasing_intents:
  - id: ListFusionEnvironments
    intent: List Fusion Applications environments
    question: Which Fusion Applications environments exist in my compartment?
  - id: CreateFusionEnvironment
    intent: Create a Fusion Applications environment
    question: How do I provision a new Fusion Applications environment?
  - id: DeleteFusionEnvironment
    intent: Delete a Fusion Applications environment
    question: How do I delete a Fusion Applications environment?
  - id: GetFusionEnvironment
    intent: Get a Fusion Applications environment
    question: What are the details of one Fusion Applications environment?
  - id: UpdateFusionEnvironment
    intent: Update a Fusion Applications environment
    question: How do I change the admin user or language packs on an existing environment?
  - id: ChangeFusionEnvironmentCompartment
    intent: Move a FusionEnvironment to a compartment
    question: How do I move a FusionEnvironment into another compartment?
  - id: GenerateExtractDetails
    intent: Get data extract details for an environment
    question: Where do I retrieve the data extract for a Fusion Applications environment?
  - id: InitiateExtract
    intent: Start generating a data extract for an environment
    question: How do I kick off a data extract for a Fusion Applications environment?
  phrasing_ops: 17
  slug: oracle-fusionenvironment-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The fusionEnvironmentFamily API from Oracle — 5 operation(s) for fusionenvironmentfamily.
  name: Oracle Fusion Environment Family API
  phrasing_intents:
  - id: ListFusionEnvironmentFamilies
    intent: List Fusion Environment Families in a compartment
    question: Which Fusion Environment Families exist in my compartment?
  - id: CreateFusionEnvironmentFamily
    intent: Create a Fusion Environment Family
    question: How do I create a new Fusion Environment Family?
  - id: DeleteFusionEnvironmentFamily
    intent: Delete a Fusion Environment Family
    question: How do I delete a Fusion Environment Family I no longer need?
  - id: GetFusionEnvironmentFamily
    intent: Get a Fusion Environment Family
    question: What are the details of one Fusion Environment Family?
  - id: UpdateFusionEnvironmentFamily
    intent: Update a Fusion Environment Family
    question: Can I change the display name or go-live time of an environment family?
  - id: ChangeFusionEnvironmentFamilyCompartment
    intent: Move an environment family to another compartment
    question: Can I move a Fusion Environment Family into a different compartment?
  - id: GetFusionEnvironmentFamilyLimitsAndUsage
    intent: Check environment family limits and usage
    question: How many environments of each type does my environment family use?
  - id: GetFusionEnvironmentFamilySubscriptionDetail
    intent: Get subscription details of an environment family
    question: Which application subscriptions back my Fusion Environment Family?
  phrasing_ops: 8
  slug: oracle-fusionenvironmentfamily-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The gateway API from Oracle — 5 operation(s) for gateway.
  name: Oracle Gateway API
  phrasing_intents:
  - id: ListGateways
    intent: List API Gateways in a compartment
    question: Which API Gateways exist in my compartment?
  - id: CreateGateway
    intent: Create an API Gateway
    question: How do I create a public or private API Gateway?
  - id: DeleteGateway
    intent: Delete an API Gateway
    question: How do I delete a provisioned API Gateway?
  - id: GetGateway
    intent: Get an API Gateway
    question: What are the details of one API Gateway?
  - id: UpdateGateway
    intent: Update an API Gateway
    question: How do I change the certificate or network security groups on a gateway?
  - id: AddGatewayLock
    intent: Lock an API Gateway
    question: How do I put a lock on an API Gateway?
  - id: ChangeGatewayCompartment
    intent: Move an API Gateway to another compartment
    question: How do I move an API Gateway to a different compartment?
  - id: RemoveGatewayLock
    intent: Remove a lock from an API Gateway
    question: How do I remove a lock from an API Gateway?
  phrasing_ops: 8
  slug: oracle-gateway-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The generateEnrichmentJob API from Oracle — 1 operation(s) for generateenrichmentjob.
  name: Oracle Generate Enrichment Job API
  phrasing_intents:
  - id: GenerateEnrichmentJob
    intent: Start an asynchronous semantic store enrichment job
    question: How do I kick off a full or partial build of a semantic store?
  phrasing_ops: 1
  slug: oracle-generateenrichmentjob-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The generateSqlFromNlJob API from Oracle — 1 operation(s) for generatesqlfromnljob.
  name: Oracle Generate Sql From Nl Job API
  phrasing_intents:
  - id: GenerateSqlFromNl
    intent: Generate SQL from a natural language question
    question: How do I turn a plain-language question into a SQL query for a semantic store?
  phrasing_ops: 1
  slug: oracle-generatesqlfromnljob-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The GenerativeAi API from Oracle — 50 operation(s) for generativeai.
  name: Oracle Generative AI API
  phrasing_intents:
  - id: ListApiKeys
    intent: List API keys
    question: Which API keys exist in my compartment?
  - id: CreateApiKey
    intent: Create an API key
    question: How do I generate a new API key for my service?
  - id: DeleteApiKey
    intent: Delete an API key
    question: How do I revoke an API key I no longer use?
  - id: GetApiKey
    intent: Get an API key
    question: What are the details of a specific API key?
  - id: UpdateApiKey
    intent: Update an API key
    question: Can I rename an existing API key?
  - id: ChangeApiKeyCompartment
    intent: Move an API key to another compartment
    question: Can I move an API key into a different compartment?
  - id: RenewApiKey
    intent: Rotate an API key's primary or secondary key
    question: How do I rotate the primary or secondary key of an API key?
  - id: SetApiKeyState
    intent: Activate or deactivate an API key
    question: Can I temporarily disable an API key?
  phrasing_ops: 90
  slug: oracle-generativeai-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The generativeAiAgent API from Oracle — 23 operation(s) for generativeaiagent.
  name: Oracle Generative AI Agent API
  phrasing_intents:
  - id: ListAgentEndpoints
    intent: List endpoints for agents
    question: Which endpoints are available for my agents?
  - id: CreateAgentEndpoint
    intent: Create an endpoint for an agent
    question: How do I create an endpoint so my agent can be called?
  - id: DeleteAgentEndpoint
    intent: Delete an agent endpoint
    question: How do I remove an endpoint I no longer use?
  - id: GetAgentEndpoint
    intent: Get an agent endpoint
    question: What are the details of one endpoint?
  - id: UpdateAgentEndpoint
    intent: Update an agent endpoint
    question: How do I rename an existing endpoint?
  - id: ChangeAgentEndpointCompartment
    intent: Move an endpoint to another compartment
    question: How do I move an endpoint into a different compartment?
  - id: ListAgents
    intent: List agents
    question: Which agents have I created?
  - id: CreateAgent
    intent: Create an agent
    question: How do I create an agent that answers questions from my knowledge base?
  phrasing_ops: 44
  slug: oracle-generativeaiagent-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The generativeAiAgentRuntime API from Oracle — 4 operation(s) for generativeaiagentruntime.
  name: Oracle Generative AI Agent Runtime API
  phrasing_intents:
  - id: Chat
    intent: Chat with an agent endpoint
    question: How do I send a user message to an agent endpoint and get a response?
  - id: CreateSession
    intent: Start a conversation session with an agent
    question: How do I begin a new conversation with an agent endpoint?
  - id: DeleteSession
    intent: Delete a session and its data
    question: How do I clear out a conversation session I no longer need?
  - id: GetSession
    intent: Get a session's details
    question: What is the current state of a session I started with an agent?
  - id: UpdateSession
    intent: Rename or retag a session
    question: Can I rename a session I already started?
  - id: RetrieveMetadata
    intent: Get metadata of a knowledge base
    question: What fields and types does a knowledge base support?
  phrasing_ops: 6
  slug: oracle-generativeaiagentruntime-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The GenerativeAiInference API from Oracle — 7 operation(s) for generativeaiinference.
  name: Oracle Generative AI Inference API
  phrasing_intents:
  - id: ApplyGuardrails
    intent: Moderate text or multimodal input with guardrails
    question: How do I moderate a customer's text input for PII and prompt injection?
  - id: Chat
    intent: Send a chat message and get a model response
    question: How do I start a chat conversation with a generative AI model?
  - id: EmbedText
    intent: Create vector embeddings for text or images
    question: How do I turn a sentence into a vector embedding for semantic search?
  - id: GenerateText
    intent: Generate text from a prompt (deprecated)
    question: Is the older text generation call still supported?
  - id: RerankText
    intent: Rerank a list of documents for a query
    question: How do I rank a set of documents by relevance to a search query?
  - id: SummarizeText
    intent: Summarize text (deprecated)
    question: Is the older text summarization call still supported?
  - id: ListGuardrailVersions
    intent: List available guardrail system versions
    question: Which guardrail system versions are available?
  phrasing_ops: 7
  slug: oracle-generativeaiinference-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The genericArtifactsContent API from Oracle — 2 operation(s) for genericartifactscontent.
  name: Oracle Generic Artifacts Content API
  phrasing_intents:
  - id: GetGenericArtifactContent
    intent: Download a generic artifact's content
    question: How do I download the bytes of a generic artifact by its ID?
  - id: GetGenericArtifactContentByPath
    intent: Download a generic artifact by path and version
    question: How do I download a generic artifact when I know its path and version?
  - id: PutGenericArtifactContentByPath
    intent: Upload an artifact by path and version
    question: How do I upload a generic artifact to a repository using its path and version?
  phrasing_ops: 3
  slug: oracle-genericartifactscontent-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The getEnrichmentJob API from Oracle — 1 operation(s) for getenrichmentjob.
  name: Oracle Get Enrichment Job API
  phrasing_intents:
  - id: GetEnrichmentJob
    intent: Get an enrichment job
    question: How do I check the status of an enrichment job?
  phrasing_ops: 1
  slug: oracle-getenrichmentjob-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The goldenGate API from Oracle — 79 operation(s) for goldengate.
  name: Oracle Golden Gate API
  phrasing_intents:
  - id: ListAiModels
    intent: List AI models for a provider
    question: Which AI models does GoldenGate support for a given provider?
  - id: ListAiProviders
    intent: List AI providers and their models
    question: What AI providers are supported and which models do they offer?
  - id: ListConnectionAssignments
    intent: List connection assignments
    question: Which connections are assigned to my deployments?
  - id: CreateConnectionAssignment
    intent: Assign a connection to a deployment
    question: How do I assign an existing connection to a deployment?
  - id: DeleteConnectionAssignment
    intent: Delete a connection assignment
    question: How do I unassign a connection from a deployment?
  - id: GetConnectionAssignment
    intent: Get a connection assignment
    question: What deployment and connection does a connection assignment link?
  - id: TestConnectionAssignment
    intent: Test connectivity of a connection assignment
    question: How do I test that a deployment can reach the database through a connection assignment?
  - id: ListConnections
    intent: List connections
    question: Which connections are available in my compartment?
  phrasing_ops: 98
  slug: oracle-goldengate-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The governance API from Oracle — 2 operation(s) for governance.
  name: Oracle Governance API
  phrasing_intents:
  - id: AddGovernance
    intent: Opt a tenancy into governance
    question: How do I start governance rules for a tenancy in my organization?
  - id: RemoveGovernance
    intent: Opt a tenancy out of governance
    question: How do I stop governance rules for a tenancy?
  phrasing_ops: 2
  slug: oracle-governance-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The greetings API from Oracle — 2 operation(s) for greetings.
  name: Oracle Greetings API
  phrasing_intents:
  - id: GetGreeting
    intent: Get a warm greeting by ID
    question: Can I fetch a specific warm greeting from the SAPI app by its ID?
  - id: ListGreetings
    intent: List warm greetings
    question: Which warm greetings are available in my compartment?
  phrasing_ops: 2
  slug: oracle-greetings-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The identity API from Oracle — 93 operation(s) for identity.
  name: Oracle Identity API
  slug: oracle-identity-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The identityDomains API from Oracle — 168 operation(s) for identitydomains.
  name: Oracle Identity Domains API
  slug: oracle-identitydomains-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The Incident API from Oracle — 5 operation(s) for incident.
  name: Oracle Incident API
  phrasing_intents:
  - id: ListIncidents
    intent: List support requests
    question: What support requests have I opened in Oracle Cloud?
  - id: CreateIncident
    intent: Open a support request
    question: How do I open a support request for a problem with my account?
  - id: ListIncidentResourceTypes
    intent: List products or limits for a support request
    question: What products can I select when creating a technical support request?
  - id: ValidateUser
    intent: Check a user is valid for support requests
    question: Is my user account valid for opening support requests?
  - id: GetIncident
    intent: Get a support request
    question: What are the details of a support request I opened?
  - id: UpdateIncident
    intent: Update a support request
    question: How do I update the details of an existing support request?
  - id: PutAttachment
    intent: Attach a file to a support request
    question: How do I attach a log file to a support request?
  phrasing_ops: 7
  slug: oracle-incident-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The integrationInstance API from Oracle — 19 operation(s) for integrationinstance.
  name: Oracle Integration Instance API
  phrasing_intents:
  - id: ListIntegrationInstances
    intent: List integration instances in a compartment
    question: Which Oracle Integration instances exist in my compartment?
  - id: CreateIntegrationInstance
    intent: Create an integration instance
    question: How do I create a new Oracle Integration instance?
  - id: DeleteIntegrationInstance
    intent: Delete an integration instance
    question: How do I delete an integration instance I no longer use?
  - id: GetIntegrationInstance
    intent: Get an integration instance
    question: What are the details of one integration instance?
  - id: UpdateIntegrationInstance
    intent: Update an integration instance
    question: How do I rename an existing integration instance?
  - id: AddLogAnalyticsLogGroup
    intent: Send integration activity to Logging Analytics
    question: How do I enable Logging Analytics for an integration instance?
  - id: AddOracleManagedCustomEndpoint
    intent: Enable an Oracle managed custom endpoint
    question: How do I get a custom hostname for an integration instance?
  - id: ChangeIntegrationInstanceCompartment
    intent: Move an integration instance to another compartment
    question: How do I move an integration instance to a different compartment?
  phrasing_ops: 22
  slug: oracle-integrationinstance-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The inventory API from Oracle — 10 operation(s) for inventory.
  name: Oracle Inventory API
  phrasing_intents:
  - id: AnalyzeAssets
    intent: Aggregate inventory assets in a compartment
    question: How do I get a grouped summary of all assets in a compartment?
  - id: ListAssets
    intent: List assets in a compartment
    question: What assets exist in a compartment?
  - id: CreateAsset
    intent: Create an inventory asset
    question: How do I add an asset to an inventory from an external source?
  - id: DeleteAsset
    intent: Delete an asset
    question: How do I remove an asset from inventory?
  - id: GetAsset
    intent: Get an asset
    question: How do I look up one asset by its ID?
  - id: UpdateAsset
    intent: Update an asset
    question: How do I rename an existing asset?
  - id: ChangeAssetCompartment
    intent: Move an asset to another compartment
    question: How do I move an asset into a different compartment?
  - id: ChangeAssetTags
    intent: Change an asset's tags
    question: How do I add or change tags on an asset?
  phrasing_ops: 16
  slug: oracle-inventory-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The invoiceSummary API from Oracle — 2 operation(s) for invoicesummary.
  name: Oracle Invoice Summary API
  phrasing_intents:
  - id: ListInvoices
    intent: List invoices for an AR transaction
    question: Which invoices were issued for a given accounts receivable transaction?
  - id: ListInvoicelineComputedUsages
    intent: List computed usage for an invoice line
    question: How do I see the computed usage that made up an invoice line?
  phrasing_ops: 2
  slug: oracle-invoicesummary-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The iot API from Oracle — 24 operation(s) for iot.
  name: Oracle Iot API
  phrasing_intents:
  - id: ListDigitalTwinAdapters
    intent: List digital twin adapters in an IoT domain
    question: Which digital twin adapters exist in my IoT domain?
  - id: CreateDigitalTwinAdapter
    intent: Create a digital twin adapter
    question: How do I map a device's telemetry to a digital twin model?
  - id: DeleteDigitalTwinAdapter
    intent: Delete a digital twin adapter
    question: Can I remove a digital twin adapter I no longer use?
  - id: GetDigitalTwinAdapter
    intent: Get a digital twin adapter
    question: What model and routes does a digital twin adapter use?
  - id: UpdateDigitalTwinAdapter
    intent: Update a digital twin adapter
    question: Can I change the inbound routes on an existing digital twin adapter?
  - id: ListDigitalTwinInstances
    intent: List digital twin instances in an IoT domain
    question: Which digital twin instances exist in my IoT domain?
  - id: CreateDigitalTwinInstance
    intent: Create a digital twin instance
    question: How do I create a digital twin for a physical device?
  - id: DeleteDigitalTwinInstance
    intent: Delete a digital twin instance
    question: Can I remove a digital twin instance?
  phrasing_ops: 42
  slug: oracle-iot-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: Endpoints related to the Java Management Service Download feature
  name: Oracle Java Download API
  phrasing_intents:
  - id: GenerateArtifactDownloadUrl
    intent: Get a download URL for a Java runtime artifact
    question: How do I get a download link for a specific Java runtime artifact?
  - id: RequestSummarizedJavaDownloadCounts
    intent: Summarize Java download counts
    question: How many times has a particular Java version been downloaded?
  - id: ListJavaDownloadRecords
    intent: List Java download records
    question: Who downloaded which Java version on which OS and architecture?
  - id: ListJavaDownloadReports
    intent: List Java download reports
    question: What download reports have been generated in my tenancy?
  - id: CreateJavaDownloadReport
    intent: Generate a Java download report
    question: How do I generate a CSV report of Java downloads in my tenancy?
  - id: DeleteJavaDownloadReport
    intent: Delete a Java download report
    question: How do I delete a download report I no longer need?
  - id: GetJavaDownloadReport
    intent: Get a Java download report
    question: How do I check the status of a download report I requested?
  - id: GetJavaDownloadReportContent
    intent: Download a Java download report
    question: How do I download the actual file of a generated Java download report?
  phrasing_ops: 33
  slug: oracle-javadownload-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: Endpoints related to the Java Management Service
  name: Oracle Java Management Service API
  phrasing_intents:
  - id: ListAgentInstallers
    intent: List supported agent installers
    question: Which operating system families and architectures have agent installers available for my fleet?
  - id: GenerateAgentInstallerConfiguration
    intent: Generate an agent installer config file
    question: How do I generate an agent installer configuration file for a fleet?
  - id: GetAgentInstallerContent
    intent: Download an agent installer
    question: How do I download the actual agent installer binary for a fleet?
  - id: ListAnnouncements
    intent: List Java Management Service announcements
    question: What announcements have been posted about Java Management Service?
  - id: SummarizeFleetErrors
    intent: Summarize fleet errors
    question: How many fleet errors are there in my compartment?
  - id: ListFleetErrors
    intent: List fleet errors
    question: What Java errors have been detected across my fleet?
  - id: ListFleets
    intent: List fleets in a compartment
    question: Which fleets exist in my compartment?
  - id: CreateFleet
    intent: Create a fleet
    question: How do I create a new fleet to group my Java workloads?
  phrasing_ops: 92
  slug: oracle-javamanagementservice-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The jmsUtils API from Oracle — 13 operation(s) for jmsutils.
  name: Oracle Jms Utils API
  phrasing_intents:
  - id: GetAnalyzeApplicationsConfiguration
    intent: Get the analyze applications configuration
    question: What storage bucket and namespace does Java Migration use for analysis?
  - id: UpdateAnalyzeApplicationsConfiguration
    intent: Update the analyze applications configuration
    question: How do I change the bucket or namespace used for Java Migration analysis?
  - id: ListJavaMigrationAnalysis
    intent: List Java Migration analyses
    question: Which Java Migration analyses have been run in my compartment?
  - id: RequestJavaMigrationAnalysis
    intent: Request a Java Migration analysis
    question: How do I start a Java Migration analysis on my targets?
  - id: DeleteJavaMigrationAnalysis
    intent: Delete a Java Migration analysis
    question: How do I delete a Java Migration analysis?
  - id: GetJavaMigrationAnalysis
    intent: Get a Java Migration analysis
    question: What are the results of a specific Java Migration analysis?
  - id: ListPerformanceTuningAnalysis
    intent: List performance tuning analyses
    question: Which performance tuning analyses exist in my compartment?
  - id: RequestPerformanceTuningAnalysis
    intent: Request a performance tuning analysis
    question: How do I start a performance tuning analysis on my targets?
  phrasing_ops: 18
  slug: oracle-jmsutils-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The kafkaCluster API from Oracle — 18 operation(s) for kafkacluster.
  name: Oracle Kafka Cluster API
  phrasing_intents:
  - id: ListAddonOptions
    intent: List supported Kafka cluster add-on types
    question: Which add-on types can I install on a Kafka cluster?
  - id: ListKafkaClusterConfigs
    intent: List Kafka cluster configurations
    question: What Kafka cluster configurations exist in my compartment?
  - id: CreateKafkaClusterConfig
    intent: Create a Kafka cluster configuration
    question: How do I create a Kafka cluster configuration from a shared config?
  - id: DeleteKafkaClusterConfig
    intent: Delete a Kafka cluster configuration
    question: How do I delete a Kafka cluster configuration I no longer use?
  - id: GetKafkaClusterConfig
    intent: Get a Kafka cluster configuration
    question: What does a particular Kafka cluster configuration contain?
  - id: UpdateKafkaClusterConfig
    intent: Update a Kafka cluster configuration
    question: How do I change the display name of an existing Kafka cluster config?
  - id: ChangeKafkaClusterConfigCompartment
    intent: Move a Kafka cluster config to another compartment
    question: How do I move a Kafka cluster configuration into a different compartment?
  - id: ListKafkaClusterConfigVersions
    intent: List versions of a Kafka cluster config
    question: What versions exist for a Kafka cluster configuration?
  phrasing_ops: 29
  slug: oracle-kafkacluster-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The kmsCrypto API from Oracle — 6 operation(s) for kmscrypto.
  name: Oracle Kms Crypto API
  phrasing_intents:
  - id: Decrypt
    intent: Decrypt data with a key
    question: How do I decrypt ciphertext back into plaintext with a key?
  - id: Encrypt
    intent: Encrypt data with a key
    question: How do I encrypt plaintext so it can be decrypted later?
  - id: ExportKey
    intent: Export a key version for use outside the vault
    question: How do I export a key version so I can use it outside the vault?
  - id: GenerateDataEncryptionKey
    intent: Generate a key to encrypt data
    question: How do I generate a new data encryption key for encrypting files?
  - id: Sign
    intent: Sign a message with a key
    question: How do I create a digital signature for a message?
  - id: Verify
    intent: Verify a digital signature
    question: How do I check that a signature was really made with a key?
  phrasing_ops: 6
  slug: oracle-kmscrypto-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The kmsHsmCluster API from Oracle — 10 operation(s) for kmshsmcluster.
  name: Oracle Kms Hsm Cluster API
  phrasing_intents:
  - id: ListHsmClusters
    intent: List HSM clusters in a compartment
    question: Which hardware security module clusters exist in my compartment?
  - id: CreateHsmCluster
    intent: Create an HSM cluster
    question: How do I provision a new hardware security module cluster?
  - id: GetHsmCluster
    intent: Get an HSM cluster's details
    question: What configuration does a specific HSM cluster have?
  - id: UpdateHsmCluster
    intent: Update an HSM cluster's display name or tags
    question: Can I rename an HSM cluster or change its tags?
  - id: CancelHsmClusterDeletion
    intent: Cancel the deletion of an HSM cluster
    question: Can I undo a scheduled deletion of a hardware security module cluster?
  - id: ChangeHsmClusterCompartment
    intent: Move an HSM cluster to another compartment
    question: Can I move an HSM cluster into a different compartment?
  - id: DownloadCertificateSigningRequest
    intent: Download an HSM cluster's certificate signing request
    question: Where do I get the certificate signing request for a hardware security module cluster?
  - id: ScheduleHsmClusterDeletion
    intent: Schedule an HSM cluster for deletion
    question: How do I delete a hardware security module cluster?
  phrasing_ops: 12
  slug: oracle-kmshsmcluster-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The kmsManagement API from Oracle — 18 operation(s) for kmsmanagement.
  name: Oracle Kms Management API
  phrasing_intents:
  - id: ListKeys
    intent: List keys in a compartment
    question: Which master encryption keys exist in a compartment?
  - id: CreateKey
    intent: Create a master encryption key
    question: How do I create a new master key in a compartment?
  - id: RestoreKeyFromFile
    intent: Restore a key from a backup file
    question: How do I restore a key from a backup file I uploaded?
  - id: RestoreKeyFromObjectStore
    intent: Restore a key from object storage
    question: Can I restore a key from an object storage location?
  - id: ImportKey
    intent: Import an AES or RSA key
    question: How do I import an AES key wrapped with the vault's public key?
  - id: GetKey
    intent: Get details of a key
    question: What are the details of a master encryption key?
  - id: UpdateKey
    intent: Update a key's name or tags
    question: Can I rename a key or change its tags?
  - id: BackupKey
    intent: Back up a key and its versions
    question: How do I back up a key so I can restore it later?
  phrasing_ops: 21
  slug: oracle-kmsmanagement-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The KmsVault API from Oracle — 12 operation(s) for kmsvault.
  name: Oracle Kms Vault API
  phrasing_intents:
  - id: RestoreVaultFromFile
    intent: Restore a vault from an encrypted backup file
    question: How do I restore a vault from an encrypted backup file I uploaded?
  - id: RestoreVaultFromObjectStore
    intent: Restore a vault from object storage
    question: How do I restore a vault from a backup stored in Object Storage?
  - id: BackupVault
    intent: Back up a vault's metadata
    question: How do I back up a vault so I can restore it later?
  - id: GetVaultUsage
    intent: Check a vault's usage against limits
    question: How many keys and key versions are in my vault?
  - id: ListVaults
    intent: List key management vaults
    question: Which vaults exist for managing keys in my compartment?
  - id: CreateVault
    intent: Create a vault
    question: How do I create a new vault for my keys?
  - id: GetVault
    intent: Get a vault's details
    question: What are the configuration details of a vault?
  - id: UpdateVault
    intent: Update a vault's display name or tags
    question: Can I rename a vault or change its freeform tags?
  phrasing_ops: 14
  slug: oracle-kmsvault-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The LicenseManager API from Oracle — 11 operation(s) for licensemanager.
  name: Oracle License Manager API
  phrasing_intents:
  - id: GetConfiguration
    intent: Get the license configuration for a compartment
    question: What license configuration is set for my compartment?
  - id: UpdateConfiguration
    intent: Update the license configuration for a compartment
    question: How do I change the email addresses on the license configuration?
  - id: GetLicenseMetric
    intent: Get license metrics for a compartment
    question: How many licenses are in use across my compartments?
  - id: ListLicenseRecords
    intent: List license records for a product license
    question: Which license records exist for a product license?
  - id: CreateLicenseRecord
    intent: Create a license record for a product license
    question: How do I add a new license record to a product license?
  - id: DeleteLicenseRecord
    intent: Delete a license record
    question: How do I remove a license record?
  - id: GetLicenseRecord
    intent: Get a license record
    question: What are the details of one license record?
  - id: UpdateLicenseRecord
    intent: Update a license record
    question: How do I change the expiration date of an existing license record?
  phrasing_ops: 18
  slug: oracle-licensemanager-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The lifecycleEnvironment API from Oracle — 10 operation(s) for lifecycleenvironment.
  name: Oracle Lifecycle Environment API
  phrasing_intents:
  - id: ListLifecycleEnvironments
    intent: List OS lifecycle environments
    question: Which OS lifecycle environments exist in my compartment?
  - id: CreateLifecycleEnvironment
    intent: Create a lifecycle environment for OS updates
    question: How do I set up a pipeline to deliver curated OS updates to my instances?
  - id: DeleteLifecycleEnvironment
    intent: Delete an OS lifecycle environment
    question: How do I delete a lifecycle environment I no longer use?
  - id: GetLifecycleEnvironment
    intent: Get an OS lifecycle environment
    question: What stages and OS family does a lifecycle environment use?
  - id: UpdateLifecycleEnvironment
    intent: Update an OS lifecycle environment
    question: Can I rename a lifecycle environment or change its stages?
  - id: ChangeLifecycleEnvironmentCompartment
    intent: Move a lifecycle environment to another compartment
    question: Can I move a lifecycle environment into a different compartment?
  - id: ListLifecycleStages
    intent: List OS lifecycle stages
    question: Which lifecycle stages exist in my compartment?
  - id: GetLifecycleStage
    intent: Get an OS lifecycle stage
    question: What software source and OS family does a lifecycle stage use?
  phrasing_ops: 13
  slug: oracle-lifecycleenvironment-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The limits API from Oracle — 4 operation(s) for limits.
  name: Oracle Limits API
  phrasing_intents:
  - id: ListLimitDefinitions
    intent: List resource limits for a service
    question: Which resource limits does my subscription support?
  - id: ListLimitValues
    intent: List resource limit values for a service
    question: What are my current resource limit values for a service?
  - id: ListServices
    intent: List services with resource limits
    question: Which services expose resource limits?
  - id: GetResourceAvailability
    intent: Check resource availability and usage for a limit
    question: How many resources are still available for a given limit?
  phrasing_ops: 4
  slug: oracle-limits-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The LimitsIncrease API from Oracle — 7 operation(s) for limitsincrease.
  name: Oracle Limits Increase API
  phrasing_intents:
  - id: ListLimitsIncreaseItemRequests
    intent: List items in a limit increase request
    question: What items are included in a particular limit increase request?
  - id: GetLimitsIncreaseItemRequest
    intent: Get one item in a limit increase request
    question: How do I read a single item from a limit increase request?
  - id: CancelLimitsIncreaseItemRequest
    intent: Withdraw one item from a limit increase request
    question: How do I remove a single item from a limit increase request?
  - id: ListLimitsIncreaseQuestions
    intent: List questionnaire questions for a limit increase
    question: What questions do I need to answer for a limit increase request?
  - id: ListLimitsIncreaseRequests
    intent: List limit increase requests
    question: Which limit increase requests exist in my compartment?
  - id: CreateLimitsIncreaseRequest
    intent: Create a limit increase request
    question: How do I request a higher service limit?
  - id: DeleteLimitsIncreaseRequest
    intent: Delete a limit increase request
    question: How do I remove a limit increase request?
  - id: GetLimitsIncreaseRequest
    intent: Get a limit increase request
    question: What is the status of a limit increase request?
  phrasing_ops: 11
  slug: oracle-limitsincrease-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The link API from Oracle — 3 operation(s) for link.
  name: Oracle Link API
  phrasing_intents:
  - id: ListLinks
    intent: List tenancy links
    question: Which tenancies are linked together?
  - id: DeleteLink
    intent: Terminate a tenancy link
    question: How do I unlink two tenancies?
  - id: GetLink
    intent: Get a tenancy link
    question: What is the status of a specific tenancy link?
  - id: GetLinkWithTenancyNames
    intent: Get a link with tenancy names
    question: Which parent and child tenancies does a link connect?
  phrasing_ops: 4
  slug: oracle-link-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The linkFeatures API from Oracle — 1 operation(s) for linkfeatures.
  name: Oracle Link Features API
  phrasing_intents:
  - id: ListLinkFeatures
    intent: List link features
    question: What link features are available for my organization?
  phrasing_ops: 1
  slug: oracle-linkfeatures-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The listEnrichmentJobs API from Oracle — 1 operation(s) for listenrichmentjobs.
  name: Oracle List Enrichment Jobs API
  phrasing_intents:
  - id: ListEnrichmentJobs
    intent: List enrichment jobs in a semantic store
    question: Which enrichment jobs have run in my semantic store?
  phrasing_ops: 1
  slug: oracle-listenrichmentjobs-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The lockbox API from Oracle — 5 operation(s) for lockbox.
  name: Oracle Lockbox API
  phrasing_intents:
  - id: ListLockboxes
    intent: List lockboxes in a compartment
    question: Which lockboxes are protecting my resources in a compartment?
  - id: CreateLockbox
    intent: Create a lockbox for a resource
    question: How do I create a lockbox so operators must request access before touching a resource?
  - id: DeleteLockbox
    intent: Delete a lockbox
    question: How do I remove a lockbox so it stops protecting a resource?
  - id: GetLockbox
    intent: Get a lockbox
    question: What approval template and access duration does a lockbox use?
  - id: UpdateLockbox
    intent: Update a lockbox
    question: How do I change the maximum access duration on an existing lockbox?
  - id: ChangeLockboxCompartment
    intent: Move a lockbox to another compartment
    question: How do I move a lockbox into a different compartment?
  - id: GetLockboxInternal
    intent: Get a lockbox's internal model
    question: What internal model does a lockbox use?
  - id: MigrateLockbox
    intent: Migrate an old lockbox
    question: How do I migrate an old lockbox with different operations?
  phrasing_ops: 8
  slug: oracle-lockbox-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The lockboxAccessContextAttribute API from Oracle — 2 operation(s) for lockboxaccesscontextattribute.
  name: Oracle Lockbox Access Context Attribute API
  phrasing_intents:
  - id: ListLockboxAccessContextAttributes
    intent: List lockbox access context attributes
    question: Which lockbox access context attributes exist for a partner?
  - id: CreateLockboxAccessContextAttribute
    intent: Create a lockbox access context attribute
    question: How do I create a new lockbox access context attribute?
  - id: DeleteLockboxAccessContextAttribute
    intent: Delete a lockbox access context attribute
    question: How do I delete a provisioned lockbox access context attribute?
  - id: GetLockboxAccessContextAttribute
    intent: Get a lockbox access context attribute
    question: What values does a particular lockbox access context attribute hold?
  - id: UpdateLockboxAccessContextAttribute
    intent: Update a lockbox access context attribute
    question: Can I change the values of an existing lockbox access context attribute?
  phrasing_ops: 5
  slug: oracle-lockboxaccesscontextattribute-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The logAnalytics API from Oracle — 169 operation(s) for loganalytics.
  name: Oracle Log Analytics API
  slug: oracle-loganalytics-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The Logging API from Oracle — 1 operation(s) for logging.
  name: Oracle Logging API
  phrasing_intents:
  - id: PutLogs
    intent: Ingest log entries into a log
    question: How do I send my application logs to a log in Oracle Cloud Logging?
  phrasing_ops: 1
  slug: oracle-logging-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The loggingManagement API from Oracle — 17 operation(s) for loggingmanagement.
  name: Oracle Logging Management API
  phrasing_intents:
  - id: ListLogGroups
    intent: List log groups in a compartment
    question: Which log groups exist in my compartment?
  - id: CreateLogGroup
    intent: Create a log group
    question: How do I create a new log group for my logs?
  - id: DeleteLogGroup
    intent: Delete a log group
    question: How do I delete a log group I no longer need?
  - id: GetLogGroup
    intent: Get a log group's configuration
    question: What are the details of a specific log group?
  - id: UpdateLogGroup
    intent: Update a log group's configuration
    question: How do I rename an existing log group?
  - id: ChangeLogGroupCompartment
    intent: Move a log group to another compartment
    question: How do I move a log group into a different compartment?
  - id: ListLogs
    intent: List logs in a log group
    question: Which log objects are in a particular log group?
  - id: CreateLog
    intent: Create a log object in a log group
    question: How do I create a log object inside a log group?
  phrasing_ops: 30
  slug: oracle-loggingmanagement-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The lustreFileStorage API from Oracle — 19 operation(s) for lustrefilestorage.
  name: Oracle Lustre File Storage API
  phrasing_intents:
  - id: ListAvailableMaintenanceScheduleStartTimes
    intent: List maintenance start times for a file system
    question: When can I schedule maintenance for my Lustre file system?
  - id: ListAvailableOverrideMaintenanceStartTimes
    intent: List override maintenance start times for a file system
    question: Can I override a file system's maintenance window to a specific date?
  - id: ListLustreFileSystems
    intent: List Lustre file systems
    question: Which Lustre file systems exist in my compartment?
  - id: CreateLustreFileSystem
    intent: Create a Lustre file system
    question: How do I create a Lustre file system with a given capacity and performance tier?
  - id: DeleteLustreFileSystem
    intent: Delete a Lustre file system
    question: How do I delete a Lustre file system?
  - id: GetLustreFileSystem
    intent: Get a Lustre file system
    question: What are the details of one Lustre file system?
  - id: UpdateLustreFileSystem
    intent: Update a Lustre file system
    question: How do I change the capacity or maintenance window of an existing Lustre file system?
  - id: ChangeLustreFileSystemCompartment
    intent: Move a Lustre file system to another compartment
    question: How do I move a Lustre file system into a different compartment?
  phrasing_ops: 26
  slug: oracle-lustrefilestorage-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The macDevice API from Oracle — 3 operation(s) for macdevice.
  name: Oracle Mac Device API
  phrasing_intents:
  - id: ListMacDevices
    intent: List Mac devices in a Mac order
    question: Which Mac devices are assigned to my Mac order?
  - id: GetMacDevice
    intent: Get a Mac device
    question: What is the serial number and state of a Mac device?
  - id: TerminateMacDevice
    intent: Terminate a Mac device
    question: How do I decommission a Mac device from my order?
  phrasing_ops: 3
  slug: oracle-macdevice-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The macOrder API from Oracle — 7 operation(s) for macorder.
  name: Oracle Mac Order API
  phrasing_intents:
  - id: ListMacOrders
    intent: List Mac orders
    question: Which Mac orders have I placed for Mac servers?
  - id: CreateMacOrder
    intent: Order Mac servers
    question: How do I order dedicated Mac servers for my development team?
  - id: GetMacOrder
    intent: Get a Mac order
    question: What shape and size does a specific Mac order have?
  - id: UpdateMacOrder
    intent: Update a Mac order
    question: Can I change the number of Macs in an existing Mac order?
  - id: CancelMacOrder
    intent: Cancel a Mac order
    question: How do I cancel a Mac order I no longer need?
  - id: ListWorkRequests
    intent: List Mac order work requests
    question: What background work requests are running for my Mac orders?
  - id: CancelWorkRequest
    intent: Cancel a Mac order work request
    question: Can I cancel a background work request for a Mac order?
  - id: GetWorkRequest
    intent: Get a Mac order work request
    question: Has the background work for my Mac order finished?
  phrasing_ops: 10
  slug: oracle-macorder-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The managedInstance API from Oracle — 35 operation(s) for managedinstance.
  name: Oracle Managed Instance API
  phrasing_intents:
  - id: ListManagedInstances
    intent: List managed instances in a compartment
    question: Which managed instances in my compartment need a reboot?
  - id: InstallAllWindowsUpdatesOnManagedInstancesInCompartment
    intent: Install all Windows updates on Windows instances
    question: How do I get all Windows updates installed on my Windows instances?
  - id: UpdateAllPackagesOnManagedInstancesInCompartment
    intent: Update all packages on Unix and Linux instances
    question: How do I update every package on my non-Windows instances?
  - id: DeleteManagedInstance
    intent: Unregister a managed instance
    question: How do I stop OS Management Hub from managing an instance?
  - id: GetManagedInstance
    intent: Get a managed instance
    question: What is the status and OS version of a managed instance?
  - id: UpdateManagedInstance
    intent: Update a managed instance's information
    question: How do I change the description or ONS topic of a managed instance?
  - id: AttachProfileToManagedInstance
    intent: Attach a registration profile to an instance
    question: How do I attach a registration profile so an instance can be managed?
  - id: AttachSoftwareSourcesToManagedInstance
    intent: Add software sources to an instance
    question: How do I add software sources so packages can be installed on an instance?
  phrasing_ops: 37
  slug: oracle-managedinstance-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The managedInstanceGroup API from Oracle — 25 operation(s) for managedinstancegroup.
  name: Oracle Managed Instance Group API
  phrasing_intents:
  - id: ListManagedInstanceGroups
    intent: List managed instance groups
    question: Which managed instance groups exist in my compartment?
  - id: CreateManagedInstanceGroup
    intent: Create a managed instance group
    question: How do I group several managed instances together for OS updates?
  - id: DeleteManagedInstanceGroup
    intent: Delete a managed instance group
    question: How do I delete a managed instance group I no longer use?
  - id: GetManagedInstanceGroup
    intent: Get a managed instance group
    question: What are the details of one managed instance group?
  - id: UpdateManagedInstanceGroup
    intent: Update a managed instance group
    question: Can I rename a managed instance group or change its description?
  - id: AttachManagedInstancesToManagedInstanceGroup
    intent: Add managed instances to a group
    question: How do I add existing managed instances to a managed instance group?
  - id: AttachSoftwareSourcesToManagedInstanceGroup
    intent: Attach software sources to a group
    question: How do I make a software source available to all instances in a managed instance group?
  - id: ChangeManagedInstanceGroupCompartment
    intent: Move a managed instance group to another compartment
    question: How do I move a managed instance group to a different compartment?
  phrasing_ops: 28
  slug: oracle-managedinstancegroup-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The managedMySqlDatabases API from Oracle — 15 operation(s) for managedmysqldatabases.
  name: Oracle Managed My Sql Databases API
  phrasing_intents:
  - id: GetHeatWaveFleetMetric
    intent: Get HeatWave cluster health metrics for a fleet
    question: How healthy are the HeatWave clusters in my MySQL fleet?
  - id: ListManagedMySqlDatabases
    intent: List managed MySQL databases in a compartment
    question: Which managed MySQL databases exist in my compartment?
  - id: GetManagedMySqlDatabase
    intent: Get general info for a managed MySQL database
    question: What general information is available for one managed MySQL database?
  - id: ChangeMysqlDatabaseManagementType
    intent: Change a MySQL database's management type
    question: How do I switch a HeatWave MySQL instance between BASIC and FULL management?
  - id: SummarizeManagedMySqlDatabaseAvailabilityMetrics
    intent: Get availability metrics for a MySQL database
    question: What is the availability of a managed MySQL database over a time range?
  - id: GetBinaryLogInformation
    intent: Get binary log information for a MySQL server
    question: What is the current binary log position of a managed MySQL server?
  - id: ListManagedMySqlDatabaseConfigurationData
    intent: List configuration data for a MySQL database
    question: What configuration settings are applied to a managed MySQL database?
  - id: ListMySqlDigestErrors
    intent: List errors for a MySQL query digest
    question: Which errors are associated with a particular normalized MySQL query digest?
  phrasing_ops: 15
  slug: oracle-managedmysqldatabases-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The management API from Oracle — 23 operation(s) for management.
  name: Oracle Management API
  phrasing_intents:
  - id: ConfigureDigitalAssistantParameters
    intent: Store Digital Assistant parameters
    question: How do I store OAuth parameters for my Digital Assistant instance?
  - id: ImportBot
    intent: Import a bot archive
    question: How do I import a bot archive from Object Storage?
  - id: ListAuthenticationProviders
    intent: List authentication providers
    question: Which OAuth providers are configured on my Digital Assistant instance?
  - id: CreateAuthenticationProvider
    intent: Create an authentication provider
    question: How do I add an OAuth provider to my Digital Assistant instance?
  - id: DeleteAuthenticationProvider
    intent: Delete an authentication provider
    question: How do I remove an OAuth provider from my Digital Assistant instance?
  - id: GetAuthenticationProvider
    intent: Get an authentication provider
    question: What redirect URL and scopes does a given authentication provider use?
  - id: UpdateAuthenticationProvider
    intent: Update an authentication provider
    question: How do I change the redirect URL of an existing OAuth provider?
  - id: ListChannels
    intent: List channels
    question: Which channels are connected to my Digital Assistant instance?
  phrasing_ops: 42
  slug: oracle-management-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The managementAgent API from Oracle — 22 operation(s) for managementagent.
  name: Oracle Management Agent API
  phrasing_intents:
  - id: SummarizeManagementAgentCounts
    intent: Count management agents by group
    question: How many management agents are in each availability status in a compartment?
  - id: ListManagementAgentImages
    intent: List supported management agent images
    question: Which operating system images can I install management agents on?
  - id: ListManagementAgentInstallKeys
    intent: List management agent install keys
    question: Which install keys have been issued to management agents in a compartment?
  - id: CreateManagementAgentInstallKey
    intent: Create a management agent install key
    question: How do I generate an install key for a management agent?
  - id: DeleteManagementAgentInstallKey
    intent: Delete a management agent install key
    question: How do I revoke an install key permanently?
  - id: GetManagementAgentInstallKey
    intent: Get a management agent install key
    question: What are the details of a specific management agent install key?
  - id: UpdateManagementAgentInstallKey
    intent: Activate or deactivate an install key
    question: How do I deactivate an install key so it can't be used?
  - id: GetManagementAgentInstallKeyContent
    intent: Download a management agent install key file
    question: How do I download the install key file for a management agent?
  phrasing_ops: 34
  slug: oracle-managementagent-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The managementAppliance API from Oracle — 2 operation(s) for managementappliance.
  name: Oracle Management Appliance API
  phrasing_intents:
  - id: ListManagementAppliances
    intent: List management appliances in a compartment
    question: Which management appliances exist in my compartment?
  - id: CreateManagementAppliance
    intent: Create a VMware management appliance
    question: How do I register a new management appliance with an SDDC?
  - id: DeleteManagementAppliance
    intent: Delete a management appliance
    question: How do I delete a management appliance?
  - id: GetManagementAppliance
    intent: Get a management appliance
    question: What configuration does a management appliance have?
  - id: UpdateManagementAppliance
    intent: Update a management appliance
    question: How do I rename a management appliance?
  phrasing_ops: 5
  slug: oracle-managementappliance-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The managementStation API from Oracle — 7 operation(s) for managementstation.
  name: Oracle Management Station API
  phrasing_intents:
  - id: ListManagementStations
    intent: List OS Management Hub management stations
    question: Which OS Management Hub management stations exist in my compartment?
  - id: CreateManagementStation
    intent: Create an OS Management Hub management station
    question: How do I set up a new OS Management Hub management station?
  - id: DeleteManagementStation
    intent: Delete an OS Management Hub management station
    question: How do I delete an OS Management Hub management station?
  - id: GetManagementStation
    intent: Get an OS Management Hub management station
    question: What proxy and mirror settings does a specific management station have?
  - id: UpdateManagementStation
    intent: Update an OS Management Hub management station
    question: How do I change the proxy settings on an existing management station?
  - id: ChangeManagementStationCompartment
    intent: Move a management station to another compartment
    question: How do I move an OS Management Hub management station to a different compartment?
  - id: RefreshManagementStationConfig
    intent: Refresh a management station's mirrored software sources
    question: How do I refresh the list of software sources a management station mirrors?
  - id: SynchronizeMirrors
    intent: Synchronize several mirrors on a management station
    question: How do I synchronize specific software sources mirrored on a management station?
  phrasing_ops: 10
  slug: oracle-managementstation-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The Marketplace API from Oracle — 21 operation(s) for marketplace.
  name: Oracle Marketplace API
  phrasing_intents:
  - id: ListAcceptedAgreements
    intent: List accepted terms of use agreements
    question: Which software listings have I accepted terms of use for in a compartment?
  - id: CreateAcceptedAgreement
    intent: Accept a listing's terms of use
    question: How do I accept the terms of use for a package before deploying it?
  - id: DeleteAcceptedAgreement
    intent: Remove an accepted terms of use agreement
    question: Can I stop Marketplace from checking an agreement I already accepted?
  - id: GetAcceptedAgreement
    intent: Get an accepted terms of use agreement
    question: What are the details of an agreement I already accepted?
  - id: UpdateAcceptedAgreement
    intent: Rename or retag an accepted agreement
    question: Can I change the display name of an agreement I already accepted?
  - id: ListCategories
    intent: List software listing categories
    question: What software categories are available on Marketplace?
  - id: ListListings
    intent: Search and filter Marketplace listings
    question: How do I find a listing by keyword or publisher?
  - id: GetListing
    intent: Get details of a Marketplace listing
    question: What does a listing's description and resources say?
  phrasing_ops: 27
  slug: oracle-marketplace-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The MarketplacePublisher API from Oracle — 57 operation(s) for marketplacepublisher.
  name: Oracle Marketplace Publisher API
  phrasing_intents:
  - id: ListArtifacts
    intent: List artifacts in a compartment
    question: Which artifacts have I uploaded to Marketplace Publisher?
  - id: CreateArtifact
    intent: Create an artifact for a listing
    question: How do I upload a container image or Helm chart as an artifact?
  - id: DeleteArtifact
    intent: Delete an artifact
    question: How do I remove an artifact I no longer publish?
  - id: GetArtifact
    intent: Get an artifact's details
    question: What type and status is a particular artifact?
  - id: UpdateArtifact
    intent: Update an artifact
    question: Can I rename an artifact or change its compartment?
  - id: ChangeArtifactCompartment
    intent: Move an artifact to another compartment
    question: How do I move an application artifact into a different compartment?
  - id: ValidateAndPublishArtifact
    intent: Validate and publish an artifact
    question: How do I validate an artifact before publishing it?
  - id: ListAvailableServices
    intent: List published service listing revisions
    question: Which service listing revisions are published in my compartment?
  phrasing_ops: 85
  slug: oracle-marketplacepublisher-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The mediaServices API from Oracle — 38 operation(s) for mediaservices.
  name: Oracle Media Services API
  phrasing_intents:
  - id: ListMediaAssets
    intent: List media assets
    question: Which media assets are in a compartment?
  - id: CreateMediaAsset
    intent: Create a media asset
    question: How do I register an uploaded video as a media asset?
  - id: DeleteMediaAsset
    intent: Delete a media asset
    question: How do I delete a media asset?
  - id: GetMediaAsset
    intent: Get a media asset
    question: What are the details of one media asset?
  - id: UpdateMediaAsset
    intent: Update a media asset
    question: How do I change the tags on an existing media asset?
  - id: AddMediaAssetLock
    intent: Lock a media asset
    question: How do I lock a media asset so no one else can change it?
  - id: ChangeMediaAssetCompartment
    intent: Move a media asset to another compartment
    question: How do I move a media asset into a different compartment?
  - id: RemoveMediaAssetLock
    intent: Remove a lock from a media asset
    question: How do I unlock a media asset so changes can be made?
  phrasing_ops: 60
  slug: oracle-mediaservices-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The mediaStream API from Oracle — 2 operation(s) for mediastream.
  name: Oracle Media Stream API
  phrasing_intents:
  - id: GeneratePlaylist
    intent: Get a media playlist
    question: How do I get the playlist content for a media asset and packaging config?
  - id: GenerateSessionToken
    intent: Generate a streaming session token
    question: How do I generate a token to stream a media asset?
  phrasing_ops: 2
  slug: oracle-mediastream-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The metadata API from Oracle — 3 operation(s) for metadata.
  name: Oracle Metadata API
  phrasing_intents:
  - id: ListExternalLocationMappingMetadata
    intent: List OCI-to-CSP region and zone mappings
    question: Which OCI regions map to which Azure regions and zones?
  - id: ListExternalLocationSummariesMetadata
    intent: List OCI-to-CSP region summaries
    question: How do I get a summary of OCI regions mapped to a cloud service provider's regions?
  - id: ListExternalLocationDetailsMetadata
    intent: List OCI-to-CSP region, AZ and placement group details
    question: What are the Availability Zones and cluster placement groups in a mapped region?
  phrasing_ops: 3
  slug: oracle-metadata-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The migration API from Oracle — 27 operation(s) for migration.
  name: Oracle Migration API
  phrasing_intents:
  - id: ListMigrationAssets
    intent: List migration assets
    question: What databases are waiting to be migrated in a migration?
  - id: CreateMigrationAsset
    intent: Add an asset to a migration
    question: How do I add a source inventory asset to a migration?
  - id: DeleteMigrationAsset
    intent: Delete a migration asset
    question: How do I remove an asset from a migration?
  - id: GetMigrationAsset
    intent: Get a migration asset
    question: What replication schedule and state does one migration asset have?
  - id: UpdateMigrationAsset
    intent: Update a migration asset
    question: Can I change the replication schedule of an asset already in a migration?
  - id: RefreshMigrationAsset
    intent: Refresh a migration asset from inventory
    question: How do I sync a migration asset with its current inventory?
  - id: GetReplicationProgress
    intent: Get replication progress for an asset
    question: How far along is the replication of a migration asset?
  - id: StartAssetReplication
    intent: Start replication for an asset
    question: How do I kick off replication for a single asset?
  phrasing_ops: 43
  slug: oracle-migration-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The monitoredRegion API from Oracle — 2 operation(s) for monitoredregion.
  name: Oracle Monitored Region API
  phrasing_intents:
  - id: ListMonitoredRegions
    intent: List regions monitored by Resource Analytics
    question: Which regions is my Resource Analytics instance monitoring?
  - id: CreateMonitoredRegion
    intent: Add a region to Resource Analytics monitoring
    question: How do I start monitoring a new region with Resource Analytics?
  - id: DeleteMonitoredRegion
    intent: Stop monitoring a region
    question: How do I stop Resource Analytics from monitoring a region?
  - id: GetMonitoredRegion
    intent: Get a monitored region
    question: What state is a particular monitored region in?
  phrasing_ops: 4
  slug: oracle-monitoredregion-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The monitoring API from Oracle — 13 operation(s) for monitoring.
  name: Oracle Monitoring API
  phrasing_intents:
  - id: ListAlarmSuppressions
    intent: List alarm suppressions
    question: Which alarms are currently suppressed in my tenancy?
  - id: CreateAlarmSuppression
    intent: Suppress an alarm for a time period
    question: How do I stop an alarm from firing during a maintenance window?
  - id: DeleteAlarmSuppression
    intent: Remove an alarm suppression
    question: How do I lift a suppression so an alarm can fire again?
  - id: GetAlarmSuppression
    intent: Get an alarm suppression
    question: What start and end times does a particular alarm suppression have?
  - id: ListAlarms
    intent: List alarms in a compartment
    question: Which alarms are defined in a given compartment?
  - id: CreateAlarm
    intent: Create an alarm
    question: How do I create an alarm that watches a metric and notifies a topic?
  - id: ListAlarmsStatus
    intent: List alarm statuses across a compartment
    question: What is the collective status of all alarms in a compartment?
  - id: DeleteAlarm
    intent: Delete an alarm
    question: How do I delete an alarm I no longer need?
  phrasing_ops: 18
  slug: oracle-monitoring-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The MultiCloudResourceDiscovery API from Oracle — 3 operation(s) for multicloudresourcediscovery.
  name: Oracle Multi Cloud Resource Discovery API
  phrasing_intents:
  - id: ListMultiCloudResourceDiscoveries
    intent: List multicloud resource discovery jobs
    question: Which Azure and GCP resource discovery jobs have I set up?
  - id: CreateMultiCloudResourceDiscovery
    intent: Start a multicloud resource discovery job
    question: How do I discover Azure and GCP resources from an Oracle DB connector?
  - id: DeleteMultiCloudResourceDiscovery
    intent: Delete a multicloud discovery job
    question: How do I stop and remove a multicloud discovery job?
  - id: GetMultiCloudResourceDiscovery
    intent: Get a multicloud discovery job
    question: What resources has a specific multicloud discovery job found?
  - id: UpdateMultiCloudResourceDiscovery
    intent: Update a multicloud discovery job
    question: Can I change the connector used by an existing discovery job?
  - id: ChangeMultiCloudResourceDiscoveryCompartment
    intent: Move a discovery job to another compartment
    question: Can I move a multicloud discovery job into a different compartment?
  phrasing_ops: 6
  slug: oracle-multicloudresourcediscovery-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The multicloudResources API from Oracle — 1 operation(s) for multicloudresources.
  name: Oracle Multicloud Resources API
  phrasing_intents:
  - id: ListMulticloudResources
    intent: List multicloud resources across cloud providers
    question: Which resources are available across my multicloud subscriptions?
  phrasing_ops: 1
  slug: oracle-multicloudresources-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The multiCloudsMetadata API from Oracle — 2 operation(s) for multicloudsmetadata.
  name: Oracle Multi Clouds Metadata API
  phrasing_intents:
  - id: ListMultiCloudMetadata
    intent: List multicloud metadata across cloud providers
    question: Which multicloud subscriptions exist in my compartment?
  - id: GetMultiCloudMetadata
    intent: Get a multicloud subscription's base compartment
    question: What is the top-level OCI compartment for a multicloud subscription?
  phrasing_ops: 2
  slug: oracle-multicloudsmetadata-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The multicloudsubscriptions API from Oracle — 1 operation(s) for multicloudsubscriptions.
  name: Oracle Multicloudsubscriptions API
  phrasing_intents:
  - id: ListMulticloudSubscriptions
    intent: List multicloud subscriptions
    question: Which multicloud subscriptions are activated in my compartment?
  phrasing_ops: 1
  slug: oracle-multicloudsubscriptions-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The mysqlaas API from Oracle — 4 operation(s) for mysqlaas.
  name: Oracle Mysqlaas API
  phrasing_intents:
  - id: ListConfigurations
    intent: List MySQL DB System configurations
    question: What default and custom MySQL configurations can I use when creating a DB System?
  - id: CreateConfiguration
    intent: Create a MySQL configuration
    question: How do I define a custom MySQL configuration for a DB System?
  - id: DeleteConfiguration
    intent: Delete a MySQL Configuration
    question: How do I delete a configuration used by DB systems?
  - id: GetConfiguration
    intent: Get a MySQL configuration
    question: What variables and values does a MySQL configuration include?
  - id: UpdateConfiguration
    intent: Update a MySQL configuration
    question: How do I rename an existing MySQL configuration?
  - id: ListShapes
    intent: List shapes available for a MySQL DB System
    question: Which VM and bare metal shapes can I use for a new MySQL DB System?
  - id: ListVersions
    intent: List MySQL versions for DB Systems
    question: Which MySQL database versions are available for DB Systems?
  phrasing_ops: 7
  slug: oracle-mysqlaas-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The networkFirewall API from Oracle — 50 operation(s) for networkfirewall.
  name: Oracle Network Firewall API
  phrasing_intents:
  - id: ListNetworkFirewallPolicies
    intent: List firewall policies in a compartment
    question: Which network firewall policies exist in my compartment?
  - id: CreateNetworkFirewallPolicy
    intent: Create a network firewall policy
    question: How do I create a new network firewall policy?
  - id: DeleteNetworkFirewallPolicy
    intent: Delete a network firewall policy
    question: How do I delete a network firewall policy?
  - id: GetNetworkFirewallPolicy
    intent: Get a network firewall policy
    question: What are the details of one network firewall policy?
  - id: UpdateNetworkFirewallPolicy
    intent: Update a network firewall policy
    question: How do I rename or redescribe an existing firewall policy?
  - id: ApplyNetworkFirewallPolicy
    intent: Apply a firewall policy to firewalls
    question: How do I push a firewall policy's candidate version onto the firewalls?
  - id: ChangeNetworkFirewallPolicyCompartment
    intent: Move a firewall policy to another compartment
    question: How do I move a firewall policy into a different compartment?
  - id: CloneNetworkFirewallPolicy
    intent: Clone a firewall policy
    question: How do I duplicate an existing firewall policy?
  phrasing_ops: 93
  slug: oracle-networkfirewall-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The nosql API from Oracle — 16 operation(s) for nosql.
  name: Oracle Nosql API
  phrasing_intents:
  - id: Query
    intent: Run a NoSQL SQL query
    question: How do I run a SQL query against a NoSQL table?
  - id: PrepareStatement
    intent: Prepare a SQL statement for variable substitution
    question: How do I prepare a SQL statement so I can reuse it with variables?
  - id: SummarizeStatement
    intent: Check a SQL statement's syntax
    question: Is this SQL statement syntactically valid?
  - id: ListTables
    intent: List NoSQL tables in a compartment
    question: Which NoSQL tables exist in my compartment?
  - id: CreateTable
    intent: Create a NoSQL table
    question: How do I create a NoSQL table with a DDL statement?
  - id: DeleteTable
    intent: Delete a NoSQL table
    question: How do I delete a NoSQL table?
  - id: GetTable
    intent: Get NoSQL table information
    question: What are the limits and schema of a NoSQL table?
  - id: UpdateTable
    intent: Alter a NoSQL table's schema or limits
    question: How do I change a NoSQL table's schema or limits?
  phrasing_ops: 24
  slug: oracle-nosql-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The notificationControlPlane API from Oracle — 13 operation(s) for notificationcontrolplane.
  name: Oracle Notification Control Plane API
  phrasing_intents:
  - id: ListPublisherMapGroups
    intent: List publisher map groups
    question: Which publisher map groups exist in my compartment?
  - id: CreatePublisherMapGroup
    intent: Create a publisher map group
    question: How do I group several publisher maps together?
  - id: DeletePublisherMapGroup
    intent: Delete a publisher map group
    question: How do I delete a publisher map group I no longer need?
  - id: GetPublisherMapGroup
    intent: Get a publisher map group
    question: What publisher maps belong to a given publisher map group?
  - id: UpdatePublisherMapGroup
    intent: Update a publisher map group
    question: Can I change which publisher maps a map group contains?
  - id: AddPublisherMapGroupLock
    intent: Lock a publisher map group
    question: How do I prevent accidental changes to a publisher map group?
  - id: RemovePublisherMapGroupLock
    intent: Remove a lock from a publisher map group
    question: How do I unlock a publisher map group?
  - id: ListPublisherMaps
    intent: List publisher maps
    question: Which publisher maps exist in my compartment?
  phrasing_ops: 22
  slug: oracle-notificationcontrolplane-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The notificationDataPlane API from Oracle — 9 operation(s) for notificationdataplane.
  name: Oracle Notification Data Plane API
  phrasing_intents:
  - id: ListSmsNumbers
    intent: List SMS numbers for a provider
    question: Which SMS numbers are registered for a given SMS provider?
  - id: ListSubscriptions
    intent: List subscriptions to a topic
    question: Which subscriptions exist on a particular topic?
  - id: CreateSubscription
    intent: Subscribe an endpoint to a topic
    question: How do I subscribe an email address to a topic?
  - id: GetConfirmSubscription
    intent: Get a subscription's confirmation details
    question: How do I check the confirmation status of a subscription I just created?
  - id: ResendSubscriptionConfirmation
    intent: Resend a subscription confirmation
    question: Can I resend the confirmation email to a subscription I created?
  - id: GetUnsubscription
    intent: Unsubscribe a subscription
    question: How do I unsubscribe a subscription from a topic?
  - id: DeleteSubscription
    intent: Delete a subscription
    question: How do I remove a subscription from a topic?
  - id: GetSubscription
    intent: Get a subscription's configuration
    question: What endpoint and status does a subscription have?
  phrasing_ops: 12
  slug: oracle-notificationdataplane-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The ocbAgentSvc API from Oracle — 13 operation(s) for ocbagentsvc.
  name: Oracle Ocb Agent Svc API
  phrasing_intents:
  - id: ListAgentDependencies
    intent: List agent dependencies in a compartment
    question: Which agent dependencies are registered in my compartment?
  - id: CreateAgentDependency
    intent: Register an agent dependency
    question: How do I register a new agent dependency with its object storage bucket?
  - id: DeleteAgentDependency
    intent: Delete an agent dependency
    question: How do I remove an agent dependency I no longer use?
  - id: GetAgentDependency
    intent: Get an agent dependency
    question: What bucket and object name does a given agent dependency use?
  - id: UpdateAgentDependency
    intent: Update an agent dependency
    question: Can I change the version of an existing agent dependency?
  - id: ChangeAgentDependencyCompartment
    intent: Move an agent dependency to another compartment
    question: Can I move an agent dependency into a different compartment?
  - id: ListAgents
    intent: List agents in a compartment
    question: Which agents are provisioned in my compartment?
  - id: CreateAgent
    intent: Provision an agent
    question: How do I provision a new agent for an environment?
  phrasing_ops: 22
  slug: oracle-ocbagentsvc-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The occDemandSignal API from Oracle — 3 operation(s) for occdemandsignal.
  name: Oracle Occ Demand Signal API
  phrasing_intents:
  - id: ListOccDemandSignals
    intent: List demand signals
    question: Which demand signals are set up in Control Center?
  - id: CreateOccDemandSignal
    intent: Create a demand signal
    question: How do I set up a new demand signal for my supply chain?
  - id: DeleteOccDemandSignal
    intent: Delete a demand signal
    question: How do I delete a demand signal I no longer need?
  - id: GetOccDemandSignal
    intent: Get a demand signal
    question: What data is in a specific demand signal?
  - id: PatchOccDemandSignal
    intent: Patch a demand signal's data
    question: Can I change just the name of a demand signal without resending all its data?
  - id: UpdateOccDemandSignal
    intent: Turn a demand signal on or off
    question: What's the way to stop sharing a demand signal with Oracle?
  - id: ChangeOccDemandSignalCompartment
    intent: Move a demand signal to another compartment
    question: How do I move a demand signal into a different compartment?
  phrasing_ops: 7
  slug: oracle-occdemandsignal-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The OccMetricAlarm API from Oracle — 3 operation(s) for occmetricalarm.
  name: Oracle Occ Metric Alarm API
  phrasing_intents:
  - id: ListInternalOccMetricAlarms
    intent: List all internal OccMetricAlarms
    question: Which OccMetricAlarms exist across every compartment in Kiev?
  - id: ListOccMetricAlarms
    intent: List OccMetricAlarms in a compartment
    question: How do I list OccMetricAlarms in a specific compartment?
  - id: CreateOccMetricAlarm
    intent: Create an OccMetricAlarm
    question: How do I create an OccMetricAlarm that notifies subscribers when a metric crosses a threshold?
  - id: DeleteOccMetricAlarm
    intent: Delete an OccMetricAlarm
    question: How do I delete an OccMetricAlarm?
  - id: GetOccMetricAlarm
    intent: Get an OccMetricAlarm
    question: What are the details of one OccMetricAlarm?
  - id: UpdateOccMetricAlarm
    intent: Update an OccMetricAlarm
    question: How do I change the subscribers on an existing OccMetricAlarm?
  phrasing_ops: 6
  slug: oracle-occmetricalarm-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The occMetrics API from Oracle — 3 operation(s) for occmetrics.
  name: Oracle Occ Metrics API
  phrasing_intents:
  - id: ListMetricProperties
    intent: List metrics available for a namespace
    question: Which metrics does a given service namespace emit?
  - id: ListNamespaces
    intent: List the metric namespaces
    question: Which source services emit metrics in this region?
  - id: RequestSummarizedMetricData
    intent: Request summarized metric data
    question: How much CPU did my instances use over a time range?
  phrasing_ops: 3
  slug: oracle-occmetrics-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The oceInstance API from Oracle — 7 operation(s) for oceinstance.
  name: Oracle Oce Instance API
  phrasing_intents:
  - id: ListOceInstances
    intent: List Oracle Content Services instances
    question: Which Content Services instances exist in my compartment?
  - id: CreateOceInstance
    intent: Create a Content Services instance
    question: How do I provision a new Content Services instance?
  - id: DeleteOceInstance
    intent: Delete a Content Services instance
    question: How do I delete a provisioned Content Services instance?
  - id: GetOceInstance
    intent: Get a Content Services instance
    question: How do I look up one Content Services instance by ID?
  - id: UpdateOceInstance
    intent: Update a Content Services instance
    question: Can I change the usage type of an existing Content Services instance?
  - id: ChangeOceInstanceCompartment
    intent: Move a Content Services instance to another compartment
    question: How do I move a Content Services instance into a different compartment?
  - id: ListWorkRequests
    intent: List work requests for Content Services instances
    question: Which background work requests have been run on my Content Services instances?
  - id: GetWorkRequest
    intent: Get the status of a Content Services work request
    question: Has my Content Services instance work request finished?
  phrasing_ops: 10
  slug: oracle-oceinstance-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The ociCacheBackup API from Oracle — 4 operation(s) for ocicachebackup.
  name: Oracle Oci Cache Backup API
  phrasing_intents:
  - id: ListOciCacheBackups
    intent: List OCI Cache backups in a compartment
    question: Which OCI Cache backups exist in my compartment?
  - id: CreateOciCacheBackup
    intent: Create an OCI Cache backup
    question: How do I back up an OCI Cache cluster?
  - id: DeleteOciCacheBackup
    intent: Delete an OCI Cache backup
    question: How do I delete an OCI Cache backup?
  - id: GetOciCacheBackup
    intent: Get an OCI Cache backup
    question: What is the status of one OCI Cache backup?
  - id: UpdateOciCacheBackup
    intent: Update an OCI Cache backup
    question: Can I rename an existing OCI Cache backup?
  - id: ChangeOciCacheBackupCompartment
    intent: Move an OCI Cache backup to another compartment
    question: Can I move an OCI Cache backup into a different compartment?
  - id: ExportOciCacheBackupToObjectStorage
    intent: Export an OCI Cache backup to Object Storage
    question: How do I export an OCI Cache backup to Object Storage?
  phrasing_ops: 7
  slug: oracle-ocicachebackup-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The ociCacheConfigSet API from Oracle — 4 operation(s) for ocicacheconfigset.
  name: Oracle Oci Cache Config Set API
  phrasing_intents:
  - id: ListOciCacheConfigSets
    intent: List OCI Cache Config Sets
    question: Which OCI Cache Config Sets exist in my compartment?
  - id: CreateOciCacheConfigSet
    intent: Create an OCI Cache Config Set
    question: How do I create a config set for a new OCI Cache cluster?
  - id: DeleteOciCacheConfigSet
    intent: Delete an OCI Cache Config Set
    question: How do I delete a cache config set I no longer use?
  - id: GetOciCacheConfigSet
    intent: Get an OCI Cache Config Set
    question: What configuration does a specific cache config set use?
  - id: UpdateOciCacheConfigSet
    intent: Update an OCI Cache Config Set
    question: Can I rename an existing cache config set?
  - id: ChangeOciCacheConfigSetCompartment
    intent: Move a cache config set to another compartment
    question: Can I move an OCI Cache Config Set into a different compartment?
  - id: ListAssociatedOciCacheClusters
    intent: List clusters using a cache config set
    question: Which OCI Cache clusters use a particular config set?
  phrasing_ops: 7
  slug: oracle-ocicacheconfigset-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The ociCacheDefaultConfigSet API from Oracle — 2 operation(s) for ocicachedefaultconfigset.
  name: Oracle Oci Cache Default Config Set API
  phrasing_intents:
  - id: ListOciCacheDefaultConfigSets
    intent: List OCI Cache default config sets
    question: What default config sets are available for OCI Cache clusters?
  - id: GetOciCacheDefaultConfigSet
    intent: Get an OCI Cache default config set
    question: How do I view one default config set for an OCI Cache cluster?
  phrasing_ops: 2
  slug: oracle-ocicachedefaultconfigset-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The ociCacheUser API from Oracle — 4 operation(s) for ocicacheuser.
  name: Oracle Oci Cache User API
  phrasing_intents:
  - id: ListOciCacheUsers
    intent: List OCI Cache users
    question: Which users are set up to authenticate to my OCI Cache clusters?
  - id: CreateOciCacheUser
    intent: Create an OCI Cache user
    question: How do I create a user that can authenticate to an OCI Cache cluster?
  - id: DeleteOciCacheUser
    intent: Delete an OCI Cache user
    question: Can I delete a cache user that is no longer needed?
  - id: GetOciCacheUser
    intent: Get an OCI Cache user
    question: What ACL and status does a specific OCI Cache user have?
  - id: UpdateOciCacheUser
    intent: Update an OCI Cache user
    question: Can I disable an existing OCI Cache user so it can't log in?
  - id: ChangeOciCacheUserCompartment
    intent: Move a cache user to another compartment
    question: Can I move an OCI Cache user to a different compartment?
  - id: ListAttachedRedisClusters
    intent: List Redis clusters a cache user can access
    question: Which Redis clusters is a given OCI Cache user attached to?
  phrasing_ops: 7
  slug: oracle-ocicacheuser-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The oda API from Oracle — 11 operation(s) for oda.
  name: Oracle Oda API
  phrasing_intents:
  - id: ListOdaInstances
    intent: List Digital Assistant instances in a compartment
    question: Which Digital Assistant instances exist in my compartment?
  - id: CreateOdaInstance
    intent: Create a Digital Assistant instance
    question: How do I create a new Digital Assistant instance?
  - id: DeleteOdaInstance
    intent: Delete a Digital Assistant instance
    question: How do I delete a Digital Assistant instance?
  - id: GetOdaInstance
    intent: Get a Digital Assistant instance
    question: What shape and state is my Digital Assistant instance in?
  - id: UpdateOdaInstance
    intent: Update a Digital Assistant instance
    question: How do I rename or retag an existing Digital Assistant instance?
  - id: ChangeOdaInstanceCompartment
    intent: Move an ODA instance to another compartment
    question: How do I move a Digital Assistant instance into a different compartment?
  - id: StartOdaInstance
    intent: Start an inactive Digital Assistant instance
    question: How do I reactivate a Digital Assistant instance that I stopped?
  - id: StopOdaInstance
    intent: Stop an active Digital Assistant instance
    question: How do I pause an active Digital Assistant instance?
  phrasing_ops: 17
  slug: oracle-oda-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The odapackage API from Oracle — 4 operation(s) for odapackage.
  name: Oracle Odapackage API
  phrasing_intents:
  - id: ListImportedPackages
    intent: List packages imported into an instance
    question: Which packages have I already imported into my Digital Assistant instance?
  - id: CreateImportedPackage
    intent: Import a package into an instance
    question: How do I import a package into a Digital Assistant instance?
  - id: DeleteImportedPackage
    intent: Delete an imported package from an instance
    question: How do I remove an imported package from a Digital Assistant instance?
  - id: GetImportedPackage
    intent: Get an imported package in an instance
    question: What are the details of a package I imported into an instance?
  - id: UpdateImportedPackage
    intent: Update an imported package in an instance
    question: How do I update an imported package with new parameter values?
  - id: GetPackage
    intent: Get a package's details and import instructions
    question: What does a package contain and how do I import it?
  - id: ListPackages
    intent: List packages available for import
    question: Which packages can I import into my instance?
  phrasing_ops: 7
  slug: oracle-odapackage-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The omhubNetworkAnchor API from Oracle — 2 operation(s) for omhubnetworkanchor.
  name: Oracle Omhub Network Anchor API
  phrasing_intents:
  - id: ListNetworkAnchors
    intent: List network anchors
    question: Which network anchors exist in my multicloud subscription?
  - id: GetNetworkAnchor
    intent: Get a network anchor
    question: What subnet and VCN does a network anchor use?
  phrasing_ops: 2
  slug: oracle-omhubnetworkanchor-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The omhubResourceAnchor API from Oracle — 2 operation(s) for omhubresourceanchor.
  name: Oracle Omhub Resource Anchor API
  phrasing_intents:
  - id: ListResourceAnchors
    intent: List resource anchors in a multicloud subscription
    question: Which resource anchors are registered in my multicloud subscription?
  - id: GetResourceAnchor
    intent: Get a resource anchor's details
    question: What state and compartment is a particular resource anchor in?
  phrasing_ops: 2
  slug: oracle-omhubresourceanchor-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The onboarding API from Oracle — 11 operation(s) for onboarding.
  name: Oracle Onboarding API
  phrasing_intents:
  - id: ListProfiles
    intent: List OS Management Hub registration profiles
    question: Which OS Management Hub registration profiles exist in my compartment?
  - id: CreateProfile
    intent: Create an OS Management Hub registration profile
    question: How do I create a registration profile that defines what content is applied when an instance registers?
  - id: DeleteProfile
    intent: Delete an OS Management Hub registration profile
    question: How do I remove a registration profile I no longer use?
  - id: GetProfile
    intent: Get an OS Management Hub registration profile
    question: What content does a specific registration profile define for new instances?
  - id: UpdateProfile
    intent: Update an OS Management Hub registration profile
    question: Can I rename an existing registration profile or change its description?
  - id: AttachLifecycleStageToProfile
    intent: Attach a lifecycle stage to a registration profile
    question: How do I attach a lifecycle stage to a registration profile so instances follow that stage?
  - id: AttachManagedInstanceGroupToProfile
    intent: Attach a managed instance group to a registration profile
    question: How do I attach a managed instance group to a registration profile so instances in it get the profile's content?
  - id: AttachManagementStationToProfile
    intent: Attach a management station to a registration profile
    question: How do I attach a management station to a registration profile so instances register with it?
  phrasing_ops: 14
  slug: oracle-onboarding-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The opaInstance API from Oracle — 7 operation(s) for opainstance.
  name: Oracle Opa Instance API
  phrasing_intents:
  - id: ListOpaInstances
    intent: List Process Automation instances
    question: Which Process Automation instances exist in my compartment?
  - id: CreateOpaInstance
    intent: Create a Process Automation instance
    question: How do I provision a new Process Automation instance?
  - id: DeleteOpaInstance
    intent: Delete a Process Automation instance
    question: How do I delete a Process Automation instance I no longer need?
  - id: GetOpaInstance
    intent: Get a Process Automation instance
    question: What shape and state is a given Process Automation instance in?
  - id: UpdateOpaInstance
    intent: Update a Process Automation instance
    question: How do I rename an existing Process Automation instance?
  - id: ChangeOpaInstanceCompartment
    intent: Move a Process Automation instance to another compartment
    question: How do I move an existing Process Automation instance into a different compartment?
  - id: ListWorkRequests
    intent: List work requests for automation instance
    question: What work requests have been run on my Process Automation instance?
  - id: CancelWorkRequest
    intent: Cancel a work request
    question: How do I cancel a long-running work request?
  phrasing_ops: 11
  slug: oracle-opainstance-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The opensearchCluster API from Oracle — 16 operation(s) for opensearchcluster.
  name: Oracle Opensearch Cluster API
  phrasing_intents:
  - id: ListOpensearchVersions
    intent: List supported OpenSearch versions
    question: Which OpenSearch versions can I create a cluster on?
  - id: ListOpensearchClusters
    intent: List OpenSearch clusters in a compartment
    question: Which OpenSearch clusters exist in my compartment?
  - id: CreateOpensearchCluster
    intent: Create an OpenSearch cluster
    question: How do I spin up a new OpenSearch cluster?
  - id: DeleteOpensearchCluster
    intent: Delete an OpenSearch cluster
    question: How do I delete an OpenSearch cluster?
  - id: GetOpensearchCluster
    intent: Get an OpenSearch cluster
    question: What are the details of one OpenSearch cluster?
  - id: UpdateOpensearchCluster
    intent: Update an OpenSearch cluster
    question: Can I rename an existing OpenSearch cluster?
  - id: BackupOpensearchCluster
    intent: Back up an OpenSearch cluster
    question: How do I back up an OpenSearch cluster?
  - id: ConfigureOutboundCluster
    intent: Configure outbound clusters for cross-cluster search
    question: How do I let an OpenSearch cluster query inbound clusters?
  phrasing_ops: 19
  slug: oracle-opensearchcluster-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The opensearchClusterBackup API from Oracle — 2 operation(s) for opensearchclusterbackup.
  name: Oracle Opensearch Cluster Backup API
  phrasing_intents:
  - id: ListOpensearchClusterBackups
    intent: List OpenSearch cluster backups
    question: Which OpenSearch cluster backups exist in my compartment?
  - id: DeleteOpensearchClusterBackup
    intent: Delete an OpenSearch cluster backup
    question: How do I delete an OpenSearch cluster backup?
  - id: GetOpensearchClusterBackup
    intent: Get an OpenSearch cluster backup
    question: How do I check the status of one OpenSearch cluster backup?
  - id: UpdateOpensearchClusterBackup
    intent: Rename or retag an OpenSearch backup
    question: Can I rename an OpenSearch cluster backup?
  phrasing_ops: 4
  slug: oracle-opensearchclusterbackup-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The opensearchClusterPipeline API from Oracle — 4 operation(s) for opensearchclusterpipeline.
  name: Oracle Opensearch Cluster Pipeline API
  phrasing_intents:
  - id: ListOpensearchClusterPipelines
    intent: List OpenSearch cluster pipelines
    question: Which OpenSearch cluster pipelines exist in my compartment?
  - id: CreateOpensearchClusterPipeline
    intent: Create an OpenSearch cluster pipeline
    question: How do I create an OpenSearch cluster pipeline with a data prepper config?
  - id: DeleteOpensearchClusterPipeline
    intent: Delete an OpenSearch cluster pipeline
    question: How do I delete an OpenSearch cluster pipeline I provisioned?
  - id: GetOpensearchClusterPipeline
    intent: Get an OpenSearch cluster pipeline
    question: What are the details of one OpenSearch cluster pipeline?
  - id: UpdateOpensearchClusterPipeline
    intent: Update an OpenSearch cluster pipeline
    question: Can I change the node count or memory of an existing OpenSearch cluster pipeline?
  - id: StartPipeline
    intent: Start an OpenSearch cluster pipeline
    question: How do I start an OpenSearch cluster pipeline that is stopped?
  - id: StopPipeline
    intent: Stop an OpenSearch cluster pipeline
    question: How do I stop an OpenSearch cluster pipeline that is running?
  phrasing_ops: 7
  slug: oracle-opensearchclusterpipeline-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The Operation resource represents an asynchronous task to be performed by back end services.
  name: Oracle Operation Resource API
  phrasing_intents:
  - id: resource_MSOperationResource_get_GET
    intent: Get a My Services operation
    question: How do I look up a single operation by its id?
  - id: resource_MSOperationResource_put_PUT
    intent: Update a My Services operation
    question: Can I change the name of an existing operation?
  phrasing_ops: 2
  slug: oracle-operationresource-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The operationsInsights API from Oracle — 156 operation(s) for operationsinsights.
  name: Oracle Operations Insights API
  slug: oracle-operationsinsights-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: Operation Resource Collection.
  name: Oracle Operations Resource API
  phrasing_intents:
  - id: resource_MSOperationsResource_get_GET
    intent: List asynchronous operations
    question: Which asynchronous operations have been run on my services?
  - id: resource_MSOperationsResource_post_POST
    intent: Send an asynchronous operation
    question: How do I start an asynchronous operation on a service?
  phrasing_ops: 2
  slug: oracle-operationsresource-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The operatorActions API from Oracle — 2 operation(s) for operatoractions.
  name: Oracle Operator Actions API
  phrasing_intents:
  - id: ListOperatorActions
    intent: List operator actions
    question: Which operator actions are available in my compartment?
  - id: GetOperatorAction
    intent: Get an operator action
    question: What does a specific operator action do?
  phrasing_ops: 2
  slug: oracle-operatoractions-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The operatorControl API from Oracle — 3 operation(s) for operatorcontrol.
  name: Oracle Operator Control API
  phrasing_intents:
  - id: ListOperatorControls
    intent: List operator controls in a compartment
    question: Which operator controls exist in my compartment?
  - id: CreateOperatorControl
    intent: Create an operator control
    question: How do I require approval for Oracle operator actions on my Exadata Cloud@Customer infrastructure?
  - id: DeleteOperatorControl
    intent: Delete an operator control
    question: How do I delete an operator control I no longer need?
  - id: GetOperatorControl
    intent: Get an operator control
    question: What are the settings of a particular operator control?
  - id: UpdateOperatorControl
    intent: Update an operator control
    question: How do I change who approves access requests under an operator control?
  - id: ChangeOperatorControlCompartment
    intent: Move an operator control to another compartment
    question: Can I move an operator control into a different compartment?
  phrasing_ops: 6
  slug: oracle-operatorcontrol-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The operatorControlAssignment API from Oracle — 3 operation(s) for operatorcontrolassignment.
  name: Oracle Operator Control Assignment API
  phrasing_intents:
  - id: ListOperatorControlAssignments
    intent: List operator control assignments
    question: Which resources are governed by operator controls in my compartment?
  - id: CreateOperatorControlAssignment
    intent: Assign an operator control to a resource
    question: How do I bring a resource under operator control for a set time?
  - id: DeleteOperatorControlAssignment
    intent: Unassign an operator control from a resource
    question: How do I take a resource out of operator control governance?
  - id: GetOperatorControlAssignment
    intent: Get an operator control assignment
    question: What are the details of one operator control assignment?
  - id: UpdateOperatorControlAssignment
    intent: Modify an operator control assignment
    question: Can I change the time window of an existing operator control assignment?
  - id: ChangeOperatorControlAssignmentCompartment
    intent: Move an operator control assignment to another compartment
    question: Can I move an operator control assignment to a different compartment?
  phrasing_ops: 6
  slug: oracle-operatorcontrolassignment-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The optimizer API from Oracle — 20 operation(s) for optimizer.
  name: Oracle Optimizer API
  phrasing_intents:
  - id: FilterResourceActions
    intent: Find resource actions for optimization
    question: Which resource actions does Cloud Advisor recommend?
  - id: ListCategories
    intent: List Cloud Advisor categories
    question: What categories of optimization does Cloud Advisor cover?
  - id: GetCategory
    intent: Get a Cloud Advisor category
    question: What does a specific Cloud Advisor category contain?
  - id: ListEnrollmentStatuses
    intent: List Cloud Advisor enrollment statuses
    question: Is Cloud Advisor enrolled in my tenancy, and what is its status?
  - id: GetEnrollmentStatus
    intent: Get a Cloud Advisor enrollment status
    question: What is the current enrollment status of my tenancy?
  - id: UpdateEnrollmentStatus
    intent: Enroll or unenroll Cloud Advisor
    question: How do I enroll Cloud Advisor for my tenancy?
  - id: ListHistories
    intent: List changes to recommendations
    question: When were recommendations implemented, dismissed or postponed?
  - id: ListProfileLevels
    intent: List profile levels
    question: What profile levels exist for Cloud Advisor?
  phrasing_ops: 26
  slug: oracle-optimizer-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The OracleDBAzureBlobContainer API from Oracle — 3 operation(s) for oracledbazureblobcontainer.
  name: Oracle DB Azure Blob Container API
  phrasing_intents:
  - id: ListOracleDbAzureBlobContainers
    intent: List Oracle DB Azure Blob Containers
    question: Which Oracle DB Azure Blob Containers exist in a compartment?
  - id: CreateOracleDbAzureBlobContainer
    intent: Create an Oracle DB Azure Blob Container
    question: How do I connect an Oracle Database to an Azure Blob Storage container?
  - id: DeleteOracleDbAzureBlobContainer
    intent: Delete an Oracle DB Azure Blob Container
    question: How do I remove an Oracle DB Azure Blob Container?
  - id: GetOracleDbAzureBlobContainer
    intent: Get an Oracle DB–associated Azure Blob Container
    question: How do I see the details of an Azure Blob Container linked to an Oracle Database?
  - id: UpdateOracleDbAzureBlobContainer
    intent: Update an Oracle DB Azure Blob Container
    question: Can I rename an existing Oracle DB Azure Blob Container?
  - id: ChangeOracleDbAzureBlobContainerCompartment
    intent: Move an Oracle DB Blob Container to another compartment
    question: Can I move an Azure Blob Container linked to Oracle Database into a different compartment?
  phrasing_ops: 6
  slug: oracle-oracledbazureblobcontainer-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The OracleDBAzureBlobMount API from Oracle — 3 operation(s) for oracledbazureblobmount.
  name: Oracle DB Azure Blob Mount API
  phrasing_intents:
  - id: ListOracleDbAzureBlobMounts
    intent: List Azure Blob mounts on Oracle DB
    question: Which Azure Blob mounts are attached to my Oracle DB Azure Connector?
  - id: CreateOracleDbAzureBlobMount
    intent: Mount an Azure Blob container on Oracle DB
    question: How do I mount an Azure Blob container onto an Oracle DB Azure Connector?
  - id: DeleteOracleDbAzureBlobMount
    intent: Unmount and delete an Azure Blob mount
    question: How do I unmount an Azure Blob mount from an Exadata VM cluster?
  - id: GetOracleDbAzureBlobMount
    intent: Get an Azure Blob mount
    question: What state is a specific Azure Blob mount in?
  - id: UpdateOracleDbAzureBlobMount
    intent: Update an Azure Blob mount
    question: Can I rename an existing Azure Blob mount?
  - id: ChangeOracleDbAzureBlobMountCompartment
    intent: Move an Azure Blob mount to another compartment
    question: Can I move an Azure Blob mount into a different compartment?
  phrasing_ops: 6
  slug: oracle-oracledbazureblobmount-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The OracleDBAzureConnector API from Oracle — 4 operation(s) for oracledbazureconnector.
  name: Oracle DB Azure Connector API
  phrasing_intents:
  - id: ListOracleDbAzureConnectors
    intent: List Azure connectors for Oracle DB clusters
    question: Which Azure Arc connectors exist for my Oracle Database clusters?
  - id: CreateOracleDbAzureConnector
    intent: Create an Azure connector for an Oracle DB cluster
    question: How do I connect an Oracle Database cluster to Azure with an Arc agent?
  - id: DeleteOracleDbAzureConnector
    intent: Delete an Azure connector for an Oracle DB cluster
    question: How do I disconnect an Oracle Database cluster from Azure by removing its connector?
  - id: GetOracleDbAzureConnector
    intent: Get an Azure connector for an Oracle DB cluster
    question: What Azure credentials does a specific Oracle DB Azure connector use?
  - id: PatchOracleDbAzureConnector
    intent: Patch the Azure Arc agent on an Oracle DB cluster
    question: Can I upgrade the Azure Arc agent on an Oracle Cloud VM cluster without recreating the connector?
  - id: UpdateOracleDbAzureConnector
    intent: Update an Azure connector for an Oracle DB cluster
    question: Can I rotate the Azure access token on an existing Oracle DB Azure connector?
  - id: ChangeOracleDbAzureConnectorCompartment
    intent: Move an Azure connector to another compartment
    question: How do I move an Oracle DB Azure connector into a different compartment?
  - id: RefreshOracleDbAzureConnector
    intent: Refresh an Azure connector for an Oracle DB cluster
    question: How do I force an Oracle DB Azure connector to re-read its Azure identity settings?
  phrasing_ops: 8
  slug: oracle-oracledbazureconnector-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The OracleDbAzureKey API from Oracle — 2 operation(s) for oracledbazurekey.
  name: Oracle Db Azure Key API
  phrasing_intents:
  - id: ListOracleDbAzureKeys
    intent: List Oracle DB Azure Vault keys
    question: Which Azure Vault keys are set up for my Oracle Database on Azure?
  - id: GetOracleDbAzureKey
    intent: Get an Oracle DB Azure Vault key
    question: What are the details of one Oracle DB Azure Vault key?
  phrasing_ops: 2
  slug: oracle-oracledbazurekey-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The OracleDbAzureVault API from Oracle — 5 operation(s) for oracledbazurevault.
  name: Oracle Db Azure Vault API
  phrasing_intents:
  - id: ListOracleDbAzureVaults
    intent: List Azure Vault resources for Oracle DB
    question: Which Azure Vault resources exist for my Oracle Database on Azure?
  - id: CreateOracleDbAzureVault
    intent: Create an Azure Vault for Oracle DB
    question: How do I create an Azure Vault resource for my Oracle Database on Azure?
  - id: DeleteOracleDbAzureVault
    intent: Delete an Azure Vault for Oracle DB
    question: How do I delete an Oracle DB Azure Vault resource?
  - id: GetOracleDbAzureVault
    intent: Get an Azure Vault for Oracle DB
    question: What are the details of one Oracle DB Azure Vault resource?
  - id: UpdateOracleDbAzureVault
    intent: Update an Azure Vault for Oracle DB
    question: Can I change the display name or location of an existing Oracle DB Azure Vault?
  - id: ChangeOracleDbAzureVaultCompartment
    intent: Move an Azure Vault to another compartment
    question: Can I move an Oracle DB Azure Vault into a different compartment?
  - id: RefreshOracleDbAzureVault
    intent: Refresh an Oracle DB per Azure Vault
    question: How do I refresh the Oracle DB Azure Vault for an Exadata VM cluster?
  - id: ReplicateOracleDbAzureVault
    intent: Replicate an Azure Vault to another region
    question: Can I replicate an Oracle DB Azure Vault to a target region?
  phrasing_ops: 8
  slug: oracle-oracledbazurevault-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The OracleDbAzureVaultAssociation API from Oracle — 4 operation(s) for oracledbazurevaultassociation.
  name: Oracle Db Azure Vault Association API
  phrasing_intents:
  - id: ListOracleDbAzureVaultAssociations
    intent: List Oracle DB Azure Vault associations
    question: Which Oracle Database Azure Vault associations exist in my compartment?
  - id: CreateOracleDbAzureVaultAssociation
    intent: Associate an Azure Vault with an Oracle DB connector
    question: How do I connect an Azure Key Vault to an Oracle Database Azure Connector?
  - id: DeleteOracleDbAzureVaultAssociation
    intent: Delete an Oracle DB Azure Vault association
    question: How do I remove an Oracle DB Azure Vault association?
  - id: GetOracleDbAzureVaultAssociation
    intent: Get an Oracle DB to Azure Key Vault association
    question: Which Azure Key Vault is my Oracle Database service associated with?
  - id: UpdateOracleDbAzureVaultAssociation
    intent: Update an Oracle DB Azure Vault association
    question: Can I rename an existing Oracle DB Azure Vault association?
  - id: CascadingDeleteOracleDbAzureVaultAssociation
    intent: Cascade delete an Azure Vault association
    question: Can I cascade delete an Oracle DB Azure Vault association along with its dependent resources?
  - id: ChangeOracleDbAzureVaultAssociationCompartment
    intent: Move an Azure Vault association to another compartment
    question: How do I move an Oracle DB Azure Vault association into a different compartment?
  phrasing_ops: 7
  slug: oracle-oracledbazurevaultassociation-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The orders API from Oracle — 2 operation(s) for orders.
  name: Oracle Orders API
  phrasing_intents:
  - id: GetOrder
    intent: Get an order and its subscription
    question: How do I look up an order by its activation token?
  - id: ActivateOrder
    intent: Activate an order for a compartment
    question: How do I activate an order so the tenant can start using the subscription?
  phrasing_ops: 2
  slug: oracle-orders-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The organization API from Oracle — 9 operation(s) for organization.
  name: Oracle Organization API
  phrasing_intents:
  - id: CreateChildTenancy
    intent: Create a child tenancy in an organization
    question: How do I create a new child tenancy under my organization?
  - id: DeleteOrganizationTenancy
    intent: Terminate a child tenancy
    question: How do I terminate a child tenancy that is no longer needed?
  - id: ApproveOrganizationTenancyForTransfer
    intent: Approve a child tenancy for transfer
    question: How do I approve a child tenancy so it can be transferred?
  - id: RestoreOrganizationTenancy
    intent: Restore a terminated child tenancy
    question: How do I restore a child tenancy that was terminated?
  - id: UnapproveOrganizationTenancyForTransfer
    intent: Cancel a child tenancy's transfer approval
    question: How do I cancel the transfer approval on a child tenancy?
  - id: ListOrganizations
    intent: List organizations the caller belongs to
    question: Which organizations is my user associated with?
  - id: GetOrganization
    intent: Get information about an organization
    question: What details are stored for one organization?
  - id: UpdateOrganization
    intent: Assign a default subscription to an organization
    question: How do I assign a default Universal Credits Model subscription to an organization?
  phrasing_ops: 10
  slug: oracle-organization-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The organizationSubscription API from Oracle — 1 operation(s) for organizationsubscription.
  name: Oracle Organization Subscription API
  phrasing_intents:
  - id: ListOrganizationSubscriptions
    intent: List organization subscriptions
    question: Which subscriptions belong to my organization?
  phrasing_ops: 1
  slug: oracle-organizationsubscription-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The partner API from Oracle — 3 operation(s) for partner.
  name: Oracle Partner API
  phrasing_intents:
  - id: ListPartners
    intent: List partners in a compartment
    question: Which partner teams are set up in my compartment?
  - id: CreatePartner
    intent: Create a partner team
    question: How do I add a new partner team that can request access?
  - id: DeletePartner
    intent: Delete a partner team
    question: How do I remove a partner team that is no longer needed?
  - id: GetPartner
    intent: Get a partner team
    question: What are the settings of one partner team?
  - id: UpdatePartner
    intent: Update a partner team
    question: How do I change the ops queue or phonebook of an existing partner?
  - id: ChangePartnerCompartment
    intent: Move a partner team to another compartment
    question: How do I move a partner team into a different compartment?
  phrasing_ops: 6
  slug: oracle-partner-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The PartnerIntegeration API from Oracle — 6 operation(s) for partnerintegeration.
  name: Oracle Partner Integeration API
  phrasing_intents:
  - id: ListPartners
    intent: List marketplace partner publishers
    question: Which publishers are listed in a compartment for the Oracle Cloud Marketplace?
  - id: SubmitSubscriptionUsageBatch
    intent: Submit a CSV batch of usage records
    question: How do I submit a batch of usage records for my marketplace offers?
  - id: SubmitSubscriptionUsageRecords
    intent: Submit usage records for marketplace offers
    question: Can I submit usage records for my marketplace offers in a single request?
  - id: ListingSubscriptions
    intent: Get subscription summaries for a listing
    question: What subscriptions exist for a particular marketplace listing?
  - id: ResolveSubscription
    intent: Resolve a JWT token to a subscription
    question: How do I activate a subscription from a JWT token?
  - id: ActivateSubscription
    intent: Activate a subscription
    question: How do I activate a subscription once it is resolved?
  phrasing_ops: 6
  slug: oracle-partnerintegeration-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The perfhub API from Oracle — 1 operation(s) for perfhub.
  name: Oracle Perfhub API
  phrasing_intents:
  - id: ModifySnapshotSettings
    intent: Change a database's snapshot settings
    question: How do I change how often a database takes snapshots?
  phrasing_ops: 1
  slug: oracle-perfhub-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The plugin API from Oracle — 2 operation(s) for plugin.
  name: Oracle Plugin API
  phrasing_intents:
  - id: ListInstanceAgentPlugins
    intent: List plugins on an instance agent
    question: Which Oracle Cloud Agent plugins are installed on my compute instance?
  - id: GetInstanceAgentPlugin
    intent: Get one plugin on an instance agent
    question: What version and status does a specific plugin on my instance agent have?
  phrasing_ops: 2
  slug: oracle-plugin-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The postgresql API from Oracle — 26 operation(s) for postgresql.
  name: Oracle Postgresql API
  phrasing_intents:
  - id: ListBackups
    intent: List backups in a compartment
    question: Which backups exist in my compartment?
  - id: CreateBackup
    intent: Create a backup of a database system
    question: How do I back up a PostgreSQL database system?
  - id: DeleteBackup
    intent: Delete a backup
    question: How do I delete a backup I no longer need?
  - id: GetBackup
    intent: Get a backup
    question: What state is a specific backup in?
  - id: UpdateBackup
    intent: Update a backup's description or retention
    question: Can I change the description of an existing backup?
  - id: ChangeBackupCompartment
    intent: Move a backup to another compartment
    question: Can I move a backup into a different compartment?
  - id: BackupCopy
    intent: Copy a backup to remote regions
    question: How do I copy a backup to another region?
  - id: ListConfigurations
    intent: List database configurations
    question: What PostgreSQL configurations are available in my compartment?
  phrasing_ops: 36
  slug: oracle-postgresql-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The privateServiceAccess API from Oracle — 8 operation(s) for privateserviceaccess.
  name: Oracle Private Service Access API
  phrasing_intents:
  - id: ListPrivateServiceAccesses
    intent: List private service access endpoints
    question: Which private service access endpoints exist in my compartment?
  - id: CreatePrivateServiceAccess
    intent: Create a private service access endpoint
    question: How do I create a private service access endpoint for a service in a VCN subnet?
  - id: DeletePrivateServiceAccess
    intent: Delete a private service access endpoint
    question: How do I delete a private service access endpoint I no longer need?
  - id: GetPrivateServiceAccess
    intent: Get a private service access endpoint
    question: What are the details of one private service access endpoint?
  - id: UpdatePrivateServiceAccess
    intent: Update a private service access endpoint
    question: Can I change the display name or description of an existing private service access endpoint?
  - id: ChangePrivateServiceAccessCompartment
    intent: Move a private service access endpoint to a compartment
    question: How do I move a Private Service Access endpoint to another compartment in my tenancy?
  - id: ListPsaServices
    intent: List services available for private service access
    question: Which OCI services can I access through private service access?
  - id: ListPsaWorkRequests
    intent: List private service access work requests
    question: What private service access work requests are running in my compartment?
  phrasing_ops: 12
  slug: oracle-privateserviceaccess-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The privilegedApiControl API from Oracle — 3 operation(s) for privilegedapicontrol.
  name: Oracle Privileged API Control API
  phrasing_intents:
  - id: ListPrivilegedApiControls
    intent: List privileged API controls
    question: Which privileged API controls are set up to govern sensitive operator actions?
  - id: CreatePrivilegedApiControl
    intent: Create a privileged API control
    question: How do I require approval for a privileged API call on a resource?
  - id: DeletePrivilegedApiControl
    intent: Delete a privileged API control
    question: How do I remove a privileged API control?
  - id: GetPrivilegedApiControl
    intent: Get a privileged API control
    question: What operations and resources does a particular privileged API control cover?
  - id: UpdatePrivilegedApiControl
    intent: Update a privileged API control
    question: Can I change the notification topic on an existing privileged API control?
  - id: ChangePrivilegedApiControlCompartment
    intent: Move a privileged API control to another compartment
    question: Can I move a privileged API control into a different compartment?
  phrasing_ops: 6
  slug: oracle-privilegedapicontrol-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The privilegedApiRequests API from Oracle — 6 operation(s) for privilegedapirequests.
  name: Oracle Privileged API Requests API
  phrasing_intents:
  - id: ListPrivilegedApiRequests
    intent: List privileged API access requests
    question: Which privileged API access requests have been raised in my compartment?
  - id: CreatePrivilegedApiRequest
    intent: Request privileged API access
    question: How do I request approval to call a privileged API on a resource?
  - id: GetPrivilegedApiRequest
    intent: Get a privileged API access request
    question: What are the details of a specific privileged API request?
  - id: ApprovePrivilegedApiRequest
    intent: Approve a privileged API access request
    question: How do I approve a privileged API request so the user can call the API?
  - id: ClosePrivilegedApiRequest
    intent: Close a privileged API access request
    question: How do I close a privileged API request that was raised by mistake?
  - id: RejectPrivilegedApiRequest
    intent: Reject a privileged API access request
    question: How do I turn down a privileged API request?
  - id: RevokePrivilegedApiRequest
    intent: Revoke an approved privileged API request
    question: How do I revoke a privileged API request that was already approved?
  phrasing_ops: 7
  slug: oracle-privilegedapirequests-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The privilegedApiWorkRequest API from Oracle — 4 operation(s) for privilegedapiworkrequest.
  name: Oracle Privileged API Work Request API
  phrasing_intents:
  - id: ListWorkRequests
    intent: List work requests in a compartment
    question: Which asynchronous work requests are running in my compartment?
  - id: CancelWorkRequest
    intent: Cancel a work request
    question: Can I cancel a work request that is still in progress?
  - id: GetWorkRequest
    intent: Get a work request's status
    question: Has my long-running work request finished yet?
  - id: ListWorkRequestErrors
    intent: List errors for a work request
    question: What errors did a work request fail with?
  - id: ListWorkRequestLogs
    intent: List logs for a work request
    question: Can I read the log output of a work request?
  phrasing_ops: 5
  slug: oracle-privilegedapiworkrequest-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: Purchase Entitlement Resource.
  name: Oracle Purchase Entitlement Resource API
  phrasing_intents:
  - id: resource_MSPurchaseEntitlementResource_get_GET
    intent: Get a purchase entitlement
    question: How do I look up one purchase entitlement by ID?
  phrasing_ops: 1
  slug: oracle-purchaseentitlementresource-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: Purchase Entitlement Resource Collection.
  name: Oracle Purchase Entitlements Resource API
  phrasing_intents:
  - id: resource_MSPurchaseEntitlementsResource_get_GET
    intent: List purchase entitlements
    question: Which services have I been granted entitlements for?
  phrasing_ops: 1
  slug: oracle-purchaseentitlementsresource-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The query API from Oracle — 2 operation(s) for query.
  name: Oracle Query API
  phrasing_intents:
  - id: Query
    intent: Run an Application Performance Monitoring trace query
    question: How do I find traces or spans that started within a time window?
  - id: ListQuickPicks
    intent: List predefined Application Performance Monitoring queries
    question: What quick queries are available to run in Application Performance Monitoring?
  phrasing_ops: 2
  slug: oracle-query-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The queue API from Oracle — 6 operation(s) for queue.
  name: Oracle Queue API
  phrasing_intents:
  - id: ListChannels
    intent: List non-empty channels in a queue
    question: Which channels in my queue currently have messages?
  - id: GetMessages
    intent: Consume messages from a queue
    question: How do I read messages off a queue?
  - id: PutMessages
    intent: Put messages into a queue
    question: How do I send messages into a queue?
  - id: DeleteMessages
    intent: Delete several messages from a queue
    question: How do I remove multiple messages from a queue at once?
  - id: UpdateMessages
    intent: Update several messages in a queue
    question: How do I change the attributes of many messages in a queue?
  - id: DeleteMessage
    intent: Delete one message from a queue
    question: How do I remove a single message from a queue?
  - id: UpdateMessage
    intent: Change a message's visibility
    question: How do I make a message invisible to other consumers for a while?
  - id: GetStats
    intent: Get queue statistics
    question: What are the current statistics for my queue and its dead letter queue?
  phrasing_ops: 8
  slug: oracle-queue-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The queueAdmin API from Oracle — 10 operation(s) for queueadmin.
  name: Oracle Queue Admin API
  phrasing_intents:
  - id: ListConsumerGroups
    intent: List consumer groups on a queue
    question: Which consumer groups exist on a queue?
  - id: CreateConsumerGroup
    intent: Create a consumer group on a queue
    question: How do I create a consumer group that filters messages on a queue?
  - id: DeleteConsumerGroup
    intent: Delete a consumer group
    question: How do I delete a consumer group I no longer need?
  - id: GetConsumerGroup
    intent: Get a consumer group
    question: What filter and delivery limit does a consumer group use?
  - id: UpdateConsumerGroup
    intent: Update a consumer group
    question: Can I change the filter on an existing consumer group?
  - id: ListQueues
    intent: List queues in a compartment
    question: Which queues exist in my compartment?
  - id: CreateQueue
    intent: Create a queue
    question: How do I create a queue with a retention period for messages?
  - id: DeleteQueue
    intent: Delete a message queue
    question: How do I delete a provisioned message queue?
  phrasing_ops: 16
  slug: oracle-queueadmin-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The quotas API from Oracle — 4 operation(s) for quotas.
  name: Oracle Quotas API
  phrasing_intents:
  - id: ListQuotas
    intent: List resource quotas in a compartment
    question: What resource quotas are set in my compartment?
  - id: CreateQuota
    intent: Create a resource quota
    question: How do I cap how many resources a compartment can use?
  - id: DeleteQuota
    intent: Delete a resource quota
    question: How do I remove a quota I no longer need?
  - id: GetQuota
    intent: Get a resource quota
    question: What statements does a specific quota contain?
  - id: UpdateQuota
    intent: Update a resource quota
    question: How do I change the statements on an existing quota?
  - id: AddQuotaLock
    intent: Lock a resource quota
    question: How do I prevent anyone from changing a quota?
  - id: RemoveQuotaLock
    intent: Remove a lock from a resource quota
    question: How do I unlock a quota so it can be changed again?
  phrasing_ops: 7
  slug: oracle-quotas-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The recipientInvitation API from Oracle — 4 operation(s) for recipientinvitation.
  name: Oracle Recipient Invitation API
  phrasing_intents:
  - id: ListRecipientInvitations
    intent: List recipient invitations
    question: Which tenancies have sent recipient invitations to my organization?
  - id: GetRecipientInvitation
    intent: Get a recipient invitation
    question: What are the details of one recipient invitation?
  - id: UpdateRecipientInvitation
    intent: Update a recipient invitation
    question: Can I rename a recipient invitation?
  - id: AcceptRecipientInvitation
    intent: Accept a recipient invitation
    question: How do I accept an invitation to join a tenancy?
  - id: IgnoreRecipientInvitation
    intent: Ignore a recipient invitation
    question: Can I ignore an invitation without accepting it?
  phrasing_ops: 5
  slug: oracle-recipientinvitation-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The redirect API from Oracle — 3 operation(s) for redirect.
  name: Oracle Redirect API
  phrasing_intents:
  - id: ListHttpRedirects
    intent: List HTTP redirects on the WAF edge
    question: Which HTTP redirects are configured on my Web Application Acceleration and Security Services edge?
  - id: CreateHttpRedirect
    intent: Create an HTTP redirect on the WAF edge
    question: How do I redirect traffic from one domain to another on the WAF edge?
  - id: DeleteHttpRedirect
    intent: Delete an HTTP redirect
    question: How do I remove a redirect from the WAF edge?
  - id: GetHttpRedirect
    intent: Get an HTTP redirect
    question: What target and response code does a specific redirect use?
  - id: UpdateHttpRedirect
    intent: Update an HTTP redirect
    question: Can I change the target of an existing redirect?
  - id: ChangeHttpRedirectCompartment
    intent: Move an HTTP redirect to another compartment
    question: Can I move a redirect into a different compartment?
  phrasing_ops: 6
  slug: oracle-redirect-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The redisCluster API from Oracle — 11 operation(s) for rediscluster.
  name: Oracle Redis Cluster API
  phrasing_intents:
  - id: ListRedisClusters
    intent: List OCI Cache Redis clusters
    question: Which Redis clusters exist in my compartment?
  - id: CreateRedisCluster
    intent: Create a Redis cluster
    question: How do I create a Redis cluster with a given number of nodes and memory?
  - id: DeleteRedisCluster
    intent: Delete a Redis cluster
    question: How do I delete a Redis cluster?
  - id: GetRedisCluster
    intent: Get a Redis cluster
    question: What are the details of one Redis cluster?
  - id: UpdateRedisCluster
    intent: Update a Cache for Redis cluster
    question: How do I change the display name of a Redis cluster?
  - id: AttachOciCacheUsers
    intent: Attach OCI Cache users to a Redis cluster
    question: How do I attach existing OCI Cache users to a Redis cluster?
  - id: ChangeRedisClusterCompartment
    intent: Move a Redis cluster to another compartment
    question: How do I move a Redis cluster into a different compartment?
  - id: DetachOciCacheUsers
    intent: Detach OCI Cache users from a Redis cluster
    question: How do I revoke access for users on a Redis cluster?
  phrasing_ops: 15
  slug: oracle-rediscluster-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The redisIdentity API from Oracle — 1 operation(s) for redisidentity.
  name: Oracle Redis Identity API
  phrasing_intents:
  - id: CreateIdentityToken
    intent: Get a Redis cluster identity token
    question: How do I sign in to a Redis cluster as a specific user?
  phrasing_ops: 1
  slug: oracle-redisidentity-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The refreshActivity API from Oracle — 3 operation(s) for refreshactivity.
  name: Oracle Refresh Activity API
  phrasing_intents:
  - id: ListRefreshActivities
    intent: List refresh activities for a Fusion environment
    question: What refresh activities are scheduled for my Fusion environment?
  - id: CreateRefreshActivity
    intent: Schedule a refresh from a source environment
    question: How do I schedule a refresh of a Fusion environment from a source environment?
  - id: DeleteRefreshActivity
    intent: Cancel a scheduled refresh
    question: How do I cancel a refresh activity I scheduled?
  - id: GetRefreshActivity
    intent: Get a refresh activity
    question: What are the details of a specific refresh activity?
  - id: UpdateRefreshActivity
    intent: Change a scheduled refresh's start time
    question: Can I reschedule a refresh activity that is already scheduled?
  - id: ListTimeAvailableForRefreshes
    intent: List refresh windows for a Fusion environment
    question: When are the refresh windows available for my Fusion environment?
  phrasing_ops: 6
  slug: oracle-refreshactivity-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The replicas API from Oracle — 2 operation(s) for replicas.
  name: Oracle Replicas API
  phrasing_intents:
  - id: ListReplicas
    intent: List read replicas
    question: Which read replicas exist in my MySQL DB System?
  - id: CreateReplica
    intent: Create a read replica
    question: How do I create a read replica of my MySQL DB System?
  - id: DeleteReplica
    intent: Delete a read replica
    question: How do I delete a read replica?
  - id: GetReplica
    intent: Get a read replica
    question: What are the details of one read replica?
  - id: UpdateReplica
    intent: Update a read replica
    question: How do I rename or retag an existing read replica?
  phrasing_ops: 5
  slug: oracle-replicas-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The reportingManagedInstance API from Oracle — 3 operation(s) for reportingmanagedinstance.
  name: Oracle Reporting Managed Instance API
  phrasing_intents:
  - id: SummarizeManagedInstanceAnalytics
    intent: Get metrics for managed instances
    question: Which managed instances have the most security updates available?
  - id: GetManagedInstanceAnalyticContent
    intent: Download a managed instance report
    question: Can I export all managed instances with security updates available as CSV?
  - id: GetManagedInstanceContent
    intent: Download a vulnerability report for one instance
    question: Can I get the errata report for one managed instance in JSON?
  phrasing_ops: 3
  slug: oracle-reportingmanagedinstance-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The resourceAnalyticsInstance API from Oracle — 9 operation(s) for resourceanalyticsinstance.
  name: Oracle Resource Analytics Instance API
  phrasing_intents:
  - id: ListResourceAnalyticsInstances
    intent: List Resource Analytics instances
    question: Which Resource Analytics instances exist in my compartment?
  - id: CreateResourceAnalyticsInstance
    intent: Create a Resource Analytics instance
    question: How do I create a Resource Analytics instance for my analytics workloads?
  - id: DeleteResourceAnalyticsInstance
    intent: Delete a Resource Analytics instance
    question: How do I delete a Resource Analytics instance I no longer use?
  - id: GetResourceAnalyticsInstance
    intent: Get a Resource Analytics instance
    question: What are the details of one Resource Analytics instance?
  - id: UpdateResourceAnalyticsInstance
    intent: Update a Resource Analytics instance
    question: Can I rename or retag an existing Resource Analytics instance?
  - id: ChangeResourceAnalyticsInstanceCompartment
    intent: Move a Resource Analytics instance to another compartment
    question: Can I move a Resource Analytics instance into a different compartment?
  - id: ResourceAnalyticsInstanceDisableOac
    intent: Disable the Oracle Analytics Cloud attachment on an instance
    question: How do I detach Oracle Analytics Cloud from a Resource Analytics instance?
  - id: ResourceAnalyticsInstanceEnableOac
    intent: Attach Oracle Analytics Cloud to an instance
    question: How do I connect Oracle Analytics Cloud to a Resource Analytics instance?
  phrasing_ops: 13
  slug: oracle-resourceanalyticsinstance-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The resources API from Oracle — 2 operation(s) for resources.
  name: Oracle Resources API
  phrasing_intents:
  - id: ListResources
    intent: Get resource details for a service
    question: What are the resource details for a service in a compartment?
  - id: ListResourceQuota
    intent: Get resource quota for a service
    question: What is the resource quota for a service in a compartment?
  phrasing_ops: 2
  slug: oracle-resources-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The ResourceSearch API from Oracle — 3 operation(s) for resourcesearch.
  name: Oracle Resource Search API
  phrasing_intents:
  - id: ListResourceTypes
    intent: List resource types available for querying
    question: Which resource types can I search for in my tenancy?
  - id: GetResourceType
    intent: Get a resource type definition
    question: What attributes does a given resource type have?
  - id: SearchResources
    intent: Find resources matching criteria across compartments
    question: How do I find resources across all my compartments that match a name?
  phrasing_ops: 3
  slug: oracle-resourcesearch-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The rewards API from Oracle — 4 operation(s) for rewards.
  name: Oracle Rewards API
  phrasing_intents:
  - id: ListProducts
    intent: List products and usage for a reward period
    question: Which products and their usage details are available for a given reward period?
  - id: DeleteRedeemableUser
    intent: Remove redeemable users by email
    question: How do I stop a specific email from redeeming rewards?
  - id: ListRedeemableUsers
    intent: List users who can redeem rewards
    question: Who is eligible to redeem rewards for my subscription?
  - id: CreateRedeemableUser
    intent: Add users who can redeem rewards
    question: How do I add new users so they can redeem rewards?
  - id: ListRedemptions
    intent: List reward redemptions
    question: Which rewards have been redeemed and when?
  - id: ListRewards
    intent: List rewards for a subscription
    question: What rewards are available for my subscription?
  phrasing_ops: 6
  slug: oracle-rewards-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The roverCluster API from Oracle — 4 operation(s) for rovercluster.
  name: Oracle Rover Cluster API
  phrasing_intents:
  - id: ListRoverClusters
    intent: List Rover clusters in a compartment
    question: Which Rover clusters are in my compartment?
  - id: CreateRoverCluster
    intent: Create a Rover cluster
    question: How do I order a Rover cluster for my data workloads?
  - id: DeleteRoverCluster
    intent: Delete a Rover cluster
    question: How do I cancel a Rover cluster order before it ships?
  - id: GetRoverCluster
    intent: Get a Rover cluster
    question: What is the status of a Rover cluster I ordered?
  - id: UpdateRoverCluster
    intent: Update a Rover cluster
    question: Can I change the shipping address on a Rover cluster after ordering?
  - id: ChangeRoverClusterCompartment
    intent: Move a Rover cluster to another compartment
    question: Can I move a Rover cluster into a different compartment?
  - id: GetRoverClusterCertificate
    intent: Get a Rover cluster's certificate
    question: Where do I get the certificate for a Rover cluster?
  phrasing_ops: 7
  slug: oracle-rovercluster-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The roverEntitlement API from Oracle — 3 operation(s) for roverentitlement.
  name: Oracle Rover Entitlement API
  phrasing_intents:
  - id: ListRoverEntitlements
    intent: List Rover device entitlements
    question: Which Rover devices have entitlements in my compartment?
  - id: CreateRoverEntitlement
    intent: Request a Rover device entitlement
    question: How do I request access to a Rover appliance for my data?
  - id: DeleteRoverEntitlement
    intent: Delete a Rover entitlement
    question: Can I revoke a Rover device entitlement?
  - id: GetRoverEntitlement
    intent: Get a Rover entitlement
    question: What are the details of a specific Rover entitlement?
  - id: UpdateRoverEntitlement
    intent: Update a Rover node or cluster entitlement
    question: Can I change the requestor name or email on a Rover entitlement?
  - id: ChangeRoverEntitlementCompartment
    intent: Move a Rover entitlement to another compartment
    question: Can I move a Rover entitlement into a different compartment?
  phrasing_ops: 6
  slug: oracle-roverentitlement-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The roverNode API from Oracle — 7 operation(s) for rovernode.
  name: Oracle Rover Node API
  phrasing_intents:
  - id: ListRoverNodes
    intent: List Rover Nodes in a compartment
    question: Which Rover Nodes are in my compartment?
  - id: CreateRoverNode
    intent: Order a Rover Node
    question: How do I order a Rover Node for my data import?
  - id: DeleteRoverNode
    intent: Delete a Rover Node
    question: How do I delete a Rover Node I no longer need?
  - id: GetRoverNode
    intent: Get a Rover Node
    question: What is the shape and lifecycle state of a Rover Node?
  - id: UpdateRoverNode
    intent: Update a Rover Node
    question: How do I change the shipping preference on a Rover Node?
  - id: ChangeRoverNodeCompartment
    intent: Move a Rover Node to another compartment
    question: How do I move a Rover Node into a different compartment?
  - id: RoverNodeActionSetKey
    intent: Set a Rover Node's resource principal public key
    question: How do I set the resource principal public key on a Rover Node?
  - id: GetRoverNodeCertificate
    intent: Get a Rover Node's certificate
    question: Where do I get the certificate for a Rover Node?
  phrasing_ops: 10
  slug: oracle-rovernode-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The s3ObjectStorage API from Oracle — 3 operation(s) for s3objectstorage.
  name: Oracle S3 Object Storage API
  phrasing_intents:
  - id: GetService
    intent: List my object storage buckets
    question: Which object storage buckets do I own?
  - id: DeleteBucket
    intent: Delete an object storage bucket
    question: How do I delete a bucket I no longer need?
  - id: ListObjects
    intent: List the objects in a bucket
    question: How do I list the files stored in one of my buckets?
  - id: HeadBucket
    intent: Check a bucket exists and is accessible
    question: How do I verify a bucket exists before uploading files to it?
  - id: PutBucket
    intent: Create an object storage bucket
    question: How do I create a new bucket for storing files?
  - id: DeleteBucketTagging
    intent: Remove all tags from a bucket
    question: How do I clear every tag off a bucket?
  - id: GetBucketTagging
    intent: Get the tags on a bucket
    question: Which tags are applied to one of my buckets?
  - id: PutBucketTagging
    intent: Add tags to a bucket
    question: How do I tag a bucket for cost tracking or classification?
  phrasing_ops: 8
  slug: oracle-s3objectstorage-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The schedule API from Oracle — 10 operation(s) for schedule.
  name: Oracle Schedule API
  phrasing_intents:
  - id: ListSchedules
    intent: List resource schedules
    question: Which schedules are running in my compartment?
  - id: CreateSchedule
    intent: Create a recurring schedule
    question: How do I schedule a recurring action on a set of resources?
  - id: ListResourceTypes
    intent: List resource types a schedule can target
    question: What kinds of resources can a schedule act on?
  - id: DeleteSchedule
    intent: Delete a schedule
    question: How do I permanently remove a schedule?
  - id: GetSchedule
    intent: Get a schedule's details
    question: What action and recurrence does a particular schedule run?
  - id: UpdateSchedule
    intent: Update a schedule
    question: Can I change the action or recurrence of an existing schedule?
  - id: ActivateSchedule
    intent: Activate a schedule
    question: How do I turn a paused schedule back on?
  - id: ChangeScheduleCompartment
    intent: Move a schedule to another compartment
    question: Can I move a schedule into a different compartment?
  phrasing_ops: 14
  slug: oracle-schedule-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The scheduledActivity API from Oracle — 2 operation(s) for scheduledactivity.
  name: Oracle Scheduled Activity API
  phrasing_intents:
  - id: ListScheduledActivities
    intent: List scheduled activities in a Fusion environment
    question: Which scheduled activities are running in my Fusion environment?
  - id: GetScheduledActivity
    intent: Get a scheduled activity
    question: What are the details of one scheduled activity?
  phrasing_ops: 2
  slug: oracle-scheduledactivity-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The sddc API from Oracle — 13 operation(s) for sddc.
  name: Oracle Sddc API
  phrasing_intents:
  - id: ListSddcs
    intent: List VMware software-defined data centers
    question: Which Oracle Cloud VMware Solution SDDCs exist in my compartment?
  - id: CreateSddc
    intent: Create an SDDC
    question: How do I provision a new Oracle Cloud VMware Solution SDDC?
  - id: DeleteSddc
    intent: Delete an SDDC
    question: How do I tear down an SDDC and its resources?
  - id: GetSddc
    intent: Get an SDDC's details
    question: What are the details of a particular SDDC?
  - id: UpdateSddc
    intent: Update an SDDC's display name or VLANs
    question: Can I rename an existing SDDC?
  - id: AcknowledgeSddcLicenseReplacement
    intent: Acknowledge an SDDC license replacement
    question: How do I acknowledge a replacement of SDDC licenses?
  - id: CancelDowngradeHcx
    intent: Cancel an SDDC's pending HCX downgrade
    question: Can I stop an SDDC from downgrading from HCX Enterprise to HCX Advanced?
  - id: ChangeSddcCompartment
    intent: Move an SDDC to another compartment
    question: How do I move an SDDC into a different compartment?
  phrasing_ops: 16
  slug: oracle-sddc-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: Use this API to retrieve secrets and secret versions from vaults.
  name: Oracle Secrets API
  phrasing_intents:
  - id: GetSecretBundleByName
    intent: Get a secret bundle by name and vault
    question: How do I fetch a secret bundle when I know its name and the vault it lives in?
  - id: GetSecretBundle
    intent: Get a secret bundle by ID
    question: How do I fetch a secret bundle when I only have its OCID?
  - id: ListSecretBundleVersions
    intent: List all versions of a secret bundle
    question: Which versions exist for a given secret bundle?
  phrasing_ops: 3
  slug: oracle-secrets-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The securityAttribute API from Oracle — 12 operation(s) for securityattribute.
  name: Oracle Security Attribute API
  phrasing_intents:
  - id: ListSecurityAttributeNamespaces
    intent: List security attribute namespaces
    question: Which security attribute namespaces exist in my tenancy?
  - id: CreateSecurityAttributeNamespace
    intent: Create a security attribute namespace
    question: How do I create a security attribute namespace to group my security attributes?
  - id: DeleteSecurityAttributeNamespace
    intent: Delete an empty security attribute namespace
    question: How do I delete a security attribute namespace that still contains attributes?
  - id: GetSecurityAttributeNamespace
    intent: Get a security attribute namespace
    question: What are the details of one security attribute namespace?
  - id: UpdateSecurityAttributeNamespace
    intent: Update a security attribute namespace
    question: Can I retire a security attribute namespace so its attributes are retired too?
  - id: CascadingDeleteSecurityAttributeNamespace
    intent: Delete a security attribute namespace with its attributes
    question: How do I delete a security attribute namespace and remove its attributes from every resource at once?
  - id: ChangeSecurityAttributeNamespaceCompartment
    intent: Move a security attribute namespace to another compartment
    question: Can I move a security attribute namespace to a different compartment?
  - id: ListSecurityAttributes
    intent: List security attributes in a namespace
    question: What security attributes are defined in a given namespace?
  phrasing_ops: 18
  slug: oracle-securityattribute-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: Represents a Service Entitlement Service Configuration Exadata SecurityGroup Resource.
  name: Oracle SE Exadata Security Group Resource API
  phrasing_intents:
  - id: resource_MSSEExadataSecurityGroupResource_deleteSecurityGroup_DELETE
    intent: Delete an Exadata security group
    question: How do I remove an Exadata security group?
  - id: resource_MSSEExadataSecurityGroupResource_get_GET
    intent: Get an Exadata security group
    question: Which IP rules are in a given Exadata security group?
  - id: resource_MSSEExadataSecurityGroupResource_put_PUT
    intent: Change an Exadata security group's rules
    question: How do I allow new IP ranges into an Exadata security group?
  phrasing_ops: 3
  slug: oracle-seexadatasecuritygroupresource-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: Represents a Service Entitlement Service Configuration Exadata SecurityGroups Resource.
  name: Oracle SE Exadata Security Groups Resource API
  phrasing_intents:
  - id: resource_MSSEExadataSecurityGroupsResource_get_GET
    intent: List Exadata security groups
    question: Which security groups are configured for my Exadata service?
  - id: resource_MSSEExadataSecurityGroupsResource_post_POST
    intent: Create an Exadata security group
    question: How do I allow specific IP ranges to access my Exadata database?
  phrasing_ops: 2
  slug: oracle-seexadatasecuritygroupsresource-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The ${sender-tag} API from Oracle — 5 operation(s) for ${sender-tag}.
  name: Oracle ${sender Tag} API
  phrasing_intents:
  - id: ListSenders
    intent: List approved sender email addresses
    question: Which sender email addresses are approved in my compartment?
  - id: CreateSender
    intent: Approve a sender email address
    question: How do I approve a new sender email address for my tenancy?
  - id: DeleteSender
    intent: Delete an approved sender
    question: How do I remove a sender email address I no longer use?
  - id: GetSender
    intent: Get an approved sender
    question: What are the details of a sender I already approved?
  - id: UpdateSender
    intent: Replace a sender's tags
    question: Can I change the tags on a sender I already approved?
  - id: AddSenderLock
    intent: Lock a sender
    question: Can I lock a sender so it can't be deleted by mistake?
  - id: ChangeSenderCompartment
    intent: Move a sender to another compartment
    question: How do I move an email sender to a different compartment?
  - id: RemoveSenderLock
    intent: Unlock a sender
    question: How do I unlock a sender so I can delete it?
  phrasing_ops: 8
  slug: oracle-sender-tag-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The senderInvitation API from Oracle — 3 operation(s) for senderinvitation.
  name: Oracle Sender Invitation API
  phrasing_intents:
  - id: ListSenderInvitations
    intent: List sender invitations
    question: Which sender invitations have been sent to a particular tenancy?
  - id: CreateSenderInvitation
    intent: Send a sender invitation
    question: How do I invite a tenancy to join my organization?
  - id: GetSenderInvitation
    intent: Get a sender invitation
    question: What is the status of a sender invitation I sent?
  - id: UpdateSenderInvitation
    intent: Update a sender invitation
    question: Can I rename a sender invitation?
  - id: CancelSenderInvitation
    intent: Cancel a sender invitation
    question: How do I withdraw a sender invitation before it is accepted?
  phrasing_ops: 5
  slug: oracle-senderinvitation-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The service API from Oracle — 1 operation(s) for service.
  name: Oracle Service API
  phrasing_intents:
  - id: ListServices
    intent: List services with announcements
    question: Which services have announcements in my compartment?
  phrasing_ops: 1
  slug: oracle-service-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The serviceAttachment API from Oracle — 2 operation(s) for serviceattachment.
  name: Oracle Service Attachment API
  phrasing_intents:
  - id: ListServiceAttachments
    intent: List service attachments on a Fusion pod
    question: Which service attachments are attached to my Fusion pod?
  - id: GetServiceAttachment
    intent: Get a service attachment
    question: How do I look up one service attachment by its OCID?
  phrasing_ops: 2
  slug: oracle-serviceattachment-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The serviceConnector API from Oracle — 9 operation(s) for serviceconnector.
  name: Oracle Service Connector API
  phrasing_intents:
  - id: ListServiceConnectors
    intent: List service connectors in a compartment
    question: Which service connectors exist in my compartment?
  - id: CreateServiceConnector
    intent: Create a service connector
    question: How do I set up a flow from a source to a target service?
  - id: DeleteServiceConnector
    intent: Delete a service connector
    question: How do I remove a connector I no longer need?
  - id: GetServiceConnector
    intent: Get a service connector's configuration
    question: What source, target and tasks does a connector use?
  - id: UpdateServiceConnector
    intent: Update a service connector's configuration
    question: Can I change the source or target of an existing connector?
  - id: ActivateServiceConnector
    intent: Activate a service connector
    question: How do I start data flowing through a connector?
  - id: ChangeServiceConnectorCompartment
    intent: Move a connector to another compartment
    question: Can I move a connector to a different compartment?
  - id: DeactivateServiceConnector
    intent: Deactivate a service connector
    question: How do I pause data transfer through a connector?
  phrasing_ops: 12
  slug: oracle-serviceconnector-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: Service Definition Resource.
  name: Oracle Service Definition Resource API
  phrasing_intents:
  - id: resource_MSServiceDefinitionResource_get_GET
    intent: Get a service definition
    question: What entitlements and instances does a service definition describe?
  phrasing_ops: 1
  slug: oracle-servicedefinitionresource-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: Represents a serviceDefinition resource collection.
  name: Oracle Service Definitions Resource API
  phrasing_intents:
  - id: resource_MSServiceDefinitionsResource_get_GET
    intent: List service definitions
    question: Which service definitions are available in my domain?
  phrasing_ops: 1
  slug: oracle-servicedefinitionsresource-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: Service Entitlement Resource.
  name: Oracle Service Entitlement Resource API
  phrasing_intents:
  - id: resource_MSServiceEntitlementResource_get_GET
    intent: Get a service entitlement
    question: What does a service entitlement cover for a user?
  phrasing_ops: 1
  slug: oracle-serviceentitlementresource-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: Service Entitlement resource collection.
  name: Oracle Service Entitlements Resource API
  phrasing_intents:
  - id: resource_MSServiceEntitlementsResource_get_GET
    intent: List service entitlements
    question: Which service entitlements does my identity domain have?
  phrasing_ops: 1
  slug: oracle-serviceentitlementsresource-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: Service Instance Resource.
  name: Oracle Service Instance Resource API
  phrasing_intents:
  - id: resource_MSServiceInstanceResource_get_GET
    intent: Get a service instance
    question: How do I look up a service instance by ID?
  phrasing_ops: 1
  slug: oracle-serviceinstanceresource-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: Service Instance resource collection.
  name: Oracle Service Instances Resource API
  phrasing_intents:
  - id: resource_MSServiceInstancesResource_get_GET
    intent: List my service instances
    question: Which service instances do I have access to in my identity domain?
  phrasing_ops: 1
  slug: oracle-serviceinstancesresource-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The serviceManagerProxy API from Oracle — 2 operation(s) for servicemanagerproxy.
  name: Oracle Service Manager Proxy API
  phrasing_intents:
  - id: ListServiceEnvironments
    intent: List SaaS service environments
    question: Which Software as a Service environments has Service Manager provisioned?
  - id: GetServiceEnvironment
    intent: Get a SaaS service environment
    question: What endpoints and details does a specific service environment have?
  phrasing_ops: 2
  slug: oracle-servicemanagerproxy-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: Represents a Service Entitlement ServiceConfiguration resource.
  name: Oracle SE Service Configuration Resource API
  phrasing_intents:
  - id: resource_MSSEServiceConfigurationResource_get_GET
    intent: Get a service configuration
    question: How do I read the configuration of a service entitlement?
  phrasing_ops: 1
  slug: oracle-seserviceconfigurationresource-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: Represents a Service Entitlement ServiceConfiguration resource collection.
  name: Oracle SE Service Configurations Resource API
  phrasing_intents:
  - id: resource_MSSEServiceConfigurationsResource_get_GET
    intent: List service configurations for an entitlement
    question: What service configurations are set up for a service entitlement?
  phrasing_ops: 1
  slug: oracle-seserviceconfigurationsresource-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The shape API from Oracle — 1 operation(s) for shape.
  name: Oracle Shape API
  phrasing_intents:
  - id: ListShapes
    intent: List compute shapes in a compartment
    question: Which compute shapes are available in my compartment?
  phrasing_ops: 1
  slug: oracle-shape-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: Represents a Service Instance Service Configuration Exadata Bursting Resource.
  name: Oracle SI Exadata Bursting Resource API
  phrasing_intents:
  - id: resource_MSSIExadataBurstingResource_get_GET
    intent: Get an Exadata bursting configuration
    question: How many cores am I currently bursting on my Exadata service?
  - id: resource_MSSIExadataBurstingResource_put_PUT
    intent: Modify an Exadata bursting configuration
    question: Can I add more burst cores to my Exadata service?
  phrasing_ops: 2
  slug: oracle-siexadataburstingresource-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: Represents a Service Instance Service Configuration Exadata SecurityGroupAssignment Resource.
  name: Oracle SI Exadata Security Group Assignment Resource API
  phrasing_intents:
  - id: resource_MSSIExadataSecurityGroupAssignmentResource_deleteSecurityGroupAssignment_DELETE
    intent: Remove an Exadata security group assignment
    question: How do I remove a security group from an Exadata service configuration?
  - id: resource_MSSIExadataSecurityGroupAssignmentResource_get_GET
    intent: Get an Exadata security group assignment
    question: Which security group is assigned to my Exadata service configuration?
  phrasing_ops: 2
  slug: oracle-siexadatasecuritygroupassignmentresource-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: Represents a Service Instance Service Configuration Exadata SecurityGroupAssignments Resource.
  name: Oracle SI Exadata Security Group Assignments Resource API
  phrasing_intents:
  - id: resource_MSSIExadataSecurityGroupAssignmentsResource_get_GET
    intent: List security group assignments for an Exadata service
    question: Which security groups are assigned to my Exadata service configuration?
  - id: resource_MSSIExadataSecurityGroupAssignmentsResource_post_POST
    intent: Assign a security group to an Exadata service
    question: How do I assign a firewall security group to an Exadata service configuration?
  phrasing_ops: 2
  slug: oracle-siexadatasecuritygroupassignmentsresource-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: Represents a Service Instance ServiceConfiguration resource.
  name: Oracle SI Service Configuration Resource API
  phrasing_intents:
  - id: resource_MSSIServiceConfigurationResource_get_GET
    intent: Get a service instance's configuration
    question: What configuration is set on a service instance?
  phrasing_ops: 1
  slug: oracle-siserviceconfigurationresource-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: Represents a Service Instance ServiceConfiguration resource collection.
  name: Oracle SI Service Configurations Resource API
  phrasing_intents:
  - id: resource_MSSIServiceConfigurationsResource_get_GET
    intent: List service configurations for a service instance
    question: What configurations are set on a service instance in My Services?
  phrasing_ops: 1
  slug: oracle-siserviceconfigurationsresource-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The softwareSource API from Oracle — 29 operation(s) for softwaresource.
  name: Oracle Software Source API
  phrasing_intents:
  - id: ListEntitlements
    intent: List OS Management Hub entitlements
    question: Which entitlements are registered for my OS Management Hub tenancy?
  - id: CreateEntitlement
    intent: Register an entitlement for OS vendor sources
    question: How do I register the customer support identifier for OS vendor software sources?
  - id: ListErrata
    intent: List OS Management Hub errata
    question: What errata are available for my OS Management Hub tenancy?
  - id: GetErratum
    intent: Get an erratum by advisory name
    question: What does a specific erratum advisory cover?
  - id: ListAllSoftwarePackages
    intent: List all software packages across OS Management Hub
    question: What software packages are available across all of OS Management Hub?
  - id: GetSoftwarePackageByName
    intent: Get a software package by its name
    question: What information is available about a specific software package?
  - id: ListSoftwarePackageSoftwareSources
    intent: List software sources that contain a package
    question: Which software sources provide a given software package?
  - id: SearchSoftwareSourceModuleStreams
    intent: Search module streams across software sources
    question: Which module streams exist in my software sources?
  phrasing_ops: 34
  slug: oracle-softwaresource-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The sqlTuning API from Oracle — 16 operation(s) for sqltuning.
  name: Oracle Sql Tuning API
  phrasing_intents:
  - id: CloneSqlTuningTask
    intent: Clone and run a SQL tuning task
    question: How do I clone an existing SQL tuning task and run it again?
  - id: DropSqlTuningTask
    intent: Drop a SQL tuning task
    question: How do I remove a SQL tuning task and its results from a database?
  - id: StartSqlTuningTask
    intent: Start a SQL tuning task on SQL statements
    question: How do I start a SQL tuning task on the top SQL statements from active session history?
  - id: ListSqlTuningAdvisorTasks
    intent: List SQL Tuning Advisor tasks
    question: Which SQL Tuning Advisor tasks exist for my managed database?
  - id: GetExecutionPlanStatsComparision
    intent: Compare execution plans for a SQL tuning task
    question: How do I compare the statistics of the existing execution plan with a new one a SQL tuning task suggests?
  - id: ListSqlTuningAdvisorTaskFindings
    intent: List findings of a SQL tuning task
    question: What findings did the SQL Tuning Advisor task produce?
  - id: ListSqlTuningAdvisorTaskRecommendations
    intent: List recommendations for a SQL tuning task object
    question: What recommendations does the SQL Tuning Advisor have for a specific SQL object?
  - id: GetSqlExecutionPlan
    intent: Get a SQL execution plan
    question: How do I fetch the execution plan for a SQL statement being tuned?
  phrasing_ops: 17
  slug: oracle-sqltuning-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The stackMonitoring API from Oracle — 42 operation(s) for stackmonitoring.
  name: Oracle Stack Monitoring API
  phrasing_intents:
  - id: ListBaselineableMetrics
    intent: List metrics baselineable for anomaly detection
    question: Which metrics in a resource group can be baselineable for anomaly detection?
  - id: CreateBaselineableMetric
    intent: Create a baseline-able metric
    question: How do I add a new metric to be baselineable for anomaly detection?
  - id: DeleteBaselineableMetric
    intent: Delete a baseline-able metric
    question: How do I remove a baseline-able metric I no longer need?
  - id: GetBaselineableMetric
    intent: Get a baseline-able metric
    question: What column and namespace does a baseline-able metric use?
  - id: UpdateBaselineableMetric
    intent: Update a baseline-able metric
    question: Can I change the column or namespace of an existing baseline-able metric?
  - id: EvaluateBaselineableMetric
    intent: Evaluate a baseline-able metric for anomalies
    question: Can I check a baseline-able metric against its data points for anomalies?
  - id: ListConfigs
    intent: List discovery configurations
    question: Which discovery configurations exist in a compartment?
  - id: CreateConfig
    intent: Create a discovery configuration
    question: How do I set up a configuration that discovers resources of a certain type automatically?
  phrasing_ops: 64
  slug: oracle-stackmonitoring-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The stream API from Oracle — 6 operation(s) for stream.
  name: Oracle Stream API
  phrasing_intents:
  - id: ConsumerCommit
    intent: Commit consumer group offsets
    question: How do I manually commit the offsets a consumer group has read ahead of?
  - id: CreateCursor
    intent: Create a cursor to consume a stream
    question: How do I create a cursor that starts consuming a stream from a specific offset?
  - id: CreateGroupCursor
    intent: Create a cursor for a consumer group
    question: How do I create a cursor for a consumer group that commits offsets automatically?
  - id: GetGroup
    intent: Get a consumer group's state
    question: What is the current committed location of a consumer group?
  - id: UpdateGroup
    intent: Reset a consumer group's committed location
    question: How do I reset a consumer group's committed location to a specific time?
  - id: ConsumerHeartbeat
    intent: Extend a consumer group's partition reservation
    question: How do I keep my consumer group's partition reservations alive?
  - id: GetMessages
    intent: Get messages from a stream
    question: How do I read messages from a stream using a cursor?
  - id: PutMessages
    intent: Put messages into a stream
    question: How do I publish messages to a stream?
  phrasing_ops: 8
  slug: oracle-stream-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The streamAdmin API from Oracle — 13 operation(s) for streamadmin.
  name: Oracle Stream Admin API
  phrasing_intents:
  - id: ListConnectHarnesses
    intent: List connect harnesses
    question: Which connect harnesses are in my compartment?
  - id: CreateConnectHarness
    intent: Create a connect harness
    question: How do I create a connect harness for a JDBC connector?
  - id: DeleteConnectHarness
    intent: Delete a connect harness
    question: What happens to a connect harness's content when I delete it?
  - id: GetConnectHarness
    intent: Get a connect harness
    question: What is the lifecycle state of a connect harness?
  - id: UpdateConnectHarness
    intent: Update a connect harness's tags
    question: Can I change the freeform tags on a connect harness?
  - id: ChangeConnectHarnessCompartment
    intent: Move a connect harness to another compartment
    question: Can I move a connect harness into a different compartment?
  - id: ListStreamPools
    intent: List stream pools
    question: Which stream pools exist in my compartment?
  - id: CreateStreamPool
    intent: Create a stream pool
    question: How do I create a stream pool for Kafka-compatible producers?
  phrasing_ops: 22
  slug: oracle-streamadmin-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The ${submit-email-tag} API from Oracle — 1 operation(s) for ${submit-email-tag}.
  name: Oracle ${submit Email Tag} API
  phrasing_intents:
  - id: SubmitEmail
    intent: Submit an email for delivery
    question: How do I send a transactional email through Email Delivery?
  phrasing_ops: 1
  slug: oracle-submit-email-tag-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The ${submit-raw-email-tag} API from Oracle — 1 operation(s) for ${submit-raw-email-tag}.
  name: Oracle ${submit Raw Email Tag} API
  phrasing_intents:
  - id: SubmitRawEmail
    intent: Send a raw email from an approved sender
    question: How do I send a raw email from an approved sender in a compartment?
  phrasing_ops: 1
  slug: oracle-submit-raw-email-tag-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The subscribedService API from Oracle — 2 operation(s) for subscribedservice.
  name: Oracle Subscribed Service API
  phrasing_intents:
  - id: ListSubscribedServices
    intent: List subscribed services for a subscription
    question: Which services are included in a subscription?
  - id: GetSubscribedService
    intent: Get a subscribed service
    question: What are the details of one subscribed service?
  phrasing_ops: 2
  slug: oracle-subscribedservice-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The subscribers API from Oracle — 5 operation(s) for subscribers.
  name: Oracle Subscribers API
  phrasing_intents:
  - id: ListSubscribers
    intent: List API Gateway subscribers
    question: Which API Gateway subscribers exist in my compartment?
  - id: CreateSubscriber
    intent: Create an API Gateway subscriber
    question: How do I create a new subscriber for my API Gateway?
  - id: DeleteSubscriber
    intent: Delete an API Gateway subscriber
    question: How do I delete a provisioned subscriber?
  - id: GetSubscriber
    intent: Get an API Gateway subscriber
    question: What clients and usage plans does a particular subscriber have?
  - id: UpdateSubscriber
    intent: Update an API Gateway subscriber
    question: How do I change the usage plans on an existing subscriber?
  - id: AddSubscriberLock
    intent: Lock an API Gateway subscriber
    question: How do I put a lock on a subscriber?
  - id: ChangeSubscriberCompartment
    intent: Move an API Gateway subscriber to another compartment
    question: How do I move a subscriber to a different compartment?
  - id: RemoveSubscriberLock
    intent: Remove a lock from an API Gateway subscriber
    question: How do I remove a lock from a subscriber?
  phrasing_ops: 8
  slug: oracle-subscribers-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The ${suppression-tag} API from Oracle — 2 operation(s) for ${suppression-tag}.
  name: Oracle ${suppression Tag} API
  phrasing_intents:
  - id: ListSuppressions
    intent: List email addresses on the suppression list
    question: Which recipient email addresses are on my suppression list?
  - id: CreateSuppression
    intent: Suppress an email address
    question: How do I stop emails going to a specific address?
  - id: DeleteSuppression
    intent: Remove an email address from the suppression list
    question: How do I lift the suppression on an address?
  - id: GetSuppression
    intent: Get a suppressed email address
    question: What are the details of one suppressed email address?
  phrasing_ops: 4
  slug: oracle-suppression-tag-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The tenancyAttachment API from Oracle — 2 operation(s) for tenancyattachment.
  name: Oracle Tenancy Attachment API
  phrasing_intents:
  - id: ListTenancyAttachments
    intent: List tenancy attachments for Resource Analytics
    question: Which tenancies are attached to my Resource Analytics instance?
  - id: CreateTenancyAttachment
    intent: Attach a tenancy to Resource Analytics
    question: How do I attach a tenancy to Resource Analytics so it can be monitored?
  - id: DeleteTenancyAttachment
    intent: Detach a tenancy from Resource Analytics
    question: How do I stop Resource Analytics from monitoring a tenancy?
  - id: GetTenancyAttachment
    intent: Get a tenancy attachment
    question: What is the status of a specific tenancy attachment?
  - id: UpdateTenancyAttachment
    intent: Update a tenancy attachment
    question: Can I change the description of an existing tenancy attachment?
  phrasing_ops: 5
  slug: oracle-tenancyattachment-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: '"Everything about your trace, related spans, and tags"'
  name: Oracle Trace API
  phrasing_intents:
  - id: GetSpan
    intent: Get one span from a trace
    question: How do I see the details of a single span in a trace?
  - id: GetTrace
    intent: Get a trace and its spans
    question: How do I see all the spans that make up one trace?
  - id: GetAggregatedSnapshot
    intent: Get aggregated snapshot data for a trace
    question: Can I get aggregated snapshot data for a trace?
  - id: GetTraceSnapshot
    intent: Get trace snapshots at a time
    question: How do I get the snapshot of a trace at a specific time?
  phrasing_ops: 4
  slug: oracle-trace-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The usageapi API from Oracle — 18 operation(s) for usageapi.
  name: Oracle Usageapi API
  phrasing_intents:
  - id: RequestAverageCarbonEmission
    intent: Get average carbon emissions for an SKU
    question: What is the average carbon emissions figure for a particular SKU part number?
  - id: RequestCleanEnergyUsage
    intent: Get clean energy usage for a region
    question: What percentage of my cloud usage in a region came from renewable energy?
  - id: RequestSummarizedConfigurations
    intent: List usage configuration options
    question: Which configurations are available for the usage UI drop-down?
  - id: ListCustomTables
    intent: List saved custom tables
    question: What custom tables have I saved for Cost Analysis?
  - id: CreateCustomTable
    intent: Save a custom table
    question: How do I save a custom table for a report?
  - id: DeleteCustomTable
    intent: Delete a saved custom table
    question: How do I delete a custom table I no longer use?
  - id: GetCustomTable
    intent: Get a saved custom table
    question: What columns does a saved custom table have?
  - id: UpdateCustomTable
    intent: Update a saved custom table
    question: How do I change the columns in a custom table I already saved?
  phrasing_ops: 33
  slug: oracle-usageapi-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The vanityDomain API from Oracle — 6 operation(s) for vanitydomain.
  name: Oracle Vanity Domain API
  phrasing_intents:
  - id: CreateVanityDomainActivity
    intent: Schedule a vanity domain activity
    question: How do I schedule a vanity domain activity for a Fusion environment?
  - id: DeleteVanityDomainActivity
    intent: Delete a vanity domain activity
    question: How do I cancel a scheduled vanity domain activity?
  - id: GetVanityDomainActivity
    intent: Get a vanity domain activity
    question: What is the status of a vanity domain activity?
  - id: UpdateVanityDomainActivity
    intent: Reschedule a vanity domain activity
    question: Can I move the start time of a scheduled vanity domain activity?
  - id: ListVanityDomains
    intent: List vanity domains in a Fusion environment
    question: Which vanity domains are configured in my Fusion environment?
  - id: CreateVanityDomain
    intent: Create a vanity domain
    question: How do I add a custom vanity domain to a Fusion environment?
  - id: GetVanityDomain
    intent: Retrieve a Fusion Applications vanity domain
    question: What are the details of a single vanity domain in my Fusion environment?
  - id: UpdateVanityDomain
    intent: Update a vanity domain
    question: Can I change the certificate on an existing vanity domain?
  phrasing_ops: 10
  slug: oracle-vanitydomain-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The vaults API from Oracle — 11 operation(s) for vaults.
  name: Oracle Vaults API
  phrasing_intents:
  - id: ListSecrets
    intent: List secrets in a vault
    question: What secrets are stored in my vault?
  - id: CreateSecret
    intent: Create a secret
    question: How do I store a password or API key in the vault?
  - id: GetSecret
    intent: Get a secret's details
    question: What are the details of a secret in my vault?
  - id: UpdateSecret
    intent: Update a secret's properties
    question: How do I rotate a secret by changing its content?
  - id: CancelSecretDeletion
    intent: Cancel a scheduled secret deletion
    question: How do I undo deleting a secret I scheduled?
  - id: CancelSecretRotation
    intent: Cancel an ongoing secret rotation
    question: How do I stop a secret rotation that's in progress?
  - id: ChangeSecretCompartment
    intent: Move a secret to another compartment
    question: How do I move a secret to a different compartment?
  - id: RotateSecret
    intent: Rotate a secret
    question: How do I force a secret to rotate now?
  phrasing_ops: 13
  slug: oracle-vaults-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The vbInstance API from Oracle — 10 operation(s) for vbinstance.
  name: Oracle Vb Instance API
  phrasing_intents:
  - id: ListVbInstances
    intent: List Visual Builder instances in a compartment
    question: Which Visual Builder instances exist in my compartment?
  - id: CreateVbInstance
    intent: Create a Visual Builder instance
    question: How do I spin up a new Visual Builder instance?
  - id: DeleteVbInstance
    intent: Delete a Visual Builder instance
    question: How do I delete a Visual Builder instance I no longer need?
  - id: GetVbInstance
    intent: Get a Visual Builder instance
    question: What is the current state of my Visual Builder instance?
  - id: UpdateVbInstance
    intent: Update a Visual Builder instance
    question: Can I change the node count of an existing VB instance?
  - id: RequestSummarizedApplications
    intent: Summarize applications on a VB instance
    question: How many applications are running on my VB instance?
  - id: ChangeVbInstanceCompartment
    intent: Move a Visual Builder instance to another compartment
    question: Can I move a Visual Builder instance to a different compartment?
  - id: StartVbInstance
    intent: Start an inactive VB instance
    question: How do I start a Visual Builder instance that is currently inactive?
  phrasing_ops: 13
  slug: oracle-vbinstance-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The vbsInstance API from Oracle — 7 operation(s) for vbsinstance.
  name: Oracle Vbs Instance API
  phrasing_intents:
  - id: ListVbsInstances
    intent: List Visual Builder Studio instances
    question: Which Visual Builder Studio instances exist in my compartment?
  - id: CreateVbsInstance
    intent: Create a Visual Builder Studio instance
    question: How do I provision a new Visual Builder Studio instance?
  - id: DeleteVbsInstance
    intent: Delete a Visual Builder Studio instance
    question: How do I delete a provisioned VBS instance?
  - id: GetVbsInstance
    intent: Get a Visual Builder Studio instance
    question: What are the details of one VBS instance?
  - id: UpdateVbsInstance
    intent: Update a Visual Builder Studio instance
    question: Can I rename an existing VBS instance?
  - id: ChangeVbsInstanceCompartment
    intent: Move a VBS instance to another compartment
    question: Can I move a Visual Builder Studio instance into a different compartment?
  - id: ListWorkRequests
    intent: List work requests in a compartment
    question: What long-running work requests are in progress in my compartment?
  - id: GetWorkRequest
    intent: Get a work request's status
    question: Has my long-running VBS work request finished?
  phrasing_ops: 10
  slug: oracle-vbsinstance-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The virtualNetwork API from Oracle — 176 operation(s) for virtualnetwork.
  name: Oracle Virtual Network API
  slug: oracle-virtualnetwork-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The vnMonitoring API from Oracle — 9 operation(s) for vnmonitoring.
  name: Oracle Vn Monitoring API
  phrasing_intents:
  - id: GetPathAnalysis
    intent: Start a network path analysis
    question: How do I test connectivity between a source and destination in my VCN?
  - id: ListPathAnalyzerTests
    intent: List path analysis tests
    question: Which path analysis tests have I created?
  - id: CreatePathAnalyzerTest
    intent: Create a path analysis test
    question: How do I test connectivity between two endpoints in a VCN?
  - id: DeletePathAnalyzerTest
    intent: Delete a path analysis test
    question: How do I delete a path analyzer test I no longer need?
  - id: GetPathAnalyzerTest
    intent: Get a path analysis test
    question: What source, destination and protocol does a particular path analyzer test use?
  - id: UpdatePathAnalyzerTest
    intent: Update a path analysis test
    question: How do I change the destination endpoint of an existing path analyzer test?
  - id: ChangePathAnalyzerTestCompartment
    intent: Move a path analyzer test to another compartment
    question: How do I move a path analyzer test into a different compartment?
  - id: ListWorkRequests
    intent: List path analysis work requests
    question: Which path analysis work requests are still running in my compartment?
  phrasing_ops: 12
  slug: oracle-vnmonitoring-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The waa API from Oracle — 7 operation(s) for waa.
  name: Oracle Waa API
  phrasing_intents:
  - id: ListWebAppAccelerationPolicies
    intent: List web acceleration policies
    question: Which caching and compression policies are configured for web acceleration?
  - id: CreateWebAppAccelerationPolicy
    intent: Create a web acceleration policy
    question: How do I set up caching and compression for a web app?
  - id: DeleteWebAppAccelerationPolicy
    intent: Delete a web acceleration policy
    question: Can I delete a web acceleration policy?
  - id: GetWebAppAccelerationPolicy
    intent: Get a web acceleration policy
    question: What caching and compression settings does a web acceleration policy have?
  - id: UpdateWebAppAccelerationPolicy
    intent: Update a web acceleration policy
    question: Can I change the caching policy on an existing web acceleration policy?
  - id: ChangeWebAppAccelerationPolicyCompartment
    intent: Move a web acceleration policy
    question: Can I move a web acceleration policy to another compartment?
  - id: ListWebAppAccelerations
    intent: List web accelerations
    question: Which web accelerations are provisioned in a compartment?
  - id: CreateWebAppAcceleration
    intent: Create a web app acceleration policy attachment
    question: How do I set up a WebAppAcceleration so my backend gets accelerated over HTTP?
  phrasing_ops: 13
  slug: oracle-waa-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The waas API from Oracle — 38 operation(s) for waas.
  name: Oracle Waas API
  phrasing_intents:
  - id: ListAddressLists
    intent: List address lists for WAAS
    question: Which IP address lists can I use in a WAAS policy?
  - id: CreateAddressList
    intent: Create an address list
    question: How do I block a set of IP addresses in WAAS by creating an address list?
  - id: DeleteAddressList
    intent: Delete an address list
    question: How do I remove an address list I no longer use?
  - id: GetAddressList
    intent: Get an address list
    question: What IP addresses are in a particular address list?
  - id: UpdateAddressList
    intent: Update an address list
    question: Can I change the IP addresses in an existing address list?
  - id: ChangeAddressListCompartment
    intent: Move an address list to another compartment
    question: Can I move an address list into a different compartment?
  - id: ListCertificates
    intent: List SSL certificates for WAAS
    question: Which SSL certificates are available for WAAS policies?
  - id: CreateCertificate
    intent: Add an SSL certificate to WAAS
    question: How do I upload a certificate and private key for a WAAS policy?
  phrasing_ops: 66
  slug: oracle-waas-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The waf API from Oracle — 15 operation(s) for waf.
  name: Oracle Waf API
  phrasing_intents:
  - id: ListNetworkAddressLists
    intent: List address lists
    question: Which IP address lists are defined in my compartment?
  - id: CreateNetworkAddressList
    intent: Create an address list
    question: How do I create a list of IP addresses to block or allow?
  - id: DeleteNetworkAddressList
    intent: Delete an address list
    question: How do I remove an address list I no longer use?
  - id: GetNetworkAddressList
    intent: Get an address list
    question: What type and addresses are in a particular address list?
  - id: UpdateNetworkAddressList
    intent: Update an address list
    question: Can I change the type of an existing address list?
  - id: ChangeNetworkAddressListCompartment
    intent: Move an address list to another compartment
    question: Can I move an address list into a different compartment?
  - id: ListProtectionCapabilities
    intent: List WAF protection capabilities
    question: What protection capabilities can I enable on my web app firewall?
  - id: ListProtectionCapabilityGroupTags
    intent: List protection capability group tags
    question: Which group tags categorize the protection capabilities?
  phrasing_ops: 24
  slug: oracle-waf-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The weblogicManagementService API from Oracle — 36 operation(s) for weblogicmanagementservice.
  name: Oracle Weblogic Management Service API
  phrasing_intents:
  - id: GetAgreement
    intent: Read the WebLogic Management Service use agreement
    question: What are the terms and conditions of the WebLogic Management Service?
  - id: ListManagedInstances
    intent: List managed instances in a compartment
    question: Which WebLogic domains are managed by the WebLogic Management Service in my compartment?
  - id: GetManagedInstance
    intent: Get a managed instance
    question: What discovery interval and domain search path does a managed instance have?
  - id: UpdateManagedInstance
    intent: Update a managed instance's configuration
    question: How do I change the discovery interval or domain search path of a managed instance?
  - id: ScanManagedInstance
    intent: Scan a managed instance for WebLogic domains
    question: How do I discover new WebLogic domains on a managed instance?
  - id: ListManagedInstanceScanResults
    intent: List scan results for a managed instance
    question: What domains were found in the last scan of a managed instance?
  - id: ListManagedInstanceServers
    intent: List servers in a managed instance
    question: Which WebLogic servers are in a managed instance?
  - id: GetManagedInstanceServer
    intent: Get a server in a managed instance
    question: What is the status of a specific server in a managed instance?
  phrasing_ops: 41
  slug: oracle-weblogicmanagementservice-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The weblogicManagementServiceConfiguration API from Oracle — 1 operation(s) for weblogicmanagementserviceconfiguration.
  name: Oracle Weblogic Management Service Configuration API
  phrasing_intents:
  - id: GetConfiguration
    intent: Get the WebLogic service configuration
    question: What discovery interval and paths does the WebLogic service use?
  - id: UpdateConfiguration
    intent: Update the WebLogic service configuration
    question: How do I change the domain discovery interval?
  phrasing_ops: 2
  slug: oracle-weblogicmanagementserviceconfiguration-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The ${work-request-tag} API from Oracle — 4 operation(s) for ${work-request-tag}.
  name: Oracle ${work Request Tag} API
  phrasing_intents:
  - id: ListWorkRequests
    intent: List work requests in a compartment
    question: Which background work requests have been run in my compartment?
  - id: GetWorkRequest
    intent: Check the status of a work request
    question: Has my long-running work request finished yet?
  - id: ListWorkRequestErrors
    intent: List errors from a work request
    question: Why did my work request fail?
  - id: ListWorkRequestLogs
    intent: List logs from a work request
    question: Can I read the log output of a work request?
  phrasing_ops: 4
  slug: oracle-work-request-tag-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The zpr API from Oracle — 11 operation(s) for zpr.
  name: Oracle Zpr API
  phrasing_intents:
  - id: GetConfiguration
    intent: Get Zero Trust Packet Routing configuration
    question: What Zero Trust Packet Routing configuration is set up in my tenancy?
  - id: CreateConfiguration
    intent: Onboard Zero Trust Packet Routing in a tenancy
    question: How do I bootstrap Zero Trust Packet Routing in my tenancy?
  - id: ListZprConfigurationWorkRequests
    intent: List Zero Trust policy configuration work requests
    question: Did my Zero Trust policy configuration changes complete?
  - id: GetZprConfigurationWorkRequest
    intent: Get a ZPR configuration work request
    question: What is the status of a specific Zero Trust Packet Routing configuration work request?
  - id: ListZprConfigurationWorkRequestErrors
    intent: List errors for a ZPR configuration work request
    question: What errors occurred during a Zero Trust Packet Routing configuration work request?
  - id: ListZprConfigurationWorkRequestLogs
    intent: List logs for a ZPR configuration work request
    question: What did the Zero Trust Packet Routing configuration work request log?
  - id: ListZprPolicies
    intent: List Zero Trust Packet Routing policies
    question: Which Zero Trust Packet Routing policies are defined in my tenancy?
  - id: CreateZprPolicy
    intent: Create a Zero Trust Packet Routing policy
    question: How do I create a Zero Trust Packet Routing policy with statements?
  phrasing_ops: 15
  slug: oracle-zpr-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The zprTopology API from Oracle — 8 operation(s) for zprtopology.
  name: Oracle Zpr Topology API
  phrasing_intents:
  - id: ListWorkRequests
    intent: List ZPR topology work requests
    question: What work requests have been run on my Zero Trust Packet Routing topologies?
  - id: GetWorkRequest
    intent: Get a ZPR topology work request
    question: Has my ZPR topology work request finished?
  - id: ListWorkRequestErrors
    intent: List errors from a ZPR topology work request
    question: Why did my ZPR topology work request fail?
  - id: ListWorkRequestLogs
    intent: List logs from a ZPR topology work request
    question: Can I read the logs from a ZPR topology work request?
  - id: ListZprTopologies
    intent: List Zero Trust Packet Routing topologies
    question: Which Zero Trust Packet Routing topologies exist in my compartment?
  - id: CreateZprTopology
    intent: Create a Zero Trust Packet Routing topology
    question: How do I create a Zero Trust Packet Routing topology?
  - id: DeleteZprTopology
    intent: Delete a Zero Trust Packet Routing topology
    question: How do I delete a Zero Trust Packet Routing topology?
  - id: GetZprTopology
    intent: Get a Zero Trust Packet Routing topology
    question: What are the details of one ZPR topology?
  phrasing_ops: 11
  slug: oracle-zprtopology-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The Access Request API from Oracle — 7 operation(s) for access request.
  name: Oracle Access Request API
  phrasing_intents:
  - id: ListAccessRequests
    intent: List access requests
    question: Which access requests have been made in my compartment?
  - id: CreateAccessRequest
    intent: Request access to a lockbox
    question: How do I request temporary access to a lockbox?
  - id: ExportAccessRequests
    intent: Export access requests as text
    question: Can I export all access requests in a time range as text?
  - id: GetAccessRequest
    intent: Get an access request
    question: What are the details of a specific access request?
  - id: GetAccessMaterials
    intent: Get the access credentials for a request
    question: Where do I get the credentials granted by an access request?
  - id: HandleAccessRequest
    intent: Approve or deny an access request
    question: How do I approve an access request?
  - id: RemindAccessRequest
    intent: Remind pending approvers of an access request
    question: How do I nudge approvers who haven't acted on an access request?
  - id: GetAccessRequestInternal
    intent: Get an access request for internal use
    question: Can I fetch an access request for internal debugging?
  phrasing_ops: 8
  slug: oracle-access-request-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The Access Requests API from Oracle — 7 operation(s) for access requests.
  name: Oracle Access Requests API
  phrasing_intents:
  - id: ListAccessRequests
    intent: List operator access requests
    question: Which operator access requests have been made in my compartment?
  - id: GetAccessRequest
    intent: Get an access request
    question: What are the details of a specific operator access request?
  - id: ApproveAccessRequest
    intent: Approve an access request
    question: How do I approve an operator access request?
  - id: RejectAccessRequest
    intent: Reject an access request
    question: How do I deny an operator access request?
  - id: RevokeAccessRequest
    intent: Revoke an approved access request
    question: How do I cancel an operator access request that was already approved?
  - id: GetAuditLogReport
    intent: Get the audit log for an access request
    question: Can I see the audit log for an operator access request?
  - id: ListAccessRequestHistories
    intent: List the history of an access request
    question: What state transitions has an access request gone through?
  phrasing_ops: 7
  slug: oracle-access-requests-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The Connector Plugins API from Oracle — 2 operation(s) for connector plugins.
  name: Oracle Connector Plugins API
  phrasing_intents:
  - id: ListConnectorPlugins
    intent: List connector plugins
    question: Which connector plugins can I use to move data between services?
  - id: GetConnectorPlugin
    intent: Get a connector plugin's configuration
    question: What does a specific connector plugin's configuration look like?
  phrasing_ops: 2
  slug: oracle-connector-plugins-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The Container Registry API from Oracle — 1 operation(s) for container registry.
  name: Oracle Container Registry API
  phrasing_intents:
  - id: GetAccessToken
    intent: Get a Docker registry token
    question: How do I get a Docker registry token for pulling images from the container registry?
  phrasing_ops: 1
  slug: oracle-container-registry-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The Data Catalog API from Oracle — 86 operation(s) for data catalog.
  name: Oracle Data Catalog API
  slug: oracle-data-catalog-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The Data Integration API from Oracle — 85 operation(s) for data integration.
  name: Oracle Data Integration API
  slug: oracle-data-integration-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The Data Labeling API from Oracle — 9 operation(s) for data labeling.
  name: Oracle Data Labeling API
  phrasing_intents:
  - id: SummarizeAnnotationAnalytics
    intent: Summarize annotations on a dataset
    question: How many annotations were created for a dataset, grouped by label?
  - id: ListAnnotations
    intent: List annotations on a dataset
    question: Which annotations exist for a dataset?
  - id: CreateAnnotation
    intent: Create an annotation on a record
    question: How do I annotate a record in a dataset?
  - id: DeleteAnnotation
    intent: Delete an annotation
    question: How do I remove an annotation?
  - id: GetAnnotation
    intent: Get an annotation
    question: What entities does a specific annotation contain?
  - id: UpdateAnnotation
    intent: Update an annotation
    question: Can I change the entities in an existing annotation?
  - id: GetDataset
    intent: Get a dataset
    question: What is the configuration of a dataset?
  - id: SummarizeRecordAnalytics
    intent: Summarize records in a dataset
    question: How many records are in a dataset, grouped by labeled status?
  phrasing_ops: 15
  slug: oracle-data-labeling-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The Dev Ops API from Oracle — 91 operation(s) for dev ops.
  name: Oracle Dev Ops API
  slug: oracle-dev-ops-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The Disaster Recovery API from Oracle — 23 operation(s) for disaster recovery.
  name: Oracle Disaster Recovery API
  phrasing_intents:
  - id: ListAutomaticDrConfigurations
    intent: List automatic DR configurations
    question: Which automatic DR configurations protect my DR protection group?
  - id: CreateAutomaticDrConfiguration
    intent: Create an automatic DR configuration
    question: How do I set up automatic failover and switchover for a DR protection group?
  - id: DeleteAutomaticDrConfiguration
    intent: Delete an automatic DR configuration
    question: How do I remove an automatic DR configuration?
  - id: GetAutomaticDrConfiguration
    intent: Get an automatic DR configuration
    question: What members and default plans does an automatic DR configuration have?
  - id: UpdateAutomaticDrConfiguration
    intent: Update an automatic DR configuration
    question: Can I change the default switchover plan on an existing automatic DR configuration?
  - id: ListDrPlanExecutions
    intent: List DR plan executions
    question: What DR plan executions have run for my DR protection group?
  - id: CreateDrPlanExecution
    intent: Execute a DR plan for a protection group
    question: How do I failover a protection group to a DR site with a DR plan?
  - id: DeleteDrPlanExecution
    intent: Delete a DR plan execution
    question: How do I delete a DR plan execution?
  phrasing_ops: 36
  slug: oracle-disaster-recovery-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The File Storage API from Oracle — 48 operation(s) for file storage.
  name: Oracle File Storage API
  phrasing_intents:
  - id: ListExportSets
    intent: List export sets in a compartment
    question: Which export sets exist in my compartment?
  - id: GetExportSet
    intent: Get an export set
    question: What are the details of one export set?
  - id: UpdateExportSet
    intent: Update an export set
    question: Can I rename an export set?
  - id: ListExports
    intent: List exports in a compartment, file system or export set
    question: Which exports are mounted on a particular file system?
  - id: CreateExport
    intent: Create an export on a file system
    question: How do I share a file system over NFS with a client?
  - id: DeleteExport
    intent: Delete an export
    question: How do I stop sharing a file system by deleting its export?
  - id: GetExport
    intent: Get an export
    question: What path and options does a given export have?
  - id: UpdateExport
    intent: Update an export
    question: Can I change the export options of an existing export?
  phrasing_ops: 74
  slug: oracle-file-storage-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The Health Checks API from Oracle — 11 operation(s) for health checks.
  name: Oracle Health Checks API
  phrasing_intents:
  - id: ListHttpMonitors
    intent: List HTTP monitors
    question: Which HTTP monitors are configured in my compartment?
  - id: CreateHttpMonitor
    intent: Create an HTTP monitor
    question: How do I monitor a website's availability with an HTTP probe?
  - id: DeleteHttpMonitor
    intent: Delete an HTTP monitor
    question: How do I stop monitoring a website permanently?
  - id: GetHttpMonitor
    intent: Get an HTTP monitor's configuration
    question: What targets and interval does a given HTTP monitor use?
  - id: UpdateHttpMonitor
    intent: Update an HTTP monitor's configuration
    question: How do I change the targets of an existing HTTP monitor?
  - id: ChangeHttpMonitorCompartment
    intent: Move an HTTP monitor to another compartment
    question: Can I move an HTTP monitor into a different compartment?
  - id: CreateOnDemandHttpProbe
    intent: Run an on-demand HTTP probe
    question: Can I run a one-off HTTP probe against a website right now?
  - id: ListHttpProbeResults
    intent: List HTTP probe results
    question: What did past HTTP probes find about my website?
  phrasing_ops: 17
  slug: oracle-health-checks-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The Load Balancer API from Oracle — 34 operation(s) for load balancer.
  name: Oracle Load Balancer API
  phrasing_intents:
  - id: ListLoadBalancerHealths
    intent: Get summary health for all load balancers
    question: How healthy are all my load balancers right now?
  - id: ListPolicies
    intent: List load balancer policies
    question: What load balancing policies can I choose from?
  - id: ListProtocols
    intent: List supported load balancer traffic protocols
    question: Which traffic protocols does the load balancer support?
  - id: ListShapes
    intent: List valid load balancer shapes
    question: What shapes can I choose when creating a load balancer?
  - id: GetWorkRequest
    intent: Get the status of a load balancer work request
    question: Has my load balancer creation or update work request finished?
  - id: ListLoadBalancers
    intent: List load balancers in a compartment
    question: Which load balancers exist in my compartment?
  - id: CreateLoadBalancer
    intent: Create a load balancer
    question: How do I create a new load balancer in a compartment?
  - id: DeleteLoadBalancer
    intent: Delete a load balancer
    question: How do I stop and remove a load balancer from service?
  phrasing_ops: 61
  slug: oracle-load-balancer-api
- baseURL: https://logging.$region.oraclecloud.com/20190909
  baseurl_source: declared
  description: The Log Search API from Oracle — 1 operation(s) for log search.
  name: Oracle Log Search API
  phrasing_intents:
  - id: SearchLogs
    intent: Search logs across log groups
    question: How do I find all log entries between two timestamps?
  phrasing_ops: 1
  slug: oracle-log-search-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The network Load Balancer API from Oracle — 22 operation(s) for network load balancer.
  name: Oracle network Load Balancer API
  phrasing_intents:
  - id: ListNetworkLoadBalancers
    intent: List network load balancers
    question: Which network load balancers exist in my compartment?
  - id: CreateNetworkLoadBalancer
    intent: Create a network load balancer
    question: How do I create a private network load balancer in a subnet?
  - id: ListNetworkLoadBalancerHealths
    intent: Get health summaries for all load balancers
    question: What is the overall health status of every network load balancer in my compartment?
  - id: DeleteNetworkLoadBalancer
    intent: Delete a network load balancer
    question: How do I delete a network load balancer I no longer need?
  - id: GetNetworkLoadBalancer
    intent: Get a network load balancer's configuration
    question: What listeners and backend sets does a specific network load balancer have?
  - id: UpdateNetworkLoadBalancer
    intent: Update a network load balancer
    question: How do I change the display name of an existing network load balancer?
  - id: ChangeNetworkLoadBalancerCompartment
    intent: Move a load balancer to another compartment
    question: How do I move a network load balancer into a different compartment?
  - id: ListBackendSets
    intent: List backend sets on a load balancer
    question: Which backend sets are attached to a given network load balancer?
  phrasing_ops: 35
  slug: oracle-network-load-balancer-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The Object Storage API from Oracle — 41 operation(s) for object storage.
  name: Oracle Object Storage API
  phrasing_intents:
  - id: DeleteObject
    intent: Delete an object from a bucket
    question: How do I permanently delete a file from an Object Storage bucket?
  - id: GetObject
    intent: Download an object from a bucket
    question: How do I download a file stored in an Object Storage bucket?
  - id: HeadObject
    intent: Get an object's metadata and ETag
    question: How do I check an object's metadata and entity tag without downloading it?
  - id: PutObject
    intent: Upload or overwrite an object
    question: How do I upload a file into an Object Storage bucket?
  - id: RestoreObjects
    intent: Restore an archived object
    question: How do I temporarily restore an archived object from Object Storage?
  - id: SelectObjectContent
    intent: Query an object's content with SQL
    question: How do I run a SQL-like query on the contents of a stored file?
  - id: AbortMultipartUpload
    intent: Abort a multipart upload
    question: How do I cancel a multipart upload that is still in progress?
  - id: ListParts
    intent: List parts of a multipart upload
    question: Which parts have already been uploaded for a large object?
  phrasing_ops: 75
  slug: oracle-object-storage-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The plugin config API from Oracle — 1 operation(s) for plugin config.
  name: Oracle plugin config API
  phrasing_intents:
  - id: ListInstanceagentAvailablePlugins
    intent: List plugins available to the instance agent
    question: Which plugins can the instance agent install on my compute instance?
  phrasing_ops: 1
  slug: oracle-plugin-config-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The Rate Card API from Oracle — 1 operation(s) for rate card.
  name: Oracle Rate Card API
  phrasing_intents:
  - id: ListRateCards
    intent: List rate cards for a subscription
    question: What rate cards apply to my subscription?
  phrasing_ops: 1
  slug: oracle-rate-card-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: Manages infrastructure and other Oracle cloud resources.
  name: Oracle Resource Manager API
  phrasing_intents:
  - id: ListConfigurationSourceProviders
    intent: List configuration source providers
    question: Which GitHub or GitLab repositories are configured as configuration source providers?
  - id: CreateConfigurationSourceProvider
    intent: Create a configuration source provider
    question: How do I connect a GitHub repository to Resource Manager?
  - id: DeleteConfigurationSourceProvider
    intent: Delete a configuration source provider
    question: How do I remove a source provider I no longer use?
  - id: GetConfigurationSourceProvider
    intent: Get a configuration source provider
    question: What are the details of one source provider?
  - id: UpdateConfigurationSourceProvider
    intent: Update a configuration source provider
    question: Can I rename a source provider or change its description?
  - id: ChangeConfigurationSourceProviderCompartment
    intent: Move a source provider to another compartment
    question: Can I move a source provider into a different compartment?
  - id: ListJobs
    intent: List jobs for a stack or compartment
    question: What jobs have been run on a particular stack?
  - id: CreateJob
    intent: Create a job on a stack
    question: How do I start a Terraform apply or plan on a stack?
  phrasing_ops: 52
  slug: oracle-resource-manager-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The Scheduled Job API from Oracle — 4 operation(s) for scheduled job.
  name: Oracle Scheduled Job API
  phrasing_intents:
  - id: ListScheduledJobs
    intent: List scheduled jobs
    question: Which scheduled jobs are set up to run OS updates across my managed instances?
  - id: CreateScheduledJob
    intent: Create a scheduled job
    question: How do I schedule an OS update to run on a set of managed instances at a specific time?
  - id: DeleteScheduledJob
    intent: Cancel a scheduled job
    question: How do I stop a scheduled job from running?
  - id: GetScheduledJob
    intent: Get a scheduled job
    question: What operations and next execution time does a scheduled job have?
  - id: UpdateScheduledJob
    intent: Update a scheduled job
    question: How do I change the next execution time of a scheduled job?
  - id: ChangeScheduledJobCompartment
    intent: Move a scheduled job to another compartment
    question: How do I move a scheduled job into a different compartment?
  - id: RunScheduledJobNow
    intent: Run a scheduled job immediately
    question: How do I trigger a recurring scheduled job to run right now?
  phrasing_ops: 7
  slug: oracle-scheduled-job-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The Service Catalog API from Oracle — 18 operation(s) for service catalog.
  name: Oracle Service Catalog API
  phrasing_intents:
  - id: ListApplications
    intent: List applications in a service catalog
    question: Which applications are in a service catalog or my tenancy?
  - id: ListPrivateApplicationPackages
    intent: List packages in a private application
    question: What packages are in a private application?
  - id: GetPrivateApplicationPackage
    intent: Get a private application package
    question: What are the details of one package in a private application?
  - id: GetPrivateApplicationPackageActionDownloadConfig
    intent: Download a private application package's config
    question: Can I download the configuration used to create a private application package?
  - id: ListPrivateApplications
    intent: List private applications in a compartment
    question: Which private applications exist in a compartment?
  - id: CreatePrivateApplication
    intent: Create a private application with a package
    question: How do I create a private application that hosts one package?
  - id: DeletePrivateApplication
    intent: Delete a private application
    question: How do I delete a private application?
  - id: GetPrivateApplication
    intent: Get a private application
    question: What are the details of a private application?
  phrasing_ops: 26
  slug: oracle-service-catalog-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The Subscription API from Oracle — 16 operation(s) for subscription.
  name: Oracle Subscription API
  phrasing_intents:
  - id: ListAssignedSubscriptions
    intent: List subscriptions a compartment consumes
    question: Which subscriptions are assigned to a given compartment?
  - id: GetAssignedSubscription
    intent: Get an assigned subscription
    question: What are the details of one assigned subscription?
  - id: ListAssignedSubscriptionLineItems
    intent: List line items of an assigned subscription
    question: What line items does an assigned subscription own?
  - id: ListSubscriptionMappings
    intent: List mappings between subscriptions and tenancies
    question: Which tenancy is mapped to a given subscription?
  - id: CreateSubscriptionMapping
    intent: Assign a tenancy to a subscription
    question: How do I map a tenancy to a subscription?
  - id: DeleteSubscriptionMapping
    intent: Remove a subscription mapping
    question: How do I unmap a tenancy from a subscription?
  - id: GetSubscriptionMapping
    intent: Get a subscription mapping
    question: What are the details of a subscription mapping?
  - id: ListSubscriptions
    intent: List subscriptions a compartment owns
    question: Which subscriptions does a compartment own?
  phrasing_ops: 22
  slug: oracle-subscription-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The Threat Intel API from Oracle — 5 operation(s) for threat intel.
  name: Oracle Threat Intel API
  phrasing_intents:
  - id: ListIndicatorCounts
    intent: Count threat indicators by type
    question: How many threat indicators exist in my Oracle Cloud tenancy?
  - id: ListIndicators
    intent: Search threat indicators
    question: Is a particular IP address or domain on the threat intelligence list?
  - id: SummarizeIndicators
    intent: Summarize indicators with advanced search
    question: Can I summarize indicators seen by a particular source?
  - id: GetIndicator
    intent: Get a threat indicator's details
    question: What details are known about one threat indicator?
  - id: ListThreatTypes
    intent: List threat types for filtering
    question: Which threat types can I filter indicators by?
  phrasing_ops: 5
  slug: oracle-threat-intel-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The usage limits API from Oracle — 1 operation(s) for usage limits.
  name: Oracle usage limits API
  phrasing_intents:
  - id: ListUsageLimits
    intent: List usage limits for a subscription
    question: What are the usage limits on my subscription?
  phrasing_ops: 1
  slug: oracle-usage-limits-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The Usage Plans API from Oracle — 5 operation(s) for usage plans.
  name: Oracle Usage Plans API
  phrasing_intents:
  - id: ListUsagePlans
    intent: List API usage plans
    question: Which API usage plans exist in my compartment?
  - id: CreateUsagePlan
    intent: Create an API usage plan
    question: How do I create a usage plan with a set of entitlements?
  - id: DeleteUsagePlan
    intent: Delete an API usage plan
    question: How do I delete a usage plan I provisioned?
  - id: GetUsagePlan
    intent: Get an API usage plan
    question: What entitlements does a particular usage plan have?
  - id: UpdateUsagePlan
    intent: Update an API usage plan
    question: How do I change the entitlements on an existing usage plan?
  - id: AddUsagePlanLock
    intent: Lock an API usage plan
    question: How do I put a lock on a usage plan so it can't be changed?
  - id: ChangeUsagePlanCompartment
    intent: Move an API usage plan to another compartment
    question: How do I move a usage plan into a different compartment?
  - id: RemoveUsagePlanLock
    intent: Remove a lock from an API usage plan
    question: How do I remove a lock from a usage plan?
  phrasing_ops: 8
  slug: oracle-usage-plans-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The Vulnerability Scanning API from Oracle — 41 operation(s) for vulnerability scanning.
  name: Oracle Vulnerability Scanning API
  phrasing_intents:
  - id: ListContainerScanRecipes
    intent: List container scan recipes
    question: What container scan recipes are defined in my compartment?
  - id: CreateContainerScanRecipe
    intent: Create a container scan recipe
    question: How do I define a recipe that scans for specific container security issues?
  - id: DeleteContainerScanRecipe
    intent: Delete a container scan recipe
    question: How do I remove an image scan recipe I no longer use?
  - id: GetContainerScanRecipe
    intent: Get a container scan recipe
    question: What settings does a particular container scan recipe use?
  - id: UpdateContainerScanRecipe
    intent: Update a container scan recipe
    question: How do I change the settings of an existing container scan recipe?
  - id: ChangeContainerScanRecipeCompartment
    intent: Move a container scan recipe to another compartment
    question: How do I move a container scan recipe into a different compartment?
  - id: ListContainerScanResults
    intent: List container scan results
    question: Which container images had vulnerabilities found in my compartment?
  - id: DeleteContainerScanResult
    intent: Delete a container scan result
    question: Can I delete an old container scan result?
  phrasing_ops: 58
  slug: oracle-vulnerability-scanning-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The Work Requests API from Oracle — 4 operation(s) for work requests.
  name: Oracle Work Requests API
  phrasing_intents:
  - id: ListWorkRequests
    intent: List work requests in a compartment
    question: Which long-running work requests are running in my compartment?
  - id: CancelWorkRequest
    intent: Cancel a work request
    question: Can I cancel a work request that is still running?
  - id: GetWorkRequest
    intent: Get the status of a work request
    question: Has my long-running work request finished yet?
  - id: ListWorkRequestErrors
    intent: List errors from a work request
    question: Where do I see the errors that a work request failed with?
  - id: ListWorkRequestLogs
    intent: List logs from a work request
    question: Can I read the log output of a work request?
  phrasing_ops: 5
  slug: oracle-work-requests-api
- baseURL: https://{host}:{port}/ords/
  baseurl_source: declared
  description: The workRequest API from Oracle — 5 operation(s) for workrequest.
  name: Oracle Work Request API
  phrasing_intents:
  - id: ListWorkRequests
    intent: List work requests in a compartment
    question: Which long-running work requests have been submitted in a compartment?
  - id: GetWorkRequest
    intent: Get the status of a work request
    question: Has my long-running work request finished yet?
  - id: CancelWorkRequest
    intent: Cancel a work request
    question: Can I cancel a work request that is still running?
  - id: ListWorkRequestErrors
    intent: List errors for a work request
    question: Which targets failed in my work request?
  - id: ListWorkRequestLogs
    intent: List logs for a work request
    question: What did my work request log while it ran?
  - id: RerunWorkRequest
    intent: Rerun a failed work request
    question: Can I retry a work request that failed on some targets?
  phrasing_ops: 6
  slug: oracle-workrequest-api
arazzos:
- description: Verify an instance is stopped, capture a custom image from it, then poll until the image is available.
  name: Oracle OCI Create Custom Image from Instance
  slug: oracle-create-custom-image-from-instance-workflow
- description: Read an image, rename it with a deprecated marker, then delete it under an ETag guard.
  name: Oracle OCI Deprecate and Delete Custom Image
  slug: oracle-deprecate-and-delete-image-workflow
- description: Search a compartment for an instance matching a display name and fetch its full details.
  name: Oracle OCI Find Compute Instance by Display Name
  slug: oracle-find-instance-by-name-workflow
- description: Launch a new compute instance, poll until it is running, then read its VNIC attachments.
  name: Oracle OCI Launch and Verify Compute Instance
  slug: oracle-launch-and-verify-instance-workflow
- description: Pick an image, list only the shapes compatible with it, launch an instance, and read it back.
  name: Oracle OCI Provision Image-Compatible Instance
  slug: oracle-provision-image-compatible-instance-workflow
- description: Read an instance, send the SOFTRESET action, then poll until it returns to RUNNING.
  name: Oracle OCI Soft-Reboot Compute Instance
  slug: oracle-reboot-instance-workflow
- description: Read an instance to capture its ETag, then update its display name with an optimistic concurrency guard.
  name: Oracle OCI Rename Compute Instance
  slug: oracle-rename-instance-workflow
- description: Read an instance, update its flexible shape OCPU and memory configuration, then read it back to confirm.
  name: Oracle OCI Resize Flexible Compute Instance
  slug: oracle-resize-flex-instance-workflow
- description: List available shapes, find a matching image, then launch an instance using both.
  name: Oracle OCI Select Shape and Image then Launch
  slug: oracle-select-shape-and-launch-workflow
- description: Read a stopped instance, send the START action, then poll until it reports RUNNING.
  name: Oracle OCI Start Compute Instance
  slug: oracle-start-instance-workflow
- description: Read an instance, send the STOP action, then poll until it reports STOPPED.
  name: Oracle OCI Stop Compute Instance
  slug: oracle-stop-instance-workflow
- description: Read an image, update its display name and freeform tags, then list images to confirm the new name is visible.
  name: Oracle OCI Tag and Verify Custom Image
  slug: oracle-tag-and-verify-image-workflow
- description: Read an instance and its volume attachments, then terminate it while preserving the boot volume.
  name: Oracle OCI Terminate Compute Instance Safely
  slug: oracle-terminate-instance-safely-workflow
- description: Read an instance, find an active console connection for it, and if none exists fall back to a diagnostic reboot.
  name: Oracle OCI Troubleshoot Instance via Console Connection
  slug: oracle-troubleshoot-instance-console-workflow
artifact_total: 1149
collections:
- collection_type: postman
  name: Oracle OCI Compute API
  slug: postman-oci-compute-api
- collection_type: open
  name: API Collection
  slug: open-harvest-manifest
- collection_type: open
  name: Oracle OCI Compute API
  slug: open-oci-compute-api
- collection_type: open
  name: Access Governance Access Governance CP API
  slug: open-oracle-accessgovernancecp-api
- collection_type: open
  name: Managed Access Access Request API
  slug: open-oracle-accessrequest-api
- collection_type: open
  name: Operator Access Control Access Requests API
  slug: open-oracle-accessrequests-api
- collection_type: open
  name: Marketplace Service Account API
  slug: open-oracle-account-api
- collection_type: open
  name: Control Plane AI Data Platform API
  slug: open-oracle-aidataplatform-api
- collection_type: open
  name: Document Understanding AI Service Document API
  slug: open-oracle-aiservicedocument-api
- collection_type: open
  name: Language AI Service Language API
  slug: open-oracle-aiservicelanguage-api
- collection_type: open
  name: Speech AI Service Speech API
  slug: open-oracle-aiservicespeech-api
- collection_type: open
  name: Vision AI Service Vision API
  slug: open-oracle-aiservicevision-api
- collection_type: open
  name: Analytics API
  slug: open-oracle-analytics-api
- collection_type: open
  name: Announcements Service Announcement API
  slug: open-oracle-announcement-api
- collection_type: open
  name: Announcements Service Announcements Preferences API
  slug: open-oracle-announcementspreferences-api
- collection_type: open
  name: Announcements Service Announcement Subscription API
  slug: open-oracle-announcementsubscription-api
- collection_type: open
  name: API Gateway API
  slug: open-oracle-apigateway-api
- collection_type: open
  name: Oracle API Access Control API Metadata API
  slug: open-oracle-apimetadata-api
- collection_type: open
  name: Application Performance Monitoring Control Plane Apm Domain API
  slug: open-oracle-apmdomain-api
- collection_type: open
  name: APM Availability Monitoring Apm Synthetic API
  slug: open-oracle-apmsynthetic-api
- collection_type: open
  name: Application Dependency Management API
  slug: open-oracle-applicationdependencymanagement-api
- collection_type: open
  name: Resource Discovery and Monitoring Control Appmgmt Control API
  slug: open-oracle-appmgmtcontrol-api
- collection_type: open
  name: Managed Access Approval Template API
  slug: open-oracle-approvaltemplate-api
- collection_type: open
  name: Container Images Artifacts API
  slug: open-oracle-artifacts-api
- collection_type: open
  name: Application Performance Monitoring Trace Explorer Attributes API
  slug: open-oracle-attributes-api
- collection_type: open
  name: Audit API
  slug: open-oracle-audit-api
- collection_type: open
  name: Auto Scaling API
  slug: open-oracle-autoscaling-api
- collection_type: open
  name: Bastion API
  slug: open-oracle-bastion-api
- collection_type: open
  name: Batch Batch Computing API
  slug: open-oracle-batchcomputing-api
- collection_type: open
  name: Big Data Service Bds API
  slug: open-oracle-bds-api
- collection_type: open
  name: Usage Proxy Billing Schedule API
  slug: open-oracle-billingschedule-api
- collection_type: open
  name: Control Plane Blockchain Platform API
  slug: open-oracle-blockchainplatform-api
- collection_type: open
  name: Core Services Blockstorage API
  slug: open-oracle-blockstorage-api
- collection_type: open
  name: Budgets Budget API
  slug: open-oracle-budget-api
- collection_type: open
  name: Oracle Cloud VMware Solution Byol API
  slug: open-oracle-byol-api
- collection_type: open
  name: Oracle Cloud VMware Solution Byol Allocation API
  slug: open-oracle-byolallocation-api
- collection_type: open
  name: Generative AI Service NL2SQL Cancel Enrichment Job API
  slug: open-oracle-cancelenrichmentjob-api
- collection_type: open
  name: OCI Control Center Capacity Management API
  slug: open-oracle-capacitymanagement-api
- collection_type: open
  name: Service Retrieval Certificates API
  slug: open-oracle-certificates-api
- collection_type: open
  name: Certificates Service Management Certificates Management API
  slug: open-oracle-certificatesmanagement-api
- collection_type: open
  name: MySQL Database Service Channels API
  slug: open-oracle-channels-api
- collection_type: open
  name: Oracle Cloud My Services Cloud Account Resource API
  slug: open-oracle-cloudaccountresource-api
- collection_type: open
  name: Oracle Cloud My Services Cloud Accounts Resource API
  slug: open-oracle-cloudaccountsresource-api
- collection_type: open
  name: Security Zones Cloud Guard API
  slug: open-oracle-cloudguard-api
- collection_type: open
  name: Oracle Cloud VMware Solution Cluster API
  slug: open-oracle-cluster-api
- collection_type: open
  name: Cluster Placement Groups Cluster Placement Groups CP API
  slug: open-oracle-clusterplacementgroupscp-api
- collection_type: open
  name: Usage Proxy Commitment API
  slug: open-oracle-commitment-api
- collection_type: open
  name: Oracle Cloud Bridge Common API
  slug: open-oracle-common-api
- collection_type: open
  name: Core Services Compute API
  slug: open-oracle-compute-api
- collection_type: open
  name: Compute Cloud@Customer Compute Cloud At Customer API
  slug: open-oracle-computecloudatcustomer-api
- collection_type: open
  name: Usage Proxy Computed Usage API
  slug: open-oracle-computedusage-api
- collection_type: open
  name: Oracle Cloud Agent Compute Instance Agent API
  slug: open-oracle-computeinstanceagent-api
- collection_type: open
  name: Core Services Compute Management API
  slug: open-oracle-computemanagement-api
- collection_type: open
  name: Application Performance Monitoring Configuration Config API
  slug: open-oracle-config-api
- collection_type: open
  name: Connector Hub Connector Plugins API
  slug: open-oracle-connectorplugins-api
- collection_type: open
  name: Kubernetes Engine Container Engine API
  slug: open-oracle-containerengine-api
- collection_type: open
  name: Container Instance API
  slug: open-oracle-containerinstance-api
- collection_type: open
  name: Container Registry API
  slug: open-oracle-containerregistry-api
- collection_type: open
  name: Oracle Cost Ad API
  slug: open-oracle-costad-api
- collection_type: open
  name: Dashboards Dashboard API
  slug: open-oracle-dashboard-api
- collection_type: open
  name: Dashboards Dashboard Group API
  slug: open-oracle-dashboardgroup-api
- collection_type: open
  name: ManagementDashboard Dashx APIS API
  slug: open-oracle-dashxapis-api
- collection_type: open
  name: Service Database API
  slug: open-oracle-database-api
- collection_type: open
  name: Database Migration API
  slug: open-oracle-databasemigration-api
- collection_type: open
  name: Oracle Database Autonomous Recovery Service Database Recovery API
  slug: open-oracle-databaserecovery-api
- collection_type: open
  name: Database Tools API
  slug: open-oracle-databasetools-api
- collection_type: open
  name: Database Tools Runtime API
  slug: open-oracle-databasetoolsruntime-api
- collection_type: open
  name: Data Catalog API
  slug: open-oracle-datacatalog-api
- collection_type: open
  name: Data Flow API
  slug: open-oracle-dataflow-api
- collection_type: open
  name: Data Infrastructure Cloud@Customer Service Datainfracc API
  slug: open-oracle-datainfracc-api
- collection_type: open
  name: Data Integration API
  slug: open-oracle-dataintegration-api
- collection_type: open
  name: Data Labeling API
  slug: open-oracle-datalabeling-api
- collection_type: open
  name: Data Labeling Management API
  slug: open-oracle-datalabelingmanagement-api
- collection_type: open
  name: Fusion Applications Environment Management Data Masking Activity API
  slug: open-oracle-datamaskingactivity-api
- collection_type: open
  name: Identity and Access Management Data Plane Dataplane API
  slug: open-oracle-dataplane-api
- collection_type: open
  name: Data Safe API
  slug: open-oracle-datasafe-api
- collection_type: open
  name: Data Science API
  slug: open-oracle-datascience-api
- collection_type: open
  name: Oracle Cloud VMware Solution Datastore API
  slug: open-oracle-datastore-api
- collection_type: open
  name: Oracle Cloud VMware Solution Datastore Cluster API
  slug: open-oracle-datastorecluster-api
- collection_type: open
  name: MySQL Database Service Db Backups API
  slug: open-oracle-dbbackups-api
- collection_type: open
  name: Database Management Db Management API
  slug: open-oracle-dbmanagement-api
- collection_type: open
  name: Oracle Database MultiCloud Data Plane Integration Db Multicloud Aws Provider API
  slug: open-oracle-dbmulticloudawsprovider-api
- collection_type: open
  name: Oracle Database MultiCloud Data Plane Integration Db Multicloud GCP Provider API
  slug: open-oracle-dbmulticloudgcpprovider-api
- collection_type: open
  name: MySQL Database Service Db System API
  slug: open-oracle-dbsystem-api
- collection_type: open
  name: Oracle Delegate Access Control API
  slug: open-oracle-delegateaccesscontrol-api
- collection_type: open
  name: OCI Control Center Capacity Management Demand Signal API
  slug: open-oracle-demandsignal-api
- collection_type: open
  name: Gateway Deployment API
  slug: open-oracle-deployment-api
- collection_type: open
  name: Secure Desktops Desktop Service API
  slug: open-oracle-desktopservice-api
- collection_type: open
  name: Devops API
  slug: open-oracle-devops-api
- collection_type: open
  name: Database Management Diagnosability API
  slug: open-oracle-diagnosability-api
- collection_type: open
  name: Full Stack Disaster Recovery API
  slug: open-oracle-disasterrecovery-api
- collection_type: open
  name: Oracle Cloud Bridge Discovery API
  slug: open-oracle-discovery-api
- collection_type: open
  name: Globally Distributed Database Distributed Autonomous Db Service API
  slug: open-oracle-distributedautonomousdbservice-api
- collection_type: open
  name: Globally Distributed Database Distributed Db Private Endpoint Service API
  slug: open-oracle-distributeddbprivateendpointservice-api
- collection_type: open
  name: Globally Distributed Database Distributed Db Service API
  slug: open-oracle-distributeddbservice-api
- collection_type: open
  name: Globally Distributed Database Distributed Db Work Request Service API
  slug: open-oracle-distributeddbworkrequestservice-api
- collection_type: open
  name: Email Delivery ${dkim Tag} ${dkim Tag} API
  slug: open-oracle-dkim-tag-api
- collection_type: open
  name: Dns API
  slug: open-oracle-dns-api
- collection_type: open
  name: Pre-Built Function Document Generator Documentgenerator API
  slug: open-oracle-documentgenerator-api
- collection_type: open
  name: Oracle Domain API
  slug: open-oracle-domain-api
- collection_type: open
  name: Oracle Domain Governance API
  slug: open-oracle-domaingovernance-api
- collection_type: open
  name: OS Management Hub Dynamic Set API
  slug: open-oracle-dynamicset-api
- collection_type: open
  name: Vault Key Management Ekm API
  slug: open-oracle-ekm-api
- collection_type: open
  name: Email Delivery ${email Configuration Tag} ${email Configuration Tag} API
  slug: open-oracle-email-configuration-tag-api
- collection_type: open
  name: Email Delivery ${email Domain Tag} ${email Domain Tag} API
  slug: open-oracle-email-domain-tag-api
- collection_type: open
  name: Email Delivery ${email Ippool Tag} ${email Ippool Tag} API
  slug: open-oracle-email-ippool-tag-api
- collection_type: open
  name: Email Delivery ${email Return Path Tag} ${email Return Path Tag} API
  slug: open-oracle-email-return-path-tag-api
- collection_type: open
  name: Oracle Esxi Host API
  slug: open-oracle-esxihost-api
- collection_type: open
  name: OS Management Hub Event API
  slug: open-oracle-event-api
- collection_type: open
  name: Events API
  slug: open-oracle-events-api
- collection_type: open
  name: File Storage API
  slug: open-oracle-filestorage-api
- collection_type: open
  name: Fleet Application Management Service Fleet Apps Management API
  slug: open-oracle-fleetappsmanagement-api
- collection_type: open
  name: Fleet Application Management Service Fleet Apps Management Admin API
  slug: open-oracle-fleetappsmanagementadmin-api
- collection_type: open
  name: Fleet Application Management Service Fleet Apps Management Catalog API
  slug: open-oracle-fleetappsmanagementcatalog-api
- collection_type: open
  name: Fleet Application Management Service Fleet Apps Management Maintenance Window API
  slug: open-oracle-fleetappsmanagementmaintenancewindow-api
- collection_type: open
  name: Fleet Application Management Service Fleet Apps Management Operations API
  slug: open-oracle-fleetappsmanagementoperations-api
- collection_type: open
  name: Fleet Application Management Service Fleet Apps Management Provision API
  slug: open-oracle-fleetappsmanagementprovision-api
- collection_type: open
  name: Fleet Application Management Service Fleet Apps Management Runbooks API
  slug: open-oracle-fleetappsmanagementrunbooks-api
- collection_type: open
  name: Fleet Application Management Service Fleet Apps Management Work Request API
  slug: open-oracle-fleetappsmanagementworkrequest-api
- collection_type: open
  name: Exadata Fleet Update service Fleet Software Update API
  slug: open-oracle-fleetsoftwareupdate-api
- collection_type: open
  name: Functions Service Functions Invoke API
  slug: open-oracle-functionsinvoke-api
- collection_type: open
  name: Functions Service Functions Management API
  slug: open-oracle-functionsmanagement-api
- collection_type: open
  name: Fusion Applications Environment Management Fusion Environment API
  slug: open-oracle-fusionenvironment-api
- collection_type: open
  name: Fusion Applications Environment Management Fusion Environment Family API
  slug: open-oracle-fusionenvironmentfamily-api
- collection_type: open
  name: API Gateway API
  slug: open-oracle-gateway-api
- collection_type: open
  name: Generative AI Service NL2SQL Generate Enrichment Job API
  slug: open-oracle-generateenrichmentjob-api
- collection_type: open
  name: Generative AI Service NL2SQL Generate Sql From Nl Job API
  slug: open-oracle-generatesqlfromnljob-api
- collection_type: open
  name: Service Management Generative AI API
  slug: open-oracle-generativeai-api
- collection_type: open
  name: Generative AI Agents Management Generative AI Agent API
  slug: open-oracle-generativeaiagent-api
- collection_type: open
  name: Generative AI Agents Client Generative AI Agent Runtime API
  slug: open-oracle-generativeaiagentruntime-api
- collection_type: open
  name: Generative AI Service Inference Generative AI Inference API
  slug: open-oracle-generativeaiinference-api
- collection_type: open
  name: Generic Artifacts Content API
  slug: open-oracle-genericartifactscontent-api
- collection_type: open
  name: Generative AI Service NL2SQL Get Enrichment Job API
  slug: open-oracle-getenrichmentjob-api
- collection_type: open
  name: Golden Gate API
  slug: open-oracle-goldengate-api
- collection_type: open
  name: Oracle Governance API
  slug: open-oracle-governance-api
- collection_type: open
  name: Usage Proxy Greetings API
  slug: open-oracle-greetings-api
- collection_type: open
  name: Health Checks API
  slug: open-oracle-healthchecks-api
- collection_type: open
  name: Access Management Service Identity API
  slug: open-oracle-identity-api
- collection_type: open
  name: Identity Domains API
  slug: open-oracle-identitydomains-api
- collection_type: open
  name: Support Management Incident API
  slug: open-oracle-incident-api
- collection_type: open
  name: Oracle Integration Integration Instance API
  slug: open-oracle-integrationinstance-api
- collection_type: open
  name: Oracle Cloud Bridge Inventory API
  slug: open-oracle-inventory-api
- collection_type: open
  name: Usage Proxy Invoice Summary API
  slug: open-oracle-invoicesummary-api
- collection_type: open
  name: Internet of Things Iot API
  slug: open-oracle-iot-api
- collection_type: open
  name: Java Management Service Java Download API
  slug: open-oracle-javadownload-api
- collection_type: open
  name: Fleets Java Management Service API
  slug: open-oracle-javamanagementservice-api
- collection_type: open
  name: Java Management Service Utilities Jms Utils API
  slug: open-oracle-jmsutils-api
- collection_type: open
  name: Oracle Streaming with Apache Kafka (OSAK) Kafka Cluster API
  slug: open-oracle-kafkacluster-api
- collection_type: open
  name: Vault Key Management Kms Crypto API
  slug: open-oracle-kmscrypto-api
- collection_type: open
  name: Vault Key Management Kms Hsm Cluster API
  slug: open-oracle-kmshsmcluster-api
- collection_type: open
  name: Vault Key Management Kms Management API
  slug: open-oracle-kmsmanagement-api
- collection_type: open
  name: Vault Key Management Kms Vault API
  slug: open-oracle-kmsvault-api
- collection_type: open
  name: License Manager API
  slug: open-oracle-licensemanager-api
- collection_type: open
  name: OS Management Hub Lifecycle Environment API
  slug: open-oracle-lifecycleenvironment-api
- collection_type: open
  name: Service Limits API
  slug: open-oracle-limits-api
- collection_type: open
  name: Limits Increase API
  slug: open-oracle-limitsincrease-api
- collection_type: open
  name: Oracle Link API
  slug: open-oracle-link-api
- collection_type: open
  name: Organizations Link Features API
  slug: open-oracle-linkfeatures-api
- collection_type: open
  name: Generative AI Service NL2SQL List Enrichment Jobs API
  slug: open-oracle-listenrichmentjobs-api
- collection_type: open
  name: Load Balancing Load Balancer API
  slug: open-oracle-loadbalancer-api
- collection_type: open
  name: Managed Access Lockbox API
  slug: open-oracle-lockbox-api
- collection_type: open
  name: Managed Access Lockbox Access Context Attribute API
  slug: open-oracle-lockboxaccesscontextattribute-api
- collection_type: open
  name: Log Analytics API
  slug: open-oracle-loganalytics-api
- collection_type: open
  name: Ingestion Logging API
  slug: open-oracle-logging-api
- collection_type: open
  name: Logging Management API
  slug: open-oracle-loggingmanagement-api
- collection_type: open
  name: Logging Search Log Search API
  slug: open-oracle-logsearch-api
- collection_type: open
  name: File Storage with Lustre Lustre File Storage API
  slug: open-oracle-lustrefilestorage-api
- collection_type: open
  name: OCI Managed Services for Mac Mac Device API
  slug: open-oracle-macdevice-api
- collection_type: open
  name: OCI Managed Services for Mac Mac Order API
  slug: open-oracle-macorder-api
- collection_type: open
  name: OS Management Hub Managed Instance API
  slug: open-oracle-managedinstance-api
- collection_type: open
  name: OS Management Hub Managed Instance Group API
  slug: open-oracle-managedinstancegroup-api
- collection_type: open
  name: Database Management Managed My Sql Databases API
  slug: open-oracle-managedmysqldatabases-api
- collection_type: open
  name: Digital Assistant Service Instance Management API
  slug: open-oracle-management-api
- collection_type: open
  name: Management Agent API
  slug: open-oracle-managementagent-api
- collection_type: open
  name: Oracle Cloud VMware Solution Management Appliance API
  slug: open-oracle-managementappliance-api
- collection_type: open
  name: OS Management Hub Management Station API
  slug: open-oracle-managementstation-api
- collection_type: open
  name: Service Marketplace API
  slug: open-oracle-marketplace-api
- collection_type: open
  name: MarketplacePublisherService Marketplace Publisher API
  slug: open-oracle-marketplacepublisher-api
- collection_type: open
  name: Media Services API
  slug: open-oracle-mediaservices-api
- collection_type: open
  name: Media Services Media Stream API
  slug: open-oracle-mediastream-api
- collection_type: open
  name: Oracle Multicloud Metadata API
  slug: open-oracle-metadata-api
- collection_type: open
  name: Oracle Cloud Migrations Migration API
  slug: open-oracle-migration-api
- collection_type: open
  name: Resource Analytics Monitored Region API
  slug: open-oracle-monitoredregion-api
- collection_type: open
  name: Monitoring API
  slug: open-oracle-monitoring-api
- collection_type: open
  name: Oracle Database MultiCloud Data Plane Integration Multi Cloud Resource Discovery API
  slug: open-oracle-multicloudresourcediscovery-api
- collection_type: open
  name: Oracle Multicloud Multicloud Resources API
  slug: open-oracle-multicloudresources-api
- collection_type: open
  name: Oracle Multicloud Multi Clouds Metadata API
  slug: open-oracle-multicloudsmetadata-api
- collection_type: open
  name: Oracle Multicloud Multicloudsubscriptions API
  slug: open-oracle-multicloudsubscriptions-api
- collection_type: open
  name: MySQL Database Service Mysqlaas API
  slug: open-oracle-mysqlaas-api
- collection_type: open
  name: Oracle Network Firewall API
  slug: open-oracle-networkfirewall-api
- collection_type: open
  name: Network Load Balancer API
  slug: open-oracle-networkloadbalancer-api
- collection_type: open
  name: Database Nosql API
  slug: open-oracle-nosql-api
- collection_type: open
  name: Notifications Notification Control Plane API
  slug: open-oracle-notificationcontrolplane-api
- collection_type: open
  name: Notifications Notification Data Plane API
  slug: open-oracle-notificationdataplane-api
- collection_type: open
  name: Oracle Object Storage API
  slug: open-oracle-objectstorage-api
- collection_type: open
  name: Oracle Cloud Bridge Ocb Agent Svc API
  slug: open-oracle-ocbagentsvc-api
- collection_type: open
  name: OCI Control Center Demand Signal Occ Demand Signal API
  slug: open-oracle-occdemandsignal-api
- collection_type: open
  name: OCI Control Center Demand Signal Occ Metric Alarm API
  slug: open-oracle-occmetricalarm-api
- collection_type: open
  name: OCI Control Center Occ Metrics API
  slug: open-oracle-occmetrics-api
- collection_type: open
  name: Oracle Content Management Oce Instance API
  slug: open-oracle-oceinstance-api
- collection_type: open
  name: OCI Cache Oci Cache Backup API
  slug: open-oracle-ocicachebackup-api
- collection_type: open
  name: OCI Cache Oci Cache Config Set API
  slug: open-oracle-ocicacheconfigset-api
- collection_type: open
  name: OCI Cache Oci Cache Default Config Set API
  slug: open-oracle-ocicachedefaultconfigset-api
- collection_type: open
  name: OCI Cache Oci Cache User API
  slug: open-oracle-ocicacheuser-api
- collection_type: open
  name: Digital Assistant Service Instance Oda API
  slug: open-oracle-oda-api
- collection_type: open
  name: Digital Assistant Service Instance Odapackage API
  slug: open-oracle-odapackage-api
- collection_type: open
  name: Oracle Multicloud Omhub Network Anchor API
  slug: open-oracle-omhubnetworkanchor-api
- collection_type: open
  name: Oracle Multicloud Omhub Resource Anchor API
  slug: open-oracle-omhubresourceanchor-api
- collection_type: open
  name: OS Management Hub Onboarding API
  slug: open-oracle-onboarding-api
- collection_type: open
  name: Process Automation Opa Instance API
  slug: open-oracle-opainstance-api
- collection_type: open
  name: OpenSearch Service Opensearch Cluster API
  slug: open-oracle-opensearchcluster-api
- collection_type: open
  name: OpenSearch Service Opensearch Cluster Backup API
  slug: open-oracle-opensearchclusterbackup-api
- collection_type: open
  name: OpenSearch Service Opensearch Cluster Pipeline API
  slug: open-oracle-opensearchclusterpipeline-api
- collection_type: open
  name: Oracle Cloud My Services Operation Resource API
  slug: open-oracle-operationresource-api
- collection_type: open
  name: Ops Insights Operations Insights API
  slug: open-oracle-operationsinsights-api
- collection_type: open
  name: Oracle Cloud My Services Operations Resource API
  slug: open-oracle-operationsresource-api
- collection_type: open
  name: Operator Access Control Operator Actions API
  slug: open-oracle-operatoractions-api
- collection_type: open
  name: Operator Access Control Operator Control API
  slug: open-oracle-operatorcontrol-api
- collection_type: open
  name: Operator Access Control Operator Control Assignment API
  slug: open-oracle-operatorcontrolassignment-api
- collection_type: open
  name: Cloud Advisor Optimizer API
  slug: open-oracle-optimizer-api
- collection_type: open
  name: Oracle Database MultiCloud Data Plane Integration Oracle DB Azure Blob Container API
  slug: open-oracle-oracledbazureblobcontainer-api
- collection_type: open
  name: Oracle Database MultiCloud Data Plane Integration Oracle DB Azure Blob Mount API
  slug: open-oracle-oracledbazureblobmount-api
- collection_type: open
  name: Oracle Database MultiCloud Data Plane Integration Oracle DB Azure Connector API
  slug: open-oracle-oracledbazureconnector-api
- collection_type: open
  name: Oracle Database MultiCloud Data Plane Integration Oracle Db Azure Key API
  slug: open-oracle-oracledbazurekey-api
- collection_type: open
  name: Oracle Database MultiCloud Data Plane Integration Oracle Db Azure Vault API
  slug: open-oracle-oracledbazurevault-api
- collection_type: open
  name: Oracle Database MultiCloud Data Plane Integration Oracle Db Azure Vault Association API
  slug: open-oracle-oracledbazurevaultassociation-api
- collection_type: open
  name: Oracle Orders API
  slug: open-oracle-orders-api
- collection_type: open
  name: Oracle Organization API
  slug: open-oracle-organization-api
- collection_type: open
  name: Usage Proxy Organization Subscription API
  slug: open-oracle-organizationsubscription-api
- collection_type: open
  name: Managed Access Partner API
  slug: open-oracle-partner-api
- collection_type: open
  name: SELF Service Partner Integeration API
  slug: open-oracle-partnerintegeration-api
- collection_type: open
  name: Database Management Perfhub API
  slug: open-oracle-perfhub-api
- collection_type: open
  name: Oracle Cloud Agent Plugin API
  slug: open-oracle-plugin-api
- collection_type: open
  name: Oracle Cloud Agent Pluginconfig API
  slug: open-oracle-pluginconfig-api
- collection_type: open
  name: PGSQL Control Plane Postgresql API
  slug: open-oracle-postgresql-api
- collection_type: open
  name: Control Plane Private Service Access API
  slug: open-oracle-privateserviceaccess-api
- collection_type: open
  name: Oracle API Access Control Privileged API Control API
  slug: open-oracle-privilegedapicontrol-api
- collection_type: open
  name: Oracle API Access Control Privileged API Requests API
  slug: open-oracle-privilegedapirequests-api
- collection_type: open
  name: Oracle API Access Control Privileged API Work Request API
  slug: open-oracle-privilegedapiworkrequest-api
- collection_type: open
  name: Oracle Cloud My Services Purchase Entitlement Resource API
  slug: open-oracle-purchaseentitlementresource-api
- collection_type: open
  name: Oracle Cloud My Services Purchase Entitlements Resource API
  slug: open-oracle-purchaseentitlementsresource-api
- collection_type: open
  name: Application Performance Monitoring Trace Explorer Query API
  slug: open-oracle-query-api
- collection_type: open
  name: Queue API
  slug: open-oracle-queue-api
- collection_type: open
  name: Queue Queue Admin API
  slug: open-oracle-queueadmin-api
- collection_type: open
  name: Service Limits Quotas API
  slug: open-oracle-quotas-api
- collection_type: open
  name: Usage Proxy Ratecard API
  slug: open-oracle-ratecard-api
- collection_type: open
  name: Oracle Recipient Invitation API
  slug: open-oracle-recipientinvitation-api
- collection_type: open
  name: Web Application Acceleration and Security Services Redirect API
  slug: open-oracle-redirect-api
- collection_type: open
  name: OCI Cache Redis Cluster API
  slug: open-oracle-rediscluster-api
- collection_type: open
  name: OCI Cache Redis Identity API
  slug: open-oracle-redisidentity-api
- collection_type: open
  name: Fusion Applications Environment Management Refresh Activity API
  slug: open-oracle-refreshactivity-api
- collection_type: open
  name: MySQL Database Service Replicas API
  slug: open-oracle-replicas-api
- collection_type: open
  name: OS Management Hub Reporting Managed Instance API
  slug: open-oracle-reportingmanagedinstance-api
- collection_type: open
  name: Resource Analytics Resource Analytics Instance API
  slug: open-oracle-resourceanalyticsinstance-api
- collection_type: open
  name: Resource Manager API
  slug: open-oracle-resourcemanager-api
- collection_type: open
  name: Usage Proxy Resources API
  slug: open-oracle-resources-api
- collection_type: open
  name: Search Service Resource Search API
  slug: open-oracle-resourcesearch-api
- collection_type: open
  name: Usage Proxy Rewards API
  slug: open-oracle-rewards-api
- collection_type: open
  name: RoverCloudService Rover Cluster API
  slug: open-oracle-rovercluster-api
- collection_type: open
  name: RoverCloudService Rover Entitlement API
  slug: open-oracle-roverentitlement-api
- collection_type: open
  name: RoverCloudService Rover Node API
  slug: open-oracle-rovernode-api
- collection_type: open
  name: Amazon S3 Compatibility S3 Object Storage API
  slug: open-oracle-s3objectstorage-api
- collection_type: open
  name: Resource Scheduler Schedule API
  slug: open-oracle-schedule-api
- collection_type: open
  name: Fusion Applications Environment Management Scheduled Activity API
  slug: open-oracle-scheduledactivity-api
- collection_type: open
  name: OS Management Hub Scheduled Job API
  slug: open-oracle-scheduledjob-api
- collection_type: open
  name: Oracle Sddc API
  slug: open-oracle-sddc-api
- collection_type: open
  name: Vault Secret Retrieval Secrets API
  slug: open-oracle-secrets-api
- collection_type: open
  name: Security Attribute API
  slug: open-oracle-securityattribute-api
- collection_type: open
  name: Oracle Cloud My Services SE Exadata Security Group Resource API
  slug: open-oracle-seexadatasecuritygroupresource-api
- collection_type: open
  name: Oracle Cloud My Services SE Exadata Security Groups Resource API
  slug: open-oracle-seexadatasecuritygroupsresource-api
- collection_type: open
  name: Email Delivery ${sender Tag} ${sender Tag} API
  slug: open-oracle-sender-tag-api
- collection_type: open
  name: Oracle Sender Invitation API
  slug: open-oracle-senderinvitation-api
- collection_type: open
  name: Announcements Service API
  slug: open-oracle-service-api
- collection_type: open
  name: Fusion Applications Environment Management Service Attachment API
  slug: open-oracle-serviceattachment-api
- collection_type: open
  name: Service Catalog API
  slug: open-oracle-servicecatalog-api
- collection_type: open
  name: Connector Hub Service Connector API
  slug: open-oracle-serviceconnector-api
- collection_type: open
  name: Oracle Cloud My Services Service Definition Resource API
  slug: open-oracle-servicedefinitionresource-api
- collection_type: open
  name: Oracle Cloud My Services Service Definitions Resource API
  slug: open-oracle-servicedefinitionsresource-api
- collection_type: open
  name: Oracle Cloud My Services Service Entitlement Resource API
  slug: open-oracle-serviceentitlementresource-api
- collection_type: open
  name: Oracle Cloud My Services Service Entitlements Resource API
  slug: open-oracle-serviceentitlementsresource-api
- collection_type: open
  name: Oracle Cloud My Services Service Instance Resource API
  slug: open-oracle-serviceinstanceresource-api
- collection_type: open
  name: Oracle Cloud My Services Service Instances Resource API
  slug: open-oracle-serviceinstancesresource-api
- collection_type: open
  name: Service Manager Proxy API
  slug: open-oracle-servicemanagerproxy-api
- collection_type: open
  name: Oracle Cloud My Services SE Service Configuration Resource API
  slug: open-oracle-seserviceconfigurationresource-api
- collection_type: open
  name: Oracle Cloud My Services SE Service Configurations Resource API
  slug: open-oracle-seserviceconfigurationsresource-api
- collection_type: open
  name: RoverCloudService Shape API
  slug: open-oracle-shape-api
- collection_type: open
  name: Oracle Cloud My Services SI Exadata Bursting Resource API
  slug: open-oracle-siexadataburstingresource-api
- collection_type: open
  name: Oracle Cloud My Services SI Exadata Security Group Assignment Resource API
  slug: open-oracle-siexadatasecuritygroupassignmentresource-api
- collection_type: open
  name: Oracle Cloud My Services SI Exadata Security Group Assignments Resource API
  slug: open-oracle-siexadatasecuritygroupassignmentsresource-api
- collection_type: open
  name: Oracle Cloud My Services SI Service Configuration Resource API
  slug: open-oracle-siserviceconfigurationresource-api
- collection_type: open
  name: Oracle Cloud My Services SI Service Configurations Resource API
  slug: open-oracle-siserviceconfigurationsresource-api
- collection_type: open
  name: OS Management Hub Software Source API
  slug: open-oracle-softwaresource-api
- collection_type: open
  name: Database Management Sql Tuning API
  slug: open-oracle-sqltuning-api
- collection_type: open
  name: Stack Monitoring API
  slug: open-oracle-stackmonitoring-api
- collection_type: open
  name: Streaming Stream API
  slug: open-oracle-stream-api
- collection_type: open
  name: Streaming Stream Admin API
  slug: open-oracle-streamadmin-api
- collection_type: open
  name: Email Delivery Submission ${submit Email Tag} ${submit Email Tag} API
  slug: open-oracle-submit-email-tag-api
- collection_type: open
  name: Email Delivery Submission ${submit Raw Email Tag} ${submit Raw Email Tag} API
  slug: open-oracle-submit-raw-email-tag-api
- collection_type: open
  name: Usage Proxy Subscribed Service API
  slug: open-oracle-subscribedservice-api
- collection_type: open
  name: Gateway Subscribers API
  slug: open-oracle-subscribers-api
- collection_type: open
  name: Oracle Subscription API
  slug: open-oracle-subscription-api
- collection_type: open
  name: Email Delivery ${suppression Tag} ${suppression Tag} API
  slug: open-oracle-suppression-tag-api
- collection_type: open
  name: Resource Analytics Tenancy Attachment API
  slug: open-oracle-tenancyattachment-api
- collection_type: open
  name: Threat Intelligence Threatintel API
  slug: open-oracle-threatintel-api
- collection_type: open
  name: Application Performance Monitoring Explorer Trace API
  slug: open-oracle-trace-api
- collection_type: open
  name: Usage Usageapi API
  slug: open-oracle-usageapi-api
- collection_type: open
  name: Usage Proxy Usagelimits API
  slug: open-oracle-usagelimits-api
- collection_type: open
  name: Gateway Usage Plans API
  slug: open-oracle-usageplans-api
- collection_type: open
  name: Fusion Applications Environment Management Vanity Domain API
  slug: open-oracle-vanitydomain-api
- collection_type: open
  name: Vault Secret Management Vaults API
  slug: open-oracle-vaults-api
- collection_type: open
  name: Visual Builder Vb Instance API
  slug: open-oracle-vbinstance-api
- collection_type: open
  name: Visual Builder Studio Vbs Instance API
  slug: open-oracle-vbsinstance-api
- collection_type: open
  name: Core Services Virtual Network API
  slug: open-oracle-virtualnetwork-api
- collection_type: open
  name: Network Monitoring Vn Monitoring API
  slug: open-oracle-vnmonitoring-api
- collection_type: open
  name: Scanning Vulnerability Scanning API
  slug: open-oracle-vulnerabilityscanning-api
- collection_type: open
  name: Web Application Acceleration () Waa API
  slug: open-oracle-waa-api
- collection_type: open
  name: Web Application Acceleration and Security Services Waas API
  slug: open-oracle-waas-api
- collection_type: open
  name: Web Application Firewall () Waf API
  slug: open-oracle-waf-api
- collection_type: open
  name: Weblogic Management Service API
  slug: open-oracle-weblogicmanagementservice-api
- collection_type: open
  name: WebLogic Management Service Weblogic Management Service Configuration API
  slug: open-oracle-weblogicmanagementserviceconfiguration-api
- collection_type: open
  name: Email Delivery ${work Request Tag} ${work Request Tag} API
  slug: open-oracle-work-request-tag-api
- collection_type: open
  name: Oracle Work Request API
  slug: open-oracle-workrequest-api
- collection_type: open
  name: Oracle Work Requests API
  slug: open-oracle-workrequests-api
- collection_type: open
  name: Zero Trust Packet Routing Control Plane Zpr API
  slug: open-oracle-zpr-api
- collection_type: open
  name: Zero Trust Packet Routing Tools Zpr Topology API
  slug: open-oracle-zprtopology-api
common:
- group: build
  href: https://artifacts.apis.io/oracle/cli/oracle-cli.yml
  title: ''
  type: CLI
  url: cli/oracle-cli.yml
- group: other
  href: https://artifacts.apis.io/oracle/overlays/oracle-access-request-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/oracle-access-request-api-phrasing-overlay.yaml
- group: build
  href: https://artifacts.apis.io/oracle/integrations/oracle-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/oracle-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/oracle/finops/oracle-finops.yml
  title: ''
  type: FinOps
  url: finops/oracle-finops.yml
- group: operate
  href: https://artifacts.apis.io/oracle/rate-limits/oracle-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oracle-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/oracle/rules/oracle-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/oracle-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/oracle/rules/oracle-rules.yml
  title: ''
  type: Spectral
  url: rules/oracle-rules.yml
- group: design
  href: https://artifacts.apis.io/oracle/rules/oracle-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/oracle-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/oracle/json-ld/oci-compute-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oci-compute-context.jsonld
- group: design
  href: https://artifacts.apis.io/oracle/vocabulary/oracle-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oracle-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/oracle/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/oracle/data-model/oracle-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oracle-data-model.yml
- group: design
  href: https://artifacts.apis.io/oracle/errors/oracle-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oracle-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oracle/conformance/oracle-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oracle-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oracle/well-known/oracle-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oracle-well-known.yml
- group: other
  href: https://artifacts.apis.io/oracle/hosts/oracle-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oracle-hosts.yml
- group: other
  href: https://artifacts.apis.io/oracle/vendors/oracle-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oracle-vendors.yml
- group: build
  href: https://artifacts.apis.io/oracle/packages/oracle-packages.yml
  title: ''
  type: Packages
  url: packages/oracle-packages.yml
- group: commercial
  href: https://artifacts.apis.io/oracle/plans/oracle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oracle-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://oracle.com
- group: other
  href: https://artifacts.apis.io/oracle/capabilities/oracle-capability-edges.yml
  title: Oracle Business Capability Map
  type: CapabilityMap
  url: capabilities/oracle-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/oracle/agentic-access/oracle-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oracle-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/oracle/security/oracle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oracle-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/oracle/authentication/oracle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oracle-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/oracle/overview
- group: design
  href: https://artifacts.apis.io/oracle/arazzo/oracle-create-custom-image-from-instance-workflow.yml
  title: Oracle OCI Create Custom Image from Instance
  type: Arazzo
  url: arazzo/oracle-create-custom-image-from-instance-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle/arazzo/oracle-deprecate-and-delete-image-workflow.yml
  title: Oracle OCI Deprecate and Delete Custom Image
  type: Arazzo
  url: arazzo/oracle-deprecate-and-delete-image-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle/arazzo/oracle-find-instance-by-name-workflow.yml
  title: Oracle OCI Find Compute Instance by Display Name
  type: Arazzo
  url: arazzo/oracle-find-instance-by-name-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle/arazzo/oracle-launch-and-verify-instance-workflow.yml
  title: Oracle OCI Launch and Verify Compute Instance
  type: Arazzo
  url: arazzo/oracle-launch-and-verify-instance-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle/arazzo/oracle-provision-image-compatible-instance-workflow.yml
  title: Oracle OCI Provision Image-Compatible Instance
  type: Arazzo
  url: arazzo/oracle-provision-image-compatible-instance-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle/arazzo/oracle-reboot-instance-workflow.yml
  title: Oracle OCI Soft-Reboot Compute Instance
  type: Arazzo
  url: arazzo/oracle-reboot-instance-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle/arazzo/oracle-rename-instance-workflow.yml
  title: Oracle OCI Rename Compute Instance
  type: Arazzo
  url: arazzo/oracle-rename-instance-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle/arazzo/oracle-resize-flex-instance-workflow.yml
  title: Oracle OCI Resize Flexible Compute Instance
  type: Arazzo
  url: arazzo/oracle-resize-flex-instance-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle/arazzo/oracle-select-shape-and-launch-workflow.yml
  title: Oracle OCI Select Shape and Image then Launch
  type: Arazzo
  url: arazzo/oracle-select-shape-and-launch-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle/arazzo/oracle-start-instance-workflow.yml
  title: Oracle OCI Start Compute Instance
  type: Arazzo
  url: arazzo/oracle-start-instance-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle/arazzo/oracle-stop-instance-workflow.yml
  title: Oracle OCI Stop Compute Instance
  type: Arazzo
  url: arazzo/oracle-stop-instance-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle/arazzo/oracle-tag-and-verify-image-workflow.yml
  title: Oracle OCI Tag and Verify Custom Image
  type: Arazzo
  url: arazzo/oracle-tag-and-verify-image-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle/arazzo/oracle-terminate-instance-safely-workflow.yml
  title: Oracle OCI Terminate Compute Instance Safely
  type: Arazzo
  url: arazzo/oracle-terminate-instance-safely-workflow.yml
- group: design
  href: https://artifacts.apis.io/oracle/arazzo/oracle-troubleshoot-instance-console-workflow.yml
  title: Oracle OCI Troubleshoot Instance via Console Connection
  type: Arazzo
  url: arazzo/oracle-troubleshoot-instance-console-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/oracle
- group: start
  title: ''
  type: Portal
  url: https://developer.oracle.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.oracle.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oracle.com/
- group: company
  title: ''
  type: Blog
  url: https://blogs.oracle.com/
- group: operate
  title: ''
  type: Support
  url: https://www.oracle.com/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://ocistatus.oraclecloud.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oracle.com/legal/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oracle.com/legal/privacy/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.oracle.com/en-us/iaas/Content/GSG/Concepts/baremetalintro.htm
- group: build
  title: ''
  type: SDKs
  url: https://docs.oracle.com/en-us/iaas/Content/API/Concepts/sdks.htm
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oracle
- group: start
  title: ''
  type: Signup
  url: https://www.oracle.com/cloud/free/
- group: start
  title: ''
  type: Login
  url: https://www.oracle.com/cloud/sign-in.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.oracle.com/cloud/compute/pricing/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.oracle.com/en-us/iaas/releasenotes/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.oracle.com/en-us/iaas/Content/servicechanges.htm
- group: auth
  title: ''
  type: Authentication
  url: https://docs.oracle.com/en-us/iaas/Content/API/Concepts/apisigningkey.htm
- group: build
  title: ''
  type: CLI
  url: https://docs.oracle.com/en-us/iaas/Content/API/Concepts/cliconcepts.htm
- group: start
  title: ''
  type: Console
  url: https://cloud.oracle.com
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/Oracle
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/oracle-cloud-infrastructure
- group: docs
  href: https://artifacts.apis.io/oracle/openapi/_scaffold/oci-compute-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_scaffold/oci-compute-api-openapi.yml
- group: docs
  href: https://artifacts.apis.io/oracle/json-schema/oracle-compute-instance-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/oracle-compute-instance-schema.json
- group: design
  href: https://artifacts.apis.io/oracle/json-ld/oracle-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oracle-context.jsonld
- group: design
  href: https://artifacts.apis.io/oracle/rules/oracle-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/oracle-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/oracle/vocabulary/oracle-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/oracle-vocabulary.yaml
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/oracle/mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/oracle/skills
- group: other
  title: Agile Software
  type: Subsidiary
  url: https://apis.io/providers/agile-software/
- group: other
  title: Amberpoint
  type: Subsidiary
  url: https://apis.io/providers/amberpoint/
- group: other
  title: Oracle Health (Cerner)
  type: Subsidiary
  url: https://apis.io/providers/cerner/
- group: other
  title: Conjectag
  type: Subsidiary
  url: https://apis.io/providers/conjectag/
- group: other
  title: DataFox
  type: Subsidiary
  url: https://apis.io/providers/datafox/
- group: other
  title: Datalogix
  type: Subsidiary
  url: https://apis.io/providers/datalogix/
- group: other
  title: Oracle Eloqua
  type: Subsidiary
  url: https://apis.io/providers/eloqua/
- group: other
  title: GreenBytes
  type: Subsidiary
  url: https://apis.io/providers/greenbytes/
- group: other
  title: Oracle Container Engine for Kubernetes
  type: Subsidiary
  url: https://apis.io/providers/oracle-container-engine/
- group: other
  title: Oracle Database
  type: Subsidiary
  url: https://apis.io/providers/oracle-database/
- group: other
  title: Oracle Essbase
  type: Subsidiary
  url: https://apis.io/providers/oracle-essbase/
- group: other
  title: Oracle Fusion Cloud Applications
  type: Subsidiary
  url: https://apis.io/providers/oracle-fusion/
- group: other
  title: Oracle General Ledger
  type: Subsidiary
  url: https://apis.io/providers/oracle-general-ledger/
- group: other
  title: Oracle Hospitality
  type: Subsidiary
  url: https://apis.io/providers/oracle-hospitality/
- group: other
  title: Oracle Planning
  type: Subsidiary
  url: https://apis.io/providers/oracle-planning/
- group: other
  title: Oracle Primavera
  type: Subsidiary
  url: https://apis.io/providers/oracle-primavera/
- group: other
  title: Oracle Retail
  type: Subsidiary
  url: https://apis.io/providers/oracle-retail/
- group: other
  title: Oracle Siebel
  type: Subsidiary
  url: https://apis.io/providers/oracle-siebel/
- group: other
  title: Oracle Transportation Management
  type: Subsidiary
  url: https://apis.io/providers/oracle-transportation-management/
- group: other
  title: Oracle WebLogic Server
  type: Subsidiary
  url: https://apis.io/providers/oracle-weblogic/
- group: other
  title: Palerra
  type: Subsidiary
  url: https://apis.io/providers/palerra/
- group: other
  title: PeopleSoft
  type: Subsidiary
  url: https://apis.io/providers/peoplesoft/
- group: other
  title: Responsys
  type: Subsidiary
  url: https://apis.io/providers/responsys/
- group: other
  title: TimesTen
  type: Subsidiary
  url: https://apis.io/providers/timesten/
- group: other
  title: Oracle WebLogic Server APIs
  type: Subsidiary
  url: https://apis.io/providers/weblogic/
- group: commercial
  href: https://artifacts.apis.io/oracle/terms/oracle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oracle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oracle/privacy/oracle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oracle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/oracle/eligibility/oracle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oracle-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/oracle/ai-preferences/oracle-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/oracle-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/oracle/data-license/oracle-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oracle-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/oracle/agent-spec
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/oracle/locus
created: '2024-01-01'
description: Collection of Oracle's APIs and developer resources across cloud infrastructure, databases, AI services, SaaS applications, and platform services.
examples:
- key_count: 4
  name: Oci Compute Create Image Details Example
  slug: oci-compute-create-image-details-example
- key_count: 8
  name: Oci Compute Create Vnic Details Example
  slug: oci-compute-create-vnic-details-example
- key_count: 0
  name: Oci Compute Defined Tags Example
  slug: oci-compute-defined-tags-example
- key_count: 4
  name: Oci Compute Error Example
  slug: oci-compute-error-example
- key_count: 0
  name: Oci Compute Freeform Tags Example
  slug: oci-compute-freeform-tags-example
- key_count: 13
  name: Oci Compute Image Example
  slug: oci-compute-image-example
- key_count: 0
  name: Oci Compute Image Lifecycle State Example
  slug: oci-compute-image-lifecycle-state-example
- key_count: 8
  name: Oci Compute Image Source Details Example
  slug: oci-compute-image-source-details-example
- key_count: 4
  name: Oci Compute Instance Agent Config Example
  slug: oci-compute-instance-agent-config-example
- key_count: 2
  name: Oci Compute Instance Agent Plugin Config Details Example
  slug: oci-compute-instance-agent-plugin-config-details-example
- key_count: 2
  name: Oci Compute Instance Availability Config Example
  slug: oci-compute-instance-availability-config-example
- key_count: 8
  name: Oci Compute Instance Console Connection Example
  slug: oci-compute-instance-console-connection-example
- key_count: 16
  name: Oci Compute Instance Example
  slug: oci-compute-instance-example
- key_count: 0
  name: Oci Compute Instance Lifecycle State Example
  slug: oci-compute-instance-lifecycle-state-example
- key_count: 11
  name: Oci Compute Instance Shape Config Example
  slug: oci-compute-instance-shape-config-example
- key_count: 5
  name: Oci Compute Instance Source Details Example
  slug: oci-compute-instance-source-details-example
- key_count: 4
  name: Oci Compute Launch Instance Agent Config Details Example
  slug: oci-compute-launch-instance-agent-config-details-example
- key_count: 2
  name: Oci Compute Launch Instance Availability Config Details Example
  slug: oci-compute-launch-instance-availability-config-details-example
- key_count: 10
  name: Oci Compute Launch Instance Details Example
  slug: oci-compute-launch-instance-details-example
- key_count: 5
  name: Oci Compute Launch Instance Platform Config Example
  slug: oci-compute-launch-instance-platform-config-example
- key_count: 4
  name: Oci Compute Launch Instance Shape Config Details Example
  slug: oci-compute-launch-instance-shape-config-details-example
- key_count: 6
  name: Oci Compute Launch Options Example
  slug: oci-compute-launch-options-example
- key_count: 5
  name: Oci Compute Platform Config Example
  slug: oci-compute-platform-config-example
- key_count: 16
  name: Oci Compute Shape Example
  slug: oci-compute-shape-example
- key_count: 3
  name: Oci Compute Shape Max Vnic Attachment Options Example
  slug: oci-compute-shape-max-vnic-attachment-options-example
- key_count: 5
  name: Oci Compute Shape Memory Options Example
  slug: oci-compute-shape-memory-options-example
- key_count: 3
  name: Oci Compute Shape Networking Bandwidth Options Example
  slug: oci-compute-shape-networking-bandwidth-options-example
- key_count: 3
  name: Oci Compute Shape Ocpu Options Example
  slug: oci-compute-shape-ocpu-options-example
- key_count: 5
  name: Oci Compute Shape Platform Config Options Example
  slug: oci-compute-shape-platform-config-options-example
- key_count: 1
  name: Oci Compute Update Image Details Example
  slug: oci-compute-update-image-details-example
- key_count: 5
  name: Oci Compute Update Instance Details Example
  slug: oci-compute-update-instance-details-example
- key_count: 12
  name: Oci Compute Vnic Attachment Example
  slug: oci-compute-vnic-attachment-example
- key_count: 15
  name: Oci Compute Volume Attachment Example
  slug: oci-compute-volume-attachment-example
features:
- 'Oracle (OCI + Database + Apps): hundreds of services across Cloud + Database + ERP'
- 'Detailed pricing: see https://www.oracle.com/cloud/price-list/'
- 'Service: Oracle Cloud Infrastructure (OCI) Compute'
- 'Service: OCI Object Storage'
- 'Service: OCI Block Storage'
- 'Service: Autonomous Database'
- 'Service: Oracle Database (cloud and on-prem)'
- 'Service: Exadata Cloud'
- 'Service: OCI Functions'
- 'Service: OCI Container Engine'
- 'Service: OCI API Gateway'
- 'Service: Fusion Cloud Apps (ERP, HCM, SCM, CX)'
- 'Service: NetSuite ERP'
- 'Service: Oracle Generative AI'
- 'Service: OCI Speech / Vision / Document Understanding'
finops:
- has_sources: true
  method: derived
  name: Oracle Finops
  primary_unit: function invocation
  service_category: ''
  slug: oracle-finops
  template: false
image: /assets/icons/oracle.png
integrations:
- Terraform for infrastructure as code provisioning
- Apache Kafka compatibility via OCI Streaming
- Docker and Kubernetes for containerized workloads
- Apache Spark via OCI Data Flow
- OpenSearch for full-text search and log analytics
- Slack and PagerDuty via OCI Notifications
- SCIM 2.0 for identity management integration
- REST Data Services (ORDS) for database API access
json_schemas:
- name: CreateImageDetails
  property_count: 4
  slug: oci-compute-create-image-details
- name: CreateVnicDetails
  property_count: 8
  slug: oci-compute-create-vnic-details
- name: DefinedTags
  property_count: 0
  slug: oci-compute-defined-tags
- name: Error
  property_count: 4
  slug: oci-compute-error
- name: FreeformTags
  property_count: 0
  slug: oci-compute-freeform-tags
- name: ImageLifecycleState
  property_count: 0
  slug: oci-compute-image-lifecycle-state
- name: Image
  property_count: 13
  slug: oci-compute-image
- name: ImageSourceDetails
  property_count: 8
  slug: oci-compute-image-source-details
- name: InstanceAgentConfig
  property_count: 4
  slug: oci-compute-instance-agent-config
- name: InstanceAgentPluginConfigDetails
  property_count: 2
  slug: oci-compute-instance-agent-plugin-config-details
- name: InstanceAvailabilityConfig
  property_count: 2
  slug: oci-compute-instance-availability-config
- name: InstanceConsoleConnection
  property_count: 8
  slug: oci-compute-instance-console-connection
- name: InstanceLifecycleState
  property_count: 0
  slug: oci-compute-instance-lifecycle-state
- name: Instance
  property_count: 16
  slug: oci-compute-instance
- name: InstanceShapeConfig
  property_count: 11
  slug: oci-compute-instance-shape-config
- name: InstanceSourceDetails
  property_count: 5
  slug: oci-compute-instance-source-details
- name: LaunchInstanceAgentConfigDetails
  property_count: 4
  slug: oci-compute-launch-instance-agent-config-details
- name: LaunchInstanceAvailabilityConfigDetails
  property_count: 2
  slug: oci-compute-launch-instance-availability-config-details
- name: LaunchInstanceDetails
  property_count: 10
  slug: oci-compute-launch-instance-details
- name: LaunchInstancePlatformConfig
  property_count: 5
  slug: oci-compute-launch-instance-platform-config
- name: LaunchInstanceShapeConfigDetails
  property_count: 4
  slug: oci-compute-launch-instance-shape-config-details
- name: LaunchOptions
  property_count: 6
  slug: oci-compute-launch-options
- name: PlatformConfig
  property_count: 5
  slug: oci-compute-platform-config
- name: ShapeMaxVnicAttachmentOptions
  property_count: 3
  slug: oci-compute-shape-max-vnic-attachment-options
- name: ShapeMemoryOptions
  property_count: 5
  slug: oci-compute-shape-memory-options
- name: ShapeNetworkingBandwidthOptions
  property_count: 3
  slug: oci-compute-shape-networking-bandwidth-options
- name: ShapeOcpuOptions
  property_count: 3
  slug: oci-compute-shape-ocpu-options
- name: ShapePlatformConfigOptions
  property_count: 5
  slug: oci-compute-shape-platform-config-options
- name: Shape
  property_count: 16
  slug: oci-compute-shape
- name: UpdateImageDetails
  property_count: 1
  slug: oci-compute-update-image-details
- name: UpdateInstanceDetails
  property_count: 5
  slug: oci-compute-update-instance-details
- name: VnicAttachment
  property_count: 12
  slug: oci-compute-vnic-attachment
- name: VolumeAttachment
  property_count: 15
  slug: oci-compute-volume-attachment
- name: AggregatedComputedUsageSummary
  property_count: 10
  slug: oracle-aggregated-computed-usage-summary
- name: AiDataPlatformCollection
  property_count: 1
  slug: oracle-ai-data-platform-collection
- name: AiDataPlatform
  property_count: 14
  slug: oracle-ai-data-platform
- name: AlertRule
  property_count: 15
  slug: oracle-alert-rule
- name: AlertRuleSummary
  property_count: 15
  slug: oracle-alert-rule-summary
- name: AnalyticsInstance
  property_count: 22
  slug: oracle-analytics-instance
- name: AnalyticsInstanceSummary
  property_count: 16
  slug: oracle-analytics-instance-summary
- name: AnalyzeDocumentResult
  property_count: 11
  slug: oracle-analyze-document-result
- name: AnnouncementCompartment
  property_count: 1
  slug: oracle-announcement-compartment
- name: Announcement
  property_count: 23
  slug: oracle-announcement
- name: AnnouncementSubscriptionCollection
  property_count: 1
  slug: oracle-announcement-subscription-collection
- name: AnnouncementSubscription
  property_count: 15
  slug: oracle-announcement-subscription
- name: AnnouncementUserStatusDetails
  property_count: 3
  slug: oracle-announcement-user-status-details
- name: AnnouncementsCollection
  property_count: 2
  slug: oracle-announcements-collection
- name: AnnouncementsPreferences
  property_count: 8
  slug: oracle-announcements-preferences
- name: AnnouncementsPreferencesSummary
  property_count: 8
  slug: oracle-announcements-preferences-summary
- name: ApiMetadataByEntityTypeCollection
  property_count: 1
  slug: oracle-api-metadata-by-entity-type-collection
- name: ApiMetadataCollection
  property_count: 1
  slug: oracle-api-metadata-collection
- name: ApiMetadata
  property_count: 15
  slug: oracle-api-metadata
- name: Application
  property_count: 32
  slug: oracle-application
- name: ApprovalTemplateCollection
  property_count: 1
  slug: oracle-approval-template-collection
- name: ApprovalTemplate
  property_count: 11
  slug: oracle-approval-template
- name: Assessment
  property_count: 20
  slug: oracle-assessment
- name: AutoScalingConfiguration
  property_count: 12
  slug: oracle-auto-scaling-configuration
- name: AutoScalingConfigurationSummary
  property_count: 9
  slug: oracle-auto-scaling-configuration-summary
- name: AutoScalingPolicy
  property_count: 6
  slug: oracle-auto-scaling-policy
- name: AutonomousContainerDatabaseSummary
  property_count: 60
  slug: oracle-autonomous-container-database-summary
- name: AutonomousDatabaseSummary
  property_count: 127
  slug: oracle-autonomous-database-summary
- name: Bastion
  property_count: 20
  slug: oracle-bastion
- name: BastionSummary
  property_count: 14
  slug: oracle-bastion-summary
- name: BatchContext
  property_count: 16
  slug: oracle-batch-context
- name: BatchDetectLanguageSentimentsResult
  property_count: 2
  slug: oracle-batch-detect-language-sentiments-result
- name: BatchJobPool
  property_count: 11
  slug: oracle-batch-job-pool
- name: BatchJob
  property_count: 17
  slug: oracle-batch-job
- name: BatchTaskEnvironment
  property_count: 14
  slug: oracle-batch-task-environment
- name: BatchTaskProfile
  property_count: 13
  slug: oracle-batch-task-profile
- name: BdsCertificateConfigurationSummary
  property_count: 13
  slug: oracle-bds-certificate-configuration-summary
- name: BdsInstance
  property_count: 27
  slug: oracle-bds-instance
- name: BdsInstanceSummary
  property_count: 16
  slug: oracle-bds-instance-summary
- name: BillingScheduleSummary
  property_count: 13
  slug: oracle-billing-schedule-summary
- name: BlockchainPlatform
  property_count: 23
  slug: oracle-blockchain-platform
- name: BootVolumeBackup
  property_count: 23
  slug: oracle-boot-volume-backup
- name: BootVolume
  property_count: 21
  slug: oracle-boot-volume
- name: Budget
  property_count: 24
  slug: oracle-budget
- name: BudgetSummary
  property_count: 24
  slug: oracle-budget-summary
- name: BulkActivationStatus
  property_count: 2
  slug: oracle-bulk-activation-status
- name: BulkDeActivationStatus
  property_count: 2
  slug: oracle-bulk-de-activation-status
- name: BulkPinStatus
  property_count: 2
  slug: oracle-bulk-pin-status
- name: BulkUnpinStatus
  property_count: 2
  slug: oracle-bulk-unpin-status
- name: BulkUpdateAttributeStatus
  property_count: 2
  slug: oracle-bulk-update-attribute-status
- name: BulkUpdateNotesStatus
  property_count: 2
  slug: oracle-bulk-update-notes-status
- name: ByolAllocationCollection
  property_count: 1
  slug: oracle-byol-allocation-collection
- name: ByolAllocation
  property_count: 17
  slug: oracle-byol-allocation
- name: ByolCollection
  property_count: 1
  slug: oracle-byol-collection
- name: ByolRealmAllocationCollection
  property_count: 1
  slug: oracle-byol-realm-allocation-collection
- name: Byol
  property_count: 17
  slug: oracle-byol
- name: CaBundle
  property_count: 3
  slug: oracle-ca-bundle
- name: CccInfrastructure
  property_count: 21
  slug: oracle-ccc-infrastructure
- name: CccUpgradeSchedule
  property_count: 13
  slug: oracle-ccc-upgrade-schedule
- name: CertificateAuthorityBundle
  property_count: 11
  slug: oracle-certificate-authority-bundle
- name: CertificateAuthorityBundleVersionCollection
  property_count: 1
  slug: oracle-certificate-authority-bundle-version-collection
- name: CertificateAuthorityCollection
  property_count: 1
  slug: oracle-certificate-authority-collection
- name: CertificateAuthority
  property_count: 19
  slug: oracle-certificate-authority
- name: CertificateAuthorityVersion
  property_count: 12
  slug: oracle-certificate-authority-version
- name: CertificateBundle
  property_count: 12
  slug: oracle-certificate-bundle
- name: CertificateBundleVersionCollection
  property_count: 1
  slug: oracle-certificate-bundle-version-collection
- name: CertificateCollection
  property_count: 1
  slug: oracle-certificate-collection
- name: Certificate
  property_count: 15
  slug: oracle-certificate
- name: ChangeAiDataPlatformCompartmentDetails
  property_count: 1
  slug: oracle-change-ai-data-platform-compartment-details
- name: ChangeApprovalTemplateCompartmentDetails
  property_count: 1
  slug: oracle-change-approval-template-compartment-details
- name: ChangeByolAllocationCompartmentDetails
  property_count: 1
  slug: oracle-change-byol-allocation-compartment-details
- name: ChangeByolCompartmentDetails
  property_count: 1
  slug: oracle-change-byol-compartment-details
- name: ChangeDashboardGroupDetails
  property_count: 1
  slug: oracle-change-dashboard-group-details
- name: Channel
  property_count: 14
  slug: oracle-channel
- name: ChannelStatus
  property_count: 3
  slug: oracle-channel-status
- name: ChannelSummary
  property_count: 13
  slug: oracle-channel-summary
- name: CloudVmClusterSummary
  property_count: 59
  slug: oracle-cloud-vm-cluster-summary
- name: ClusterCollection
  property_count: 1
  slug: oracle-cluster-collection
- name: ClusterNetwork
  property_count: 12
  slug: oracle-cluster-network
- name: ClusterPlacementGroup
  property_count: 15
  slug: oracle-cluster-placement-group
- name: Cluster
  property_count: 29
  slug: oracle-cluster
- name: Commitment
  property_count: 8
  slug: oracle-commitment
- name: CommitmentSummary
  property_count: 8
  slug: oracle-commitment-summary
- name: ComputeHost
  property_count: 28
  slug: oracle-compute-host
- name: OCI Compute Instance
  property_count: 25
  slug: oracle-compute-instance
- name: ComputedUsage
  property_count: 25
  slug: oracle-computed-usage
- name: ComputedUsageSummary
  property_count: 25
  slug: oracle-computed-usage-summary
- name: Config
  property_count: 9
  slug: oracle-config
- name: Connection
  property_count: 23
  slug: oracle-connection
- name: ContainerImage
  property_count: 19
  slug: oracle-container-image
- name: ContainerImageSignature
  property_count: 15
  slug: oracle-container-image-signature
- name: ContainerInstance
  property_count: 25
  slug: oracle-container-instance
- name: ContainerRepository
  property_count: 18
  slug: oracle-container-repository
- name: Container
  property_count: 26
  slug: oracle-container
- name: CopyConfigurationDetails
  property_count: 1
  slug: oracle-copy-configuration-details
- name: CostAlertSubscription
  property_count: 12
  slug: oracle-cost-alert-subscription
- name: CostAnomalyEvent
  property_count: 16
  slug: oracle-cost-anomaly-event
- name: CostAnomalyMonitor
  property_count: 14
  slug: oracle-cost-anomaly-monitor
- name: CreateAiDataPlatformDetails
  property_count: 10
  slug: oracle-create-ai-data-platform-details
- name: CreateAnalyticsInstanceDetails
  property_count: 16
  slug: oracle-create-analytics-instance-details
- name: CreateAnnouncementSubscriptionDetails
  property_count: 9
  slug: oracle-create-announcement-subscription-details
- name: CreateAnnouncementsPreferencesDetails
  property_count: 5
  slug: oracle-create-announcements-preferences-details
- name: CreateApiDetails
  property_count: 6
  slug: oracle-create-api-details
- name: CreateApmDomainDetails
  property_count: 7
  slug: oracle-create-apm-domain-details
- name: CreateApplicationDetails
  property_count: 26
  slug: oracle-create-application-details
- name: CreateApprovalTemplateDetails
  property_count: 6
  slug: oracle-create-approval-template-details
- name: CreateAssessmentDetails
  property_count: 13
  slug: oracle-create-assessment-details
- name: CreateAutoScalingConfigurationDetails
  property_count: 8
  slug: oracle-create-auto-scaling-configuration-details
- name: CreateAutoScalingPolicyDetails
  property_count: 4
  slug: oracle-create-auto-scaling-policy-details
- name: CreateAutonomousDatabaseBase
  property_count: 54
  slug: oracle-create-autonomous-database-base
- name: CreateBastionDetails
  property_count: 11
  slug: oracle-create-bastion-details
- name: CreateBatchContextDetails
  property_count: 10
  slug: oracle-create-batch-context-details
- name: CreateBdsInstanceDetails
  property_count: 17
  slug: oracle-create-bds-instance-details
- name: CreateBlockchainPlatformDetails
  property_count: 11
  slug: oracle-create-blockchain-platform-details
- name: CreateBudgetDetails
  property_count: 15
  slug: oracle-create-budget-details
- name: CreateByolAllocationDetails
  property_count: 6
  slug: oracle-create-byol-allocation-details
- name: CreateByolDetails
  property_count: 11
  slug: oracle-create-byol-details
- name: CreateCccInfrastructureDetails
  property_count: 9
  slug: oracle-create-ccc-infrastructure-details
- name: CreateCccUpgradeScheduleDetails
  property_count: 6
  slug: oracle-create-ccc-upgrade-schedule-details
- name: CreateCertificateAuthorityDetails
  property_count: 10
  slug: oracle-create-certificate-authority-details
- name: CreateCertificateDetails
  property_count: 8
  slug: oracle-create-certificate-details
- name: CreateChannelDetails
  property_count: 8
  slug: oracle-create-channel-details
- name: CreateClusterDetails
  property_count: 20
  slug: oracle-create-cluster-details
- name: CreateConfigDetails
  property_count: 3
  slug: oracle-create-config-details
- name: CreateContainerImageSignatureDetails
  property_count: 9
  slug: oracle-create-container-image-signature-details
- name: CreateContainerInstanceDetails
  property_count: 16
  slug: oracle-create-container-instance-details
- name: CreateCostAlertSubscriptionDetails
  property_count: 8
  slug: oracle-create-cost-alert-subscription-details
- name: CreateCostAnomalyMonitorDetails
  property_count: 7
  slug: oracle-create-cost-anomaly-monitor-details
- name: CreateCustomizationDetails
  property_count: 8
  slug: oracle-create-customization-details
- name: CreateDashboardDetails
  property_count: 6
  slug: oracle-create-dashboard-details
- name: CreateDataMaskingActivityDetails
  property_count: 1
  slug: oracle-create-data-masking-activity-details
- name: CreateDatabaseToolsDatabaseApiGatewayConfigPoolDetails
  property_count: 14
  slug: oracle-create-database-tools-database-api-gateway-config-pool-details
- name: CreateDatasetDetails
  property_count: 11
  slug: oracle-create-dataset-details
- name: CreateFilterGroupDetails
  property_count: 2
  slug: oracle-create-filter-group-details
- name: CreateGovernanceInstanceDetails
  property_count: 9
  slug: oracle-create-governance-instance-details
- name: CreateInfrastructureDetails
  property_count: 26
  slug: oracle-create-infrastructure-details
- name: CreateInstanceAgentCommandDetails
  property_count: 5
  slug: oracle-create-instance-agent-command-details
- name: CreateInstanceConfigurationBase
  property_count: 5
  slug: oracle-create-instance-configuration-base
- name: CreateInstancePoolDetails
  property_count: 11
  slug: oracle-create-instance-pool-details
- name: CreateManagementDashboardDetails
  property_count: 23
  slug: oracle-create-management-dashboard-details
- name: CreateManagementSavedSearchDetails
  property_count: 21
  slug: oracle-create-management-saved-search-details
- name: CreateMigrationDetails
  property_count: 10
  slug: oracle-create-migration-details
- name: CreateModelDetails
  property_count: 18
  slug: oracle-create-model-details
- name: CreateMonitorDetails
  property_count: 19
  slug: oracle-create-monitor-details
- name: CreateNodePoolDetails
  property_count: 21
  slug: oracle-create-node-pool-details
- name: CreateOccCapacityRequestDetails
  property_count: 14
  slug: oracle-create-occ-capacity-request-details
- name: CreateProtectedDatabaseDetails
  property_count: 15
  slug: oracle-create-protected-database-details
- name: CreateProtectionPolicyDetails
  property_count: 7
  slug: oracle-create-protection-policy-details
- name: CreateRunDetails
  property_count: 22
  slug: oracle-create-run-details
- name: CreateScriptDetails
  property_count: 7
  slug: oracle-create-script-details
- name: CreateSdkDetails
  property_count: 7
  slug: oracle-create-sdk-details
- name: CreateTranscriptionJobDetails
  property_count: 10
  slug: oracle-create-transcription-job-details
- name: CreateVmInstanceDetails
  property_count: 19
  slug: oracle-create-vm-instance-details
- name: CreateVolumeDetails
  property_count: 17
  slug: oracle-create-volume-details
- name: CreateVulnerabilityAuditDetails
  property_count: 10
  slug: oracle-create-vulnerability-audit-details
- name: Customization
  property_count: 15
  slug: oracle-customization
- name: DashboardCollection
  property_count: 1
  slug: oracle-dashboard-collection
- name: DashboardGroup
  property_count: 10
  slug: oracle-dashboard-group
- name: Dashboard
  property_count: 12
  slug: oracle-dashboard
- name: DataMaskingActivityCollection
  property_count: 1
  slug: oracle-data-masking-activity-collection
- name: DataMaskingActivity
  property_count: 5
  slug: oracle-data-masking-activity
- name: DatabaseToolsConnection
  property_count: 15
  slug: oracle-database-tools-connection
- name: DatabaseToolsDatabaseApiGatewayConfigGlobal
  property_count: 13
  slug: oracle-database-tools-database-api-gateway-config-global
- name: DatabaseToolsDatabaseApiGatewayConfigPoolAutoApiSpec
  property_count: 13
  slug: oracle-database-tools-database-api-gateway-config-pool-auto-api-spec
- name: DatabaseToolsDatabaseApiGatewayConfigPool
  property_count: 17
  slug: oracle-database-tools-database-api-gateway-config-pool
- name: DatabaseToolsDatabaseApiGatewayConfig
  property_count: 13
  slug: oracle-database-tools-database-api-gateway-config
- name: DatabaseToolsMcpServer
  property_count: 21
  slug: oracle-database-tools-mcp-server
- name: DatabaseToolsMcpToolset
  property_count: 15
  slug: oracle-database-tools-mcp-toolset
- name: DatabaseToolsPrivateEndpoint
  property_count: 22
  slug: oracle-database-tools-private-endpoint
- name: DatabaseToolsSqlReport
  property_count: 18
  slug: oracle-database-tools-sql-report
- name: Dataset
  property_count: 17
  slug: oracle-dataset
- name: DbSystemSummary
  property_count: 54
  slug: oracle-db-system-summary
- name: DetectorRecipe
  property_count: 18
  slug: oracle-detector-recipe
- name: Endpoint
  property_count: 15
  slug: oracle-endpoint
- name: EnrichmentJob
  property_count: 15
  slug: oracle-enrichment-job
- name: ExportConfigurationDetails
  property_count: 1
  slug: oracle-export-configuration-details
- name: FilterGroup
  property_count: 2
  slug: oracle-filter-group
- name: GenerateScopedAccessTokenDetails
  property_count: 2
  slug: oracle-generate-scoped-access-token-details
- name: GenerateUserSecurityTokenDetails
  property_count: 2
  slug: oracle-generate-user-security-token-details
- name: GenericArtifact
  property_count: 12
  slug: oracle-generic-artifact
- name: GovernanceInstance
  property_count: 14
  slug: oracle-governance-instance
- name: ImportConfigurationDetails
  property_count: 2
  slug: oracle-import-configuration-details
- name: Infrastructure
  property_count: 46
  slug: oracle-infrastructure
- name: InstanceAgentCommandExecution
  property_count: 9
  slug: oracle-instance-agent-command-execution
- name: InstanceAgentCommandExecutionSummary
  property_count: 9
  slug: oracle-instance-agent-command-execution-summary
- name: InstanceAgentCommand
  property_count: 9
  slug: oracle-instance-agent-command
- name: InstanceAgentCommandSummary
  property_count: 6
  slug: oracle-instance-agent-command-summary
- name: InstanceConfiguration
  property_count: 8
  slug: oracle-instance-configuration
- name: InstanceMaintenanceEvent
  property_count: 25
  slug: oracle-instance-maintenance-event
- name: InstancePool
  property_count: 14
  slug: oracle-instance-pool
- name: Instance
  property_count: 34
  slug: oracle-instance
- name: Job
  property_count: 21
  slug: oracle-job
- name: CloudAccount
  property_count: 3
  slug: oracle-json-mscloud-account
- name: CloudAccounts
  property_count: 7
  slug: oracle-json-mscloud-accounts
- name: KnowledgeBase
  property_count: 9
  slug: oracle-knowledge-base
- name: LaunchEligibility
  property_count: 4
  slug: oracle-launch-eligibility
- name: LaunchInstanceDetails
  property_count: 34
  slug: oracle-launch-instance-details
- name: LongTermBackup
  property_count: 21
  slug: oracle-long-term-backup
- name: MaintenanceRun
  property_count: 21
  slug: oracle-maintenance-run
- name: ManagedList
  property_count: 18
  slug: oracle-managed-list
- name: ManagementDashboard
  property_count: 31
  slug: oracle-management-dashboard
- name: ManagementSavedSearch
  property_count: 27
  slug: oracle-management-saved-search
- name: Migration
  property_count: 19
  slug: oracle-migration
- name: Model
  property_count: 30
  slug: oracle-model
- name: Monitor
  property_count: 27
  slug: oracle-monitor
- name: MonitoredInstanceCollection
  property_count: 1
  slug: oracle-monitored-instance-collection
- name: MonitoredInstance
  property_count: 9
  slug: oracle-monitored-instance
- name: NodeBackupConfiguration
  property_count: 11
  slug: oracle-node-backup-configuration
- name: NodePool
  property_count: 28
  slug: oracle-node-pool
- name: NodePoolSummary
  property_count: 26
  slug: oracle-node-pool-summary
- name: OccAvailabilityCatalog
  property_count: 16
  slug: oracle-occ-availability-catalog
- name: OccCapacityRequestCollection
  property_count: 1
  slug: oracle-occ-capacity-request-collection
- name: OccCapacityRequest
  property_count: 20
  slug: oracle-occ-capacity-request
- name: OccHandoverResourceBlockCollection
  property_count: 1
  slug: oracle-occ-handover-resource-block-collection
- name: OccOverviewCollection
  property_count: 1
  slug: oracle-occ-overview-collection
- name: PrivateAccessChannel
  property_count: 9
  slug: oracle-private-access-channel
- name: Problem
  property_count: 29
  slug: oracle-problem
- name: ProcessorJob
  property_count: 12
  slug: oracle-processor-job
- name: Project
  property_count: 12
  slug: oracle-project
- name: ProtectedDatabase
  property_count: 27
  slug: oracle-protected-database
- name: ProtectionPolicy
  property_count: 14
  slug: oracle-protection-policy
- name: RealtimeSessionToken
  property_count: 5
  slug: oracle-realtime-session-token
- name: RecoveryServiceSubnet
  property_count: 14
  slug: oracle-recovery-service-subnet
- name: RemediationRecipe
  property_count: 15
  slug: oracle-remediation-recipe
- name: RemediationRun
  property_count: 15
  slug: oracle-remediation-run
- name: RenameDatasetLabelsDetails
  property_count: 2
  slug: oracle-rename-dataset-labels-details
- name: ReportDefinition
  property_count: 29
  slug: oracle-report-definition
- name: Repository
  property_count: 10
  slug: oracle-repository
- name: ResponderRecipe
  property_count: 15
  slug: oracle-responder-recipe
- name: Run
  property_count: 42
  slug: oracle-run
- name: ScaledBlockchainPlatformPreview
  property_count: 16
  slug: oracle-scaled-blockchain-platform-preview
- name: Script
  property_count: 13
  slug: oracle-script
- name: Sdk
  property_count: 16
  slug: oracle-sdk
- name: SecurityToken
  property_count: 1
  slug: oracle-security-token
- name: Session
  property_count: 15
  slug: oracle-session
- name: Shape
  property_count: 31
  slug: oracle-shape
- name: SnapshotDatasetDetails
  property_count: 4
  slug: oracle-snapshot-dataset-details
- name: SqlEndpoint
  property_count: 26
  slug: oracle-sql-endpoint
- name: StreamGroup
  property_count: 12
  slug: oracle-stream-group
- name: StreamJob
  property_count: 14
  slug: oracle-stream-job
- name: TargetDetectorRecipeDetectorRule
  property_count: 19
  slug: oracle-target-detector-recipe-detector-rule
- name: Target
  property_count: 20
  slug: oracle-target
- name: ThirdPartyPaidListingEligibility
  property_count: 3
  slug: oracle-third-party-paid-listing-eligibility
- name: TranscriptionJob
  property_count: 23
  slug: oracle-transcription-job
- name: TranscriptionTask
  property_count: 15
  slug: oracle-transcription-task
- name: UpdateAiDataPlatformDetails
  property_count: 5
  slug: oracle-update-ai-data-platform-details
- name: UpdateAnnouncementSubscriptionDetails
  property_count: 7
  slug: oracle-update-announcement-subscription-details
- name: UpdateAnnouncementsPreferencesDetails
  property_count: 5
  slug: oracle-update-announcements-preferences-details
- name: UpdateApiDetails
  property_count: 4
  slug: oracle-update-api-details
- name: UpdateApplicationDetails
  property_count: 25
  slug: oracle-update-application-details
- name: UpdateApprovalTemplateDetails
  property_count: 5
  slug: oracle-update-approval-template-details
- name: UpdateAutoScalingConfigurationDetails
  property_count: 6
  slug: oracle-update-auto-scaling-configuration-details
- name: UpdateAutonomousDatabaseDetails
  property_count: 56
  slug: oracle-update-autonomous-database-details
- name: UpdateBudgetDetails
  property_count: 11
  slug: oracle-update-budget-details
- name: UpdateByolAllocationDetails
  property_count: 4
  slug: oracle-update-byol-allocation-details
- name: UpdateByolDetails
  property_count: 10
  slug: oracle-update-byol-details
- name: UpdateCccInfrastructureDetails
  property_count: 8
  slug: oracle-update-ccc-infrastructure-details
- name: UpdateCccUpgradeScheduleDetails
  property_count: 5
  slug: oracle-update-ccc-upgrade-schedule-details
- name: UpdateChannelDetails
  property_count: 7
  slug: oracle-update-channel-details
- name: UpdateClusterDetails
  property_count: 7
  slug: oracle-update-cluster-details
- name: UpdateConfigDetails
  property_count: 3
  slug: oracle-update-config-details
- name: UpdateContainerDetails
  property_count: 3
  slug: oracle-update-container-details
- name: UpdateContainerInstanceDetails
  property_count: 3
  slug: oracle-update-container-instance-details
- name: UpdateCostAlertSubscriptionDetails
  property_count: 4
  slug: oracle-update-cost-alert-subscription-details
- name: UpdateDashboardDetails
  property_count: 5
  slug: oracle-update-dashboard-details
- name: UpdateDatabaseToolsDatabaseApiGatewayConfigPoolDetails
  property_count: 14
  slug: oracle-update-database-tools-database-api-gateway-config-pool-details
- name: UpdateDatasetDetails
  property_count: 5
  slug: oracle-update-dataset-details
- name: UpdateGovernanceInstanceDetails
  property_count: 5
  slug: oracle-update-governance-instance-details
- name: UpdateInfrastructureDetails
  property_count: 25
  slug: oracle-update-infrastructure-details
- name: UpdateInstanceDetails
  property_count: 19
  slug: oracle-update-instance-details
- name: UpdateManagementDashboardDetails
  property_count: 22
  slug: oracle-update-management-dashboard-details
- name: UpdateManagementSavedSearchDetails
  property_count: 20
  slug: oracle-update-management-saved-search-details
- name: UpdateMonitorDetails
  property_count: 18
  slug: oracle-update-monitor-details
- name: VideoJob
  property_count: 15
  slug: oracle-video-job
- name: VirtualNodePool
  property_count: 20
  slug: oracle-virtual-node-pool
- name: VirtualNodePoolSummary
  property_count: 20
  slug: oracle-virtual-node-pool-summary
- name: VisionPrivateEndpoint
  property_count: 12
  slug: oracle-vision-private-endpoint
- name: VmInstance
  property_count: 32
  slug: oracle-vm-instance
- name: VolumeBackup
  property_count: 24
  slug: oracle-volume-backup
- name: VolumeGroupBackup
  property_count: 23
  slug: oracle-volume-group-backup
- name: Volume
  property_count: 21
  slug: oracle-volume
- name: VulnerabilityAudit
  property_count: 25
  slug: oracle-vulnerability-audit
- name: WorkRequestErrorCollection
  property_count: 1
  slug: oracle-work-request-error-collection
- name: WorkRequestLogEntryCollection
  property_count: 1
  slug: oracle-work-request-log-entry-collection
- name: WorkRequest
  property_count: 9
  slug: oracle-work-request
- name: WorkRequestSummaryCollection
  property_count: 1
  slug: oracle-work-request-summary-collection
- name: WorkRequestSummary
  property_count: 8
  slug: oracle-work-request-summary
- name: Worker
  property_count: 19
  slug: oracle-worker
json_structures:
- name: Oci Compute Create Image Details Structure
  property_count: 4
  slug: oci-compute-create-image-details-structure
- name: Oci Compute Create Vnic Details Structure
  property_count: 8
  slug: oci-compute-create-vnic-details-structure
- name: Oci Compute Defined Tags Structure
  property_count: 0
  slug: oci-compute-defined-tags-structure
- name: Oci Compute Error Structure
  property_count: 4
  slug: oci-compute-error-structure
- name: Oci Compute Freeform Tags Structure
  property_count: 0
  slug: oci-compute-freeform-tags-structure
- name: Oci Compute Image Lifecycle State Structure
  property_count: 0
  slug: oci-compute-image-lifecycle-state-structure
- name: Oci Compute Image Source Details Structure
  property_count: 8
  slug: oci-compute-image-source-details-structure
- name: Oci Compute Image Structure
  property_count: 13
  slug: oci-compute-image-structure
- name: Oci Compute Instance Agent Config Structure
  property_count: 4
  slug: oci-compute-instance-agent-config-structure
- name: Oci Compute Instance Agent Plugin Config Details Structure
  property_count: 2
  slug: oci-compute-instance-agent-plugin-config-details-structure
- name: Oci Compute Instance Availability Config Structure
  property_count: 2
  slug: oci-compute-instance-availability-config-structure
- name: Oci Compute Instance Console Connection Structure
  property_count: 8
  slug: oci-compute-instance-console-connection-structure
- name: Oci Compute Instance Lifecycle State Structure
  property_count: 0
  slug: oci-compute-instance-lifecycle-state-structure
- name: Oci Compute Instance Shape Config Structure
  property_count: 11
  slug: oci-compute-instance-shape-config-structure
- name: Oci Compute Instance Source Details Structure
  property_count: 5
  slug: oci-compute-instance-source-details-structure
- name: Oci Compute Instance Structure
  property_count: 16
  slug: oci-compute-instance-structure
- name: Oci Compute Launch Instance Agent Config Details Structure
  property_count: 4
  slug: oci-compute-launch-instance-agent-config-details-structure
- name: Oci Compute Launch Instance Availability Config Details Structure
  property_count: 2
  slug: oci-compute-launch-instance-availability-config-details-structure
- name: Oci Compute Launch Instance Details Structure
  property_count: 10
  slug: oci-compute-launch-instance-details-structure
- name: Oci Compute Launch Instance Platform Config Structure
  property_count: 5
  slug: oci-compute-launch-instance-platform-config-structure
- name: Oci Compute Launch Instance Shape Config Details Structure
  property_count: 4
  slug: oci-compute-launch-instance-shape-config-details-structure
- name: Oci Compute Launch Options Structure
  property_count: 6
  slug: oci-compute-launch-options-structure
- name: Oci Compute Platform Config Structure
  property_count: 5
  slug: oci-compute-platform-config-structure
- name: Oci Compute Shape Max Vnic Attachment Options Structure
  property_count: 3
  slug: oci-compute-shape-max-vnic-attachment-options-structure
- name: Oci Compute Shape Memory Options Structure
  property_count: 5
  slug: oci-compute-shape-memory-options-structure
- name: Oci Compute Shape Networking Bandwidth Options Structure
  property_count: 3
  slug: oci-compute-shape-networking-bandwidth-options-structure
- name: Oci Compute Shape Ocpu Options Structure
  property_count: 3
  slug: oci-compute-shape-ocpu-options-structure
- name: Oci Compute Shape Platform Config Options Structure
  property_count: 5
  slug: oci-compute-shape-platform-config-options-structure
- name: Oci Compute Shape Structure
  property_count: 16
  slug: oci-compute-shape-structure
- name: Oci Compute Update Image Details Structure
  property_count: 1
  slug: oci-compute-update-image-details-structure
- name: Oci Compute Update Instance Details Structure
  property_count: 5
  slug: oci-compute-update-instance-details-structure
- name: Oci Compute Vnic Attachment Structure
  property_count: 12
  slug: oci-compute-vnic-attachment-structure
- name: Oci Compute Volume Attachment Structure
  property_count: 15
  slug: oci-compute-volume-attachment-structure
jsonld:
- class_count: 0
  name: Oci Compute Context
  property_count: 0
  slug: oci-compute-context
- class_count: 0
  name: Oracle Context
  property_count: 9
  slug: oracle-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-09-16'
name: Oracle
nav: Providers
network: true
overview: 'Oracle publishes 161 API contracts, indexed on the [APIs.io](https://apis.io/) network as 376 APIs, including Access Governance CP API, Account API, AI Data Platform API, and 373 more. Tagged areas include Oracle, Cloud, Database, Enterprise, and Infrastructure.


  The Oracle catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Oracle''s developer surface includes CLI, authentication, developer portal, documentation, engineering blog, support, getting-started guide, and 93 more developer resources.'
plans:
- name: Oracle Plans Pricing
  plan_count: 8
  slug: oracle-plans-pricing
press:
- date: ''
  title: Oracle Unveils AI Data Platform for US Federal Government
  url: https://www.prnewswire.com/news-releases/oracle-unveils-ai-data-platform-for-us-federal-government-302729750.html
- date: ''
  title: AI ISVs
  url: https://www.oracle.com/artificial-intelligence/ai-isvs/
- date: ''
  title: NVIDIA and Oracle to Accelerate Enterprise AI and Data ...
  url: https://blogs.nvidia.com/blog/nvidia-oracle-accelerate-enterprise-ai-data-processing/
- date: ''
  title: Digital Realty Teams with Oracle Solution Centers to Help ...
  url: https://www.digitalrealty.com/about/newsroom/press-releases/123332/digital-realty-teams-with-oracle-solution-centers-to-help-organizations-accelerate-ai-and-cloud-innovation
- date: ''
  title: Oracle News and Press Releases
  url: https://www.oracle.com/news/
random_paper: 30
rate_limits:
- limit_count: 2
  name: Oracle Rate Limits
  slug: oracle-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Oracle — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: oracle-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Oracle API Rules
  rule_count: 61
  severity_counts:
    error: 30
    hint: 0
    info: 2
    warn: 29
  slug: oracle-rules
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Oracle API Rules
  rule_count: 20
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 11
  slug: oracle-spectral-rules
score:
  band: strong
  composite: 64.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 60.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.36
  coverage:
    artifact_dirs: 50
    catalog_earned: 66.0
    catalog_earned_first_party: 12.0
    catalog_gap: 49.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 57.3
    developer_ergonomics: 75.0
    discoverability: 61.7
    operational_transparency: 38.1
  previous_composite: 64.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 43.5
      derived: 0
      marker_coverage: 100.0
      total: 320
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/oracle/oracle-2026-06-20T191118.png
security:
- kind: authentication
  name: Oracle Authentication
  slug: oracle-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Oracle Domain Security
  slug: oracle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: apex
  slug: apex
- name: apexlang
  slug: apexlang
- name: db
  slug: db
- name: graal
  slug: graal
slug: oracle
tags:
- Oracle
- Cloud
- Database
- Enterprise
- Infrastructure
- Software-as-a-Service
- Fortune 100
use_cases:
- Migrating enterprise workloads to Oracle Cloud Infrastructure
- Building and deploying AI-powered applications with OCI AI services
- Automating financial and procurement processes with Fusion Cloud
- Managing human capital and payroll with HCM REST APIs
- Running big data analytics with Data Flow and Data Science
- Building low-code applications with APEX and Visual Builder
- Monitoring and observability across cloud infrastructure
- Securing applications with WAF, IAM, and Vault services
website: https://oracle.com
---
