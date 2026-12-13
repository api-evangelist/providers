---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - '{''url'': ''https://deci.ai/'', ''status'': 301, ''note'': ''declared website redirects to https://www.nvidia.com/en-us/#referrer=deciai — a different registrable domain (deci.ai -> nvidia.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 0
common:
- group: other
  title: ''
  type: ParentCompany
  url: https://apis.io/providers/nvidia/
- group: company
  title: ''
  type: Website
  url: https://deci.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Deci-AI
- group: build
  title: ''
  type: Packages
  url: https://raw.githubusercontent.com/api-evangelist/deci-ai/refs/heads/main/packages/deci-ai-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://raw.githubusercontent.com/api-evangelist/deci-ai/refs/heads/main/packages/deci-ai-packages.yml
created: '2026-07-17'
description: Deci AI was a deep-learning development company (founded 2019, Tel Aviv) whose platform helped teams build, optimize, and deploy computer-vision and NLP models in production. Its stack combined the AutoNAC neural-architecture-search engine, the Infery inference runtime, and the open-source SuperGradients PyTorch training library — the home of the YOLO-NAS object-detection architecture. Deci was acquired by NVIDIA in 2024; deci.ai now redirects to NVIDIA and there is no live standalone hosted API or developer console. This API Evangelist profile tracks the company's surviving first-party open-source software surface (SuperGradients and DataGradients on PyPI, published from the Deci-AI GitHub org).
image: https://avatars.githubusercontent.com/u/56918593?v=4
layout: provider
modified: '2026-08-21'
name: Deci AI
nav: Providers
network: true
overview: Deci AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Deep Learning, and Computer Vision.
random_paper: 8
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 6.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.58
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: never_enriched
  previous_composite: 4.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/deci-ai/deci-ai-2026-07-25T211521.png
slug: deci-ai
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Deep Learning
- Computer Vision
- Model Optimization
- Inference
- Neural Architecture Search
- MLOps
website: https://deci.ai/
---
