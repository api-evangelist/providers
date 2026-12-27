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
    agent_skills: false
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
  score: 16.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 1
  name: Netflix Conductor Agentic Access
  operation_count: 26
  slug: netflix-conductor-agentic-access
  summary_line: 26 operations · 15 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL_template: '{baseUrl}/api'
  baseurl_source: spec_template
  description: The Events API from Netflix Conductor — 1 operation(s) for events.
  name: Netflix Conductor Events API
  slug: netflix-conductor-events-api
- baseURL_template: '{baseUrl}/api'
  baseurl_source: spec_template
  description: The Metadata API from Netflix Conductor — 4 operation(s) for metadata.
  name: Netflix Conductor Metadata API
  slug: netflix-conductor-metadata-api
- baseURL_template: '{baseUrl}/api'
  baseurl_source: spec_template
  description: The Tasks API from Netflix Conductor — 5 operation(s) for tasks.
  name: Netflix Conductor Tasks API
  slug: netflix-conductor-tasks-api
- baseURL_template: '{baseUrl}/api'
  baseurl_source: spec_template
  description: The Workflow API from Netflix Conductor — 9 operation(s) for workflow.
  name: Netflix Conductor Workflow API
  slug: netflix-conductor-workflow-api
artifact_total: 15
collections:
- collection_type: open
  name: Netflix Conductor REST API
  slug: open-conductor-api
- collection_type: open
  name: Netflix Conductor REST Events API
  slug: open-netflix-conductor-events-api
- collection_type: open
  name: Netflix Conductor REST Events Metadata API
  slug: open-netflix-conductor-metadata-api
- collection_type: open
  name: Netflix Conductor REST Events Tasks API
  slug: open-netflix-conductor-tasks-api
- collection_type: open
  name: Netflix Conductor REST Events Workflow API
  slug: open-netflix-conductor-workflow-api
common:
- group: commercial
  href: https://artifacts.apis.io/netflix-conductor/plans/netflix-conductor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/netflix-conductor-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/netflix-conductor/rate-limits/netflix-conductor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/netflix-conductor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/netflix-conductor/finops/netflix-conductor-finops.yml
  title: ''
  type: FinOps
  url: finops/netflix-conductor-finops.yml
- group: agent
  href: https://artifacts.apis.io/netflix-conductor/agentic-access/netflix-conductor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/netflix-conductor-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/netflix-conductor/security/netflix-conductor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netflix-conductor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://conductor-oss.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.conductor-oss.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.conductor-oss.org/getting-started
- group: build
  title: ''
  type: GitHub
  url: https://github.com/conductor-oss/conductor
- group: company
  title: ''
  type: Blog
  url: https://conductor-oss.org/blog
created: '2026-03-26'
description: Conductor is a microservices orchestration platform originally created by Netflix, providing a workflow engine for coordinating and managing complex distributed processes across multiple services with built-in retries, error handling, and observability.
finops:
- has_sources: false
  method: generated
  name: Netflix Conductor Finops
  primary_unit: request
  service_category: API
  slug: netflix-conductor-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/netflix-conductor.png
layout: provider
modified: '2026-05-19'
name: Netflix Conductor
nav: Providers
network: true
overview: 'Netflix Conductor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Events API, Metadata API, Tasks API, and 1 more. Tagged areas include Event-Driven, Microservices, Netflix, Open Source, and Orchestration.


  The Netflix Conductor catalog on APIs.io includes 1 Spectral governance ruleset.


  Netflix Conductor''s developer surface includes documentation, getting-started guide, GitHub presence, engineering blog, and 6 more developer resources.'
plans:
- name: Netflix Conductor Plans Pricing
  plan_count: 3
  slug: netflix-conductor-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 5
  name: Netflix Conductor Rate Limits
  slug: netflix-conductor-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Netflix Conductor API Rules
  rule_count: 50
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 2
  slug: netflix-conductor-rules
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.91
  coverage:
    artifact_dirs: 13
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 50.1
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 21.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/netflix-conductor/netflix-conductor-2026-06-20T190151.png
security:
- kind: domain-security
  name: Netflix Conductor Domain Security
  slug: netflix-conductor-domain-security
  summary_line: TLSv1.3 · HSTS
slug: netflix-conductor
tags:
- Event-Driven
- Microservices
- Netflix
- Open Source
- Orchestration
- Workflows
website: https://conductor-oss.org/
---
