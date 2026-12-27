---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Planzer.io Agentic Access
  operation_count: 9
  slug: planzer-io-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.planzer.io/v1
  baseurl_source: declared
  description: The Account API from Planzer.io, for account.
  name: Planzer.io Account API
  slug: planzer-io-account-api
- baseURL: https://api.planzer.io/v1
  baseurl_source: declared
  description: The Projects and tags API from Planzer.io, for projects and tags.
  name: Planzer.io Projects and tags API
  slug: planzer-io-projects-and-tags-api
- baseURL: https://api.planzer.io/v1
  baseurl_source: declared
  description: The Tasks API from Planzer.io, for tasks.
  name: Planzer.io Tasks API
  slug: planzer-io-tasks-api
- baseURL: https://api.planzer.io/v1
  baseurl_source: declared
  description: 'Planzer POSTs `{ "event": "task.created", "created_at": "…", "data": <Task> }` as JSON to your https URL as soon as the event happens. Answer 410 Gone to unsubscribe. Webhooks created with a key are r'
  name: Planzer.io Webhooks API
  slug: planzer-io-webhooks-api
artifact_total: 18
asyncapis:
- description: ''
  name: Planzer Io Webhooks
  slug: planzer-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/planzer-io/agentic-access/planzer-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/planzer-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/planzer-io/plans/planzer-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/planzer-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/planzer-io/rules/planzer-io-rules.yml
  title: ''
  type: Spectral
  url: rules/planzer-io-rules.yml
- group: design
  href: https://artifacts.apis.io/planzer-io/json-ld/planzer-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/planzer-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/planzer-io/vocabulary/planzer-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/planzer-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/planzer-io/asyncapi/planzer-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/planzer-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/planzer-io/data-model/planzer-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/planzer-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/planzer-io/conventions/planzer-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/planzer-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/planzer-io/conventions/planzer-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/planzer-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/planzer-io/errors/planzer-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/planzer-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/planzer-io/conformance/planzer-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/planzer-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/planzer-io/llms/planzer-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/planzer-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/planzer-io/mcp/planzer-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/planzer-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/planzer-io/well-known/planzer-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/planzer-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/planzer-io/hosts/planzer-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/planzer-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/planzer-io/vendors/planzer-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/planzer-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://planzer.io/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://help.planzer.io
- group: start
  title: ''
  type: SignUp
  url: https://app.planzer.io/register
- group: auth
  title: ''
  type: Security
  url: https://planzer.io/security/
- group: operate
  title: ''
  type: Roadmap
  url: https://planzer.io/roadmap/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://planzer.io/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://planzer.io/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://planzer.io/press/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://planzer.io/developer/
- group: company
  title: ''
  type: Blog
  url: https://planzer.io/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.planzer.io/c/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://help.planzer.io/
- group: docs
  title: ''
  type: APIReference
  url: https://api.planzer.io/docs
- group: auth
  href: https://artifacts.apis.io/planzer-io/authentication/planzer-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/planzer-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/planzer-io/security/planzer-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/planzer-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://planzer.io/
created: '2026-12-24'
description: Planzer.io is a daily planner app that combines native tasks, calendar planning, time‑blocking, focus modes and integrates with 19 third‑party tools. It helps users organize tasks, schedule time slots, and sync everything to their calendars, offering a free plan with no credit‑card required and premium features for advanced productivity.
image: https://planzer.io/wp-content/uploads/2026/10/home.png
json_schemas:
- name: Me
  property_count: 4
  slug: planzer-io-me
- name: NewTask
  property_count: 8
  slug: planzer-io-new-task
- name: Project
  property_count: 4
  slug: planzer-io-project
- name: Tag
  property_count: 3
  slug: planzer-io-tag
- name: Task
  property_count: 14
  slug: planzer-io-task
- name: Webhook
  property_count: 3
  slug: planzer-io-webhook
jsonld:
- class_count: 8
  name: Planzer Io Context
  property_count: 25
  slug: planzer-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.planzer.io.
  name: Planzer.io MCP Server
  slug: planzer-io-mcp-yml
modified: '2026-12-24'
name: Planzer.io
nav: Providers
network: true
overview: 'Planzer.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Projects and tags API, Tasks API, and 1 more. Tagged areas include Company, Productivity, Planner, Calendar, and Time Blocking.


  The Planzer.io catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Planzer.io''s developer surface includes support, signup flow, pricing, engineering blog, getting-started guide, documentation, API reference, and 25 more developer resources.'
plans:
- name: Planzer.io Plans Pricing
  plan_count: 1
  slug: planzer-io-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Planzer.io API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: planzer-io-rules
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.19
  coverage:
    artifact_dirs: 22
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 72.5
    developer_ergonomics: 55.8
    discoverability: 76.7
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Planzer.io Authentication
  slug: planzer-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Planzer.io Domain Security
  slug: planzer-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: planzer-io
tags:
- Company
- Productivity
- Planner
- Calendar
- Time Blocking
website: https://planzer.io/
---
