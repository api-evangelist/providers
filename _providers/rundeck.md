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
    agentic_access: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: http://localhost:4440/api
  baseurl_source: declared
  description: Manage Access Control List (ACL) policies for fine-grained permission control.
  name: Rundeck ACL Policies API
  slug: rundeck-acl-policies-api
- baseURL: http://localhost:4440/api
  baseurl_source: declared
  description: Monitor running executions, retrieve execution history, and manage execution state.
  name: Rundeck Executions API
  slug: rundeck-executions-api
- baseURL: http://localhost:4440/api
  baseurl_source: declared
  description: List, create, import, export, run, and delete automation jobs.
  name: Rundeck Jobs API
  slug: rundeck-jobs-api
- baseURL: http://localhost:4440/api
  baseurl_source: declared
  description: Query and manage nodes (target machines) associated with Rundeck projects.
  name: Rundeck Nodes API
  slug: rundeck-nodes-api
- baseURL: http://localhost:4440/api
  baseurl_source: declared
  description: Create and manage Rundeck projects which organize jobs and node configurations.
  name: Rundeck Projects API
  slug: rundeck-projects-api
- baseURL: http://localhost:4440/api
  baseurl_source: declared
  description: Access system information, health checks, execution modes, metrics, and configuration.
  name: Rundeck System API
  slug: rundeck-system-api
- baseURL: http://localhost:4440/api
  baseurl_source: declared
  description: Create, list, and delete API authentication tokens.
  name: Rundeck Tokens API
  slug: rundeck-tokens-api
- baseURL: http://localhost:4440/api
  baseurl_source: declared
  description: Manage user profiles, roles, and API token generation.
  name: Rundeck Users API
  slug: rundeck-users-api
artifact_total: 27
collections:
- collection_type: open
  name: Rundeck ACL Policies API
  slug: open-rundeck-acl-policies-api
- collection_type: open
  name: Rundeck Executions API
  slug: open-rundeck-executions-api
- collection_type: open
  name: Rundeck Jobs API
  slug: open-rundeck-jobs-api
- collection_type: open
  name: Rundeck Nodes API
  slug: open-rundeck-nodes-api
- collection_type: open
  name: Rundeck Projects API
  slug: open-rundeck-projects-api
- collection_type: open
  name: Rundeck System API
  slug: open-rundeck-system-api
- collection_type: open
  name: Rundeck Tokens API
  slug: open-rundeck-tokens-api
- collection_type: open
  name: Rundeck Users API
  slug: open-rundeck-users-api
common:
- group: commercial
  href: https://artifacts.apis.io/rundeck/plans/rundeck-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rundeck-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rundeck/rate-limits/rundeck-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rundeck-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rundeck/finops/rundeck-finops.yml
  title: ''
  type: FinOps
  url: finops/rundeck-finops.yml
- group: other
  href: https://artifacts.apis.io/rundeck/capabilities/rundeck-capability-edges.yml
  title: Rundeck Business Capability Map
  type: CapabilityMap
  url: capabilities/rundeck-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/rundeck/rundeck-api-specs/issues
- group: auth
  href: https://artifacts.apis.io/rundeck/security/rundeck-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rundeck-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rundeck
- group: company
  title: ''
  type: Website
  url: https://www.rundeck.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rundeck.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rundeck
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/rundeck/rundeck
- group: company
  title: ''
  type: Blog
  url: https://www.rundeck.com/blog
- group: operate
  title: ''
  type: Community
  url: https://community.rundeck.com
- group: other
  title: ''
  type: Download
  url: https://www.rundeck.com/downloads
- group: operate
  title: ''
  type: Support
  url: https://www.rundeck.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rundeck.com/pricing
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/rundeck/mcp
created: '2024-01-01'
description: Rundeck is an open source runbook automation service with a web console, command line tools, and a REST WebAPI. It enables IT teams to easily run automation tasks across a set of nodes, providing self-service operations, job scheduling, and execution history. Rundeck is developed by PagerDuty and supports enterprise runbook automation with role-based access control, multi-tenant project management, and integrations with popular DevOps tools including Jenkins, Ansible, Chef, and Puppet. The REST API is versioned and supports authentication via API tokens, password-based session tokens, and JWT (commercial).
examples:
- key_count: 2
  name: Rundeck List Jobs Example
  slug: rundeck-list-jobs-example
- key_count: 2
  name: Rundeck Run Job Example
  slug: rundeck-run-job-example
finops:
- has_sources: false
  method: generated
  name: Rundeck Finops
  primary_unit: request
  service_category: API
  slug: rundeck-finops
  template: true
image: https://www.rundeck.com/hubfs/Assets/Images/logos/rundeck-logo-black.png
json_schemas:
- name: Rundeck Job
  property_count: 14
  slug: rundeck-job
json_structures:
- name: Rundeck Job Structure
  property_count: 0
  slug: rundeck-job-structure
jsonld:
- class_count: 0
  name: Rundeck Context
  property_count: 6
  slug: rundeck-context
layout: provider
modified: '2026-05-02'
name: Rundeck
nav: Providers
network: true
overview: 'Rundeck publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including ACL Policies API, Executions API, Jobs API, and 5 more. Tagged areas include Automation, DevOps, Job Scheduling, Orchestration, and Workflows.


  The Rundeck catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Rundeck''s developer surface includes documentation, engineering blog, support, pricing, and 13 more developer resources.'
plans:
- name: Rundeck Plans Pricing
  plan_count: 3
  slug: rundeck-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: Rundeck Rate Limits
  slug: rundeck-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Rundeck — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: rundeck-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Rundeck API Rules
  rule_count: 18
  severity_counts:
    error: 7
    hint: 0
    info: 0
    warn: 11
  slug: rundeck-rules
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: base
      contribution: -3.58
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.93
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.4
    catalog_earned_first_party: 0.0
    catalog_gap: 57.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 61.1
    developer_ergonomics: 34.2
    discoverability: 57.1
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 0.0
  previous_composite: 30.9
  provenance:
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rundeck/rundeck-2026-06-20T193250.png
security:
- kind: domain-security
  name: Rundeck Domain Security
  slug: rundeck-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rundeck
tags:
- Automation
- DevOps
- Job Scheduling
- Orchestration
- Workflows
- Runbook
- Open Source
- IT Operations
- Scheduling
website: https://www.rundeck.com
---
