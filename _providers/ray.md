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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
    consent_identity: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 1
  name: Ray Agentic Access
  operation_count: 6
  slug: ray-agentic-access
  summary_line: 6 operations · 2 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: REST API on the Ray head node for submitting, listing, inspecting, and stopping Ray jobs, plus streaming logs. Default base URL is http://<head-node>:8265/api/jobs/. Open-source clusters are typically
  name: Ray Jobs REST API
  slug: jobs-api
- description: Internal REST API powering the Ray Dashboard, exposing endpoints for nodes, actors, tasks, placement groups, runtime environments, and cluster events. Same base URL as the Jobs API (http://<head>:8265
  name: Ray Dashboard API
  slug: dashboard-api
- description: HTTP interface for invoking models and applications deployed via Ray Serve. Each deployed application is exposed as an HTTP endpoint on the Serve HTTP proxy (default port 8000); authentication and rou
  name: Ray Serve HTTP API
  slug: serve-api
- baseURL: http://127.0.0.1:8265/api
  baseurl_source: declared
  description: The Jobs API from Ray — 4 operation(s) for jobs.
  name: Ray Jobs API
  slug: ray-jobs-api
- baseURL: http://127.0.0.1:8265/api
  baseurl_source: declared
  description: The Version API from Ray — 1 operation(s) for version.
  name: Ray Version API
  slug: ray-version-api
artifact_total: 11
collections:
- collection_type: open
  name: Ray REST Jobs API
  slug: open-ray-jobs-api
- collection_type: open
  name: Ray REST Jobs Version API
  slug: open-ray-version-api
- collection_type: open
  name: Ray Jobs REST API
  slug: open-ray
common:
- group: operate
  title: ''
  type: Releases
  url: https://github.com/ray-project/ray/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/ray-project/ray/blob/master/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/ray-project/ray/blob/master/CONTRIBUTING.rst
- group: agent
  href: https://artifacts.apis.io/ray/agentic-access/ray-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ray-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ray/security/ray-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ray-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ray.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ray.io
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/ray-project/ray
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ray-project
- group: other
  title: ''
  type: Anyscale
  url: https://www.anyscale.com
- group: operate
  title: ''
  type: Slack
  url: https://www.ray.io/community
- group: operate
  title: ''
  type: Forums
  url: https://discuss.ray.io
- group: company
  title: ''
  type: Blog
  url: https://www.anyscale.com/blog
- group: operate
  title: ''
  type: Issues
  url: https://github.com/ray-project/ray/issues
- group: commercial
  title: ''
  type: License
  url: https://github.com/ray-project/ray/blob/master/LICENSE
- group: commercial
  href: https://artifacts.apis.io/ray/terms/ray-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ray-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/ray/data-license/ray-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ray-data-license.yml
created: '2026-05-11'
description: Ray is an open-source unified compute framework, stewarded by Anyscale, that scales Python and AI workloads from a laptop to a cluster. It consists of Ray Core (a distributed runtime) and a set of AI libraries (Ray Train, Ray Data, Ray Tune, Ray Serve, RLlib) for training, batch inference, hyperparameter search, and model serving. Ray clusters expose a Dashboard and Jobs REST API on the head node (default port 8265) for submitting jobs, inspecting actors and tasks, and serving deployed applications via Ray Serve HTTP endpoints.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ray.png
layout: provider
modified: '2026-05-11'
name: Ray
nav: Providers
network: true
overview: 'Ray publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Jobs API, Version API, and 3 more. Tagged areas include Distributed Computing, Machine Learning, AI Infrastructure, Python, and Model Serving.


  The Ray catalog on APIs.io includes 1 Spectral governance ruleset.


  Ray''s developer surface includes documentation, engineering blog, and 15 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Ray API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: ray-rules
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    - against: base
      contribution: 5.44
      facet: open_source
      score: 85.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.14
  coverage:
    artifact_dirs: 13
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 43.3
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 28.6
  open_source:
    applies: true
    score: 85.0
  previous_composite: 34.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ray/ray-2026-06-20T192611.png
security:
- kind: domain-security
  name: Ray Domain Security
  slug: ray-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ray
tags:
- Distributed Computing
- Machine Learning
- AI Infrastructure
- Python
- Model Serving
- Open Source
- Compute
website: https://www.ray.io
---
