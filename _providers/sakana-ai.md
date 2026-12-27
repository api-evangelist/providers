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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
  score: 3.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Multi-agent orchestration system that routes tasks across frontier foundation models (OpenAI, Anthropic, Google). OpenAI-compatible API surface. Two variants - Fugu Mini (low-latency) and Fugu Ultra (
  name: Sakana Fugu API (Beta)
  slug: fugu
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/sakana-ai/security/sakana-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sakana-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sakana-ai/security/sakana-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sakana-ai-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sakana-ai
- group: company
  title: ''
  type: Website
  url: https://sakana.ai/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/SakanaAI
- group: other
  title: ''
  type: HuggingFace
  url: https://huggingface.co/SakanaAI
- group: commercial
  href: https://artifacts.apis.io/sakana-ai/plans/sakana-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sakana-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sakana-ai/rate-limits/sakana-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sakana-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sakana-ai/finops/sakana-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/sakana-ai-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sakanaai/AutoSim
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sakanaai/AI-Scientist-v3
created: '2026-05-08'
description: Sakana AI is a Tokyo-based AI R&D company founded by ex-Google researchers focused on collective intelligence, evolutionary optimization, and nature-inspired AI methods. The company's first commercial product is Sakana Fugu - a multi-agent orchestration system with an OpenAI-compatible API (currently in beta). Sakana also publishes Sakana Chat (consumer) and Sakana Marlin (beta).
finops:
- has_sources: true
  method: generated
  name: Sakana AI Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: sakana-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sakana-ai.png
layout: provider
modified: '2026-05-08'
name: Sakana AI
nav: Providers
network: true
overview: 'Sakana AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, LLM, Research, Foundation Models, and Multi-Agent.


  Sakana AI''s developer surface includes GitHub presence and 10 more developer resources.'
plans:
- name: Sakana AI Plans Pricing
  plan_count: 2
  slug: sakana-ai-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 1
  name: Sakana AI Rate Limits
  slug: sakana-ai-rate-limits
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.82
      facet: regulatory
      mean: 17.9
      score: 12.4
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.84
  coverage:
    artifact_dirs: 9
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 66.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sakana-ai/sakana-ai-2026-06-20T193337.png
security:
- kind: domain-security
  name: Sakana AI Domain Security
  slug: sakana-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Sakana AI Vulnerability Disclosure
  slug: sakana-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sakana-ai
tags:
- Artificial Intelligence
- LLM
- Research
- Foundation Models
- Multi-Agent
- Orchestration
website: https://sakana.ai/
---
