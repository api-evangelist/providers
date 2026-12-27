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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: verified
    idempotency: verified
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
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Golem Agentic Access
  operation_count: 33
  slug: golem-cloud-agentic-access
  summary_line: 33 operations · 19 acting
api_count: 1
apis:
- baseURL: https://release.api.golem.cloud
  baseurl_source: declared
  description: Custom HTTP API definitions and deployments (Worker Gateway).
  name: Golem ApiDefinition API
  slug: golem-cloud-apidefinition-api
- baseURL: https://release.api.golem.cloud
  baseurl_source: declared
  description: WebAssembly component registry operations.
  name: Golem Component API
  slug: golem-cloud-component-api
- baseURL: https://release.api.golem.cloud
  baseurl_source: declared
  description: Plugin registration and grants.
  name: Golem Plugin API
  slug: golem-cloud-plugin-api
- baseURL: https://release.api.golem.cloud
  baseurl_source: declared
  description: Durable worker lifecycle and invocation operations.
  name: Golem Worker API
  slug: golem-cloud-worker-api
artifact_total: 17
asyncapis:
- description: AsyncAPI description of Golem's worker `connect` WebSocket endpoint. The REST route GET /v1/components/{component_id}/workers/{agent_name}/connect upgrades the connection to a WebSocket (wss://) and s
  name: Golem Worker Connect (WebSocket) API
  slug: golem-cloud-asyncapi
collections:
- collection_type: open
  name: Golem Cloud ApiDefinition API
  slug: open-golem-cloud-apidefinition-api
- collection_type: open
  name: Golem Cloud ApiDefinition Component API
  slug: open-golem-cloud-component-api
- collection_type: open
  name: Golem Cloud ApiDefinition Plugin API
  slug: open-golem-cloud-plugin-api
- collection_type: open
  name: Golem Cloud ApiDefinition Worker API
  slug: open-golem-cloud-worker-api
- collection_type: open
  name: Golem Cloud API
  slug: open-golem-cloud
common:
- group: agent
  href: https://artifacts.apis.io/golem-cloud/agentic-access/golem-cloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/golem-cloud-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/golem-cloud/security/golem-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/golem-cloud-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/golem-cloud/authentication/golem-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/golem-cloud-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/golemcloud
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/golem-cloud
- group: company
  title: ''
  type: Website
  url: https://www.golem.cloud
- group: docs
  title: ''
  type: Documentation
  url: https://learn.golem.cloud
- group: commercial
  href: https://artifacts.apis.io/golem-cloud/plans/golem-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/golem-cloud-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/golem-cloud/rate-limits/golem-cloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/golem-cloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/golem-cloud/finops/golem-cloud-finops.yml
  title: ''
  type: FinOps
  url: finops/golem-cloud-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.golem.cloud/rss.xml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/golemcloud/skills
created: '2026-06-20'
description: Golem is an open-source durable computing platform for building agents and distributed applications that never lose state. You deploy WebAssembly components and invoke durable serverless workers through a REST API; the runtime transparently persists every worker's execution so it survives crashes, restarts, and redeploys. Golem ships as open source you self-host and as the managed Golem Cloud hosted service.
finops:
- has_sources: true
  method: generated
  name: Golem Finops
  primary_unit: ''
  service_category: Compute
  slug: golem-cloud-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/golem-cloud.png
layout: provider
modified: '2026-06-20'
name: Golem
nav: Providers
network: true
overview: 'Golem publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including ApiDefinition API, Component API, Plugin API, and 1 more. Tagged areas include Durable Computing, Serverless, WebAssembly, Workers, and Agents.


  The Golem catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Golem''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Golem Plans Pricing
  plan_count: 4
  slug: golem-cloud-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 4
  name: Golem Rate Limits
  slug: golem-cloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 29
  extends:
  - spectral:asyncapi
  name: Golem — asyncapi rules
  rule_count: 2
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 2
  slug: golem-cloud-asyncapi-spectral-rules
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.58
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 11.4
    contract_quality: 52.8
    developer_ergonomics: 37.7
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 29.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/golem-cloud/golem-cloud-2026-06-20T181950.png
security:
- kind: authentication
  name: Golem Authentication
  slug: golem-cloud-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Golem Domain Security
  slug: golem-cloud-domain-security
  summary_line: TLSv1.3 · HSTS
slug: golem-cloud
tags:
- Durable Computing
- Serverless
- WebAssembly
- Workers
- Agents
- Real-Time
website: https://www.golem.cloud
---
