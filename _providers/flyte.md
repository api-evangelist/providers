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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 1
  name: Flyte Agentic Access
  operation_count: 57
  slug: flyte-agentic-access
  summary_line: 57 operations · 21 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: http://localhost:30080
  baseurl_source: declared
  description: The AdminService API from Flyte — 49 operation(s) for adminservice.
  name: Flyte Admin Service API
  slug: flyte-adminservice-api
artifact_total: 20
collections:
- collection_type: open
  name: Flyte Admin API
  slug: open-flyte-admin-api
- collection_type: open
  name: Flyte Admin DataProxy API
  slug: open-flyte-dataproxy-api
- collection_type: open
  name: Flyte Admin DataProxy Events API
  slug: open-flyte-events-api
- collection_type: open
  name: Flyte Admin DataProxy Executions API
  slug: open-flyte-executions-api
- collection_type: open
  name: Flyte Admin DataProxy LaunchPlans API
  slug: open-flyte-launchplans-api
- collection_type: open
  name: Flyte Admin DataProxy MatchableAttributes API
  slug: open-flyte-matchableattributes-api
- collection_type: open
  name: Flyte Admin DataProxy NamedEntities API
  slug: open-flyte-namedentities-api
- collection_type: open
  name: Flyte Admin DataProxy NodeExecutions API
  slug: open-flyte-nodeexecutions-api
- collection_type: open
  name: Flyte Admin DataProxy Projects API
  slug: open-flyte-projects-api
- collection_type: open
  name: Flyte Admin DataProxy TaskExecutions API
  slug: open-flyte-taskexecutions-api
- collection_type: open
  name: Flyte Admin DataProxy Tasks API
  slug: open-flyte-tasks-api
- collection_type: open
  name: Flyte Admin DataProxy Version API
  slug: open-flyte-version-api
- collection_type: open
  name: Flyte Admin DataProxy Workflows API
  slug: open-flyte-workflows-api
common:
- group: commercial
  href: https://artifacts.apis.io/flyte/plans/flyte-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flyte-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/flyte/rate-limits/flyte-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flyte-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flyte/finops/flyte-finops.yml
  title: ''
  type: FinOps
  url: finops/flyte-finops.yml
- group: other
  href: https://artifacts.apis.io/flyte/capabilities/flyte-capability-edges.yml
  title: Flyte Business Capability Map
  type: CapabilityMap
  url: capabilities/flyte-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/flyteorg/flyte/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/flyteorg/flyte/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/flyteorg/flyte/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/flyteorg/flyte/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/flyte/agentic-access/flyte-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flyte-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/flyte/security/flyte-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flyte-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/flyte-oss
- group: company
  title: ''
  type: Website
  url: https://flyte.org
- group: docs
  title: ''
  type: Documentation
  url: https://docs.flyte.org
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/flyteorg/flyte
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flyteorg
- group: company
  title: ''
  type: Blog
  url: https://flyte.org/blog
- group: operate
  title: ''
  type: Community
  url: https://flyte.org/community
- group: operate
  title: ''
  type: Slack
  url: https://slack.flyte.org
- group: build
  title: ''
  type: Integrations
  url: https://flyte.org/integrations
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/flyteorg/flyte-agent-plugins
created: '2026-03-27'
description: Flyte is a Kubernetes-native, open-source workflow orchestration platform for machine learning, data, and analytics pipelines. It provides reproducibility, type safety, strong versioning of tasks and workflows, and a multi-tenant control plane with native first-class scheduling on Kubernetes. Flyte is a Cloud Native Computing Foundation (CNCF) incubating project. Beyond the Python and Go SDKs, Flyte exposes a JSON-over-HTTP REST control-plane API (the Flyte Admin API) generated from the flyteidl protocol buffer definitions via gRPC-Gateway, which is used to register and manage projects, tasks, workflows, and launch plans, to create and inspect executions, to receive lifecycle events, and to read and write matchable attribute overrides.
finops:
- has_sources: false
  method: generated
  name: Flyte Finops
  primary_unit: request
  service_category: API
  slug: flyte-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flyte.png
layout: provider
modified: '2026-05-19'
name: Flyte
nav: Providers
network: true
overview: 'Flyte publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Admin Service API. Tagged areas include CNCF, Data Orchestration, Kubernetes, Machine Learning, and Workflow Automation.


  The Flyte catalog on APIs.io includes 1 Spectral governance ruleset.


  Flyte''s developer surface includes documentation, engineering blog, and 18 more developer resources.'
plans:
- name: Flyte Plans Pricing
  plan_count: 3
  slug: flyte-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: Flyte Rate Limits
  slug: flyte-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Flyte API Rules
  rule_count: 39
  severity_counts:
    error: 32
    hint: 0
    info: 2
    warn: 5
  slug: flyte-rules
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    - against: base
      contribution: 2.38
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.9
  coverage:
    artifact_dirs: 15
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 40.4
    developer_ergonomics: 20.2
    discoverability: 57.1
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 50.0
  previous_composite: 25.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/flyte/flyte-2026-06-20T181349.png
security:
- kind: domain-security
  name: Flyte Domain Security
  slug: flyte-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flyte
tags:
- CNCF
- Data Orchestration
- Kubernetes
- Machine Learning
- Workflow Automation
website: https://flyte.org
---
