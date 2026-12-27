---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.bagel.com/feed
- group: company
  title: ''
  type: Website
  url: https://bagel.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bagel.com
- group: company
  title: ''
  type: Blog
  url: https://blog.bagel.com
- group: start
  title: ''
  type: Login
  url: https://app.bagel.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bageldotcom
- group: other
  title: ''
  type: X
  url: https://x.com/bageldotcom
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bageldotcom
- group: other
  title: ''
  type: HuggingFace
  url: https://huggingface.co/bageldotcom
- group: company
  title: ''
  type: Careers
  url: https://www.bagel.com/careers
- group: agent
  href: https://artifacts.apis.io/bagel-labs/llms/bagel-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bagel-labs-llms.txt
- group: auth
  href: https://artifacts.apis.io/bagel-labs/security/bagel-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bagel-labs-domain-security.yml
created: '2026-07-17'
description: Bagel Labs is an AI research lab building distributed diffusion training infrastructure for frontier diffusion workloads on commodity and heterogeneous GPU fleets. Its core method, Distributed Diffusion Models (DDM), replaces a single large diffusion model with an ensemble of smaller expert models trained independently on dataset partitions with no gradient synchronization, then ensembled at inference by a lightweight router (the Paris Inference Engine, PIE). Public releases include Paris-1 (image diffusion) and Paris 2.0 (video generation), with open weights on Hugging Face and papers on arXiv. Founded in 2023 by Bidhan Roy and backed by Polychain Capital, the lab targets image, video, world-model, and robotics / physical AI workloads.
image: https://www.bagel.com/logo-full.svg
layout: provider
modified: '2026-10-06'
name: Bagel Labs
nav: Providers
network: true
overview: 'Bagel Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Data, Artificial Intelligence, Machine Learning, and Diffusion Models.


  Bagel Labs'' developer surface includes documentation, engineering blog, and 10 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.07
      facet: regulatory
      mean: 17.9
      score: 4.1
      weight: 0.15
    base: 10.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.53
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 8.5
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bagel-labs/bagel-labs-2026-07-25T202241.png
security:
- kind: domain-security
  name: Bagel Labs Domain Security
  slug: bagel-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bagel-labs
tags:
- Company
- Ai Data
- Artificial Intelligence
- Machine Learning
- Diffusion Models
- Generative AI
- Distributed Training
- Research Lab
website: https://bagel.com
---
