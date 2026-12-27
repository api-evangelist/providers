---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
- group: auth
  href: https://artifacts.apis.io/spiral/security/spiral-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spiral-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spiraldb.com
- group: company
  title: ''
  type: Blog
  url: https://spiral.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spiraldb
- group: build
  href: https://artifacts.apis.io/spiral/packages/spiral-packages.yml
  title: ''
  type: Packages
  url: packages/spiral-packages.yml
- group: build
  href: https://artifacts.apis.io/spiral/packages/spiral-packages.yml
  title: ''
  type: SDKs
  url: packages/spiral-packages.yml
created: '2026-07-17'
description: Spiral (SpiralDB) is a multimodal data platform built for the "machine consumer" — frontier AI systems and agents. It unifies video, images, audio, embeddings, point clouds, sensor streams, tables, and text under one query language and coordinate-frame system, serving everything from raw bytes to model-ready tensors at machine-scale throughput for pretraining pipelines and agentic access. Spiral is the creator of Vortex, a high-performance extensible columnar data format (100x faster random access and 10-20x faster scans vs. Apache Parquet) now incubating under the Linux Foundation, along with the FastLanes, FSST, and ALP compression libraries. The hosted Spiral warehouse is currently invite-only (Request Access); the public developer surface today is the open-source Vortex ecosystem (Python and Rust bindings). Backed by Amplify Partners and General Catalyst.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spiral.png
layout: provider
modified: '2026-07-21'
name: Spiral
nav: Providers
network: true
overview: 'Spiral is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, Data, Data Infrastructure, and Columnar Format.


  Spiral''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.07
      facet: regulatory
      mean: 17.9
      score: 4.1
      weight: 0.15
    base: 8.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.95
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 6.0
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
screenshot: https://apis.io/screenshots/spiral/spiral-2026-09-02T160442.png
security:
- kind: domain-security
  name: Spiral Domain Security
  slug: spiral-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: spiral
tags:
- Company
- Developer Tools
- Data
- Data Infrastructure
- Columnar Format
- Multimodal AI
- Machine Learning
- Open Source
website: https://spiraldb.com
---
