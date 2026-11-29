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
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Cloudflare AI Gateway Agentic Access
  operation_count: 8
  slug: cloudflare-ai-gateway-agentic-access
  summary_line: 8 operations · 5 acting
api_count: 1
apis:
- description: The AI Gateway proxy endpoint accepts requests in each provider's native API format and forwards them through Cloudflare's edge with analytics, caching, retries, rate limiting, fallback, and guardrail
  name: Cloudflare AI Gateway Proxy
  slug: cloudflare-ai-gateway-proxy
- description: Unified REST API launched May 21, 2026 that lets developers call any supported model through a single endpoint instead of formatting requests for each provider individually. Sits alongside the provide
  name: Cloudflare AI Gateway Unified REST API
  slug: cloudflare-ai-gateway-unified-api
- description: The Cloudflare API surface for managing AI Gateway resources — creating gateways, listing them, retrieving request logs, and configuring caching, rate limiting, and authentication. Exposed under the s
  name: Cloudflare AI Gateway Management API
  slug: cloudflare-ai-gateway-management-api
- description: Cloudflare-hosted remote MCP server that exposes AI Gateway control-plane operations to MCP-compatible AI agents.
  name: AI Gateway MCP Server
  slug: ai-gateway-mcp
- baseURL: https://gateway.ai.cloudflare.com
  baseurl_source: declared
  description: The Gateways API from Cloudflare AI Gateway — 2 operation(s) for gateways.
  name: Cloudflare AI Gateway Gateways API
  slug: cloudflare-ai-gateway-gateways-api
- baseURL: https://gateway.ai.cloudflare.com
  baseurl_source: declared
  description: The Logs API from Cloudflare AI Gateway — 1 operation(s) for logs.
  name: Cloudflare AI Gateway Logs API
  slug: cloudflare-ai-gateway-logs-api
- baseURL: https://gateway.ai.cloudflare.com
  baseurl_source: declared
  description: The Proxy API from Cloudflare AI Gateway — 2 operation(s) for proxy.
  name: Cloudflare AI Gateway Proxy API
  slug: cloudflare-ai-gateway-proxy-api
artifact_total: 42
collections:
- collection_type: open
  name: Cloudflare AI Gateway Gateways API
  slug: open-cloudflare-ai-gateway-gateways-api
- collection_type: open
  name: Cloudflare AI Gateway Gateways Logs API
  slug: open-cloudflare-ai-gateway-logs-api
- collection_type: open
  name: Cloudflare AI Gateway Gateways Proxy API
  slug: open-cloudflare-ai-gateway-proxy-api
- collection_type: open
  name: Cloudflare AI Gateway API
  slug: open-cloudflare-ai-gateway
common:
- group: operate
  href: https://artifacts.apis.io/cloudflare-ai-gateway/rate-limits/cloudflare-ai-gateway-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloudflare-ai-gateway-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cloudflare-ai-gateway/finops/cloudflare-ai-gateway-finops.yml
  title: ''
  type: FinOps
  url: finops/cloudflare-ai-gateway-finops.yml
- group: commercial
  href: https://artifacts.apis.io/cloudflare-ai-gateway/plans/cloudflare-ai-gateway-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudflare-ai-gateway-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.cloudflare.com/
- group: agent
  href: https://artifacts.apis.io/cloudflare-ai-gateway/agentic-access/cloudflare-ai-gateway-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cloudflare-ai-gateway-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cloudflare-ai-gateway/security/cloudflare-ai-gateway-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cloudflare-ai-gateway-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cloudflare-ai-gateway/security/cloudflare-ai-gateway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudflare-ai-gateway-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cloudflare-ai-gateway/authentication/cloudflare-ai-gateway-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudflare-ai-gateway-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://developers.cloudflare.com/ai-gateway/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.cloudflare.com/ai-gateway/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.cloudflare.com/ai-gateway/get-started/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.cloudflare.com/ai-gateway/usage/providers/
- group: auth
  title: ''
  type: Authentication
  url: https://developers.cloudflare.com/fundamentals/api/get-started/create-token/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.cloudflare.com/changelog/
- group: company
  title: ''
  type: Blog
  url: https://blog.cloudflare.com/
- group: start
  title: ''
  type: Signup
  url: https://dash.cloudflare.com/sign-up
- group: start
  title: ''
  type: Console
  url: https://dash.cloudflare.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cloudflare.com/plans/
- group: build
  title: ''
  type: SDKs
  url: https://github.com/cloudflare/cloudflare-typescript
- group: build
  title: ''
  type: SDKs
  url: https://github.com/cloudflare/cloudflare-python
- group: build
  title: ''
  type: SDKs
  url: https://github.com/cloudflare/cloudflare-go
- group: build
  title: ''
  type: CLI
  url: https://developers.cloudflare.com/workers/wrangler/
- group: agent
  title: ''
  type: MCPServer
  url: https://ai-gateway.mcp.cloudflare.com/mcp
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cloudflare
- group: operate
  title: ''
  type: StatusPage
  url: https://www.cloudflarestatus.com/
- group: operate
  title: ''
  type: Support
  url: https://support.cloudflare.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.cloudflare.com/llms.txt
created: '2026-05-23'
description: Cloudflare AI Gateway is a managed LLM proxy that sits in front of 23+ AI providers (OpenAI, Anthropic, Google AI Studio, Google Vertex AI, Amazon Bedrock, Azure OpenAI, Workers AI, Mistral, Cohere, Groq, DeepSeek, Cerebras, xAI, Perplexity, Replicate, HuggingFace, OpenRouter, ElevenLabs, Deepgram, Cartesia, Ideogram, Fal AI, Baseten, Parallel) and provides analytics, request and error logging, response caching, rate limiting, request retries, model fallback, guardrails, and evaluations. A unified REST API launched May 21, 2026 lets developers call any model through a single endpoint. The gateway integrates with Workers AI, the Secrets Store, and Cloudflare CASB's Claude Compliance API support. This is a standalone product profile; the broader Cloudflare provider profile lives at github.com/api-evangelist/cloudflare.
features:
- description: OpenAI, Anthropic, Google AI Studio, Google Vertex AI, Amazon Bedrock, Azure OpenAI, Workers AI, Mistral, Cohere, Groq, DeepSeek, Cerebras, xAI, Perplexity, Replicate, HuggingFace, OpenRouter, ElevenLabs, Deepgram, Cartesia, Ideogram, Fal AI, Baseten, Parallel.
  name: 23+ Provider Coverage
- description: Single endpoint that can call any supported model (launched May 21, 2026), alongside provider-native pass-through mode.
  name: Unified REST API
- description: Per-request analytics for tokens, cost, latency, and error rates with full request and response logging.
  name: Analytics and Logging
- description: Cache LLM responses at Cloudflare's edge to cut latency and provider spend.
  name: Edge Caching
- description: Enforce request and token rate limits per gateway, per application.
  name: Rate Limiting
- description: Automatically retry failing calls and fall back to alternate models or providers.
  name: Retries and Model Fallback
- description: Apply guardrails to prompts and responses and run evaluations against captured traffic.
  name: Guardrails and Evaluations
- description: Bring your own provider keys per gateway or route spend through Cloudflare's Unified Billing.
  name: BYOK and Unified Billing
- description: Native integration with Cloudflare Workers AI models via the cf-aig-gateway-id header.
  name: Workers AI Integration
- description: Provider keys can be sourced from Cloudflare's Secrets Store rather than embedded in client code.
  name: Secrets Store Integration
finops:
- has_sources: true
  method: derived
  name: Cloudflare AI Gateway Finops
  primary_unit: user
  service_category: ''
  slug: cloudflare-ai-gateway-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cloudflare-ai-gateway.png
integrations:
- description: First-class integration with Cloudflare Workers AI inference catalog.
  name: Workers AI
- description: Call AI Gateway directly from Workers using AI bindings configured in wrangler.jsonc.
  name: Cloudflare Workers
- description: Store and rotate provider API keys without redeploying.
  name: Cloudflare Secrets Store
- description: CASB support for Anthropic's Claude Compliance API announced May 2026.
  name: Cloudflare CASB - Claude Compliance API
- description: Partnership offering announced May 19, 2026 that runs Anthropic-managed Claude agents on Cloudflare with AI Gateway in the path.
  name: Claude Managed Agents on Cloudflare
- description: Remote MCP server at ai-gateway.mcp.cloudflare.com/mcp for AI agent access to AI Gateway control plane.
  name: MCP Server
layout: provider
mcp_servers:
- description: ''
  name: Cloudflare AI Gateway MCP Server
  slug: mcp
modified: '2026-05-23'
name: Cloudflare AI Gateway
nav: Providers
network: true
overview: 'Cloudflare AI Gateway publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Gateways API, Logs API, Proxy API, and 4 more. Tagged areas include AI Gateway, LLM, Observability, Caching, and Rate Limiting.


  The Cloudflare AI Gateway catalog on APIs.io includes 1 Spectral governance ruleset.


  Cloudflare AI Gateway''s developer surface includes authentication, developer portal, documentation, getting-started guide, API reference, changelog, engineering blog, and 20 more developer resources.'
plans:
- name: Cloudflare AI Gateway Plans Pricing
  plan_count: 10
  slug: cloudflare-ai-gateway-plans-pricing
- name: Cloudflare AI Gateway Price Estimates
  plan_count: 0
  slug: cloudflare-ai-gateway-price-estimates
random_paper: 23
rate_limits:
- limit_count: 2
  name: Cloudflare AI Gateway Rate Limits
  slug: cloudflare-ai-gateway-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Cloudflare AI Gateway API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: cloudflare-ai-gateway-rules
score:
  band: strong
  composite: 55.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 15.1
      score: 16.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.99
  coverage:
    artifact_dirs: 22
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 13.6
    contract_quality: 52.7
    developer_ergonomics: 88.1
    discoverability: 66.7
    operational_transparency: 47.6
  previous_composite: 55.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cloudflare-ai-gateway/cloudflare-ai-gateway-2026-06-20T174550.png
security:
- kind: authentication
  name: Cloudflare AI Gateway Authentication
  slug: cloudflare-ai-gateway-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Cloudflare AI Gateway Domain Security
  slug: cloudflare-ai-gateway-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cloudflare AI Gateway Vulnerability Disclosure
  slug: cloudflare-ai-gateway-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: cloudflare-ai-gateway
tags:
- AI Gateway
- LLM
- Observability
- Caching
- Rate Limiting
- Workers AI
- Cloudflare
use_cases:
- description: Capture per-request tokens, latency, and cost across every provider in one place.
  name: Observe LLM Traffic
- description: Cache repeated responses at the edge and rate limit runaway workloads.
  name: Cut LLM Costs
- description: Configure retries and model fallback so a single provider outage does not take down the app.
  name: Fail Over Between Providers
- description: Apply guardrails and run evaluations against production AI traffic.
  name: Govern Prompts and Responses
- description: Use a single REST endpoint to address any supported model from any provider.
  name: Unify Multi-Provider Access
website: https://www.cloudflare.com/
---
