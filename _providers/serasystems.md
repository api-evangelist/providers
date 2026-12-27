---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 0
  name: Sera Systems Agentic Access
  operation_count: 76
  slug: serasystems-agentic-access
  summary_line: 76 operations · 29 acting
api_count: 1
apis:
- baseURL: https://api.sera.tech
  baseurl_source: declared
  description: Scheduled visits on a job.
  name: Sera Systems Appointments API
  slug: serasystems-appointments-api
- baseURL: https://api.sera.tech
  baseurl_source: declared
  description: Open dates and arrival windows to offer a customer, worked out from the schedule.
  name: Sera Systems Availability API
  slug: serasystems-availability-api
- baseURL: https://api.sera.tech
  baseurl_source: declared
  description: Phone calls.
  name: Sera Systems Calls API
  slug: serasystems-calls-api
- baseURL: https://api.sera.tech
  baseurl_source: declared
  description: Helpers on technicians' crews.
  name: Sera Systems Crew members API
  slug: serasystems-crew-members-api
- baseURL: https://api.sera.tech
  baseurl_source: declared
  description: Customers, their addresses and the tags your company puts on them.
  name: Sera Systems Customers API
  slug: serasystems-customers-api
- baseURL: https://api.sera.tech
  baseurl_source: declared
  description: Records of any type deleted, merged into another or restored in the last 90 days.
  name: Sera Systems Deletions API
  slug: serasystems-deletions-api
- baseURL: https://api.sera.tech
  baseurl_source: declared
  description: The lines of business service categories and crew members belong to.
  name: Sera Systems Departments API
  slug: serasystems-departments-api
- baseURL: https://api.sera.tech
  baseurl_source: declared
  description: Bills for jobs and memberships, with their line items and totals.
  name: Sera Systems Invoices API
  slug: serasystems-invoices-api
- baseURL: https://api.sera.tech
  baseurl_source: declared
  description: The work done for a customer, with its appointments and invoice.
  name: Sera Systems Jobs API
  slug: serasystems-jobs-api
- baseURL: https://api.sera.tech
  baseurl_source: declared
  description: 'Requests for work from people who may become customers: from Google Local Services Ads or entered by hand.'
  name: Sera Systems Leads API
  slug: serasystems-leads-api
- baseURL: https://api.sera.tech
  baseurl_source: declared
  description: The visits a membership includes, at each covered address and period, and the job and invoice line that used each.
  name: Sera Systems Membership benefits API
  slug: serasystems-membership-benefits-api
- baseURL: https://api.sera.tech
  baseurl_source: declared
  description: The membership plans your company sells, with their prices and terms.
  name: Sera Systems Membership plans API
  slug: serasystems-membership-plans-api
- baseURL: https://api.sera.tech
  baseurl_source: declared
  description: Customers' membership plans, with their dates and status.
  name: Sera Systems Memberships API
  slug: serasystems-memberships-api
- baseURL: https://api.sera.tech
  baseurl_source: declared
  description: 'Jobs seen as sales: lead source, owner and revenue.'
  name: Sera Systems Opportunities API
  slug: serasystems-opportunities-api
- baseURL: https://api.sera.tech
  baseurl_source: declared
  description: Payments and refunds.
  name: Sera Systems Payments API
  slug: serasystems-payments-api
- baseURL: https://api.sera.tech
  baseurl_source: declared
  description: Priced offers a customer can accept or decline.
  name: Sera Systems Quotes API
  slug: serasystems-quotes-api
- baseURL: https://api.sera.tech
  baseurl_source: declared
  description: The kinds of work appointments are booked for.
  name: Sera Systems Service categories API
  slug: serasystems-service-categories-api
- baseURL: https://api.sera.tech
  baseurl_source: declared
  description: The services in your pricebook, with their standard prices, and the categories they're grouped in.
  name: Sera Systems Tasks API
  slug: serasystems-tasks-api
- baseURL: https://api.sera.tech
  baseurl_source: declared
  description: The people who do the work, with their crews and service categories.
  name: Sera Systems Technicians API
  slug: serasystems-technicians-api
- baseURL: https://api.sera.tech
  baseurl_source: declared
  description: The warranties in your pricebook that quotes and invoices sell.
  name: Sera Systems Warranty plans API
  slug: serasystems-warranty-plans-api
artifact_total: 41
asyncapis:
- description: ''
  name: Serasystems Webhooks
  slug: serasystems-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/serasystems/agentic-access/serasystems-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/serasystems-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/serasystems/rate-limits/serasystems-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/serasystems-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/serasystems/plans/serasystems-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/serasystems-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/serasystems/rules/serasystems-rules.yml
  title: ''
  type: Spectral
  url: rules/serasystems-rules.yml
- group: design
  href: https://artifacts.apis.io/serasystems/json-ld/serasystems-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/serasystems-context.jsonld
- group: design
  href: https://artifacts.apis.io/serasystems/vocabulary/serasystems-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/serasystems-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/serasystems/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/serasystems/asyncapi/serasystems-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/serasystems-webhooks.yml
- group: design
  href: https://artifacts.apis.io/serasystems/data-model/serasystems-data-model.yml
  title: ''
  type: DataModel
  url: data-model/serasystems-data-model.yml
- group: design
  href: https://artifacts.apis.io/serasystems/conventions/serasystems-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/serasystems-conventions.yml
- group: design
  href: https://artifacts.apis.io/serasystems/conventions/serasystems-conventions.yml
  title: ''
  type: Conventions
  url: conventions/serasystems-conventions.yml
- group: auth
  href: https://artifacts.apis.io/serasystems/scopes/serasystems-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/serasystems-scopes.yml
- group: operate
  href: https://artifacts.apis.io/serasystems/lifecycle/serasystems-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/serasystems-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/serasystems/lifecycle/serasystems-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/serasystems-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/serasystems/errors/serasystems-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/serasystems-problem-types.yml
- group: design
  href: https://artifacts.apis.io/serasystems/conformance/serasystems-conformance.yml
  title: ''
  type: Conformance
  url: conformance/serasystems-conformance.yml
- group: other
  href: https://artifacts.apis.io/serasystems/overlays/serasystems-sera-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/serasystems-sera-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/serasystems/well-known/serasystems-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/serasystems-well-known.yml
- group: other
  href: https://artifacts.apis.io/serasystems/hosts/serasystems-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/serasystems-hosts.yml
- group: other
  href: https://artifacts.apis.io/serasystems/vendors/serasystems-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/serasystems-vendors.yml
- group: auth
  href: https://artifacts.apis.io/serasystems/authentication/serasystems-authentication.yml
  title: ''
  type: Authentication
  url: authentication/serasystems-authentication.yml
- group: auth
  href: https://artifacts.apis.io/serasystems/security/serasystems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/serasystems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sera.tech
- group: company
  title: ''
  type: Blog
  url: https://sera.tech/blog
- group: operate
  title: ''
  type: Support
  url: https://support.sera.tech/
- group: start
  title: ''
  type: Login
  url: https://app.sera.tech/admins/login
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sera.tech/
- group: learn
  title: ''
  type: Training
  url: https://academy.sera.tech/
- group: operate
  title: ''
  type: FAQ
  url: https://sera.tech/faqs
- group: build
  title: ''
  type: Integrations
  url: https://sera.tech/why-sera/integrations
- group: commercial
  title: ''
  type: Pricing
  url: https://sera.tech/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sera.tech/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sera.tech/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/serasystems/
created: '2026-12-21'
description: Sera Systems (Sera, sera.tech) is a Dallas, Texas based software company that makes field service management software for home service contractors such as HVAC, plumbing and electrical businesses. Its platform covers the work from first call to final invoice, including scheduling, dispatch, operations and payments (Sera Payments), with a web admin app, iOS and Android mobile apps, a help center, a training academy and integrations including a Zapier app.
image: https://sera.tech/hubfs/branding-2025/logo/Sera_white.svg
json_schemas:
- name: Appointment
  property_count: 19
  slug: serasystems-appointment
- name: Lead
  property_count: 20
  slug: serasystems-lead
- name: Opportunity
  property_count: 23
  slug: serasystems-opportunity
- name: Payment
  property_count: 17
  slug: serasystems-payment
- name: Quote
  property_count: 22
  slug: serasystems-quote
- name: Task
  property_count: 15
  slug: serasystems-task
jsonld:
- class_count: 105
  name: Serasystems Context
  property_count: 228
  slug: serasystems-context
layout: provider
modified: '2026-12-24'
name: Sera Systems
nav: Providers
network: true
overview: 'Sera Systems publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Appointments API, Availability API, Calls API, and 17 more. Tagged areas include Company, Field Service Management, Contractors, HVAC, and Plumbing.


  The Sera Systems catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Sera Systems'' developer surface includes authentication, engineering blog, support, training material, FAQ, pricing, and 28 more developer resources.'
plans:
- name: Sera Systems Plans Pricing
  plan_count: 1
  slug: serasystems-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 3
  name: Sera Systems Rate Limits
  slug: serasystems-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Sera Systems API Rules
  rule_count: 63
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 8
  slug: serasystems-rules
scopes:
- name: Sera Systems Scopes
  scope_count: 10
  slug: serasystems-scopes
  summary_line: 10 scopes
score:
  band: strong
  composite: 54.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.65
  coverage:
    artifact_dirs: 27
    catalog_earned: 79.2
    catalog_earned_first_party: 20.0
    catalog_gap: 35.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 73.5
    developer_ergonomics: 29.7
    discoverability: 66.1
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Sera Systems Authentication
  slug: serasystems-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sera Systems Domain Security
  slug: serasystems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: book-appointment
  slug: serasystems-book-appointment
  url: https://artifacts.apis.io/serasystems/skills/serasystems-book-appointment.md
- name: capture-lead
  slug: serasystems-capture-lead
  url: https://artifacts.apis.io/serasystems/skills/serasystems-capture-lead.md
- name: serasystems-close-job
  slug: serasystems-close-job
  url: https://artifacts.apis.io/serasystems/skills/serasystems-close-job.md
- name: quote-lifecycle
  slug: serasystems-quote-lifecycle
  url: https://artifacts.apis.io/serasystems/skills/serasystems-quote-lifecycle.md
- name: record-external-payment
  slug: serasystems-record-external-payment
  url: https://artifacts.apis.io/serasystems/skills/serasystems-record-external-payment.md
- name: sync-records
  slug: serasystems-sync-records
  url: https://artifacts.apis.io/serasystems/skills/serasystems-sync-records.md
slug: serasystems
tags:
- Company
- Field Service Management
- Contractors
- HVAC
- Plumbing
- Electrical
- Scheduling
- Home Services
- Software-as-a-Service
website: https://sera.tech
---
