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
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Kanban Tool Agentic Access
  operation_count: 22
  slug: kanban-agentic-access
  summary_line: 22 operations · 14 acting
api_count: 12
apis:
- description: Legacy REST API for Kanban Tool. Supports both XML and JSON formats, uses a resource-oriented endpoint structure. Remains supported for existing integrations.
  name: Kanban Tool REST API v1
  slug: kanban-tool-rest-api-v1
- description: Browser-side SDK for customizing the Kanban Tool interface. Enables adding custom buttons to context menus, modifying styles, and extending UI behavior.
  name: Kanban Tool Browser SDK
  slug: kanban-tool-sdk
- baseURL: https://YOUR_DOMAIN.kanbantool.com/api/v3
  baseurl_source: declared
  description: The Attachments API from Kanban Tool — 2 operation(s) for attachments.
  name: Kanban Tool Attachments API
  slug: kanban-attachments-api
- baseURL: https://YOUR_DOMAIN.kanbantool.com/api/v3
  baseurl_source: declared
  description: The Attachments.json API from Kanban Tool — 1 operation(s) for attachments.json.
  name: Kanban Tool Attachments.json API
  slug: kanban-attachments-json-api
- baseURL: https://YOUR_DOMAIN.kanbantool.com/api/v3
  baseurl_source: declared
  description: The Boards API from Kanban Tool — 3 operation(s) for boards.
  name: Kanban Tool Boards API
  slug: kanban-boards-api
- baseURL: https://YOUR_DOMAIN.kanbantool.com/api/v3
  baseurl_source: declared
  description: The Subtasks API from Kanban Tool — 2 operation(s) for subtasks.
  name: Kanban Tool Subtasks API
  slug: kanban-subtasks-api
- baseURL: https://YOUR_DOMAIN.kanbantool.com/api/v3
  baseurl_source: declared
  description: The Subtasks.json API from Kanban Tool — 1 operation(s) for subtasks.json.
  name: Kanban Tool Subtasks.json API
  slug: kanban-subtasks-json-api
- baseURL: https://YOUR_DOMAIN.kanbantool.com/api/v3
  baseurl_source: declared
  description: The Tasks API from Kanban Tool — 5 operation(s) for tasks.
  name: Kanban Tool Tasks API
  slug: kanban-tasks-api
- baseURL: https://YOUR_DOMAIN.kanbantool.com/api/v3
  baseurl_source: declared
  description: The Tasks.json API from Kanban Tool — 1 operation(s) for tasks.json.
  name: Kanban Tool Tasks.json API
  slug: kanban-tasks-json-api
- baseURL: https://YOUR_DOMAIN.kanbantool.com/api/v3
  baseurl_source: declared
  description: The Time Trackers API from Kanban Tool — 1 operation(s) for time trackers.
  name: Kanban Tool Time Trackers API
  slug: kanban-time-trackers-api
- baseURL: https://YOUR_DOMAIN.kanbantool.com/api/v3
  baseurl_source: declared
  description: The Time Trackers.json API from Kanban Tool — 1 operation(s) for time trackers.json.
  name: Kanban Tool Time Trackers.json API
  slug: kanban-time-trackers-json-api
- baseURL: https://YOUR_DOMAIN.kanbantool.com/api/v3
  baseurl_source: declared
  description: The Users API from Kanban Tool — 2 operation(s) for users.
  name: Kanban Tool Users API
  slug: kanban-users-api
artifact_total: 29
collections:
- collection_type: open
  name: Kanban Tool API v3 Attachments API
  slug: open-kanban-attachments-api
- collection_type: open
  name: Kanban Tool API v3 Attachments Attachments.json API
  slug: open-kanban-attachments-json-api
- collection_type: open
  name: Kanban Tool API v3 Attachments Boards API
  slug: open-kanban-boards-api
- collection_type: open
  name: Kanban Tool API v3 Attachments Subtasks API
  slug: open-kanban-subtasks-api
- collection_type: open
  name: Kanban Tool API v3 Attachments Subtasks.json API
  slug: open-kanban-subtasks-json-api
- collection_type: open
  name: Kanban Tool API v3 Attachments Tasks API
  slug: open-kanban-tasks-api
- collection_type: open
  name: Kanban Tool API v3 Attachments Tasks.json API
  slug: open-kanban-tasks-json-api
- collection_type: open
  name: Kanban Tool API v3 Attachments Time Trackers API
  slug: open-kanban-time-trackers-api
- collection_type: open
  name: Kanban Tool API v3 Attachments Time Trackers.json API
  slug: open-kanban-time-trackers-json-api
- collection_type: open
  name: Kanban Tool API v3 Attachments Users API
  slug: open-kanban-users-api
- collection_type: open
  name: Kanban Tool API v3
  slug: open-kanban
common:
- group: commercial
  href: https://artifacts.apis.io/kanban/plans/kanban-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kanban-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kanban/rate-limits/kanban-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kanban-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kanban/finops/kanban-finops.yml
  title: ''
  type: FinOps
  url: finops/kanban-finops.yml
- group: other
  href: https://artifacts.apis.io/kanban/capabilities/kanban-capability-edges.yml
  title: Kanban Tool Business Capability Map
  type: CapabilityMap
  url: capabilities/kanban-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kanban/agentic-access/kanban-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kanban-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kanban/security/kanban-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kanban-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kanbantool.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://kanbantool.com/developer
- group: company
  title: ''
  type: Blog
  url: https://kanbantool.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://kanbantool.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://kanbantool.com/signup/new
- group: operate
  title: ''
  type: Support
  url: https://kanbantool.com/support/introduction
- group: build
  title: ''
  type: Integrations
  url: https://kanbantool.com/integrations
- group: docs
  title: ''
  type: Kanban Guide
  url: https://kanbantool.com/kanban-guide/introduction
created: '2024-01-15'
description: Kanban Tool is a visual project management platform for managing boards, tasks, and workflows using the Kanban methodology. It provides REST APIs (v1 and v3), browser SDK, and DevKit for programmatic access to boards, tasks, columns, comments, attachments, time tracking, and team members.
finops:
- has_sources: false
  method: generated
  name: Kanban Tool Finops
  primary_unit: request
  service_category: API
  slug: kanban-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kanban.png
layout: provider
modified: '2026-05-19'
name: Kanban Tool
nav: Providers
network: true
overview: 'Kanban Tool is listed with 12 APIs on the [APIs.io](https://apis.io/) network, including Attachments API, Attachments.json API, Boards API, and 9 more. Tagged areas include Agile, Boards, Kanban, Project Management, and Task Management.


  The Kanban Tool catalog on APIs.io includes 1 Spectral governance ruleset.


  Kanban Tool''s developer surface includes engineering blog, pricing, signup flow, support, and 10 more developer resources.'
plans:
- name: Kanban Tool Plans Pricing
  plan_count: 3
  slug: kanban-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: Kanban Tool Rate Limits
  slug: kanban-rate-limits
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Kanban Tool API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: kanban-rules
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.37
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 47.3
    developer_ergonomics: 37.2
    discoverability: 62.5
    operational_transparency: 7.1
  previous_composite: 31.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kanban/kanban-2026-06-20T183911.png
security:
- kind: domain-security
  name: Kanban Tool Domain Security
  slug: kanban-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kanban
tags:
- Agile
- Boards
- Kanban
- Project Management
- Task Management
- Time Tracking
- Workflows
website: https://kanbantool.com
---
