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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 22.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Cerebrium Agentic Access
  operation_count: 3
  slug: cerebrium-agentic-access
  summary_line: 3 operations · 3 acting
api_count: 1
apis:
- description: Surfaces app logs, metrics, and platform status through the CLI (cerebrium logs, cerebrium status), the app dashboard, and the public status page.
  name: Cerebrium Logs / Status API
  slug: cerebrium-logs-status-api
- baseURL: https://api.aws.us-east-1.cerebrium.ai/v4
  baseurl_source: declared
  description: The Inference API from Cerebrium — 1 operation(s) for inference.
  name: Cerebrium Inference API
  slug: cerebrium-inference-api
- baseURL: https://api.aws.us-east-1.cerebrium.ai/v4
  baseurl_source: declared
  description: The OpenAI Compatible API from Cerebrium — 2 operation(s) for openai compatible.
  name: Cerebrium OpenAI Compatible API
  slug: cerebrium-openai-compatible-api
artifact_total: 13
collections:
- collection_type: open
  name: Cerebrium Cortex Inference API
  slug: open-cerebrium-inference-api
- collection_type: open
  name: Cerebrium Cortex Inference OpenAI Compatible API
  slug: open-cerebrium-openai-compatible-api
- collection_type: open
  name: Cerebrium Cortex Inference API
  slug: open-cerebrium
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://cerebrium.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://cerebrium.ai/blog
- group: agent
  href: https://artifacts.apis.io/cerebrium/agentic-access/cerebrium-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cerebrium-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cerebrium/security/cerebrium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cerebrium-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cerebrium/authentication/cerebrium-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cerebrium-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CerebriumAI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cerebrium
- group: company
  title: ''
  type: Website
  url: https://www.cerebrium.ai
- group: docs
  title: ''
  type: Documentation
  url: https://www.cerebrium.ai/docs
- group: commercial
  href: https://artifacts.apis.io/cerebrium/plans/cerebrium-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cerebrium-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cerebrium/rate-limits/cerebrium-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cerebrium-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cerebrium/finops/cerebrium-finops.yml
  title: ''
  type: FinOps
  url: finops/cerebrium-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cerebriumai/cerebrium-skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.cerebrium.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.cerebrium.ai/.well-known/skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://cerebrium.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://cerebrium.ai/.well-known/skills/index.json
created: '2026-06-20'
description: Cerebrium is a serverless GPU infrastructure platform for real-time AI and ML workloads. Developers package code with the Cortex framework and Cerebrium CLI, then deploy each function as an authenticated REST endpoint on autoscaling GPU/CPU compute billed per second, with streaming, WebSocket, async, and OpenAI-compatible invocation patterns.
finops:
- has_sources: true
  method: generated
  name: Cerebrium Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: cerebrium-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cerebrium.png
layout: provider
modified: '2026-10-06'
name: Cerebrium
nav: Providers
network: true
overview: 'Cerebrium publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Inference API, OpenAI Compatible API, and 1 more. Tagged areas include Artificial Intelligence, GPU, Serverless, Inference, and ML Infrastructure.


  The Cerebrium catalog on APIs.io includes 1 Spectral governance ruleset.


  Cerebrium''s developer surface includes pricing, engineering blog, authentication, documentation, and 13 more developer resources.'
plans:
- name: Cerebrium Plans Pricing
  plan_count: 16
  slug: cerebrium-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 4
  name: Cerebrium Rate Limits
  slug: cerebrium-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Cerebrium API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: cerebrium-rules
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.11
  coverage:
    artifact_dirs: 17
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 54.7
    developer_ergonomics: 37.7
    discoverability: 73.2
    operational_transparency: 31.0
  previous_composite: 39.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cerebrium/cerebrium-2026-10-11T184148.png
security:
- kind: authentication
  name: Cerebrium Authentication
  slug: cerebrium-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Cerebrium Domain Security
  slug: cerebrium-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cerebrium
tags:
- Artificial Intelligence
- GPU
- Serverless
- Inference
- ML Infrastructure
website: https://www.cerebrium.ai
---
