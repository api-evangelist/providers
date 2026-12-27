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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.4
  scored_at: '2026-12-26'
api_count: 11
apis:
- description: Open Neural Network Exchange (ONNX) is an open format for representing deep learning models, enabling interoperability between AI frameworks.
  name: ONNX
  slug: onnx
- description: Milvus is an open source vector database built for scalable similarity search, supporting embedding-based AI applications.
  name: Milvus
  slug: milvus
- description: Horovod is a distributed deep learning training framework for TensorFlow, Keras, PyTorch, and Apache MXNet.
  name: Horovod
  slug: horovod
- description: Flyte is a production-grade, cloud-native workflow orchestration platform for data and machine learning processes.
  name: Flyte
  slug: flyte
- description: Kedro is a Python framework for creating reproducible, maintainable, and modular data science code.
  name: Kedro
  slug: kedro
- description: OpenLineage is an open standard and API for collecting lineage metadata across data pipelines.
  name: OpenLineage
  slug: openlineage
- description: Marquez is an open source metadata service for the collection, aggregation, and visualization of a data ecosystem's metadata.
  name: Marquez
  slug: marquez
- description: Egeria is the world's first open source metadata standard for enterprise data management, enabling unified governance and discovery.
  name: Egeria
  slug: egeria
- description: ART (Adversarial Robustness Toolbox) provides tools for evaluating and defending machine learning models against adversarial threats.
  name: Adversarial Robustness Toolbox
  slug: adversarial-robustness-toolbox
- description: Delta Lake is an open source storage layer that brings ACID transactions and reliability to data lakes.
  name: Delta Lake
  slug: delta-lake
- description: Feast is an open source feature store for machine learning, providing consistent feature serving across training and inference.
  name: Feast
  slug: feast
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/lf-ai-and-data/plans/lf-ai-and-data-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lf-ai-and-data-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lf-ai-and-data/rate-limits/lf-ai-and-data-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lf-ai-and-data-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lf-ai-and-data/finops/lf-ai-and-data-finops.yml
  title: ''
  type: FinOps
  url: finops/lf-ai-and-data-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/onnx/onnx/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/onnx/onnx/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/onnx/onnx/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/onnx/onnx/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/onnx/onnx/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/onnx/onnx/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/lf-ai-and-data/security/lf-ai-and-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lf-ai-and-data-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lfai
- group: docs
  title: LF AI and Data Documentation
  type: Documentation
  url: https://lfaidata.foundation/projects/
- group: build
  title: LF AI and Data GitHub
  type: GitHubOrg
  url: https://github.com/lfai
- group: company
  title: LF AI and Data Website
  type: Website
  url: https://lfaidata.foundation/
- group: other
  title: LF AI and Data Projects List
  type: ProjectsList
  url: https://lfaidata.foundation/projects/
- group: company
  title: ''
  type: Blog
  url: https://lfaidata.foundation/feed/
created: '2026-03-16'
description: The LF AI & Data Foundation is a Linux Foundation umbrella that advances open source artificial intelligence, machine learning, and data projects. It hosts 80+ projects spanning graduated, incubation, and sandbox stages, including ONNX, Milvus, Horovod, Flyte, Kedro, Pyro, Egeria, OpenLineage, Marquez, and the Adversarial Robustness Toolbox, fostering scalable, trustworthy, and interoperable AI and data solutions.
finops:
- has_sources: false
  method: generated
  name: LF AI and Data Finops
  primary_unit: request
  service_category: API
  slug: lf-ai-and-data-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lf-ai-and-data.png
layout: provider
modified: '2026-04-28'
name: LF AI and Data
nav: Providers
network: true
overview: 'LF AI and Data is listed with 11 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Machine Learning, Data, Linux Foundation, and Open Source.


  LF AI and Data''s developer surface includes documentation, engineering blog, and 14 more developer resources.'
plans:
- name: LF AI and Data Plans Pricing
  plan_count: 3
  slug: lf-ai-and-data-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 5
  name: LF AI and Data Rate Limits
  slug: lf-ai-and-data-rate-limits
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 15.1
      score: 6.2
      weight: 0.15
    - against: base
      contribution: 8.48
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 15.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.35
  coverage:
    artifact_dirs: 8
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 69.6
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 22.3
  provenance: null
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lf-ai-and-data/lf-ai-and-data-2026-06-20T184449.png
security:
- kind: domain-security
  name: LF AI and Data Domain Security
  slug: lf-ai-and-data-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lf-ai-and-data
tags:
- Artificial Intelligence
- Machine Learning
- Data
- Linux Foundation
- Open Source
- MLOps
website: https://lfaidata.foundation/
---
