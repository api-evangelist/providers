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
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 20.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: OpenKruise Agentic Access
  operation_count: 17
  slug: openkruise-agentic-access
  summary_line: 17 operations · 8 acting
api_count: 1
apis:
- description: OpenKruise provides Kubernetes Custom Resource Definitions (CRDs) for advanced workload management. CloneSet offers efficient rolling updates with partition control, Advanced StatefulSet supports in-p
  name: OpenKruise Workload API
  slug: openkruise-api
- baseURL: https://kubernetes.example.com/apis/apps.kruise.io/v1beta1
  baseurl_source: declared
  description: The Apis API from OpenKruise — 9 operation(s) for apis.
  name: OpenKruise APIS API
  slug: openkruise-apis-api
artifact_total: 11
collections:
- collection_type: open
  name: OpenKruise Workload Apis API
  slug: open-openkruise-apis-api
- collection_type: open
  name: OpenKruise Workload API
  slug: open-openkruise
common:
- group: commercial
  href: https://artifacts.apis.io/openkruise/plans/openkruise-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openkruise-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/openkruise/rate-limits/openkruise-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openkruise-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openkruise/finops/openkruise-finops.yml
  title: ''
  type: FinOps
  url: finops/openkruise-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/openkruise/kruise/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/openkruise/kruise/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/openkruise/kruise/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/openkruise/kruise/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/openkruise/kruise/blob/master/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/openkruise/agentic-access/openkruise-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openkruise-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/openkruise/security/openkruise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openkruise-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/openkruise/authentication/openkruise-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openkruise-authentication.yml
- group: docs
  title: OpenKruise Documentation
  type: Documentation
  url: https://openkruise.io/docs/
- group: company
  title: OpenKruise Website
  type: Website
  url: https://openkruise.io/
- group: build
  title: OpenKruise GitHub
  type: GitHubOrg
  url: https://github.com/openkruise
- group: company
  title: ''
  type: Blog
  url: https://openkruise.io/blog/rss.xml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/openkruise/agents
created: '2026-03-16'
description: OpenKruise is a CNCF incubating project providing advanced workload management and deployment automation for Kubernetes. It extends Kubernetes with enhanced controllers including CloneSet for efficient stateless updates, Advanced StatefulSet with in-place updates, Advanced DaemonSet, SidecarSet for sidecar container management, BroadcastJob for node-level tasks, and ImagePullJob for pre-pulling container images.
finops:
- has_sources: false
  method: generated
  name: OpenKruise Finops
  primary_unit: request
  service_category: API
  slug: openkruise-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openkruise.png
layout: provider
modified: '2026-04-28'
name: OpenKruise
nav: Providers
network: true
overview: 'OpenKruise publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including APIS API, and 1 more. Tagged areas include Cloud-Native, Controller, Deployment, Incubating, and Kubernetes.


  The OpenKruise catalog on APIs.io includes 1 Spectral governance ruleset.


  OpenKruise''s developer surface includes authentication, documentation, engineering blog, and 13 more developer resources.'
plans:
- name: OpenKruise Plans Pricing
  plan_count: 3
  slug: openkruise-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 5
  name: OpenKruise Rate Limits
  slug: openkruise-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: OpenKruise API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: openkruise-rules
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 15.1
      score: 11.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.9
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 48.0
    developer_ergonomics: 20.2
    discoverability: 66.1
    operational_transparency: 35.7
  previous_composite: 28.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/openkruise/openkruise-2026-06-20T191009.png
security:
- kind: authentication
  name: OpenKruise Authentication
  slug: openkruise-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: OpenKruise Domain Security
  slug: openkruise-domain-security
  summary_line: TLSv1.3
slug: openkruise
tags:
- Cloud-Native
- Controller
- Deployment
- Incubating
- Kubernetes
- Workload Management
- CRDs
website: https://openkruise.io/
---
