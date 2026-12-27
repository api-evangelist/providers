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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: LoopGantt Agentic Access
  operation_count: 26
  slug: loopgantt-com-agentic-access
  summary_line: 26 operations · 12 acting
api_count: 1
apis:
- baseURL: https://loopgantt.com/api/v1
  baseurl_source: declared
  description: The Gantt API from LoopGantt — 3 operation(s) for gantt.
  name: LoopGantt Gantt API
  slug: loopgantt-com-gantt-api
- baseURL: https://loopgantt.com/api/v1
  baseurl_source: declared
  description: The Links API from LoopGantt — 1 operation(s) for links.
  name: LoopGantt Links API
  slug: loopgantt-com-links-api
- baseURL: https://loopgantt.com/api/v1
  baseurl_source: declared
  description: The Me API from LoopGantt — 1 operation(s) for me.
  name: LoopGantt Me API
  slug: loopgantt-com-me-api
- baseURL: https://loopgantt.com/api/v1
  baseurl_source: declared
  description: The Meetings API from LoopGantt — 1 operation(s) for meetings.
  name: LoopGantt Meetings API
  slug: loopgantt-com-meetings-api
- baseURL: https://loopgantt.com/api/v1
  baseurl_source: declared
  description: The Projects API from LoopGantt — 1 operation(s) for projects.
  name: LoopGantt Projects API
  slug: loopgantt-com-projects-api
- baseURL: https://loopgantt.com/api/v1
  baseurl_source: declared
  description: The Schedule API from LoopGantt — 1 operation(s) for schedule.
  name: LoopGantt Schedule API
  slug: loopgantt-com-schedule-api
- baseURL: https://loopgantt.com/api/v1
  baseurl_source: declared
  description: The Tasks API from LoopGantt — 7 operation(s) for tasks.
  name: LoopGantt Tasks API
  slug: loopgantt-com-tasks-api
- baseURL: https://loopgantt.com/api/v1
  baseurl_source: declared
  description: The Templates API from LoopGantt — 2 operation(s) for templates.
  name: LoopGantt Templates API
  slug: loopgantt-com-templates-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/loopgantt-com/capabilities/loopgantt-com-capability-edges.yml
  title: LoopGantt Business Capability Map
  type: CapabilityMap
  url: capabilities/loopgantt-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/loopgantt-com/agentic-access/loopgantt-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/loopgantt-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/loopgantt-com/plans/loopgantt-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/loopgantt-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/loopgantt-com/rules/loopgantt-com-rules.yml
  title: ''
  type: Spectral
  url: rules/loopgantt-com-rules.yml
- group: design
  href: https://artifacts.apis.io/loopgantt-com/json-ld/loopgantt-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/loopgantt-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/loopgantt-com/vocabulary/loopgantt-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/loopgantt-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/loopgantt-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/loopgantt-com/data-model/loopgantt-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/loopgantt-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/loopgantt-com/errors/loopgantt-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/loopgantt-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/loopgantt-com/conformance/loopgantt-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loopgantt-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/loopgantt-com/llms/loopgantt-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loopgantt-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/loopgantt-com/well-known/loopgantt-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/loopgantt-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/loopgantt-com/hosts/loopgantt-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/loopgantt-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/loopgantt-com/vendors/loopgantt-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/loopgantt-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://loopgantt.com/pricing
- group: start
  title: ''
  type: Login
  url: https://loopgantt.com/auth/login
- group: company
  title: ''
  type: Blog
  url: https://loopgantt.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://loopgantt.com/templates/employee-onboarding
- group: docs
  title: ''
  type: APIReference
  url: https://loopgantt.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/loopgantt-com/authentication/loopgantt-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/loopgantt-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/loopgantt-com/security/loopgantt-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loopgantt-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://loopgantt.com/
- group: docs
  title: ''
  type: Documentation
  url: https://loopgantt.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://loopgantt.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://loopgantt.com/terms
created: '2026-11-17'
description: LoopGantt provides AI‑powered Gantt chart and project management software that automates scheduling using the Critical Path Method. It offers free tier access, AI‑generated task plans, industry templates, and real‑time collaboration without installation. Built by Loopends Studios, the platform targets project managers, freelancers, small teams, and students, delivering cloud‑first storage, dark/light mode, and integrations for modern web browsers.
image: https://loopgantt.com/og-image.png
json_schemas:
- name: CreateGanttRequest
  property_count: 7
  slug: loopgantt-com-create-gantt-request
- name: CreateGanttResponse
  property_count: 2
  slug: loopgantt-com-create-gantt-response
- name: CreateMeetingRequest
  property_count: 13
  slug: loopgantt-com-create-meeting-request
- name: CreateProjectResponse
  property_count: 2
  slug: loopgantt-com-create-project-response
- name: CreateTaskRequest
  property_count: 16
  slug: loopgantt-com-create-task-request
- name: UpdateTaskRequest
  property_count: 13
  slug: loopgantt-com-update-task-request
jsonld:
- class_count: 46
  name: Loopgantt Com Context
  property_count: 97
  slug: loopgantt-com-context
layout: provider
modified: '2026-11-17'
name: LoopGantt
nav: Providers
network: true
overview: 'LoopGantt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Gantt API, Links API, Me API, and 5 more. Tagged areas include Project Management, Artificial Intelligence, Gantt Chart, Scheduling, and Software-as-a-Service.


  The LoopGantt catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LoopGantt''s developer surface includes pricing, engineering blog, getting-started guide, API reference, authentication, documentation, and 19 more developer resources.'
plans:
- name: LoopGantt Plans Pricing
  plan_count: 3
  slug: loopgantt-com-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: LoopGantt API Rules
  rule_count: 56
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 10
  slug: loopgantt-com-rules
score:
  band: strong
  composite: 55.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 51.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.38
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 76.8
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/loopgantt-com/loopgantt-com-2026-12-08T225315.png
security:
- kind: authentication
  name: LoopGantt Authentication
  slug: loopgantt-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: LoopGantt Domain Security
  slug: loopgantt-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: loopgantt-com-create-project-and-schedule
  slug: loopgantt-com-create-project-and-schedule
  url: https://artifacts.apis.io/loopgantt-com/skills/loopgantt-com-create-project-and-schedule.md
slug: loopgantt-com
tags:
- Project Management
- Artificial Intelligence
- Gantt Chart
- Scheduling
- Software-as-a-Service
website: https://loopgantt.com/
---
