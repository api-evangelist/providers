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
    agent_card: conformant
    agent_skills: documented
    agentic_access: true
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 67.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Blazing Bullet Private Limited Agentic Access
  operation_count: 6
  slug: bookmyhost-agentic-access
  summary_line: 6 operations · 5 acting
api_count: 3
apis:
- baseURL: https://my.bookmyhost.com/api/v1
  baseurl_source: spec
  description: API for BookMyHost cloud services, as described in the developer portal.
  name: BookMyHost API
  slug: bookmyhost-api
- baseURL: https://api.bookmyhost.com/v1
  baseurl_source: declared
  description: OpenAI-compatible inference API for open-weight language, embedding, image and speech models running on GPUs operated in India, billed in rupees from a prepaid balance with a GST invoice. Authenticate
  name: BookMyHost AI Inference API
  phrasing_intents:
  - id: listModels
    intent: List models available to my key
    question: Which language and embedding models can I call with my API key?
  - id: createChatCompletion
    intent: Chat with a language model
    question: How do I send a conversation to a chat model and get a reply?
  - id: createEmbedding
    intent: Create vector embeddings
    question: How do I turn text into vector embeddings?
  - id: createImage
    intent: Generate an image from a prompt
    question: How do I generate an image from a text prompt?
  - id: createTranscription
    intent: Transcribe audio to text
    question: How do I turn an audio recording into text?
  - id: createSpeech
    intent: Generate speech from text
    question: How do I turn text into spoken audio?
  phrasing_ops: 6
  slug: bookmyhost-ai-api
artifact_total: 197
asyncapis:
- description: ''
  name: Bookmyhost Webhooks
  slug: bookmyhost-webhooks
common:
- group: other
  href: https://artifacts.apis.io/bookmyhost/capabilities/bookmyhost-capability-edges.yml
  title: Blazing Bullet Private Limited Business Capability Map
  type: CapabilityMap
  url: capabilities/bookmyhost-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bookmyhost/agentic-access/bookmyhost-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bookmyhost-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/bookmyhost/finops/bookmyhost-finops.yml
  title: ''
  type: FinOps
  url: finops/bookmyhost-finops.yml
- group: design
  href: https://artifacts.apis.io/bookmyhost/conventions/bookmyhost-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bookmyhost-conventions.yml
- group: design
  href: https://artifacts.apis.io/bookmyhost/conventions/bookmyhost-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bookmyhost-conventions.yml
- group: other
  href: https://artifacts.apis.io/bookmyhost/a2a/bookmyhost-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/bookmyhost-a2a.yml
- group: build
  href: https://artifacts.apis.io/bookmyhost/mcp/bookmyhost-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/bookmyhost-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/bookmyhost/authentication/bookmyhost-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bookmyhost-authentication.yml
- group: agent
  href: https://artifacts.apis.io/bookmyhost/mcp/bookmyhost-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bookmyhost-mcp.yml
- group: other
  href: https://artifacts.apis.io/bookmyhost/a2a/bookmyhost-agent-card.json
  title: ''
  type: A2AAgentCard
  url: a2a/bookmyhost-agent-card.json
- group: docs
  href: https://artifacts.apis.io/bookmyhost/openapi/_original/bookmyhost-public-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/bookmyhost-public-openapi.json
- group: agent
  title: ''
  type: AgenticAccess
  url: https://bookmyhost.com/.well-known/openapi.json
- group: other
  href: https://artifacts.apis.io/bookmyhost/well-known/bookmyhost-ai-catalog.json
  title: Blazing Bullet Private Limited Business Capability Map
  type: AICatalog
  url: well-known/bookmyhost-ai-catalog.json
- group: docs
  title: ''
  type: Documentation
  url: https://bookmyhost.com/guides
- group: commercial
  href: https://artifacts.apis.io/bookmyhost/plans/bookmyhost-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bookmyhost-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bookmyhost/rules/bookmyhost-rules.yml
  title: ''
  type: Spectral
  url: rules/bookmyhost-rules.yml
- group: design
  href: https://artifacts.apis.io/bookmyhost/json-ld/bookmyhost-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bookmyhost-context.jsonld
- group: design
  href: https://artifacts.apis.io/bookmyhost/vocabulary/bookmyhost-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bookmyhost-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bookmyhost/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bookmyhost/data-model/bookmyhost-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bookmyhost-data-model.yml
- group: design
  href: https://artifacts.apis.io/bookmyhost/errors/bookmyhost-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bookmyhost-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bookmyhost/conformance/bookmyhost-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bookmyhost-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bookmyhost/llms/bookmyhost-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bookmyhost-llms.txt
- group: agent
  href: https://artifacts.apis.io/bookmyhost/well-known/bookmyhost-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bookmyhost-well-known.yml
- group: other
  href: https://artifacts.apis.io/bookmyhost/hosts/bookmyhost-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bookmyhost-hosts.yml
- group: other
  href: https://artifacts.apis.io/bookmyhost/vendors/bookmyhost-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bookmyhost-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bookmyhost
- group: auth
  href: https://artifacts.apis.io/bookmyhost/security/bookmyhost-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bookmyhost-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bookmyhost.com/
- group: docs
  title: ''
  type: APIReference
  url: https://my.bookmyhost.com/developer
- group: start
  title: ''
  type: GettingStarted
  url: https://bookmyhost.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://bookmyhost.com/contact
- group: company
  title: ''
  type: Blog
  url: https://bookmyhost.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bookmyhost.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bookmyhost.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://bookmyhost.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://my.bookmyhost.com/register
- group: start
  title: ''
  type: Login
  url: https://my.bookmyhost.com/login
- group: commercial
  href: https://artifacts.apis.io/bookmyhost/terms/bookmyhost-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bookmyhost-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bookmyhost/privacy/bookmyhost-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bookmyhost-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bookmyhost/eligibility/bookmyhost-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bookmyhost-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bookmyhost/data-license/bookmyhost-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bookmyhost-data-license.yml
created: '2026-10-16'
description: Blazing Bullet Private Limited operates BookMyHost, an Indian cloud company founded in 2005 and incorporated on 29 August 2023. It runs its own Noida datacentre and network (AS152523), offering VPS, dedicated servers, and AI APIs with hourly billing, GST invoicing, and DDoS‑protected infrastructure across 50+ Indian cities. The team builds its own control panel and API, serving Indian businesses with local rupee pricing.
finops:
- has_sources: true
  method: derived
  name: Blazing Bullet Private Limited Finops
  primary_unit: subscription
  service_category: ''
  slug: bookmyhost-finops
  template: false
image: https://bookmyhost.com/brand-assets/1/og.png
json_schemas:
- name: AccessGroupCreateRequest
  property_count: 7
  slug: bookmyhost-access-group-create-request
- name: AccessGroupResponse
  property_count: 12
  slug: bookmyhost-access-group-response
- name: AccessGroupUpdateRequest
  property_count: 7
  slug: bookmyhost-access-group-update-request
- name: ActiveUsersAnalyticsResponse
  property_count: 1
  slug: bookmyhost-active-users-analytics-response
- name: AgentCard
  property_count: 18
  slug: bookmyhost-agent-card
- name: AgentConfig
  property_count: 10
  slug: bookmyhost-agent-config
- name: AgentCreateInfo
  property_count: 7
  slug: bookmyhost-agent-create-info
- name: AgentMakePublicResponse
  property_count: 3
  slug: bookmyhost-agent-make-public-response
- name: AgentResponse
  property_count: 17
  slug: bookmyhost-agent-response
- name: ApplyGuardrailRequest
  property_count: 6
  slug: bookmyhost-apply-guardrail-request
- name: AttachmentImpactResponse
  property_count: 6
  slug: bookmyhost-attachment-impact-response
- name: AuditLogResponse
  property_count: 9
  slug: bookmyhost-audit-log-response
- name: Body_audio_transcriptions_audio_transcriptions_post
  property_count: 1
  slug: bookmyhost-body-audio-transcriptions-audio-transcriptions-post
- name: Body_audio_transcriptions_v1_audio_transcriptions_post
  property_count: 1
  slug: bookmyhost-body-audio-transcriptions-v1-audio-transcriptions-post
- name: Body_convert_prompt_file_to_json_utils_dotprompt_json_converter_post
  property_count: 1
  slug: bookmyhost-body-convert-prompt-file-to-json-utils-dotprompt-json-converter-post
- name: Body_create_file_files_post
  property_count: 6
  slug: bookmyhost-body-create-file-files-post
- name: Body_create_file__provider__v1_files_post
  property_count: 6
  slug: bookmyhost-body-create-file-provider-v1-files-post
- name: Body_create_file_v1_files_post
  property_count: 6
  slug: bookmyhost-body-create-file-v1-files-post
- name: Body_image_edit_api_images_edits_post
  property_count: 4
  slug: bookmyhost-body-image-edit-api-images-edits-post
- name: Body_image_edit_api_openai_deployments__model__images_edits_post
  property_count: 4
  slug: bookmyhost-body-image-edit-api-openai-deployments-model-images-edits-post
- name: Body_image_edit_api_v1_images_edits_post
  property_count: 4
  slug: bookmyhost-body-image-edit-api-v1-images-edits-post
- name: Body_test_model_connection_health_test_connection_post
  property_count: 3
  slug: bookmyhost-body-test-model-connection-health-test-connection-post
- name: Body_token_endpoint__mcp_server_name__token_post
  property_count: 8
  slug: bookmyhost-body-token-endpoint-mcp-server-name-token-post
- name: Body_token_endpoint_token_post
  property_count: 8
  slug: bookmyhost-body-token-endpoint-token-post
- name: BudgetDeleteRequest
  property_count: 1
  slug: bookmyhost-budget-delete-request
- name: BudgetNewRequest
  property_count: 9
  slug: bookmyhost-budget-new-request
- name: BudgetRequest
  property_count: 1
  slug: bookmyhost-budget-request
- name: BulkUpdateTeamKeysRequest
  property_count: 4
  slug: bookmyhost-bulk-update-team-keys-request
- name: BulkUpdateUserResponse
  property_count: 4
  slug: bookmyhost-bulk-update-user-response
- name: CachePingResponse
  property_count: 6
  slug: bookmyhost-cache-ping-response
- name: CacheSettingsResponse
  property_count: 3
  slug: bookmyhost-cache-settings-response
- name: CacheSettingsUpdateRequest
  property_count: 1
  slug: bookmyhost-cache-settings-update-request
- name: CacheTestRequest
  property_count: 1
  slug: bookmyhost-cache-test-request
- name: CacheTestResponse
  property_count: 3
  slug: bookmyhost-cache-test-response
- name: CallbackLogsRequest
  property_count: 1
  slug: bookmyhost-callback-logs-request
- name: CallbackLogsResponse
  property_count: 3
  slug: bookmyhost-callback-logs-response
- name: CallbacksByType
  property_count: 3
  slug: bookmyhost-callbacks-by-type
- name: ChatCompletionAssistantMessage
  property_count: 9
  slug: bookmyhost-chat-completion-assistant-message
- name: ChatCompletionDeveloperMessage
  property_count: 4
  slug: bookmyhost-chat-completion-developer-message
- name: ChatCompletionFunctionMessage
  property_count: 4
  slug: bookmyhost-chat-completion-function-message
- name: ChatCompletionRequest
  property_count: 11
  slug: bookmyhost-chat-completion-request
- name: ChatCompletion
  property_count: 6
  slug: bookmyhost-chat-completion
- name: ChatCompletionSystemMessage
  property_count: 4
  slug: bookmyhost-chat-completion-system-message
- name: ChatCompletionToolMessage
  property_count: 3
  slug: bookmyhost-chat-completion-tool-message
- name: ChatCompletionUserMessage
  property_count: 3
  slug: bookmyhost-chat-completion-user-message
- name: ComplianceCheckRequest
  property_count: 5
  slug: bookmyhost-compliance-check-request
- name: ComplianceResponse
  property_count: 3
  slug: bookmyhost-compliance-response
- name: CoordinationRedisSettingsRequest
  property_count: 1
  slug: bookmyhost-coordination-redis-settings-request
- name: CoordinationRedisSettingsResponse
  property_count: 3
  slug: bookmyhost-coordination-redis-settings-response
- name: CoordinationRedisTestResponse
  property_count: 2
  slug: bookmyhost-coordination-redis-test-response
- name: CostEstimateRequest
  property_count: 5
  slug: bookmyhost-cost-estimate-request
- name: CostEstimateResponse
  property_count: 20
  slug: bookmyhost-cost-estimate-response
- name: CreateCredentialItem
  property_count: 4
  slug: bookmyhost-create-credential-item
- name: CreateJWTKeyMappingRequest
  property_count: 4
  slug: bookmyhost-create-jwtkey-mapping-request
- name: CreateSearchToolRequest
  property_count: 1
  slug: bookmyhost-create-search-tool-request
- name: CredentialItem
  property_count: 3
  slug: bookmyhost-credential-item
- name: CustomerResponse
  property_count: 10
  slug: bookmyhost-customer-response
- name: DefaultInternalUserParams
  property_count: 5
  slug: bookmyhost-default-internal-user-params
- name: DefaultTeamSettingsResponse
  property_count: 2
  slug: bookmyhost-default-team-settings-response
- name: DefaultTeamSSOParams
  property_count: 6
  slug: bookmyhost-default-team-ssoparams
- name: DeleteCustomersResponse
  property_count: 2
  slug: bookmyhost-delete-customers-response
- name: DeleteJWTKeyMappingRequest
  property_count: 1
  slug: bookmyhost-delete-jwtkey-mapping-request
- name: DeleteProjectRequest
  property_count: 1
  slug: bookmyhost-delete-project-request
- name: DeleteSkillResponse
  property_count: 2
  slug: bookmyhost-delete-skill-response
- name: DistinctTagsResponse
  property_count: 1
  slug: bookmyhost-distinct-tags-response
- name: EmailEventSettingsResponse
  property_count: 1
  slug: bookmyhost-email-event-settings-response
- name: EmailEventSettingsUpdateRequest
  property_count: 1
  slug: bookmyhost-email-event-settings-update-request
- name: EmbeddingResponse
  property_count: 4
  slug: bookmyhost-embedding-response
- name: EnrichTemplateRequest
  property_count: 5
  slug: bookmyhost-enrich-template-request
- name: Eval
  property_count: 8
  slug: bookmyhost-eval
- name: FallbackCreateRequest
  property_count: 3
  slug: bookmyhost-fallback-create-request
- name: FallbackDeleteResponse
  property_count: 3
  slug: bookmyhost-fallback-delete-response
- name: FallbackGetResponse
  property_count: 3
  slug: bookmyhost-fallback-get-response
- name: FallbackResponse
  property_count: 4
  slug: bookmyhost-fallback-response
- name: GenerateKeyRequest
  property_count: 49
  slug: bookmyhost-generate-key-request
- name: GenerateKeyResponse
  property_count: 53
  slug: bookmyhost-generate-key-response
- name: GuardrailSubmissionItem
  property_count: 13
  slug: bookmyhost-guardrail-submission-item
- name: ImageRequest
  property_count: 5
  slug: bookmyhost-image-request
- name: InternalUserSettingsResponse
  property_count: 2
  slug: bookmyhost-internal-user-settings-response
- name: IPAddress
  property_count: 1
  slug: bookmyhost-ipaddress
- name: JWTKeyMappingResponse
  property_count: 9
  slug: bookmyhost-jwtkey-mapping-response
- name: ListEvalsResponse
  property_count: 5
  slug: bookmyhost-list-evals-response
- name: ListPluginsResponse
  property_count: 2
  slug: bookmyhost-list-plugins-response
- name: ListPromptsResponse
  property_count: 1
  slug: bookmyhost-list-prompts-response
- name: ListSearchToolsResponse
  property_count: 1
  slug: bookmyhost-list-search-tools-response
- name: ListSkillsResponse
  property_count: 3
  slug: bookmyhost-list-skills-response
- name: LiteLLM_MemoryRow
  property_count: 10
  slug: bookmyhost-lite-llm-memory-row
- name: LiteLLM_OrganizationMembershipTable
  property_count: 10
  slug: bookmyhost-lite-llm-organization-membership-table
- name: LiteLLM_OrganizationTableWithMembers
  property_count: 17
  slug: bookmyhost-lite-llm-organization-table-with-members
- name: LiteLLM_ProjectTable
  property_count: 19
  slug: bookmyhost-lite-llm-project-table
- name: LiteLLM_ProxyModelTable
  property_count: 9
  slug: bookmyhost-lite-llm-proxy-model-table
- name: LiteLLM_SpendLogs
  property_count: 19
  slug: bookmyhost-lite-llm-spend-logs
- name: LiteLLM_VerificationToken
  property_count: 45
  slug: bookmyhost-lite-llm-verification-token
- name: LiteLLMFineTuningJobCreate
  property_count: 8
  slug: bookmyhost-lite-llmfine-tuning-job-create
- name: MakeAgentsPublicRequest
  property_count: 1
  slug: bookmyhost-make-agents-public-request
- name: MCPPublicServer
  property_count: 8
  slug: bookmyhost-mcppublic-server
- name: MCPSemanticFilterSettingsResponse
  property_count: 2
  slug: bookmyhost-mcpsemantic-filter-settings-response
- name: MCPSemanticFilterSettings
  property_count: 4
  slug: bookmyhost-mcpsemantic-filter-settings
- name: MemoryCreateRequest
  property_count: 5
  slug: bookmyhost-memory-create-request
- name: MemoryDeleteResponse
  property_count: 2
  slug: bookmyhost-memory-delete-response
- name: MemoryListResponse
  property_count: 2
  slug: bookmyhost-memory-list-response
- name: MemoryUpdateRequest
  property_count: 4
  slug: bookmyhost-memory-update-request
- name: ModelGroupInfoProxy
  property_count: 24
  slug: bookmyhost-model-group-info-proxy
- name: ModelList
  property_count: 2
  slug: bookmyhost-model-list
- name: NewCustomerRequest
  property_count: 16
  slug: bookmyhost-new-customer-request
- name: NewMCPServerRequest
  property_count: 33
  slug: bookmyhost-new-mcpserver-request
- name: NewModelGroupRequest
  property_count: 3
  slug: bookmyhost-new-model-group-request
- name: NewModelGroupResponse
  property_count: 4
  slug: bookmyhost-new-model-group-response
- name: NewOrganizationRequest
  property_count: 16
  slug: bookmyhost-new-organization-request
- name: NewOrganizationResponse
  property_count: 15
  slug: bookmyhost-new-organization-response
- name: NewProjectRequest
  property_count: 22
  slug: bookmyhost-new-project-request
- name: NewProjectResponse
  property_count: 19
  slug: bookmyhost-new-project-response
- name: NewTeamRequest
  property_count: 41
  slug: bookmyhost-new-team-request
- name: NewUserRequest
  property_count: 37
  slug: bookmyhost-new-user-request
- name: NewUserResponse
  property_count: 57
  slug: bookmyhost-new-user-response
- name: OkEnvelope
  property_count: 2
  slug: bookmyhost-ok-envelope
- name: OrganizationMemberUpdateRequest
  property_count: 5
  slug: bookmyhost-organization-member-update-request
- name: PaginatedAuditLogResponse
  property_count: 5
  slug: bookmyhost-paginated-audit-log-response
- name: PassThroughEndpointResponse
  property_count: 1
  slug: bookmyhost-pass-through-endpoint-response
- name: PassThroughGenericEndpoint
  property_count: 12
  slug: bookmyhost-pass-through-generic-endpoint
- name: PatchAgentRequest
  property_count: 10
  slug: bookmyhost-patch-agent-request
- name: PatchPromptRequest
  property_count: 2
  slug: bookmyhost-patch-prompt-request
- name: PerUserAnalyticsResponse
  property_count: 5
  slug: bookmyhost-per-user-analytics-response
- name: PolicyAttachmentCreateRequest
  property_count: 6
  slug: bookmyhost-policy-attachment-create-request
- name: PolicyAttachmentDBResponse
  property_count: 11
  slug: bookmyhost-policy-attachment-dbresponse
- name: PolicyCreateRequest
  property_count: 7
  slug: bookmyhost-policy-create-request
- name: PolicyDBResponse
  property_count: 18
  slug: bookmyhost-policy-dbresponse
- name: PolicyInfoResponse
  property_count: 6
  slug: bookmyhost-policy-info-response
- name: PolicyMatchContext
  property_count: 4
  slug: bookmyhost-policy-match-context
- name: PolicyTestResponse
  property_count: 4
  slug: bookmyhost-policy-test-response
- name: PolicyUpdateRequest
  property_count: 7
  slug: bookmyhost-policy-update-request
- name: PolicyValidationResponse
  property_count: 3
  slug: bookmyhost-policy-validation-response
- name: PromptInfoResponse
  property_count: 3
  slug: bookmyhost-prompt-info-response
- name: Prompt
  property_count: 3
  slug: bookmyhost-prompt
- name: ProviderBudgetResponse
  property_count: 1
  slug: bookmyhost-provider-budget-response
- name: ProviderCreateInfo
  property_count: 5
  slug: bookmyhost-provider-create-info
- name: PublicModelHubInfo
  property_count: 4
  slug: bookmyhost-public-model-hub-info
- name: RawRequestTypedDict
  property_count: 4
  slug: bookmyhost-raw-request-typed-dict
- name: RealtimeClientSecretResponse
  property_count: 3
  slug: bookmyhost-realtime-client-secret-response
- name: RegenerateKeyRequest
  property_count: 52
  slug: bookmyhost-regenerate-key-request
- name: RegisterGuardrailRequest
  property_count: 4
  slug: bookmyhost-register-guardrail-request
- name: RegisterPluginRequest
  property_count: 10
  slug: bookmyhost-register-plugin-request
- name: RouterFieldsResponse
  property_count: 2
  slug: bookmyhost-router-fields-response
- name: RouterSettingsResponse
  property_count: 3
  slug: bookmyhost-router-settings-response
- name: Run
  property_count: 17
  slug: bookmyhost-run
- name: SCIMGroup
  property_count: 6
  slug: bookmyhost-scimgroup
- name: SCIMListResponse
  property_count: 5
  slug: bookmyhost-scimlist-response
- name: SCIMPatchOp
  property_count: 2
  slug: bookmyhost-scimpatch-op
- name: SCIMServiceProviderConfig
  property_count: 9
  slug: bookmyhost-scimservice-provider-config
- name: SCIMUser
  property_count: 10
  slug: bookmyhost-scimuser
- name: Skill
  property_count: 7
  slug: bookmyhost-skill
- name: SpendAnalyticsPaginatedResponse
  property_count: 2
  slug: bookmyhost-spend-analytics-paginated-response
- name: SpendCalculateRequest
  property_count: 3
  slug: bookmyhost-spend-calculate-request
- name: SSOConfig
  property_count: 15
  slug: bookmyhost-ssoconfig
- name: SSOSettingsResponse
  property_count: 2
  slug: bookmyhost-ssosettings-response
- name: TagNewRequest
  property_count: 12
  slug: bookmyhost-tag-new-request
- name: TagUpdateRequest
  property_count: 12
  slug: bookmyhost-tag-update-request
- name: TestCustomCodeGuardrailRequest
  property_count: 4
  slug: bookmyhost-test-custom-code-guardrail-request
- name: TestPoliciesAndGuardrailsRequest
  property_count: 6
  slug: bookmyhost-test-policies-and-guardrails-request
- name: TestPromptRequest
  property_count: 3
  slug: bookmyhost-test-prompt-request
- name: TestSearchToolConnectionRequest
  property_count: 1
  slug: bookmyhost-test-search-tool-connection-request
- name: TokenCountDetailsResponse
  property_count: 2
  slug: bookmyhost-token-count-details-response
- name: TokenCountRequest
  property_count: 6
  slug: bookmyhost-token-count-request
- name: TokenCountResponse
  property_count: 8
  slug: bookmyhost-token-count-response
- name: TranscriptionRequest
  property_count: 5
  slug: bookmyhost-transcription-request
- name: TransformRequestBody
  property_count: 2
  slug: bookmyhost-transform-request-body
- name: UiDiscoveryEndpoints
  property_count: 8
  slug: bookmyhost-ui-discovery-endpoints
- name: UnblockUsersResponse
  property_count: 1
  slug: bookmyhost-unblock-users-response
- name: UpdateCustomerRequest
  property_count: 8
  slug: bookmyhost-update-customer-request
- name: updateDeployment
  property_count: 4
  slug: bookmyhost-update-deployment
- name: UpdateJWTKeyMappingRequest
  property_count: 4
  slug: bookmyhost-update-jwtkey-mapping-request
- name: UpdateKeyRequest
  property_count: 47
  slug: bookmyhost-update-key-request
- name: UpdateProjectRequest
  property_count: 22
  slug: bookmyhost-update-project-request
- name: UpdateSearchToolRequest
  property_count: 1
  slug: bookmyhost-update-search-tool-request
- name: UpdateTeamRequest
  property_count: 35
  slug: bookmyhost-update-team-request
- name: UpdateUserRequest
  property_count: 33
  slug: bookmyhost-update-user-request
- name: UsageDetailResponse
  property_count: 12
  slug: bookmyhost-usage-detail-response
- name: UsageOverviewResponse
  property_count: 5
  slug: bookmyhost-usage-overview-response
- name: UserInfoV2Response
  property_count: 14
  slug: bookmyhost-user-info-v2-response
- name: UserListResponse
  property_count: 5
  slug: bookmyhost-user-list-response
jsonld:
- class_count: 13
  name: Bookmyhost Context
  property_count: 32
  slug: bookmyhost-context
layout: provider
mcp_servers:
- description: Remote MCP server at bookmyhost.com.
  name: Blazing Bullet Private Limited MCP Server
  slug: bookmyhost-mcp-yml
modified: '2026-12-02'
name: Blazing Bullet Private Limited
nav: Providers
network: true
overview: 'Blazing Bullet Private Limited publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: BookMyHost API and BookMyHost AI Inference API. Tagged areas include Company, Cloud, Hosting, VPS, and India.


  The Blazing Bullet Private Limited catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Blazing Bullet Private Limited''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 35 more developer resources.'
plans:
- name: Blazing Bullet Private Limited Plans Pricing
  plan_count: 10
  slug: bookmyhost-plans-pricing
- name: Blazing Bullet Private Limited Price Estimates
  plan_count: 0
  slug: bookmyhost-price-estimates
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Blazing Bullet Private Limited API Rules
  rule_count: 57
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 1
  slug: bookmyhost-rules
score:
  band: strong
  composite: 57.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 53.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.13
  coverage:
    artifact_dirs: 40
    catalog_earned: 75.8
    catalog_earned_first_party: 12.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 48.3
    discoverability: 71.7
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 1.8
      derived: 0
      marker_coverage: 0.0
      total: 111
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/bookmyhost/bookmyhost-2026-11-03T122226.png
security:
- kind: authentication
  name: Blazing Bullet Private Limited Authentication
  slug: bookmyhost-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Blazing Bullet Private Limited Domain Security
  slug: bookmyhost-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: chat-completion
  slug: bookmyhost-chat-completion
  url: https://artifacts.apis.io/bookmyhost/skills/bookmyhost-chat-completion.md
- name: embeddings
  slug: bookmyhost-embeddings
  url: https://artifacts.apis.io/bookmyhost/skills/bookmyhost-embeddings.md
- name: image-generation
  slug: bookmyhost-image-generation
  url: https://artifacts.apis.io/bookmyhost/skills/bookmyhost-image-generation.md
- name: model-list
  slug: bookmyhost-model-list
  url: https://artifacts.apis.io/bookmyhost/skills/bookmyhost-model-list.md
- name: speech
  slug: bookmyhost-speech
  url: https://artifacts.apis.io/bookmyhost/skills/bookmyhost-speech.md
slug: bookmyhost
tags:
- Company
- Cloud
- Hosting
- VPS
- India
website: https://bookmyhost.com/
---
