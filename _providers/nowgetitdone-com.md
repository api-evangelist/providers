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
  band: agent-native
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 67.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 1
  name: GetItDone Agentic Access
  operation_count: 48
  slug: nowgetitdone-com-agentic-access
  summary_line: 48 operations · 28 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.nowgetitdone.com
  baseurl_source: declared
  description: The organization's API credentials — list, mint and revoke.
  name: GetItDone API keys API
  slug: nowgetitdone-com-api-keys-api
- baseURL: https://app.nowgetitdone.com
  baseurl_source: declared
  description: Task file attachments — two-phase presigned uploads and short-lived presigned downloads.
  name: GetItDone Attachments API
  slug: nowgetitdone-com-attachments-api
- baseURL: https://app.nowgetitdone.com
  baseurl_source: declared
  description: 'The credential user''s per-date daily board: a TODO (plan) section and a PROGRESS section, each holding planned tasks.'
  name: GetItDone Daily plan API
  slug: nowgetitdone-com-daily-plan-api
- baseURL: https://app.nowgetitdone.com
  baseurl_source: declared
  description: The organization's member roster.
  name: GetItDone Members API
  slug: nowgetitdone-com-members-api
- baseURL: https://app.nowgetitdone.com
  baseurl_source: declared
  description: Notes
  name: GetItDone Notes API
  slug: nowgetitdone-com-notes-api
- baseURL: https://app.nowgetitdone.com
  baseurl_source: declared
  description: Organizations (workspaces) — the tenant every task, project and API credential belongs to.
  name: GetItDone Organizations API
  slug: nowgetitdone-com-organizations-api
- baseURL: https://app.nowgetitdone.com
  baseurl_source: declared
  description: Named groupings of tasks within an organization.
  name: GetItDone Projects API
  slug: nowgetitdone-com-projects-api
- baseURL: https://app.nowgetitdone.com
  baseurl_source: declared
  description: Finish-to-start links between tasks — what a task is blocked by and what it blocks. The graph is guaranteed acyclic, and blocked state is derived on read rather than stored.
  name: GetItDone Task dependencies API
  slug: nowgetitdone-com-task-dependencies-api
- baseURL: https://app.nowgetitdone.com
  baseurl_source: declared
  description: The per-day ledger of a repeating task — one date-keyed row per day it is due, each completed or skipped independently (including past days and days finished early).
  name: GetItDone Task occurrences API
  slug: nowgetitdone-com-task-occurrences-api
- baseURL: https://app.nowgetitdone.com
  baseurl_source: declared
  description: Tasks — the core work items. Public ids are product short ids (`T-123`); every content change is an immutable version, browsable via the history endpoint.
  name: GetItDone Tasks API
  slug: nowgetitdone-com-tasks-api
- baseURL: https://app.nowgetitdone.com
  baseurl_source: declared
  description: Plan usage — billing period, per-meter consumption, and the per-credential burst policy.
  name: GetItDone Usage API
  slug: nowgetitdone-com-usage-api
- baseURL: https://app.nowgetitdone.com
  baseurl_source: declared
  description: Outbound customer webhook endpoints (PRO+) — register, verify, rotate secrets, send test events, and read the delivery log.
  name: GetItDone Webhook endpoints API
  slug: nowgetitdone-com-webhook-endpoints-api
artifact_total: 30
asyncapis:
- description: ''
  name: Nowgetitdone Com Webhooks
  slug: nowgetitdone-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/nowgetitdone-com/capabilities/nowgetitdone-com-capability-edges.yml
  title: GetItDone Business Capability Map
  type: CapabilityMap
  url: capabilities/nowgetitdone-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nowgetitdone-com/agentic-access/nowgetitdone-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nowgetitdone-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/nowgetitdone-com/plans/nowgetitdone-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nowgetitdone-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nowgetitdone-com/rules/nowgetitdone-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nowgetitdone-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nowgetitdone-com/json-ld/nowgetitdone-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nowgetitdone-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/nowgetitdone-com/vocabulary/nowgetitdone-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nowgetitdone-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nowgetitdone-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nowgetitdone-com/asyncapi/nowgetitdone-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nowgetitdone-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/nowgetitdone-com/data-model/nowgetitdone-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nowgetitdone-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/nowgetitdone-com/changelog/nowgetitdone-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nowgetitdone-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/nowgetitdone-com/conventions/nowgetitdone-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nowgetitdone-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/nowgetitdone-com/conventions/nowgetitdone-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nowgetitdone-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nowgetitdone-com/authentication/nowgetitdone-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nowgetitdone-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/nowgetitdone-com/errors/nowgetitdone-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nowgetitdone-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nowgetitdone-com/conformance/nowgetitdone-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nowgetitdone-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nowgetitdone-com/llms/nowgetitdone-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nowgetitdone-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/nowgetitdone-com/well-known/nowgetitdone-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nowgetitdone-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nowgetitdone-com/hosts/nowgetitdone-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nowgetitdone-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nowgetitdone-com/vendors/nowgetitdone-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nowgetitdone-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nowgetitdone.com/
- group: start
  title: ''
  type: Login
  url: https://app.nowgetitdone.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://nowgetitdone.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://nowgetitdone.com/changelog
- group: auth
  href: https://artifacts.apis.io/nowgetitdone-com/security/nowgetitdone-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nowgetitdone-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nowgetitdone.com/
- group: docs
  title: ''
  type: Documentation
  url: https://nowgetitdone.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://nowgetitdone.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://nowgetitdone.com/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://nowgetitdone.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://nowgetitdone.com/blog
- group: operate
  title: ''
  type: Support
  url: https://nowgetitdone.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nowgetitdone.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nowgetitdone.com/terms
created: '2026-11-19'
description: GetItDone provides an AI‑enhanced task coordination platform for teams, allowing multiple AI agents and human users to share a unified board, assign tasks, and collaborate in real time. The service integrates with popular models like Claude, ChatGPT, Codex, and Cursor, offering free seats for AI agents while charging per human user. Features include AI‑driven task suggestions, automated release notes, and seamless integrations with Slack and other tools, aiming to streamline workflow across development and operations teams.
image: https://nowgetitdone.com/opengraph-image-35z9bs?4c6cd9499803a1dc
json_schemas:
- name: CreatedApiKey
  property_count: 9
  slug: nowgetitdone-com-created-api-key
- name: CreatedWebhookEndpoint
  property_count: 9
  slug: nowgetitdone-com-created-webhook-endpoint
- name: RotatedWebhookEndpointSecret
  property_count: 10
  slug: nowgetitdone-com-rotated-webhook-endpoint-secret
- name: Task
  property_count: 17
  slug: nowgetitdone-com-task
- name: Usage
  property_count: 5
  slug: nowgetitdone-com-usage
- name: WebhookEndpoint
  property_count: 8
  slug: nowgetitdone-com-webhook-endpoint
jsonld:
- class_count: 77
  name: Nowgetitdone Com Context
  property_count: 112
  slug: nowgetitdone-com-context
layout: provider
modified: '2026-11-19'
name: GetItDone
nav: Providers
network: true
overview: 'GetItDone publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including API keys API, Attachments API, Daily plan API, and 9 more. Tagged areas include Artificial Intelligence, Task Management, Collaboration, Productivity, and Software-as-a-Service.


  The GetItDone catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  GetItDone''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 26 more developer resources.'
plans:
- name: GetItDone Plans Pricing
  plan_count: 3
  slug: nowgetitdone-com-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: GetItDone API Rules
  rule_count: 72
  severity_counts:
    error: 63
    hint: 0
    info: 4
    warn: 5
  slug: nowgetitdone-com-rules
score:
  band: strong
  composite: 59.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.39
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 79.6
    developer_ergonomics: 57.6
    discoverability: 83.9
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: GetItDone Authentication
  slug: nowgetitdone-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: GetItDone Domain Security
  slug: nowgetitdone-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: nowgetitdone-com-create-and-append-note
  slug: nowgetitdone-com-create-and-append-note
  url: https://artifacts.apis.io/nowgetitdone-com/skills/nowgetitdone-com-create-and-append-note.md
- name: nowgetitdone-com-create-get-list-projects
  slug: nowgetitdone-com-create-get-list-projects
  url: https://artifacts.apis.io/nowgetitdone-com/skills/nowgetitdone-com-create-get-list-projects.md
- name: nowgetitdone-com-manage-task-dependencies
  slug: nowgetitdone-com-manage-task-dependencies
  url: https://artifacts.apis.io/nowgetitdone-com/skills/nowgetitdone-com-manage-task-dependencies.md
- name: nowgetitdone-com-manage-task
  slug: nowgetitdone-com-manage-task
  url: https://artifacts.apis.io/nowgetitdone-com/skills/nowgetitdone-com-manage-task.md
- name: nowgetitdone-com-upload-attachment
  slug: nowgetitdone-com-upload-attachment
  url: https://artifacts.apis.io/nowgetitdone-com/skills/nowgetitdone-com-upload-attachment.md
slug: nowgetitdone-com
tags:
- Artificial Intelligence
- Task Management
- Collaboration
- Productivity
- Software-as-a-Service
website: https://nowgetitdone.com/
---
