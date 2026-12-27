---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Simpro Agentic Access
  operation_count: 52
  slug: simpro-agentic-access
  summary_line: 52 operations · 27 acting
api_count: 1
apis:
- baseURL: https://{build}.simprosuite.com/api/v1.0
  baseurl_source: declared
  description: Company information on the build (multi-company aware).
  name: Simpro Companies API
  slug: simpro-companies-api
- baseURL: https://{build}.simprosuite.com/api/v1.0
  baseurl_source: declared
  description: Accounting cost center setup.
  name: Simpro Cost Centers API
  slug: simpro-cost-centers-api
- baseURL: https://{build}.simprosuite.com/api/v1.0
  baseurl_source: declared
  description: Company and individual customers that receive invoices.
  name: Simpro Customers API
  slug: simpro-customers-api
- baseURL: https://{build}.simprosuite.com/api/v1.0
  baseurl_source: declared
  description: Customer invoicing.
  name: Simpro Invoices API
  slug: simpro-invoices-api
- baseURL: https://{build}.simprosuite.com/api/v1.0
  baseurl_source: declared
  description: Job lifecycle - scheduling, stock, assets, forms, and billing.
  name: Simpro Jobs API
  slug: simpro-jobs-api
- baseURL: https://{build}.simprosuite.com/api/v1.0
  baseurl_source: declared
  description: Quote creation and management.
  name: Simpro Quotes API
  slug: simpro-quotes-api
- baseURL: https://{build}.simprosuite.com/api/v1.0
  baseurl_source: declared
  description: Resource and staff scheduling records.
  name: Simpro Schedules API
  slug: simpro-schedules-api
- baseURL: https://{build}.simprosuite.com/api/v1.0
  baseurl_source: declared
  description: Customer sites and service locations.
  name: Simpro Sites API
  slug: simpro-sites-api
- baseURL: https://{build}.simprosuite.com/api/v1.0
  baseurl_source: declared
  description: Inventory held on storage devices.
  name: Simpro Stock API
  slug: simpro-stock-api
- baseURL: https://{build}.simprosuite.com/api/v1.0
  baseurl_source: declared
  description: Purchase orders raised to vendors/suppliers.
  name: Simpro Vendor Orders API
  slug: simpro-vendor-orders-api
- baseURL: https://{build}.simprosuite.com/api/v1.0
  baseurl_source: declared
  description: Webhook subscriptions for build event notifications.
  name: Simpro Webhooks API
  slug: simpro-webhooks-api
artifact_total: 56
asyncapis:
- description: ''
  name: Simpro Webhooks
  slug: simpro-webhooks
collections:
- collection_type: open
  name: Simpro REST Companies API
  slug: open-simpro-companies-api
- collection_type: open
  name: Simpro REST Companies Cost Centers API
  slug: open-simpro-cost-centers-api
- collection_type: open
  name: Simpro REST Companies Customers API
  slug: open-simpro-customers-api
- collection_type: open
  name: Simpro REST Companies Invoices API
  slug: open-simpro-invoices-api
- collection_type: open
  name: Simpro REST Companies Jobs API
  slug: open-simpro-jobs-api
- collection_type: open
  name: Simpro REST Companies Quotes API
  slug: open-simpro-quotes-api
- collection_type: open
  name: Simpro REST Companies Schedules API
  slug: open-simpro-schedules-api
- collection_type: open
  name: Simpro REST Companies Sites API
  slug: open-simpro-sites-api
- collection_type: open
  name: Simpro REST Companies Stock API
  slug: open-simpro-stock-api
- collection_type: open
  name: Simpro REST Companies Vendor Orders API
  slug: open-simpro-vendor-orders-api
- collection_type: open
  name: Simpro REST Companies Webhooks API
  slug: open-simpro-webhooks-api
- collection_type: open
  name: Simpro REST API
  slug: open-simpro
common:
- group: agent
  href: https://artifacts.apis.io/simpro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/simpro/asyncapi/simpro-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/simpro-webhooks.yml
- group: design
  href: https://artifacts.apis.io/simpro/rules/simpro-rules.yml
  title: ''
  type: Spectral
  url: rules/simpro-rules.yml
- group: design
  href: https://artifacts.apis.io/simpro/json-ld/simpro-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/simpro-context.jsonld
- group: design
  href: https://artifacts.apis.io/simpro/vocabulary/simpro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/simpro-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/simpro/data-model/simpro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/simpro-data-model.yml
- group: design
  href: https://artifacts.apis.io/simpro/errors/simpro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/simpro-problem-types.yml
- group: design
  href: https://artifacts.apis.io/simpro/conformance/simpro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simpro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/simpro/llms/simpro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simpro-llms.txt
- group: agent
  href: https://artifacts.apis.io/simpro/well-known/simpro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/simpro-well-known.yml
- group: other
  href: https://artifacts.apis.io/simpro/hosts/simpro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/simpro-hosts.yml
- group: build
  href: https://artifacts.apis.io/simpro/integrations/simpro-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/simpro-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/simpro/vendors/simpro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/simpro-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.simprogroup.com/legal/terms-and-conditions
- group: operate
  title: ''
  type: StatusPage
  url: https://status.simprogroup.com/
- group: auth
  title: ''
  type: Security
  url: https://www.simprogroup.com/industries/security
- group: commercial
  title: ''
  type: Pricing
  url: https://www.simprogroup.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.simprogroup.com/company/press
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.simprogroup.com/apidoc/?page=57be307ee1bd93b729fdc4c13f15e201
- group: company
  title: ''
  type: Blog
  url: https://www.simprogroup.com/blog
- group: other
  href: https://artifacts.apis.io/simpro/capabilities/simpro-capability-edges.yml
  title: Simpro Business Capability Map
  type: CapabilityMap
  url: capabilities/simpro-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/simpro/agentic-access/simpro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/simpro-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/simpro/security/simpro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simpro-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/simpro/authentication/simpro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simpro-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/simpro-software
- group: company
  title: ''
  type: Website
  url: https://www.simprogroup.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.simprogroup.com/
- group: commercial
  href: https://artifacts.apis.io/simpro/plans/simpro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/simpro-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/simpro/rate-limits/simpro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/simpro-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/simpro/finops/simpro-finops.yml
  title: ''
  type: FinOps
  url: finops/simpro-finops.yml
coverage:
  checked: '2026-12-11'
  detail: Simpro API requires OAuth2 tokens issued per‑customer build subdomain, no public spec is available.
  evidence:
  - status: 200
    url: https://developer.simprogroup.com/
  reason: auth-required
  state: gated
created: '2026-07-12'
description: Simpro (simPRO) is field service management and project/business management software for the trades - electrical, plumbing, HVAC, security, fire, and other contractors. It covers the full workflow of estimating, quoting, job management, scheduling and dispatch, asset maintenance, inventory and catalog, purchasing, timesheets, and invoicing. The Simpro REST API v1.0 exposes these resources over HTTPS, but it is not a shared public API - each API runs on the customer's own Simpro Premium build (host https://your-build.simprosuite.com) and is authenticated with OAuth2 credentials provisioned by that build's administrator. Resources are nested under a company at /api/v1.0/companies/{companyID}/... where companyID is 0 on single-company builds.
finops:
- has_sources: true
  method: generated
  name: Simpro Finops
  primary_unit: ''
  service_category: Field Service Management Software
  slug: simpro-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/simpro.png
json_schemas:
- name: CompanyListItem
  property_count: 2
  slug: simpro-company-list-item
- name: CostCenterInput
  property_count: 1
  slug: simpro-cost-center-input
- name: CostCenterListItem
  property_count: 2
  slug: simpro-cost-center-list-item
- name: CustomerInput
  property_count: 3
  slug: simpro-customer-input
- name: CustomerListItem
  property_count: 5
  slug: simpro-customer-list-item
- name: InvoiceInput
  property_count: 2
  slug: simpro-invoice-input
- name: InvoiceListItem
  property_count: 2
  slug: simpro-invoice-list-item
- name: JobInput
  property_count: 3
  slug: simpro-job-input
- name: JobListItem
  property_count: 3
  slug: simpro-job-list-item
- name: QuoteInput
  property_count: 3
  slug: simpro-quote-input
- name: QuoteListItem
  property_count: 3
  slug: simpro-quote-list-item
- name: ScheduleListItem
  property_count: 3
  slug: simpro-schedule-list-item
- name: SiteInput
  property_count: 1
  slug: simpro-site-input
- name: SiteListItem
  property_count: 2
  slug: simpro-site-list-item
- name: StockListItem
  property_count: 2
  slug: simpro-stock-list-item
- name: VendorOrderInput
  property_count: 1
  slug: simpro-vendor-order-input
- name: VendorOrderListItem
  property_count: 2
  slug: simpro-vendor-order-list-item
- name: WebhookInput
  property_count: 3
  slug: simpro-webhook-input
- name: WebhookListItem
  property_count: 3
  slug: simpro-webhook-list-item
jsonld:
- class_count: 20
  name: Simpro Context
  property_count: 20
  slug: simpro-context
layout: provider
modified: '2026-10-06'
name: Simpro
nav: Providers
network: true
overview: 'Simpro publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Companies API, Cost Centers API, Customers API, and 8 more. Tagged areas include Field Service Management, Trade, Job Management, Project Management, and Scheduling.


  The Simpro catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Simpro''s developer surface includes pricing, getting-started guide, engineering blog, authentication, documentation, and 25 more developer resources.'
plans:
- name: Simpro Plans Pricing
  plan_count: 3
  slug: simpro-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 2
  name: Simpro Rate Limits
  slug: simpro-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Simpro API Rules
  rule_count: 61
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 3
  slug: simpro-rules
scopes:
- name: Simpro Scopes
  scope_count: 0
  slug: simpro-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.67
      facet: regulatory
      mean: 15.1
      score: 32.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.71
  coverage:
    artifact_dirs: 32
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 33.4
    developer_ergonomics: 34.3
    discoverability: 85.7
    operational_transparency: 35.7
  previous_composite: 37.6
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/simpro/simpro-2026-09-02T155602.png
security:
- kind: authentication
  name: Simpro Authentication
  slug: simpro-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Simpro Domain Security
  slug: simpro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: simpro-create-and-retrieve-invoice
  slug: simpro-create-and-retrieve-invoice
  url: https://artifacts.apis.io/simpro/skills/simpro-create-and-retrieve-invoice.md
- name: simpro-create-individual-customer
  slug: simpro-create-individual-customer
  url: https://artifacts.apis.io/simpro/skills/simpro-create-individual-customer.md
- name: simpro-manage-webhooks
  slug: simpro-manage-webhooks
  url: https://artifacts.apis.io/simpro/skills/simpro-manage-webhooks.md
- name: simpro-vendor-order-create-and-retrieve
  slug: simpro-vendor-order-create-and-retrieve
  url: https://artifacts.apis.io/simpro/skills/simpro-vendor-order-create-and-retrieve.md
slug: simpro
tags:
- Field Service Management
- Trade
- Job Management
- Project Management
- Scheduling
- Inventory
- Estimating
- Workforce
- Software-as-a-Service
- Contractors
website: https://www.simprogroup.com/
---
