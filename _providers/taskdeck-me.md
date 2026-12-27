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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.taskdeck.me
  baseurl_source: declared
  description: 'TaskDeck API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: TaskDeck API
  slug: taskdeck-me-api
artifact_total: 8
asyncapis:
- description: ''
  name: Taskdeck Me Webhooks
  slug: taskdeck-me-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/taskdeck-me/plans/taskdeck-me-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/taskdeck-me-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/taskdeck-me/rules/taskdeck-me-rules.yml
  title: ''
  type: Spectral
  url: rules/taskdeck-me-rules.yml
- group: design
  href: https://artifacts.apis.io/taskdeck-me/json-ld/taskdeck-me-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/taskdeck-me-context.jsonld
- group: design
  href: https://artifacts.apis.io/taskdeck-me/vocabulary/taskdeck-me-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/taskdeck-me-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/taskdeck-me/asyncapi/taskdeck-me-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/taskdeck-me-webhooks.yml
- group: design
  href: https://artifacts.apis.io/taskdeck-me/data-model/taskdeck-me-data-model.yml
  title: ''
  type: DataModel
  url: data-model/taskdeck-me-data-model.yml
- group: operate
  href: https://artifacts.apis.io/taskdeck-me/changelog/taskdeck-me-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/taskdeck-me-changelog.yml
- group: auth
  href: https://artifacts.apis.io/taskdeck-me/authentication/taskdeck-me-authentication.yml
  title: ''
  type: Authentication
  url: authentication/taskdeck-me-authentication.yml
- group: design
  href: https://artifacts.apis.io/taskdeck-me/conformance/taskdeck-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/taskdeck-me-conformance.yml
- group: agent
  href: https://artifacts.apis.io/taskdeck-me/llms/taskdeck-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taskdeck-me-llms.txt
- group: agent
  href: https://artifacts.apis.io/taskdeck-me/well-known/taskdeck-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/taskdeck-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/taskdeck-me/hosts/taskdeck-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taskdeck-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/taskdeck-me/vendors/taskdeck-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/taskdeck-me-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://taskdeck.me/integrations/webhooks
- group: start
  title: ''
  type: Login
  url: https://app.taskdeck.me/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://taskdeck.me/changelog
- group: auth
  href: https://artifacts.apis.io/taskdeck-me/security/taskdeck-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taskdeck-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taskdeck.me/
- group: docs
  title: ''
  type: Documentation
  url: https://taskdeck.me/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://taskdeck.me/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://taskdeck.me/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://taskdeck.me/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://taskdeck.me/privacy
- group: operate
  title: ''
  type: Support
  url: https://taskdeck.me/security
created: '2026-11-25'
description: TaskDeck, built by Ampliative LLC, offers an AI‑first task management platform that lets small teams share boards with both human users and AI agents. The service integrates with popular AI assistants like Claude, ChatGPT and Codex, and provides automation rules, sprint planning, timelines, and insights. It aims to streamline work by allowing tasks to be created, assigned, and completed directly from AI environments, reducing context switching and enhancing productivity for collaborative teams.
image: https://taskdeck.me/social-preview.png
json_schemas:
- name: PostV1HooksIdRequest
  property_count: 4
  slug: taskdeck-me-post-v1-hooks-id-request
jsonld:
- class_count: 1
  name: Taskdeck Me Context
  property_count: 4
  slug: taskdeck-me-context
layout: provider
modified: '2026-11-25'
name: TaskDeck
nav: Providers
network: true
overview: 'TaskDeck is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Task Management, Collaboration, Automation, and Small Teams.


  The TaskDeck catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  TaskDeck''s developer surface includes changelog, authentication, documentation, getting-started guide, pricing, support, and 18 more developer resources.'
plans:
- name: TaskDeck Plans Pricing
  plan_count: 3
  slug: taskdeck-me-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: TaskDeck API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: taskdeck-me-rules
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 39.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.54
  coverage:
    artifact_dirs: 21
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 37.2
    discoverability: 73.2
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TaskDeck Authentication
  slug: taskdeck-me-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TaskDeck Domain Security
  slug: taskdeck-me-domain-security
  summary_line: TLSv1.3 · DMARC
slug: taskdeck-me
tags:
- Artificial Intelligence
- Task Management
- Collaboration
- Automation
- Small Teams
website: https://taskdeck.me/
---
