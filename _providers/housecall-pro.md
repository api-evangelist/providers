---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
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
    dynamic_client_registration: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Housecall Pro Agentic Access
  operation_count: 28
  slug: housecall-pro-agentic-access
  summary_line: 28 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.housecallpro.com
  baseurl_source: declared
  description: The Companies API from Housecall Pro — 1 operation(s) for companies.
  name: Housecall Pro Companies API
  phrasing_intents:
  - id: listCompanies
    intent: List companies in the Housecall Pro platform
    question: Which companies are in the Housecall Pro platform?
  phrasing_ops: 1
  slug: housecall-pro-companies-api
- baseURL: https://api.housecallpro.com
  baseurl_source: declared
  description: The Customers API from Housecall Pro — 2 operation(s) for customers.
  name: Housecall Pro Customers API
  phrasing_intents:
  - id: listCustomers
    intent: List customers
    question: How do I find customers in Housecall Pro?
  - id: createCustomer
    intent: Create a customer
    question: How do I add a new customer?
  - id: getCustomer
    intent: Get a customer
    question: How do I look up one customer's details?
  - id: updateCustomer
    intent: Update a customer
    question: How do I change a customer's email or phone number?
  - id: deleteCustomer
    intent: Delete a customer
    question: How do I remove a customer?
  phrasing_ops: 5
  slug: housecall-pro-customers-api
- baseURL: https://api.housecallpro.com
  baseurl_source: declared
  description: The Employees API from Housecall Pro — 2 operation(s) for employees.
  name: Housecall Pro Employees API
  phrasing_intents:
  - id: listEmployees
    intent: List employees
    question: Who are the employees in my account?
  - id: getEmployee
    intent: Get an employee
    question: How do I look up one employee's details?
  phrasing_ops: 2
  slug: housecall-pro-employees-api
- baseURL: https://api.housecallpro.com
  baseurl_source: declared
  description: The Estimates API from Housecall Pro — 2 operation(s) for estimates.
  name: Housecall Pro Estimates API
  phrasing_intents:
  - id: listEstimates
    intent: List estimates
    question: What estimates have been sent to customers?
  - id: createEstimate
    intent: Create an estimate
    question: How do I send a quote to a customer?
  - id: getEstimate
    intent: Get an estimate
    question: How do I view one estimate?
  phrasing_ops: 3
  slug: housecall-pro-estimates-api
- baseURL: https://api.housecallpro.com
  baseurl_source: declared
  description: The Invoices API from Housecall Pro — 2 operation(s) for invoices.
  name: Housecall Pro Invoices API
  phrasing_intents:
  - id: listInvoices
    intent: List invoices
    question: Which invoices have I sent to customers?
  - id: createInvoice
    intent: Create an invoice
    question: How do I send an invoice to a customer?
  - id: getInvoice
    intent: Get an invoice
    question: What are the details of one invoice?
  phrasing_ops: 3
  slug: housecall-pro-invoices-api
- baseURL: https://api.housecallpro.com
  baseurl_source: declared
  description: The Jobs API from Housecall Pro — 2 operation(s) for jobs.
  name: Housecall Pro Jobs API
  phrasing_intents:
  - id: listJobs
    intent: List service jobs
    question: What jobs are scheduled for a given date range?
  - id: createJob
    intent: Create a service job
    question: How do I schedule a new job for a customer?
  - id: getJob
    intent: Get a job
    question: What are the details of a specific job?
  - id: updateJob
    intent: Update an existing job
    question: How do I change details on a Housecall job I already created?
  - id: deleteJob
    intent: Delete a job
    question: How do I cancel a job that was scheduled by mistake?
  phrasing_ops: 5
  slug: housecall-pro-jobs-api
- baseURL: https://api.housecallpro.com
  baseurl_source: declared
  description: The Leads API from Housecall Pro — 1 operation(s) for leads.
  name: Housecall Pro Leads API
  phrasing_intents:
  - id: listLeads
    intent: List leads
    question: What leads have come in through my public booking form?
  - id: createLead
    intent: Create a lead
    question: How do I add a lead from my website form?
  phrasing_ops: 2
  slug: housecall-pro-leads-api
- baseURL: https://api.housecallpro.com
  baseurl_source: declared
  description: The Line Items API from Housecall Pro — 1 operation(s) for line items.
  name: Housecall Pro Line Items API
  phrasing_intents:
  - id: listJobLineItems
    intent: List line items on a job
    question: What line items make up a job?
  - id: createJobLineItem
    intent: Add a line item to a job
    question: How do I add a line item to a job?
  phrasing_ops: 2
  slug: housecall-pro-line-items-api
- baseURL: https://api.housecallpro.com
  baseurl_source: declared
  description: The Payments API from Housecall Pro — 1 operation(s) for payments.
  name: Housecall Pro Payments API
  phrasing_intents:
  - id: listInvoicePayments
    intent: List payments on an invoice
    question: What payments have been made against an invoice?
  phrasing_ops: 1
  slug: housecall-pro-payments-api
- baseURL: https://api.housecallpro.com
  baseurl_source: declared
  description: The Schedule Items API from Housecall Pro — 1 operation(s) for schedule items.
  name: Housecall Pro Schedule Items API
  phrasing_intents:
  - id: listJobAppointments
    intent: List appointments on a job
    question: What appointments are scheduled on a job?
  phrasing_ops: 1
  slug: housecall-pro-schedule-items-api
- baseURL: https://api.housecallpro.com
  baseurl_source: declared
  description: The Webhooks API from Housecall Pro — 2 operation(s) for webhooks.
  name: Housecall Pro Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhook subscriptions
    question: Which webhooks are subscribed to my account?
  - id: createWebhook
    intent: Subscribe a webhook
    question: How do I get Housecall Pro to send a webhook when a job is created?
  - id: deleteWebhook
    intent: Delete a webhook subscription
    question: How do I stop a webhook from being sent?
  phrasing_ops: 3
  slug: housecall-pro-webhooks-api
artifact_total: 57
asyncapis:
- description: ''
  name: Housecall Pro Webhooks
  slug: housecall-pro-webhooks
collections:
- collection_type: open
  name: Housecall Pro Public Companies API
  slug: open-housecall-pro-companies-api
- collection_type: open
  name: Housecall Pro Public Customers API
  slug: open-housecall-pro-customers-api
- collection_type: open
  name: Housecall Pro Public Employees API
  slug: open-housecall-pro-employees-api
- collection_type: open
  name: Housecall Pro Public Estimates API
  slug: open-housecall-pro-estimates-api
- collection_type: open
  name: Housecall Pro Public Invoices API
  slug: open-housecall-pro-invoices-api
- collection_type: open
  name: Housecall Pro Public Jobs API
  slug: open-housecall-pro-jobs-api
- collection_type: open
  name: Housecall Pro Public Leads API
  slug: open-housecall-pro-leads-api
- collection_type: open
  name: Housecall Pro Public Line Items API
  slug: open-housecall-pro-line-items-api
- collection_type: open
  name: Housecall Pro Public Payments API
  slug: open-housecall-pro-payments-api
- collection_type: open
  name: Housecall Pro Public Schedule Items API
  slug: open-housecall-pro-schedule-items-api
- collection_type: open
  name: Housecall Pro Public Webhooks API
  slug: open-housecall-pro-webhooks-api
common:
- group: start
  title: ''
  type: SignUp
  url: https://pro.housecallpro.com/app/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.housecallpro.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.housecallpro.com/about/press/
- group: agent
  href: https://artifacts.apis.io/housecall-pro/agentic-access/housecall-pro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/housecall-pro-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/housecall-pro/rules/housecall-pro-rules.yml
  title: ''
  type: Spectral
  url: rules/housecall-pro-rules.yml
- group: design
  href: https://artifacts.apis.io/housecall-pro/rules/housecall-pro-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/housecall-pro-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/housecall-pro/vocabulary/housecall-pro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/housecall-pro-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/housecall-pro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/housecall-pro/asyncapi/housecall-pro-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/housecall-pro-webhooks.yml
- group: design
  href: https://artifacts.apis.io/housecall-pro/data-model/housecall-pro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/housecall-pro-data-model.yml
- group: operate
  href: https://artifacts.apis.io/housecall-pro/changelog/housecall-pro-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/housecall-pro-changelog.yml
- group: design
  href: https://artifacts.apis.io/housecall-pro/conformance/housecall-pro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/housecall-pro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/housecall-pro/llms/housecall-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/housecall-pro-llms.txt
- group: auth
  href: https://artifacts.apis.io/housecall-pro/well-known/housecall-pro-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/housecall-pro-help-security.txt
- group: agent
  href: https://artifacts.apis.io/housecall-pro/well-known/housecall-pro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/housecall-pro-well-known.yml
- group: other
  href: https://artifacts.apis.io/housecall-pro/hosts/housecall-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/housecall-pro-hosts.yml
- group: build
  href: https://artifacts.apis.io/housecall-pro/integrations/housecall-pro-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/housecall-pro-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/housecall-pro/vendors/housecall-pro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/housecall-pro-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.housecallpro.com/
- group: auth
  href: https://artifacts.apis.io/housecall-pro/authentication/housecall-pro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/housecall-pro-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.housecallpro.com/
- group: other
  href: https://artifacts.apis.io/housecall-pro/capabilities/housecall-pro-capability-edges.yml
  title: Housecall Pro Business Capability Map
  type: CapabilityMap
  url: capabilities/housecall-pro-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/housecall-pro/overview
- group: auth
  href: https://artifacts.apis.io/housecall-pro/security/housecall-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/housecall-pro-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.housecallpro.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.housecallpro.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.housecallpro.com/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.housecallpro.com/en/articles/8505035-api-overview
- group: auth
  title: ''
  type: Authentication
  url: https://docs.housecallpro.com/docs/housecall-public-api/ZG9jOjU4NjM4-authentication
- group: design
  title: ''
  type: Webhooks
  url: https://docs.housecallpro.com/docs/housecall-public-api/46e9e1be07621-webhooks
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.housecallpro.com/docs/housecall-public-api/06ba3d648e345-changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.housecallpro.com/pricing/
- group: start
  title: ''
  type: Signup
  url: https://www.housecallpro.com/free-trial/
- group: company
  title: ''
  type: Blog
  url: https://www.housecallpro.com/resources/
- group: company
  title: ''
  type: AboutUs
  url: https://www.housecallpro.com/about/
- group: other
  title: ''
  type: Leadership
  url: https://www.housecallpro.com/about/leadership/
- group: company
  title: ''
  type: Careers
  url: https://www.housecallpro.com/careers/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.housecallpro.com/terms-of-service/
- group: operate
  title: ''
  type: ContactUs
  url: https://www.housecallpro.com/contact-us/
- group: operate
  title: ''
  type: Support
  url: https://help.housecallpro.com/en/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/housecallpro/
- group: other
  title: ''
  type: XHandle
  url: https://twitter.com/housecallpro
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/housecallpro
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/housecallpro/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/HousecallPro
- group: operate
  title: ''
  type: Forums
  url: https://www.facebook.com/groups/superprocommunity/
- group: commercial
  href: https://artifacts.apis.io/housecall-pro/plans/housecall-pro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/housecall-pro-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/housecall-pro/rate-limits/housecall-pro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/housecall-pro-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/housecall-pro/finops/housecall-pro-finops.yml
  title: ''
  type: FinOps
  url: finops/housecall-pro-finops.yml
- group: commercial
  href: https://artifacts.apis.io/housecall-pro/terms/housecall-pro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/housecall-pro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/housecall-pro/eligibility/housecall-pro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/housecall-pro-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/housecall-pro/ai-preferences/housecall-pro-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/housecall-pro-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/housecall-pro/data-license/housecall-pro-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/housecall-pro-data-license.yml
created: '2026-05-25'
description: Housecall Pro is an all-in-one home services business management platform headquartered in Denver, Colorado (with offices in San Diego), founded in 2013 by Ian Heidt, Roland Ligtenberg, Reza Olfat, Adam Perry-Pelletier, and Chris Zwickilton under the parent entity Codefied Inc. The platform serves 200K+ residential and commercial service pros across 50+ trades — HVAC, plumbing, electrical, cleaning, landscaping, pest control, garage doors, locksmiths, appliance repair, and more — providing scheduling, dispatching, online booking, estimates, invoicing, payments, marketing, GPS fleet tracking, customer communications, recurring service plans, and an AI-powered call answering agent. Developer integrations are exposed via the Housecall Pro Public API, available on the MAX plan, with Stoplight-hosted documentation, bearer-token API keys, multi- location key scoping, and webhook subscriptions for customer, estimate, invoice, job, lead, and payment events.
features:
- Scheduling and dispatching for field service teams
- Online booking widget for the company website
- Estimates with multi-option (good/better/best) approval flow
- Invoicing with sent, paid, voided, and refunded statuses
- Integrated payment processing (cards, ACH, financing)
- Recurring service plans and maintenance agreements
- Employee GPS tracking and dispatch board
- QuickBooks Online integration
- HCP AI for call answering and job booking
- Postcard and email marketing
- Customer equipment tracking
- Premium review management
- Visual price book
- Sales proposal tool (add-on)
- Multi-location support with single-key API access
- Public REST API at api.housecallpro.com (MAX plan)
- Webhook subscriptions for customer, estimate, invoice, job, lead, and payment events
- Webhook payload signing secret for verification
- 14-day full-MAX free trial
finops:
- has_sources: true
  method: derived
  name: Housecall Pro Finops
  primary_unit: account (annual billing)
  service_category: ''
  slug: housecall-pro-finops
  template: false
image: https://static-assets.housecallpro.com/brand/logos/square-door-only.svg
json_schemas:
- name: Housecall Pro Customer
  property_count: 14
  slug: housecall-pro-customer
- name: Housecall Pro Invoice
  property_count: 9
  slug: housecall-pro-invoice
- name: Housecall Pro Job
  property_count: 14
  slug: housecall-pro-job
jsonld:
- class_count: 35
  name: Housecall Pro Context
  property_count: 0
  slug: housecall-pro-context
layout: provider
modified: '2026-05-25'
name: Housecall Pro
nav: Providers
network: true
overview: 'Housecall Pro publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Companies API, Customers API, Employees API, and 8 more. Tagged areas include Home Services, Field Service Management, Scheduling, Dispatching, and Invoicing.


  The Housecall Pro catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Housecall Pro''s developer surface includes signup flow, changelog, authentication, developer portal, documentation, getting-started guide, pricing, and 46 more developer resources.'
plans:
- name: Housecall Pro Plans Pricing
  plan_count: 4
  slug: housecall-pro-plans-pricing
- name: Housecall Pro Price Estimates
  plan_count: 0
  slug: housecall-pro-price-estimates
random_paper: 22
rate_limits:
- limit_count: 0
  name: Housecall Pro Rate Limits
  slug: housecall-pro-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Housecall Pro — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: housecall-pro-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Housecall Pro API Rules
  rule_count: 58
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 2
  slug: housecall-pro-rules
score:
  band: strong
  composite: 62.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.22
      facet: regulatory
      mean: 19.5
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.03
  coverage:
    artifact_dirs: 41
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 35.6
    contract_quality: 69.3
    developer_ergonomics: 56.3
    discoverability: 87.5
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 62.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/housecall-pro/housecall-pro-2026-06-20T182849.png
security:
- kind: authentication
  name: Housecall Pro Authentication
  slug: housecall-pro-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Housecall Pro Domain Security
  slug: housecall-pro-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: housecall-pro-estimates-create-and-retrieve
  slug: housecall-pro-estimates-create-and-retrieve
  url: https://artifacts.apis.io/housecall-pro/skills/housecall-pro-estimates-create-and-retrieve.md
- name: list-companies
  slug: housecall-pro-list-companies
  url: https://artifacts.apis.io/housecall-pro/skills/housecall-pro-list-companies.md
slug: housecall-pro
tags:
- Home Services
- Field Service Management
- Scheduling
- Dispatching
- Invoicing
- Payments
- HVAC
- Plumbing
- Electrical
- Cleaning
- Landscaping
- Pest Control
- Software-as-a-Service
website: https://www.housecallpro.com/
---
