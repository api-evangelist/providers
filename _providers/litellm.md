---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: LiteLLM (Berrie AI Incorporated) Agentic Access
  operation_count: 20
  slug: litellm-agentic-access
  summary_line: 20 operations · 18 acting
api_count: 2
apis:
- description: Provides an OpenAI-compatible /completions endpoint for text completion requests routed through the LiteLLM proxy to supported LLM providers.
  name: LiteLLM Completions API
  slug: completions-api
- description: Provides an OpenAI-compatible /responses endpoint supporting the Responses API specification, including conversation history compression via /responses/compact.
  name: LiteLLM Responses API
  slug: responses-api
- description: Provides an OpenAI-compatible /embeddings endpoint for generating text embeddings across multiple providers including OpenAI, Cohere, HuggingFace, and Bedrock with unified formatting.
  name: LiteLLM Embeddings API
  slug: embeddings-api
- description: Provides OpenAI-compatible /images/generations, /images/edits, and /images/variations endpoints for image generation and manipulation routed through the LiteLLM proxy.
  name: LiteLLM Image Generation API
  slug: image-generation-api
- description: Provides OpenAI-compatible /audio/transcriptions and /audio/speech endpoints for audio transcription and text-to-speech conversion across supported providers.
  name: LiteLLM Audio API
  slug: audio-api
- description: Provides an OpenAI-compatible /moderations endpoint for content moderation across supported providers through the LiteLLM proxy.
  name: LiteLLM Moderations API
  slug: moderations-api
- description: Provides an OpenAI-compatible /batches endpoint for batch processing operations, enabling bulk request handling across LLM providers.
  name: LiteLLM Batches API
  slug: batches-api
- description: Provides an OpenAI-compatible /files endpoint for file management operations used in conjunction with fine-tuning and batch processing.
  name: LiteLLM Files API
  slug: files-api
- description: Provides an OpenAI-compatible /fine_tuning endpoint for model fine-tuning operations across supported providers through the LiteLLM proxy.
  name: LiteLLM Fine-Tuning API
  slug: fine-tuning-api
- description: Provides a /rerank endpoint for document reranking operations, supporting providers like Cohere through the LiteLLM proxy with a unified interface.
  name: LiteLLM Rerank API
  slug: rerank-api
- description: Provides /vector_stores endpoints for creating and managing vector stores, file operations within vector stores, and search functionality for retrieval-augmented generation (RAG) use cases.
  name: LiteLLM Vector Stores API
  slug: vector-stores-api
- description: Provides Anthropic-compatible /v1/messages and /v1/messages/count_tokens endpoints for native Anthropic API format support through the LiteLLM proxy.
  name: LiteLLM Anthropic Messages API
  slug: messages-api
- description: Provides /realtime WebSocket endpoints for real-time model interactions with load balancing and guardrails support across providers.
  name: LiteLLM Realtime API
  slug: realtime-api
- description: Provides /mcp endpoints for Model Context Protocol (MCP) integration, enabling LLMs to interact with external tools and APIs through OpenAPI specifications.
  name: LiteLLM MCP API
  slug: mcp-api
- description: Provides an /ocr endpoint for optical character recognition, enabling text extraction from images through supported providers via the LiteLLM proxy.
  name: LiteLLM OCR API
  slug: ocr-api
- description: Provides /guardrails/apply_guardrail endpoint for applying configured content filtering and safety guardrails to LLM requests and responses.
  name: LiteLLM Guardrails API
  slug: guardrails-api
- description: Provides /evals endpoints for the Evaluations API, enabling measurement and benchmarking of model performance through the LiteLLM proxy.
  name: LiteLLM Evals API
  slug: evals-api
- description: Provides /a2a endpoints for the Agent-to-Agent (A2A) gateway, enabling agent registration, publishing, and inter-agent communication.
  name: LiteLLM A2A Agent Gateway API
  slug: a2a-api
- description: Provides /videos endpoints for video generation and handling through supported providers like RunwayML via the LiteLLM proxy.
  name: LiteLLM Videos API
  slug: videos-api
- description: The Assistants API from LiteLLM — 1 operation(s) for assistants.
  name: LiteLLM Assistants API
  slug: litellm-assistants-api
- description: The Audio API from LiteLLM — 2 operation(s) for audio.
  name: LiteLLM Audio API
  slug: litellm-audio-api
- baseURL: http://localhost:4000
  baseurl_source: spec
  description: The Batches API from LiteLLM — 1 operation(s) for batches.
  name: LiteLLM Batches API
  slug: litellm-batches-api
- description: The Completions API from LiteLLM — 1 operation(s) for completions.
  name: LiteLLM Completions API
  slug: litellm-completions-api
- description: The Embeddings API from LiteLLM — 1 operation(s) for embeddings.
  name: LiteLLM Embeddings API
  slug: litellm-embeddings-api
- description: The Fine Tuning API from LiteLLM — 1 operation(s) for fine tuning.
  name: LiteLLM Fine Tuning API
  slug: litellm-fine-tuning-api
- description: The Images API from LiteLLM — 3 operation(s) for images.
  name: LiteLLM Images API
  slug: litellm-images-api
- baseURL: http://localhost:4000
  baseurl_source: spec
  description: The Messages API from LiteLLM — 2 operation(s) for messages.
  name: LiteLLM Messages API
  slug: litellm-messages-api
- description: The Moderations API from LiteLLM — 1 operation(s) for moderations.
  name: LiteLLM Moderations API
  slug: litellm-moderations-api
- description: The Ocr API from LiteLLM — 1 operation(s) for ocr.
  name: LiteLLM Ocr API
  slug: litellm-ocr-api
- baseURL: http://localhost:4000
  baseurl_source: spec
  description: The Rag API from LiteLLM — 2 operation(s) for rag.
  name: LiteLLM Rag API
  slug: litellm-rag-api
- baseURL: http://localhost:4000
  baseurl_source: spec
  description: The Rerank API from LiteLLM — 1 operation(s) for rerank.
  name: LiteLLM Rerank API
  slug: litellm-rerank-api
- baseURL: http://localhost:4000
  baseurl_source: spec
  description: The Vector Stores API from LiteLLM — 2 operation(s) for vector stores.
  name: LiteLLM Vector Stores API
  slug: litellm-vector-stores-api
- baseURL: http://localhost:4000
  baseurl_source: spec
  description: The Chat Completions API from LiteLLM — 1 operation(s) for chat completions.
  name: LiteLLM Chat Completions API
  slug: litellm-chat-completions-api
- description: The a2a API from LiteLLM (Berrie AI Incorporated), for a2a.
  name: LiteLLM (Berrie AI Incorporated) A2a API
  slug: litellm-a2a-api
- description: The a2a_registration API from LiteLLM (Berrie AI Incorporated), for a2a_registration.
  name: LiteLLM (Berrie AI Incorporated) A2a Registration API
  slug: litellm-a2a-registration-api
- description: The access_groups API from LiteLLM (Berrie AI Incorporated), for access_groups.
  name: LiteLLM (Berrie AI Incorporated) Access Groups API
  slug: litellm-access-groups-api
- description: The adaptive_router API from LiteLLM (Berrie AI Incorporated), for adaptive_router.
  name: LiteLLM (Berrie AI Incorporated) Adaptive Router API
  slug: litellm-adaptive-router-api
- description: The Agent Management API from LiteLLM (Berrie AI Incorporated), for agent management.
  name: LiteLLM (Berrie AI Incorporated) Agent Management API
  slug: litellm-agent-management-api
- description: The agent tracing API from LiteLLM (Berrie AI Incorporated), for agent tracing.
  name: LiteLLM (Berrie AI Incorporated) agent tracing API
  slug: litellm-agent-tracing-api
- description: The agents API from LiteLLM (Berrie AI Incorporated), for agents.
  name: LiteLLM (Berrie AI Incorporated) Agents API
  slug: litellm-agents-api
- description: The alerting API from LiteLLM (Berrie AI Incorporated), for alerting.
  name: LiteLLM (Berrie AI Incorporated) Alerting API
  slug: litellm-alerting-api
- description: The alerts API from LiteLLM (Berrie AI Incorporated), for alerts.
  name: LiteLLM (Berrie AI Incorporated) Alerts API
  slug: litellm-alerts-api
- description: The anthropic_passthrough API from LiteLLM (Berrie AI Incorporated), for anthropic_passthrough.
  name: LiteLLM (Berrie AI Incorporated) Anthropic Passthrough API
  slug: litellm-anthropic-passthrough-api
- description: The anthropic_skills API from LiteLLM (Berrie AI Incorporated), for anthropic_skills.
  name: LiteLLM (Berrie AI Incorporated) Anthropic Skills API
  slug: litellm-anthropic-skills-api
- description: The app groups API from LiteLLM (Berrie AI Incorporated), for app groups.
  name: LiteLLM (Berrie AI Incorporated) app groups API
  slug: litellm-app-groups-api
- description: The apps API from LiteLLM (Berrie AI Incorporated), for apps.
  name: LiteLLM (Berrie AI Incorporated) Apps API
  slug: litellm-apps-api
- description: The Audit Logging API from LiteLLM (Berrie AI Incorporated), for audit logging.
  name: LiteLLM (Berrie AI Incorporated) Audit Logging API
  slug: litellm-audit-logging-api
- description: The auto router API from LiteLLM (Berrie AI Incorporated), for auto router.
  name: LiteLLM (Berrie AI Incorporated) auto router API
  slug: litellm-auto-router-api
- description: The batch API from LiteLLM (Berrie AI Incorporated), for batch.
  name: LiteLLM (Berrie AI Incorporated) Batch API
  slug: litellm-batch-api
- description: The [beta] Agents API from LiteLLM (Berrie AI Incorporated), for [beta] agents.
  name: LiteLLM (Berrie AI Incorporated) [beta] Agents API
  slug: litellm-beta-agents-api
- description: The [beta] MCP API from LiteLLM (Berrie AI Incorporated), for [beta] mcp.
  name: LiteLLM (Berrie AI Incorporated) [beta] MCP API
  slug: litellm-beta-mcp-api
- description: The budget management API from LiteLLM (Berrie AI Incorporated), for budget management.
  name: LiteLLM (Berrie AI Incorporated) budget management API
  slug: litellm-budget-management-api
- description: The Budget & Spend Tracking API from LiteLLM (Berrie AI Incorporated), for budget & spend tracking.
  name: LiteLLM (Berrie AI Incorporated) Budget & Spend Tracking API
  slug: litellm-budget-spend-tracking-api
- description: The Cache Settings API from LiteLLM (Berrie AI Incorporated), for cache settings.
  name: LiteLLM (Berrie AI Incorporated) Cache Settings API
  slug: litellm-cache-settings-api
- description: The caching API from LiteLLM (Berrie AI Incorporated), for caching.
  name: LiteLLM (Berrie AI Incorporated) Caching API
  slug: litellm-caching-api
- description: The Claude Code Marketplace API from LiteLLM (Berrie AI Incorporated), for claude code marketplace.
  name: LiteLLM (Berrie AI Incorporated) Claude Code Marketplace API
  slug: litellm-claude-code-marketplace-api
- description: The cloudzero API from LiteLLM (Berrie AI Incorporated), for cloudzero.
  name: LiteLLM (Berrie AI Incorporated) Cloudzero API
  slug: litellm-cloudzero-api
- description: The codex_passthrough API from LiteLLM (Berrie AI Incorporated), for codex_passthrough.
  name: LiteLLM (Berrie AI Incorporated) Codex Passthrough API
  slug: litellm-codex-passthrough-api
- description: The compliance API from LiteLLM (Berrie AI Incorporated), for compliance.
  name: LiteLLM (Berrie AI Incorporated) Compliance API
  slug: litellm-compliance-api
- description: The Config API from LiteLLM (Berrie AI Incorporated), for config.
  name: LiteLLM (Berrie AI Incorporated) Config API
  slug: litellm-config-api
- description: The config_overrides API from LiteLLM (Berrie AI Incorporated), for config_overrides.
  name: LiteLLM (Berrie AI Incorporated) Config Overrides API
  slug: litellm-config-overrides-api
- description: The containers API from LiteLLM (Berrie AI Incorporated), for containers.
  name: LiteLLM (Berrie AI Incorporated) Containers API
  slug: litellm-containers-api
- description: The Coordination Redis Settings API from LiteLLM (Berrie AI Incorporated), for coordination redis settings.
  name: LiteLLM (Berrie AI Incorporated) Coordination Redis Settings API
  slug: litellm-coordination-redis-settings-api
- description: The Cost Optimization API from LiteLLM (Berrie AI Incorporated), for cost optimization.
  name: LiteLLM (Berrie AI Incorporated) Cost Optimization API
  slug: litellm-cost-optimization-api
- description: The Cost Tracking API from LiteLLM (Berrie AI Incorporated), for cost tracking.
  name: LiteLLM (Berrie AI Incorporated) Cost Tracking API
  slug: litellm-cost-tracking-api
- description: The credential management API from LiteLLM (Berrie AI Incorporated), for credential management.
  name: LiteLLM (Berrie AI Incorporated) credential management API
  slug: litellm-credential-management-api
- description: The cursor_cli_passthrough API from LiteLLM (Berrie AI Incorporated), for cursor_cli_passthrough.
  name: LiteLLM (Berrie AI Incorporated) Cursor Cli Passthrough API
  slug: litellm-cursor-cli-passthrough-api
- description: The customer hierarchy API from LiteLLM (Berrie AI Incorporated), for customer hierarchy.
  name: LiteLLM (Berrie AI Incorporated) customer hierarchy API
  slug: litellm-customer-hierarchy-api
- description: The Customer Management API from LiteLLM (Berrie AI Incorporated), for customer management.
  name: LiteLLM (Berrie AI Incorporated) Customer Management API
  slug: litellm-customer-management-api
- description: The customer usage API from LiteLLM (Berrie AI Incorporated), for customer usage.
  name: LiteLLM (Berrie AI Incorporated) customer usage API
  slug: litellm-customer-usage-api
- description: The Debug API from LiteLLM (Berrie AI Incorporated), for debug.
  name: LiteLLM (Berrie AI Incorporated) Debug API
  slug: litellm-debug-api
- description: The decisions API from LiteLLM (Berrie AI Incorporated), for decisions.
  name: LiteLLM (Berrie AI Incorporated) Decisions API
  slug: litellm-decisions-api
- description: The email management API from LiteLLM (Berrie AI Incorporated), for email management.
  name: LiteLLM (Berrie AI Incorporated) email management API
  slug: litellm-email-management-api
- description: The evals API from LiteLLM (Berrie AI Incorporated), for evals.
  name: LiteLLM (Berrie AI Incorporated) Evals API
  slug: litellm-evals-api
- description: The experimental API from LiteLLM (Berrie AI Incorporated), for experimental.
  name: LiteLLM (Berrie AI Incorporated) Experimental API
  slug: litellm-experimental-api
- description: The Fallback Management API from LiteLLM (Berrie AI Incorporated), for fallback management.
  name: LiteLLM (Berrie AI Incorporated) Fallback Management API
  slug: litellm-fallback-management-api
- description: The files API from LiteLLM (Berrie AI Incorporated), for files.
  name: LiteLLM (Berrie AI Incorporated) Files API
  slug: litellm-files-api
- description: The gemini_agents API from LiteLLM (Berrie AI Incorporated), for gemini_agents.
  name: LiteLLM (Berrie AI Incorporated) Gemini Agents API
  slug: litellm-gemini-agents-api
- description: The google genai endpoints API from LiteLLM (Berrie AI Incorporated), for google genai endpoints.
  name: LiteLLM (Berrie AI Incorporated) google genai endpoints API
  slug: litellm-google-genai-endpoints-api
- description: The guardrails API from LiteLLM (Berrie AI Incorporated), for guardrails.
  name: LiteLLM (Berrie AI Incorporated) Guardrails API
  slug: litellm-guardrails-api
- description: The health API from LiteLLM (Berrie AI Incorporated), for health.
  name: LiteLLM (Berrie AI Incorporated) Health API
  slug: litellm-health-api
- description: The interactions API from LiteLLM (Berrie AI Incorporated), for interactions.
  name: LiteLLM (Berrie AI Incorporated) Interactions API
  slug: litellm-interactions-api
- description: The Internal User management API from LiteLLM (Berrie AI Incorporated), for internal user management.
  name: LiteLLM (Berrie AI Incorporated) Internal User management API
  slug: litellm-internal-user-management-api
- description: The jwt_mappings API from LiteLLM (Berrie AI Incorporated), for jwt_mappings.
  name: LiteLLM (Berrie AI Incorporated) JWT Mappings API
  slug: litellm-jwt-mappings-api
- description: The key management API from LiteLLM (Berrie AI Incorporated), for key management.
  name: LiteLLM (Berrie AI Incorporated) key management API
  slug: litellm-key-management-api
- description: The langfuse_passthrough API from LiteLLM (Berrie AI Incorporated), for langfuse_passthrough.
  name: LiteLLM (Berrie AI Incorporated) Langfuse Passthrough API
  slug: litellm-langfuse-passthrough-api
- description: The Lens API from LiteLLM (Berrie AI Incorporated), for lens.
  name: LiteLLM (Berrie AI Incorporated) Lens API
  slug: litellm-lens-api
- description: The LiteLLM API API from LiteLLM (Berrie AI Incorporated), for litellm api.
  name: LiteLLM (Berrie AI Incorporated) LiteLLM API
  slug: litellm-litellm-api-api
- description: The Litellm API from LiteLLM (Berrie AI Incorporated), for litellm.
  name: LiteLLM (Berrie AI Incorporated) Litellm API
  slug: litellm-litellm-api
- description: The llm_passthrough API from LiteLLM (Berrie AI Incorporated), for llm_passthrough.
  name: LiteLLM (Berrie AI Incorporated) Llm Passthrough API
  slug: litellm-llm-passthrough-api
- description: The llm utils API from LiteLLM (Berrie AI Incorporated), for llm utils.
  name: LiteLLM (Berrie AI Incorporated) llm utils API
  slug: litellm-llm-utils-api
- description: The Logging Callbacks API from LiteLLM (Berrie AI Incorporated), for logging callbacks.
  name: LiteLLM (Berrie AI Incorporated) Logging Callbacks API
  slug: litellm-logging-callbacks-api
- description: The Mcp API from LiteLLM (Berrie AI Incorporated), for mcp.
  name: LiteLLM (Berrie AI Incorporated) MCP API
  slug: litellm-mcp-api
- description: The mcp_discoverable API from LiteLLM (Berrie AI Incorporated), for mcp_discoverable.
  name: LiteLLM (Berrie AI Incorporated) MCP Discoverable API
  slug: litellm-mcp-discoverable-api
- description: The mcp_management API from LiteLLM (Berrie AI Incorporated), for mcp_management.
  name: LiteLLM (Berrie AI Incorporated) MCP Management API
  slug: litellm-mcp-management-api
- description: The mcp_rest API from LiteLLM (Berrie AI Incorporated), for mcp_rest.
  name: LiteLLM (Berrie AI Incorporated) MCP Rest API
  slug: litellm-mcp-rest-api
- description: The memory management API from LiteLLM (Berrie AI Incorporated), for memory management.
  name: LiteLLM (Berrie AI Incorporated) memory management API
  slug: litellm-memory-management-api
- description: The model_insights API from LiteLLM (Berrie AI Incorporated), for model_insights.
  name: LiteLLM (Berrie AI Incorporated) Model Insights API
  slug: litellm-model-insights-api
- description: The model management API from LiteLLM (Berrie AI Incorporated), for model management.
  name: LiteLLM (Berrie AI Incorporated) model management API
  slug: litellm-model-management-api
- description: The moyai API from LiteLLM (Berrie AI Incorporated), for moyai.
  name: LiteLLM (Berrie AI Incorporated) Moyai API
  slug: litellm-moyai-api
- description: The OpenAI Pass-through API from LiteLLM (Berrie AI Incorporated), for openai pass-through.
  name: LiteLLM (Berrie AI Incorporated) OpenAI Pass-through API
  slug: litellm-openai-pass-through-api
- description: The organization management API from LiteLLM (Berrie AI Incorporated), for organization management.
  name: LiteLLM (Berrie AI Incorporated) organization management API
  slug: litellm-organization-management-api
- description: The plugins API from LiteLLM (Berrie AI Incorporated), for plugins.
  name: LiteLLM (Berrie AI Incorporated) Plugins API
  slug: litellm-plugins-api
- description: The policies API from LiteLLM (Berrie AI Incorporated), for policies.
  name: LiteLLM (Berrie AI Incorporated) Policies API
  slug: litellm-policies-api
- description: The policy_engine API from LiteLLM (Berrie AI Incorporated), for policy_engine.
  name: LiteLLM (Berrie AI Incorporated) Policy Engine API
  slug: litellm-policy-engine-api
- description: The project management API from LiteLLM (Berrie AI Incorporated), for project management.
  name: LiteLLM (Berrie AI Incorporated) project management API
  slug: litellm-project-management-api
- description: The prompts API from LiteLLM (Berrie AI Incorporated), for prompts.
  name: LiteLLM (Berrie AI Incorporated) Prompts API
  slug: litellm-prompts-api
- description: The Provider API from LiteLLM (Berrie AI Incorporated), for provider.
  name: LiteLLM (Berrie AI Incorporated) Provider API
  slug: litellm-provider-api
- description: The providers API from LiteLLM (Berrie AI Incorporated), for providers.
  name: LiteLLM (Berrie AI Incorporated) Providers API
  slug: litellm-providers-api
- description: The Public API from LiteLLM (Berrie AI Incorporated), for public.
  name: LiteLLM (Berrie AI Incorporated) Public API
  slug: litellm-public-api
- description: The realtime API from LiteLLM (Berrie AI Incorporated), for realtime.
  name: LiteLLM (Berrie AI Incorporated) Realtime API
  slug: litellm-realtime-api
- description: The responses API from LiteLLM (Berrie AI Incorporated), for responses.
  name: LiteLLM (Berrie AI Incorporated) Responses API
  slug: litellm-responses-api
- description: The Robots.txt API from LiteLLM (Berrie AI Incorporated), for robots.txt.
  name: LiteLLM (Berrie AI Incorporated) Robots.txt API
  slug: litellm-robots-txt-api
- description: The Router Settings API from LiteLLM (Berrie AI Incorporated), for router settings.
  name: LiteLLM (Berrie AI Incorporated) Router Settings API
  slug: litellm-router-settings-api
- description: The Routes API from LiteLLM (Berrie AI Incorporated), for routes.
  name: LiteLLM (Berrie AI Incorporated) Routes API
  slug: litellm-routes-api
- description: The rust control plane API from LiteLLM (Berrie AI Incorporated), for rust control plane.
  name: LiteLLM (Berrie AI Incorporated) rust control plane API
  slug: litellm-rust-control-plane-api
- description: The scim API from LiteLLM (Berrie AI Incorporated), for scim.
  name: LiteLLM (Berrie AI Incorporated) SCIM API
  slug: litellm-scim-api
- description: The search API from LiteLLM (Berrie AI Incorporated), for search.
  name: LiteLLM (Berrie AI Incorporated) Search API
  slug: litellm-search-api
- description: The search_tools API from LiteLLM (Berrie AI Incorporated), for search_tools.
  name: LiteLLM (Berrie AI Incorporated) Search Tools API
  slug: litellm-search-tools-api
- description: The Settings API from LiteLLM (Berrie AI Incorporated), for settings.
  name: LiteLLM (Berrie AI Incorporated) Settings API
  slug: litellm-settings-api
- description: The skill_hub API from LiteLLM (Berrie AI Incorporated), for skill_hub.
  name: LiteLLM (Berrie AI Incorporated) Skill Hub API
  slug: litellm-skill-hub-api
- description: The skills API from LiteLLM (Berrie AI Incorporated), for skills.
  name: LiteLLM (Berrie AI Incorporated) Skills API
  slug: litellm-skills-api
- description: The SSO Settings API from LiteLLM (Berrie AI Incorporated), for sso settings.
  name: LiteLLM (Berrie AI Incorporated) SSO Settings API
  slug: litellm-sso-settings-api
- description: The subscription accounts API from LiteLLM (Berrie AI Incorporated), for subscription accounts.
  name: LiteLLM (Berrie AI Incorporated) subscription accounts API
  slug: litellm-subscription-accounts-api
- description: The tag management API from LiteLLM (Berrie AI Incorporated), for tag management.
  name: LiteLLM (Berrie AI Incorporated) tag management API
  slug: litellm-tag-management-api
- description: The Team API from LiteLLM (Berrie AI Incorporated), for team.
  name: LiteLLM (Berrie AI Incorporated) Team API
  slug: litellm-team-api
- description: The team management API from LiteLLM (Berrie AI Incorporated), for team management.
  name: LiteLLM (Berrie AI Incorporated) team management API
  slug: litellm-team-management-api
- description: The Telemetry API from LiteLLM (Berrie AI Incorporated), for telemetry.
  name: LiteLLM (Berrie AI Incorporated) Telemetry API
  slug: litellm-telemetry-api
- description: The tools API from LiteLLM (Berrie AI Incorporated), for tools.
  name: LiteLLM (Berrie AI Incorporated) Tools API
  slug: litellm-tools-api
- description: The Toolset API from LiteLLM (Berrie AI Incorporated), for toolset.
  name: LiteLLM (Berrie AI Incorporated) Toolset API
  slug: litellm-toolset-api
- description: The UI Session API from LiteLLM (Berrie AI Incorporated), for ui session.
  name: LiteLLM (Berrie AI Incorporated) UI Session API
  slug: litellm-ui-session-api
- description: The UI Settings API from LiteLLM (Berrie AI Incorporated), for ui settings.
  name: LiteLLM (Berrie AI Incorporated) UI Settings API
  slug: litellm-ui-settings-api
- description: The UI Theme Settings API from LiteLLM (Berrie AI Incorporated), for ui theme settings.
  name: LiteLLM (Berrie AI Incorporated) UI Theme Settings API
  slug: litellm-ui-theme-settings-api
- description: The user agent analytics API from LiteLLM (Berrie AI Incorporated), for user agent analytics.
  name: LiteLLM (Berrie AI Incorporated) user agent analytics API
  slug: litellm-user-agent-analytics-api
- description: The vantage API from LiteLLM (Berrie AI Incorporated), for vantage.
  name: LiteLLM (Berrie AI Incorporated) Vantage API
  slug: litellm-vantage-api
- description: The vector_store_management API from LiteLLM (Berrie AI Incorporated), for vector_store_management.
  name: LiteLLM (Berrie AI Incorporated) Vector Store Management API
  slug: litellm-vector-store-management-api
- description: The videos API from LiteLLM (Berrie AI Incorporated), for videos.
  name: LiteLLM (Berrie AI Incorporated) Videos API
  slug: litellm-videos-api
- description: The WebSocket API from LiteLLM (Berrie AI Incorporated), for websocket.
  name: LiteLLM (Berrie AI Incorporated) WebSocket API
  slug: litellm-websocket-api
- description: The .well Known API from LiteLLM (Berrie AI Incorporated), for .well known.
  name: LiteLLM (Berrie AI Incorporated) .well Known API
  slug: litellm-well-known-api
- description: The workflow management API from LiteLLM (Berrie AI Incorporated), for workflow management.
  name: LiteLLM (Berrie AI Incorporated) workflow management API
  slug: litellm-workflow-management-api
- description: The Passthrough API from LiteLLM (Berrie AI Incorporated), for passthrough.
  name: LiteLLM (Berrie AI Incorporated) Passthrough API
  slug: litellm-passthrough-api
artifact_total: 288
asyncapis:
- description: ''
  name: Litellm Webhooks
  slug: litellm-webhooks
collections:
- collection_type: open
  name: LiteLLM Proxy Assistants API
  slug: open-litellm-assistants-api
- collection_type: open
  name: LiteLLM Proxy Assistants Audio API
  slug: open-litellm-audio-api
- collection_type: open
  name: LiteLLM Proxy Assistants Batches API
  slug: open-litellm-batches-api
- collection_type: open
  name: LiteLLM Proxy Assistants Chat API
  slug: open-litellm-chat-api
- collection_type: open
  name: LiteLLM Proxy Assistants Completions API
  slug: open-litellm-completions-api
- collection_type: open
  name: LiteLLM Proxy Assistants Embeddings API
  slug: open-litellm-embeddings-api
- collection_type: open
  name: LiteLLM Proxy Assistants Fine Tuning API
  slug: open-litellm-fine-tuning-api
- collection_type: open
  name: LiteLLM Proxy Assistants Images API
  slug: open-litellm-images-api
- collection_type: open
  name: LiteLLM Proxy Assistants Messages API
  slug: open-litellm-messages-api
- collection_type: open
  name: LiteLLM Proxy Assistants Moderations API
  slug: open-litellm-moderations-api
- collection_type: open
  name: LiteLLM Proxy Assistants Ocr API
  slug: open-litellm-ocr-api
- collection_type: open
  name: LiteLLM Proxy Assistants Rag API
  slug: open-litellm-rag-api
- collection_type: open
  name: LiteLLM Proxy Assistants Rerank API
  slug: open-litellm-rerank-api
- collection_type: open
  name: LiteLLM Proxy Assistants Vector Stores API
  slug: open-litellm-vector-stores-api
- collection_type: open
  name: LiteLLM Proxy API
  slug: open-litellm
common:
- group: design
  href: https://artifacts.apis.io/litellm/rules/litellm-rules.yml
  title: ''
  type: Spectral
  url: rules/litellm-rules.yml
- group: design
  href: https://artifacts.apis.io/litellm/json-ld/litellm-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/litellm-context.jsonld
- group: design
  href: https://artifacts.apis.io/litellm/vocabulary/litellm-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/litellm-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/litellm/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/litellm/asyncapi/litellm-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/litellm-webhooks.yml
- group: design
  href: https://artifacts.apis.io/litellm/data-model/litellm-data-model.yml
  title: ''
  type: DataModel
  url: data-model/litellm-data-model.yml
- group: build
  href: https://artifacts.apis.io/litellm/cli/litellm-cli.yml
  title: ''
  type: CLI
  url: cli/litellm-cli.yml
- group: auth
  href: https://artifacts.apis.io/litellm/authentication/litellm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/litellm-authentication.yml
- group: design
  href: https://artifacts.apis.io/litellm/errors/litellm-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/litellm-problem-types.yml
- group: design
  href: https://artifacts.apis.io/litellm/conformance/litellm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/litellm-conformance.yml
- group: agent
  href: https://artifacts.apis.io/litellm/llms/litellm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/litellm-llms.txt
- group: other
  href: https://artifacts.apis.io/litellm/hosts/litellm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/litellm-hosts.yml
- group: build
  href: https://artifacts.apis.io/litellm/integrations/litellm-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/litellm-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/litellm/vendors/litellm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/litellm-vendors.yml
- group: build
  href: https://artifacts.apis.io/litellm/packages/litellm-packages.yml
  title: ''
  type: SDKs
  url: packages/litellm-packages.yml
- group: build
  href: https://artifacts.apis.io/litellm/packages/litellm-packages.yml
  title: ''
  type: Packages
  url: packages/litellm-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.litellm.ai/
- group: auth
  title: ''
  type: Security
  url: https://www.litellm.ai/security
- group: docs
  title: ''
  type: APIReference
  url: https://docs.litellm.ai/api-reference/
- group: auth
  href: https://artifacts.apis.io/litellm/security/litellm-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/litellm-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/litellm/rate-limits/litellm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/litellm-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/litellm/finops/litellm-finops.yml
  title: ''
  type: FinOps
  url: finops/litellm-finops.yml
- group: commercial
  href: https://artifacts.apis.io/litellm/plans/litellm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/litellm-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.litellm.ai/
- group: other
  href: https://artifacts.apis.io/litellm/capabilities/litellm-capability-edges.yml
  title: LiteLLM Business Capability Map
  type: CapabilityMap
  url: capabilities/litellm-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/litellm/agentic-access/litellm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/litellm-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/litellm/security/litellm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/litellm-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/litellm
- group: start
  title: ''
  type: Portal
  url: https://www.litellm.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.litellm.ai/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.litellm.ai/docs/proxy/quick_start
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/BerriAI/litellm
- group: company
  title: ''
  type: Blog
  url: https://docs.litellm.ai/blog
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.litellm.ai/release_notes
- group: operate
  title: ''
  type: StatusPage
  url: https://status.litellm.ai/
- group: operate
  title: ''
  type: Support
  url: https://www.litellm.ai/support
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.litellm.ai/docs/enterprise
- group: other
  title: ''
  type: Dashboard
  url: https://admin.litellm.ai/
- group: other
  title: ''
  type: Providers
  url: https://docs.litellm.ai/docs/providers
- group: other
  title: ''
  type: Models
  url: https://models.litellm.ai/
- group: other
  title: ''
  type: Configuration
  url: https://docs.litellm.ai/docs/proxy/configs
- group: auth
  title: ''
  type: Authentication
  url: https://docs.litellm.ai/docs/set_keys
- group: other
  title: ''
  type: Guardrails
  url: https://docs.litellm.ai/docs/apply_guardrail
- group: operate
  title: ''
  type: ReleaseCycle
  url: https://docs.litellm.ai/docs/proxy/release_cycle
- group: other
  title: ''
  type: SSO
  url: https://docs.litellm.ai/docs/proxy/admin_ui_sso
- group: other
  title: ''
  type: Docker
  url: https://docs.litellm.ai/docs/proxy/docker_quick_start
- group: other
  title: ''
  type: PyPI
  url: https://pypi.org/project/litellm/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.litellm.ai/llms.txt
coverage:
  checked: '2026-12-09'
  detail: Docs site serves a large JavaScript-rendered OpenAPI JSON without a parsable YAML entry in apis.yml.
  evidence:
  - status: 200
    url: https://docs.litellm.ai/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-03-03'
description: LiteLLM is an open‑source AI gateway and LLM proxy that lets platform teams provide a single OpenAI‑compatible API for access to 100+ large language models across many providers. It includes spend tracking, authentication, SSO, and guardrails such as PII masking and prompt‑injection detection, enabling organizations to route, monitor, and control model usage. The service can be self‑hosted and integrates with existing secret managers and internal models.
finops:
- has_sources: false
  method: generated
  name: LiteLLM (Berrie AI Incorporated) Finops
  primary_unit: request
  service_category: API
  slug: litellm-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/litellm.png
json_schemas:
- name: _A2AJsonRpcResponse
  property_count: 4
  slug: litellm-a2-ajson-rpc-response
- name: AccessGroupCreateRequest
  property_count: 10
  slug: litellm-access-group-create-request
- name: AccessGroupResponse
  property_count: 20
  slug: litellm-access-group-response
- name: AccessGroupUpdateRequest
  property_count: 10
  slug: litellm-access-group-update-request
- name: AgentCard
  property_count: 18
  slug: litellm-agent-card
- name: AgentConfig
  property_count: 15
  slug: litellm-agent-config
- name: AgentCreateInfo
  property_count: 7
  slug: litellm-agent-create-info
- name: AgentKillSwitchResult
  property_count: 6
  slug: litellm-agent-kill-switch-result
- name: AgentMakePublicResponse
  property_count: 3
  slug: litellm-agent-make-public-response
- name: AgentResponse
  property_count: 25
  slug: litellm-agent-response
- name: AlertBulkUpdate
  property_count: 2
  slug: litellm-alert-bulk-update
- name: AlertMonitoring
  property_count: 6
  slug: litellm-alert-monitoring
- name: Alert
  property_count: 11
  slug: litellm-alert
- name: AlertViewPage
  property_count: 2
  slug: litellm-alert-view-page
- name: AlertView
  property_count: 13
  slug: litellm-alert-view
- name: AppCreate
  property_count: 10
  slug: litellm-app-create
- name: AppGroupBudgetPut
  property_count: 2
  slug: litellm-app-group-budget-put
- name: AppGroupCreate
  property_count: 6
  slug: litellm-app-group-create
- name: AppGroupOrganization
  property_count: 6
  slug: litellm-app-group-organization
- name: AppGroupPatch
  property_count: 6
  slug: litellm-app-group-patch
- name: AppGroup
  property_count: 12
  slug: litellm-app-group
- name: AppMember
  property_count: 12
  slug: litellm-app-member
- name: AppOrganizationPut
  property_count: 7
  slug: litellm-app-organization-put
- name: AppOrganization
  property_count: 14
  slug: litellm-app-organization
- name: AppPatch
  property_count: 8
  slug: litellm-app-patch
- name: App
  property_count: 19
  slug: litellm-app
- name: AuditLogResponse
  property_count: 9
  slug: litellm-audit-log-response
- name: AutoRouterBenchmarksResponse
  property_count: 5
  slug: litellm-auto-router-benchmarks-response
- name: AutoRouterSessionResponse
  property_count: 14
  slug: litellm-auto-router-session-response
- name: BlockUnpricedModelsRequest
  property_count: 1
  slug: litellm-block-unpriced-models-request
- name: BlockUnpricedModelsResponse
  property_count: 1
  slug: litellm-block-unpriced-models-response
- name: Body_audio_transcriptions_v1_audio_transcriptions_post
  property_count: 1
  slug: litellm-body-audio-transcriptions-v1-audio-transcriptions-post
- name: Body_image_edit_api_openai_deployments__model__images_edits_post
  property_count: 6
  slug: litellm-body-image-edit-api-openai-deployments-model-images-edits-post
- name: Body_image_edit_api_v1_images_edits_post
  property_count: 6
  slug: litellm-body-image-edit-api-v1-images-edits-post
- name: Body_upload_plugin_claude_code_plugins_upload_post
  property_count: 2
  slug: litellm-body-upload-plugin-claude-code-plugins-upload-post
- name: BudgetDeleteRequest
  property_count: 1
  slug: litellm-budget-delete-request
- name: BudgetRequest
  property_count: 1
  slug: litellm-budget-request
- name: BudgetWriteRequest
  property_count: 13
  slug: litellm-budget-write-request
- name: CachePingResponse
  property_count: 6
  slug: litellm-cache-ping-response
- name: CachePredictionRequest
  property_count: 3
  slug: litellm-cache-prediction-request
- name: CachePredictionResponse
  property_count: 6
  slug: litellm-cache-prediction-response
- name: CacheSettingsResponse
  property_count: 3
  slug: litellm-cache-settings-response
- name: CacheSettingsUpdateRequest
  property_count: 1
  slug: litellm-cache-settings-update-request
- name: CacheTestRequest
  property_count: 1
  slug: litellm-cache-test-request
- name: CacheTestResponse
  property_count: 3
  slug: litellm-cache-test-response
- name: CaptureRateReport
  property_count: 9
  slug: litellm-capture-rate-report
- name: ChatCompletionAssistantMessage
  property_count: 9
  slug: litellm-chat-completion-assistant-message
- name: ChatCompletionDeveloperMessage
  property_count: 4
  slug: litellm-chat-completion-developer-message
- name: ChatCompletionFunctionMessage
  property_count: 4
  slug: litellm-chat-completion-function-message
- name: ChatCompletionSystemMessage
  property_count: 4
  slug: litellm-chat-completion-system-message
- name: ChatCompletionToolMessage
  property_count: 4
  slug: litellm-chat-completion-tool-message
- name: ChatCompletionUserMessage
  property_count: 3
  slug: litellm-chat-completion-user-message
- name: CloudZeroExportRequest
  property_count: 4
  slug: litellm-cloud-zero-export-request
- name: CloudZeroExportResponse
  property_count: 5
  slug: litellm-cloud-zero-export-response
- name: CloudZeroInitRequest
  property_count: 3
  slug: litellm-cloud-zero-init-request
- name: CloudZeroInitResponse
  property_count: 2
  slug: litellm-cloud-zero-init-response
- name: CloudZeroSettingsUpdate
  property_count: 3
  slug: litellm-cloud-zero-settings-update
- name: CloudZeroSettingsView
  property_count: 4
  slug: litellm-cloud-zero-settings-view
- name: ComplianceCheckRequest
  property_count: 5
  slug: litellm-compliance-check-request
- name: ComplianceResponse
  property_count: 3
  slug: litellm-compliance-response
- name: ConfigOverrideSettingsResponse
  property_count: 3
  slug: litellm-config-override-settings-response
- name: CoordinationRedisSettingsRequest
  property_count: 1
  slug: litellm-coordination-redis-settings-request
- name: CoordinationRedisSettingsResponse
  property_count: 3
  slug: litellm-coordination-redis-settings-response
- name: CoordinationRedisTestResponse
  property_count: 2
  slug: litellm-coordination-redis-test-response
- name: CostEstimateRequest
  property_count: 8
  slug: litellm-cost-estimate-request
- name: CostEstimateResponse
  property_count: 35
  slug: litellm-cost-estimate-response
- name: CreateCredentialItem
  property_count: 5
  slug: litellm-create-credential-item
- name: CredentialItem
  property_count: 4
  slug: litellm-credential-item
- name: CredentialView
  property_count: 5
  slug: litellm-credential-view
- name: CyberArkConfig
  property_count: 8
  slug: litellm-cyber-ark-config
- name: DailyActivityKeyPageResponse
  property_count: 4
  slug: litellm-daily-activity-key-page-response
- name: DailyActivityKeySearchResponse
  property_count: 1
  slug: litellm-daily-activity-key-search-response
- name: DeleteSkillResponse
  property_count: 2
  slug: litellm-delete-skill-response
- name: DeprecationAlertState
  property_count: 7
  slug: litellm-deprecation-alert-state
- name: DeprecationAlertUpdate
  property_count: 5
  slug: litellm-deprecation-alert-update
- name: DeprecationTagUsage
  property_count: 2
  slug: litellm-deprecation-tag-usage
- name: DiscoverAgentRequest
  property_count: 3
  slug: litellm-discover-agent-request
- name: DiscoverAgentResponse
  property_count: 2
  slug: litellm-discover-agent-response
- name: FacetListResponse
  property_count: 3
  slug: litellm-facet-list-response
- name: GatewayRequestActivityResponse
  property_count: 5
  slug: litellm-gateway-request-activity-response
- name: HashicorpVaultConfig
  property_count: 13
  slug: litellm-hashicorp-vault-config
- name: IndexCreateRequest
  property_count: 3
  slug: litellm-index-create-request
- name: IndexListResponse
  property_count: 2
  slug: litellm-index-list-response
- name: ListPluginsResponse
  property_count: 2
  slug: litellm-list-plugins-response
- name: ListResponse[BudgetListItem]
  property_count: 3
  slug: litellm-list-response-budget-list-item
- name: ListSkillsResponse
  property_count: 3
  slug: litellm-list-skills-response
- name: LiteLLM_SpendLogs
  property_count: 21
  slug: litellm-lite-llm-spend-logs
- name: LiteLLMFineTuningJobCreate
  property_count: 8
  slug: litellm-lite-llmfine-tuning-job-create
- name: ManagedAgentIdentityStatus
  property_count: 5
  slug: litellm-managed-agent-identity-status
- name: MCPPublicServer
  property_count: 8
  slug: litellm-mcppublic-server
- name: ModelDeprecationMonitoringUpdate
  property_count: 1
  slug: litellm-model-deprecation-monitoring-update
- name: ModelTopKeysResponse
  property_count: 3
  slug: litellm-model-top-keys-response
- name: OrganizationUpsertResponse
  property_count: 17
  slug: litellm-organization-upsert-response
- name: PaginatedAuditLogResponse
  property_count: 5
  slug: litellm-paginated-audit-log-response
- name: PassThroughEndpointResponse
  property_count: 1
  slug: litellm-pass-through-endpoint-response
- name: PassThroughGenericEndpoint
  property_count: 15
  slug: litellm-pass-through-generic-endpoint
- name: PatchAgentRequest
  property_count: 15
  slug: litellm-patch-agent-request
- name: PluginDownloadsResponse
  property_count: 4
  slug: litellm-plugin-downloads-response
- name: PromptCachingRequestsResponse
  property_count: 4
  slug: litellm-prompt-caching-requests-response
- name: RegisterPluginRequest
  property_count: 11
  slug: litellm-register-plugin-request
- name: RegisterPluginResponse
  property_count: 3
  slug: litellm-register-plugin-response
- name: RequestErrorActivityResponse
  property_count: 8
  slug: litellm-request-error-activity-response
- name: ShadowEvalJobResponse
  property_count: 20
  slug: litellm-shadow-eval-job-response
- name: ShadowEvalRubricJobResponse
  property_count: 22
  slug: litellm-shadow-eval-rubric-job-response
- name: Skill
  property_count: 9
  slug: litellm-skill
- name: SpanDetail
  property_count: 6
  slug: litellm-span-detail
- name: SpanErrorPage
  property_count: 4
  slug: litellm-span-error-page
- name: SpendAnalyticsPaginatedResponse
  property_count: 2
  slug: litellm-spend-analytics-paginated-response
- name: StartShadowEvalRequest
  property_count: 13
  slug: litellm-start-shadow-eval-request
- name: StartShadowEvalRubricRequest
  property_count: 14
  slug: litellm-start-shadow-eval-rubric-request
- name: TraceConversationPage
  property_count: 2
  slug: litellm-trace-conversation-page
- name: TracePage
  property_count: 2
  slug: litellm-trace-page
- name: TraceQueryHelp
  property_count: 10
  slug: litellm-trace-query-help
- name: Trace
  property_count: 4
  slug: litellm-trace
- name: TranscriptionResponse
  property_count: 3
  slug: litellm-transcription-response
- name: UpdateCredentialItem
  property_count: 6
  slug: litellm-update-credential-item
- name: UpdatePluginRequest
  property_count: 11
  slug: litellm-update-plugin-request
- name: UserConnectionPollResponse
  property_count: 3
  slug: litellm-user-connection-poll-response
- name: UserConnectionStartResponse
  property_count: 5
  slug: litellm-user-connection-start-response
jsonld:
- class_count: 120
  name: Litellm Context
  property_count: 298
  slug: litellm-context
layout: provider
modified: '2026-05-19'
name: LiteLLM (Berrie AI Incorporated)
nav: Providers
network: true
overview: 'LiteLLM (Berrie AI Incorporated) publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 141 APIs, including LiteLLM Assistants API, LiteLLM Audio API, LiteLLM Batches API, and 138 more. Tagged areas include Gateways, AI Gateway, LLM Proxy, Open Source, and Spend Tracking.


  The LiteLLM (Berrie AI Incorporated) catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  LiteLLM (Berrie AI Incorporated)''s developer surface includes CLI, authentication, API reference, developer portal, documentation, getting-started guide, engineering blog, and 41 more developer resources.'
plans:
- name: LiteLLM (Berrie AI Incorporated) Plans Pricing
  plan_count: 2
  slug: litellm-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 5
  name: LiteLLM (Berrie AI Incorporated) Rate Limits
  slug: litellm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: LiteLLM (Berrie AI Incorporated) API Rules
  rule_count: 56
  severity_counts:
    error: 29
    hint: 0
    info: 4
    warn: 23
  slug: litellm-rules
score:
  band: strong
  composite: 63.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 15.1
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 54.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.11
  coverage:
    artifact_dirs: 34
    catalog_earned: 68.8
    catalog_earned_first_party: 8.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 35.6
    contract_quality: 68.2
    developer_ergonomics: 73.8
    discoverability: 64.3
    operational_transparency: 42.9
  previous_composite: 63.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 123
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 72.2
screenshot: https://apis.io/screenshots/litellm/litellm-2026-06-20T184603.png
security:
- kind: authentication
  name: LiteLLM (Berrie AI Incorporated) Authentication
  slug: litellm-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: LiteLLM (Berrie AI Incorporated) Domain Security
  slug: litellm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LiteLLM (Berrie AI Incorporated) Vulnerability Disclosure
  slug: litellm-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: litellm-customer-management
  slug: litellm-customer-management
  url: https://artifacts.apis.io/litellm/skills/litellm-customer-management.md
- name: litellm-email-management
  slug: litellm-email-management
  url: https://artifacts.apis.io/litellm/skills/litellm-email-management.md
- name: litellm-manage-subscription-accounts
  slug: litellm-manage-subscription-accounts
  url: https://artifacts.apis.io/litellm/skills/litellm-manage-subscription-accounts.md
slug: litellm
tags:
- Gateways
- AI Gateway
- LLM Proxy
- Open Source
- Spend Tracking
- Guardrails
- Observability
website: https://www.litellm.ai/
---
