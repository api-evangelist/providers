---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/postgresml/plans/postgresml-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postgresml-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://postgresml.org
- group: start
  title: ''
  type: DeveloperPortal
  url: https://postgresml.org/docs
- group: docs
  title: ''
  type: Documentation
  url: https://postgresml.org/docs
- group: company
  title: ''
  type: Blog
  url: https://postgresml.org/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://postgresml.org/pricing
- group: start
  title: ''
  type: SignUp
  url: https://postgresml.org/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postgresml.org/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postgresml.org/privacy
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/DmyJP3qJ7U
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/postgresml
- group: build
  href: https://artifacts.apis.io/postgresml/packages/postgresml-packages.yml
  title: ''
  type: Packages
  url: packages/postgresml-packages.yml
- group: build
  href: https://artifacts.apis.io/postgresml/packages/postgresml-packages.yml
  title: ''
  type: SDKs
  url: packages/postgresml-packages.yml
- group: auth
  href: https://artifacts.apis.io/postgresml/authentication/postgresml-authentication.yml
  title: ''
  type: Authentication
  url: authentication/postgresml-authentication.yml
- group: design
  href: https://artifacts.apis.io/postgresml/conventions/postgresml-conventions.yml
  title: ''
  type: Conventions
  url: conventions/postgresml-conventions.yml
- group: auth
  href: https://artifacts.apis.io/postgresml/security/postgresml-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postgresml-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/postgresml/well-known/postgresml-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postgresml-well-known.yml
- group: agent
  href: https://artifacts.apis.io/postgresml/llms/postgresml-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postgresml-llms.txt
created: '2026-07-17'
description: PostgresML brings machine learning and AI into PostgreSQL. Using the open-source pgml extension it runs embedding generation, LLM inference, vector search, and classic supervised learning (regression, classification, clustering) directly inside the database, so applications index, filter, and rank vectors and generate fact-based, real-time outputs without operating a separate ML or vector stack. It is consumed as SQL over the Postgres wire protocol and through the first-party Korvus SDK (Python, JavaScript, Rust, and C bindings), which unifies the entire RAG pipeline into a single database query. PostgresML Cloud offers managed serverless and dedicated Postgres databases with the extensions pre-installed, and PgCat provides connection pooling, sharding, and failover. There is no REST/HTTP API; authentication is a standard PostgreSQL connection string. Backed by Amplify Partners.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/postgresml.png
layout: provider
modified: '2026-07-20'
name: PostgresML
nav: Providers
network: true
overview: 'PostgresML is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Vector Search, and Embeddings.


  PostgresML''s developer surface includes documentation, engineering blog, pricing, signup flow, support, authentication, and 12 more developer resources.'
plans:
- name: PostgresML Plans Pricing
  plan_count: 5
  slug: postgresml-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.98
      facet: regulatory
      mean: 15.1
      score: 8.6
      weight: 0.15
    base: 21.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.65
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 43.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 33.7
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 20.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/postgresml/postgresml-2026-09-02T151830.png
security:
- kind: authentication
  name: PostgresML Authentication
  slug: postgresml-authentication
  summary_line: connection-string · 1 scheme
- kind: domain-security
  name: PostgresML Domain Security
  slug: postgresml-domain-security
  summary_line: TLSv1.3
slug: postgresml
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Vector Search
- Embeddings
- PostgreSQL
- RAG
- LLM
- Database
website: https://postgresml.org
---
