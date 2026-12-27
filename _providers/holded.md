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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Holded Agentic Access
  operation_count: 42
  slug: holded-agentic-access
  summary_line: 42 operations · 20 acting
api_count: 2
apis:
- description: REST API for managing invoicing, contacts, products, accounting, projects, employees, and CRM records inside the Holded business management platform. Authentication uses an API key passed via the `key
  name: Holded REST API
  slug: rest-api
- baseURL: https://api.holded.com/api
  baseurl_source: declared
  description: The Accounting API from Holded — 1 operation(s) for accounting.
  name: Holded Accounting API
  slug: holded-accounting-api
- baseURL: https://api.holded.com/api
  baseurl_source: declared
  description: The Crm API from Holded — 2 operation(s) for crm.
  name: Holded Crm API
  slug: holded-crm-api
- baseURL: https://api.holded.com/api
  baseurl_source: declared
  description: The Invoicing API from Holded — 15 operation(s) for invoicing.
  name: Holded Invoicing API
  slug: holded-invoicing-api
- baseURL: https://api.holded.com/api
  baseurl_source: declared
  description: The Projects API from Holded — 2 operation(s) for projects.
  name: Holded Projects API
  slug: holded-projects-api
- baseURL: https://api.holded.com/api
  baseurl_source: declared
  description: The Team API from Holded — 2 operation(s) for team.
  name: Holded Team API
  slug: holded-team-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Account information associated with the API token, and account user management — invite and list team members
  name: Holded Account API
  slug: holded-account-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Banking account management within the Treasury product
  name: Holded Banking accounts API
  slug: holded-banking-accounts-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Booking and reservation management
  name: Holded Bookings API
  slug: holded-bookings-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Business Plan goals — targets vs. actuals by accounting account and month
  name: Holded Business Plan API
  slug: holded-business-plan-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Contact management (clients, suppliers, leads)
  name: Holded Contact API
  slug: holded-contact-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Contact group management
  name: Holded Contact Group API
  slug: holded-contact-group-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Credit note management
  name: Holded Credit Notes API
  slug: holded-credit-notes-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Deals of the CRM, their stage and their status
  name: Holded Deals v2 API
  slug: holded-deals-v2-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Developer tools — API usage monitoring and token management
  name: Holded Developers API
  slug: holded-developers-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Cross-document operations (e.g. convert between document types)
  name: Holded Documents API
  slug: holded-documents-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Published shift assignments for a single employee, exposed to third-party integrations
  name: Holded Employee shifts API
  slug: holded-employee-shifts-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Employee time tracking, clock-in/out and pause management
  name: Holded Employee Time Tracking API
  slug: holded-employee-time-tracking-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Employee CRUD management
  name: Holded Employees API
  slug: holded-employees-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Estimate management
  name: Holded Estimates API
  slug: holded-estimates-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Calendar events management
  name: Holded Events API
  slug: holded-events-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Expense account management
  name: Holded Expenses Accounts API
  slug: holded-expenses-accounts-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: CRM funnel and pipeline stage management
  name: Holded Funnels API
  slug: holded-funnels-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Funnels and stages of the CRM
  name: Holded Funnels v2 API
  slug: holded-funnels-v2-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Incoming document management (OCR, scan and verify)
  name: Holded Inbox API
  slug: holded-inbox-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Sales invoice management
  name: Holded Invoices API
  slug: holded-invoices-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Invoicing forecast management for cashflow planning linked to estimates and purchase orders
  name: Holded Invoicing Forecast API
  slug: holded-invoicing-forecast-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: CRM lead tracking and lifecycle management
  name: Holded Leads API
  slug: holded-leads-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Document numbering series configuration
  name: Holded Numbering Series API
  slug: holded-numbering-series-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Partner actions and management
  name: Holded Partners API
  slug: holded-partners-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Payment management (create, update, delete, list)
  name: Holded Payment API
  slug: holded-payment-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Payment method configuration and management
  name: Holded Payment Methods API
  slug: holded-payment-methods-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Payslip (nómina) management — calculated payroll documents, not salary records
  name: Holded Payslips API
  slug: holded-payslips-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Product price list management
  name: Holded Price Lists API
  slug: holded-price-lists-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Production order and manufacturing pipeline management
  name: Holded Production Orders API
  slug: holded-production-orders-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Product management
  name: Holded Products API
  slug: holded-products-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Proforma invoice management
  name: Holded Proformas API
  slug: holded-proformas-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Time tracking entries for projects
  name: Holded Project Time Tracking API
  slug: holded-project-time-tracking-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Purchase order management
  name: Holded Purchase Orders API
  slug: holded-purchase-orders-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Purchase receipt management
  name: Holded Purchase Receipts API
  slug: holded-purchase-receipts-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Purchase shipment and receiving management
  name: Holded Purchase Shipments API
  slug: holded-purchase-shipments-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Purchase invoice management
  name: Holded Purchases API
  slug: holded-purchases-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Receipt note management
  name: Holded Receipt Notes API
  slug: holded-receipt-notes-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Recurring invoice management
  name: Holded Recurring Invoices API
  slug: holded-recurring-invoices-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Remittance management within the Treasury product
  name: Holded Remittances API
  slug: holded-remittances-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Salary record management (non-payslip payroll documents)
  name: Holded Salary records API
  slug: holded-salary-records-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Sales channel management
  name: Holded Sales Channels API
  slug: holded-sales-channels-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Sales order management
  name: Holded Sales Orders API
  slug: holded-sales-orders-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Sales receipt management
  name: Holded Sales Receipts API
  slug: holded-sales-receipts-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Service catalog management
  name: Holded Services API
  slug: holded-services-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Shift assignment management — assigning employees to shifts on specific dates and listing existing assignments
  name: Holded Shift assignments API
  slug: holded-shift-assignments-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Shift calendar management — grouping of shifts and employees per workplace
  name: Holded Shift calendars API
  slug: holded-shift-calendars-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Shift recurrency management — the repeating pattern (work days, frequency, date range) behind a series of shift assignments
  name: Holded Shift recurrencies API
  slug: holded-shift-recurrencies-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Shift (work schedule template) management
  name: Holded Shifts API
  slug: holded-shifts-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Tag management
  name: Holded Tags API
  slug: holded-tags-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Task management within projects
  name: Holded Tasks API
  slug: holded-tasks-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Tax configuration and compliance management
  name: Holded Tax API
  slug: holded-tax-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Employee time off, absence, holiday, vacation and leave request management
  name: Holded Time off API
  slug: holded-time-off-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Warehouse and stock management
  name: Holded Warehouses API
  slug: holded-warehouses-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Waybill and shipment management
  name: Holded Waybills API
  slug: holded-waybills-api
- baseURL: https://api.holded.com
  baseurl_source: declared
  description: Webhook subscription management
  name: Holded Webhooks API
  slug: holded-webhooks-api
artifact_total: 101
asyncapis:
- description: ''
  name: Holded Webhooks
  slug: holded-webhooks
collections:
- collection_type: open
  name: Holded REST Accounting API
  slug: open-holded-accounting-api
- collection_type: open
  name: Holded REST Accounting Crm API
  slug: open-holded-crm-api
- collection_type: open
  name: Holded REST Accounting Invoicing API
  slug: open-holded-invoicing-api
- collection_type: open
  name: Holded REST Accounting Projects API
  slug: open-holded-projects-api
- collection_type: open
  name: Holded REST Accounting Team API
  slug: open-holded-team-api
- collection_type: open
  name: Holded REST API
  slug: open-holded
common:
- group: agent
  href: https://artifacts.apis.io/holded/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/holded/asyncapi/holded-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/holded-webhooks.yml
- group: design
  href: https://artifacts.apis.io/holded/conventions/holded-conventions.yml
  title: ''
  type: Conventions
  url: conventions/holded-conventions.yml
- group: operate
  href: https://artifacts.apis.io/holded/rate-limits/holded-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/holded-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/holded/plans/holded-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/holded-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/holded/rules/holded-rules.yml
  title: ''
  type: Spectral
  url: rules/holded-rules.yml
- group: design
  href: https://artifacts.apis.io/holded/json-ld/holded-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/holded-context.jsonld
- group: design
  href: https://artifacts.apis.io/holded/vocabulary/holded-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/holded-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/holded/data-model/holded-data-model.yml
  title: ''
  type: DataModel
  url: data-model/holded-data-model.yml
- group: design
  href: https://artifacts.apis.io/holded/errors/holded-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/holded-problem-types.yml
- group: design
  href: https://artifacts.apis.io/holded/conformance/holded-conformance.yml
  title: ''
  type: Conformance
  url: conformance/holded-conformance.yml
- group: agent
  href: https://artifacts.apis.io/holded/llms/holded-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/holded-llms.txt
- group: agent
  href: https://artifacts.apis.io/holded/mcp/holded-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/holded-mcp.yml
- group: agent
  href: https://artifacts.apis.io/holded/well-known/holded-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/holded-well-known.yml
- group: other
  href: https://artifacts.apis.io/holded/hosts/holded-hosts.yml
  title: ''
  type: Hosts
  url: hosts/holded-hosts.yml
- group: build
  href: https://artifacts.apis.io/holded/integrations/holded-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/holded-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/holded/vendors/holded-vendors.yml
  title: ''
  type: Vendors
  url: vendors/holded-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.holded.com/es/desarrolladores/webhooks
- group: operate
  title: ''
  type: Support
  url: https://www.holded.com/support
- group: start
  title: ''
  type: SignUp
  url: https://app.holded.com/signup?lang=en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.holded.com/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.holded.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://www.holded.com/developers/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://www.holded.com/developers/api-reference
- group: other
  href: https://artifacts.apis.io/holded/capabilities/holded-capability-edges.yml
  title: Holded Business Capability Map
  type: CapabilityMap
  url: capabilities/holded-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/holded/agentic-access/holded-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/holded-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/holded/security/holded-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/holded-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/holded/authentication/holded-authentication.yml
  title: ''
  type: Authentication
  url: authentication/holded-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/holdedhub
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/holded
- group: company
  title: ''
  type: Website
  url: https://www.holded.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.holded.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.holded.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://app.holded.com/register
- group: agent
  title: ''
  type: LlmsText
  url: https://api.holded.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.holded.com/en/blog
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.holded.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://holded.com/.well-known/agent-skills/index.json
created: '2026-05-11'
description: Holded is a cloud-based all-in-one business management platform from Spain (now part of Visma) that combines ERP, CRM, accounting, invoicing, inventory, project management, HR, and team collaboration features for small and medium-sized businesses. The Holded REST API provides programmatic access to invoicing, contacts, products, accounting, projects, employees, and CRM data using a simple API key authentication scheme over JSON.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/holded.png
json_schemas:
- name: AccountApiDto
  property_count: 0
  slug: holded-account-api-dto
- name: BulkApproveInvoicesRequest
  property_count: 2
  slug: holded-bulk-approve-invoices-request
- name: BulkDeleteInvoicesRequest
  property_count: 1
  slug: holded-bulk-delete-invoices-request
- name: ContactGroupApiDto
  property_count: 4
  slug: holded-contact-group-api-dto
- name: CreateProductRequest
  property_count: 22
  slug: holded-create-product-request
- name: EmployeeApiDto
  property_count: 36
  slug: holded-employee-api-dto
- name: EmployeeShiftDayApiDto
  property_count: 4
  slug: holded-employee-shift-day-api-dto
- name: EmployeeTimeApiDto
  property_count: 11
  slug: holded-employee-time-api-dto
- name: EventApiDto
  property_count: 16
  slug: holded-event-api-dto
- name: FunnelApiDto
  property_count: 7
  slug: holded-funnel-api-dto
- name: LeadApiDto
  property_count: 22
  slug: holded-lead-api-dto
- name: NextEmployeeShiftApiDto
  property_count: 2
  slug: holded-next-employee-shift-api-dto
- name: PaymentMethodApiDto
  property_count: 8
  slug: holded-payment-method-api-dto
- name: ProjectApiDto
  property_count: 19
  slug: holded-project-api-dto
- name: ProjectTimeApiDto
  property_count: 13
  slug: holded-project-time-api-dto
- name: ReceivedItemApiDto
  property_count: 5
  slug: holded-received-item-api-dto
- name: RecurrencyDetailApiDto
  property_count: 17
  slug: holded-recurrency-detail-api-dto
- name: ShiftSummaryApiDto
  property_count: 7
  slug: holded-shift-summary-api-dto
- name: TaskApiDto
  property_count: 20
  slug: holded-task-api-dto
- name: UpdateInboxApiRequest
  property_count: 17
  slug: holded-update-inbox-api-request
- name: UpdateProductRequest
  property_count: 20
  slug: holded-update-product-request
- name: UsageApiDto
  property_count: 9
  slug: holded-usage-api-dto
jsonld:
- class_count: 27
  name: Holded Context
  property_count: 175
  slug: holded-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.holded.com over HTTP.
  name: Holded MCP Server
  slug: holded
modified: '2026-05-11'
name: Holded
nav: Providers
network: true
overview: 'Holded publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 61 APIs, including Accounting API, Crm API, Invoicing API, and 58 more. Tagged areas include ERP, CRM, Accounting, Invoicing, and Business Management.


  The Holded catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Holded''s developer surface includes support, signup flow, getting-started guide, API reference, authentication, documentation, pricing, and 31 more developer resources.'
plans:
- name: Holded Plans Pricing
  plan_count: 3
  slug: holded-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: Holded Rate Limits
  slug: holded-rate-limits
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Holded API Rules
  rule_count: 72
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 26
  slug: holded-rules
score:
  band: strong
  composite: 56.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 55.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.36
  coverage:
    artifact_dirs: 31
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 84.7
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 56.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 91.7
      total: 60
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/holded/holded-2026-06-20T182811.png
security:
- kind: authentication
  name: Holded Authentication
  slug: holded-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Holded Domain Security
  slug: holded-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: holded-accounting-record-journal-entry
  slug: holded-accounting-record-journal-entry
  url: https://artifacts.apis.io/holded/skills/holded-accounting-record-journal-entry.md
- name: holded-contact-create-and-attach
  slug: holded-contact-create-and-attach
  url: https://artifacts.apis.io/holded/skills/holded-contact-create-and-attach.md
- name: holded-create-invoice
  slug: holded-create-invoice
  url: https://artifacts.apis.io/holded/skills/holded-create-invoice.md
slug: holded
tags:
- ERP
- CRM
- Accounting
- Invoicing
- Business Management
- Small Business
- Spain
website: https://www.holded.com
---
