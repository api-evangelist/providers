---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: signal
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 1
  name: Union.ai Agentic Access
  operation_count: 29
  slug: unionai-agentic-access
  summary_line: 29 operations · 11 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: The union and pyflyte command-line tools plus the Flytekit and Union Python SDKs - the primary, fully-documented clients that register entities and drive the FlyteAdmin control plane (including Actors
  name: Union CLI & SDK
  slug: union-cli-sdk
- baseURL: https://<your-org>.app.union.ai/api/v1
  baseurl_source: declared
  description: The Domains API from Union.ai — 1 operation(s) for domains.
  name: Union.ai Domains API
  slug: unionai-domains-api
- baseURL: https://<your-org>.app.union.ai/api/v1
  baseurl_source: declared
  description: The Executions API from Union.ai — 6 operation(s) for executions.
  name: Union.ai Executions API
  slug: unionai-executions-api
- baseURL: https://<your-org>.app.union.ai/api/v1
  baseurl_source: declared
  description: The Launch Plans API from Union.ai — 5 operation(s) for launch plans.
  name: Union.ai Launch Plans API
  slug: unionai-launch-plans-api
- baseURL: https://<your-org>.app.union.ai/api/v1
  baseurl_source: declared
  description: The Node Executions API from Union.ai — 1 operation(s) for node executions.
  name: Union.ai Node Executions API
  slug: unionai-node-executions-api
- baseURL: https://<your-org>.app.union.ai/api/v1
  baseurl_source: declared
  description: The Projects API from Union.ai — 2 operation(s) for projects.
  name: Union.ai Projects API
  slug: unionai-projects-api
- baseURL: https://<your-org>.app.union.ai/api/v1
  baseurl_source: declared
  description: The Tasks API from Union.ai — 4 operation(s) for tasks.
  name: Union.ai Tasks API
  slug: unionai-tasks-api
- baseURL: https://<your-org>.app.union.ai/api/v1
  baseurl_source: declared
  description: The Version API from Union.ai — 1 operation(s) for version.
  name: Union.ai Version API
  slug: unionai-version-api
- baseURL: https://<your-org>.app.union.ai/api/v1
  baseurl_source: declared
  description: The Workflows API from Union.ai — 4 operation(s) for workflows.
  name: Union.ai Workflows API
  slug: unionai-workflows-api
artifact_total: 27
collections:
- collection_type: open
  name: Union FlyteAdmin Control Plane API (HTTP/JSON Gateway) Domains API
  slug: open-unionai-domains-api
- collection_type: open
  name: Union FlyteAdmin Control Plane API (HTTP/JSON Gateway) Domains Executions API
  slug: open-unionai-executions-api
- collection_type: open
  name: Union FlyteAdmin Control Plane API (HTTP/JSON Gateway) Domains Launch Plans API
  slug: open-unionai-launch-plans-api
- collection_type: open
  name: Union FlyteAdmin Control Plane API (HTTP/JSON Gateway) Domains Node Executions API
  slug: open-unionai-node-executions-api
- collection_type: open
  name: Union FlyteAdmin Control Plane API (HTTP/JSON Gateway) Domains Projects API
  slug: open-unionai-projects-api
- collection_type: open
  name: Union FlyteAdmin Control Plane API (HTTP/JSON Gateway) Domains Tasks API
  slug: open-unionai-tasks-api
- collection_type: open
  name: Union FlyteAdmin Control Plane API (HTTP/JSON Gateway) Domains Version API
  slug: open-unionai-version-api
- collection_type: open
  name: Union FlyteAdmin Control Plane API (HTTP/JSON Gateway) Domains Workflows API
  slug: open-unionai-workflows-api
- collection_type: open
  name: Union FlyteAdmin Control Plane API (HTTP/JSON Gateway)
  slug: open-unionai
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.union.ai/pricing
- group: other
  href: https://artifacts.apis.io/unionai/capabilities/unionai-capability-edges.yml
  title: Union.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/unionai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/unionai/agentic-access/unionai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unionai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/unionai/security/unionai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/unionai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/unionai/security/unionai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unionai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/unionai/authentication/unionai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unionai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/unionai/scopes/unionai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/unionai-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unionai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flyteorg
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unionai
- group: company
  title: ''
  type: Website
  url: https://www.union.ai
- group: docs
  title: ''
  type: Documentation
  url: https://www.union.ai/docs
- group: commercial
  href: https://artifacts.apis.io/unionai/plans/unionai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unionai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/unionai/rate-limits/unionai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unionai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/unionai/finops/unionai-finops.yml
  title: ''
  type: FinOps
  url: finops/unionai-finops.yml
- group: other
  href: https://artifacts.apis.io/unionai/compliance/unionai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/unionai-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/unionai/claude-agents
created: '2026-06-20'
description: Union.ai is the commercial AI/ML orchestration platform built on the open-source Flyte project. It exposes the Flyte/Union control plane (the FlyteAdmin service) for registering and running strongly-typed workflows, tasks, and launch plans, plus Union Serverless, Actors, and Artifacts. The control plane is primarily a gRPC API (FlyteIDL AdminService) with an auto-generated HTTP/JSON gateway exposed under /api/v1/, driven by the union / pyflyte CLI and Flytekit / Union SDKs.
finops:
- has_sources: true
  method: generated
  name: Union.ai Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: unionai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/unionai.png
layout: provider
modified: '2026-06-20'
name: Union.ai
nav: Providers
network: true
overview: 'Union.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Domains API, Executions API, Launch Plans API, and 6 more. Tagged areas include Artificial Intelligence, Machine Learning, Orchestration, Workflows, and MLOps.


  The Union.ai catalog on APIs.io includes 1 Spectral governance ruleset.


  Union.ai''s developer surface includes pricing, authentication, documentation, and 14 more developer resources.'
plans:
- name: Union.ai Plans Pricing
  plan_count: 9
  slug: unionai-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Union.ai Rate Limits
  slug: unionai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Union.ai API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: unionai-rules
scopes:
- name: Union.ai Scopes
  scope_count: 1
  slug: unionai-scopes
  summary_line: 1 scope · authorizationCode/clientCredentials
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.91
      facet: regulatory
      mean: 15.1
      score: 21.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.19
  coverage:
    artifact_dirs: 18
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 13.6
    contract_quality: 49.6
    developer_ergonomics: 35.3
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 38.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/unionai/unionai-2026-06-20T200031.png
security:
- kind: authentication
  name: Union.ai Authentication
  slug: unionai-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Union.ai Domain Security
  slug: unionai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Union.ai Trust Center
  slug: unionai-trust-center
  summary_line: SOC 2, HIPAA
slug: unionai
tags:
- Artificial Intelligence
- Machine Learning
- Orchestration
- Workflows
- MLOps
- Flyte
- Serverless
website: https://www.union.ai
---
