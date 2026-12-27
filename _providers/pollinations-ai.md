---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  - sandbox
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
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 57
  human_in_the_loop: 2
  name: Pollinations.ai Agentic Access
  operation_count: 117
  slug: pollinations-ai-agentic-access
  summary_line: 117 operations · 57 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://gen.pollinations.ai
  baseurl_source: declared
  description: Self-service endpoints for the authenticated user. Endpoints require authentication (API key or session) unless their schema says otherwise. API keys need the relevant `account:<scope>` permission. Ba
  name: Pollinations.ai Account API
  slug: pollinations-ai-account-api
- baseURL: https://gen.pollinations.ai
  baseurl_source: declared
  description: Text-to-speech, music generation, and audio transcription. | Endpoint | Description | |----------|-------------| | `GET /audio/{text}` | Simple URL-based TTS or music generation | | `POST /v1/audio/sp
  name: Pollinations.ai Audio API
  slug: pollinations-ai-audio-api
- baseURL: https://gen.pollinations.ai
  baseurl_source: declared
  description: Create, inspect, update, and remove managed agents owned by the authenticated account.
  name: Pollinations.ai Community Agents API
  slug: pollinations-ai-community-agents-api
- baseURL: https://gen.pollinations.ai
  baseurl_source: declared
  description: Register, test, update, and remove community models owned by the authenticated account.
  name: Pollinations.ai Community Models API
  slug: pollinations-ai-community-models-api
- baseURL: https://gen.pollinations.ai
  baseurl_source: declared
  description: Generate vector embeddings with an OpenAI-compatible response format. | Endpoint | Description | |----------|-------------| | `POST /v1/embeddings` | OpenAI-compatible embeddings endpoint | | `GET /em
  name: Pollinations.ai Embeddings API
  slug: pollinations-ai-embeddings-api
- baseURL: https://gen.pollinations.ai
  baseurl_source: declared
  description: Generate images from text prompts via a simple GET request. Returns JPEG, PNG, or SVG depending on the selected model. ``` https://gen.pollinations.ai/image/a%20cat%20in%20space?model=black-forest-lab
  name: Pollinations.ai Image API
  slug: pollinations-ai-image-api
- baseURL: https://gen.pollinations.ai
  baseurl_source: declared
  description: 'Long image, video, audio and 3D generations don''t need to hold a connection open. Add `Prefer: respond-async` to a normal media request: an uncached request returns `202 Accepted` right away with a jo'
  name: Pollinations.ai Jobs API
  slug: pollinations-ai-jobs-api
- baseURL: https://media.pollinations.ai
  baseurl_source: declared
  description: The media.pollinations.ai API from Pollinations.ai, for media.pollinations.ai.
  name: Pollinations.ai Media.pollinations.ai API
  slug: pollinations-ai-media-pollinations-ai-api
- baseURL: https://gen.pollinations.ai
  baseurl_source: declared
  description: 'Upload images, audio, and video and get back an id and URL. By default, each upload gets a new random id. Base URL: https://media.pollinations.ai Stored image, video, audio, and 3D files are linked th'
  name: Pollinations.ai Media Storage API
  slug: pollinations-ai-media-storage-api
- baseURL: https://gen.pollinations.ai
  baseurl_source: declared
  description: Discover available models with pricing, capabilities, and metadata. No authentication required. | Endpoint | Returns | |----------|---------| | `GET /models` | All models with pricing, capabilities, a
  name: Pollinations.ai Models API
  slug: pollinations-ai-models-api
- baseURL: https://gen.pollinations.ai
  baseurl_source: declared
  description: Public quest catalog and available rewards.
  name: Pollinations.ai Quests API
  slug: pollinations-ai-quests-api
- baseURL: https://gen.pollinations.ai
  baseurl_source: declared
  description: OpenAI-compatible Realtime WebSocket for voice, multimodal, and transcription sessions. | Endpoint | Description | |----------|-------------| | `GET /realtime` | Pollinations Realtime session (`model=
  name: Pollinations.ai Realtime API
  slug: pollinations-ai-realtime-api
- baseURL: https://gen.pollinations.ai
  baseurl_source: declared
  description: '- **Protect a request.** Add `safe` to check the prompt before the model runs. Bedrock Guardrails can block the prompt or replace personal data. - **Score text.** Call [`POST /v1/moderations`](https:/'
  name: Pollinations.ai Safety API
  slug: pollinations-ai-safety-api
- baseURL: https://gen.pollinations.ai
  baseurl_source: declared
  description: Pollinations runs E2B's sandbox API with the rules noted on each endpoint. Request and response fields are in [E2B's API reference](https://docs.e2b.dev/api-reference/sandboxes/create-sandbox-v2). **B
  name: Pollinations.ai Sandboxes API
  slug: pollinations-ai-sandboxes-api-api
- baseURL: https://gen.pollinations.ai
  baseurl_source: declared
  description: Generate text using OpenAI-compatible Chat Completions and stateless Responses APIs. Use an OpenAI SDK by changing its base URL. | Endpoint | Best for | |----------|----------| | `POST /v1/chat/comple
  name: Pollinations.ai Text API
  slug: pollinations-ai-text-api
- baseURL: https://gen.pollinations.ai
  baseurl_source: declared
  description: Generate videos from text prompts or reference images. Returns MP4. ``` https://gen.pollinations.ai/video/sunset%20timelapse?model=google/veo-3.1-fast&duration=4 ``` **Available models:** google/veo-3
  name: Pollinations.ai Video API
  slug: pollinations-ai-video-api
- baseURL: https://gen.pollinations.ai
  baseurl_source: declared
  description: Buy a prepaid API key with USDC on Base, without creating a Pollinations account. Choose any amount from $0.01 to $10,000 in cents; the key gets a budget of the same amount. 1. `GET https://enter.poll
  name: Pollinations.ai x402 Prepaid Keys API
  slug: pollinations-ai-x402-prepaid-keys-api
- baseURL: https://gen.pollinations.ai
  baseurl_source: declared
  description: Generate 3D models from text prompts and images via a simple GET request. Returns glTF Binary in GLB format by default. Depending on the model, certain models ignore text inputs. Any text prompt passe
  name: Pollinations.ai 3 D API
  slug: pollinations-ai-3-d-api
artifact_total: 38
common:
- group: agent
  href: https://artifacts.apis.io/pollinations-ai/agentic-access/pollinations-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pollinations-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pollinations-ai/rate-limits/pollinations-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pollinations-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pollinations-ai/plans/pollinations-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pollinations-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pollinations-ai/rules/pollinations-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/pollinations-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/pollinations-ai/json-ld/pollinations-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pollinations-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/pollinations-ai/vocabulary/pollinations-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pollinations-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pollinations-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pollinations-ai/data-model/pollinations-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pollinations-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/pollinations-ai/components/pollinations-ai-components.yml
  title: ''
  type: Components
  url: components/pollinations-ai-components.yml
- group: build
  href: https://artifacts.apis.io/pollinations-ai/cli/pollinations-ai-cli.yml
  title: ''
  type: CLI
  url: cli/pollinations-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/pollinations-ai/conventions/pollinations-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pollinations-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/pollinations-ai/conventions/pollinations-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pollinations-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/pollinations-ai/sandbox/pollinations-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pollinations-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/pollinations-ai/security/pollinations-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/pollinations-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pollinations-ai/scopes/pollinations-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pollinations-ai-scopes.yml
- group: operate
  href: https://artifacts.apis.io/pollinations-ai/lifecycle/pollinations-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/pollinations-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pollinations-ai/lifecycle/pollinations-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pollinations-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pollinations-ai/errors/pollinations-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/pollinations-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/pollinations-ai/errors/pollinations-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pollinations-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pollinations-ai/conformance/pollinations-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pollinations-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/pollinations-ai/overlays/pollinations-ai-mcp-tools-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pollinations-ai-mcp-tools-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/pollinations-ai/llms/pollinations-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pollinations-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/pollinations-ai/mcp/pollinations-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pollinations-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pollinations-ai/mcp/pollinations-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pollinations-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/pollinations-ai/well-known/pollinations-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pollinations-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/pollinations-ai/well-known/pollinations-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pollinations-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/pollinations-ai/hosts/pollinations-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pollinations-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/pollinations-ai/integrations/pollinations-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pollinations-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pollinations-ai/vendors/pollinations-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pollinations-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/pollinations-ai/packages/pollinations-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/pollinations-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/pollinations-ai/packages/pollinations-ai-packages.yml
  title: ''
  type: Packages
  url: packages/pollinations-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/pollinations-ai/authentication/pollinations-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pollinations-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://pollinations.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://gen.pollinations.ai/docs
- group: docs
  title: ''
  type: Documentation
  url: https://gen.pollinations.ai/llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://gen.pollinations.ai/docs/tag/quick-start
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pollinations
- group: start
  title: ''
  type: Login
  url: https://enter.pollinations.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pollinations.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pollinations.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pollinations-ai
- group: auth
  href: https://artifacts.apis.io/pollinations-ai/security/pollinations-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pollinations-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pollinations-ai/security/pollinations-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pollinations-ai-domain-security.yml
created: '2026-12-24'
description: Pollinations.ai is an open-source generative AI platform offering one OpenAI-compatible API for image, text, video, audio, 3D, realtime and embedding models, plus agents, a CLI and an MCP server, billed pay as you go through its Pollen balance. The hosted service at gen.pollinations.ai is operated by Myceli.AI OÜ, registered in Estonia. This record was harvested from the MCP registry under the entry name "Ask Jev", whose website pointed to pollinations.ai.
image: https://pollinations.ai/og-image.png
json_schemas:
- name: CompletionUsage
  property_count: 9
  slug: pollinations-ai-completion-usage
- name: CreateEmbeddingRequest
  property_count: 6
  slug: pollinations-ai-create-embedding-request
- name: CreateImageRequest
  property_count: 20
  slug: pollinations-ai-create-image-request
- name: CreateMessageRequest
  property_count: 12
  slug: pollinations-ai-create-message-request
- name: CreateResponseResponse
  property_count: 7
  slug: pollinations-ai-create-response-response
- name: MediaChatCompletion
  property_count: 8
  slug: pollinations-ai-media-chat-completion
jsonld:
- class_count: 20
  name: Pollinations Ai Context
  property_count: 78
  slug: pollinations-ai-context
layout: provider
mcp_servers:
- description: Pollinations (Myceli.AI OÜ) runs a family of hosted, remote MCP servers on gen.pollinations.ai, all marked alpha in its live catalog (GET https://gen.pollinations.ai/mcp). This catalog record was harv
  name: Pollinations MCP servers
  slug: pollinations-mcp-servers
modified: '2026-12-24'
name: Pollinations.ai
nav: Providers
network: true
overview: 'Pollinations.ai publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Account API, Audio API, Community Agents API, and 15 more. Tagged areas include Company, Artificial Intelligence, Generative AI, Image Generation, and Text Generation.


  The Pollinations.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pollinations.ai''s developer surface includes CLI, sandbox, authentication, API reference, documentation, getting-started guide, and 37 more developer resources.'
plans:
- name: Pollinations.ai Plans Pricing
  plan_count: 2
  slug: pollinations-ai-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 8
  name: Pollinations.ai Rate Limits
  slug: pollinations-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Pollinations.ai API Rules
  rule_count: 57
  severity_counts:
    error: 36
    hint: 0
    info: 3
    warn: 18
  slug: pollinations-ai-rules
scopes:
- name: Pollinations.ai Scopes
  scope_count: 4
  slug: pollinations-ai-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 62.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 17.9
      score: 37.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.18
  coverage:
    artifact_dirs: 31
    catalog_earned: 79.2
    catalog_earned_first_party: 20.0
    catalog_gap: 35.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 75.4
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 50.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 18
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Pollinations.ai Authentication
  slug: pollinations-ai-authentication
  summary_line: http/apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Pollinations.ai Domain Security
  slug: pollinations-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pollinations.ai Vulnerability Disclosure
  slug: pollinations-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: pollinations-ai-ask-jev-decision
  slug: pollinations-ai-ask-jev-decision
  url: https://artifacts.apis.io/pollinations-ai/skills/pollinations-ai-ask-jev-decision.md
- name: pollinations-ai-chat-completion
  slug: pollinations-ai-chat-completion
  url: https://artifacts.apis.io/pollinations-ai/skills/pollinations-ai-chat-completion.md
- name: pollinations-ai-check-balance-and-usage
  slug: pollinations-ai-check-balance-and-usage
  url: https://artifacts.apis.io/pollinations-ai/skills/pollinations-ai-check-balance-and-usage.md
- name: pollinations-ai-generate-an-image
  slug: pollinations-ai-generate-an-image
  url: https://artifacts.apis.io/pollinations-ai/skills/pollinations-ai-generate-an-image.md
slug: pollinations-ai
tags:
- Company
- Artificial Intelligence
- Generative AI
- Image Generation
- Text Generation
- Audio
- Video
- Open Source
- MCP
website: https://pollinations.ai/
---
