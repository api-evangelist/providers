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
    agent_skills: false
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
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Klu Agentic Access
  operation_count: 14
  slug: klu-ai-agentic-access
  summary_line: 14 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.klu.ai/v1
  baseurl_source: declared
  description: Run Actions to generate completions.
  name: Klu Actions API
  slug: klu-ai-actions-api
- baseURL: https://api.klu.ai/v1
  baseurl_source: declared
  description: Apps (projects) grouping Actions, context, and experiments.
  name: Klu Apps API
  slug: klu-ai-apps-api
- baseURL: https://api.klu.ai/v1
  baseurl_source: declared
  description: Manage Context libraries and documents for retrieval-augmented generation.
  name: Klu Context API
  slug: klu-ai-context-api
- baseURL: https://api.klu.ai/v1
  baseurl_source: declared
  description: Data points produced by Action generations.
  name: Klu Data API
  slug: klu-ai-data-api
- baseURL: https://api.klu.ai/v1
  baseurl_source: declared
  description: Ratings, corrections, and issues attached to data points.
  name: Klu Feedback API
  slug: klu-ai-feedback-api
- baseURL: https://api.klu.ai/v1
  baseurl_source: declared
  description: LLM providers and models available in the workspace.
  name: Klu Models API
  slug: klu-ai-models-api
- baseURL: https://api.klu.ai/v1
  baseurl_source: declared
  description: Session memory for multi-turn conversations.
  name: Klu Sessions API
  slug: klu-ai-sessions-api
- baseURL: https://api.klu.ai/v1
  baseurl_source: declared
  description: Workspace administration.
  name: Klu Workspaces API
  slug: klu-ai-workspaces-api
artifact_total: 24
collections:
- collection_type: open
  name: Klu Actions API
  slug: open-klu-ai-actions-api
- collection_type: open
  name: Klu Actions Apps API
  slug: open-klu-ai-apps-api
- collection_type: open
  name: Klu Actions Context API
  slug: open-klu-ai-context-api
- collection_type: open
  name: Klu Actions Data API
  slug: open-klu-ai-data-api
- collection_type: open
  name: Klu Actions Feedback API
  slug: open-klu-ai-feedback-api
- collection_type: open
  name: Klu Actions Models API
  slug: open-klu-ai-models-api
- collection_type: open
  name: Klu Actions Sessions API
  slug: open-klu-ai-sessions-api
- collection_type: open
  name: Klu Actions Workspaces API
  slug: open-klu-ai-workspaces-api
- collection_type: open
  name: Klu API
  slug: open-klu-ai
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://klu.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://klu.ai/blog
- group: other
  href: https://artifacts.apis.io/klu-ai/capabilities/klu-ai-capability-edges.yml
  title: Klu Business Capability Map
  type: CapabilityMap
  url: capabilities/klu-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/klu-ai/agentic-access/klu-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/klu-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/klu-ai/security/klu-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/klu-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/klu-ai/authentication/klu-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/klu-ai-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/klu-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/klu-ai
- group: company
  title: ''
  type: Website
  url: https://klu.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.klu.ai
- group: commercial
  href: https://artifacts.apis.io/klu-ai/plans/klu-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/klu-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/klu-ai/rate-limits/klu-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/klu-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/klu-ai/finops/klu-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/klu-ai-finops.yml
created: '2026-06-20'
description: Klu (klu.ai) is an LLM app platform for designing, deploying, evaluating, and observing prompt-driven AI applications. The Klu Engine exposes a REST API at https://api.klu.ai/v1 (Bearer API key) where an Action encapsulates a prompt template, model config, context (RAG), and output parsing, and is invoked to generate completions, with data, feedback, sessions, and models managed alongside it. NOTE - product development appears dormant - the official klu SDK last shipped in March 2025 and the founding team's recent open-source work has shifted toward xAI / Grok tooling - see review.yml for the honest status assessment.
finops:
- has_sources: true
  method: generated
  name: Klu Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: klu-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/klu-ai.png
layout: provider
modified: '2026-10-06'
name: Klu
nav: Providers
network: true
overview: 'Klu publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Actions API, Apps API, Context API, and 5 more. Tagged areas include Artificial Intelligence, LLM, LLM App Platform, Prompt Engineering, and Evaluation.


  The Klu catalog on APIs.io includes 1 Spectral governance ruleset.


  Klu''s developer surface includes pricing, engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: Klu Plans Pricing
  plan_count: 5
  slug: klu-ai-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 3
  name: Klu Rate Limits
  slug: klu-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Klu API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: klu-ai-rules
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 15.1
      score: 6.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.4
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
    contract_quality: 50.3
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 33.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/klu-ai/klu-ai-2026-06-20T184105.png
security:
- kind: authentication
  name: Klu Authentication
  slug: klu-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Klu Domain Security
  slug: klu-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: klu-ai
tags:
- Artificial Intelligence
- LLM
- LLM App Platform
- Prompt Engineering
- Evaluation
- Observability
website: https://klu.ai
---
