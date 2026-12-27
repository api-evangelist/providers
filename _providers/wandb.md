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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Weights and Biases Agentic Access
  operation_count: 29
  slug: wandb-agentic-access
  summary_line: 29 operations · 27 acting
api_count: 1
apis:
- description: Primary programmatic surface for W&B Models. The Python public API (wandb.Api) speaks GraphQL against api.wandb.ai to query and manage runs, projects, sweeps, artifacts, registries, reports, automatio
  name: W&B GraphQL API
  slug: graphql
- description: REST endpoints exposed by the W&B platform for ingestion, artifact upload, file storage, and integration callbacks. Used internally by the wandb SDK and CLI, and available to customers for direct inte
  name: W&B REST API
  slug: rest
- description: LLM observability and evaluation platform providing tracing, output evaluation, cost estimation, prompt playground, guardrails, and a Python and TypeScript SDK. Traces and evaluations are persisted to
  name: W&B Weave (LLM Observability)
  slug: weave
- description: Official Python SDK (wandb) for logging runs, metrics, gradients, media, and artifacts; running sweeps; and interacting with the W&B public API. Apache-2.0 licensed.
  name: W&B Python SDK
  slug: python-sdk
- description: Command-line interface bundled with the wandb Python package for login, sweep orchestration, artifact management, and local agent execution.
  name: W&B CLI
  slug: cli
- description: OpenAI-compatible inference API for hosted open-source foundation models, running on CoreWeave GPU infrastructure with native Weave tracing and usage tracking.
  name: W&B Serverless Inference (CoreWeave)
  slug: serverless-inference
- description: Outbound webhook integrations driven by W&B automations. Customers register endpoints that W&B POSTs to when configured events fire (artifact created, alias added, run state changes, registry events).
  name: W&B Webhook Automations
  slug: webhook-automations
- baseURL: https://api.wandb.ai/graphql
  baseurl_source: declared
  description: The Calls API from Weights and Biases — 8 operation(s) for calls.
  name: Weights and Biases Calls API
  slug: wandb-calls-api
- baseURL: https://api.wandb.ai/graphql
  baseurl_source: declared
  description: The Costs API from Weights and Biases — 3 operation(s) for costs.
  name: Weights and Biases Costs API
  slug: wandb-costs-api
- baseURL: https://api.wandb.ai/graphql
  baseurl_source: declared
  description: The Feedback API from Weights and Biases — 4 operation(s) for feedback.
  name: Weights and Biases Feedback API
  slug: wandb-feedback-api
- baseURL: https://api.wandb.ai/graphql
  baseurl_source: declared
  description: The Files API from Weights and Biases — 2 operation(s) for files.
  name: Weights and Biases Files API
  slug: wandb-files-api
- baseURL: https://api.wandb.ai/graphql
  baseurl_source: declared
  description: The Objects API from Weights and Biases — 4 operation(s) for objects.
  name: Weights and Biases Objects API
  slug: wandb-objects-api
- baseURL: https://api.wandb.ai/graphql
  baseurl_source: declared
  description: The Refs API from Weights and Biases — 1 operation(s) for refs.
  name: Weights and Biases Refs API
  slug: wandb-refs-api
- baseURL: https://api.wandb.ai/graphql
  baseurl_source: declared
  conformant_ops: 1
  description: The Service API from Weights and Biases — 2 operation(s) for service.
  name: Weights and Biases Service API
  slug: wandb-service-api
- baseURL: https://api.wandb.ai/graphql
  baseurl_source: declared
  description: The Table API from Weights and Biases — 1 operation(s) for table.
  name: Weights and Biases Table API
  slug: wandb-table-api
- baseURL: https://api.wandb.ai/graphql
  baseurl_source: declared
  description: The Tables API from Weights and Biases — 4 operation(s) for tables.
  name: Weights and Biases Tables API
  slug: wandb-tables-api
artifact_total: 36
collections:
- collection_type: open
  name: Fast Calls API
  slug: open-wandb-calls-api
- collection_type: open
  name: Fast Calls Costs API
  slug: open-wandb-costs-api
- collection_type: open
  name: Fast Calls Feedback API
  slug: open-wandb-feedback-api
- collection_type: open
  name: Fast Calls Files API
  slug: open-wandb-files-api
- collection_type: open
  name: Fast Calls Objects API
  slug: open-wandb-objects-api
- collection_type: open
  name: Fast Calls Refs API
  slug: open-wandb-refs-api
- collection_type: open
  name: Fast Calls Service API
  slug: open-wandb-service-api
- collection_type: open
  name: Fast Calls Table API
  slug: open-wandb-table-api
- collection_type: open
  name: Fast Calls Tables API
  slug: open-wandb-tables-api
- collection_type: open
  name: FastAPI
  slug: open-wandb
common:
- group: other
  href: https://artifacts.apis.io/wandb/capabilities/wandb-capability-edges.yml
  title: Weights and Biases Business Capability Map
  type: CapabilityMap
  url: capabilities/wandb-capability-edges.yml
- group: other
  title: CoreWeave
  type: ParentCompany
  url: https://apis.io/providers/coreweave/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/wandb/weave/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/wandb/weave/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/wandb/weave/blob/master/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/wandb/weave/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/wandb/weave/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/wandb/agentic-access/wandb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wandb-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wandb/security/wandb-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wandb-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wandb/security/wandb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wandb-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wandb/authentication/wandb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wandb-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wandbai
- group: company
  title: ''
  type: Website
  url: https://wandb.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wandb.ai/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/wandb
- group: other
  title: ''
  type: Weave
  url: https://weave-docs.wandb.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://wandb.ai/site/pricing/
- group: other
  title: ''
  type: Parent
  url: https://www.coreweave.com/
- group: commercial
  href: https://artifacts.apis.io/wandb/plans/wandb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wandb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wandb/rate-limits/wandb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wandb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wandb/finops/wandb-finops.yml
  title: ''
  type: FinOps
  url: finops/wandb-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.wandb.ai/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://wandb.ai/fully-connected
- group: commercial
  href: https://artifacts.apis.io/wandb/terms/wandb-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wandb-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/wandb/data-license/wandb-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wandb-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/wandb/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/wandb/weave-integration-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/wandb/wandb-mcp-server
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/wandb/ART-Embodied
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/wandb/llm-leaderboard-korean
created: '2026-05-23'
description: 'Weights and Biases (W&B) is an MLOps and AI developer platform covering the full lifecycle of model and LLM application development. W&B Models provides experiment tracking, hyperparameter sweeps, artifacts, model registry, and reports. W&B Weave provides LLM tracing, evaluation, cost tracking, guardrails, and prompt/playground tooling for production AI applications. Three CoreWeave- powered serverless capabilities sit alongside the core platform: Serverless Inference (OpenAI-compatible API for open-source foundation models), Serverless RL (post-training with ART/RULER), and Serverless Sandboxes (isolated code execution). The platform exposes a Python SDK, a public REST API, and a GraphQL API at api.wandb.ai, with CLI tooling and webhook integrations. W&B was acquired by CoreWeave in 2025.'
finops:
- has_sources: false
  method: generated
  name: Weights and Biases Finops
  primary_unit: ''
  service_category: API
  slug: wandb-finops
  template: true
graphqls:
- description: Primary programmatic surface for W&B Models. The Python public API (wandb.Api) speaks GraphQL against api.wandb.ai to query and manage runs, projects, sweeps, artifacts, registries, reports, automatio
  name: Weights and Biases GraphQL API
  slug: wandb-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wandb.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.wandb.ai over HTTP.
  name: Weights and Biases MCP Server
  slug: wandb
modified: '2026-05-23'
name: Weights and Biases
nav: Providers
network: true
overview: 'Weights and Biases publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Calls API, Costs API, Feedback API, and 13 more. Tagged areas include MLOps, Experiment Tracking, LLM Observability, Model Registry, and AI Platform.


  The Weights and Biases catalog on APIs.io includes 1 Spectral governance ruleset.


  Weights and Biases'' developer surface includes authentication, documentation, GitHub presence, pricing, engineering blog, and 25 more developer resources.'
plans:
- name: Weights and Biases Plans Pricing
  plan_count: 1
  slug: wandb-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 2
  name: Weights and Biases Rate Limits
  slug: wandb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Weights and Biases API Rules
  rule_count: 51
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 4
  slug: wandb-rules
score:
  band: developing
  composite: 41.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    - against: base
      contribution: 4.88
      facet: open_source
      score: 85.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.13
  coverage:
    artifact_dirs: 24
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 54.0
    developer_ergonomics: 27.2
    discoverability: 75.0
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 85.0
  previous_composite: 41.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wandb/wandb-2026-06-20T201222.png
security:
- kind: authentication
  name: Weights and Biases Authentication
  slug: wandb-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Weights and Biases Domain Security
  slug: wandb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Weights and Biases Vulnerability Disclosure
  slug: wandb-vulnerability-disclosure
  summary_line: no policy recorded
slug: wandb
tags:
- MLOps
- Experiment Tracking
- LLM Observability
- Model Registry
- AI Platform
- Evaluation
- Tracing
website: https://wandb.ai/
---
