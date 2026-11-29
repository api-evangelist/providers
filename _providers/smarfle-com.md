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
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.8
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Smarfle Agentic Access
  operation_count: 14
  slug: smarfle-com-agentic-access
  summary_line: 14 operations · 5 acting
api_count: 1
apis:
- baseURL: https://www.smarfle.com/api/v1
  baseurl_source: declared
  description: The Account API from Smarfle — 1 operation(s) for account.
  name: Smarfle Account API
  slug: smarfle-com-account-api
- baseURL: https://www.smarfle.com/api/v1
  baseurl_source: declared
  description: The Customers API from Smarfle — 2 operation(s) for customers.
  name: Smarfle Customers API
  slug: smarfle-com-customers-api
- baseURL: https://www.smarfle.com/api/v1
  baseurl_source: declared
  description: The Invoices API from Smarfle — 2 operation(s) for invoices.
  name: Smarfle Invoices API
  slug: smarfle-com-invoices-api
- baseURL: https://www.smarfle.com/api/v1
  baseurl_source: declared
  description: The Jobs API from Smarfle — 2 operation(s) for jobs.
  name: Smarfle Jobs API
  slug: smarfle-com-jobs-api
- baseURL: https://www.smarfle.com/api/v1
  baseurl_source: declared
  description: The Services API from Smarfle — 1 operation(s) for services.
  name: Smarfle Services API
  slug: smarfle-com-services-api
- baseURL: https://www.smarfle.com/api/v1
  baseurl_source: declared
  description: The Webhooks API from Smarfle — 2 operation(s) for webhooks.
  name: Smarfle Webhooks API
  slug: smarfle-com-webhooks-api
artifact_total: 22
asyncapis:
- description: ''
  name: Smarfle Com Webhooks
  slug: smarfle-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/smarfle-com/agentic-access/smarfle-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smarfle-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/smarfle-com/plans/smarfle-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smarfle-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/smarfle-com/rules/smarfle-com-rules.yml
  title: ''
  type: Spectral
  url: rules/smarfle-com-rules.yml
- group: design
  href: https://artifacts.apis.io/smarfle-com/json-ld/smarfle-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/smarfle-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/smarfle-com/vocabulary/smarfle-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/smarfle-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/smarfle-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/smarfle-com/asyncapi/smarfle-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/smarfle-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/smarfle-com/data-model/smarfle-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/smarfle-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/smarfle-com/errors/smarfle-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/smarfle-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/smarfle-com/conformance/smarfle-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smarfle-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/smarfle-com/llms/smarfle-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smarfle-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/smarfle-com/well-known/smarfle-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smarfle-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/smarfle-com/hosts/smarfle-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smarfle-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/smarfle-com/vendors/smarfle-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/smarfle-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.smarfle.com/features/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.smarfle.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.smarfle.com/help-center
- group: operate
  title: ''
  type: StatusPage
  url: https://www.smarfle.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smarfle.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.smarfle.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.smarfle.com/auth/login
- group: start
  title: ''
  type: GettingStarted
  url: https://www.smarfle.com/features/client-portal
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/smarfle
- group: auth
  href: https://artifacts.apis.io/smarfle-com/authentication/smarfle-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smarfle-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/smarfle-com/security/smarfle-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smarfle-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.smarfle.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.smarfle.com/docs/api
created: '2026-11-26'
description: Smarfle provides a cloud‑based CRM platform tailored for field service businesses, contractors, and home‑service providers. It combines job scheduling, invoicing, customer communication, and payment processing into a single web and mobile application. Users can manage crews, track jobs, send quotes, collect payments via Stripe links, and automate reminders. The service emphasizes offline access, GPS dispatch, and integration with email, SMS, and voice channels, aiming to streamline operations for trades such as plumbing, HVAC, landscaping, and more.
json_schemas:
- name: CustomerCreate
  property_count: 12
  slug: smarfle-com-customer-create
- name: Customer
  property_count: 13
  slug: smarfle-com-customer
- name: CustomerUpdate
  property_count: 12
  slug: smarfle-com-customer-update
- name: Invoice
  property_count: 21
  slug: smarfle-com-invoice
- name: JobRequest
  property_count: 12
  slug: smarfle-com-job-request
- name: Job
  property_count: 20
  slug: smarfle-com-job
jsonld:
- class_count: 11
  name: Smarfle Com Context
  property_count: 60
  slug: smarfle-com-context
layout: provider
modified: '2026-11-26'
name: Smarfle
nav: Providers
network: true
overview: 'Smarfle publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Customers API, Invoices API, and 3 more. Tagged areas include Company, CRM, Field Service Management, Invoicing, and Scheduling.


  The Smarfle catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Smarfle''s developer surface includes support, pricing, getting-started guide, authentication, documentation, and 22 more developer resources.'
plans:
- name: Smarfle Plans Pricing
  plan_count: 4
  slug: smarfle-com-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Smarfle API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: smarfle-com-rules
score:
  band: developing
  composite: 50.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.8
  coverage:
    artifact_dirs: 22
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 70.6
    developer_ergonomics: 39.9
    discoverability: 69.6
    operational_transparency: 26.2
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
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Smarfle Authentication
  slug: smarfle-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Smarfle Domain Security
  slug: smarfle-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: smarfle-com-create-and-get-customer
  slug: smarfle-com-create-and-get-customer
- name: smarfle-com-job-workflow
  slug: smarfle-com-job-workflow
- name: smarfle-com-manage-webhooks
  slug: smarfle-com-manage-webhooks
slug: smarfle-com
tags:
- Company
- CRM
- Field Service Management
- Invoicing
- Scheduling
website: https://www.smarfle.com
---
