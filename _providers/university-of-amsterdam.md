---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 490
  human_in_the_loop: 7
  name: University of Amsterdam Agentic Access
  operation_count: 841
  slug: university-of-amsterdam-agentic-access
  summary_line: 841 operations · 490 acting · 7 human-in-the-loop
api_count: 2
apis:
- description: The university's own SAML 2.0 identity provider, entity ID http://login.uva.nl/adfs/services/trust. Signed federation metadata is served from the institution's own host and the entity is registered in
  name: UvA Identity Provider (SAML 2.0 / SURFconext)
  slug: identity-federation
- description: DataNose is the course, registration, timetable and thesis-administration system used by the University of Amsterdam's Faculty of Science. Its API host resolves into UVANET1, the university's own RIPE
  name: DataNose API
  slug: datanose
- description: The University of Amsterdam Library publishes its digitised collections — books, letters, maps, images, audio, video, sheet music, archaeological objects and the Beeldbank image repository — as linked
  name: UvA Library Linked Open Data (TriplyDB tenancy)
  slug: lod-triply
- description: 'UvA-DARE, the university''s digital academic repository, and the research information system behind it run on Elsevier Pure: pure.uva.nl CNAMEs to uva.elsevierpure.com. The OAI-PMH provider answers Ide'
  name: UvA-DARE OAI-PMH and Pure Web Service (Elsevier Pure tenancy)
  slug: oai-pure-dare
- description: OAI-PMH provider exposing EAD collection descriptions and inventories from the University of Amsterdam Library archives and the Allard Pierson heritage collections, under PDDL. The host is a UvA subdo
  name: UvA Archives Collection Descriptions OAI-PMH (ArchivesSpace tenancy)
  slug: oai-archives
- description: The harvesting endpoint the university library documents for its central catalogue — roughly 2.5 million bibliographic records in MARC-XML and unqualified Dublin Core. It runs on the library's Ex Libr
  name: UvA Central Catalogue OAI-PMH (Ex Libris Alma tenancy)
  slug: oai-catalogue
- description: The shared research data repository of the University of Amsterdam and the Amsterdam University of Applied Sciences, running on Figshare at uvaauas.figshare.com. DOIs are minted under the institution'
  name: UvA/HvA Research Data Repository (Figshare tenancy)
  slug: research-data-figshare
- description: The university timetable at rooster.uva.nl exposes a JSON API under /api/ that answers 401 with a structured error to unauthenticated callers, so the surface is real and gated behind institutional sig
  name: UvA Timetable API (MyTimetable tenancy)
  slug: timetable
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The a2a API from University of Amsterdam — 5 operation(s) for a2a.
  name: University of Amsterdam A2a API
  slug: university-of-amsterdam-a2a-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The a2a_registration API from University of Amsterdam — 1 operation(s) for a2a_registration.
  name: University of Amsterdam A2a Registration API
  slug: university-of-amsterdam-a2a-registration-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The access group management API from University of Amsterdam — 4 operation(s) for access group management.
  name: University of Amsterdam access group management API
  slug: university-of-amsterdam-access-group-management-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The adaptive_router API from University of Amsterdam — 1 operation(s) for adaptive_router.
  name: University of Amsterdam Adaptive Router API
  slug: university-of-amsterdam-adaptive-router-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Agent Management API from University of Amsterdam — 1 operation(s) for agent management.
  name: University of Amsterdam Agent Management API
  slug: university-of-amsterdam-agent-management-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Agents API from University of Amsterdam — 1 operation(s) for agents.
  name: University of Amsterdam Agents API
  slug: university-of-amsterdam-agents-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Anthropic Pass-through API from University of Amsterdam — 1 operation(s) for anthropic pass-through.
  name: University of Amsterdam Anthropic Pass-through API
  slug: university-of-amsterdam-anthropic-pass-through-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The anthropic_skills API from University of Amsterdam — 2 operation(s) for anthropic_skills.
  name: University of Amsterdam Anthropic Skills API
  slug: university-of-amsterdam-anthropic-skills-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Apply Guardrail API from University of Amsterdam — 1 operation(s) for apply guardrail.
  name: University of Amsterdam Apply Guardrail API
  slug: university-of-amsterdam-apply-guardrail-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The AssemblyAI EU Pass-through API from University of Amsterdam — 1 operation(s) for assemblyai eu pass-through.
  name: University of Amsterdam AssemblyAI EU Pass-through API
  slug: university-of-amsterdam-assemblyai-eu-pass-through-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The AssemblyAI Pass-through API from University of Amsterdam — 1 operation(s) for assemblyai pass-through.
  name: University of Amsterdam AssemblyAI Pass-through API
  slug: university-of-amsterdam-assemblyai-pass-through-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The assistants API from University of Amsterdam — 12 operation(s) for assistants.
  name: University of Amsterdam Assistants API
  slug: university-of-amsterdam-assistants-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The audio API from University of Amsterdam — 4 operation(s) for audio.
  name: University of Amsterdam Audio API
  slug: university-of-amsterdam-audio-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Audit Logging API from University of Amsterdam — 2 operation(s) for audit logging.
  name: University of Amsterdam Audit Logging API
  slug: university-of-amsterdam-audit-logging-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Azure AI Pass-through API from University of Amsterdam — 1 operation(s) for azure ai pass-through.
  name: University of Amsterdam Azure AI Pass-through API
  slug: university-of-amsterdam-azure-ai-pass-through-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Azure Pass-through API from University of Amsterdam — 1 operation(s) for azure pass-through.
  name: University of Amsterdam Azure Pass-through API
  slug: university-of-amsterdam-azure-pass-through-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The batch API from University of Amsterdam — 9 operation(s) for batch.
  name: University of Amsterdam Batch API
  slug: university-of-amsterdam-batch-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Bedrock Pass-through API from University of Amsterdam — 1 operation(s) for bedrock pass-through.
  name: University of Amsterdam Bedrock Pass-through API
  slug: university-of-amsterdam-bedrock-pass-through-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The [beta] A2A Agents API from University of Amsterdam — 4 operation(s) for [beta] a2a agents.
  name: University of Amsterdam [beta] A2A Agents API
  slug: university-of-amsterdam-beta-a2a-agents-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The [beta] Agents API from University of Amsterdam — 2 operation(s) for [beta] agents.
  name: University of Amsterdam [beta] Agents API
  slug: university-of-amsterdam-beta-agents-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The [beta] Anthropic Event Logging API from University of Amsterdam — 1 operation(s) for [beta] anthropic event logging.
  name: University of Amsterdam [beta] Anthropic Event Logging API
  slug: university-of-amsterdam-beta-anthropic-event-logging-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The [beta] Anthropic Messages Token Counting API from University of Amsterdam — 1 operation(s) for [beta] anthropic messages token counting.
  name: University of Amsterdam [beta] Anthropic Messages Token Counting API
  slug: university-of-amsterdam-beta-anthropic-messages-token-counting-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The [beta] Anthropic `/v1/messages` API from University of Amsterdam — 1 operation(s) for [beta] anthropic `/v1/messages`.
  name: University of Amsterdam [beta] Anthropic `/v1/messages` API
  slug: university-of-amsterdam-beta-anthropic-v1-messages-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The [beta] MCP API from University of Amsterdam — 1 operation(s) for [beta] mcp.
  name: University of Amsterdam [beta] MCP API
  slug: university-of-amsterdam-beta-mcp-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The budget management API from University of Amsterdam — 6 operation(s) for budget management.
  name: University of Amsterdam budget management API
  slug: university-of-amsterdam-budget-management-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Budget & Spend Tracking API from University of Amsterdam — 12 operation(s) for budget & spend tracking.
  name: University of Amsterdam Budget & Spend Tracking API
  slug: university-of-amsterdam-budget-spend-tracking-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Cache Settings API from University of Amsterdam — 2 operation(s) for cache settings.
  name: University of Amsterdam Cache Settings API
  slug: university-of-amsterdam-cache-settings-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The caching API from University of Amsterdam — 4 operation(s) for caching.
  name: University of Amsterdam Caching API
  slug: university-of-amsterdam-caching-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The chat/completions API from University of Amsterdam — 4 operation(s) for chat/completions.
  name: University of Amsterdam Chat/completions API
  slug: university-of-amsterdam-chat-completions-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Claude Code Marketplace API from University of Amsterdam — 6 operation(s) for claude code marketplace.
  name: University of Amsterdam Claude Code Marketplace API
  slug: university-of-amsterdam-claude-code-marketplace-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Cohere Pass-through API from University of Amsterdam — 1 operation(s) for cohere pass-through.
  name: University of Amsterdam Cohere Pass-through API
  slug: university-of-amsterdam-cohere-pass-through-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The completions API from University of Amsterdam — 4 operation(s) for completions.
  name: University of Amsterdam Completions API
  slug: university-of-amsterdam-completions-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The compliance API from University of Amsterdam — 2 operation(s) for compliance.
  name: University of Amsterdam Compliance API
  slug: university-of-amsterdam-compliance-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Config API from University of Amsterdam — 3 operation(s) for config.
  name: University of Amsterdam Config API
  slug: university-of-amsterdam-config-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The containers API from University of Amsterdam — 10 operation(s) for containers.
  name: University of Amsterdam Containers API
  slug: university-of-amsterdam-containers-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Coordination Redis Settings API from University of Amsterdam — 2 operation(s) for coordination redis settings.
  name: University of Amsterdam Coordination Redis Settings API
  slug: university-of-amsterdam-coordination-redis-settings-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Cost Tracking API from University of Amsterdam — 3 operation(s) for cost tracking.
  name: University of Amsterdam Cost Tracking API
  slug: university-of-amsterdam-cost-tracking-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The credential management API from University of Amsterdam — 6 operation(s) for credential management.
  name: University of Amsterdam credential management API
  slug: university-of-amsterdam-credential-management-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Cursor Pass-through API from University of Amsterdam — 1 operation(s) for cursor pass-through.
  name: University of Amsterdam Cursor Pass-through API
  slug: university-of-amsterdam-cursor-pass-through-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Customer Management API from University of Amsterdam — 8 operation(s) for customer management.
  name: University of Amsterdam Customer Management API
  slug: university-of-amsterdam-customer-management-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Debug API from University of Amsterdam — 1 operation(s) for debug.
  name: University of Amsterdam Debug API
  slug: university-of-amsterdam-debug-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The email management API from University of Amsterdam — 2 operation(s) for email management.
  name: University of Amsterdam email management API
  slug: university-of-amsterdam-email-management-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The embeddings API from University of Amsterdam — 4 operation(s) for embeddings.
  name: University of Amsterdam Embeddings API
  slug: university-of-amsterdam-embeddings-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The evals API from University of Amsterdam — 5 operation(s) for evals.
  name: University of Amsterdam Evals API
  slug: university-of-amsterdam-evals-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The experimental API from University of Amsterdam — 1 operation(s) for experimental.
  name: University of Amsterdam Experimental API
  slug: university-of-amsterdam-experimental-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Fallback Management API from University of Amsterdam — 2 operation(s) for fallback management.
  name: University of Amsterdam Fallback Management API
  slug: university-of-amsterdam-fallback-management-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The files API from University of Amsterdam — 9 operation(s) for files.
  name: University of Amsterdam Files API
  slug: university-of-amsterdam-files-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The fine-tuning API from University of Amsterdam — 6 operation(s) for fine-tuning.
  name: University of Amsterdam Fine Tuning API
  slug: university-of-amsterdam-fine-tuning-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The gemini_agents API from University of Amsterdam — 1 operation(s) for gemini_agents.
  name: University of Amsterdam Gemini Agents API
  slug: university-of-amsterdam-gemini-agents-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Google AI Studio Pass-through API from University of Amsterdam — 1 operation(s) for google ai studio pass-through.
  name: University of Amsterdam Google AI Studio Pass-through API
  slug: university-of-amsterdam-google-ai-studio-pass-through-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The google genai endpoints API from University of Amsterdam — 12 operation(s) for google genai endpoints.
  name: University of Amsterdam google genai endpoints API
  slug: university-of-amsterdam-google-genai-endpoints-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Guardrails API from University of Amsterdam — 20 operation(s) for guardrails.
  name: University of Amsterdam Guardrails API
  slug: university-of-amsterdam-guardrails-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The health API from University of Amsterdam — 16 operation(s) for health.
  name: University of Amsterdam Health API
  slug: university-of-amsterdam-health-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The images API from University of Amsterdam — 6 operation(s) for images.
  name: University of Amsterdam Images API
  slug: university-of-amsterdam-images-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The interactions API from University of Amsterdam — 6 operation(s) for interactions.
  name: University of Amsterdam Interactions API
  slug: university-of-amsterdam-interactions-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Internal User management API from University of Amsterdam — 10 operation(s) for internal user management.
  name: University of Amsterdam Internal User management API
  slug: university-of-amsterdam-internal-user-management-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The jwt_mappings API from University of Amsterdam — 5 operation(s) for jwt_mappings.
  name: University of Amsterdam JWT Mappings API
  slug: university-of-amsterdam-jwt-mappings-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The key management API from University of Amsterdam — 15 operation(s) for key management.
  name: University of Amsterdam key management API
  slug: university-of-amsterdam-key-management-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The langfuse_passthrough API from University of Amsterdam — 1 operation(s) for langfuse_passthrough.
  name: University of Amsterdam Langfuse Passthrough API
  slug: university-of-amsterdam-langfuse-passthrough-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The LiteLLM API API from University of Amsterdam — 1 operation(s) for litellm api.
  name: University of Amsterdam LiteLLM API
  slug: university-of-amsterdam-litellm-api-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Litellm API from University of Amsterdam — 1 operation(s) for litellm.
  name: University of Amsterdam Litellm API
  slug: university-of-amsterdam-litellm-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The llm utils API from University of Amsterdam — 3 operation(s) for llm utils.
  name: University of Amsterdam llm utils API
  slug: university-of-amsterdam-llm-utils-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Logging Callbacks API from University of Amsterdam — 2 operation(s) for logging callbacks.
  name: University of Amsterdam Logging Callbacks API
  slug: university-of-amsterdam-logging-callbacks-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Mcp API from University of Amsterdam — 28 operation(s) for mcp.
  name: University of Amsterdam MCP API
  slug: university-of-amsterdam-mcp-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The memory management API from University of Amsterdam — 2 operation(s) for memory management.
  name: University of Amsterdam memory management API
  slug: university-of-amsterdam-memory-management-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Milvus Pass-through API from University of Amsterdam — 1 operation(s) for milvus pass-through.
  name: University of Amsterdam Milvus Pass-through API
  slug: university-of-amsterdam-milvus-pass-through-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Mistral Pass-through API from University of Amsterdam — 1 operation(s) for mistral pass-through.
  name: University of Amsterdam Mistral Pass-through API
  slug: university-of-amsterdam-mistral-pass-through-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The model management API from University of Amsterdam — 24 operation(s) for model management.
  name: University of Amsterdam model management API
  slug: university-of-amsterdam-model-management-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The moderations API from University of Amsterdam — 2 operation(s) for moderations.
  name: University of Amsterdam Moderations API
  slug: university-of-amsterdam-moderations-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The ocr API from University of Amsterdam — 2 operation(s) for ocr.
  name: University of Amsterdam Ocr API
  slug: university-of-amsterdam-ocr-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The OpenAI Pass-through API from University of Amsterdam — 2 operation(s) for openai pass-through.
  name: University of Amsterdam OpenAI Pass-through API
  slug: university-of-amsterdam-openai-pass-through-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The organization management API from University of Amsterdam — 9 operation(s) for organization management.
  name: University of Amsterdam organization management API
  slug: university-of-amsterdam-organization-management-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The plugins API from University of Amsterdam — 2 operation(s) for plugins.
  name: University of Amsterdam Plugins API
  slug: university-of-amsterdam-plugins-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Policies API from University of Amsterdam — 23 operation(s) for policies.
  name: University of Amsterdam Policies API
  slug: university-of-amsterdam-policies-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The policy_resolve API from University of Amsterdam — 2 operation(s) for policy_resolve.
  name: University of Amsterdam Policy Resolve API
  slug: university-of-amsterdam-policy-resolve-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The project management API from University of Amsterdam — 5 operation(s) for project management.
  name: University of Amsterdam project management API
  slug: university-of-amsterdam-project-management-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Prompt Management API from University of Amsterdam — 6 operation(s) for prompt management.
  name: University of Amsterdam Prompt Management API
  slug: university-of-amsterdam-prompt-management-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The prompts API from University of Amsterdam — 1 operation(s) for prompts.
  name: University of Amsterdam Prompts API
  slug: university-of-amsterdam-prompts-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Provider API from University of Amsterdam — 1 operation(s) for provider.
  name: University of Amsterdam Provider API
  slug: university-of-amsterdam-provider-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The providers API from University of Amsterdam — 2 operation(s) for providers.
  name: University of Amsterdam Providers API
  slug: university-of-amsterdam-providers-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The public API from University of Amsterdam — 11 operation(s) for public.
  name: University of Amsterdam Public API
  slug: university-of-amsterdam-public-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The rag API from University of Amsterdam — 4 operation(s) for rag.
  name: University of Amsterdam Rag API
  slug: university-of-amsterdam-rag-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The realtime API from University of Amsterdam — 6 operation(s) for realtime.
  name: University of Amsterdam Realtime API
  slug: university-of-amsterdam-realtime-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The rerank API from University of Amsterdam — 3 operation(s) for rerank.
  name: University of Amsterdam Rerank API
  slug: university-of-amsterdam-rerank-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The responses API from University of Amsterdam — 16 operation(s) for responses.
  name: University of Amsterdam Responses API
  slug: university-of-amsterdam-responses-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Robots.txt API from University of Amsterdam — 1 operation(s) for robots.txt.
  name: University of Amsterdam Robots.txt API
  slug: university-of-amsterdam-robots-txt-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Router Settings API from University of Amsterdam — 2 operation(s) for router settings.
  name: University of Amsterdam Router Settings API
  slug: university-of-amsterdam-router-settings-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Routes API from University of Amsterdam — 1 operation(s) for routes.
  name: University of Amsterdam Routes API
  slug: university-of-amsterdam-routes-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The rust control plane API from University of Amsterdam — 1 operation(s) for rust control plane.
  name: University of Amsterdam rust control plane API
  slug: university-of-amsterdam-rust-control-plane-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The scim API from University of Amsterdam — 10 operation(s) for scim.
  name: University of Amsterdam SCIM API
  slug: university-of-amsterdam-scim-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The search API from University of Amsterdam — 6 operation(s) for search.
  name: University of Amsterdam Search API
  slug: university-of-amsterdam-search-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The search_tools API from University of Amsterdam — 5 operation(s) for search_tools.
  name: University of Amsterdam Search Tools API
  slug: university-of-amsterdam-search-tools-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Settings API from University of Amsterdam — 2 operation(s) for settings.
  name: University of Amsterdam Settings API
  slug: university-of-amsterdam-settings-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The SSO Settings API from University of Amsterdam — 6 operation(s) for sso settings.
  name: University of Amsterdam SSO Settings API
  slug: university-of-amsterdam-sso-settings-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The tag management API from University of Amsterdam — 12 operation(s) for tag management.
  name: University of Amsterdam tag management API
  slug: university-of-amsterdam-tag-management-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Team API from University of Amsterdam — 1 operation(s) for team.
  name: University of Amsterdam Team API
  slug: university-of-amsterdam-team-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The team management API from University of Amsterdam — 22 operation(s) for team management.
  name: University of Amsterdam team management API
  slug: university-of-amsterdam-team-management-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The tool management API from University of Amsterdam — 8 operation(s) for tool management.
  name: University of Amsterdam tool management API
  slug: university-of-amsterdam-tool-management-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Toolset API from University of Amsterdam — 1 operation(s) for toolset.
  name: University of Amsterdam Toolset API
  slug: university-of-amsterdam-toolset-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The UI Settings API from University of Amsterdam — 2 operation(s) for ui settings.
  name: University of Amsterdam UI Settings API
  slug: university-of-amsterdam-ui-settings-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The UI Theme Settings API from University of Amsterdam — 3 operation(s) for ui theme settings.
  name: University of Amsterdam UI Theme Settings API
  slug: university-of-amsterdam-ui-theme-settings-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The usage_ai API from University of Amsterdam — 1 operation(s) for usage_ai.
  name: University of Amsterdam Usage AI API
  slug: university-of-amsterdam-usage-ai-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The user agent analytics API from University of Amsterdam — 6 operation(s) for user agent analytics.
  name: University of Amsterdam user agent analytics API
  slug: university-of-amsterdam-user-agent-analytics-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The utils API from University of Amsterdam — 1 operation(s) for utils.
  name: University of Amsterdam Utils API
  slug: university-of-amsterdam-utils-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The vector store management API from University of Amsterdam — 6 operation(s) for vector store management.
  name: University of Amsterdam vector store management API
  slug: university-of-amsterdam-vector-store-management-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The vector_stores API from University of Amsterdam — 13 operation(s) for vector_stores.
  name: University of Amsterdam Vector Stores API
  slug: university-of-amsterdam-vector-stores-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Vertex AI Pass-through API from University of Amsterdam — 2 operation(s) for vertex ai pass-through.
  name: University of Amsterdam Vertex AI Pass-through API
  slug: university-of-amsterdam-vertex-ai-pass-through-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The videos API from University of Amsterdam — 16 operation(s) for videos.
  name: University of Amsterdam Videos API
  slug: university-of-amsterdam-videos-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The VLLM Pass-through API from University of Amsterdam — 1 operation(s) for vllm pass-through.
  name: University of Amsterdam VLLM Pass-through API
  slug: university-of-amsterdam-vllm-pass-through-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Watsonx Pass-through API from University of Amsterdam — 1 operation(s) for watsonx pass-through.
  name: University of Amsterdam Watsonx Pass-through API
  slug: university-of-amsterdam-watsonx-pass-through-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The WebSocket API from University of Amsterdam — 6 operation(s) for websocket.
  name: University of Amsterdam Web Socket API
  slug: university-of-amsterdam-websocket-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The .well Known API from University of Amsterdam — 1 operation(s) for .well known.
  name: University of Amsterdam .well Known API
  slug: university-of-amsterdam-well-known-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The workflow management API from University of Amsterdam — 4 operation(s) for workflow management.
  name: University of Amsterdam workflow management API
  slug: university-of-amsterdam-workflow-management-api
- baseURL: https://llmproxy.uva.nl
  baseurl_source: declared
  description: The Passthrough API from University of Amsterdam, for passthrough.
  name: University of Amsterdam Passthrough API
  slug: university-of-amsterdam-passthrough-api
artifact_total: 338
asyncapis:
- description: ''
  name: University Of Amsterdam Webhooks
  slug: university-of-amsterdam-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/university-of-amsterdam/agentic-access/university-of-amsterdam-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/university-of-amsterdam-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/university-of-amsterdam/rules/university-of-amsterdam-rules.yml
  title: ''
  type: Spectral
  url: rules/university-of-amsterdam-rules.yml
- group: design
  href: https://artifacts.apis.io/university-of-amsterdam/json-ld/university-of-amsterdam-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/university-of-amsterdam-context.jsonld
- group: design
  href: https://artifacts.apis.io/university-of-amsterdam/vocabulary/university-of-amsterdam-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/university-of-amsterdam-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/university-of-amsterdam/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/university-of-amsterdam/asyncapi/university-of-amsterdam-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/university-of-amsterdam-webhooks.yml
- group: design
  href: https://artifacts.apis.io/university-of-amsterdam/data-model/university-of-amsterdam-data-model.yml
  title: ''
  type: DataModel
  url: data-model/university-of-amsterdam-data-model.yml
- group: design
  href: https://artifacts.apis.io/university-of-amsterdam/errors/university-of-amsterdam-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/university-of-amsterdam-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/university-of-amsterdam/well-known/university-of-amsterdam-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/university-of-amsterdam-well-known.yml
- group: other
  href: https://artifacts.apis.io/university-of-amsterdam/hosts/university-of-amsterdam-hosts.yml
  title: ''
  type: Hosts
  url: hosts/university-of-amsterdam-hosts.yml
- group: build
  href: https://artifacts.apis.io/university-of-amsterdam/integrations/university-of-amsterdam-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/university-of-amsterdam-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/university-of-amsterdam/vendors/university-of-amsterdam-vendors.yml
  title: ''
  type: Vendors
  url: vendors/university-of-amsterdam-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.uva.nl/en/news
- group: other
  href: https://artifacts.apis.io/university-of-amsterdam/capabilities/university-of-amsterdam-capability-edges.yml
  title: University of Amsterdam Business Capability Map
  type: CapabilityMap
  url: capabilities/university-of-amsterdam-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.uva.nl/en
- group: other
  title: ''
  type: OpenData
  url: https://uba.uva.nl/en/support/open-data/open-data.html
- group: other
  title: ''
  type: OpenData
  url: https://uba.uva.nl/en/support/open-data/data-sets-and-publication-channels/data-sets-and-publication-channels.html
- group: docs
  title: ''
  type: Documentation
  url: https://uba.uva.nl/en/support/open-data/licences/licences.html
- group: other
  title: ''
  type: ResearchRepository
  url: https://dare.uva.nl/
- group: other
  title: ''
  type: ResearchRepository
  url: https://uvaauas.figshare.com/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://uba.uva.nl/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://studiegids.uva.nl/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://datanose.nl/
- group: other
  title: ''
  type: IdentityFederation
  url: https://login.uva.nl/federationmetadata/2007-06/federationmetadata.xml
- group: other
  title: ''
  type: AIPolicy
  url: https://www.uva.nl/en/about-the-uva/about-the-university/ai/ai.html
- group: build
  title: ''
  type: AITooling
  url: https://github.com/uva/UvA-HvA-Agentic-Tools
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uva
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.uva.nl/en/home/disclaimers/about-this-site
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uva.nl/en/home/disclaimers/privacy.html
- group: operate
  title: ''
  type: Support
  url: https://www.uva.nl/en/about-the-uva/contact-and-locations/contact.html
- group: company
  title: ''
  type: Blog
  url: https://www.uva.nl/en/news-events/news/uva-news.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/university-of-amsterdam/
- group: auth
  href: https://artifacts.apis.io/university-of-amsterdam/authentication/university-of-amsterdam-authentication.yml
  title: ''
  type: Authentication
  url: authentication/university-of-amsterdam-authentication.yml
- group: design
  href: https://artifacts.apis.io/university-of-amsterdam/conformance/university-of-amsterdam-conformance.yml
  title: ''
  type: Conformance
  url: conformance/university-of-amsterdam-conformance.yml
- group: design
  href: https://artifacts.apis.io/university-of-amsterdam/errors/university-of-amsterdam-errors.yml
  title: ''
  type: x-errors
  url: errors/university-of-amsterdam-errors.yml
- group: design
  href: https://artifacts.apis.io/university-of-amsterdam/vocabulary/university-of-amsterdam-vocabulary.yml
  title: ''
  type: x-vocabulary
  url: vocabulary/university-of-amsterdam-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/university-of-amsterdam/json-ld/university-of-amsterdam-context.jsonld
  title: ''
  type: x-json-ld-context
  url: json-ld/university-of-amsterdam-context.jsonld
- group: auth
  href: https://artifacts.apis.io/university-of-amsterdam/security/university-of-amsterdam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-amsterdam-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-amsterdam/plans/university-of-amsterdam-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-amsterdam-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-amsterdam/rate-limits/university-of-amsterdam-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-amsterdam-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-amsterdam/finops/university-of-amsterdam-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-amsterdam-finops.yml
- group: other
  href: https://artifacts.apis.io/university-of-amsterdam/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-amsterdam/terms/university-of-amsterdam-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/university-of-amsterdam-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-amsterdam/data-license/university-of-amsterdam-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/university-of-amsterdam-data-license.yml
- group: other
  href: https://artifacts.apis.io/university-of-amsterdam/privacy/university-of-amsterdam-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/university-of-amsterdam-privacy-policy.yml
coverage:
  checked: '2026-12-11'
  detail: University of Amsterdam provides no public API surface; attempts to fetch OpenAPI specs at typical locations returned 404.
  evidence:
  - status: 404
    url: https://api.uva.nl/openapi.json
  reason: tenant-only
  state: none
created: '2026-06-03'
description: 'The University of Amsterdam (Universiteit van Amsterdam, UvA) is a public research university in Amsterdam, Netherlands, a LERU member and one of the two large research universities in the city. It operates no central developer portal and issues no public API keys, and the honest shape of its programmable footprint is three institution-run surfaces surrounded by six vendor platforms it is a tenant of. What it genuinely runs itself: a shared AI gateway with the Amsterdam University of Applied Sciences at llmproxy.uva.nl that serves a full OpenAPI 3.1 description and issues keys to staff, students and developers on request; a SAML 2.0 identity provider whose signed federation metadata is published on its own host and registered in SURFconext and eduGAIN; and the DataNose course and registration API on its own network, whose Swagger UI answers but whose generated description currently returns 500. Everything else that looks like a UvA API is a contract someone else wrote: the
  library''s Linked Open Data platform is a TriplyDB tenancy, the research repository is Figshare, UvA-DARE and its OAI-PMH feed are Elsevier Pure, the archives OAI provider is LYRASIS-hosted ArchivesSpace, the central catalogue OAI endpoint is Ex Libris Alma and now returns 403 to the public, and the timetable API is Eveoh MyTimetable behind SSO. The data in those systems is the university''s; the interfaces are not.'
examples:
- key_count: 20
  name: University of Amsterdam Get Dataset Example
  slug: university-of-amsterdam-get-dataset-example
- key_count: 2
  name: University of Amsterdam Sparql Query Example
  slug: university-of-amsterdam-sparql-query-example
finops:
- has_sources: true
  method: generated
  name: University of Amsterdam Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-amsterdam-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-amsterdam.png
json_schemas:
- name: AccessGroupCreateRequest
  property_count: 7
  slug: university-of-amsterdam-access-group-create-request
- name: AccessGroupResponse
  property_count: 12
  slug: university-of-amsterdam-access-group-response
- name: AccessGroupUpdateRequest
  property_count: 7
  slug: university-of-amsterdam-access-group-update-request
- name: ActiveUsersAnalyticsResponse
  property_count: 1
  slug: university-of-amsterdam-active-users-analytics-response
- name: AgentCard
  property_count: 18
  slug: university-of-amsterdam-agent-card
- name: AgentConfig
  property_count: 10
  slug: university-of-amsterdam-agent-config
- name: AgentCreateInfo
  property_count: 7
  slug: university-of-amsterdam-agent-create-info
- name: AgentMakePublicResponse
  property_count: 3
  slug: university-of-amsterdam-agent-make-public-response
- name: AgentResponse
  property_count: 17
  slug: university-of-amsterdam-agent-response
- name: ApplyGuardrailRequest
  property_count: 7
  slug: university-of-amsterdam-apply-guardrail-request
- name: ApplyGuardrailResponse
  property_count: 1
  slug: university-of-amsterdam-apply-guardrail-response
- name: AttachmentImpactResponse
  property_count: 6
  slug: university-of-amsterdam-attachment-impact-response
- name: AuditLogResponse
  property_count: 9
  slug: university-of-amsterdam-audit-log-response
- name: Body_audio_transcriptions_audio_transcriptions_post
  property_count: 1
  slug: university-of-amsterdam-body-audio-transcriptions-audio-transcriptions-post
- name: Body_audio_transcriptions_v1_audio_transcriptions_post
  property_count: 1
  slug: university-of-amsterdam-body-audio-transcriptions-v1-audio-transcriptions-post
- name: Body_convert_prompt_file_to_json_utils_dotprompt_json_converter_post
  property_count: 1
  slug: university-of-amsterdam-body-convert-prompt-file-to-json-utils-dotprompt-json-converter-post
- name: Body_create_file_files_post
  property_count: 6
  slug: university-of-amsterdam-body-create-file-files-post
- name: Body_create_file__provider__v1_files_post
  property_count: 6
  slug: university-of-amsterdam-body-create-file-provider-v1-files-post
- name: Body_create_file_v1_files_post
  property_count: 6
  slug: university-of-amsterdam-body-create-file-v1-files-post
- name: Body_image_edit_api_images_edits_post
  property_count: 4
  slug: university-of-amsterdam-body-image-edit-api-images-edits-post
- name: Body_image_edit_api_openai_deployments__model__images_edits_post
  property_count: 4
  slug: university-of-amsterdam-body-image-edit-api-openai-deployments-model-images-edits-post
- name: Body_image_edit_api_v1_images_edits_post
  property_count: 4
  slug: university-of-amsterdam-body-image-edit-api-v1-images-edits-post
- name: Body_test_model_connection_health_test_connection_post
  property_count: 3
  slug: university-of-amsterdam-body-test-model-connection-health-test-connection-post
- name: Body_upload_logo_upload_logo_post
  property_count: 1
  slug: university-of-amsterdam-body-upload-logo-upload-logo-post
- name: Body_video_create_character_v1_videos_characters_post
  property_count: 2
  slug: university-of-amsterdam-body-video-create-character-v1-videos-characters-post
- name: Body_video_create_character_videos_characters_post
  property_count: 2
  slug: university-of-amsterdam-body-video-create-character-videos-characters-post
- name: Body_video_generation_v1_videos_post
  property_count: 1
  slug: university-of-amsterdam-body-video-generation-v1-videos-post
- name: Body_video_generation_videos_post
  property_count: 1
  slug: university-of-amsterdam-body-video-generation-videos-post
- name: BudgetDeleteRequest
  property_count: 1
  slug: university-of-amsterdam-budget-delete-request
- name: BudgetNewRequest
  property_count: 9
  slug: university-of-amsterdam-budget-new-request
- name: BudgetRequest
  property_count: 1
  slug: university-of-amsterdam-budget-request
- name: BulkUpdateTeamKeysRequest
  property_count: 4
  slug: university-of-amsterdam-bulk-update-team-keys-request
- name: BulkUpdateUserResponse
  property_count: 4
  slug: university-of-amsterdam-bulk-update-user-response
- name: CachePingResponse
  property_count: 6
  slug: university-of-amsterdam-cache-ping-response
- name: CacheSettingsResponse
  property_count: 3
  slug: university-of-amsterdam-cache-settings-response
- name: CacheSettingsUpdateRequest
  property_count: 1
  slug: university-of-amsterdam-cache-settings-update-request
- name: CacheTestRequest
  property_count: 1
  slug: university-of-amsterdam-cache-test-request
- name: CacheTestResponse
  property_count: 3
  slug: university-of-amsterdam-cache-test-response
- name: CallbackLogsRequest
  property_count: 1
  slug: university-of-amsterdam-callback-logs-request
- name: CallbackLogsResponse
  property_count: 3
  slug: university-of-amsterdam-callback-logs-response
- name: CallbacksByType
  property_count: 3
  slug: university-of-amsterdam-callbacks-by-type
- name: ChatCompletionAssistantMessage
  property_count: 9
  slug: university-of-amsterdam-chat-completion-assistant-message
- name: ChatCompletionDeveloperMessage
  property_count: 4
  slug: university-of-amsterdam-chat-completion-developer-message
- name: ChatCompletionFunctionMessage
  property_count: 4
  slug: university-of-amsterdam-chat-completion-function-message
- name: ChatCompletionSystemMessage
  property_count: 4
  slug: university-of-amsterdam-chat-completion-system-message
- name: ChatCompletionToolMessage
  property_count: 3
  slug: university-of-amsterdam-chat-completion-tool-message
- name: ChatCompletionUserMessage
  property_count: 3
  slug: university-of-amsterdam-chat-completion-user-message
- name: ComplianceCheckRequest
  property_count: 5
  slug: university-of-amsterdam-compliance-check-request
- name: ComplianceResponse
  property_count: 3
  slug: university-of-amsterdam-compliance-response
- name: CoordinationRedisSettingsRequest
  property_count: 1
  slug: university-of-amsterdam-coordination-redis-settings-request
- name: CoordinationRedisSettingsResponse
  property_count: 3
  slug: university-of-amsterdam-coordination-redis-settings-response
- name: CoordinationRedisTestResponse
  property_count: 2
  slug: university-of-amsterdam-coordination-redis-test-response
- name: CostEstimateRequest
  property_count: 5
  slug: university-of-amsterdam-cost-estimate-request
- name: CostEstimateResponse
  property_count: 20
  slug: university-of-amsterdam-cost-estimate-response
- name: CreateCredentialItem
  property_count: 4
  slug: university-of-amsterdam-create-credential-item
- name: CreateJWTKeyMappingRequest
  property_count: 4
  slug: university-of-amsterdam-create-jwtkey-mapping-request
- name: CreateSearchToolRequest
  property_count: 1
  slug: university-of-amsterdam-create-search-tool-request
- name: CredentialItem
  property_count: 3
  slug: university-of-amsterdam-credential-item
- name: CustomerResponse
  property_count: 10
  slug: university-of-amsterdam-customer-response
- name: DefaultInternalUserParams
  property_count: 5
  slug: university-of-amsterdam-default-internal-user-params
- name: DefaultTeamSettingsResponse
  property_count: 2
  slug: university-of-amsterdam-default-team-settings-response
- name: DefaultTeamSSOParams
  property_count: 6
  slug: university-of-amsterdam-default-team-ssoparams
- name: DeleteCustomersResponse
  property_count: 2
  slug: university-of-amsterdam-delete-customers-response
- name: DeleteJWTKeyMappingRequest
  property_count: 1
  slug: university-of-amsterdam-delete-jwtkey-mapping-request
- name: DeleteProjectRequest
  property_count: 1
  slug: university-of-amsterdam-delete-project-request
- name: DeleteSkillResponse
  property_count: 2
  slug: university-of-amsterdam-delete-skill-response
- name: DistinctTagsResponse
  property_count: 1
  slug: university-of-amsterdam-distinct-tags-response
- name: EmailEventSettingsResponse
  property_count: 1
  slug: university-of-amsterdam-email-event-settings-response
- name: EmailEventSettingsUpdateRequest
  property_count: 1
  slug: university-of-amsterdam-email-event-settings-update-request
- name: FacetListResponse
  property_count: 3
  slug: university-of-amsterdam-facet-list-response
- name: FallbackCreateRequest
  property_count: 3
  slug: university-of-amsterdam-fallback-create-request
- name: FallbackDeleteResponse
  property_count: 3
  slug: university-of-amsterdam-fallback-delete-response
- name: FallbackGetResponse
  property_count: 3
  slug: university-of-amsterdam-fallback-get-response
- name: FallbackResponse
  property_count: 4
  slug: university-of-amsterdam-fallback-response
- name: GenerateKeyRequest
  property_count: 49
  slug: university-of-amsterdam-generate-key-request
- name: GenerateKeyResponse
  property_count: 54
  slug: university-of-amsterdam-generate-key-response
- name: GuardrailSubmissionItem
  property_count: 13
  slug: university-of-amsterdam-guardrail-submission-item
- name: IndexCreateRequest
  property_count: 3
  slug: university-of-amsterdam-index-create-request
- name: InternalUserSettingsResponse
  property_count: 2
  slug: university-of-amsterdam-internal-user-settings-response
- name: IPAddress
  property_count: 1
  slug: university-of-amsterdam-ipaddress
- name: JWTKeyMappingResponse
  property_count: 9
  slug: university-of-amsterdam-jwtkey-mapping-response
- name: ListPluginsResponse
  property_count: 2
  slug: university-of-amsterdam-list-plugins-response
- name: ListPromptsResponse
  property_count: 1
  slug: university-of-amsterdam-list-prompts-response
- name: ListSearchToolsResponse
  property_count: 1
  slug: university-of-amsterdam-list-search-tools-response
- name: ListSkillsResponse
  property_count: 3
  slug: university-of-amsterdam-list-skills-response
- name: LiteLLM_ManagedVectorStoreListResponse
  property_count: 5
  slug: university-of-amsterdam-lite-llm-managed-vector-store-list-response
- name: LiteLLM_ManagedVectorStore
  property_count: 11
  slug: university-of-amsterdam-lite-llm-managed-vector-store
- name: LiteLLM_MCPServerTable
  property_count: 55
  slug: university-of-amsterdam-lite-llm-mcpserver-table
- name: LiteLLM_MemoryRow
  property_count: 10
  slug: university-of-amsterdam-lite-llm-memory-row
- name: LiteLLM_OrganizationTableWithMembers
  property_count: 17
  slug: university-of-amsterdam-lite-llm-organization-table-with-members
- name: LiteLLM_ProjectTable
  property_count: 19
  slug: university-of-amsterdam-lite-llm-project-table
- name: LiteLLM_ProxyModelTable
  property_count: 9
  slug: university-of-amsterdam-lite-llm-proxy-model-table
- name: LiteLLM_SpendLogs
  property_count: 19
  slug: university-of-amsterdam-lite-llm-spend-logs
- name: LiteLLM_TeamTable
  property_count: 32
  slug: university-of-amsterdam-lite-llm-team-table
- name: LiteLLM_ToolTableRow
  property_count: 16
  slug: university-of-amsterdam-lite-llm-tool-table-row
- name: LiteLLM_VerificationToken
  property_count: 46
  slug: university-of-amsterdam-lite-llm-verification-token
- name: LiteLLMFineTuningJobCreate
  property_count: 8
  slug: university-of-amsterdam-lite-llmfine-tuning-job-create
- name: MakeAgentsPublicRequest
  property_count: 1
  slug: university-of-amsterdam-make-agents-public-request
- name: MCPOAuthUserCredentialStatus
  property_count: 5
  slug: university-of-amsterdam-mcpoauth-user-credential-status
- name: MCPPublicServer
  property_count: 8
  slug: university-of-amsterdam-mcppublic-server
- name: MCPSemanticFilterSettingsResponse
  property_count: 2
  slug: university-of-amsterdam-mcpsemantic-filter-settings-response
- name: MCPSemanticFilterSettings
  property_count: 4
  slug: university-of-amsterdam-mcpsemantic-filter-settings
- name: MCPUserCredentialListItem
  property_count: 7
  slug: university-of-amsterdam-mcpuser-credential-list-item
- name: MCPUserEnvVarsStatus
  property_count: 6
  slug: university-of-amsterdam-mcpuser-env-vars-status
- name: MemoryCreateRequest
  property_count: 5
  slug: university-of-amsterdam-memory-create-request
- name: MemoryDeleteResponse
  property_count: 2
  slug: university-of-amsterdam-memory-delete-response
- name: MemoryListResponse
  property_count: 2
  slug: university-of-amsterdam-memory-list-response
- name: MemoryUpdateRequest
  property_count: 4
  slug: university-of-amsterdam-memory-update-request
- name: ModelGroupInfoProxy
  property_count: 24
  slug: university-of-amsterdam-model-group-info-proxy
- name: NewCustomerRequest
  property_count: 16
  slug: university-of-amsterdam-new-customer-request
- name: NewMCPServerRequest
  property_count: 44
  slug: university-of-amsterdam-new-mcpserver-request
- name: NewModelGroupRequest
  property_count: 3
  slug: university-of-amsterdam-new-model-group-request
- name: NewModelGroupResponse
  property_count: 4
  slug: university-of-amsterdam-new-model-group-response
- name: NewOrganizationRequest
  property_count: 16
  slug: university-of-amsterdam-new-organization-request
- name: NewProjectRequest
  property_count: 22
  slug: university-of-amsterdam-new-project-request
- name: NewProjectResponse
  property_count: 19
  slug: university-of-amsterdam-new-project-response
- name: NewTeamRequest
  property_count: 41
  slug: university-of-amsterdam-new-team-request
- name: NewUserRequest
  property_count: 37
  slug: university-of-amsterdam-new-user-request
- name: NewUserResponse
  property_count: 58
  slug: university-of-amsterdam-new-user-response
- name: PaginatedAuditLogResponse
  property_count: 5
  slug: university-of-amsterdam-paginated-audit-log-response
- name: PassThroughEndpointResponse
  property_count: 1
  slug: university-of-amsterdam-pass-through-endpoint-response
- name: PassThroughGenericEndpoint
  property_count: 12
  slug: university-of-amsterdam-pass-through-generic-endpoint
- name: PatchAgentRequest
  property_count: 10
  slug: university-of-amsterdam-patch-agent-request
- name: PatchPromptRequest
  property_count: 2
  slug: university-of-amsterdam-patch-prompt-request
- name: PatchTeamRequest
  property_count: 35
  slug: university-of-amsterdam-patch-team-request
- name: PerUserAnalyticsResponse
  property_count: 5
  slug: university-of-amsterdam-per-user-analytics-response
- name: PolicyAttachmentCreateRequest
  property_count: 6
  slug: university-of-amsterdam-policy-attachment-create-request
- name: PolicyAttachmentDBResponse
  property_count: 11
  slug: university-of-amsterdam-policy-attachment-dbresponse
- name: PolicyCreateRequest
  property_count: 7
  slug: university-of-amsterdam-policy-create-request
- name: PolicyDBResponse
  property_count: 18
  slug: university-of-amsterdam-policy-dbresponse
- name: PolicyResolveRequest
  property_count: 4
  slug: university-of-amsterdam-policy-resolve-request
- name: PolicyResolveResponse
  property_count: 2
  slug: university-of-amsterdam-policy-resolve-response
- name: PolicyUpdateRequest
  property_count: 7
  slug: university-of-amsterdam-policy-update-request
- name: PromptInfoResponse
  property_count: 3
  slug: university-of-amsterdam-prompt-info-response
- name: Prompt
  property_count: 3
  slug: university-of-amsterdam-prompt
- name: ProviderBudgetResponse
  property_count: 1
  slug: university-of-amsterdam-provider-budget-response
- name: ProviderCreateInfo
  property_count: 5
  slug: university-of-amsterdam-provider-create-info
- name: PublicModelHubInfo
  property_count: 4
  slug: university-of-amsterdam-public-model-hub-info
- name: RawRequestTypedDict
  property_count: 4
  slug: university-of-amsterdam-raw-request-typed-dict
- name: RealtimeClientSecretResponse
  property_count: 3
  slug: university-of-amsterdam-realtime-client-secret-response
- name: RegenerateKeyRequest
  property_count: 52
  slug: university-of-amsterdam-regenerate-key-request
- name: RegisterGuardrailRequest
  property_count: 4
  slug: university-of-amsterdam-register-guardrail-request
- name: RegisterPluginRequest
  property_count: 10
  slug: university-of-amsterdam-register-plugin-request
- name: ResponseLiteLLM_ManagedVectorStore
  property_count: 1
  slug: university-of-amsterdam-response-lite-llm-managed-vector-store
- name: RouterFieldsResponse
  property_count: 2
  slug: university-of-amsterdam-router-fields-response
- name: RouterSettingsResponse
  property_count: 3
  slug: university-of-amsterdam-router-settings-response
- name: Run
  property_count: 17
  slug: university-of-amsterdam-run
- name: SCIMGroup
  property_count: 6
  slug: university-of-amsterdam-scimgroup
- name: SCIMListResponse
  property_count: 5
  slug: university-of-amsterdam-scimlist-response
- name: SCIMPatchOp
  property_count: 2
  slug: university-of-amsterdam-scimpatch-op
- name: SCIMServiceProviderConfig
  property_count: 9
  slug: university-of-amsterdam-scimservice-provider-config
- name: SCIMUser
  property_count: 10
  slug: university-of-amsterdam-scimuser
- name: Skill
  property_count: 7
  slug: university-of-amsterdam-skill
- name: SpendAnalyticsPaginatedResponse
  property_count: 2
  slug: university-of-amsterdam-spend-analytics-paginated-response
- name: SpendCalculateRequest
  property_count: 3
  slug: university-of-amsterdam-spend-calculate-request
- name: SSOConfig
  property_count: 20
  slug: university-of-amsterdam-ssoconfig
- name: SSOSettingsResponse
  property_count: 3
  slug: university-of-amsterdam-ssosettings-response
- name: TagNewRequest
  property_count: 12
  slug: university-of-amsterdam-tag-new-request
- name: TagSummaryResponse
  property_count: 1
  slug: university-of-amsterdam-tag-summary-response
- name: TagUpdateRequest
  property_count: 12
  slug: university-of-amsterdam-tag-update-request
- name: TeamAddMemberResponse
  property_count: 34
  slug: university-of-amsterdam-team-add-member-response
- name: TestCustomCodeGuardrailRequest
  property_count: 4
  slug: university-of-amsterdam-test-custom-code-guardrail-request
- name: TestPoliciesAndGuardrailsRequest
  property_count: 6
  slug: university-of-amsterdam-test-policies-and-guardrails-request
- name: TestPromptRequest
  property_count: 3
  slug: university-of-amsterdam-test-prompt-request
- name: TestSearchToolConnectionRequest
  property_count: 1
  slug: university-of-amsterdam-test-search-tool-connection-request
- name: TokenCountDetailsResponse
  property_count: 2
  slug: university-of-amsterdam-token-count-details-response
- name: TokenCountRequest
  property_count: 6
  slug: university-of-amsterdam-token-count-request
- name: TokenCountResponse
  property_count: 8
  slug: university-of-amsterdam-token-count-response
- name: ToolPolicyOptionsResponse
  property_count: 2
  slug: university-of-amsterdam-tool-policy-options-response
- name: ToolPolicyUpdateRequest
  property_count: 6
  slug: university-of-amsterdam-tool-policy-update-request
- name: ToolPolicyUpdateResponse
  property_count: 6
  slug: university-of-amsterdam-tool-policy-update-response
- name: ToolSpendResponse
  property_count: 4
  slug: university-of-amsterdam-tool-spend-response
- name: ToolUsageLogsResponse
  property_count: 4
  slug: university-of-amsterdam-tool-usage-logs-response
- name: TransformRequestBody
  property_count: 2
  slug: university-of-amsterdam-transform-request-body
- name: UiDiscoveryEndpoints
  property_count: 8
  slug: university-of-amsterdam-ui-discovery-endpoints
- name: UISettingsResponse
  property_count: 2
  slug: university-of-amsterdam-uisettings-response
- name: UIThemeConfig
  property_count: 2
  slug: university-of-amsterdam-uitheme-config
- name: UIThemeSettingsResponse
  property_count: 2
  slug: university-of-amsterdam-uitheme-settings-response
- name: UnblockUsersResponse
  property_count: 1
  slug: university-of-amsterdam-unblock-users-response
- name: UpdateCustomerRequest
  property_count: 8
  slug: university-of-amsterdam-update-customer-request
- name: updateDeployment
  property_count: 4
  slug: university-of-amsterdam-update-deployment
- name: UpdateJWTKeyMappingRequest
  property_count: 4
  slug: university-of-amsterdam-update-jwtkey-mapping-request
- name: UpdateKeyRequest
  property_count: 47
  slug: university-of-amsterdam-update-key-request
- name: UpdateMCPServerRequest
  property_count: 41
  slug: university-of-amsterdam-update-mcpserver-request
- name: UpdateProjectRequest
  property_count: 22
  slug: university-of-amsterdam-update-project-request
- name: UpdateSearchToolRequest
  property_count: 1
  slug: university-of-amsterdam-update-search-tool-request
- name: UpdateTeamRequest
  property_count: 35
  slug: university-of-amsterdam-update-team-request
- name: UpdateUserRequest
  property_count: 33
  slug: university-of-amsterdam-update-user-request
- name: UsageAIChatRequest
  property_count: 2
  slug: university-of-amsterdam-usage-aichat-request
- name: UsageDetailResponse
  property_count: 12
  slug: university-of-amsterdam-usage-detail-response
- name: UsageOverviewResponse
  property_count: 5
  slug: university-of-amsterdam-usage-overview-response
- name: UserInfoV2Response
  property_count: 14
  slug: university-of-amsterdam-user-info-v2-response
- name: UserListResponse
  property_count: 5
  slug: university-of-amsterdam-user-list-response
- name: VectorStoreDeleteRequest
  property_count: 1
  slug: university-of-amsterdam-vector-store-delete-request
- name: VectorStoreInfoRequest
  property_count: 1
  slug: university-of-amsterdam-vector-store-info-request
- name: VectorStoreUpdateRequest
  property_count: 5
  slug: university-of-amsterdam-vector-store-update-request
- name: WorkflowEventCreateRequest
  property_count: 3
  slug: university-of-amsterdam-workflow-event-create-request
- name: WorkflowMessageCreateRequest
  property_count: 3
  slug: university-of-amsterdam-workflow-message-create-request
- name: WorkflowRunCreateRequest
  property_count: 3
  slug: university-of-amsterdam-workflow-run-create-request
- name: WorkflowRunUpdateRequest
  property_count: 3
  slug: university-of-amsterdam-workflow-run-update-request
jsonld:
- class_count: 15
  name: University Of Amsterdam Context
  property_count: 14
  slug: university-of-amsterdam-context
layout: provider
modified: '2026-08-19'
name: University of Amsterdam
nav: Providers
network: true
overview: 'University of Amsterdam publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 122 APIs, including A2a API, A2a Registration API, access group management API, and 119 more. Tagged areas include University, Higher Education, Education, Public Research University, and Netherlands.


  The University of Amsterdam catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  University of Amsterdam''s developer surface includes documentation, support, engineering blog, authentication, and 41 more developer resources.'
plans:
- name: University of Amsterdam Plans Pricing
  plan_count: 2
  slug: university-of-amsterdam-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 1
  name: University of Amsterdam Rate Limits
  slug: university-of-amsterdam-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: University of Amsterdam API Rules
  rule_count: 59
  severity_counts:
    error: 39
    hint: 0
    info: 4
    warn: 16
  slug: university-of-amsterdam-rules
score:
  band: developing
  composite: 50.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.32
      facet: regulatory
      mean: 18.4
      score: 20.5
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 47.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.59
  coverage:
    artifact_dirs: 38
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 35.6
    contract_quality: 79.2
    developer_ergonomics: 41.2
    discoverability: 67.9
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 50.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 114
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/university-of-amsterdam/university-of-amsterdam-2026-08-17T083414.png
security:
- kind: authentication
  name: University of Amsterdam Authentication
  slug: university-of-amsterdam-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: University of Amsterdam Domain Security
  slug: university-of-amsterdam-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: university-of-amsterdam-budget-spend-tracking
  slug: university-of-amsterdam-budget-spend-tracking
  url: https://artifacts.apis.io/university-of-amsterdam/skills/university-of-amsterdam-budget-spend-tracking.md
- name: university-of-amsterdam-create-and-fetch-end-user
  slug: university-of-amsterdam-create-and-fetch-end-user
  url: https://artifacts.apis.io/university-of-amsterdam/skills/university-of-amsterdam-create-and-fetch-end-user.md
- name: university-of-amsterdam-organization-management-workflow
  slug: university-of-amsterdam-organization-management-workflow
  url: https://artifacts.apis.io/university-of-amsterdam/skills/university-of-amsterdam-organization-management-workflow.md
- name: university-of-amsterdam-project-create-and-info
  slug: university-of-amsterdam-project-create-and-info
  url: https://artifacts.apis.io/university-of-amsterdam/skills/university-of-amsterdam-project-create-and-info.md
- name: university-of-amsterdam-tag-management-create-and-list
  slug: university-of-amsterdam-tag-management-create-and-list
  url: https://artifacts.apis.io/university-of-amsterdam/skills/university-of-amsterdam-tag-management-create-and-list.md
slug: university-of-amsterdam
tags:
- University
- Higher Education
- Education
- Public Research University
- Netherlands
- Europe
- LERU
- Open Data
- Linked Data
- Library
- Research Data
- Research Repository
- Course Catalog
- Identity Federation
- OAI-PMH
- Artificial Intelligence
website: https://www.uva.nl/en
---
