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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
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
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 68.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: OpenRouter Agentic Access
  operation_count: 12
  slug: openrouter-agentic-access
  summary_line: 12 operations · 5 acting
api_count: 3
apis:
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Legacy completions endpoint.
  name: OpenRouter Completions API
  phrasing_intents:
  - id: createCompletion
    intent: Generate a text completion from a prompt
    question: How do I get a model to finish a piece of text I give it?
  phrasing_ops: 1
  slug: openrouter-completions-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Account credit balance and usage.
  name: OpenRouter Credits API
  phrasing_intents:
  - id: getCredits
    intent: Check my account credit balance
    question: How many OpenRouter credits do I have left?
  phrasing_ops: 1
  slug: openrouter-credits-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Query stats and usage for completed generations.
  name: OpenRouter Generation API
  phrasing_intents:
  - id: getGeneration
    intent: Get token and cost stats for a generation
    question: How many tokens did a completed generation use and how much did it cost?
  phrasing_ops: 1
  slug: openrouter-generation-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Provisioning and management of API keys.
  name: OpenRouter Keys API
  phrasing_intents:
  - id: listKeys
    intent: List my provisioned API keys
    question: Which API keys have I provisioned under my own key?
  - id: createKey
    intent: Create an API key with a credit limit
    question: How do I create a new API key for my provisioned account?
  - id: getKey
    intent: Get an API key
    question: What are the details of one provisioned API key?
  - id: deleteKey
    intent: Delete an API key
    question: How do I revoke an API key I provisioned?
  - id: updateKey
    intent: Update an API key
    question: Can I rename or edit a provisioned API key?
  phrasing_ops: 5
  slug: openrouter-keys-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Discover available models and their endpoints.
  name: OpenRouter Models API
  phrasing_intents:
  - id: getModels
    intent: List models available through OpenRouter
    question: Which AI models can I call through OpenRouter?
  - id: listModelEndpoints
    intent: List endpoints serving a model
    question: Which provider endpoints serve a particular model, and what do they cost?
  phrasing_ops: 2
  slug: openrouter-models-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: List supported providers.
  name: OpenRouter Providers API
  phrasing_intents:
  - id: listProviders
    intent: List supported model providers
    question: Which AI model providers does OpenRouter support?
  phrasing_ops: 1
  slug: openrouter-providers-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Alpha feature endpoints for Decisions requests
  name: OpenRouter Alpha.decisions API
  phrasing_intents:
  - id: createApiAlphaDecisions
    intent: Ask a Decisions model typed questions
    question: How do I ask a Decisions model to score a piece of content?
  phrasing_ops: 1
  slug: openrouter-alpha-decisions-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Alpha feature endpoints for Extractions requests
  name: OpenRouter Alpha.extractions API
  phrasing_intents:
  - id: createApiAlphaExtractions
    intent: Extract fields from text and images
    question: How do I extract typed fields from a state string and images?
  phrasing_ops: 1
  slug: openrouter-alpha-extractions-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Analytics and usage endpoints
  name: OpenRouter Analytics API
  phrasing_intents:
  - id: getUserActivity
    intent: Get usage activity grouped by endpoint
    question: How much has my app used each endpoint over the last 30 days?
  - id: getAnalyticsMeta
    intent: List available analytics metrics and dimensions
    question: What metrics and dimensions can I use in an analytics query?
  - id: queryAnalytics
    intent: Query usage analytics over a time range
    question: How do I break down my usage by API key tag over time?
  phrasing_ops: 3
  slug: openrouter-analytics-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Anthropic Messages endpoints
  name: OpenRouter Anthropic Messages API
  phrasing_intents:
  - id: createMessages
    intent: Send a message to an Anthropic model
    question: How do I send a prompt to Claude through OpenRouter?
  phrasing_ops: 1
  slug: openrouter-anthropic-messages-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: API key management endpoints
  name: OpenRouter API Keys API
  phrasing_intents:
  - id: getCurrentKey
    intent: Get the API key I'm using
    question: Which OpenRouter API key is my current session authenticated with?
  - id: list
    intent: List my API keys
    question: What API keys have I created and what are their limits?
  - id: createKeys
    intent: Create a new API key
    question: How do I create a new API key with a spending limit?
  - id: deleteKeys
    intent: Delete an API key
    question: How do I revoke an old API key?
  - id: getKey
    intent: Get one API key by hash
    question: What are the details of a specific API key?
  - id: updateKeys
    intent: Update an API key
    question: How do I rename an API key or change its limit?
  phrasing_ops: 6
  slug: openrouter-api-keys-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Submit, list, poll, cancel, and delete asynchronous batches of inference requests. See https://openrouter.ai/docs/batch-quickstart.
  name: OpenRouter Batch API
  phrasing_intents:
  - id: listBatches
    intent: List async batch jobs
    question: Which asynchronous batch jobs have I submitted?
  - id: createBatches
    intent: Submit a batch of async requests
    question: How do I send a large number of chat or completion requests in the background?
  - id: deleteBatch
    intent: Delete a finished batch job
    question: How do I remove a batch job's stored requests and results?
  - id: getBatches
    intent: Get an async batch job
    question: What is the status of one batch job?
  - id: cancelBatch
    intent: Cancel a running batch job
    question: Can I stop a batch job that is still in progress?
  - id: getBatchResults
    intent: Download a finished batch's results
    question: Where do I get the results of a completed batch?
  phrasing_ops: 6
  slug: openrouter-batch-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Benchmarks endpoints
  name: OpenRouter Benchmarks API
  phrasing_intents:
  - id: getBenchmarks
    intent: Compare models across benchmarks
    question: How do I compare models on the Artificial Analysis intelligence index?
  phrasing_ops: 1
  slug: openrouter-benchmarks-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Deprecated alias of responses. Use responses instead; scheduled for removal (sunset date TBD).
  name: OpenRouter Beta.responses API
  phrasing_intents:
  - id: createResponses
    intent: Create a streaming or non-streaming response
    question: How do I send a prompt and get a streaming response back?
  phrasing_ops: 1
  slug: openrouter-beta-responses-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: BYOK endpoints
  name: OpenRouter BYOK API
  phrasing_intents:
  - id: listBYOKKeys
    intent: List bring-your-own-key credentials
    question: Which provider keys have I brought into OpenRouter?
  - id: createBYOKKey
    intent: Add a bring-your-own-key credential
    question: How do I connect my own OpenAI or Anthropic key to OpenRouter?
  - id: deleteBYOKKey
    intent: Delete a bring-your-own-key credential
    question: How do I remove a BYOK credential I no longer use?
  - id: getBYOKKey
    intent: Get a bring-your-own-key credential
    question: What models and users is a specific BYOK credential allowed to reach?
  - id: updateBYOKKey
    intent: Rotate or restrict a bring-your-own-key credential
    question: Can I rotate the raw provider API key inside a BYOK credential?
  phrasing_ops: 5
  slug: openrouter-byok-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Task classification market-share endpoints
  name: OpenRouter Classifications API
  phrasing_intents:
  - id: getTaskClassifications
    intent: See how traffic is split by task classification
    question: What share of my traffic goes to code generation versus web search?
  phrasing_ops: 1
  slug: openrouter-classifications-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Containers endpoints
  name: OpenRouter Containers API
  phrasing_intents:
  - id: listContainerFiles
    intent: List files in a container
    question: Which files are stored in a container session?
  - id: getContainerFile
    intent: Get metadata of a container file
    question: What are the metadata details of one file in a container?
  - id: downloadContainerFileContent
    intent: Download a container file's raw content
    question: How do I download the raw bytes of a file inside a container?
  - id: promoteContainerFile
    intent: Promote a container file to workspace documents
    question: How do I save a container file so it survives the session?
  phrasing_ops: 4
  slug: openrouter-containers-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: 'Public OpenRouter usage datasets. Data returned by these endpoints is licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/): reuse and republish it, including commercially, with attr'
  name: OpenRouter Datasets API
  phrasing_intents:
  - id: getAppRankings
    intent: Rank public apps by token usage
    question: Which public apps use the most tokens on OpenRouter?
  - id: getRankingsDaily
    intent: Get daily token totals for top models
    question: What were the top 50 models by daily token usage?
  - id: getSessionCost
    intent: Get cost per session by harness and model
    question: How much does each harness cost per session?
  phrasing_ops: 3
  slug: openrouter-datasets-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Text embedding endpoints
  name: OpenRouter Embeddings API
  phrasing_intents:
  - id: createEmbeddings
    intent: Embed text into vectors
    question: How do I turn a search query into embedding vectors?
  - id: listEmbeddingsModels
    intent: List available embedding models
    question: Which embedding models can I send text to?
  phrasing_ops: 2
  slug: openrouter-embeddings-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Deprecated alias of externalUsers. Use externalUsers instead; scheduled for removal (sunset date TBD).
  name: OpenRouter End Users API
  phrasing_intents:
  - id: listExternalUsers
    intent: List external users registered to my org
    question: Which external users have registered tracking IDs under my organization?
  - id: createExternalUser
    intent: Register an external user
    question: How do I register a caller-supplied tracking ID for my app's users?
  - id: deleteExternalUser
    intent: Deactivate an external user
    question: How do I deactivate an external user without deleting their tracking ID?
  - id: getExternalUser
    intent: Get an external user registration
    question: What state is a registered external user in?
  - id: updateExternalUser
    intent: Activate or deactivate an external user
    question: Can I reactivate an external user I deactivated?
  phrasing_ops: 5
  slug: openrouter-end-users-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Endpoint information
  name: OpenRouter Endpoints API
  phrasing_intents:
  - id: listEndpointsZdr
    intent: Preview the impact of ZDR on endpoints
    question: How would Zero-Device Routing change which endpoints I can use?
  - id: listEndpoints
    intent: List endpoints for a model
    question: Which endpoints does a specific model expose?
  phrasing_ops: 2
  slug: openrouter-endpoints-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: External Users endpoints
  name: OpenRouter External Users API
  phrasing_intents:
  - id: listExternalUsers
    intent: List external users registered to my org
    question: Which external users have registered tracking IDs under my organization?
  - id: createExternalUser
    intent: Register an external user tracking ID
    question: How do I register a caller-supplied tracking ID for my external users?
  - id: deleteExternalUser
    intent: Deactivate an external user registration
    question: How do I deactivate an external user without deleting its tracking ID?
  - id: getExternalUser
    intent: Get an external user registration
    question: What state is a particular external user registration in?
  - id: updateExternalUser
    intent: Activate or deactivate an external user
    question: How do I reactivate an external user registration?
  phrasing_ops: 5
  slug: openrouter-external-users-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Files endpoints
  name: OpenRouter Files API
  phrasing_intents:
  - id: listFiles
    intent: List files in my workspace
    question: Which files have I uploaded to OpenRouter?
  - id: uploadFile
    intent: Upload a file to my workspace
    question: How do I upload a PDF or document so I can reference it later?
  - id: deleteFile
    intent: Delete a file from my workspace
    question: Can I delete a file I uploaded by mistake?
  - id: getFileMetadata
    intent: Get metadata for a file
    question: What type and size is a file I uploaded?
  - id: downloadFileContent
    intent: Download the raw bytes of a file
    question: How do I download the raw bytes of a file?
  phrasing_ops: 5
  slug: openrouter-files-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Generation history endpoints
  name: OpenRouter Generations API
  phrasing_intents:
  - id: getGeneration
    intent: Get metadata for a generation
    question: How do I see the request and usage metadata for a generation?
  - id: listGenerationContent
    intent: Get the prompt, completion and error content of a generation
    question: Where can I read the prompt and completion OpenRouter stored for a generation?
  - id: submitGenerationFeedback
    intent: Submit feedback on a generation
    question: How do I report a generation as harmful or bad?
  phrasing_ops: 3
  slug: openrouter-generations-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Guardrail Policies endpoints
  name: OpenRouter Guardrail Policies API
  phrasing_intents:
  - id: listAccountPolicies
    intent: List workspace-wide guardrail policies
    question: Which moderation, budget and model availability policies apply across my workspaces?
  - id: createAccountPolicy
    intent: Create a workspace-wide guardrail policy
    question: How do I set a budget or content moderation policy for my whole workspace?
  - id: deleteAccountPolicy
    intent: Delete a workspace-wide policy
    question: How do I remove a workspace-wide policy?
  - id: updateAccountPolicy
    intent: Replace a workspace-wide policy
    question: How do I change the coverage of a workspace-wide policy?
  - id: getApiKeyPolicyAssignment
    intent: Get an API key's policy assignment
    question: Which guardrail policies apply to a particular API key?
  - id: changeApiKeyPolicyAssignment
    intent: Assign or unassign a policy for an API key
    question: How do I assign a guardrail policy to an API key?
  - id: getMemberPolicyAssignment
    intent: Get a member's policy assignment
    question: Which guardrail policies apply to a particular member?
  - id: changeMemberPolicyAssignment
    intent: Assign or unassign a policy for a member
    question: How do I assign a guardrail policy to a member?
  phrasing_ops: 33
  slug: openrouter-guardrail-policies-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Guardrails endpoints
  name: OpenRouter Guardrails API
  phrasing_intents:
  - id: listGuardrails
    intent: List my guardrails
    question: Which guardrails have I created to restrict which models my keys can use?
  - id: createGuardrail
    intent: Create a guardrail
    question: How do I block certain models or providers from being used by my API keys?
  - id: deleteGuardrail
    intent: Delete a guardrail
    question: How do I remove a guardrail I no longer use?
  - id: getGuardrail
    intent: Get a guardrail
    question: What models and providers does a particular guardrail allow?
  - id: updateGuardrail
    intent: Update a guardrail
    question: Can I change the allowed models on a guardrail I already created?
  - id: listGuardrailKeyAssignments
    intent: List API keys assigned to a guardrail
    question: Which API keys are currently governed by a specific guardrail?
  - id: bulkAssignKeysToGuardrail
    intent: Assign several keys to a guardrail
    question: How do I assign many API keys to one guardrail at once?
  - id: bulkUnassignKeysFromGuardrail
    intent: Unassign several keys from a guardrail
    question: How do I stop a guardrail from applying to a batch of API keys?
  phrasing_ops: 13
  slug: openrouter-guardrails-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Images endpoints
  name: OpenRouter Images API
  phrasing_intents:
  - id: createImages
    intent: Generate an image from a text prompt
    question: How do I generate an image from a text prompt through OpenRouter?
  - id: createImagesJobs
    intent: Submit an asynchronous image generation job
    question: Can I submit an image generation job and poll it later?
  - id: listImagesJobs
    intent: Poll an image generation job
    question: How do I check whether my asynchronous image job has finished?
  - id: listImageModels
    intent: List image generation models
    question: Which image generation models are available?
  - id: listImageModelEndpoints
    intent: List endpoints for an image model
    question: What parameters and pricing does a specific image model endpoint support?
  phrasing_ops: 5
  slug: openrouter-images-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: OAuth authentication endpoints
  name: OpenRouter OAuth API
  phrasing_intents:
  - id: exchangeAuthCodeForAPIKey
    intent: Exchange an OAuth code for an API key
    question: How do I turn an OAuth authorization code into a user API key?
  - id: createAuthKeysCode
    intent: Create an OAuth authorization code
    question: How do I generate an authorization code for a user to exchange for an API key?
  - id: listOauthJwks
    intent: Get the JWKS for verifying access tokens
    question: Which public keys does OpenRouter use to sign access tokens?
  - id: createOauthToken
    intent: Exchange a workload identity token for an access token
    question: How do I exchange a JWT from my identity provider for an OpenRouter access token?
  phrasing_ops: 4
  slug: openrouter-oauth-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Observability endpoints
  name: OpenRouter Observability API
  phrasing_intents:
  - id: listObservabilityDestinations
    intent: List observability destinations
    question: Which observability destinations are configured for my workspace?
  - id: createObservabilityDestination
    intent: Create an observability destination
    question: How do I forward my API call logs to a destination?
  - id: deleteObservabilityDestination
    intent: Delete an observability destination
    question: Can I remove an observability destination?
  - id: getObservabilityDestination
    intent: Get an observability destination
    question: What config does a specific observability destination have?
  - id: updateObservabilityDestination
    intent: Update an observability destination
    question: How do I change the sampling rate of an existing destination?
  phrasing_ops: 5
  slug: openrouter-observability-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Organization endpoints
  name: OpenRouter Organization API
  phrasing_intents:
  - id: listOrganizationMembers
    intent: List members of my organization
    question: Who are the members of my OpenRouter organization?
  - id: getOrganizationSettings
    intent: Get my organization's settings
    question: What settings are configured for my organization?
  - id: updateOrganizationSettings
    intent: Turn the filtered model catalog on or off
    question: How do I restrict which models my organization can use?
  phrasing_ops: 3
  slug: openrouter-organization-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Presets endpoints
  name: OpenRouter Presets API
  phrasing_intents:
  - id: listPresets
    intent: List my saved presets
    question: Which saved presets do I have in my OpenRouter account?
  - id: deletePreset
    intent: Archive a preset
    question: How do I stop a preset from resolving for inference?
  - id: getPreset
    intent: Get a preset's current version
    question: What model and settings does a particular preset use right now?
  - id: createPresetsChatCompletions
    intent: Save a chat preset from a chat request
    question: Can I save a chat-completions request as a preset?
  - id: createPresetsMessages
    intent: Save a messages preset from a messages request
    question: Can I save a messages request as a preset?
  - id: createPresetsResponses
    intent: Create a preset from a responses request
    question: How do I save a responses-style inference request as a preset?
  - id: restorePreset
    intent: Reactivate an archived preset
    question: How do I bring back a preset I archived?
  - id: listPresetVersions
    intent: List all versions of a preset
    question: What versions exist for a preset?
  phrasing_ops: 9
  slug: openrouter-presets-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Private Endpoints endpoints
  name: OpenRouter Private Endpoints API
  phrasing_intents:
  - id: listPrivateEndpoints
    intent: List private endpoints
    question: Which private endpoints has my organization registered?
  - id: createPrivateEndpoint
    intent: Create a private endpoint
    question: How do I register my own model deployment as a private endpoint?
  - id: deletePrivateEndpoint
    intent: Delete a private endpoint
    question: How do I delete a private endpoint I no longer use?
  - id: getPrivateEndpoint
    intent: Get a private endpoint
    question: What upstream settings and pricing does a private endpoint have?
  - id: updatePrivateEndpoint
    intent: Update a private endpoint
    question: Can I change the pricing or settings of a private endpoint?
  - id: activatePrivateEndpoint
    intent: Activate a validated private endpoint
    question: How do I make a validated private endpoint routable?
  - id: disablePrivateEndpoint
    intent: Disable a private endpoint
    question: How do I stop routing to a private endpoint without deleting it?
  - id: enablePrivateEndpoint
    intent: Enable a disabled private endpoint
    question: How do I turn a disabled private endpoint back on?
  phrasing_ops: 9
  slug: openrouter-private-endpoints-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Private Providers endpoints
  name: OpenRouter Private Providers API
  phrasing_intents:
  - id: listPrivateProviders
    intent: List private providers
    question: Which private providers has my organization set up?
  - id: createPrivateProvider
    intent: Create a private provider
    question: How do I add my own OpenAI-compatible API as a private provider?
  - id: deletePrivateProvider
    intent: Delete a private provider
    question: How do I delete a private provider?
  - id: getPrivateProvider
    intent: Get a private provider
    question: What base URL and display name does a private provider have?
  - id: updatePrivateProvider
    intent: Update a private provider
    question: Can I change the base URL of an existing private provider?
  phrasing_ops: 5
  slug: openrouter-private-providers-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Rerank endpoints
  name: OpenRouter Rerank API
  phrasing_intents:
  - id: createRerank
    intent: Rerank a list of documents against a query
    question: How do I rank a batch of documents against a search query?
  - id: listRerankModels
    intent: List rerank models and their properties
    question: Which rerank models are available?
  phrasing_ops: 2
  slug: openrouter-rerank-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: OpenAI-compatible Responses API endpoints
  name: OpenRouter Responses API
  phrasing_intents:
  - id: createResponses
    intent: Create a streaming or non-streaming response
    question: How do I send a prompt and get a streamed response back?
  phrasing_ops: 1
  slug: openrouter-responses-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Management endpoints for SCIM group-to-workspace mappings, authenticated with a management key. These are not the SCIM 2.0 connector endpoints for your identity provider. In your identity provider, en
  name: OpenRouter SCIM API
  phrasing_intents:
  - id: listScimGroupMappings
    intent: List SCIM group-to-workspace mappings
    question: Which SCIM groups are mapped to which workspaces in my organization?
  - id: createScimGroupMapping
    intent: Map a SCIM group to a workspace role
    question: How do I give a SCIM group members access to a specific workspace?
  - id: deleteScimGroupMapping
    intent: Delete a SCIM group-to-workspace mapping
    question: How do I stop a SCIM group from getting workspace access?
  - id: getScimGroupMapping
    intent: Get one SCIM group-to-workspace mapping
    question: What role does a particular SCIM group-to-workspace mapping grant?
  - id: updateScimGroupMapping
    intent: Change a SCIM group-to-workspace role
    question: Can I change the role a SCIM group-to-workspace mapping grants?
  - id: listScimGroups
    intent: List SCIM groups
    question: Which SCIM groups exist in my organization?
  - id: listScimOrganizationRoleMappings
    intent: List SCIM group-to-organization-role mappings
    question: Which SCIM groups are mapped to organization roles?
  - id: createScimOrganizationRoleMapping
    intent: Map a SCIM group to an organization role
    question: How do I make a SCIM group members admins of the whole organization?
  phrasing_ops: 11
  slug: openrouter-scim-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Speech-to-text endpoints
  name: OpenRouter STT API
  phrasing_intents:
  - id: createAudioTranscriptions
    intent: Transcribe audio to text
    question: How do I turn a recording into text with OpenRouter?
  - id: listTranscriptionModels
    intent: List speech-to-text models
    question: Which speech-to-text models are available for transcription?
  - id: getTranscriptionModel
    intent: Get a speech-to-text model
    question: What does one transcription model's endpoint schema look like?
  phrasing_ops: 3
  slug: openrouter-stt-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: System One endpoints for models such as Jev, compatible with the TypeSafe SDKs. See https://openrouter.ai/docs/guides/community/typesafe-sdk.
  name: OpenRouter System One API
  phrasing_intents:
  - id: createSystemone
    intent: Ask typed questions to a System One model
    question: How do I send state and typed questions to a System One model like Jev?
  phrasing_ops: 1
  slug: openrouter-systemone-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: 'The catalog of server tools OpenRouter runs on behalf of a model: accepted `tools[].type` spellings per API format, engines and pricing, and which endpoints run each tool natively. See https://openrou'
  name: OpenRouter Tools API
  phrasing_intents:
  - id: listTools
    intent: List server tools available to models
    question: Which server tools can I run on behalf of a model?
  - id: getTool
    intent: Get details of one server tool
    question: How do I look up a server tool by its canonical name or alias?
  phrasing_ops: 2
  slug: openrouter-tools-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Text-to-speech endpoints
  name: OpenRouter TTS API
  phrasing_intents:
  - id: createAudioSpeech
    intent: Synthesize speech from text
    question: How do I turn a script into spoken audio with OpenRouter TTS?
  - id: createAudioSpeechJobs
    intent: Submit an asynchronous speech job
    question: Can I queue a long audio generation and poll for the result later?
  - id: listAudioSpeechJobs
    intent: Poll an asynchronous speech job
    question: Has my queued speech job finished yet?
  - id: listSpeechModels
    intent: List text-to-speech models
    question: Which text-to-speech models are available on OpenRouter?
  - id: getSpeechModel
    intent: Get a text-to-speech model's details
    question: What does a specific TTS model accept and return for each of its endpoints?
  phrasing_ops: 5
  slug: openrouter-tts-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Store host-bound secrets for a workspace or for one intern. Scope is selected by the API key. Responses return metadata only, never secret values. See https://openrouter.ai/docs/guides/ori/vault.
  name: OpenRouter Vault API
  phrasing_intents:
  - id: listInternConnections
    intent: List the connections an intern can use
    question: Which connections can an intern use, like GitHub or Slack?
  - id: listInternEffectiveVaultSecrets
    intent: List secrets an intern actually gets
    question: Which secrets does an intern receive when it sends requests out?
  - id: listInternVaultSecrets
    intent: List secrets stored for an intern
    question: What secret metadata is stored for one intern?
  - id: deleteInternVaultSecret
    intent: Delete an intern's stored secret
    question: Can I remove a secret stored for an intern?
  - id: storeInternVaultSecret
    intent: Store a secret for an intern
    question: How do I give an intern access to a secret on specific hosts?
  - id: copyVaultSecretsToIntern
    intent: Copy workspace secrets into an intern
    question: How do I share workspace secrets with an intern?
  - id: listVaultSecrets
    intent: List workspace secrets
    question: What secrets are stored in my workspace?
  - id: deleteVaultSecret
    intent: Delete a workspace secret
    question: Can I remove a secret from the whole workspace?
  phrasing_ops: 9
  slug: openrouter-vault-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Video Generation endpoints
  name: OpenRouter Video Generation API
  phrasing_intents:
  - id: createVideos
    intent: Generate a video from a prompt
    question: How do I generate a video from a text prompt?
  - id: getVideos
    intent: Check a video generation job's status
    question: Has my video generation job finished?
  - id: listVideosContent
    intent: Download a generated video
    question: How do I download the video once it's generated?
  - id: listVideosModels
    intent: List video generation models
    question: Which video generation models are available?
  phrasing_ops: 4
  slug: openrouter-video-generation-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Workspaces endpoints
  name: OpenRouter Workspaces API
  phrasing_intents:
  - id: listWorkspaces
    intent: List my workspaces
    question: Which workspaces do I have access to?
  - id: createWorkspace
    intent: Create a workspace
    question: How do I create a new workspace for my team?
  - id: deleteWorkspace
    intent: Delete a workspace
    question: How do I delete a workspace I no longer use?
  - id: getWorkspace
    intent: Get a workspace
    question: What are the settings of one workspace?
  - id: updateWorkspace
    intent: Update a workspace
    question: Can I rename an existing workspace?
  - id: listWorkspaceMembers
    intent: List the members of a workspace
    question: Who are the members of a particular workspace?
  - id: bulkAddWorkspaceMembers
    intent: Add several members to a workspace
    question: How do I add many users to a workspace at once?
  - id: bulkRemoveWorkspaceMembers
    intent: Remove several members from a workspace
    question: How do I remove several people from a workspace?
  phrasing_ops: 12
  slug: openrouter-workspaces-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Manage provider routing configurations for a workspace. Configure provider order, traffic splits, and request override rules. Authenticate with a management key. Enterprise private beta feature.
  name: OpenRouter Provider Routing API
  slug: openrouter-provider-routing-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Chat completion endpoints
  name: OpenRouter Chat Completions API
  phrasing_intents:
  - id: sendChatCompletionRequest
    intent: Generate a chat completion
    question: How do I get a model to reply to a chat conversation?
  phrasing_ops: 1
  slug: openrouter-chat-completions-api
artifact_total: 99
asyncapis:
- description: ''
  name: Openrouter Webhooks
  slug: openrouter-webhooks
collections:
- collection_type: postman
  name: OpenRouter Chat API
  slug: postman-openrouter-chat-api
- collection_type: postman
  name: OpenRouter Chat Completions API
  slug: postman-openrouter-completions-api
- collection_type: postman
  name: OpenRouter Chat Credits API
  slug: postman-openrouter-credits-api
- collection_type: postman
  name: OpenRouter Chat Generation API
  slug: postman-openrouter-generation-api
- collection_type: postman
  name: OpenRouter Chat Keys API
  slug: postman-openrouter-keys-api
- collection_type: postman
  name: OpenRouter Chat Models API
  slug: postman-openrouter-models-api
- collection_type: postman
  name: OpenRouter Chat Providers API
  slug: postman-openrouter-providers-api
- collection_type: open
  name: OpenRouter Chat API
  slug: open-openrouter-chat-api
- collection_type: open
  name: OpenRouter Chat Completions API
  slug: open-openrouter-completions-api
- collection_type: open
  name: OpenRouter Chat Credits API
  slug: open-openrouter-credits-api
- collection_type: open
  name: OpenRouter Chat Generation API
  slug: open-openrouter-generation-api
- collection_type: open
  name: OpenRouter Chat Keys API
  slug: open-openrouter-keys-api
- collection_type: open
  name: OpenRouter Chat Models API
  slug: open-openrouter-models-api
- collection_type: open
  name: OpenRouter Chat Providers API
  slug: open-openrouter-providers-api
- collection_type: open
  name: OpenRouter API
  slug: open-openrouter
common:
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/openrouterteam/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/openrouterteam/typescript-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/openrouterteam/go-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/openrouterteam/python-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/openrouterteam/benchmark-harness
- group: operate
  href: https://artifacts.apis.io/openrouter/rate-limits/openrouter-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openrouter-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/openrouter/rules/openrouter-rules.yml
  title: ''
  type: Spectral
  url: rules/openrouter-rules.yml
- group: design
  href: https://artifacts.apis.io/openrouter/rules/openrouter-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/openrouter-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/openrouter/json-ld/openrouter-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openrouter-context.jsonld
- group: design
  href: https://artifacts.apis.io/openrouter/vocabulary/openrouter-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openrouter-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/openrouter/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/openrouter/asyncapi/openrouter-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/openrouter-webhooks.yml
- group: design
  href: https://artifacts.apis.io/openrouter/data-model/openrouter-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openrouter-data-model.yml
- group: operate
  href: https://artifacts.apis.io/openrouter/changelog/openrouter-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/openrouter-changelog.yml
- group: design
  href: https://artifacts.apis.io/openrouter/conventions/openrouter-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/openrouter-conventions.yml
- group: design
  href: https://artifacts.apis.io/openrouter/conventions/openrouter-conventions.yml
  title: ''
  type: Conventions
  url: conventions/openrouter-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.openrouter.ai/
- group: auth
  href: https://artifacts.apis.io/openrouter/security/openrouter-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/openrouter-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/openrouter/lifecycle/openrouter-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/openrouter-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/openrouter/lifecycle/openrouter-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/openrouter-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/openrouter/errors/openrouter-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openrouter-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openrouter/conformance/openrouter-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openrouter-conformance.yml
- group: other
  href: https://artifacts.apis.io/openrouter/overlays/openrouter-chat-completions-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/openrouter-chat-completions-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/openrouter/llms/openrouter-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openrouter-llms.txt
- group: agent
  href: https://artifacts.apis.io/openrouter/mcp/openrouter-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openrouter-mcp.yml
- group: agent
  href: https://artifacts.apis.io/openrouter/well-known/openrouter-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openrouter-well-known.yml
- group: other
  href: https://artifacts.apis.io/openrouter/hosts/openrouter-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openrouter-hosts.yml
- group: build
  href: https://artifacts.apis.io/openrouter/integrations/openrouter-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/openrouter-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/openrouter/vendors/openrouter-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openrouter-vendors.yml
- group: build
  href: https://artifacts.apis.io/openrouter/packages/openrouter-packages.yml
  title: ''
  type: Packages
  url: packages/openrouter-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://openrouter.ai/benchmarks/media/memes
- group: start
  title: ''
  type: Login
  url: https://openrouter.ai/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://openrouter.ai/docs/guides/ori/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://openrouter.ai/docs/api_reference/overview
- group: auth
  href: https://artifacts.apis.io/openrouter/security/openrouter-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/openrouter-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/openrouter/capabilities/openrouter-capability-edges.yml
  title: OpenRouter Business Capability Map
  type: CapabilityMap
  url: capabilities/openrouter-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/openrouter/plans/openrouter-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openrouter-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/openrouter/finops/openrouter-finops.yml
  title: ''
  type: FinOps
  url: finops/openrouter-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/openrouter/overview
- group: agent
  href: https://artifacts.apis.io/openrouter/agentic-access/openrouter-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openrouter-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/openrouter/security/openrouter-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/openrouter-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/openrouter/security/openrouter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openrouter-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/openrouter/authentication/openrouter-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openrouter-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/openrouter
- group: company
  title: OpenRouter
  type: Website
  url: https://openrouter.ai/
- group: other
  title: Models
  type: Models
  url: https://openrouter.ai/models
- group: operate
  title: OpenRouter Status
  type: StatusPage
  url: https://status.openrouter.ai/
- group: start
  title: Getting Started
  type: GettingStarted
  url: https://openrouter.ai/docs/quickstart
- group: operate
  title: OpenRouter FAQ
  type: FAQ
  url: https://openrouter.ai/docs/faq
- group: commercial
  title: Pricing
  type: Pricing
  url: https://openrouter.ai/models?fmt=table
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://openrouter.ai/privacy
- group: commercial
  title: Terms Of Service
  type: TermsOfService
  url: https://openrouter.ai/terms
- group: start
  title: Documentation Portal
  type: Portal
  url: https://openrouter.ai/docs
- group: docs
  title: API Reference
  type: Documentation
  url: https://openrouter.ai/docs/api/reference/overview
- group: auth
  title: Authentication
  type: Authentication
  url: https://openrouter.ai/docs/api/reference/authentication
- group: operate
  title: Rate Limits
  type: RateLimits
  url: https://openrouter.ai/docs/api/reference/limits
- group: design
  title: Errors and Debugging
  type: ErrorCodes
  url: https://openrouter.ai/docs/api/reference/errors-and-debugging
- group: docs
  title: Streaming
  type: Documentation
  url: https://openrouter.ai/docs/api/reference/streaming
- group: docs
  title: OpenAPI Specification (JSON)
  type: OpenAPI
  url: https://openrouter.ai/openapi.json
- group: docs
  title: OpenAPI Specification (YAML)
  type: OpenAPI
  url: https://openrouter.ai/openapi.yaml
- group: commercial
  title: Platform Pricing
  type: Pricing
  url: https://openrouter.ai/pricing
- group: operate
  title: Support
  type: Support
  url: https://openrouter.ai/support
- group: company
  title: Announcements and Blog
  type: Blog
  url: https://openrouter.ai/announcements
- group: operate
  title: Discord Community
  type: Discord
  url: https://discord.com/invite/openrouter
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/OpenRouterTeam
- group: build
  title: TypeScript SDK
  type: GitHubRepository
  url: https://github.com/OpenRouterTeam/typescript-sdk
- group: build
  title: Python SDK
  type: GitHubRepository
  url: https://github.com/OpenRouterTeam/python-sdk
- group: build
  title: TypeScript SDK Documentation
  type: SDKs
  url: https://openrouter.ai/docs/sdks/typescript/overview
- group: build
  title: Python SDK Documentation
  type: SDKs
  url: https://openrouter.ai/docs/sdks/python/overview
- group: build
  title: Frameworks and Integrations
  type: Integrations
  url: https://openrouter.ai/docs/guides/community/frameworks-and-integrations-overview
- group: docs
  title: OpenAI SDK Integration
  type: Documentation
  url: https://openrouter.ai/docs/guides/community/openai-sdk
- group: docs
  title: Provider Routing
  type: Documentation
  url: https://openrouter.ai/docs/guides/routing/provider-selection
- group: docs
  title: Tool and Function Calling
  type: Documentation
  url: https://openrouter.ai/docs/guides/features/tool-calling
- group: docs
  title: Structured Outputs
  type: Documentation
  url: https://openrouter.ai/docs/guides/features/structured-outputs
- group: docs
  title: Model Routing
  type: Documentation
  url: https://openrouter.ai/docs/guides/features/model-routing
- group: docs
  title: Guardrails
  type: Documentation
  url: https://openrouter.ai/docs/guides/features/guardrails
- group: docs
  title: Zero Data Retention
  type: Documentation
  url: https://openrouter.ai/docs/guides/features/zdr
- group: docs
  title: Web Search Plugin
  type: Documentation
  url: https://openrouter.ai/docs/guides/features/plugins/web-search
- group: docs
  title: Bring Your Own Key (BYOK)
  type: Documentation
  url: https://openrouter.ai/docs/guides/overview/auth/byok
- group: docs
  title: Provider Integration Guide
  type: Documentation
  url: https://openrouter.ai/docs/guides/guides/for-providers
- group: auth
  title: API Keys
  type: APIKeys
  url: https://openrouter.ai/settings/keys
- group: docs
  title: Principles
  type: Documentation
  url: https://openrouter.ai/docs/guides/overview/principles
- group: agent
  title: ''
  type: LlmsText
  url: https://openrouter.ai/llms.txt
- group: commercial
  href: https://artifacts.apis.io/openrouter/terms/openrouter-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/openrouter-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/openrouter/privacy/openrouter-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/openrouter-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/openrouter/eligibility/openrouter-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/openrouter-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/openrouter/ai-preferences/openrouter-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/openrouter-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/openrouter/data-license/openrouter-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/openrouter-data-license.yml
created: '2025-08-19T00:00:00.000Z'
description: OpenRouter is an API platform that provides unified access to multiple AI language models through a single interface. OpenRouter acts as a "router" or gateway that lets developers and applications access dozens of different AI models from various providers through one standardized API, rather than having to integrate with each provider separately.
features:
- 'Free: 25+ models, 50 req/day cap'
- 'Pay-As-You-Go: 300+ models, 0% provider markup'
- 5.5% platform fee on credit purchases
- 'Enterprise: volume discounts, custom platform fee'
- Failed/fallback attempts NOT billed
- OpenAI-compatible Chat Completions API
- 300+ models from OpenAI, Anthropic, Google, Mistral, Meta, etc.
- Automatic fallback routing on errors
- Bring Your Own Key (BYOK) for select providers
- Streaming responses
- Tool use / function calling (model-dependent)
- Vision (model-dependent)
- Per-model upstream rate limit passthrough
- Bearer token auth
- Provider transparency (see live latency/uptime/throughput)
- Credits + Stripe payments + crypto
finops:
- has_sources: true
  method: derived
  name: OpenRouter Finops
  primary_unit: m input tokens
  service_category: ''
  slug: openrouter-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openrouter.png
json_schemas:
- name: OpenRouter Chat Message
  property_count: 5
  slug: openrouter-chat-message
- name: ChatCompletionRequest
  property_count: 12
  slug: openrouter-chatcompletionrequest
- name: ChatCompletionResponse
  property_count: 6
  slug: openrouter-chatcompletionresponse
- name: ChatMessage
  property_count: 4
  slug: openrouter-chatmessage
- name: CompletionRequest
  property_count: 5
  slug: openrouter-completionrequest
- name: ModelList
  property_count: 1
  slug: openrouter-modellist
json_structures:
- name: OpenRouter Structure
  property_count: 0
  slug: openrouter-structure
jsonld:
- class_count: 21
  name: Openrouter Context
  property_count: 1
  slug: openrouter-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.openrouter.ai over HTTP.
  name: OpenRouter MCP Server
  slug: openrouter
modified: '2026-05-19'
name: OpenRouter
nav: Providers
network: true
overview: 'OpenRouter publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 45 APIs, including Completions API, Credits API, Generation API, and 42 more. Tagged areas include Artificial Intelligence, Gateways, LLM, Router, and AI Platform.


  The OpenRouter catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  OpenRouter''s developer surface includes changelog, API reference, authentication, getting-started guide, FAQ, pricing, developer portal, and 81 more developer resources.'
plans:
- name: OpenRouter Plans Pricing
  plan_count: 15
  slug: openrouter-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 3
  name: OpenRouter Rate Limits
  slug: openrouter-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: OpenRouter — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: openrouter-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 119
  extends:
  - spectral:oas
  name: OpenRouter API Rules
  rule_count: 78
  severity_counts:
    error: 45
    hint: 0
    info: 6
    warn: 27
  slug: openrouter-rules
score:
  band: exemplar
  composite: 76.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 72.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 76.6
  coverage:
    artifact_dirs: 51
    catalog_earned: 80.4
    catalog_earned_first_party: 12.0
    catalog_gap: 34.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 31.8
    contract_quality: 76.0
    developer_ergonomics: 65.7
    discoverability: 81.7
    operational_transparency: 69.0
  previous_composite: 76.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 45
    mcp: first-party
    skills: derived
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
    score: 22.2
screenshot: https://apis.io/screenshots/openrouter/openrouter-2026-06-20T191028.png
security:
- kind: authentication
  name: OpenRouter Authentication
  slug: openrouter-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: OpenRouter Domain Security
  slug: openrouter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OpenRouter Vulnerability Disclosure
  slug: openrouter-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: OpenRouter Trust Center
  slug: openrouter-trust-center
  summary_line: SOC 2
skill_count: 3
skills:
- name: openrouter-analytics-query
  slug: openrouter-analytics-query
  url: https://artifacts.apis.io/openrouter/skills/openrouter-analytics-query.md
- name: openrouter-files-manage
  slug: openrouter-files-manage
  url: https://artifacts.apis.io/openrouter/skills/openrouter-files-manage.md
- name: openrouter-generations-feedback
  slug: openrouter-generations-feedback
  url: https://artifacts.apis.io/openrouter/skills/openrouter-generations-feedback.md
slug: openrouter
tags:
- Artificial Intelligence
- Gateways
- LLM
- Router
- AI Platform
- Multi‑Model API
- Developer Tools
- Data Guardrails - Artificial Intelligence - Gateways - LLM - Router
website: https://openrouter.ai/
---
