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
    error_semantics: derived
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: ReminderIt Agentic Access
  operation_count: 16
  slug: reminderit-com-agentic-access
  summary_line: 16 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.reminderit.com
  baseurl_source: declared
  description: The Logs API from ReminderIt — 1 operation(s) for logs.
  name: ReminderIt Logs API
  slug: reminderit-com-logs-api
- baseURL: https://api.reminderit.com
  baseurl_source: declared
  description: The Recipients API from ReminderIt — 1 operation(s) for recipients.
  name: ReminderIt Recipients API
  slug: reminderit-com-recipients-api
- baseURL: https://api.reminderit.com
  baseurl_source: declared
  description: The Reminders API from ReminderIt — 2 operation(s) for reminders.
  name: ReminderIt Reminders API
  slug: reminderit-com-reminders-api
- baseURL: https://api.reminderit.com
  baseurl_source: declared
  description: The Usage API from ReminderIt — 1 operation(s) for usage.
  name: ReminderIt Usage API
  slug: reminderit-com-usage-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/reminderit-com/capabilities/reminderit-com-capability-edges.yml
  title: ReminderIt Business Capability Map
  type: CapabilityMap
  url: capabilities/reminderit-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/reminderit-com/agentic-access/reminderit-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reminderit-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/reminderit-com/plans/reminderit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reminderit-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/reminderit-com/rules/reminderit-com-rules.yml
  title: ''
  type: Spectral
  url: rules/reminderit-com-rules.yml
- group: design
  href: https://artifacts.apis.io/reminderit-com/json-ld/reminderit-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/reminderit-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/reminderit-com/vocabulary/reminderit-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reminderit-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/reminderit-com/data-model/reminderit-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reminderit-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/reminderit-com/changelog/reminderit-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/reminderit-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/reminderit-com/errors/reminderit-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reminderit-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reminderit-com/conformance/reminderit-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reminderit-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/reminderit-com/llms/reminderit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reminderit-com-llms.txt
- group: other
  href: https://artifacts.apis.io/reminderit-com/hosts/reminderit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reminderit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/reminderit-com/vendors/reminderit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reminderit-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/reminderit-com/packages/reminderit-com-packages.yml
  title: ''
  type: SDKs
  url: packages/reminderit-com-packages.yml
- group: build
  href: https://artifacts.apis.io/reminderit-com/packages/reminderit-com-packages.yml
  title: ''
  type: Packages
  url: packages/reminderit-com-packages.yml
- group: start
  title: ''
  type: Login
  url: https://reminderit.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://reminderit.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://reminderit.com/blog/whatsapp-reminderit-number-setup
- group: auth
  href: https://artifacts.apis.io/reminderit-com/authentication/reminderit-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reminderit-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/reminderit-com/security/reminderit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reminderit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reminderit.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://reminderit.com/developers/api
- group: docs
  title: ''
  type: Documentation
  url: https://reminderit.com/about
- group: docs
  title: ''
  type: APIReference
  url: https://reminderit.com/developers/api
- group: commercial
  title: ''
  type: Pricing
  url: https://reminderit.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://reminderit.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.reminderit.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reminderit.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reminderit.com/legal/privacy
created: '2026-11-22'
description: ReminderIt is a WhatsApp‑first reminder service operated by NVS Ventures, an Indian software company. It lets users set reminders via WhatsApp that trigger a real phone call at the scheduled time, supporting recurring schedules, multiple languages, and caregiver notifications. The platform targets individuals, families, and caregivers worldwide, offering a free 7‑day trial and paid plans with extensive call limits.
image: https://reminderit.com/og-image.png
json_schemas:
- name: DeliveryLog
  property_count: 6
  slug: reminderit-com-delivery-log
- name: Recipient
  property_count: 5
  slug: reminderit-com-recipient
- name: ReminderCreate
  property_count: 9
  slug: reminderit-com-reminder-create
- name: Reminder
  property_count: 15
  slug: reminderit-com-reminder
- name: ReminderUpdate
  property_count: 7
  slug: reminderit-com-reminder-update
- name: Usage
  property_count: 7
  slug: reminderit-com-usage
jsonld:
- class_count: 7
  name: Reminderit Com Context
  property_count: 33
  slug: reminderit-com-context
layout: provider
modified: '2026-11-22'
name: ReminderIt
nav: Providers
network: true
overview: 'ReminderIt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Logs API, Recipients API, Reminders API, and 1 more. Tagged areas include Reminder, WhatsApp, Voice Call, Healthcare, and Software-as-a-Service.


  The ReminderIt catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ReminderIt''s developer surface includes changelog, getting-started guide, authentication, documentation, API reference, pricing, engineering blog, and 22 more developer resources.'
plans:
- name: ReminderIt Plans Pricing
  plan_count: 2
  slug: reminderit-com-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: ReminderIt API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: reminderit-com-rules
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 12.1
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.51
  coverage:
    artifact_dirs: 24
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 74.5
    developer_ergonomics: 58.1
    discoverability: 73.2
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ReminderIt Authentication
  slug: reminderit-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ReminderIt Domain Security
  slug: reminderit-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reminderit-com
tags:
- Reminder
- WhatsApp
- Voice Call
- Healthcare
- Software-as-a-Service
website: https://reminderit.com/
---
