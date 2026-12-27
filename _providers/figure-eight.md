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
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.appen.com/v1
  baseurl_source: declared
  description: Manage account info.
  name: Figure Eight Account Info API
  slug: figure-eight-account-info-api
- baseURL: https://api.appen.com/v1
  baseurl_source: declared
  description: Create and update jobs.
  name: Figure Eight Job Create/Update API
  slug: figure-eight-job-create-update-api
- baseURL: https://api.appen.com/v1
  baseurl_source: declared
  description: Read and Update the Ontology for a job
  name: Figure Eight Job Ontology API
  slug: figure-eight-job-ontology-api
- baseURL: https://api.appen.com/v1
  baseurl_source: declared
  description: Request rows, judgments, and reports.
  name: Figure Eight Job Results API
  slug: figure-eight-job-results-api
- baseURL: https://api.appen.com/v1
  baseurl_source: declared
  description: Control job status.
  name: Figure Eight Job Status API
  slug: figure-eight-job-status-api
- baseURL: https://api.appen.com/v1
  baseurl_source: declared
  description: Load data to jobs and work with that data.
  name: Figure Eight Manage Job Data API
  slug: figure-eight-manage-job-data-api
- baseURL: https://api.appen.com/v1
  baseurl_source: declared
  description: Manage various job settings.
  name: Figure Eight Manage Job Settings API
  slug: figure-eight-manage-job-settings-api
- baseURL: https://api.appen.com/v1
  baseurl_source: declared
  description: Monitor contributor status and settings.
  name: Figure Eight Monitor Contributors API
  slug: figure-eight-monitor-contributors-api
- baseURL: https://api.appen.com/v1
  baseurl_source: declared
  description: Upload data to run through a Workflow. Download reports.
  name: Figure Eight Workflow Data Upload/Download API
  slug: figure-eight-workflow-data-upload-download-api
- baseURL: https://api.appen.com/v1
  baseurl_source: declared
  description: Rules for routing data
  name: Figure Eight Workflow Filter Rules API
  slug: figure-eight-workflow-filter-rules-api
- baseURL: https://api.appen.com/v1
  baseurl_source: declared
  description: Manage Workflow Step Routes
  name: Figure Eight Workflow Step Routes API
  slug: figure-eight-workflow-step-routes-api
- baseURL: https://api.appen.com/v1
  baseurl_source: declared
  description: Manage Workflow Steps
  name: Figure Eight Workflow Steps API
  slug: figure-eight-workflow-steps-api
- baseURL: https://api.appen.com/v1
  baseurl_source: declared
  description: Copy, launch, pause and resume workflows, check status and configuration values
  name: Figure Eight Workflows API
  slug: figure-eight-workflows-api
artifact_total: 30
asyncapis:
- description: ''
  name: Figure Eight Webhooks
  slug: figure-eight-webhooks
collections:
- collection_type: open
  name: Appen Platform Account Info API
  slug: open-figure-eight-account-info-api
- collection_type: open
  name: Appen Platform Account Info Job Create/Update API
  slug: open-figure-eight-job-create-update-api
- collection_type: open
  name: Appen Platform Account Info Job Ontology API
  slug: open-figure-eight-job-ontology-api
- collection_type: open
  name: Appen Platform Account Info Job Results API
  slug: open-figure-eight-job-results-api
- collection_type: open
  name: Appen Platform Account Info Job Status API
  slug: open-figure-eight-job-status-api
- collection_type: open
  name: Appen Platform Account Info Manage Job Data API
  slug: open-figure-eight-manage-job-data-api
- collection_type: open
  name: Appen Platform Account Info Manage Job Settings API
  slug: open-figure-eight-manage-job-settings-api
- collection_type: open
  name: Appen Platform Account Info Monitor Contributors API
  slug: open-figure-eight-monitor-contributors-api
- collection_type: open
  name: Appen Platform Account Info Workflow Data Upload/Download API
  slug: open-figure-eight-workflow-data-upload-download-api
- collection_type: open
  name: Appen Platform Account Info Workflow Filter Rules API
  slug: open-figure-eight-workflow-filter-rules-api
- collection_type: open
  name: Appen Platform Account Info Workflow Step Routes API
  slug: open-figure-eight-workflow-step-routes-api
- collection_type: open
  name: Appen Platform Account Info Workflow Steps API
  slug: open-figure-eight-workflow-steps-api
- collection_type: open
  name: Appen Platform Account Info Workflows API
  slug: open-figure-eight-workflows-api
common:
- group: other
  href: https://artifacts.apis.io/figure-eight/overlays/figure-eight-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/figure-eight-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/figure-eight/security/figure-eight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/figure-eight-domain-security.yml
- group: docs
  title: ''
  type: APIReference
  url: https://app.swaggerhub.com/apis-docs/CrowdFlower/FigureEightAPI/1.0.0
- group: docs
  title: ''
  type: Documentation
  url: http://crowdflower.github.io/CML/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CrowdFlower
- group: build
  href: https://artifacts.apis.io/figure-eight/packages/figure-eight-packages.yml
  title: ''
  type: Packages
  url: packages/figure-eight-packages.yml
- group: build
  href: https://artifacts.apis.io/figure-eight/packages/figure-eight-packages.yml
  title: ''
  type: SDKs
  url: packages/figure-eight-packages.yml
- group: auth
  href: https://artifacts.apis.io/figure-eight/authentication/figure-eight-authentication.yml
  title: ''
  type: Authentication
  url: authentication/figure-eight-authentication.yml
- group: design
  href: https://artifacts.apis.io/figure-eight/conventions/figure-eight-conventions.yml
  title: ''
  type: Conventions
  url: conventions/figure-eight-conventions.yml
- group: design
  href: https://artifacts.apis.io/figure-eight/errors/figure-eight-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/figure-eight-problem-types.yml
- group: design
  href: https://artifacts.apis.io/figure-eight/lifecycle/figure-eight-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/figure-eight-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/figure-eight/conformance/figure-eight-conformance.yml
  title: ''
  type: Conformance
  url: conformance/figure-eight-conformance.yml
- group: design
  href: https://artifacts.apis.io/figure-eight/data-model/figure-eight-data-model.yml
  title: ''
  type: DataModel
  url: data-model/figure-eight-data-model.yml
- group: agent
  href: https://artifacts.apis.io/figure-eight/mcp/figure-eight-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/figure-eight-mcp.yml
- group: agent
  href: https://artifacts.apis.io/figure-eight/llms/figure-eight-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/figure-eight-llms.txt
- group: agent
  href: https://artifacts.apis.io/figure-eight/well-known/figure-eight-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/figure-eight-well-known.yml
created: '2026-07-17'
description: Figure Eight (formerly CrowdFlower, and originally Dolores Labs) was a human-in-the-loop machine learning and artificial intelligence company founded in San Francisco in 2007 by Lukas Biewald and Chris Van Pelt. Its platform turned unlabeled text, image, audio, and video into high-quality AI training data by combining automation with a distributed contributor workforce. The company exposed a RESTful, key-authenticated JSON API for programmatically creating, configuring, launching, and monitoring annotation jobs and multi-step workflows, and for downloading aggregated judgments and reports. Figure Eight was acquired by Appen in March 2019 for up to $300M; by 2020 its assets were fully integrated into Appen and the API is now served as the Appen Platform API at api.appen.com. This profile captures that surviving API surface. figure-eight.com now redirects to appen.com.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/figure-eight.png
layout: provider
modified: '2026-07-19'
name: Figure Eight
nav: Providers
network: true
overview: 'Figure Eight publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account Info API, Job Create/Update API, Job Ontology API, and 10 more. Tagged areas include Company, Artificial Intelligence, Machine Learning, Data Labeling, and Data Annotation.


  The Figure Eight catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Figure Eight''s developer surface includes API reference, documentation, authentication, and 13 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Figure Eight API Rules
  rule_count: 55
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 10
  slug: figure-eight-rules
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.73
  coverage:
    artifact_dirs: 20
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 57.3
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 29.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/figure-eight/figure-eight-2026-07-25T214447.png
security:
- kind: authentication
  name: Figure Eight Authentication
  slug: figure-eight-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Figure Eight Domain Security
  slug: figure-eight-domain-security
  summary_line: TLSv1.3 · DMARC
slug: figure-eight
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Data Labeling
- Data Annotation
- Training Data
- Human-in-the-loop
- Crowdsourcing
- Acquired
---
