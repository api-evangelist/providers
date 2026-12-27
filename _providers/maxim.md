---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Maxim REST API provides programmatic access to prompts, workflows, agents, datasets, evaluators, test runs, logging, tracing, models, alerts, and log repositories. It supports OpenTelemetry-compat
  name: Maxim AI API
  slug: maxim-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/maxim/plans/maxim-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/maxim-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/maxim/rate-limits/maxim-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/maxim-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/maxim/finops/maxim-finops.yml
  title: ''
  type: FinOps
  url: finops/maxim-finops.yml
- group: auth
  href: https://artifacts.apis.io/maxim/security/maxim-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/maxim-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/maxim/security/maxim-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maxim-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getmaxim.ai
- group: docs
  title: ''
  type: Documentation
  url: https://www.getmaxim.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://www.getmaxim.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/maximhq
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getmaxim.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getmaxim.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getmaxim.ai/privacy
- group: other
  title: ''
  type: X
  url: https://x.com/getmaximai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/maxim-ai
- group: other
  href: https://artifacts.apis.io/maxim/compliance/maxim-compliance.yml
  title: ''
  type: Attestations
  url: compliance/maxim-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/maximhq/bifrost
created: '2026-05-23'
description: Maxim AI is an end-to-end platform for the simulation, evaluation, and observability of AI agents and LLM applications. It provides distributed tracing, 50+ pre-built evaluators, offline and online evaluations, no-code agent and workflow builders, prompt versioning, dataset management, and real-time monitoring dashboards. Maxim targets engineering and quality teams shipping production AI features and is available as cloud-hosted SaaS, hybrid (VPC peering), or self-hosted (zero-touch VPC isolation). The company monetizes through tiered SaaS plans and enterprise licenses.
finops:
- has_sources: false
  method: generated
  name: Maxim AI Finops
  primary_unit: ''
  service_category: API
  slug: maxim-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/maxim.png
layout: provider
modified: '2026-05-23'
name: Maxim AI
nav: Providers
network: true
overview: 'Maxim AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, LLM, Agents, Observability, and Evaluation.


  Maxim AI''s developer surface includes documentation, engineering blog, pricing, and 13 more developer resources.'
plans:
- name: Maxim AI Plans Pricing
  plan_count: 1
  slug: maxim-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 2
  name: Maxim AI Rate Limits
  slug: maxim-rate-limits
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 20.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.96
  coverage:
    artifact_dirs: 9
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 24.9
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 20.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/maxim/maxim-2026-06-20T185048.png
security:
- kind: domain-security
  name: Maxim AI Domain Security
  slug: maxim-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Maxim AI Trust Center
  slug: maxim-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: maxim
tags:
- Artificial Intelligence
- LLM
- Agents
- Observability
- Evaluation
- Simulation
- Tracing
- Prompts
- Datasets
- Monitoring
- Voice
- OpenTelemetry
website: https://www.getmaxim.ai
---
