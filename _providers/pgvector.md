---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://github.com/pgvector/pgvector
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/pgvector/pgvector
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pgvector
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/pgvector/pgvector#readme
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/pgvector/pgvector#reference
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/pgvector/pgvector#getting-started
- group: operate
  title: ''
  type: Support
  url: https://github.com/pgvector/pgvector/issues
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/pgvector/pgvector/blob/master/CHANGELOG.md
- group: commercial
  title: ''
  type: License
  url: https://github.com/pgvector/pgvector/blob/master/LICENSE
- group: build
  href: https://artifacts.apis.io/pgvector/packages/pgvector-packages.yml
  title: ''
  type: Packages
  url: packages/pgvector-packages.yml
- group: build
  href: https://artifacts.apis.io/pgvector/packages/pgvector-packages.yml
  title: ''
  type: SDKs
  url: packages/pgvector-packages.yml
- group: operate
  href: https://artifacts.apis.io/pgvector/changelog/pgvector-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pgvector-changelog.yml
- group: design
  href: https://artifacts.apis.io/pgvector/lifecycle/pgvector-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pgvector-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pgvector/data-model/pgvector-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pgvector-data-model.yml
- group: design
  href: https://artifacts.apis.io/pgvector/conventions/pgvector-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pgvector-conventions.yml
- group: design
  href: https://artifacts.apis.io/pgvector/errors/pgvector-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pgvector-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pgvector/conformance/pgvector-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pgvector-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/pgvector/plans/pgvector-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pgvector-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/pgvector/llms/pgvector-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pgvector-llms.txt
- group: agent
  href: https://artifacts.apis.io/pgvector/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/pgvector/terms/pgvector-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pgvector-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/pgvector/data-license/pgvector-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pgvector-data-license.yml
created: '2026-08-27'
description: 'pgvector is an open-source PostgreSQL extension for vector similarity search, created and maintained by Andrew Kane. It adds vector, halfvec and sparsevec data types, six distance operators (L2, inner product, cosine, L1, Hamming, Jaccard) and two approximate-nearest-neighbour index access methods (HNSW and IVFFlat) to a Postgres server, so embeddings live beside the rest of an application''s data with full ACID semantics, JOINs, point-in-time recovery and existing backup and replication tooling. It is not a service and exposes no HTTP API: the interface is SQL, the contract is the extension''s own installation DDL, and consumers reach it through an ordinary Postgres driver. The project also publishes first-party client libraries for seventeen languages, which handle vector encoding for each language''s Postgres driver.'
image: https://avatars.githubusercontent.com/u/98363230?v=4
layout: provider
modified: '2026-08-27'
name: pgvector
nav: Providers
network: true
overview: 'pgvector is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Vector Search, Database, Open Source, and PostgreSQL.


  pgvector''s developer surface includes documentation, API reference, getting-started guide, support, changelog, and 17 more developer resources.'
plans:
- name: pgvector Plans Pricing
  plan_count: 0
  slug: pgvector-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 18.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.5
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 41.3
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 16.5
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pgvector/pgvector-2026-09-02T151129.png
skill_count: 2
skills:
- name: pgvector-quantized-search
  slug: pgvector-quantized-search
  url: https://artifacts.apis.io/pgvector/skills/pgvector-quantized-search.md
- name: pgvector-semantic-search
  slug: pgvector-semantic-search
  url: https://artifacts.apis.io/pgvector/skills/pgvector-semantic-search.md
slug: pgvector
tags:
- Artificial Intelligence
- Vector Search
- Database
- Open Source
- PostgreSQL
- Search
- Embeddings
- Extensions
- Company
---
