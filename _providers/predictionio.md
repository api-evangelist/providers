---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'REST API for importing and querying event data used to train prediction engines. Authenticated with a per-app access key passed as the accessKey query parameter; JSON request/response with .json path '
  name: PredictionIO Event Server API
  slug: predictionio-event-server-api
- description: REST API exposed by a deployed prediction engine that responds to prediction queries in real time (POST /queries.json). Unauthenticated by default.
  name: PredictionIO Engine Query API
  slug: predictionio-engine-query-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/predictionio/security/predictionio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/predictionio-domain-security.yml
- group: other
  title: Salesforce
  type: ParentCompany
  url: https://apis.io/providers/salesforce/
- group: company
  title: ''
  type: Website
  url: https://predictionio.apache.org
- group: docs
  title: ''
  type: Documentation
  url: https://predictionio.apache.org/start/
- group: docs
  title: ''
  type: APIReference
  url: https://predictionio.apache.org/datacollection/eventapi/
- group: start
  title: ''
  type: GettingStarted
  url: https://predictionio.apache.org/start/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache/predictionio
- group: build
  href: https://artifacts.apis.io/predictionio/packages/predictionio-packages.yml
  title: ''
  type: SDKs
  url: packages/predictionio-packages.yml
- group: build
  href: https://artifacts.apis.io/predictionio/packages/predictionio-packages.yml
  title: ''
  type: Packages
  url: packages/predictionio-packages.yml
- group: auth
  href: https://artifacts.apis.io/predictionio/authentication/predictionio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/predictionio-authentication.yml
- group: design
  href: https://artifacts.apis.io/predictionio/conventions/predictionio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/predictionio-conventions.yml
- group: design
  href: https://artifacts.apis.io/predictionio/lifecycle/predictionio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/predictionio-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/predictionio/lifecycle/predictionio-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/predictionio-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/predictionio/well-known/predictionio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/predictionio-well-known.yml
created: '2026-07-17'
description: Apache PredictionIO is an open source machine learning server that lets developers and data scientists build, deploy, and serve predictive engines as web services. Originally the commercial product prediction.io from TappingStone, it was acquired by Salesforce in 2016, donated to the Apache Software Foundation, and graduated as a top-level Apache project before being retired to the Apache Attic. It exposes a REST-based Event Server for collecting event data and an Engine Query API for real-time predictions, built on Apache Spark, MLlib, HBase, Elasticsearch, and Akka HTTP, with official SDKs for Python, Ruby, PHP, and Scala/Java. This profile enriches the original portfolio-lead stub.
image: https://predictionio.apache.org/images/logos/logo.png
layout: provider
modified: '2026-07-20'
name: PredictionIO
nav: Providers
network: true
overview: 'PredictionIO is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Machine Learning, Artificial Intelligence, Predictive Analytics, and Recommendation Engine.


  PredictionIO''s developer surface includes documentation, API reference, getting-started guide, authentication, and 10 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/predictionio/predictionio-2026-09-02T151912.png
security:
- kind: authentication
  name: PredictionIO Authentication
  slug: predictionio-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PredictionIO Domain Security
  slug: predictionio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: predictionio
tags:
- Company
- Machine Learning
- Artificial Intelligence
- Predictive Analytics
- Recommendation Engine
- Open Source
- Apache
- Event Server
- Retired
website: https://predictionio.apache.org
---
