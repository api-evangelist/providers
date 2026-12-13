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
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 67.6
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: OpenRouter Agentic Access
  operation_count: 12
  slug: openrouter-agentic-access
  summary_line: 12 operations · 5 acting
api_count: 2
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
  - id: listModels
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
  slug: openrouter-alpha-decisions-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Alpha feature endpoints for Extractions requests
  name: OpenRouter Alpha.extractions API
  slug: openrouter-alpha-extractions-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Analytics and usage endpoints
  name: OpenRouter Analytics API
  slug: openrouter-analytics-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Anthropic Messages endpoints
  name: OpenRouter Anthropic Messages API
  slug: openrouter-anthropic-messages-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: API key management endpoints
  name: OpenRouter API Keys API
  slug: openrouter-api-keys-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Submit, list, poll, cancel, and delete asynchronous batches of inference requests. See https://openrouter.ai/docs/batch-quickstart.
  name: OpenRouter Batch API
  slug: openrouter-batch-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Benchmarks endpoints
  name: OpenRouter Benchmarks API
  slug: openrouter-benchmarks-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Deprecated alias of responses. Use responses instead; scheduled for removal (sunset date TBD).
  name: OpenRouter Beta.responses API
  slug: openrouter-beta-responses-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: BYOK endpoints
  name: OpenRouter BYOK API
  slug: openrouter-byok-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Task classification market-share endpoints
  name: OpenRouter Classifications API
  slug: openrouter-classifications-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Containers endpoints
  name: OpenRouter Containers API
  slug: openrouter-containers-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: 'Public OpenRouter usage datasets. Data returned by these endpoints is licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/): reuse and republish it, including commercially, with attr'
  name: OpenRouter Datasets API
  slug: openrouter-datasets-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Text embedding endpoints
  name: OpenRouter Embeddings API
  slug: openrouter-embeddings-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Deprecated alias of externalUsers. Use externalUsers instead; scheduled for removal (sunset date TBD).
  name: OpenRouter End Users API
  slug: openrouter-end-users-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Endpoint information
  name: OpenRouter Endpoints API
  slug: openrouter-endpoints-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: External Users endpoints
  name: OpenRouter External Users API
  slug: openrouter-external-users-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Files endpoints
  name: OpenRouter Files API
  slug: openrouter-files-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Generation history endpoints
  name: OpenRouter Generations API
  slug: openrouter-generations-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Guardrail Policies endpoints
  name: OpenRouter Guardrail Policies API
  slug: openrouter-guardrail-policies-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Guardrails endpoints
  name: OpenRouter Guardrails API
  slug: openrouter-guardrails-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Images endpoints
  name: OpenRouter Images API
  slug: openrouter-images-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: OAuth authentication endpoints
  name: OpenRouter OAuth API
  slug: openrouter-oauth-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Observability endpoints
  name: OpenRouter Observability API
  slug: openrouter-observability-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Organization endpoints
  name: OpenRouter Organization API
  slug: openrouter-organization-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Presets endpoints
  name: OpenRouter Presets API
  slug: openrouter-presets-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Private Endpoints endpoints
  name: OpenRouter Private Endpoints API
  slug: openrouter-private-endpoints-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Private Providers endpoints
  name: OpenRouter Private Providers API
  slug: openrouter-private-providers-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Rerank endpoints
  name: OpenRouter Rerank API
  slug: openrouter-rerank-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: OpenAI-compatible Responses API endpoints
  name: OpenRouter Responses API
  slug: openrouter-responses-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Management endpoints for SCIM group-to-workspace mappings, authenticated with a management key. These are not the SCIM 2.0 connector endpoints for your identity provider. In your identity provider, en
  name: OpenRouter SCIM API
  slug: openrouter-scim-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Speech-to-text endpoints
  name: OpenRouter STT API
  slug: openrouter-stt-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: System One endpoints for models such as Jev, compatible with the TypeSafe SDKs. See https://openrouter.ai/docs/guides/community/typesafe-sdk.
  name: OpenRouter System One API
  slug: openrouter-systemone-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: 'The catalog of server tools OpenRouter runs on behalf of a model: accepted `tools[].type` spellings per API format, engines and pricing, and which endpoints run each tool natively. See https://openrou'
  name: OpenRouter Tools API
  slug: openrouter-tools-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Text-to-speech endpoints
  name: OpenRouter TTS API
  slug: openrouter-tts-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Store host-bound secrets for a workspace or for one intern. Scope is selected by the API key. Responses return metadata only, never secret values. See https://openrouter.ai/docs/guides/ori/vault.
  name: OpenRouter Vault API
  slug: openrouter-vault-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Video Generation endpoints
  name: OpenRouter Video Generation API
  slug: openrouter-video-generation-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Workspaces endpoints
  name: OpenRouter Workspaces API
  slug: openrouter-workspaces-api
- baseURL: https://openrouter.ai/api/v1
  baseurl_source: declared
  description: Chat completion endpoints (OpenAI-compatible).
  name: OpenRouter Chat Completions API
  phrasing_intents:
  - id: createChatCompletion
    intent: Generate a chat completion
    question: How do I get a model to reply to a chat conversation?
  phrasing_ops: 1
  slug: openrouter-chat-completions-api
artifact_total: 98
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
  title: ''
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
  title: ''
  type: Website
  url: https://openrouter.ai/
- group: other
  title: ''
  type: Models
  url: https://openrouter.ai/models
- group: operate
  title: ''
  type: StatusPage
  url: https://status.openrouter.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://openrouter.ai/docs/quickstart
- group: operate
  title: ''
  type: FAQ
  url: https://openrouter.ai/docs/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://openrouter.ai/models?fmt=table
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openrouter.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openrouter.ai/terms
- group: start
  title: ''
  type: Portal
  url: https://openrouter.ai/docs
- group: docs
  title: ''
  type: Documentation
  url: https://openrouter.ai/docs/api/reference/overview
- group: auth
  title: ''
  type: Authentication
  url: https://openrouter.ai/docs/api/reference/authentication
- group: operate
  title: ''
  type: RateLimits
  url: https://openrouter.ai/docs/api/reference/limits
- group: design
  title: ''
  type: ErrorCodes
  url: https://openrouter.ai/docs/api/reference/errors-and-debugging
- group: docs
  title: ''
  type: Documentation
  url: https://openrouter.ai/docs/api/reference/streaming
- group: docs
  title: ''
  type: OpenAPI
  url: https://openrouter.ai/openapi.json
- group: docs
  title: ''
  type: OpenAPI
  url: https://openrouter.ai/openapi.yaml
- group: commercial
  title: ''
  type: Pricing
  url: https://openrouter.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://openrouter.ai/support
- group: company
  title: ''
  type: Blog
  url: https://openrouter.ai/announcements
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/openrouter
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OpenRouterTeam
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/OpenRouterTeam/typescript-sdk
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/OpenRouterTeam/python-sdk
- group: build
  title: ''
  type: SDKs
  url: https://openrouter.ai/docs/sdks/typescript/overview
- group: build
  title: ''
  type: SDKs
  url: https://openrouter.ai/docs/sdks/python/overview
- group: docs
  title: ''
  type: Documentation
  url: https://openrouter.ai/docs/guides/community/openai-sdk
- group: docs
  title: ''
  type: Documentation
  url: https://openrouter.ai/docs/guides/routing/provider-selection
- group: docs
  title: ''
  type: Documentation
  url: https://openrouter.ai/docs/guides/features/tool-calling
- group: docs
  title: ''
  type: Documentation
  url: https://openrouter.ai/docs/guides/features/structured-outputs
- group: docs
  title: ''
  type: Documentation
  url: https://openrouter.ai/docs/guides/features/model-routing
- group: docs
  title: ''
  type: Documentation
  url: https://openrouter.ai/docs/guides/features/guardrails
- group: docs
  title: ''
  type: Documentation
  url: https://openrouter.ai/docs/guides/features/zdr
- group: docs
  title: ''
  type: Documentation
  url: https://openrouter.ai/docs/guides/features/plugins/web-search
- group: docs
  title: ''
  type: Documentation
  url: https://openrouter.ai/docs/guides/overview/auth/byok
- group: docs
  title: ''
  type: Documentation
  url: https://openrouter.ai/docs/guides/guides/for-providers
- group: auth
  title: ''
  type: APIKeys
  url: https://openrouter.ai/settings/keys
- group: docs
  title: ''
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
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/openrouterteam/skills
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/openrouterteam/typescript-agent
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/openrouterteam/go-agent
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/openrouterteam/python-agent
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/openrouterteam/benchmark-harness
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
overview: 'OpenRouter publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 44 APIs, including Completions API, Credits API, Generation API, and 41 more. Tagged areas include Artificial Intelligence, Gateways, LLM, Router, and AI Platform.


  The OpenRouter catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  OpenRouter''s developer surface includes changelog, API reference, authentication, getting-started guide, FAQ, pricing, developer portal, and 80 more developer resources.'
plans:
- name: OpenRouter Plans Pricing
  plan_count: 15
  slug: openrouter-plans-pricing
random_paper: 15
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
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: OpenRouter API Rules
  rule_count: 76
  severity_counts:
    error: 50
    hint: 0
    info: 7
    warn: 19
  slug: openrouter-rules
score:
  band: exemplar
  composite: 75.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.64
      facet: regulatory
      mean: 15.1
      score: 32.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 71.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.84
  coverage:
    artifact_dirs: 49
    catalog_earned: 77.4
    catalog_earned_first_party: 12.0
    catalog_gap: 37.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 19.1
  facets:
    access_clarity: 95.7
    contract_governance: 31.8
    contract_quality: 75.8
    developer_ergonomics: 65.7
    discoverability: 76.7
    operational_transparency: 69.0
  previous_composite: 56.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 44
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.7
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: rising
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
- name: openrouter-files-manage
  slug: openrouter-files-manage
- name: openrouter-generations-feedback
  slug: openrouter-generations-feedback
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
