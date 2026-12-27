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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: TimeLodge Agentic Access
  operation_count: 29
  slug: timelodge-com-agentic-access
  summary_line: 29 operations · 8 acting
api_count: 1
apis:
- baseURL: https://timelodge.com/api/v1
  baseurl_source: declared
  description: Read workspace approvals.
  name: TimeLodge Approvals API
  slug: timelodge-com-approvals-api
- baseURL: https://timelodge.com/api/v1
  baseurl_source: declared
  description: Read and write workspace clients.
  name: TimeLodge Clients API
  slug: timelodge-com-clients-api
- baseURL: https://timelodge.com/api/v1
  baseurl_source: declared
  description: Read workspace estimates.
  name: TimeLodge Estimates API
  slug: timelodge-com-estimates-api
- baseURL: https://timelodge.com/api/v1
  baseurl_source: declared
  description: Read and write workspace expenses.
  name: TimeLodge Expenses API
  slug: timelodge-com-expenses-api
- baseURL: https://timelodge.com/api/v1
  baseurl_source: declared
  description: Validate credentials before making data requests.
  name: TimeLodge Getting started API
  slug: timelodge-com-getting-started-api
- baseURL: https://timelodge.com/api/v1
  baseurl_source: declared
  description: Read workspace invoices.
  name: TimeLodge Invoices API
  slug: timelodge-com-invoices-api
- baseURL: https://timelodge.com/api/v1
  baseurl_source: declared
  description: Read workspace payments.
  name: TimeLodge Payments API
  slug: timelodge-com-payments-api
- baseURL: https://timelodge.com/api/v1
  baseurl_source: declared
  description: Read workspace people.
  name: TimeLodge People API
  slug: timelodge-com-people-api
- baseURL: https://timelodge.com/api/v1
  baseurl_source: declared
  description: Read and write workspace projects.
  name: TimeLodge Projects API
  slug: timelodge-com-projects-api
- baseURL: https://timelodge.com/api/v1
  baseurl_source: declared
  description: Read and write workspace tasks.
  name: TimeLodge Tasks API
  slug: timelodge-com-tasks-api
- baseURL: https://timelodge.com/api/v1
  baseurl_source: declared
  description: Read and write workspace time-entries.
  name: TimeLodge Time Entries API
  slug: timelodge-com-time-entries-api
artifact_total: 28
asyncapis:
- description: ''
  name: Timelodge Com Webhooks
  slug: timelodge-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/timelodge-com/capabilities/timelodge-com-capability-edges.yml
  title: TimeLodge Business Capability Map
  type: CapabilityMap
  url: capabilities/timelodge-com-capability-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://timelodge.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://timelodge.com/privacy
- group: agent
  href: https://artifacts.apis.io/timelodge-com/agentic-access/timelodge-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/timelodge-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/timelodge-com/plans/timelodge-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/timelodge-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/timelodge-com/rules/timelodge-com-rules.yml
  title: ''
  type: Spectral
  url: rules/timelodge-com-rules.yml
- group: design
  href: https://artifacts.apis.io/timelodge-com/json-ld/timelodge-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/timelodge-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/timelodge-com/vocabulary/timelodge-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/timelodge-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/timelodge-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/timelodge-com/asyncapi/timelodge-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/timelodge-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/timelodge-com/data-model/timelodge-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/timelodge-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/timelodge-com/conventions/timelodge-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/timelodge-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/timelodge-com/conventions/timelodge-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/timelodge-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/timelodge-com/authentication/timelodge-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/timelodge-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/timelodge-com/errors/timelodge-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/timelodge-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/timelodge-com/conformance/timelodge-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/timelodge-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/timelodge-com/llms/timelodge-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/timelodge-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/timelodge-com/well-known/timelodge-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/timelodge-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/timelodge-com/hosts/timelodge-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/timelodge-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/timelodge-com/vendors/timelodge-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/timelodge-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://timelodge.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://timelodge.com/help/getting-started/create-account-and-workspace
- group: docs
  title: ''
  type: APIReference
  url: https://timelodge.com/developers
- group: company
  title: ''
  type: Website
  url: https://timelodge.com/
- group: docs
  title: ''
  type: Documentation
  url: https://timelodge.com/help
- group: commercial
  title: ''
  type: Pricing
  url: https://timelodge.com/pricing
- group: auth
  href: https://artifacts.apis.io/timelodge-com/security/timelodge-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/timelodge-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://timelodge.com/
created: '2026-11-26'
description: TimeLodge provides a cloud‑based platform for time tracking, invoicing, and payments tailored to freelancers, agencies, and small businesses. Users can log billable hours, generate professional invoices, accept online payments, and integrate with popular tools. The service emphasizes ease of use, automation of recurring invoices, and detailed reporting to help businesses understand profitability and streamline workflows.
image: https://timelodge.com/social-preview.png
json_schemas:
- name: ClientWrite
  property_count: 8
  slug: timelodge-com-client-write
- name: ExpenseWrite
  property_count: 11
  slug: timelodge-com-expense-write
- name: PingResponse
  property_count: 1
  slug: timelodge-com-ping-response
- name: ProjectWrite
  property_count: 13
  slug: timelodge-com-project-write
- name: TimeEntryCollection
  property_count: 3
  slug: timelodge-com-time-entry-collection
- name: TimeEntryWrite
  property_count: 8
  slug: timelodge-com-time-entry-write
jsonld:
- class_count: 40
  name: Timelodge Com Context
  property_count: 89
  slug: timelodge-com-context
layout: provider
modified: '2026-11-26'
name: TimeLodge
nav: Providers
network: true
overview: 'TimeLodge publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Approvals API, Clients API, Estimates API, and 8 more. Tagged areas include Time Tracking, Invoicing, Payments, Freelancers, and Small Business.


  The TimeLodge catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  TimeLodge''s developer surface includes authentication, getting-started guide, API reference, documentation, pricing, and 23 more developer resources.'
plans:
- name: TimeLodge Plans Pricing
  plan_count: 4
  slug: timelodge-com-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: TimeLodge API Rules
  rule_count: 68
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 3
  slug: timelodge-com-rules
score:
  band: developing
  composite: 49.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 19.5
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.82
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.2
    developer_ergonomics: 41.3
    discoverability: 73.2
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TimeLodge Authentication
  slug: timelodge-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TimeLodge Domain Security
  slug: timelodge-com-domain-security
  summary_line: TLSv1.3
skill_count: 4
skills:
- name: timelodge-com-create-and-retrieve-time-entry
  slug: timelodge-com-create-and-retrieve-time-entry
  url: https://artifacts.apis.io/timelodge-com/skills/timelodge-com-create-and-retrieve-time-entry.md
- name: timelodge-com-create-client
  slug: timelodge-com-create-client
  url: https://artifacts.apis.io/timelodge-com/skills/timelodge-com-create-client.md
- name: timelodge-com-create-expense
  slug: timelodge-com-create-expense
  url: https://artifacts.apis.io/timelodge-com/skills/timelodge-com-create-expense.md
- name: timelodge-com-create-task
  slug: timelodge-com-create-task
  url: https://artifacts.apis.io/timelodge-com/skills/timelodge-com-create-task.md
slug: timelodge-com
tags:
- Time Tracking
- Invoicing
- Payments
- Freelancers
- Small Business
website: https://timelodge.com/
---
