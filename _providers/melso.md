---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  - sandbox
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 68.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 80
  human_in_the_loop: 1
  name: Melso Agentic Access
  operation_count: 146
  slug: melso-agentic-access
  summary_line: 146 operations · 80 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.melso.ai/v1
  baseurl_source: declared
  description: The journal, its manual entries and the annual statements.
  name: Melso Accounting API
  slug: melso-accounting-api
- baseURL: https://api.melso.ai/v1
  baseurl_source: declared
  description: Accounts, cards, transactions and statement imports.
  name: Melso Banking API
  slug: melso-banking-api
- baseURL: https://api.melso.ai/v1
  baseurl_source: declared
  description: The companies the key works in.
  name: Melso Companies API
  slug: melso-companies-api
- baseURL: https://api.melso.ai/v1
  baseurl_source: declared
  description: Contracts, extensions and conversions, and their communication to Contrat@.
  name: Melso Contracts API
  slug: melso-contracts-api
- baseURL: https://api.melso.ai/v1
  baseurl_source: declared
  description: The company's invoice customers.
  name: Melso Customers API
  slug: melso-customers-api
- baseURL: https://api.melso.ai/v1
  baseurl_source: declared
  description: The certificate Melso files with, which your system uploads or the owner uploads on a Melso page.
  name: Melso Digital certificate API
  slug: melso-digital-certificate-api
- baseURL: https://api.melso.ai/v1
  baseurl_source: declared
  description: Employees, their contract terms, modelo 145 and documents, and transfers between work centres and companies.
  name: Melso Employees API
  slug: melso-employees-api
- baseURL: https://api.melso.ai/v1
  baseurl_source: declared
  description: Everything that changed in your firm's companies in the last 30 days, to replay and reconcile.
  name: Melso Events API
  slug: melso-events-api
- baseURL: https://api.melso.ai/v1
  baseurl_source: declared
  description: Supplier invoices and receipts.
  name: Melso Expenses API
  slug: melso-expenses-api
- baseURL: https://api.melso.ai/v1
  baseurl_source: declared
  description: Annual US income statements and balance sheets calculated from the company's posted journal.
  name: Melso Financial reports API
  slug: melso-financial-reports-api
- baseURL: https://api.melso.ai/v1
  baseurl_source: declared
  description: What decides which returns a company files.
  name: Melso Fiscal profile API
  slug: melso-fiscal-profile-api
- baseURL: https://api.melso.ai/v1
  baseurl_source: declared
  description: Sales documented outside Melso.
  name: Melso Income API
  slug: melso-income-api
- baseURL: https://api.melso.ai/v1
  baseurl_source: declared
  description: Melso's team incorporates a new S.L. or registers a new self-employed person.
  name: Melso Incorporations API
  slug: melso-incorporations-api
- baseURL: https://api.melso.ai/v1
  baseurl_source: declared
  description: Drafts, issuing through VERI*FACTU, corrections, voiding, payment and the PDF.
  name: Melso Invoices API
  slug: melso-invoices-api
- baseURL: https://api.melso.ai/v1
  baseurl_source: declared
  description: Sick leaves from the INSS's FIE files, strikes, and the calls of a fijo discontinuo.
  name: Melso Leaves and strikes API
  slug: melso-leaves-and-strikes-api
- baseURL: https://api.melso.ai/v1
  baseurl_source: declared
  description: The employees and paid months of the payroll program a company used before Melso.
  name: Melso Payroll imports API
  slug: melso-payroll-imports-api
- baseURL: https://api.melso.ai/v1
  baseurl_source: declared
  description: Each month's payroll, from draft to approved and paid.
  name: Melso Payroll runs API
  slug: melso-payroll-runs-api
- baseURL: https://api.melso.ai/v1
  baseurl_source: declared
  description: The company's labour data, and payslip simulations.
  name: Melso Payroll settings API
  slug: melso-payroll-settings-api
- baseURL: https://api.melso.ai/v1
  baseurl_source: declared
  description: One employee's payslip in a month, its incidents and the official payroll files.
  name: Melso Payslips API
  slug: melso-payslips-api
- baseURL: https://api.melso.ai/v1
  baseurl_source: declared
  description: Liquidations with the TGSS, the SILTRA files, the TGSS's answers and the ITA.
  name: Melso Social Security API
  slug: melso-social-security-api
- baseURL: https://api.melso.ai/v1
  baseurl_source: declared
  description: The contacts that supply the company.
  name: Melso Suppliers API
  slug: melso-suppliers-api
- baseURL: https://api.melso.ai/v1
  baseurl_source: declared
  description: Contact Melso on behalf of a client company with a partner key.
  name: Melso Support API
  slug: melso-support-api
- baseURL: https://api.melso.ai/v1
  baseurl_source: declared
  description: The tax calendar, the returns Melso calculates, their approval and their receipts.
  name: Melso Tax returns API
  slug: melso-tax-returns-api
- baseURL: https://api.melso.ai/v1
  baseurl_source: declared
  description: Endpoints of yours that receive an event when something changes in a company of your firm.
  name: Melso Webhooks API
  slug: melso-webhooks-api
artifact_total: 53
asyncapis:
- description: ''
  name: Melso Webhooks
  slug: melso-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/melso/agentic-access/melso-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/melso-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/melso/rate-limits/melso-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/melso-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/melso/rate-limits/melso-mcp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/melso-mcp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/melso/plans/melso-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/melso-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/melso/rules/melso-rules.yml
  title: ''
  type: Spectral
  url: rules/melso-rules.yml
- group: design
  href: https://artifacts.apis.io/melso/json-ld/melso-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/melso-context.jsonld
- group: design
  href: https://artifacts.apis.io/melso/vocabulary/melso-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/melso-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/melso/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/melso/asyncapi/melso-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/melso-webhooks.yml
- group: design
  href: https://artifacts.apis.io/melso/data-model/melso-data-model.yml
  title: ''
  type: DataModel
  url: data-model/melso-data-model.yml
- group: design
  href: https://artifacts.apis.io/melso/conventions/melso-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/melso-conventions.yml
- group: design
  href: https://artifacts.apis.io/melso/conventions/melso-conventions.yml
  title: ''
  type: Conventions
  url: conventions/melso-conventions.yml
- group: start
  href: https://artifacts.apis.io/melso/sandbox/melso-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/melso-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/melso/authentication/melso-authentication.yml
  title: ''
  type: Authentication
  url: authentication/melso-authentication.yml
- group: auth
  href: https://artifacts.apis.io/melso/scopes/melso-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/melso-scopes.yml
- group: operate
  href: https://artifacts.apis.io/melso/lifecycle/melso-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/melso-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/melso/lifecycle/melso-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/melso-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/melso/errors/melso-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/melso-problem-types.yml
- group: design
  href: https://artifacts.apis.io/melso/conformance/melso-conformance.yml
  title: ''
  type: Conformance
  url: conformance/melso-conformance.yml
- group: agent
  href: https://artifacts.apis.io/melso/llms/melso-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/melso-llms.txt
- group: other
  href: https://artifacts.apis.io/melso/a2a/melso-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/melso-a2a.yml
- group: build
  href: https://artifacts.apis.io/melso/mcp/melso-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/melso-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/melso/mcp/melso-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/melso-mcp.yml
- group: agent
  href: https://artifacts.apis.io/melso/well-known/melso-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/melso-well-known.yml
- group: other
  href: https://artifacts.apis.io/melso/hosts/melso-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/melso-hosts.yml
- group: build
  href: https://artifacts.apis.io/melso/integrations/melso-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/melso-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/melso/vendors/melso-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/melso-vendors.yml
- group: build
  href: https://artifacts.apis.io/melso/packages/melso-packages.yml
  title: ''
  type: SDKs
  url: packages/melso-packages.yml
- group: build
  href: https://artifacts.apis.io/melso/packages/melso-packages.yml
  title: ''
  type: Packages
  url: packages/melso-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.melso.ai\
- group: auth
  href: https://artifacts.apis.io/melso/security/melso-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/melso-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://melso.ai
- group: company
  title: ''
  type: Blog
  url: https://melso.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.melso.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.melso.ai/api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.melso.ai/essentials/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/melso-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://melso.ai/us/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://melso.ai/en/privacy
- group: start
  title: ''
  type: SignUp
  url: https://melso.ai/signup/us
- group: start
  title: ''
  type: Login
  url: https://melso.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://melso.ai/en/terms
created: '2026-12-21'
description: Melso is an AI accountant and bookkeeping service for early-stage companies, delivering daily transaction reconciliation, monthly profit-and-loss and balance-sheet closes, cash and burn-rate monitoring, and tax filings for US startups together with invoicing, expense capture and Spanish VERI*FACTU-compliant tax compliance for Spanish freelancers (autónomos), small firms (S.L.) and accounting practices (despachos). The product pairs a web and Slack-based assistant with a public partner API, an MCP server and OpenAPI-documented endpoints so third-party developers and agentic tooling can issue invoices, pull financial statements and automate bookkeeping workflows on behalf of their clients. Melso is backed by Y Combinator.
image: https://melso.ai/images/og/us-home.png
json_schemas:
- name: CompanyInput
  property_count: 10
  slug: melso-company-input
- name: Company
  property_count: 16
  slug: melso-company
- name: ContractDocumentAnswer
  property_count: 18
  slug: melso-contract-document-answer
- name: ContractInput
  property_count: 30
  slug: melso-contract-input
- name: Delivery
  property_count: 10
  slug: melso-delivery
- name: Event
  property_count: 6
  slug: melso-event
- name: ExpenseFields
  property_count: 41
  slug: melso-expense-fields
- name: Incorporation
  property_count: 16
  slug: melso-incorporation
- name: Invoice
  property_count: 37
  slug: melso-invoice
- name: PayrollImportPreview
  property_count: 19
  slug: melso-payroll-import-preview
- name: PayrollRun
  property_count: 17
  slug: melso-payroll-run
- name: SlIncorporationInput
  property_count: 7
  slug: melso-sl-incorporation-input
jsonld:
- class_count: 120
  name: Melso Context
  property_count: 542
  slug: melso-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.melso.ai over HTTP requiring OAuth; 30 tools listed.
  name: Melso MCP Server
  slug: melso
modified: '2026-12-24'
name: Melso
nav: Providers
network: true
overview: 'Melso publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Accounting API, Banking API, Companies API, and 21 more. Tagged areas include Accounting, Bookkeeping, Tax, Invoicing, and Software-as-a-Service.


  The Melso catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Melso''s developer surface includes sandbox, authentication, engineering blog, documentation, API reference, getting-started guide, pricing, and 35 more developer resources.'
plans:
- name: Melso Plans Pricing
  plan_count: 14
  slug: melso-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 2
  name: Melso Mcp Rate Limits
  slug: melso-mcp-rate-limits
- limit_count: 3
  name: Melso Rate Limits
  slug: melso-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Melso API Rules
  rule_count: 65
  severity_counts:
    error: 56
    hint: 0
    info: 3
    warn: 6
  slug: melso-rules
scopes:
- name: Melso Scopes
  scope_count: 25
  slug: melso-scopes
  summary_line: 25 scopes
score:
  band: exemplar
  composite: 68.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 65.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.74
  coverage:
    artifact_dirs: 30
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 87.0
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 91.7
      total: 24
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Melso Authentication
  slug: melso-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Melso Domain Security
  slug: melso-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: melso-approve-tax-return
  slug: melso-approve-tax-return
  url: https://artifacts.apis.io/melso/skills/melso-approve-tax-return.md
- name: melso-create-and-issue-invoice
  slug: melso-create-and-issue-invoice
  url: https://artifacts.apis.io/melso/skills/melso-create-and-issue-invoice.md
- name: melso-reconcile-bank-month
  slug: melso-reconcile-bank-month
  url: https://artifacts.apis.io/melso/skills/melso-reconcile-bank-month.md
- name: melso-record-expense
  slug: melso-record-expense
  url: https://artifacts.apis.io/melso/skills/melso-record-expense.md
- name: melso-run-monthly-payroll
  slug: melso-run-monthly-payroll
  url: https://artifacts.apis.io/melso/skills/melso-run-monthly-payroll.md
- name: melso-sync-customers
  slug: melso-sync-customers
  url: https://artifacts.apis.io/melso/skills/melso-sync-customers.md
slug: melso
tags:
- Accounting
- Bookkeeping
- Tax
- Invoicing
- Software-as-a-Service
- Startups
- Freelancers
- Spain
- Artificial Intelligence
- MCP
website: https://melso.ai
---
