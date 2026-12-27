---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The gRPC contract that is Sift's primary API — 51 services and 330 RPCs defined across 66 proto3 files published under MIT in the sift-stack/sift monorepo, including the bidirectional streaming ingest
  name: Sift gRPC API
  slug: sift-grpc-api
- description: Two Model Context Protocol servers. A public, anonymous remote server at https://docs.siftstack.com/mcp exposing search and a virtualized read-only docs filesystem, advertised at /.well-known/mcp.json
  name: Sift MCP Server
  slug: sift-mcp-server
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: Service to programmatically interact with [annotation logs](/glossary#annotation).
  name: Sift Stack Annotation Log Service API
  phrasing_intents:
  - id: AnnotationLogService_ListAnnotationLogs2
    intent: List logs for an annotation
    question: How do I see the annotation logs for one annotation?
  - id: AnnotationLogService_ListAnnotationLogs
    intent: List the activity history of an annotation
    question: What has happened to an annotation over time, according to its log history?
  - id: AnnotationLogService_CreateAnnotationLog
    intent: Log a comment on an annotation
    question: How do I add a comment to an annotation?
  - id: AnnotationLogService_DeleteAnnotationLog
    intent: Delete an annotation log
    question: How do I remove a log from an annotation?
  phrasing_ops: 4
  slug: sift-stack-annotationlogservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: Service to programmatically interact with annotations.
  name: Sift Stack Annotation Service API
  phrasing_intents:
  - id: AnnotationService_ListAnnotations
    intent: List annotations
    question: Which annotations have been created in my organization?
  - id: AnnotationService_CreateAnnotation
    intent: Create an annotation
    question: How do I mark a time range on a chart with a note?
  - id: AnnotationService_UpdateAnnotation
    intent: Update fields on an existing annotation
    question: How do I rename an annotation I already created?
  - id: AnnotationService_GetAnnotation
    intent: Get an annotation
    question: What start and end times does a specific annotation have?
  - id: AnnotationService_DeleteAnnotation
    intent: Delete an annotation
    question: How do I permanently delete an annotation?
  - id: AnnotationService_ArchiveAnnotation
    intent: Archive an annotation
    question: How do I archive an annotation so it's no longer in the active list?
  - id: AnnotationService_UnarchiveAnnotation
    intent: Unarchive an annotation
    question: How do I bring an archived annotation back into the active list?
  - id: AnnotationService_BatchArchiveAnnotations
    intent: Archive several annotations at once
    question: Can I archive many annotations in one request?
  phrasing_ops: 10
  slug: sift-stack-annotationservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: Service to programmatically interact with [assets](/glossary#asset).
  name: Sift Stack Asset Service API
  phrasing_intents:
  - id: AssetService_ListAssets
    intent: List assets
    question: Which assets exist in my organization?
  - id: AssetService_CreateAsset
    intent: Create an empty asset
    question: How do I create a new empty asset?
  - id: AssetService_UpdateAsset
    intent: Update an asset's fields
    question: Can I change an asset's tags or metadata?
  - id: AssetService_GetAsset
    intent: Get an asset
    question: What are the details of one asset?
  - id: AssetService_DeleteAsset
    intent: Delete an asset
    question: How do I permanently delete an asset?
  - id: AssetService_ArchiveAsset
    intent: Archive an asset
    question: Can I archive an asset instead of deleting it?
  phrasing_ops: 6
  slug: sift-stack-assetservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: The AutomationService API from Sift Stack — 3 operation(s) for automationservice.
  name: Sift Stack Automation Service API
  phrasing_intents:
  - id: AutomationService_ListAutomationTriggeredEvents
    intent: List events that triggered automations
    question: Which automation runs were triggered by my workflows?
  - id: AutomationService_ListAutomationTriggers
    intent: List automation triggers
    question: What automation triggers are set up in my account?
  - id: AutomationService_CreateAutomationTrigger
    intent: Create an automation trigger
    question: How do I create a trigger that fires when a run stops?
  - id: AutomationService_UpdateAutomationTrigger
    intent: Update an automation trigger
    question: Can I disable an existing automation trigger without deleting it?
  - id: AutomationService_GetAutomationTrigger
    intent: Get an automation trigger
    question: What conditions and action does a specific automation trigger use?
  - id: AutomationService_DeleteAutomationTrigger
    intent: Archive an automation trigger
    question: How do I retire an automation trigger I no longer use?
  phrasing_ops: 6
  slug: sift-stack-automationservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: The CalculatedChannelService API from Sift Stack — 10 operation(s) for calculatedchannelservice.
  name: Sift Stack Calculated Channel Service API
  phrasing_intents:
  - id: CalculatedChannelService_ListCalculatedChannels
    intent: List calculated channels
    question: Which calculated channels exist in my organization?
  - id: CalculatedChannelService_CreateCalculatedChannel
    intent: Create a calculated channel
    question: How do I create a calculated channel from a query configuration?
  - id: CalculatedChannelService_UpdateCalculatedChannel
    intent: Update a calculated channel
    question: Can I change a calculated channel's query configuration and save it as a new version?
  - id: CalculatedChannelService_GetCalculatedChannelDependents
    intent: Find calculated channels that depend on one
    question: Which calculated channels rely on a given calculated channel?
  - id: CalculatedChannelService_ResolveCalculatedChannel
    intent: Resolve a calculated channel into an expression
    question: How do I expand a calculated channel into its underlying expression?
  - id: CalculatedChannelService_BatchResolveCalculatedChannels
    intent: Resolve several calculated channels at once
    question: Can I resolve many calculated channels in one request?
  - id: CalculatedChannelService_ListResolvedCalculatedChannels
    intent: List resolved calculated channels for an asset or run
    question: Which calculated channels resolve to a given asset or run?
  - id: CalculatedChannelService_GetCalculatedChannelVersions
    intent: Get calculated channel versions by ID
    question: Can I fetch several calculated channel versions by their version IDs?
  phrasing_ops: 12
  slug: sift-stack-calculatedchannelservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: Service to programmatically interact with calculated channels.
  name: Sift Stack Calculated Channels Service API
  phrasing_intents:
  - id: CalculatedChannelsService_ListExpressionIdentifiers
    intent: List identifiers for calculated channel expressions
    question: What identifiers can I use in a calculated channel expression?
  - id: CalculatedChannelsService_ValidateExpression
    intent: Validate a calculated channel expression
    question: Is this expression valid for a calculated channel?
  phrasing_ops: 2
  slug: sift-stack-calculatedchannelsservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: The CampaignService API from Sift Stack — 5 operation(s) for campaignservice.
  name: Sift Stack Campaign Service API
  phrasing_intents:
  - id: CampaignService_ListCampaigns
    intent: List email campaigns
    question: Which email campaigns have been sent to a particular tag?
  - id: CampaignService_CreateCampaign
    intent: Create an email campaign
    question: How do I create a new email campaign?
  - id: CampaignService_UpdateCampaign
    intent: Update an email campaign
    question: How do I rename an existing campaign?
  - id: CampaignService_GetCampaign
    intent: Get an email campaign
    question: What are the details of a campaign?
  - id: CampaignService_ListCampaignAnnotations
    intent: List annotations on a campaign
    question: Which annotations exist on a campaign?
  - id: CampaignService_GetCampaignReportSummaries
    intent: Get report summaries for campaigns
    question: How do I get summary reports for several campaigns at once?
  - id: CampaignService_GetCampaign2
    intent: Get a campaign by client key
    question: Can I look up a campaign by its client key?
  phrasing_ops: 7
  slug: sift-stack-campaignservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: Service to programmatically interact with channel schemas
  name: Sift Stack Channel Schema Service API
  phrasing_intents:
  - id: ChannelSchemaService_CreateChannelSchema
    intent: Create a channel schema (v1)
    question: How do I define a new channel schema for an asset in the v1 API?
  - id: ChannelSchemaService_BatchCreateChannelSchemas
    intent: Create several channel schemas at once (v1)
    question: Can I create multiple channel schemas for one asset in a single v1 request?
  - id: ChannelSchemaService_CreateChannelSchemaV2
    intent: Create a channel schema (v2)
    question: How do I create a channel schema in the v2 API?
  - id: ChannelSchemaService_BatchCreateChannelSchemasV2
    intent: Create several channel schemas at once (v2)
    question: Can I create many channel schemas for an asset in one v2 request?
  phrasing_ops: 4
  slug: sift-stack-channelschemaservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: Service to programmatically interact with comments attached to resources in the platform.
  name: Sift Stack Comment Service API
  phrasing_intents:
  - id: CommentService_ListComments
    intent: List comments on a resource
    question: What comments have been posted on a given resource?
  - id: CommentService_CreateComment
    intent: Add a comment to a resource
    question: How do I post a comment on a document or record?
  - id: CommentService_UpdateComment
    intent: Edit a comment's body
    question: Can I edit the text of an existing comment?
  - id: CommentService_DeleteComment
    intent: Delete a comment
    question: How do I remove a comment from a resource?
  phrasing_ops: 4
  slug: sift-stack-commentservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: The DataImportService API from Sift Stack — 6 operation(s) for dataimportservice.
  name: Sift Stack Data Import Service API
  phrasing_intents:
  - id: DataImportService_ListDataImportsV2
    intent: List data imports
    question: Which data imports have I run?
  - id: DataImportService_GetDataImportV2
    intent: Get a data import
    question: What are the details of one data import?
  - id: DataImportService_RetryDataImportV2
    intent: Retry a data import
    question: How do I retry a data import that failed?
  - id: DataImportService_DetectConfigV2
    intent: Detect config for a data import
    question: How do I auto-detect the column config for a file I'm importing?
  - id: DataImportService_CreateDataImportFromUploadV2
    intent: Import data from a file upload
    question: How do I import data from a file I upload?
  - id: DataImportService_CreateDataImportFromUrlV2
    intent: Import data from a hosted URL
    question: How do I import data from a file hosted on a URL?
  phrasing_ops: 6
  slug: sift-stack-dataimportservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: The DlqErrorsService API from Sift Stack — 1 operation(s) for dlqerrorsservice.
  name: Sift Stack Dlq Errors Service API
  phrasing_intents:
  - id: DlqErrorsService_ListDlqErrorsV2
    intent: List ingestion dead letter queue errors
    question: Which ingestion errors are sitting in the dead letter queue?
  phrasing_ops: 1
  slug: sift-stack-dlqerrorsservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: The DocsService API from Sift Stack — 2 operation(s) for docsservice.
  name: Sift Stack Docs Service API
  phrasing_intents:
  - id: DocsService_ReadDocV1
    intent: Read a documentation page's full markdown
    question: How do I get the full markdown of a Sift documentation page?
  - id: DocsService_SearchDocsV1
    intent: Search the product documentation
    question: What does Sift's documentation say about a given keyword?
  phrasing_ops: 2
  slug: sift-stack-docsservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: The ExportService API from Sift Stack — 2 operation(s) for exportservice.
  name: Sift Stack Export Service API
  phrasing_intents:
  - id: ExportService_ExportData
    intent: Export data for a time range
    question: How do I export transaction data for a date range?
  - id: ExportService_GetDownloadUrl
    intent: Get a download link for an export job
    question: Where do I download the exported file after the job finishes?
  phrasing_ops: 2
  slug: sift-stack-exportservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: The ExternalSyncService API from Sift Stack — 6 operation(s) for externalsyncservice.
  name: Sift Stack External Sync Service API
  phrasing_intents:
  - id: ExternalSyncService_GetExternalSync
    intent: Get the external sync token details
    question: What does the external sync token contain, without exposing the token itself?
  - id: ExternalSyncService_SyncOrganization
    intent: Sync users and groups with external identity
    question: How do I push my organization's users and groups into an external identity provider?
  - id: ExternalSyncService_GetExternalSyncRun
    intent: Get one external sync run's diff
    question: What changed in a specific external sync run?
  - id: ExternalSyncService_GenerateToken
    intent: Generate an external sync token
    question: How do I generate a new token for external user and group sync?
  - id: ExternalSyncService_GetIsOrgExternallyProvisioned
    intent: Check if the org uses external provisioning
    question: Is my organization configured for SCIM user provisioning?
  - id: ExternalSyncService_ListExternalSyncRuns
    intent: List external sync runs
    question: What external sync runs have happened on my organization?
  - id: ExternalSyncService_ListExternalSyncTokens
    intent: List external sync tokens
    question: Which external sync tokens has my organization created?
  phrasing_ops: 7
  slug: sift-stack-externalsyncservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: Service to programmatically interact with family configurations.
  name: Sift Stack Family Service API
  phrasing_intents:
  - id: FamilyService_ListFamilies
    intent: List families
    question: Which families exist in my Sift account?
  - id: FamilyService_CreateFamily
    intent: Create a new family
    question: Can I create a family and give it several runs at once?
  - id: FamilyService_ListFamilyAlignmentPoints
    intent: List alignment points for a family alignment
    question: What alignment points belong to a family version alignment?
  - id: FamilyService_ListFamilyCandidateRuns
    intent: List runs that could be added to a family
    question: Which runs are candidates to be added to a family?
  - id: FamilyService_GetFamily2
    intent: Get a family by client key
    question: How do I look up the latest family for a client key?
  - id: FamilyService_UpdateFamily2
    intent: Update a family by client key
    question: How do I edit an existing family using its client key?
  - id: FamilyService_ExportFamily2
    intent: Export a family to YAML by client key
    question: How do I export a family to YAML using its client key?
  - id: FamilyService_ImportUpdateFamily2
    intent: Update a family by client key from YAML
    question: How do I update a family using its client key and a YAML file?
  phrasing_ops: 28
  slug: sift-stack-familyservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: Service to programmatically interact with [ingestion configs](/glossary#ingestion-config).
  name: Sift Stack Ingestion Config Service API
  phrasing_intents:
  - id: IngestionConfigService_ListIngestionConfigs
    intent: List ingestion configs (v1)
    question: Which ingestion configs exist for my asset?
  - id: IngestionConfigService_CreateIngestionConfig
    intent: Create an ingestion config (v1)
    question: How do I set up ingestion for a new asset?
  - id: IngestionConfigService_GetIngestionConfig
    intent: Get an ingestion config (v1)
    question: What flows are in a particular ingestion config?
  - id: IngestionConfigService_ListIngestionConfigFlows
    intent: List flows in an ingestion config (v1)
    question: Which flows are attached to a v1 ingestion config?
  - id: IngestionConfigService_CreateIngestionConfigFlows
    intent: Add flows to an ingestion config (v1)
    question: How do I add new flows to an existing ingestion config?
  - id: IngestionConfigService_ListIngestionConfigsV2
    intent: List ingestion configs (v2)
    question: Can I list ingestion configs with the v2 API?
  - id: IngestionConfigService_CreateIngestionConfigV2
    intent: Create an ingestion config (v2)
    question: How do I create an ingestion config with the v2 API?
  - id: IngestionConfigService_GetIngestionConfigV2
    intent: Get an ingestion config (v2)
    question: Can I fetch an ingestion config by ID with the v2 API?
  phrasing_ops: 10
  slug: sift-stack-ingestionconfigservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: The MeService API from Sift Stack — 1 operation(s) for meservice.
  name: Sift Stack Me Service API
  phrasing_intents:
  - id: MeService_GetMeV2
    intent: Get my user information
    question: What user information is available for the signed-in user?
  phrasing_ops: 1
  slug: sift-stack-meservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: Service to programmatically interact with panel configurations.
  name: Sift Stack Panel Configuration Service API
  phrasing_intents:
  - id: PanelConfigurationService_ListPanelConfigurations
    intent: List dashboard panel configurations
    question: Which dashboard panels have been configured?
  - id: PanelConfigurationService_CreatePanelConfiguration
    intent: Create a dashboard panel configuration
    question: How do I create a new dashboard panel?
  - id: PanelConfigurationService_UpdatePanelConfiguration
    intent: Update a dashboard panel configuration
    question: How do I rename an existing dashboard panel?
  - id: PanelConfigurationService_GetPanelConfiguration
    intent: Get a dashboard panel configuration
    question: What channel configurations does a specific dashboard panel have?
  phrasing_ops: 4
  slug: sift-stack-panelconfigurationservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: The PingService API from Sift Stack — 1 operation(s) for pingservice.
  name: Sift Stack Ping Service API
  phrasing_intents:
  - id: PingService_Ping
    intent: Ping the service health endpoint
    question: Is the Sift service up right now?
  phrasing_ops: 1
  slug: sift-stack-pingservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: Service to manage ABAC policies.
  name: Sift Stack Policy Service API
  phrasing_intents:
  - id: PolicyService_ListPolicies
    intent: List ABAC policies
    question: Which ABAC policies are defined in my organization?
  - id: PolicyService_CreatePolicy
    intent: Create an ABAC policy
    question: How do I create a new attribute-based access control policy?
  - id: PolicyService_UpdatePolicy
    intent: Update an ABAC policy
    question: Can I change the configuration of an existing policy?
  - id: PolicyService_GetPolicy
    intent: Get an ABAC policy
    question: What configuration does a specific policy have?
  - id: PolicyService_ArchivePolicy
    intent: Archive an ABAC policy
    question: How do I archive a policy I no longer use?
  - id: PolicyService_UnarchivePolicy
    intent: Restore an archived policy
    question: Can I bring back a policy I archived by mistake?
  - id: PolicyService_ValidatePolicy
    intent: Validate a Cedar policy configuration
    question: Can I check a Cedar policy configuration for syntax errors before saving it?
  phrasing_ops: 7
  slug: sift-stack-policyservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: Service to manage ABAC principal attributes.
  name: Sift Stack Principal Attribute Service API
  phrasing_intents:
  - id: PrincipalAttributeService_CreatePrincipalAttributeEnumValue
    intent: Create a value for an enum attribute
    question: How do I add a new value to an enum principal attribute?
  - id: PrincipalAttributeService_BatchArchivePrincipalAttributeEnumValues
    intent: Archive several enum values with migration
    question: How do I retire a batch of enum values and move their values to replacements?
  - id: PrincipalAttributeService_BatchUnarchivePrincipalAttributeEnumValues
    intent: Restore several archived enum values
    question: How do I bring back a batch of previously archived enum values?
  - id: PrincipalAttributeService_ArchivePrincipalAttributeEnumValue
    intent: Archive one enum value
    question: How do I retire a single enum value and move its values to a replacement?
  - id: PrincipalAttributeService_GetPrincipalAttributeEnumValue
    intent: Get an enum value
    question: What are the details of one enum value for a principal attribute?
  - id: PrincipalAttributeService_UpdatePrincipalAttributeEnumValue
    intent: Rename or redescribe an enum value
    question: How do I rename an enum value?
  - id: PrincipalAttributeService_UnarchivePrincipalAttributeEnumValue
    intent: Restore an enum value
    question: How do I bring back one archived enum value?
  - id: PrincipalAttributeService_ListPrincipalAttributeKeys
    intent: List principal attribute keys
    question: What principal attribute keys exist in my organization?
  phrasing_ops: 21
  slug: sift-stack-principalattributeservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: Service to programmatically interact with protobuf descriptors used for protobuf ingestion.
  name: Sift Stack Protobuf Descriptor Service API
  phrasing_intents:
  - id: ProtobufDescriptorService_ListProtobufDescriptors
    intent: List v1 Protobuf descriptors
    question: Which Protobuf descriptors are registered in my organization?
  - id: ProtobufDescriptorService_DeleteProtobufDescriptors
    intent: Delete v1 Protobuf descriptors
    question: How do I remove Protobuf descriptors by message type in v1?
  - id: ProtobufDescriptorService_AddProtobufDescriptor
    intent: Register a v1 Protobuf descriptor
    question: How do I register a Protobuf message for ingestion in v1?
  - id: ProtobufDescriptorService_ListProtobufDescriptorsV2
    intent: List v2 Protobuf descriptors
    question: Which Protobuf descriptors exist in my organization using v2?
  - id: ProtobufDescriptorService_DeleteProtobufDescriptorsV2
    intent: Delete v2 Protobuf descriptors
    question: How do I remove Protobuf descriptors by message type in v2?
  - id: ProtobufDescriptorService_AddProtobufDescriptorV2
    intent: Register a v2 Protobuf descriptor
    question: How do I register a Protobuf message for ingestion in v2?
  - id: ProtobufDescriptorService_CheckProtobufDescriptorCompatibilityV2
    intent: Check v2 Protobuf descriptor compatibility
    question: Is a new Protobuf descriptor compatible with the existing ones?
  phrasing_ops: 7
  slug: sift-stack-protobufdescriptorservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: The RemoteFileService API from Sift Stack — 4 operation(s) for remotefileservice.
  name: Sift Stack Remote File Service API
  phrasing_intents:
  - id: RemoteFileService_ListRemoteFiles
    intent: List remote files
    question: How do I see all the remote files in my organization?
  - id: RemoteFileService_CreateRemoteFile
    intent: Create a remote file
    question: How do I upload a video or image as a remote file?
  - id: RemoteFileService_UpdateRemoteFile
    intent: Update a remote file
    question: Can I change the description or metadata of an existing remote file?
  - id: RemoteFileService_GetRemoteFile
    intent: Get a remote file
    question: What are the details of one remote file?
  - id: RemoteFileService_DeleteRemoteFile
    intent: Delete a remote file
    question: How do I delete a remote file I no longer need?
  - id: RemoteFileService_GetRemoteFileDownloadUrl
    intent: Get a download URL for a remote file
    question: How do I get a link to download a remote file?
  - id: RemoteFileService_BatchDeleteRemoteFiles
    intent: Delete many remote files at once
    question: Can I delete up to 1000 remote files in one request?
  phrasing_ops: 7
  slug: sift-stack-remotefileservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: The ReportService API from Sift Stack — 7 operation(s) for reportservice.
  name: Sift Stack Report Service API
  phrasing_intents:
  - id: ReportService_ListReports
    intent: List reports
    question: Which reports have been run in my organization?
  - id: ReportService_CreateReport
    intent: Create a report from a run
    question: How do I generate a report from a run?
  - id: ReportService_UpdateReport
    intent: Update a report
    question: How do I rename or archive an existing report?
  - id: ReportService_GetReport
    intent: Retrieve a report
    question: What are the details of one report?
  - id: ReportService_ListReportMetadataValues
    intent: List a report's metadata values
    question: What metadata values are stored on a report?
  - id: ReportService_ListReportRuleSummaries
    intent: List a report's rule summaries
    question: Which rules were evaluated in a report?
  - id: ReportService_CancelReport
    intent: Cancel a report's evaluation
    question: How do I stop a report that is still running?
  - id: ReportService_RerunReport
    intent: Rerun a report with fresh data
    question: How do I re-evaluate a report against the latest data?
  phrasing_ops: 9
  slug: sift-stack-reportservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: The ReportTemplateService API from Sift Stack — 3 operation(s) for reporttemplateservice.
  name: Sift Stack Report Template Service API
  phrasing_intents:
  - id: ReportTemplateService_ListReportTemplates
    intent: List report templates
    question: Which report templates are available for my organization?
  - id: ReportTemplateService_CreateReportTemplate
    intent: Create a report template
    question: How do I create a new report template with a name and tag?
  - id: ReportTemplateService_UpdateReportTemplate
    intent: Update a report template
    question: How do I rename an existing report template?
  - id: ReportTemplateService_GetReportTemplate
    intent: Get a report template by ID
    question: How do I fetch a report template by its ID?
  - id: ReportTemplateService_GetReportTemplate2
    intent: Get a report template by client key
    question: How do I retrieve a report template using its client key?
  phrasing_ops: 5
  slug: sift-stack-reporttemplateservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: Service to manage ABAC resource attributes (entity attributes).
  name: Sift Stack Resource Attribute Service API
  phrasing_intents:
  - id: ResourceAttributeService_BatchListResourceAttributesByEntity
    intent: List resource attributes for many entities at once
    question: Can I fetch the resource attributes of several entities in one request?
  - id: ResourceAttributeService_ListResourceAttributesByEntity
    intent: List an entity's resource attributes
    question: What resource attributes are set on a given entity?
  - id: ResourceAttributeService_CreateResourceAttributeEnumValue
    intent: Create an enum value for a resource attribute key
    question: How do I add a new allowed value to an enum attribute?
  - id: ResourceAttributeService_BatchArchiveResourceAttributeEnumValues
    intent: Archive several enum values and migrate their attributes
    question: Can I retire multiple enum values and move their attributes to a replacement?
  - id: ResourceAttributeService_BatchUnarchiveResourceAttributeEnumValues
    intent: Unarchive several enum values without migrating attributes
    question: Can I bring back several enum values without touching the attributes that use them?
  - id: ResourceAttributeService_ArchiveResourceAttributeEnumValue
    intent: Archive an enum value and migrate its attributes
    question: How do I retire an enum value and move its attributes to a replacement?
  - id: ResourceAttributeService_GetResourceAttributeEnumValue
    intent: Get one enum value of a resource attribute key
    question: What are the details of a single enum value for a resource attribute key?
  - id: ResourceAttributeService_UpdateResourceAttributeEnumValue
    intent: Update an enum value's display name or description
    question: Can I rename an enum value or change its description?
  phrasing_ops: 26
  slug: sift-stack-resourceattributeservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: The RoleService API from Sift Stack — 1 operation(s) for roleservice.
  name: Sift Stack Role Service API
  phrasing_intents:
  - id: RoleService_ListRolesV2
    intent: List roles
    question: Which roles are defined in my Sift account?
  phrasing_ops: 1
  slug: sift-stack-roleservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: Service to evaluate rules.
  name: Sift Stack Rule Evaluation Service API
  phrasing_intents:
  - id: RuleEvaluationService_EvaluateRules
    intent: Evaluate rules against a run and create a report
    question: How do I run a set of rules against a run and get a report of the annotations?
  - id: RuleEvaluationService_EvaluateRulesPreview
    intent: Preview what rules would annotate
    question: What annotations would rules generate against a run without creating a report?
  phrasing_ops: 2
  slug: sift-stack-ruleevaluationservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: Service to programmatically interact with rules.
  name: Sift Stack Rule Service API
  phrasing_intents:
  - id: RuleService_GetRule
    intent: Get the latest version of a rule
    question: How do I fetch the most recent version of a single rule?
  - id: RuleService_CreateRule
    intent: Create a scoring rule
    question: Can I create a rule that applies to certain events or users?
  - id: RuleService_UpdateRule
    intent: Update an existing rule
    question: How do I change the conditions or description of a rule I already have?
  - id: RuleService_ArchiveRule
    intent: Archive a rule
    question: How do I archive a rule so it stops running?
  - id: RuleService_BatchArchiveRules
    intent: Archive several rules at once
    question: Can I archive multiple rules in one request?
  - id: RuleService_BatchDeleteRules
    intent: Delete several rules (deprecated)
    question: Is there a deprecated way to delete many rules at once?
  - id: RuleService_BatchUnarchiveRules
    intent: Unarchive several archived rules
    question: How do I bring back a batch of archived rules?
  - id: RuleService_BatchUndeleteRules
    intent: Undelete several rules (deprecated)
    question: Is there a deprecated way to undelete many rules?
  phrasing_ops: 24
  slug: sift-stack-ruleservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: Service to programmatically interact with [runs](/glossary#run).
  name: Sift Stack Run Service API
  phrasing_intents:
  - id: RunService_ListRuns
    intent: List data runs
    question: Which data runs have been run in my organization?
  - id: RunService_CreateRun
    intent: Start a new data run
    question: How do I start a new data run with a name and description?
  - id: RunService_UpdateRun
    intent: Update a run
    question: How do I rename a run or change its description?
  - id: RunService_GetRun
    intent: Get a data run
    question: What are the details of a specific data run?
  - id: RunService_DeleteRun
    intent: Permanently delete a run
    question: How do I permanently delete a data run?
  - id: RunService_CreateAutomaticRunAssociationForAssets
    intent: Auto-associate assets with a run
    question: Can I automatically add assets to a run so their data flows in?
  - id: RunService_CreateAdhocRun
    intent: Create an ad hoc data run
    question: How do I create a one-off run for specific assets over a time window?
  - id: RunService_StopRun
    intent: Stop a data run now
    question: How do I stop a running data run right away?
  phrasing_ops: 9
  slug: sift-stack-runservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: The SavedSearchService API from Sift Stack — 3 operation(s) for savedsearchservice.
  name: Sift Stack Saved Search Service API
  phrasing_intents:
  - id: SavedSearchService_ListSavedSearches
    intent: List saved searches
    question: Which saved searches have I saved?
  - id: SavedSearchService_CreateSavedSearch
    intent: Create a saved search
    question: How do I save a search so I can run it again?
  - id: SavedSearchService_UpdateSavedSearch
    intent: Update a saved search
    question: Can I rename a saved search?
  - id: SavedSearchService_GetSavedSearch
    intent: Get a saved search
    question: What are the properties of one of my saved searches?
  - id: SavedSearchService_DeleteSavedSearch
    intent: Delete a saved search
    question: How do I delete a saved search I no longer need?
  - id: SavedSearchService_BatchDeleteSavedSearches
    intent: Delete several saved searches at once
    question: Can I delete multiple saved searches in one request?
  phrasing_ops: 6
  slug: sift-stack-savedsearchservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: Service to programmatically interact with [tags](/glossary#tag).
  name: Sift Stack Tag Service API
  phrasing_intents:
  - id: TagService_ListTags
    intent: List tags (v1)
    question: How do I list all tags in the v1 tag service?
  - id: TagService_CreateTag
    intent: Create a tag (v1)
    question: How do I create a new tag with the v1 API?
  - id: TagService_ListTagsV2
    intent: List tags (v2)
    question: How do I list tags with the v2 API?
  - id: TagService_CreateTagV2
    intent: Create a tag (v2)
    question: How do I create a tag with the v2 API?
  phrasing_ops: 4
  slug: sift-stack-tagservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: Service to manage test reports
  name: Sift Stack Test Report Service API
  phrasing_intents:
  - id: TestReportService_ListTestMeasurements
    intent: List test measurements
    question: What measurements have been recorded for a test report?
  - id: TestReportService_CreateTestMeasurement
    intent: Record a single test measurement
    question: How do I record one measurement result for a test report?
  - id: TestReportService_UpdateTestMeasurement
    intent: Update a test measurement
    question: Can I change an existing test measurement's value?
  - id: TestReportService_CountTestMeasurements
    intent: Count test measurements
    question: How many test measurements exist?
  - id: TestReportService_DeleteTestMeasurement
    intent: Delete a test measurement
    question: How do I remove a single test measurement?
  - id: TestReportService_CreateTestMeasurements
    intent: Record many test measurements at once
    question: Can I upload a batch of test measurements in one request?
  - id: TestReportService_ListTestReports
    intent: List test reports
    question: Which test reports have been run?
  - id: TestReportService_CreateTestReport
    intent: Create a test report
    question: How do I create a test report for a device test?
  phrasing_ops: 17
  slug: sift-stack-testreportservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: The UnitService API from Sift Stack — 1 operation(s) for unitservice.
  name: Sift Stack Unit Service API
  phrasing_intents:
  - id: UnitService_ListUnitsV2
    intent: List units
    question: Which units exist in my account?
  - id: UnitService_CreateUnitV2
    intent: Create a unit
    question: How do I add a new unit?
  phrasing_ops: 2
  slug: sift-stack-unitservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: The UserDefinedFunctionService API from Sift Stack — 8 operation(s) for userdefinedfunctionservice.
  name: Sift Stack User Defined Function Service API
  phrasing_intents:
  - id: UserDefinedFunctionService_ListUserDefinedFunctions
    intent: List user defined functions
    question: Which user defined functions have I created?
  - id: UserDefinedFunctionService_CreateUserDefinedFunction
    intent: Create a user defined function
    question: How do I create a user defined function from an expression?
  - id: UserDefinedFunctionService_UpdateUserDefinedFunction
    intent: Update a user defined function
    question: How do I update an existing user defined function?
  - id: UserDefinedFunctionService_GetUserDefinedFunctionDependents
    intent: Find dependents of a function
    question: Which rules or functions depend on a given user defined function?
  - id: UserDefinedFunctionService_CheckUpdatableFields
    intent: Check fields I can update on a function
    question: Which fields of a user defined function can I update?
  - id: UserDefinedFunctionService_GetUserDefinedFunctionVersions
    intent: Get several function versions
    question: Can I fetch multiple user defined function versions at once?
  - id: UserDefinedFunctionService_GetUserDefinedFunctionVersion
    intent: Get one function version
    question: How do I see the expression and inputs of a specific function version?
  - id: UserDefinedFunctionService_GetUserDefinedFunction
    intent: Get a function's latest version
    question: What is the latest version of a user defined function?
  phrasing_ops: 10
  slug: sift-stack-userdefinedfunctionservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: The UserGroupService API from Sift Stack — 7 operation(s) for usergroupservice.
  name: Sift Stack User Group Service API
  phrasing_intents:
  - id: UserGroupService_ListUserGroupsV2
    intent: List user groups
    question: Which user groups exist in my account?
  - id: UserGroupService_CreateUserGroupV2
    intent: Create a user group
    question: How do I create a new user group?
  - id: UserGroupService_UpdateUserGroupV2
    intent: Update a user group
    question: Can I rename an existing user group?
  - id: UserGroupService_GetUserGroupV2
    intent: Get a user group
    question: What are the details of one user group?
  - id: UserGroupService_DeleteUserGroupV2
    intent: Delete a user group
    question: How do I delete a user group?
  - id: UserGroupService_AddUserToUserGroupV2
    intent: Add a user to a user group
    question: How do I put a user into a user group?
  - id: UserGroupService_GetUserGroupsForAssetsV2
    intent: Find user groups for assets
    question: Which user groups cover a given set of assets?
  - id: UserGroupService_RemoveUserFromUserGroupV2
    intent: Remove a user from a user group
    question: How do I take a user out of a user group?
  phrasing_ops: 9
  slug: sift-stack-usergroupservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: Service to programmatically interact with user objects.
  name: Sift Stack User Service API
  phrasing_intents:
  - id: UserService_ListActiveUsers
    intent: List active users in an organization
    question: Which active users belong to my organization?
  - id: UserService_GetUser
    intent: Get a user
    question: What are the details of a specific user?
  - id: UserService_UpdateUserOrganizationActive
    intent: Activate or deactivate a user in an organization
    question: How do I deactivate a user from their organization?
  - id: UserService_ListUsersV2
    intent: List all users
    question: How do I get the full list of users?
  phrasing_ops: 4
  slug: sift-stack-userservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: Service to programmatically interact with views.
  name: Sift Stack View Service API
  phrasing_intents:
  - id: ViewService_ListViews
    intent: List views
    question: Which views do I have in Sift?
  - id: ViewService_CreateView
    intent: Create a view
    question: How do I create a new view with a name and axis groups?
  - id: ViewService_UpdateView
    intent: Update a view (v1)
    question: Can I rename a saved view through the v1 API?
  - id: ViewService_GetView
    intent: Get a view
    question: What channels and axis groups does a view have?
  - id: ViewService_DeleteView
    intent: Delete a view
    question: How do I delete a view I no longer use?
  - id: ViewService_PinView
    intent: Pin a view
    question: How do I pin a view so it stays at the top?
  - id: ViewService_UnpinView
    intent: Unpin a view
    question: How do I unpin a view from the top?
  - id: ViewService_ListApplicableViews
    intent: List views that apply to assets or runs
    question: Which views apply to a given asset or run?
  phrasing_ops: 16
  slug: sift-stack-viewservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: The WebhookService API from Sift Stack — 6 operation(s) for webhookservice.
  name: Sift Stack Webhook Service API
  phrasing_intents:
  - id: WebhookService_ListWebhooks
    intent: List webhooks
    question: Which webhooks are configured for my Sift organization?
  - id: WebhookService_CreateWebhook
    intent: Create a webhook
    question: How do I send a webhook to my own URL when a transaction is flagged?
  - id: WebhookService_UpdateWebhook
    intent: Update a webhook's settings
    question: Can I change the URL a webhook posts to?
  - id: WebhookService_ListWebhookLogs
    intent: List webhook delivery logs
    question: Did my webhooks actually reach my server?
  - id: WebhookService_BatchCreateWebhookLogs
    intent: Record webhook delivery logs in bulk
    question: How do I record many webhook delivery attempts at once?
  - id: WebhookService_GetWebhookSignatureKey
    intent: Get the webhook signature key
    question: What secret key signs my webhooks?
  - id: WebhookService_CreateWebhookSignatureKey
    intent: Create or get the webhook signature key
    question: How do I turn on webhook signing for my organization?
  - id: WebhookService_RotateWebhookSignatureKey
    intent: Rotate the webhook signature key
    question: How do I rotate the webhook signature key and keep the same activation state?
  phrasing_ops: 11
  slug: sift-stack-webhookservice-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: The Api Key Service API from Sift Stack — 3 operation(s) for api key service.
  name: Sift Stack Api Key Service API
  phrasing_intents:
  - id: ApiKeyService_ListApiKeysV2
    intent: List API keys
    question: Which API keys have been issued to my Sift account?
  - id: ApiKeyService_CreateApiKeyV2
    intent: Create an API key
    question: How do I generate a new API key for my user?
  - id: ApiKeyService_ApiKeyOrganizationV2
    intent: Find the organization behind an API key
    question: Which organization does a given API key belong to?
  - id: ApiKeyService_DeleteApiKeyV2
    intent: Delete an API key
    question: How do I revoke an API key I no longer use?
  phrasing_ops: 4
  slug: sift-stack-api-key-service-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: Service to programmatically interact with channels.
  name: Sift Stack Channel Service API
  phrasing_intents:
  - id: ChannelService_ListChannels
    intent: List channels (v2)
    question: Which channels exist in my organization?
  - id: ChannelService_GetChannel
    intent: Get a channel (v2)
    question: How do I look up one channel by ID?
  - id: ChannelService_ListChannelsV2
    intent: List channels (v3)
    question: What channels are available in the v3 API?
  - id: ChannelService_UpdateChannelV3
    intent: Update a channel
    question: Can I deactivate a channel or change its active status?
  - id: ChannelService_GetChannelV2
    intent: Get a channel
    question: What is the active status of a channel?
  - id: ChannelService_BatchArchiveChannels
    intent: Archive several channels at once
    question: How do I archive many channels in one call?
  - id: ChannelService_BatchUnarchiveChannels
    intent: Restore several archived channels
    question: How do I reactivate a batch of archived channels?
  phrasing_ops: 7
  slug: sift-stack-channel-service-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: Service to query data
  name: Sift Stack Data Service API
  phrasing_intents:
  - id: DataService_GetData
    intent: Query data over a time range
    question: How do I pull channel data between two timestamps?
  - id: DataService_GetDataV2
    intent: Query data with pagination (v2)
    question: How do I page through data with a v2 endpoint?
  phrasing_ops: 2
  slug: sift-stack-data-service-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: The Job Service API from Sift Stack — 3 operation(s) for job service.
  name: Sift Stack Job Service API
  phrasing_intents:
  - id: JobService_ListJobs
    intent: List jobs
    question: What jobs have been run in my organization?
  - id: JobService_CancelJob
    intent: Cancel a job
    question: How do I stop a job that is still running?
  - id: JobService_RetryJob
    intent: Retry a job
    question: Can I re-run a job that failed?
  phrasing_ops: 3
  slug: sift-stack-job-service-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: The Metadata Service API from Sift Stack — 9 operation(s) for metadata service.
  name: Sift Stack Metadata Service API
  phrasing_intents:
  - id: MetadataService_ListMetadataUsage
    intent: List metadata key usage
    question: Which metadata keys are being used across my entities?
  - id: MetadataService_ListMetadataKeys
    intent: List metadata keys
    question: What metadata keys have I defined?
  - id: MetadataService_CreateMetadataKey
    intent: Create a metadata key
    question: How do I add a new metadata key for tagging data?
  - id: MetadataService_ArchiveMetadataKeys
    intent: Archive metadata keys
    question: How do I archive metadata keys I no longer use?
  - id: MetadataService_DeleteMetadataKeys
    intent: Delete metadata keys
    question: Can I permanently delete metadata keys?
  - id: MetadataService_UnarchiveMetadataKeys
    intent: Restore archived metadata keys
    question: How do I bring back metadata keys I archived?
  - id: MetadataService_ListMetadataValues
    intent: List values of a metadata key
    question: What values are stored under a given metadata key?
  - id: MetadataService_CreateMetadataValue
    intent: Add a value to a metadata key
    question: How do I attach a value to a metadata key?
  phrasing_ops: 11
  slug: sift-stack-metadata-service-api
- baseURL: https://api.siftstack.com
  baseurl_source: declared
  description: Service to programmatically interact with in-app notifications.
  name: Sift Stack Notification Service API
  phrasing_intents:
  - id: NotificationService_ListNotifications
    intent: List in-app notifications
    question: Which in-app notifications have been sent to my users?
  - id: NotificationService_BatchUpdateNotifications
    intent: Update many notifications at once
    question: How do I mark several notifications as read in one call?
  phrasing_ops: 2
  slug: sift-stack-notification-service-api
artifact_total: 60
asyncapis:
- description: ''
  name: Sift Stack Webhooks
  slug: sift-stack-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/sift-stack/rate-limits/sift-stack-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sift-stack-rate-limits.yml
- group: commercial
  title: MIT
  type: License
  url: https://github.com/sift-stack/sift/blob/main/LICENSE
- group: other
  href: https://artifacts.apis.io/sift-stack/capabilities/sift-stack-capability-edges.yml
  title: Sift Stack Business Capability Map
  type: CapabilityMap
  url: capabilities/sift-stack-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/sift-stack/overlays/sift-stack-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sift-stack-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.siftstack.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.siftstack.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.siftstack.com/documentation/home
- group: docs
  title: ''
  type: APIReference
  url: https://docs.siftstack.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.siftstack.com/documentation/get-started
- group: learn
  title: ''
  type: Tutorials
  url: https://docs.siftstack.com/learning-path/overview
- group: company
  title: ''
  type: Blog
  url: https://www.siftstack.com/mission-critical
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sift-stack
- group: start
  title: ''
  type: SignUp
  url: https://www.siftstack.com/weekly-demo
- group: start
  title: ''
  type: Login
  url: https://app.siftstack.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.siftstack.com/termsandconditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.siftstack.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.siftstack.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.siftstack.com/changelog
- group: other
  title: ''
  type: Glossary
  url: https://www.siftstack.com/glossary
- group: operate
  title: ''
  type: FAQ
  url: https://www.siftstack.com/about/faq
- group: build
  href: https://artifacts.apis.io/sift-stack/packages/sift-stack-packages.yml
  title: ''
  type: Packages
  url: packages/sift-stack-packages.yml
- group: build
  href: https://artifacts.apis.io/sift-stack/packages/sift-stack-packages.yml
  title: ''
  type: SDKs
  url: packages/sift-stack-packages.yml
- group: build
  href: https://artifacts.apis.io/sift-stack/cli/sift-stack-cli.yml
  title: ''
  type: CLI
  url: cli/sift-stack-cli.yml
- group: other
  href: https://artifacts.apis.io/sift-stack/a2a/sift-stack-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sift-stack-a2a.yml
- group: agent
  href: https://artifacts.apis.io/sift-stack/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/sift-stack/llms/sift-stack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sift-stack-llms.txt
- group: agent
  href: https://artifacts.apis.io/sift-stack/well-known/sift-stack-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sift-stack-well-known.yml
- group: design
  href: https://artifacts.apis.io/sift-stack/lifecycle/sift-stack-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sift-stack-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sift-stack/conformance/sift-stack-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sift-stack-conformance.yml
- group: auth
  href: https://artifacts.apis.io/sift-stack/conformance/sift-stack-conformance.yml
  title: ''
  type: Compliance
  url: conformance/sift-stack-conformance.yml
- group: auth
  href: https://artifacts.apis.io/sift-stack/security/sift-stack-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sift-stack-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sift-stack/security/sift-stack-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sift-stack-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sift-stack/security/sift-stack-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sift-stack-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sift-stack/security/sift-stack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sift-stack-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/sift-stack/plans/sift-stack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sift-stack-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/sift-stack/terms/sift-stack-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sift-stack-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sift-stack/privacy/sift-stack-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sift-stack-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sift-stack/eligibility/sift-stack-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sift-stack-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sift-stack/ai-preferences/sift-stack-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sift-stack-ai-preferences.yml
created: '2026-08-27'
description: 'Sift (siftstack.com) is a unified observability platform for mission-critical hardware — the telemetry layer for rockets, aircraft, robots, energy systems and autonomous vehicles. Founded by former SpaceX engineers Austin Spiegel and Karthik Gollapudi and headquartered in Marina del Rey, California, Sift ingests, stores and analyzes high-rate, high-cardinality sensor data, then layers automated rule-based anomaly detection, run-to-run comparison and certification-ready reporting on top of it. The product surface is unusually complete for a company this size: a 343-operation REST API transcoded from 330 gRPC RPCs across 66 MIT-licensed .proto files, first-party Python, Rust, Go, C++ and LabVIEW clients, a sift-cli binary, outbound HMAC-signed webhooks, and a Grafana datasource. It is also one of the more agent-ready providers in the catalog — it publishes an A2A agent card, an Agent Skill, llms.txt on two hosts, an anonymous remote MCP documentation server, and a second MCP
  server that ships inside the CLI and talks to a customer''s own Sift environment. Deployment spans SaaS, private cloud, on-premises, airgapped and AWS GovCloud, backed by SOC 2 Type II, NIST SP 800-171 and ITAR compliance.'
finops:
- has_sources: true
  method: derived
  name: Sift Stack Finops
  primary_unit: ''
  service_category: ''
  slug: sift-stack-finops
  template: true
image: https://www.siftstack.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at docs.siftstack.com.
  name: Sift MCP servers
  slug: sift-mcp-servers
modified: '2026-08-27'
name: Sift Stack
nav: Providers
network: true
overview: 'Sift Stack publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 47 APIs, including Annotation Log Service API, Annotation Service API, Asset Service API, and 44 more. Tagged areas include Observability, Telemetry, Aerospace, Defense, and Robotics.


  The Sift Stack catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Sift Stack''s developer surface includes documentation, API reference, getting-started guide, engineering blog, signup flow, changelog, FAQ, and 32 more developer resources.'
plans:
- name: Sift Stack Plans Pricing
  plan_count: 0
  slug: sift-stack-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Sift Stack Rate Limits
  slug: sift-stack-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Sift Stack API Rules
  rule_count: 54
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 11
  slug: sift-stack-rules
score:
  band: strong
  composite: 60.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.39
      facet: regulatory
      mean: 13.2
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 56.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.04
  coverage:
    artifact_dirs: 39
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 13.6
    contract_quality: 60.5
    developer_ergonomics: 73.7
    discoverability: 75.0
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 60.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 45
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/sift-stack/sift-stack-2026-09-02T155415.png
security:
- kind: authentication
  name: Sift Stack Authentication
  slug: sift-stack-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sift Stack Domain Security
  slug: sift-stack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sift Stack Vulnerability Disclosure
  slug: sift-stack-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Sift Stack Trust Center
  slug: sift-stack-trust-center
  summary_line: SOC 2 Type II, NIST SP 800-171, ITAR, FedRAMP, CMMC Level 2
skill_count: 3
skills:
- name: sift-ingest-and-export
  slug: sift-stack-ingest-and-export
  url: https://artifacts.apis.io/sift-stack/skills/sift-stack-ingest-and-export.md
- name: sift-run-telemetry-review
  slug: sift-stack-run-telemetry-review
  url: https://artifacts.apis.io/sift-stack/skills/sift-stack-run-telemetry-review.md
- name: Sift
  slug: sift-stack-sift
  url: https://artifacts.apis.io/sift-stack/skills/sift-stack-sift.md
slug: sift-stack
tags:
- Observability
- Telemetry
- Aerospace
- Defense
- Robotics
- Time Series
- Sensor Data
- gRPC
- Data Ingestion
- Anomaly Detection
- Manufacturing
- Energy
- Autonomous Vehicles
- Machine Data
- A2A
website: https://www.siftstack.com/
---
