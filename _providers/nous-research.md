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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Nous Research Agentic Access
  operation_count: 2
  slug: nous-research-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 2
apis:
- baseURL: https://inference-api.nousresearch.com/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Model discovery and catalog.
  name: Nous Research Models API
  slug: nous-research-models-api
- baseURL: https://inference-api.nousresearch.com/v1
  baseurl_source: declared
  description: OpenAI-compatible chat completions.
  name: Nous Research Chat Completions API
  slug: nous-research-chat-completions-api
artifact_total: 11
collections:
- collection_type: open
  name: Nous Research Inference API (Nous Portal) Chat API
  slug: open-nous-research-chat-api
- collection_type: open
  name: Nous Research Inference API (Nous Portal) Chat Models API
  slug: open-nous-research-models-api
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://portal.nousresearch.com/manage-subscription
- group: commercial
  href: https://artifacts.apis.io/nous-research/plans/nous-research-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nous-research-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/nous-research/agentic-access/nous-research-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nous-research-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/nous-research/mcp/nous-research-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/nous-research-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nous-research/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/nous-research/llms/nous-research-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nous-research-llms.txt
- group: design
  href: https://artifacts.apis.io/nous-research/conventions/nous-research-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nous-research-conventions.yml
- group: design
  href: https://artifacts.apis.io/nous-research/errors/nous-research-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nous-research-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nous-research/lifecycle/nous-research-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nous-research-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nous-research/conformance/nous-research-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nous-research-conformance.yml
- group: design
  href: https://artifacts.apis.io/nous-research/data-model/nous-research-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nous-research-data-model.yml
- group: other
  href: https://artifacts.apis.io/nous-research/overlays/nous-research-inference-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nous-research-inference-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/nous-research/security/nous-research-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nous-research-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nous-research/authentication/nous-research-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nous-research-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://nousresearch.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.nousresearch.com
- group: docs
  title: ''
  type: Documentation
  url: https://portal.nousresearch.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://portal.nousresearch.com/docs
- group: start
  title: ''
  type: SignUp
  url: https://portal.nousresearch.com
- group: company
  title: ''
  type: Blog
  url: https://nousresearch.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NousResearch
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/jqVphNsB4H
- group: other
  title: ''
  type: HuggingFace
  url: https://huggingface.co/NousResearch
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/nousresearch
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nousresearch/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nousresearch/hermes-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nousresearch/hermes-official-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nousresearch/pokemon-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nousresearch/hermes-labs-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nousresearch/hermes-nvidia
created: '2026-07-17'
description: Nous Research is an AI research and infrastructure company ("The AI Accelerator Company") known for the open-weight Hermes family of language models (including Hermes 4) and for Nous Portal, an OpenAI-compatible inference API served at inference-api.nousresearch.com. The Portal aggregates Nous's own Hermes models alongside a broad catalog of open and frontier third-party models (OpenRouter- style routing, 280+ models) behind a single chat-completions endpoint. Distinctively, the inference API supports the x402 HTTP payment protocol, returning HTTP 402 with a Solana USDC micropayment envelope so agents can pay per request without a pre-provisioned account. Beyond inference, Nous ships the Hermes Agent framework, Atropos RL environments, and Psyche/DisTrO for distributed model training over the internet. Backed by Paradigm.
image: https://nousresearch.com/wp-content/uploads/2024/03/android-chrome-512x512-1-300x300.png
layout: provider
modified: '2026-07-20'
name: Nous Research
nav: Providers
network: true
overview: 'Nous Research is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Models API and Chat Completions API. Tagged areas include Company, Artificial Intelligence, Machine Learning, LLM, and Inference.


  The Nous Research catalog on APIs.io includes 1 Spectral governance ruleset.


  Nous Research''s developer surface includes pricing, authentication, documentation, API reference, signup flow, engineering blog, support, and 23 more developer resources.'
plans:
- name: Nous Research Plans Pricing
  plan_count: 4
  slug: nous-research-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Nous Research API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: nous-research-rules
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 17.9
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.34
  coverage:
    artifact_dirs: 24
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 16.9
    developer_ergonomics: 37.8
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 28.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nous-research/nous-research-2026-08-07T185555.png
security:
- kind: authentication
  name: Nous Research Authentication
  slug: nous-research-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Nous Research Domain Security
  slug: nous-research-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Generate a chat completion with a Nous model
  slug: nous-research-chat-completion
  url: https://artifacts.apis.io/nous-research/skills/nous-research-chat-completion.md
- name: Discover available Nous inference models
  slug: nous-research-list-models
  url: https://artifacts.apis.io/nous-research/skills/nous-research-list-models.md
slug: nous-research
tags:
- Company
- Artificial Intelligence
- Machine Learning
- LLM
- Inference
- Agents
- Open Weights
- x402
- Foundation Models
website: https://nousresearch.com
---
