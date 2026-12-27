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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 22.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Restack Agentic Access
  operation_count: 5
  slug: restack-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.restack.io
  baseurl_source: declared
  description: The Agents API from Restack — 2 operation(s) for agents.
  name: Restack Agents API
  slug: restack-agents-api
- baseURL: https://api.restack.io
  baseurl_source: declared
  description: The System API from Restack — 1 operation(s) for system.
  name: Restack System API
  slug: restack-system-api
- baseURL: https://api.restack.io
  baseurl_source: declared
  description: The Workflows API from Restack — 2 operation(s) for workflows.
  name: Restack Workflows API
  slug: restack-workflows-api
artifact_total: 22
collections:
- collection_type: open
  name: Restack Agents API
  slug: open-restack-agents-api
- collection_type: open
  name: Restack Agents System API
  slug: open-restack-system-api
- collection_type: open
  name: Restack Agents Workflows API
  slug: open-restack-workflows-api
- collection_type: open
  name: Restack API
  slug: open-restack
common:
- group: commercial
  href: https://artifacts.apis.io/restack/plans/restack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/restack-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/restack/rate-limits/restack-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/restack-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/restack/finops/restack-finops.yml
  title: ''
  type: FinOps
  url: finops/restack-finops.yml
- group: agent
  href: https://artifacts.apis.io/restack/agentic-access/restack-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/restack-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/restack/security/restack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/restack-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/restack/authentication/restack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/restack-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.restack.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.restack.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/restackio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/restackio/
- group: build
  title: ''
  type: Python SDK
  url: https://github.com/restackio/examples-python
- group: build
  title: ''
  type: TypeScript SDK
  url: https://github.com/restackio/examples-typescript
- group: other
  title: ''
  type: Kubernetes Helm
  url: https://github.com/restackio/helm
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.restack.io/llms.txt
created: '2025-02-17'
description: Restack is an enterprise AI agent platform and backend framework for building accurate, reliable, and scalable AI products. It provides durable workflow orchestration, long-running agent execution, and infrastructure for deploying AI agents at enterprise scale using Python and Kubernetes.
examples:
- key_count: 2
  name: Restack Get Agent Run Example
  slug: restack-get-agent-run-example
- key_count: 2
  name: Restack Schedule Agent Example
  slug: restack-schedule-agent-example
- key_count: 2
  name: Restack Schedule Workflow Example
  slug: restack-schedule-workflow-example
finops:
- has_sources: false
  method: generated
  name: Restack Finops
  primary_unit: request
  service_category: API
  slug: restack-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/restack.png
json_schemas:
- name: Agent Run
  property_count: 8
  slug: restack-agent-run
- name: Workflow Run
  property_count: 8
  slug: restack-workflow-run
json_structures:
- name: Restack Agent Run Structure
  property_count: 0
  slug: restack-agent-run-structure
jsonld:
- class_count: 29
  name: Restack Context
  property_count: 0
  slug: restack-context
layout: provider
modified: '2026-05-19'
name: Restack
nav: Providers
network: true
overview: 'Restack publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Agents API, System API, and Workflows API. Tagged areas include AI Agents, Workflows, Orchestration, Enterprise, and Python.


  The Restack catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Restack''s developer surface includes authentication, documentation, and 12 more developer resources.'
plans:
- name: Restack Plans Pricing
  plan_count: 3
  slug: restack-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: Restack Rate Limits
  slug: restack-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Restack — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: restack-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Restack API Rules
  rule_count: 10
  severity_counts:
    error: 1
    hint: 0
    info: 2
    warn: 7
  slug: restack-rules
score:
  band: thin
  composite: 36.5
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
    base: 37.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.54
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 65.3
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 36.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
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
screenshot: https://apis.io/screenshots/restack/restack-2026-06-20T193006.png
security:
- kind: authentication
  name: Restack Authentication
  slug: restack-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Restack Domain Security
  slug: restack-domain-security
  summary_line: TLSv1.3 · HSTS
slug: restack
tags:
- AI Agents
- Workflows
- Orchestration
- Enterprise
- Python
website: https://www.restack.io/
---
