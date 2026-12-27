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
    agent_card: near-conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: half
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.5
  scored_at: '2026-12-26'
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
artifact_total: 17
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
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/novitalabs/novita-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/novitalabs/novita-multimodal-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/novitalabs/pegaflow
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://novita.ai/.well-known/agent-skills/index.json
- group: agent
  href: https://artifacts.apis.io/novita-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/novita-ai/packages/novita-ai-packages.yml
  title: ''
  type: Packages
  url: packages/novita-ai-packages.yml
- group: design
  href: https://artifacts.apis.io/novita-ai/rules/novita-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/novita-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/novita-ai/rules/novita-ai-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/novita-ai-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/novita-ai/vocabulary/novita-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/novita-ai-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/novita-ai/cli/novita-ai-cli.yml
  title: ''
  type: CLI
  url: cli/novita-ai-cli.yml
- group: auth
  href: https://artifacts.apis.io/novita-ai/authentication/novita-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/novita-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/novita-ai/conformance/novita-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/novita-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/novita-ai/overlays/novita-ai-openai-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/novita-ai-openai-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/novita-ai/llms/novita-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/novita-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/novita-ai/well-known/novita-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/novita-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/novita-ai/hosts/novita-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/novita-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/novita-ai/integrations/novita-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/novita-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/novita-ai/vendors/novita-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/novita-ai-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://novita.ai/sandbox
- group: start
  title: ''
  type: Login
  url: https://novita.ai/user/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.novita.ai/changelog/08-12-26-security-advisory
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.novita.ai/guides/llm-api
- group: other
  href: https://artifacts.apis.io/novita-ai/capabilities/novita-ai-capability-edges.yml
  title: Novita AI Business Capability Map
  type: CapabilityMap
  url: capabilities/novita-ai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/novita-ai/a2a/novita-ai-a2a.yml
  title: A2A Agent Card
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
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/Mqx7nWYzDF
- group: agent
  title: ''
  type: LlmsText
  url: https://novita.ai/llms.txt
- group: build
  title: Python SDK
  type: SDKs
  url: https://github.com/novitalabs/python-sdk
- group: build
  title: JavaScript / TypeScript SDK
  type: SDKs
  url: https://github.com/novitalabs/javascript-sdk
- group: build
  title: Go SDK
  type: SDKs
  url: https://github.com/novitalabs/golang-sdk
- group: build
  title: LangChain Integration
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
description: Novita AI provides a comprehensive AI inference platform delivering serverless large language model (LLM), image, video, and audio generation APIs. It offers on-demand GPU rentals, serverless GPU endpoints, and an agent sandbox for tool‑using agents. The service hosts open‑source models with native and OpenAI‑compatible interfaces, enabling developers to integrate advanced AI capabilities quickly and cost‑effectively across a range of applications.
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


  The Novita AI catalog on APIs.io includes 1 event-driven AsyncAPI specification and 2 Spectral governance rulesets.


  Novita AI''s developer surface includes CLI, authentication, sandbox, changelog, getting-started guide, documentation, API reference, and 48 more developer resources.'
plans:
- name: Novita AI Plans Pricing
  plan_count: 9
  slug: novita-ai-plans-pricing
- name: Novita AI Price Estimates
  plan_count: 0
  slug: novita-ai-price-estimates
random_paper: 24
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
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Novita AI API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: novita-ai-rules
score:
  band: strong
  composite: 62.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.17
      facet: regulatory
      mean: 17.9
      score: 19.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.1
  coverage:
    artifact_dirs: 43
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 56.4
    developer_ergonomics: 80.8
    discoverability: 85.0
    operational_transparency: 35.7
  previous_composite: 62.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/novita-ai/novita-ai-2026-06-20T190520.png
security:
- kind: authentication
  name: Novita AI Authentication
  slug: novita-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Novita AI Domain Security
  slug: novita-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: novita-ai-chat-completion
  slug: novita-ai-chat-completion
  url: https://artifacts.apis.io/novita-ai/skills/novita-ai-chat-completion.md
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
