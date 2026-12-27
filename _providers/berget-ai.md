---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Berget AI Agentic Access
  operation_count: 11
  slug: berget-ai-agentic-access
  summary_line: 11 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.berget.ai
  baseurl_source: declared
  description: Audio processing endpoints including transcription services
  name: Berget AI Audio API
  slug: berget-ai-audio-api
- baseURL: https://api.berget.ai
  baseurl_source: declared
  description: Create vector embeddings from text for semantic search and similarity comparisons
  name: Berget AI Embeddings API
  slug: berget-ai-embeddings-api
- baseURL: https://api.berget.ai
  baseurl_source: declared
  description: AI model endpoints for listing and using available models
  name: Berget AI Models API
  slug: berget-ai-models-api
- baseURL: https://api.berget.ai
  baseurl_source: declared
  description: Document OCR — extract text and structure from PDFs and images as markdown, with query-guided focused extraction
  name: Berget AI OCR API
  slug: berget-ai-ocr-api
- baseURL: https://api.berget.ai
  baseurl_source: declared
  description: Rerank documents based on their relevance to a specific query
  name: Berget AI Rerank API
  slug: berget-ai-rerank-api
- baseURL: https://api.berget.ai
  baseurl_source: declared
  description: TypeSafe Jev-compatible typed judgments about application state
  name: Berget AI System One API
  slug: berget-ai-system-one-api
- baseURL: https://api.berget.ai
  baseurl_source: declared
  description: Chat completion endpoints for AI interactions
  name: Berget AI Chat Completions API
  slug: berget-ai-chat-completions-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/berget-ai/capabilities/berget-ai-capability-edges.yml
  title: Berget AI Business Capability Map
  type: CapabilityMap
  url: capabilities/berget-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/berget-ai/agentic-access/berget-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/berget-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/berget-ai/rate-limits/berget-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/berget-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/berget-ai/plans/berget-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/berget-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/berget-ai/rules/berget-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/berget-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/berget-ai/json-ld/berget-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/berget-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/berget-ai/vocabulary/berget-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/berget-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/berget-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/berget-ai/data-model/berget-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/berget-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/berget-ai/cli/berget-ai-cli.yml
  title: ''
  type: CLI
  url: cli/berget-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/berget-ai/conventions/berget-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/berget-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://berget.ai/en/security
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.berget.ai/models/model-lifecycle
- group: design
  href: https://artifacts.apis.io/berget-ai/lifecycle/berget-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/berget-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/berget-ai/errors/berget-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/berget-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/berget-ai/conformance/berget-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/berget-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/berget-ai/llms/berget-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/berget-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/berget-ai/well-known/berget-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/berget-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/berget-ai/well-known/berget-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/berget-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/berget-ai/hosts/berget-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/berget-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/berget-ai/packages/berget-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/berget-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/berget-ai/packages/berget-ai-packages.yml
  title: ''
  type: Packages
  url: packages/berget-ai-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://berget.ai/en/security
- group: auth
  href: https://artifacts.apis.io/berget-ai/security/berget-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/berget-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/berget-ai/security/berget-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/berget-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/berget-ai/security/berget-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/berget-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/berget-ai/authentication/berget-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/berget-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://berget.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.berget.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://api.berget.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.berget.ai/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://berget.ai/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://berget.ai/en/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/berget-ai
- group: start
  title: ''
  type: SignUp
  url: https://console.berget.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://berget.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://berget.ai/en/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.berget.ai
- group: agent
  title: ''
  type: LLMsTxt
  url: https://berget.ai/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/berget-ai/ai-review-action
created: '2026-11-24'
description: Berget AI is a Swedish AI inference platform, incorporated in Sweden with 100% Swedish ownership, that runs open-source AI models on European infrastructure so data stays in the EU. It offers an OpenAI-compatible serverless inference API (chat completions, embeddings, reranking, Swedish-optimised speech-to-text and OCR) for private and public sector organisations, plus a CLI for key management and coding-agent setup.
json_schemas:
- name: ChatCompletionRequestInput
  property_count: 33
  slug: berget-ai-chat-completion-request-input
- name: ChatCompletionResponse
  property_count: 8
  slug: berget-ai-chat-completion-response
- name: CohereRerankResponse
  property_count: 6
  slug: berget-ai-cohere-rerank-response
- name: Model
  property_count: 23
  slug: berget-ai-model
- name: SystemOneRequestInput
  property_count: 3
  slug: berget-ai-system-one-request-input
- name: SystemOneResponse
  property_count: 3
  slug: berget-ai-system-one-response
jsonld:
- class_count: 32
  name: Berget Ai Context
  property_count: 101
  slug: berget-ai-context
layout: provider
modified: '2026-11-24'
name: Berget AI
nav: Providers
network: true
overview: 'Berget AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Audio API, Embeddings API, Models API, and 4 more. Tagged areas include Company, Artificial Intelligence, Inference, LLM, and Embeddings.


  The Berget AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Berget AI''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 33 more developer resources.'
plans:
- name: Berget AI Plans Pricing
  plan_count: 4
  slug: berget-ai-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 1
  name: Berget AI Rate Limits
  slug: berget-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Berget AI API Rules
  rule_count: 65
  severity_counts:
    error: 58
    hint: 0
    info: 5
    warn: 2
  slug: berget-ai-rules
score:
  band: strong
  composite: 62.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.17
      facet: regulatory
      mean: 15.1
      score: 36.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.3
  coverage:
    artifact_dirs: 28
    catalog_earned: 80.8
    catalog_earned_first_party: 20.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 69.2
    developer_ergonomics: 59.9
    discoverability: 80.4
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Berget AI Authentication
  slug: berget-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Berget AI Domain Security
  slug: berget-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Berget AI Vulnerability Disclosure
  slug: berget-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Berget AI Trust Center
  slug: berget-ai-trust-center
  summary_line: ISO 27001, PCI DSS, GDPR
skill_count: 1
skills:
- name: berget-ai-chat-and-embed
  slug: berget-ai-chat-and-embed
  url: https://artifacts.apis.io/berget-ai/skills/berget-ai-chat-and-embed.md
slug: berget-ai
tags:
- Company
- Artificial Intelligence
- Inference
- LLM
- Embeddings
- Speech-to-Text
- OCR
- Sweden
- Data Sovereignty
website: https://berget.ai/
---
