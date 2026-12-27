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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Tradify Agentic Access
  operation_count: 9
  slug: tradify-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- description: (Modeled) Customers / contacts and their job sites.
  name: Tradify Customers API
  slug: tradify-customers-api
- description: (Modeled) Invoices generated from jobs, quotes, or templates.
  name: Tradify Invoices API
  slug: tradify-invoices-api
- description: (Modeled) Job records with linked customers, sites, and notes.
  name: Tradify Jobs API
  slug: tradify-jobs-api
- description: (Modeled) Quotes / estimates built from templates and pricelists.
  name: Tradify Quotes API
  slug: tradify-quotes-api
- description: (Modeled) Time entries captured against jobs.
  name: Tradify Timesheets API
  slug: tradify-timesheets-api
artifact_total: 28
collections:
- collection_type: open
  name: Tradify API (Modeled - Not an Official Public API) Customers API
  slug: open-tradify-customers-api
- collection_type: open
  name: Tradify API (Modeled - Not an Official Public API) Customers Invoices API
  slug: open-tradify-invoices-api
- collection_type: open
  name: Tradify API (Modeled - Not an Official Public API) Customers Jobs API
  slug: open-tradify-jobs-api
- collection_type: open
  name: Tradify API (Modeled - Not an Official Public API) Customers Quotes API
  slug: open-tradify-quotes-api
- collection_type: open
  name: Tradify API (Modeled - Not an Official Public API) Customers Timesheets API
  slug: open-tradify-timesheets-api
- collection_type: open
  name: Tradify API (Modeled - Not an Official Public API)
  slug: open-tradify
common:
- group: design
  href: https://artifacts.apis.io/tradify/rules/tradify-rules.yml
  title: ''
  type: Spectral
  url: rules/tradify-rules.yml
- group: design
  href: https://artifacts.apis.io/tradify/json-ld/tradify-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tradify-context.jsonld
- group: design
  href: https://artifacts.apis.io/tradify/vocabulary/tradify-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tradify-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tradify/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tradify/data-model/tradify-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tradify-data-model.yml
- group: design
  href: https://artifacts.apis.io/tradify/errors/tradify-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tradify-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tradify/conformance/tradify-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tradify-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tradify/llms/tradify-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tradify-llms.txt
- group: agent
  href: https://artifacts.apis.io/tradify/well-known/tradify-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tradify-well-known.yml
- group: other
  href: https://artifacts.apis.io/tradify/hosts/tradify-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tradify-hosts.yml
- group: build
  href: https://artifacts.apis.io/tradify/integrations/tradify-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/tradify-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tradify/vendors/tradify-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tradify-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.tradifyhq.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tradifyhq.com/
- group: start
  title: ''
  type: SignUp
  url: https://go.tradifyhq.com/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tradifyhq.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.tradifyhq.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.tradifyhq.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/tradify/capabilities/tradify-capability-edges.yml
  title: Tradify Business Capability Map
  type: CapabilityMap
  url: capabilities/tradify-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tradify/agentic-access/tradify-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tradify-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tradify/security/tradify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tradify-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tradify/authentication/tradify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tradify-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tradify
- group: company
  title: ''
  type: Website
  url: https://www.tradifyhq.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tradifyhq.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tradifyhq.com/terms
- group: docs
  title: ''
  type: Documentation
  url: https://help.tradifyhq.com/hc/en-us
- group: commercial
  href: https://artifacts.apis.io/tradify/plans/tradify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tradify-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tradify/rate-limits/tradify-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tradify-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tradify/finops/tradify-finops.yml
  title: ''
  type: FinOps
  url: finops/tradify-finops.yml
created: '2026-07-12'
description: Tradify is all-in-one job management software for trade and service businesses (electricians, plumbers, HVAC, builders and other contractors), covering enquiries, quotes, jobs, scheduling and dispatch, timesheets, purchase orders, and invoicing from web and mobile apps. Tradify is an Access company. IMPORTANT ACCESS NOTE - as of this review Tradify does NOT publish an open, self-serve, documented public developer API, developer portal, API keys, or webhooks. Its supported programmatic surface is limited to pre-built accounting and payment partner integrations (Xero, MYOB Business, QuickBooks Online, Sage, and Stripe). A live application backend host (api.tradifyhq.com) exists but is undocumented, session-authenticated, and reserved for Tradify's own web and mobile clients; third parties reach Tradify data only through those partner integrations or through unofficial proxies that automate the authenticated session. The API entries below are MODELED from Tradify's product capabilities
  and are not confirmed against official public API documentation.
finops:
- has_sources: true
  method: generated
  name: Tradify Finops
  primary_unit: ''
  service_category: Business Application Software
  slug: tradify-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tradify.png
json_schemas:
- name: CustomerInput
  property_count: 3
  slug: tradify-customer-input
- name: Customer
  property_count: 4
  slug: tradify-customer
- name: InvoiceInput
  property_count: 2
  slug: tradify-invoice-input
- name: Invoice
  property_count: 5
  slug: tradify-invoice
- name: JobInput
  property_count: 3
  slug: tradify-job-input
- name: Job
  property_count: 7
  slug: tradify-job
- name: Quote
  property_count: 5
  slug: tradify-quote
- name: TimeEntry
  property_count: 5
  slug: tradify-time-entry
jsonld:
- class_count: 9
  name: Tradify Context
  property_count: 17
  slug: tradify-context
layout: provider
modified: '2026-10-06'
name: Tradify
nav: Providers
network: true
overview: 'Tradify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Customers API, Invoices API, Jobs API, and 2 more. Tagged areas include Job Management, Trade, Field Service Management, Scheduling, and Quoting.


  The Tradify catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tradify''s developer surface includes support, signup flow, pricing, engineering blog, authentication, documentation, and 24 more developer resources.'
plans:
- name: Tradify Plans Pricing
  plan_count: 5
  slug: tradify-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 3
  name: Tradify Rate Limits
  slug: tradify-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Tradify API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: tradify-rules
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.84
  coverage:
    artifact_dirs: 31
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 62.1
    developer_ergonomics: 29.7
    discoverability: 64.3
    operational_transparency: 21.4
  previous_composite: 41.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tradify/tradify-2026-09-02T164105.png
security:
- kind: authentication
  name: Tradify Authentication
  slug: tradify-authentication
  summary_line: session · 2 schemes
- kind: domain-security
  name: Tradify Domain Security
  slug: tradify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: tradify-create-retrieve-list-jobs
  slug: tradify-create-retrieve-list-jobs
  url: https://artifacts.apis.io/tradify/skills/tradify-create-retrieve-list-jobs.md
slug: tradify
tags:
- Job Management
- Trade
- Field Service Management
- Scheduling
- Quoting
- Invoicing
- Timesheets
- Contractors
- Software-as-a-Service
website: https://www.tradifyhq.com
---
