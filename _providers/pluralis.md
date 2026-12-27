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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://pluralis.ai
- group: docs
  title: ''
  type: Documentation
  url: https://pluralis.ai/docs/
- group: company
  title: ''
  type: Blog
  url: https://pluralis.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PluralisResearch
- group: auth
  href: https://artifacts.apis.io/pluralis/security/pluralis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pluralis-domain-security.yml
created: '2026-07-17'
description: Pluralis Research is a decentralized AI lab pioneering Protocol Learning, a third path between closed proprietary models and open-weight models in which large transformer models are collaboratively pre-trained across many low-bandwidth, geographically distributed consumer GPUs without any single participant holding the full model weights. Its work spans communication-efficient model parallelism, asynchronous pipeline-parallel optimization, and community-owned training runs (Agora, node0), published as research papers at NeurIPS, ICML, and ICLR and as open-source libraries. Pluralis is backed by Union Square Ventures. It exposes research libraries, a participation CLI, and live run dashboards rather than a conventional REST/GraphQL developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pluralis.png
layout: provider
modified: '2026-07-20'
name: Pluralis
nav: Providers
network: true
overview: 'Pluralis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Distributed Training, and Decentralized AI.


  Pluralis'' developer surface includes documentation, engineering blog, and 3 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 7.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.65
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
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 5.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pluralis/pluralis-2026-09-02T151540.png
security:
- kind: domain-security
  name: Pluralis Domain Security
  slug: pluralis-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pluralis
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Distributed Training
- Decentralized AI
- Model Parallelism
- Research
- Open Source
website: https://pluralis.ai
---
