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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Ledgo CRM Agentic Access
  operation_count: 36
  slug: ledgo-io-agentic-access
  summary_line: 36 operations · 15 acting
api_count: 1
apis:
- baseURL: https://ledgo.io/api/v1
  baseurl_source: declared
  description: Organisations contacts belong to.
  name: Ledgo CRM Companies API
  slug: ledgo-io-companies-api
- baseURL: https://ledgo.io/api/v1
  baseurl_source: declared
  description: People. A contact can have several phone numbers and email addresses.
  name: Ledgo CRM Contacts API
  slug: ledgo-io-contacts-api
- baseURL: https://ledgo.io/api/v1
  baseurl_source: declared
  description: 'The shared inbox: WhatsApp, chat and other channels. Reply as the key''s owner.'
  name: Ledgo CRM Conversations API
  slug: ledgo-io-conversations-api
- baseURL: https://ledgo.io/api/v1
  baseurl_source: declared
  description: Qualified opportunities with a value and an expected close date.
  name: Ledgo CRM Deals API
  slug: ledgo-io-deals-api
- baseURL: https://ledgo.io/api/v1
  baseurl_source: declared
  description: Enquiries, in a pipeline of stages. Stage rules (a required follow-up or amount) apply through the API as in the app.
  name: Ledgo CRM Leads API
  slug: ledgo-io-leads-api
- baseURL: https://ledgo.io/api/v1
  baseurl_source: declared
  description: Read access to quotes and invoices with their lines, totals and status.
  name: Ledgo CRM Quotes and invoices API
  slug: ledgo-io-quotes-and-invoices-api
- baseURL: https://ledgo.io/api/v1
  baseurl_source: declared
  description: To-dos with a due time and an assignee, linked to records.
  name: Ledgo CRM Tasks API
  slug: ledgo-io-tasks-api
- baseURL: https://ledgo.io/api/v1
  baseurl_source: declared
  description: Who the key acts as, the team, pipelines and custom fields. Use these ids in the other calls.
  name: Ledgo CRM Workspace API
  slug: ledgo-io-workspace-api
artifact_total: 19
asyncapis:
- description: ''
  name: Ledgo Io Webhooks
  slug: ledgo-io-webhooks
common:
- group: other
  href: https://artifacts.apis.io/ledgo-io/capabilities/ledgo-io-capability-edges.yml
  title: Ledgo CRM Business Capability Map
  type: CapabilityMap
  url: capabilities/ledgo-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ledgo-io/agentic-access/ledgo-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ledgo-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ledgo-io/plans/ledgo-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ledgo-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ledgo-io/rules/ledgo-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ledgo-io-rules.yml
- group: design
  href: https://artifacts.apis.io/ledgo-io/json-ld/ledgo-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ledgo-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/ledgo-io/vocabulary/ledgo-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ledgo-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ledgo-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ledgo-io/asyncapi/ledgo-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ledgo-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ledgo-io/data-model/ledgo-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ledgo-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/ledgo-io/errors/ledgo-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ledgo-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ledgo-io/conformance/ledgo-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ledgo-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ledgo-io/llms/ledgo-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ledgo-io-llms.txt
- group: other
  href: https://artifacts.apis.io/ledgo-io/hosts/ledgo-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ledgo-io-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://ledgo.io/sign-in
- group: start
  title: ''
  type: GettingStarted
  url: https://ledgo.io/crm-for/accounting-firms
- group: auth
  href: https://artifacts.apis.io/ledgo-io/authentication/ledgo-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ledgo-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ledgo-io/security/ledgo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ledgo-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ledgo.io
- group: docs
  title: ''
  type: Documentation
  url: https://ledgo.io/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://ledgo.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ledgo.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ledgo.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://ledgo.io/support
created: '2026-11-13'
description: Ledgo CRM provides an AI‑powered customer relationship management platform focused on WhatsApp, website chat, and other messaging channels. It offers contact, lead, deal, task, quote, invoice, and conversation management with API‑key authentication and webhooks. The service includes backup, role‑based access, and integrates with WhatsApp Business numbers, enabling businesses to handle inquiries, send quotes, and track sales pipelines from a unified interface. A free 14‑day trial is available without a credit card.
image: https://ledgo.io/opengraph-image
jsonld:
- class_count: 1
  name: Ledgo Io Context
  property_count: 1
  slug: ledgo-io-context
layout: provider
modified: '2026-11-13'
name: Ledgo CRM
nav: Providers
network: true
overview: 'Ledgo CRM publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Companies API, Contacts API, Conversations API, and 5 more. Tagged areas include CRM, Artificial Intelligence, Messaging, Sales, and Automation.


  The Ledgo CRM catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Ledgo CRM''s developer surface includes getting-started guide, authentication, documentation, pricing, support, and 18 more developer resources.'
plans:
- name: Ledgo CRM Plans Pricing
  plan_count: 8
  slug: ledgo-io-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Ledgo CRM API Rules
  rule_count: 55
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 3
  slug: ledgo-io-rules
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.45
  coverage:
    artifact_dirs: 22
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 59.4
    developer_ergonomics: 39.0
    discoverability: 73.2
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ledgo-io/ledgo-io-2026-12-08T224243.png
security:
- kind: authentication
  name: Ledgo CRM Authentication
  slug: ledgo-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Ledgo CRM Domain Security
  slug: ledgo-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: ledgo-io-create-company
  slug: ledgo-io-create-company
  url: https://artifacts.apis.io/ledgo-io/skills/ledgo-io-create-company.md
- name: ledgo-io-create-contact
  slug: ledgo-io-create-contact
  url: https://artifacts.apis.io/ledgo-io/skills/ledgo-io-create-contact.md
- name: ledgo-io-create-deal-with-activity
  slug: ledgo-io-create-deal-with-activity
  url: https://artifacts.apis.io/ledgo-io/skills/ledgo-io-create-deal-with-activity.md
- name: ledgo-io-manage-tasks
  slug: ledgo-io-manage-tasks
  url: https://artifacts.apis.io/ledgo-io/skills/ledgo-io-manage-tasks.md
slug: ledgo-io
tags:
- CRM
- Artificial Intelligence
- Messaging
- Sales
- Automation
- Software-as-a-Service
website: https://ledgo.io
---
