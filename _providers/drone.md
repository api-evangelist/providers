---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
  score: 25.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 1
  name: Drone Agentic Access
  operation_count: 61
  slug: drone-agentic-access
  summary_line: 61 operations · 36 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://your-drone-server/api
  baseurl_source: declared
  description: Build creation, management, and log access.
  name: Drone Builds API
  slug: drone-builds-api
- baseURL: https://your-drone-server/api
  baseurl_source: declared
  description: Cron job scheduling for automated builds.
  name: Drone Cron API
  slug: drone-cron-api
- baseURL: https://your-drone-server/api
  baseurl_source: declared
  description: Runner node management.
  name: Drone Nodes API
  slug: drone-nodes-api
- baseURL: https://your-drone-server/api
  baseurl_source: declared
  description: Build queue management.
  name: Drone Queue API
  slug: drone-queue-api
- baseURL: https://your-drone-server/api
  baseurl_source: declared
  description: Repository activation and management.
  name: Drone Repos API
  slug: drone-repos-api
- baseURL: https://your-drone-server/api
  baseurl_source: declared
  description: Secret variable management for repos and organizations.
  name: Drone Secrets API
  slug: drone-secrets-api
- baseURL: https://your-drone-server/api
  baseurl_source: declared
  description: System information.
  name: Drone System API
  slug: drone-system-api
- baseURL: https://your-drone-server/api
  baseurl_source: declared
  description: Reusable pipeline template management.
  name: Drone Templates API
  slug: drone-templates-api
- baseURL: https://your-drone-server/api
  baseurl_source: declared
  description: Current authenticated user operations.
  name: Drone User API
  slug: drone-user-api
- baseURL: https://your-drone-server/api
  baseurl_source: declared
  description: User account management (admin).
  name: Drone Users API
  slug: drone-users-api
- description: Bearer-token authenticated REST API exposed by every Drone server. Endpoints under /api/ for repos, builds, cron, secrets, users, templates, logs and queue status. Default port 8080.
  name: Drone Server REST API
  slug: rest
artifact_total: 35
collections:
- collection_type: open
  name: Drone REST Builds API
  slug: open-drone-builds-api
- collection_type: open
  name: Drone REST Builds Cron API
  slug: open-drone-cron-api
- collection_type: open
  name: Drone REST Builds Nodes API
  slug: open-drone-nodes-api
- collection_type: open
  name: Drone REST Builds Queue API
  slug: open-drone-queue-api
- collection_type: open
  name: Drone REST Builds Repos API
  slug: open-drone-repos-api
- collection_type: open
  name: Drone REST Builds Secrets API
  slug: open-drone-secrets-api
- collection_type: open
  name: Drone REST Builds System API
  slug: open-drone-system-api
- collection_type: open
  name: Drone REST Builds Templates API
  slug: open-drone-templates-api
- collection_type: open
  name: Drone REST Builds User API
  slug: open-drone-user-api
- collection_type: open
  name: Drone REST Builds Users API
  slug: open-drone-users-api
common:
- group: other
  href: https://artifacts.apis.io/drone/capabilities/drone-capability-edges.yml
  title: Drone Business Capability Map
  type: CapabilityMap
  url: capabilities/drone-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/drone/agentic-access/drone-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/drone-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/drone/security/drone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/drone-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/drone/authentication/drone-authentication.yml
  title: ''
  type: Authentication
  url: authentication/drone-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.drone.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.drone.io/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/drone
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/drone-io
- group: company
  title: ''
  type: Blog
  url: https://blog.drone.io
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.drone.io/enterprise/
- group: other
  title: ''
  type: X
  url: https://twitter.com/droneio
- group: commercial
  href: https://artifacts.apis.io/drone/plans/drone-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/drone-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/drone/rate-limits/drone-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/drone-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/drone/finops/drone-finops.yml
  title: ''
  type: FinOps
  url: finops/drone-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.drone.io/index.xml
- group: design
  href: https://artifacts.apis.io/drone/vocabulary/drone-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/drone-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/drone/json-ld/drone-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/drone-context.jsonld
- group: company
  title: ''
  type: Blog
  url: https://www.harness.io/blog/rss.xml
created: '2026-06-12'
description: Drone is an open-source, container-native continuous integration and continuous delivery platform that automates software build, testing, and deployment pipelines entirely through Docker containers. Acquired by Harness in 2021, Drone enables development teams to define pipelines as code using simple YAML configuration files committed alongside their source code. The platform provides a comprehensive REST API for managing builds, repositories, secrets, cron jobs, templates, and user accounts in both self-hosted and cloud deployments. Drone supports multiple source control providers including GitHub, GitHub Enterprise, Bitbucket, and GitLab, and is available as a free open-source edition (Apache 2 license) or a paid enterprise edition for larger organizations.
examples:
- key_count: 28
  name: Drone Build Example
  slug: drone-build-example
- key_count: 29
  name: Drone Repo Example
  slug: drone-repo-example
- key_count: 4
  name: Drone Secret Example
  slug: drone-secret-example
finops:
- has_sources: false
  method: generated
  name: Drone Finops
  primary_unit: ''
  service_category: ''
  slug: drone-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/drone.png
json_schemas:
- name: Build
  property_count: 35
  slug: drone-build
- name: Repository
  property_count: 29
  slug: drone-repo
- name: Secret
  property_count: 5
  slug: drone-secret
jsonld:
- class_count: 62
  name: Drone Context
  property_count: 0
  slug: drone-context
layout: provider
modified: '2026-06-12'
name: Drone
nav: Providers
network: true
overview: 'Drone publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Builds API, Cron API, Nodes API, and 8 more. Tagged areas include CI/CD, Continuous Integration, Continuous Delivery, DevOps, and Containers.


  The Drone catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Drone''s developer surface includes authentication, documentation, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: Drone Plans Pricing
  plan_count: 3
  slug: drone-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Drone Rate Limits
  slug: drone-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Drone — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: drone-jsonschema-spectral-rules
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.19
  coverage:
    artifact_dirs: 20
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 23.5
    contract_quality: 60.9
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 33.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/drone/drone-2026-06-20T180238.png
security:
- kind: authentication
  name: Drone Authentication
  slug: drone-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Drone Domain Security
  slug: drone-domain-security
  summary_line: TLSv1.3 · HSTS
slug: drone
tags:
- CI/CD
- Continuous Integration
- Continuous Delivery
- DevOps
- Containers
- Docker
- Build Automation
- Open Source
- Self-Hosted
website: https://www.drone.io/
---
