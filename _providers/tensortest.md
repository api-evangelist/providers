---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/tensortest/hosts/tensortest-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tensortest-hosts.yml
- group: other
  href: https://artifacts.apis.io/tensortest/vendors/tensortest-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tensortest-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://tensortest.com/
- group: company
  title: ''
  type: Blog
  url: https://tensortest.com/research/
- group: company
  title: ''
  type: BlogRSS
  url: https://tensortest.com/feed.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ritivel
- group: agent
  href: https://artifacts.apis.io/tensortest/llms/tensortest-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tensortest-llms.txt
- group: auth
  href: https://artifacts.apis.io/tensortest/security/tensortest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tensortest-domain-security.yml
coverage:
  checked: '2026-12-24'
  detail: TensorTest sells custom AI training data, evals and RL environments by email engagement; tensortest.com, its llms.txt and sitemap list no developer docs or API, and the only app host (app.tensortest.com) is a 401-gated customer app with no published API.
  evidence:
  - status: 200
    url: https://tensortest.com/
  - status: 200
    url: https://tensortest.com/llms.txt
  - status: 401
    url: https://app.tensortest.com/
  - status: 404
    url: https://neurips.tensortest.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: TensorTest (also written Tensor Test; legally Ritivel Labs, Inc., Y Combinator W26) is a San Francisco company that supplies AI labs, robotics companies and enterprises with pre-training and post-training datasets, real-world production work traces, agent evaluation suites with expert-calibrated verifiers, reinforcement-learning environments and embedded domain-expert staffing. It publishes benchmarks such as TimelineBench and CharacterBench and releases datasets on Hugging Face, but operates no public developer API.
image: https://tensortest.com/og.png
layout: provider
modified: '2026-12-24'
name: TensorTest
nav: Providers
network: true
overview: 'TensorTest is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Training Data, Evaluation, and Reinforcement Learning.


  TensorTest''s developer surface includes engineering blog and 7 more developer resources.'
plans:
- name: TensorTest Plans Pricing
  plan_count: 0
  slug: tensortest-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: TensorTest Rate Limits
  slug: tensortest-rate-limits
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 6.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.82
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TensorTest Domain Security
  slug: tensortest-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tensortest
tags:
- Company
- Artificial Intelligence
- Training Data
- Evaluation
- Reinforcement Learning
- Benchmarks
- Datasets
website: https://tensortest.com/
---
