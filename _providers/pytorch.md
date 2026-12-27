---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_skills: partial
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.2
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Core PyTorch library for tensor computation and deep learning.
  name: PyTorch Core API
  slug: pytorch-core-api
- description: Computer vision library for PyTorch with datasets, models, and transforms.
  name: TorchVision API
  slug: torchvision
- description: Natural language processing library for PyTorch.
  name: TorchText API
  slug: torchtext
- description: Audio processing library for PyTorch.
  name: TorchAudio API
  slug: torchaudio
- description: Pre-trained model repository and discovery API.
  name: PyTorch Hub API
  slug: pytorch-hub
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/pytorch/plans/pytorch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pytorch-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pytorch/rate-limits/pytorch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pytorch-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pytorch/finops/pytorch-finops.yml
  title: ''
  type: FinOps
  url: finops/pytorch-finops.yml
- group: auth
  href: https://artifacts.apis.io/pytorch/security/pytorch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pytorch-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pytorch
- group: company
  title: ''
  type: Blog
  url: https://pytorch.org/blog/
- group: operate
  title: ''
  type: Community
  url: https://pytorch.org/community
- group: operate
  title: ''
  type: Forums
  url: https://discuss.pytorch.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pytorch
- group: start
  title: ''
  type: GettingStarted
  url: https://pytorch.org/get-started/pytorch-2.0/
- group: company
  title: ''
  type: Website
  url: https://pytorch.org
- group: other
  title: ''
  type: Ecosystem
  url: https://pytorch.org/ecosystem
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pytorch/torchtitan
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pytorch/executorch
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://pytorch.org/.well-known/agent-skills/index.json
created: '2024-01-01'
description: APIs and resources for PyTorch, an open source machine learning framework for tensor computation and deep learning developed by Meta.
finops:
- has_sources: false
  method: generated
  name: PyTorch Finops
  primary_unit: request
  service_category: API
  slug: pytorch-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pytorch.png
layout: provider
modified: '2026-04-28'
name: PyTorch
nav: Providers
network: true
overview: 'PyTorch is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Deep Learning, Machine Learning, Neural Networks, and Open Source.


  PyTorch''s developer surface includes engineering blog, getting-started guide, and 13 more developer resources.'
plans:
- name: PyTorch Plans Pricing
  plan_count: 3
  slug: pytorch-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: PyTorch Rate Limits
  slug: pytorch-rate-limits
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 17.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.34
  coverage:
    artifact_dirs: 9
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.2
    discoverability: 60.7
    operational_transparency: 11.9
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pytorch/pytorch-2026-06-20T192332.png
security:
- kind: domain-security
  name: PyTorch Domain Security
  slug: pytorch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pytorch
tags:
- Artificial Intelligence
- Deep Learning
- Machine Learning
- Neural Networks
- Open Source
- Python
website: https://pytorch.org
---
