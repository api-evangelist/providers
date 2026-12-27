---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Taskaid Agentic Access
  operation_count: 26
  slug: taskaid-ai-agentic-access
  summary_line: 26 operations · 14 acting
api_count: 2
apis:
- baseURL: /
  baseurl_source: spec
  description: The account a request is made as.
  name: Taskaid Account API
  slug: taskaid-ai-account-api
- baseURL: /
  baseurl_source: spec
  description: Lists group related tasks. A task is in one list, or none.
  name: Taskaid Lists API
  slug: taskaid-ai-lists-api
- baseURL: /
  baseurl_source: spec
  description: 'One short plan per day: what to tackle, in what order, and where to start.'
  name: Taskaid Plans API
  slug: taskaid-ai-plans-api
- baseURL: /
  baseurl_source: spec
  description: 'The to-dos in your account: each has a name, and can have a day, a reminder, a note and a list.'
  name: Taskaid Tasks API
  slug: taskaid-ai-tasks-api
artifact_total: 17
asyncapis:
- description: ''
  name: Taskaid Ai Webhooks
  slug: taskaid-ai-webhooks
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.taskaid.ai/integrations/chatgpt
- group: agent
  href: https://artifacts.apis.io/taskaid-ai/agentic-access/taskaid-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/taskaid-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/taskaid-ai/plans/taskaid-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/taskaid-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/taskaid-ai/rules/taskaid-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/taskaid-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/taskaid-ai/json-ld/taskaid-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/taskaid-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/taskaid-ai/vocabulary/taskaid-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/taskaid-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/taskaid-ai/asyncapi/taskaid-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/taskaid-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/taskaid-ai/data-model/taskaid-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/taskaid-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/taskaid-ai/changelog/taskaid-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/taskaid-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/taskaid-ai/errors/taskaid-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/taskaid-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/taskaid-ai/conformance/taskaid-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/taskaid-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/taskaid-ai/llms/taskaid-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taskaid-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/taskaid-ai/well-known/taskaid-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/taskaid-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/taskaid-ai/hosts/taskaid-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taskaid-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/taskaid-ai/vendors/taskaid-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/taskaid-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://taskaid.ai/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.taskaid.ai/
- group: operate
  title: ''
  type: ChangeLog
  url: https://taskaid.ai/changelog
- group: auth
  href: https://artifacts.apis.io/taskaid-ai/scopes/taskaid-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/taskaid-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/taskaid-ai/authentication/taskaid-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/taskaid-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/taskaid-ai/security/taskaid-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taskaid-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taskaid.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://taskaid.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://taskaid.ai/docs/api
- group: operate
  title: ''
  type: Support
  url: https://taskaid.ai/support
- group: company
  title: ''
  type: Blog
  url: https://taskaid.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://taskaid.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://taskaid.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://taskaid.ai/privacy
created: '2026-11-25'
description: Taskaid provides a task management platform designed for AI agents to read, write, and manage tasks autonomously. It emphasizes simplicity, persistence across conversations, and seamless integration with various AI assistants like ChatGPT, Claude, and Gemini. Users can create lists, schedule reminders, and collaborate with agents without complex setups, all under a single personal plan.
image: https://taskaid.ai/opengraph-image?d192fddf9b3b0298
json_schemas:
- name: Account
  property_count: 2
  slug: taskaid-ai-account
- name: List
  property_count: 4
  slug: taskaid-ai-list
- name: Plan
  property_count: 5
  slug: taskaid-ai-plan
- name: Task
  property_count: 14
  slug: taskaid-ai-task
jsonld:
- class_count: 6
  name: Taskaid Ai Context
  property_count: 22
  slug: taskaid-ai-context
layout: provider
modified: '2026-11-25'
name: Taskaid
nav: Providers
network: true
overview: 'Taskaid publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Lists API, Plans API, and 1 more. Tagged areas include Company, Artificial Intelligence, Task Management, Automation, and Productivity.


  The Taskaid catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Taskaid''s developer surface includes getting-started guide, changelog, authentication, documentation, API reference, support, engineering blog, and 22 more developer resources.'
plans:
- name: Taskaid Plans Pricing
  plan_count: 1
  slug: taskaid-ai-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Taskaid API Rules
  rule_count: 67
  severity_counts:
    error: 63
    hint: 0
    info: 2
    warn: 2
  slug: taskaid-ai-rules
scopes:
- name: Taskaid Scopes
  scope_count: 2
  slug: taskaid-ai-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 55.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 51.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.26
  coverage:
    artifact_dirs: 26
    catalog_earned: 62.2
    catalog_earned_first_party: 8.0
    catalog_gap: 52.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 68.3
    developer_ergonomics: 55.8
    discoverability: 75.0
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Taskaid Authentication
  slug: taskaid-ai-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Taskaid Domain Security
  slug: taskaid-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: getting-started
  slug: getting-started
  url: https://artifacts.apis.io/taskaid-ai/skills/getting-started.md
slug: taskaid-ai
tags:
- Company
- Artificial Intelligence
- Task Management
- Automation
- Productivity
website: https://taskaid.ai/
---
