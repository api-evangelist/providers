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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
  score: 18.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 1
  name: LittleHorse Agentic Access
  operation_count: 22
  slug: littlehorse-agentic-access
  summary_line: 22 operations · 12 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: The External Events API from LittleHorse — 3 operation(s) for external events.
  name: LittleHorse External Events API
  slug: littlehorse-external-events-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: The Node Runs API from LittleHorse — 1 operation(s) for node runs.
  name: LittleHorse Node Runs API
  slug: littlehorse-node-runs-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: The Task Definitions API from LittleHorse — 2 operation(s) for task definitions.
  name: LittleHorse Task Definitions API
  slug: littlehorse-task-definitions-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: The User Tasks API from LittleHorse — 3 operation(s) for user tasks.
  name: LittleHorse User Tasks API
  slug: littlehorse-user-tasks-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: The Workflow Runs API from LittleHorse — 5 operation(s) for workflow runs.
  name: LittleHorse Workflow Runs API
  slug: littlehorse-workflow-runs-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: The Workflow Specs API from LittleHorse — 2 operation(s) for workflow specs.
  name: LittleHorse Workflow Specs API
  slug: littlehorse-workflow-specs-api
artifact_total: 19
collections:
- collection_type: open
  name: LittleHorse REST API
  slug: open-littlehorse-api
- collection_type: open
  name: LittleHorse REST External Events API
  slug: open-littlehorse-external-events-api
- collection_type: open
  name: LittleHorse REST External Events Node Runs API
  slug: open-littlehorse-node-runs-api
- collection_type: open
  name: LittleHorse REST External Events Task Definitions API
  slug: open-littlehorse-task-definitions-api
- collection_type: open
  name: LittleHorse REST External Events User Tasks API
  slug: open-littlehorse-user-tasks-api
- collection_type: open
  name: LittleHorse REST External Events Workflow Runs API
  slug: open-littlehorse-workflow-runs-api
- collection_type: open
  name: LittleHorse REST External Events Workflow Specs API
  slug: open-littlehorse-workflow-specs-api
common:
- group: commercial
  href: https://artifacts.apis.io/littlehorse/plans/littlehorse-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/littlehorse-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/littlehorse/rate-limits/littlehorse-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/littlehorse-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/littlehorse/finops/littlehorse-finops.yml
  title: ''
  type: FinOps
  url: finops/littlehorse-finops.yml
- group: agent
  href: https://artifacts.apis.io/littlehorse/agentic-access/littlehorse-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/littlehorse-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/littlehorse/security/littlehorse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/littlehorse-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/littlehorse-enterprises
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/littlehorse
- group: company
  title: ''
  type: Website
  url: https://littlehorse.dev/
- group: company
  title: ''
  type: Blog
  url: https://littlehorse.dev/blog/rss.xml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/littlehorse-enterprises/lh-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/littlehorse-enterprises/lh-developer-hub
created: '2026-03-26'
description: LittleHorse is an open source workflow engine for orchestrating distributed systems with support for Java, Go, Python, and .NET.
finops:
- has_sources: false
  method: generated
  name: LittleHorse Finops
  primary_unit: request
  service_category: API
  slug: littlehorse-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/littlehorse.png
layout: provider
modified: '2026-05-19'
name: LittleHorse
nav: Providers
network: true
overview: 'LittleHorse publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including External Events API, Node Runs API, Task Definitions API, and 3 more. Tagged areas include Microservices.


  The LittleHorse catalog on APIs.io includes 1 Spectral governance ruleset.


  LittleHorse''s developer surface includes engineering blog and 10 more developer resources.'
plans:
- name: LittleHorse Plans Pricing
  plan_count: 3
  slug: littlehorse-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 5
  name: LittleHorse Rate Limits
  slug: littlehorse-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: LittleHorse API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: littlehorse-rules
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 21.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.35
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.5
    catalog_earned_first_party: 0.0
    catalog_gap: 82.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 47.3
    developer_ergonomics: 8.6
    discoverability: 39.3
    operational_transparency: 11.9
  previous_composite: 21.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/littlehorse/littlehorse-2026-06-20T184611.png
security:
- kind: domain-security
  name: LittleHorse Domain Security
  slug: littlehorse-domain-security
  summary_line: TLSv1.3 · HSTS
slug: littlehorse
tags:
- Microservices
website: https://littlehorse.dev/
---
