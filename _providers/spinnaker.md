---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bound
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Spinnaker Agentic Access
  operation_count: 23
  slug: spinnaker-agentic-access
  summary_line: 23 operations · 7 acting
api_count: 1
apis:
- baseURL: http://localhost:8084
  baseurl_source: spec
  description: Application management operations for Spinnaker application lifecycle including creation, retrieval, and pipeline access
  name: Spinnaker Applications API
  slug: spinnaker-applications-api
- baseURL: http://localhost:8084
  baseurl_source: spec
  description: CI build service integration for discovering build masters, jobs, and build artifacts
  name: Spinnaker Build Services API
  slug: spinnaker-build-services-api
- baseURL: http://localhost:8084
  baseurl_source: spec
  description: Cloud cluster and server group operations for managing deployment targets across cloud providers
  name: Spinnaker Clusters API
  slug: spinnaker-clusters-api
- baseURL: http://localhost:8084
  baseurl_source: spec
  description: Cloud image discovery and management across cloud providers and regions
  name: Spinnaker Images API
  slug: spinnaker-images-api
- baseURL: http://localhost:8084
  baseurl_source: spec
  description: Load balancer management operations for cloud load balancing resources across supported cloud providers
  name: Spinnaker Load Balancers API
  slug: spinnaker-load-balancers-api
- baseURL: http://localhost:8084
  baseurl_source: spec
  description: Pipeline definition and execution management including saving pipeline configurations, triggering runs, and controlling execution state
  name: Spinnaker Pipelines API
  slug: spinnaker-pipelines-api
- baseURL: http://localhost:8084
  baseurl_source: spec
  description: Spinnaker project management for grouping applications and pipelines into organizational units
  name: Spinnaker Projects API
  slug: spinnaker-projects-api
- baseURL: http://localhost:8084
  baseurl_source: spec
  description: Cross-entity search for finding applications, clusters, and other Spinnaker-managed resources
  name: Spinnaker Search API
  slug: spinnaker-search-api
- baseURL: http://localhost:8084
  baseurl_source: spec
  description: Task management for tracking long-running Spinnaker operations and checking their completion status
  name: Spinnaker Tasks API
  slug: spinnaker-tasks-api
artifact_total: 33
collections:
- collection_type: open
  name: Spinnaker Gate Applications API
  slug: open-spinnaker-applications-api
- collection_type: open
  name: Spinnaker Gate Applications Build Services API
  slug: open-spinnaker-build-services-api
- collection_type: open
  name: Spinnaker Gate Applications Clusters API
  slug: open-spinnaker-clusters-api
- collection_type: open
  name: Spinnaker Gate API
  slug: open-spinnaker-gate
- collection_type: open
  name: Spinnaker Gate Applications Images API
  slug: open-spinnaker-images-api
- collection_type: open
  name: Spinnaker Gate Applications Load Balancers API
  slug: open-spinnaker-load-balancers-api
- collection_type: open
  name: Spinnaker Gate Applications Pipelines API
  slug: open-spinnaker-pipelines-api
- collection_type: open
  name: Spinnaker Gate Applications Projects API
  slug: open-spinnaker-projects-api
- collection_type: open
  name: Spinnaker Gate Applications Search API
  slug: open-spinnaker-search-api
- collection_type: open
  name: Spinnaker Gate Applications Tasks API
  slug: open-spinnaker-tasks-api
common:
- group: commercial
  href: https://artifacts.apis.io/spinnaker/plans/spinnaker-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spinnaker-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spinnaker/rate-limits/spinnaker-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spinnaker-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spinnaker/finops/spinnaker-finops.yml
  title: ''
  type: FinOps
  url: finops/spinnaker-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.spinnaker.io/feed
- group: other
  href: https://artifacts.apis.io/spinnaker/capabilities/spinnaker-capability-edges.yml
  title: Spinnaker Business Capability Map
  type: CapabilityMap
  url: capabilities/spinnaker-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/spinnaker/gate/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/spinnaker/gate/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/spinnaker/.github/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/spinnaker/.github/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/spinnaker/gate/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/spinnaker/agentic-access/spinnaker-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spinnaker-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spinnaker/security/spinnaker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spinnaker-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spinnaker/authentication/spinnaker-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spinnaker-authentication.yml
- group: auth
  href: https://artifacts.apis.io/spinnaker/scopes/spinnaker-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/spinnaker-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spinnaker-cd
- group: company
  title: ''
  type: Website
  url: https://spinnaker.io/
- group: docs
  title: ''
  type: Documentation
  url: https://spinnaker.io/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spinnaker
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/spinnaker/spinnaker
- group: operate
  title: ''
  type: Community
  url: https://spinnaker.io/community/
- group: operate
  title: ''
  type: Slack
  url: https://join.spinnaker.io/
- group: company
  title: ''
  type: Blog
  url: https://spinnaker.io/blog/
- group: operate
  title: ''
  type: RoadMap
  url: https://github.com/spinnaker/governance/tree/master/rfc
- group: operate
  title: ''
  type: ChangeLog
  url: https://spinnaker.io/changelogs/
- group: docs
  href: https://artifacts.apis.io/spinnaker/openapi/_original/spinnaker-gate-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/spinnaker-gate-openapi.yml
- group: design
  href: https://artifacts.apis.io/spinnaker/rules/spinnaker-rules.yml
  title: ''
  type: SpectralRules
  url: rules/spinnaker-rules.yml
- group: design
  href: https://artifacts.apis.io/spinnaker/vocabulary/spinnaker-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spinnaker-vocabulary.yml
created: '2026-03-26'
description: Spinnaker is an open source multi-cloud continuous delivery platform for releasing software changes with high velocity and confidence. Originally developed at Netflix and Google, Spinnaker provides a deployment platform supporting AWS, GCP, Azure, Kubernetes, and other cloud providers. The Gate API is the primary REST interface for all Spinnaker operations.
examples:
- key_count: 2
  name: Spinnaker Invoke Pipeline Example
  slug: spinnaker-invoke-pipeline-example
- key_count: 2
  name: Spinnaker List Applications Example
  slug: spinnaker-list-applications-example
finops:
- has_sources: false
  method: generated
  name: Spinnaker Finops
  primary_unit: request
  service_category: API
  slug: spinnaker-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spinnaker.png
json_schemas:
- name: Spinnaker Pipeline Execution
  property_count: 8
  slug: spinnaker-pipeline
json_structures:
- name: Spinnaker Pipeline Structure
  property_count: 0
  slug: spinnaker-pipeline-structure
jsonld:
- class_count: 8
  name: Spinnaker Context
  property_count: 12
  slug: spinnaker-context
layout: provider
modified: '2026-10-06'
name: Spinnaker
nav: Providers
network: true
overview: 'Spinnaker publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Applications API, Build Services API, Clusters API, and 6 more. Tagged areas include Continuous Delivery, Containers, DevOps, Multi-Cloud, and Pipelines.


  The Spinnaker catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Spinnaker''s developer surface includes authentication, documentation, engineering blog, changelog, and 23 more developer resources.'
plans:
- name: Spinnaker Plans Pricing
  plan_count: 3
  slug: spinnaker-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 5
  name: Spinnaker Rate Limits
  slug: spinnaker-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Spinnaker — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: spinnaker-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Spinnaker API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 5
  slug: spinnaker-rules
scopes:
- name: Spinnaker Scopes
  scope_count: 3
  slug: spinnaker-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: thin
  composite: 37.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: base
      contribution: 3.28
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 32.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.07
  coverage:
    artifact_dirs: 22
    catalog_earned: 58.0
    catalog_earned_first_party: 0.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 58.7
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 16.7
  open_source:
    applies: true
    score: 65.0
  previous_composite: 37.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/spinnaker/spinnaker-2026-06-20T194321.png
security:
- kind: authentication
  name: Spinnaker Authentication
  slug: spinnaker-authentication
  summary_line: mutualTLS/oauth2 · 2 schemes
- kind: domain-security
  name: Spinnaker Domain Security
  slug: spinnaker-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spinnaker
tags:
- Continuous Delivery
- Containers
- DevOps
- Multi-Cloud
- Pipelines
- CI/CD
website: https://spinnaker.io/
---
