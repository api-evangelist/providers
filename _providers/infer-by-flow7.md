---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://infer.flow7.org/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Model selectors, published prices, and route capability metadata.
  name: Infer by Flow7 Catalog API
  phrasing_intents:
  - id: getPublicCatalog
    intent: Read the published model and price catalog
    question: Which model selectors and prices are published for my API key?
  - id: listModels
    intent: List live inference selectors for my API key
    question: Which model selectors can my API key actually call right now?
  phrasing_ops: 2
  slug: infer-by-flow7-catalog-api
- baseURL: https://infer.flow7.org/v1
  baseurl_source: declared
  description: Authenticated customer inference operations.
  name: Infer by Flow7 Inference API
  phrasing_intents:
  - id: createResponse
    intent: Send a prompt to Infer for a Responses-style response
    question: How do I send a prompt to Infer and get reasoning and text back in real time?
  phrasing_ops: 1
  slug: infer-by-flow7-inference-api
- baseURL: https://infer.flow7.org/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Customer-facing service state without private routing topology.
  name: Infer by Flow7 Status API
  phrasing_intents:
  - id: getPublicStatus
    intent: Check the status of Infer's inference routes
    question: Are Infer's inference routes up right now?
  phrasing_ops: 1
  slug: infer-by-flow7-status-api
- baseURL: https://infer.flow7.org/v1
  baseurl_source: declared
  description: The Generation API from Infer by Flow7 — 6 operation(s) for generation.
  name: Infer by Flow7 Generation API
  phrasing_intents:
  - id: generateImage
    intent: Generate an image from a text prompt
    question: How do I generate a picture of a sunset over a mountain lake?
  - id: editImage
    intent: Edit an existing image with a prompt
    question: How do I change the background of an existing photo?
  - id: getImageContent
    intent: Download a generated image
    question: How do I download the image my generation request produced?
  - id: createVideo
    intent: Create a Seedance video generation task
    question: How do I generate a short video of a character walking through a forest?
  - id: getVideo
    intent: Check a video generation task
    question: Has my video generation finished yet?
  - id: getVideoContent
    intent: Download a completed video
    question: How do I download the video once it's done generating?
  phrasing_ops: 6
  slug: infer-by-flow7-generation-api
- baseURL: https://infer.flow7.org/v1
  baseurl_source: declared
  description: The Messages API from Infer by Flow7 — 1 operation(s) for messages.
  name: Infer by Flow7 Messages API
  phrasing_intents:
  - id: createAnthropicMessage
    intent: Send a message to an Anthropic-compatible model
    question: How do I send a prompt to an Anthropic-compatible model through Infer?
  phrasing_ops: 1
  slug: infer-by-flow7-messages-api
- baseURL: https://infer.flow7.org/v1
  baseurl_source: declared
  description: Completed metered usage and charge receipts.
  name: Infer by Flow7 Usage API
  phrasing_intents:
  - id: getUsageReceipt
    intent: Read a completed usage receipt
    question: How do I see the details of a completed usage receipt?
  phrasing_ops: 1
  slug: infer-by-flow7-usage-api
- baseURL: https://infer.flow7.org/v1
  baseurl_source: declared
  description: The Chat Completions API from Infer by Flow7 — 1 operation(s) for chat completions.
  name: Infer by Flow7 Chat Completions API
  phrasing_intents:
  - id: createChatCompletion
    intent: Generate a chat completion
    question: How do I get a chat reply from an Infer model through the OpenAI-style chat endpoint?
  phrasing_ops: 1
  slug: infer-by-flow7-chat-completions-api
artifact_total: 20
collections:
- collection_type: open
  name: Infer by Flow7 Public API
  slug: open-infer-by-flow7-public-api
common:
- group: commercial
  href: https://artifacts.apis.io/infer-by-flow7/plans/infer-by-flow7-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/infer-by-flow7-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/infer-by-flow7/rate-limits/infer-by-flow7-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/infer-by-flow7-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/infer-by-flow7/capabilities/infer-by-flow7-capability-edges.yml
  title: Infer by Flow7 Business Capability Map
  type: CapabilityMap
  url: capabilities/infer-by-flow7-capability-edges.yml
- group: agent
  title: ''
  type: AgentSkill
  url: https://infer.flow7.org/.well-known/agent-skills/index.json
- group: agent
  href: https://artifacts.apis.io/infer-by-flow7/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/infer-by-flow7/overlays/infer-by-flow7-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infer-by-flow7-public-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/infer-by-flow7/mcp/infer-by-flow7-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/infer-by-flow7-mcp.yml
- group: auth
  href: https://artifacts.apis.io/infer-by-flow7/security/infer-by-flow7-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infer-by-flow7-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://infer.flow7.org/
- group: docs
  title: ''
  type: Documentation
  url: https://infer.flow7.org/docs
- group: docs
  title: ''
  type: APIReference
  url: https://infer.flow7.org/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://infer.flow7.org/docs#quickstart
- group: operate
  title: ''
  type: Support
  url: https://infer.flow7.org/support
- group: company
  title: ''
  type: BlogRSS
  url: https://infer.flow7.org/feed.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://infer.flow7.org/models
- group: start
  title: ''
  type: SignUp
  url: https://infer.flow7.org/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://infer.flow7.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://infer.flow7.org/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://infer.flow7.org/status
- group: operate
  href: https://artifacts.apis.io/infer-by-flow7/lifecycle/infer-by-flow7-lifecycle.yml
  title: ''
  type: StatusPage
  url: lifecycle/infer-by-flow7-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/infer-by-flow7/well-known/infer-by-flow7-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/infer-by-flow7-well-known.yml
- group: other
  title: ''
  type: APICatalog
  url: https://infer.flow7.org/.well-known/api-catalog
- group: other
  title: ''
  type: APIsJSON
  url: https://infer.flow7.org/.well-known/apis.json
- group: auth
  href: https://artifacts.apis.io/infer-by-flow7/security/infer-by-flow7-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/infer-by-flow7-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/infer-by-flow7/security/infer-by-flow7-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/infer-by-flow7-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/infer-by-flow7/conformance/infer-by-flow7-conformance.yml
  title: ''
  type: Compliance
  url: conformance/infer-by-flow7-conformance.yml
- group: build
  href: https://artifacts.apis.io/infer-by-flow7/packages/infer-by-flow7-packages.yml
  title: ''
  type: Packages
  url: packages/infer-by-flow7-packages.yml
- group: operate
  href: https://artifacts.apis.io/infer-by-flow7/changelog/infer-by-flow7-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/infer-by-flow7-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/infer-by-flow7/terms/infer-by-flow7-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/infer-by-flow7-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/infer-by-flow7/privacy/infer-by-flow7-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/infer-by-flow7-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/infer-by-flow7/eligibility/infer-by-flow7-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/infer-by-flow7-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/infer-by-flow7/ai-preferences/infer-by-flow7-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/infer-by-flow7-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/infer-by-flow7/data-license/infer-by-flow7-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/infer-by-flow7-data-license.yml
created: '2026-08-11'
description: 'A single Responses-compatible inference API that fronts multiple model families through a private, opaque supplier pool. Public paid beta offering a prepaid-wallet billing model, locked prices, spending limits, and per-call receipts for accountable coding-agent inference. Four operations — two of them unauthenticated — cover a machine-readable price catalog, per-model route status with p95 latency, an authenticated selector list, and the Responses endpoint itself. Distinguished by an unusually legible commercial surface: the full rate card, including per-tier margin floors and dated market-reference discounts, is served as JSON without a key, and every completed request returns a receipt with the locked price version and the exact charge.'
finops:
- has_sources: true
  method: derived
  name: Infer by Flow7 Finops
  primary_unit: ''
  service_category: ''
  slug: infer-by-flow7-finops
  template: true
image: https://infer.flow7.org/assets/og-infer.png?v=20260811
layout: provider
modified: '2026-08-11'
name: Infer by Flow7
nav: Providers
network: true
overview: 'Infer by Flow7 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Catalog API, Inference API, Status API, and 4 more. Tagged areas include AI/ML inference, LLM API gateway, Responses-compatible API, Coding-agent tooling, and Developer Tools.


  The Infer by Flow7 catalog on APIs.io includes 1 Spectral governance ruleset.


  Infer by Flow7''s developer surface includes documentation, API reference, getting-started guide, support, pricing, signup flow, changelog, and 26 more developer resources.'
plans:
- name: Infer by Flow7 Plans Pricing
  plan_count: 4
  slug: infer-by-flow7-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Infer by Flow7 Rate Limits
  slug: infer-by-flow7-rate-limits
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Infer by Flow7 API Rules
  rule_count: 72
  severity_counts:
    error: 63
    hint: 0
    info: 5
    warn: 4
  slug: infer-by-flow7-rules
scopes:
- name: Infer by Flow7 Scopes
  scope_count: 1
  slug: infer-by-flow7-scopes
  summary_line: 1 scope · bearer token (not OAuth)
score:
  band: exemplar
  composite: 67.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.15
  coverage:
    artifact_dirs: 36
    catalog_earned: 50.5
    catalog_earned_first_party: 12.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 66.1
    developer_ergonomics: 67.4
    discoverability: 78.6
    operational_transparency: 38.1
  previous_composite: 67.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/infer-by-flow7/infer-by-flow7-2026-08-17T080956.png
security:
- kind: authentication
  name: Infer by Flow7 Authentication
  slug: infer-by-flow7-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Infer by Flow7 Domain Security
  slug: infer-by-flow7-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Infer by Flow7 Vulnerability Disclosure
  slug: infer-by-flow7-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Infer by Flow7 Trust Center
  slug: infer-by-flow7-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: codex-provider-doctor
  slug: infer-by-flow7-codex-provider-doctor
  url: https://artifacts.apis.io/infer-by-flow7/skills/infer-by-flow7-codex-provider-doctor.md
- name: infer-codex-provider
  slug: infer-by-flow7-infer-codex-provider
  url: https://artifacts.apis.io/infer-by-flow7/skills/infer-by-flow7-infer-codex-provider.md
- name: infer-opencode-provider
  slug: infer-by-flow7-infer-opencode-provider
  url: https://artifacts.apis.io/infer-by-flow7/skills/infer-by-flow7-infer-opencode-provider.md
slug: infer-by-flow7
tags:
- AI/ML inference
- LLM API gateway
- Responses-compatible API
- Coding-agent tooling
- Developer Tools
- Usage-Based Billing
- Prepaid billing
- Agent-Native
- Agent Skills
- Model Routing
website: https://infer.flow7.org/
---
