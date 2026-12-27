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
    cli: quarter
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
  score: 3.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Per-tenant REST API for the Chariot AI operations platform, organized as versioned microservice paths under /api/{service}/{version}/ — identity, training, evaluation, notification, catalog, serve and
  name: Chariot Platform API
  slug: chariot-platform-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@striveworks
- group: company
  title: ''
  type: BlogRSS
  url: https://medium.com/feed/@striveworks
- group: auth
  href: https://artifacts.apis.io/striveworks/security/striveworks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/striveworks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.striveworks.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://production.chariot.striveworks.us/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://production.chariot.striveworks.us/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://production.chariot.striveworks.us/docs/sdk_api_docs/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://production.chariot.striveworks.us/docs/sdk/sdk
- group: company
  title: ''
  type: Blog
  url: https://www.striveworks.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Striveworks
- group: operate
  title: ''
  type: ChangeLog
  url: https://production.chariot.striveworks.us/docs/release_notes/notes
- group: auth
  href: https://artifacts.apis.io/striveworks/authentication/striveworks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/striveworks-authentication.yml
- group: design
  href: https://artifacts.apis.io/striveworks/conventions/striveworks-conventions.yml
  title: ''
  type: Conventions
  url: conventions/striveworks-conventions.yml
- group: design
  href: https://artifacts.apis.io/striveworks/lifecycle/striveworks-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/striveworks-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/striveworks/conformance/striveworks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/striveworks-conformance.yml
- group: build
  href: https://artifacts.apis.io/striveworks/cli/striveworks-cli.yml
  title: ''
  type: CLI
  url: cli/striveworks-cli.yml
- group: build
  href: https://artifacts.apis.io/striveworks/packages/striveworks-packages.yml
  title: ''
  type: Packages
  url: packages/striveworks-packages.yml
- group: build
  href: https://artifacts.apis.io/striveworks/packages/striveworks-packages.yml
  title: ''
  type: SDKs
  url: packages/striveworks-packages.yml
- group: agent
  href: https://artifacts.apis.io/striveworks/llms/striveworks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/striveworks-llms.txt
- group: company
  title: ''
  type: Careers
  url: https://job-boards.greenhouse.io/striveworks
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/striveworks_stock/
created: '2026-08-05'
description: 'Striveworks is an Austin, Texas enterprise AI operations (AIOps) company whose platform, Chariot, lets organizations build, deploy, monitor and continuously retrain machine-learning models — in hours rather than months — across cloud, on-premises, disconnected and edge environments. Chariot covers the full model lifecycle: dataset management and versioning, AI-assisted annotation, code-free and custom-code training, a model catalog with model cards and staging, evaluation and model comparison, inference servers and pluggable inference engines (vLLM, TorchServe, KServe v2, OpenAI-compatible and Hugging Face), an inference store for querying production predictions, drift detection and monitoring, and an alpha agentic-workflows framework that runs guard-railed AI agents wired to remote MCP servers. Programmatic access is through a per-tenant REST API secured with OAuth 2.0 client credentials, a first-party Python SDK (chariot-client) and the `chariot` CLI. Striveworks works heavily
  with US defense and federal customers, including US Army and US Navy AI programs.'
image: https://cdn.prod.website-files.com/687f6a68c97e16777c3d2778/689f6daf828285a886335b48_open%20graph.png
layout: provider
modified: '2026-10-06'
name: Striveworks
nav: Providers
network: true
overview: 'Striveworks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, MLOps, and AIOps.


  Striveworks'' developer surface includes engineering blog, documentation, API reference, getting-started guide, changelog, authentication, CLI, and 14 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.26
      facet: regulatory
      mean: 13.3
      score: 11.6
      weight: 0.15
    base: 25.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.2
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 67.4
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 25.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/striveworks/striveworks-2026-09-02T161017.png
security:
- kind: authentication
  name: Striveworks Authentication
  slug: striveworks-authentication
  summary_line: oauth2/http/mutualTLS · 3 schemes
- kind: domain-security
  name: Striveworks Domain Security
  slug: striveworks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: striveworks
tags:
- Company
- Artificial Intelligence
- Machine Learning
- MLOps
- AIOps
- Model Deployment
- Model Monitoring
- Inference
- Data Annotation
- Computer Vision
- Agentic Workflows
- Defense
- GovTech
- Edge Computing
website: https://www.striveworks.com/
---
