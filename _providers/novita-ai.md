---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: near-conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: half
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
  score: 48.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Novita AI Agentic Access
  operation_count: 4
  slug: novita-ai-agentic-access
  summary_line: 4 operations · 3 acting
api_count: 1
apis:
- description: On-demand GPU instance management and templates plus serverless GPU endpoints. Create, start, stop, and delete instances; list products and templates; query usage-based and fixed-term billing.
  name: Novita AI GPU API
  slug: gpu
- baseURL: https://api.novita.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Openai API from Novita AI — 4 operation(s) for openai.
  name: Novita AI Openai API
  phrasing_intents:
  - id: getOpenaiV1Models
    intent: List OpenAI-compatible models
    question: Which OpenAI-compatible models can I call through Novita?
  - id: postOpenaiV1ChatCompletions
    intent: Get a chat completion
    question: How do I send a chat message and get a reply back?
  - id: postOpenaiV1Completions
    intent: Get a text completion
    question: Can I get a plain text completion instead of a chat reply?
  - id: postOpenaiV1Embeddings
    intent: Create text embeddings
    question: How do I turn a sentence into vector embeddings?
  phrasing_ops: 4
  slug: novita-ai-openai-api
artifact_total: 14
asyncapis:
- description: 'AsyncAPI 2.6 description of the asynchronous surfaces of the Novita AI platform: 1. **Server-Sent Events (SSE) streaming** for OpenAI-compatible chat completions (`POST /openai/v1/chat/completions` wi'
  name: Novita AI Streaming & Webhook API
  slug: novita-ai-asyncapi
collections:
- collection_type: open
  name: Novita Openai API
  slug: open-novita-ai-openai-api
- collection_type: open
  name: Novita API
  slug: open-novita-ai
common:
- group: other
  href: https://artifacts.apis.io/novita-ai/capabilities/novita-ai-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/novita-ai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/novita-ai/a2a/novita-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/novita-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/novita-ai/agentic-access/novita-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/novita-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/novita-ai/security/novita-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/novita-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://novita.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://novita.ai/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://novita.ai/docs/api-reference/api-reference-overview
- group: docs
  title: ''
  type: Guides
  url: https://novita.ai/docs/guides/introduction
- group: commercial
  title: ''
  type: Pricing
  url: https://novita.ai/pricing
- group: start
  title: ''
  type: Signup
  url: https://novita.ai/
- group: company
  title: ''
  type: Blog
  url: https://novita.ai/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.novita.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://novita.ai/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://novita.ai/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/novitalabs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/novita-ai-labs
- group: company
  title: ''
  type: Twitter
  url: https://x.com/novitalabs
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/Mqx7nWYzDF
- group: agent
  title: ''
  type: LlmsText
  url: https://novita.ai/llms.txt
- group: build
  title: ''
  type: SDKs
  url: https://github.com/novitalabs/python-sdk
- group: build
  title: ''
  type: SDKs
  url: https://github.com/novitalabs/javascript-sdk
- group: build
  title: ''
  type: SDKs
  url: https://github.com/novitalabs/golang-sdk
- group: build
  title: ''
  type: SDKs
  url: https://github.com/novitalabs/langchain-novita
- group: build
  title: ''
  type: CLI
  url: https://github.com/novitalabs/novita-cli
- group: agent
  title: ''
  type: MCPServer
  url: https://github.com/novitalabs/novita-mcp-server
- group: commercial
  href: https://artifacts.apis.io/novita-ai/plans/novita-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/novita-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/novita-ai/rate-limits/novita-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/novita-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/novita-ai/finops/novita-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/novita-ai-finops.yml
- group: operate
  title: ''
  type: Support
  url: mailto:support@novita.ai
- group: commercial
  href: https://artifacts.apis.io/novita-ai/terms/novita-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/novita-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/novita-ai/privacy/novita-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/novita-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/novita-ai/eligibility/novita-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/novita-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/novita-ai/ai-preferences/novita-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/novita-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/novita-ai/data-license/novita-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/novita-ai-data-license.yml
created: '2026-05-08'
description: Novita AI is an AI inference cloud offering serverless LLM, image, video, and audio generation APIs alongside on-demand GPU rentals and serverless GPU endpoints. Hosts open-source models with both native and OpenAI-compatible chat surfaces, plus an agent sandbox and MCP server for tool-using agents.
finops:
- has_sources: true
  method: derived
  name: Novita AI Finops
  primary_unit: million tokens input
  service_category: ''
  slug: novita-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
mcp_servers:
- description: ''
  name: Novita AI MCP Server
  slug: novita-mcp-server
- description: Remote MCP server at novita.ai over HTTP; 6 tools listed.
  name: Novita AI MCP Server
  slug: novita-ai
modified: '2026-05-30'
name: Novita AI
nav: Providers
network: true
overview: 'Novita AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Openai API, and 1 more. Tagged areas include Artificial Intelligence, LLM, Inference, GPU, and OpenAI-Compatible.


  The Novita AI catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Novita AI''s developer surface includes documentation, API reference, pricing, signup flow, engineering blog, CLI, support, and 27 more developer resources.'
plans:
- name: Novita AI Plans Pricing
  plan_count: 9
  slug: novita-ai-plans-pricing
- name: Novita AI Price Estimates
  plan_count: 0
  slug: novita-ai-price-estimates
random_paper: 20
rate_limits:
- limit_count: 1
  name: Novita AI Rate Limits
  slug: novita-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Novita AI — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: novita-ai-asyncapi-spectral-rules
score:
  band: developing
  composite: 52.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 17.9
      score: 12.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.76
  coverage:
    artifact_dirs: 30
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 11.4
    contract_quality: 56.4
    developer_ergonomics: 59.5
    discoverability: 75.0
    operational_transparency: 21.4
  previous_composite: 52.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 12.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/novita-ai/novita-ai-2026-06-20T190520.png
security:
- kind: domain-security
  name: Novita AI Domain Security
  slug: novita-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: novita-ai
tags:
- Artificial Intelligence
- LLM
- Inference
- GPU
- OpenAI-Compatible
- Image Generation
- Video Generation
- Audio
- Embeddings
- Sandbox
- MCP
- A2A
website: https://novita.ai/
---
