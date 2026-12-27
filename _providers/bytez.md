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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 32.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Bytez Agentic Access
  operation_count: 3
  slug: bytez-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.bytez.com
  baseurl_source: declared
  description: The Models API from Bytez — 3 operation(s) for models.
  name: Bytez Models API
  phrasing_intents:
  - id: runModel
    intent: Run an open or closed model
    question: How do I send text to an open model and get a serverless response?
  - id: getModels
    intent: List models available for a task
    question: Which models can I use for chat or audio tasks?
  - id: getTasks
    intent: List the supported model tasks
    question: What kinds of tasks can I run models on?
  phrasing_ops: 3
  slug: bytez-models-api
arazzos:
- description: List models for a task, pick one, and run serverless inference.
  name: Discover and run a Bytez model
  slug: bytez-discover-and-run
artifact_total: 13
collections:
- collection_type: open
  name: Open Source Model Models API
  slug: open-bytez-models-api
common:
- group: operate
  href: https://artifacts.apis.io/bytez/rate-limits/bytez-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bytez-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bytez/plans/bytez-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bytez-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/bytez/capabilities/bytez-capability-edges.yml
  title: Bytez Business Capability Map
  type: CapabilityMap
  url: capabilities/bytez-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/bytez/overlays/bytez-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bytez-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://bytez.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.bytez.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bytez.com/model-api/docs/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bytez.com/http-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bytez.com/model-api/docs/get-started
- group: start
  title: ''
  type: SignUp
  url: https://bytez.com/api
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.bytez.com/model-api/docs/billing
- group: company
  title: ''
  type: Blog
  url: https://docs.bytez.com/company/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.bytez.com/company/roadmap
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/Z723PfCFWf
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Bytez-com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bytez.com
- group: build
  href: https://artifacts.apis.io/bytez/packages/bytez-packages.yml
  title: ''
  type: SDKs
  url: packages/bytez-packages.yml
- group: build
  href: https://artifacts.apis.io/bytez/packages/bytez-packages.yml
  title: ''
  type: Packages
  url: packages/bytez-packages.yml
- group: agent
  href: https://artifacts.apis.io/bytez/mcp/bytez-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/bytez-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bytez/llms/bytez-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bytez-llms.txt
- group: agent
  href: https://artifacts.apis.io/bytez/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/bytez/agentic-access/bytez-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bytez-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bytez/authentication/bytez-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bytez-authentication.yml
- group: design
  href: https://artifacts.apis.io/bytez/conventions/bytez-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bytez-conventions.yml
- group: design
  href: https://artifacts.apis.io/bytez/errors/bytez-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bytez-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bytez/lifecycle/bytez-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bytez-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bytez/conformance/bytez-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bytez-conformance.yml
- group: auth
  href: https://artifacts.apis.io/bytez/security/bytez-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bytez-domain-security.yml
created: '2026-07-17'
description: Bytez is a unified, serverless model-inference API that gives developers access to 100,000+ open-source and closed-source AI models (from OpenAI, Anthropic, Cohere, Google, Mistral, and the open-source community) through a single API key and one consistent endpoint shape. It covers 30+ task types across text, vision, audio, multimodal, and generation - including chat, embeddings, transcription, image and video generation, translation, and object detection - and offers OpenAI-compatible Chat Completions, Completions, and Responses endpoints plus a LangChain integration. Bytez manages GPU provisioning and scaling behind the scenes and bills on a unified credit system (per second for open models, provider pricing for closed models). It is backed by 500 Global.
finops:
- has_sources: true
  method: derived
  name: Bytez Finops
  primary_unit: second of inference
  service_category: ''
  slug: bytez-finops
  template: false
image: https://bytez.com/favicon.png
layout: provider
modified: '2026-07-18'
name: Bytez
nav: Providers
network: true
overview: 'Bytez publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Models API. Tagged areas include Company, Artificial Intelligence, Machine Learning, Model Inference, and LLM.


  The Bytez catalog on APIs.io includes 1 Spectral governance ruleset.


  Bytez''s developer surface includes documentation, API reference, getting-started guide, signup flow, pricing, engineering blog, support, and 21 more developer resources.'
plans:
- name: Bytez Plans Pricing
  plan_count: 8
  slug: bytez-plans-pricing
- name: Bytez Price Estimates
  plan_count: 0
  slug: bytez-price-estimates
random_paper: 38
rate_limits:
- limit_count: 0
  name: Bytez Rate Limits
  slug: bytez-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Bytez API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: bytez-rules
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.07
  coverage:
    artifact_dirs: 33
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 54.7
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 16.7
  previous_composite: 47.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bytez/bytez-2026-07-25T204146.png
security:
- kind: authentication
  name: Bytez Authentication
  slug: bytez-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Bytez Domain Security
  slug: bytez-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: Chat via OpenAI-compatible endpoint
  slug: bytez-openai-compatible-chat
  url: https://artifacts.apis.io/bytez/skills/bytez-openai-compatible-chat.md
- name: Run a Bytez model
  slug: bytez-run-a-model
  url: https://artifacts.apis.io/bytez/skills/bytez-run-a-model.md
slug: bytez
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Model Inference
- LLM
- Open Source AI
- Developers
website: https://bytez.com
---
