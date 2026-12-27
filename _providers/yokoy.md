---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: negotiable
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
    openapi_examples: verified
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
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.yokoy.ai/v1/organizations/{organizationId}
  baseurl_source: declared
  description: Card account associated to one of Yokoy's card programs. Only active card accounts are allowed to order new cards.
  name: Yokoy Card account API
  slug: yokoy-card-account-api
- baseURL: https://api.yokoy.ai/v1/organizations/{organizationId}
  baseurl_source: declared
  description: Company card entity in Yokoy. Company cards can be Yokoy Pay cards or external cards.
  name: Yokoy Company card API
  slug: yokoy-company-card-api
- baseURL: https://api.yokoy.ai/v1/organizations/{organizationId}
  baseurl_source: declared
  description: Cost objects (also called cost centers) is a hierarchical construct to which costs that occur within a company can be assigned. Cost objects are created at legal entity level and can be used for expen
  name: Yokoy Cost center API
  slug: yokoy-cost-center-api
- baseURL: https://api.yokoy.ai/v1/organizations/{organizationId}
  baseurl_source: declared
  description: Daily CAMT statement files associated with a card account. Statements provide a daily summary of transactions in a standardized banking format.
  name: Yokoy Daily statement API
  slug: yokoy-daily-statement-api
- baseURL: https://api.yokoy.ai/v1/organizations/{organizationId}
  baseurl_source: declared
  description: An expense is a cost incurred during the performance of a business activity. Employees can create reimbursable or non-reimbursable expenses. The Expense endpoints let you query all expense types manag
  name: Yokoy Expense API
  slug: yokoy-expense-api
- baseURL: https://api.yokoy.ai/v1/organizations/{organizationId}
  baseurl_source: declared
  description: Categories for expenses (also called booking accounts). These categories only apply to expenses and trips. For invoices, use supplier invoice categories.
  name: Yokoy Expense category API
  slug: yokoy-expense-category-api
- baseURL: https://api.yokoy.ai/v1/organizations/{organizationId}
  baseurl_source: declared
  description: Invoices that are not present in Yokoy, but that are used for matching in purchase orders and goods receipts.
  name: Yokoy External invoice API
  slug: yokoy-external-invoice-api
- baseURL: https://api.yokoy.ai/v1/organizations/{organizationId}
  baseurl_source: declared
  description: 'Finance export mechanism in Yokoy. The Yokoy API exposes three different endpoints for the management of finance exports: 1. `/export-tasks` to trigger an export (separate endpoints for the expense an'
  name: Yokoy Finance export API
  slug: yokoy-finance-export-api
- baseURL: https://api.yokoy.ai/v1/organizations/{organizationId}
  baseurl_source: declared
  description: Extend the offered and Yokoy-managed foreign exchange rates (Open Exchange Rates, CNB, NPB and NBS national bank rates) with your own customer-specific FX rates. The created FX rate sources are equiva
  name: Yokoy FX rates API
  slug: yokoy-fx-rates-api
- baseURL: https://api.yokoy.ai/v1/organizations/{organizationId}
  baseurl_source: declared
  description: Goods receipt are usually provided by suppliers when the goods of an order are delivered. Yokoy uses goods receipts to perform three-way matching (controlling invoice spending by checking quantities i
  name: Yokoy Goods receipt API
  slug: yokoy-goods-receipt-api
- baseURL: https://api.yokoy.ai/v1/organizations/{organizationId}
  baseurl_source: declared
  description: In the Yokoy API, invoices can only be created or retrieved. You can only update custom information via API. To update other attributes or delete the invoice, use the Yokoy web app.
  name: Yokoy Invoice API
  slug: yokoy-invoice-api
- baseURL: https://api.yokoy.ai/v1/organizations/{organizationId}
  baseurl_source: declared
  description: Categories for invoices (equivalent to GL accounts in financial systems). These categories only apply to invoices. For expenses and trips, use expense categories.
  name: Yokoy Invoice category API
  slug: yokoy-invoice-category-api
- baseURL: https://api.yokoy.ai/v1/organizations/{organizationId}
  baseurl_source: declared
  description: Payment terms determine the expectation of payment agreed between the company and the supplier. By default, all payment terms can be used with any supplier of the legal entity. However, you can restri
  name: Yokoy Invoice payment terms API
  slug: yokoy-invoice-payment-terms-api
- baseURL: https://api.yokoy.ai/v1/organizations/{organizationId}
  baseurl_source: declared
  description: Legal entity or company. An organization can have multiple legal entities.
  name: Yokoy Legal entity API
  slug: yokoy-legal-entity-api
- baseURL: https://api.yokoy.ai/v1/organizations/{organizationId}
  baseurl_source: declared
  description: 'An employee policy determines the settings made available to a group of employees. A policy determines: - **categories**: the categories available to users to select. - **tags**: tags applicable to th'
  name: Yokoy Policy API
  slug: yokoy-policy-api
- baseURL: https://api.yokoy.ai/v1/organizations/{organizationId}
  baseurl_source: declared
  description: Purchase orders are legal orders that companies send to their suppliers to buy items, services, products. Yokoy uses purchase orders to perform two-way and three-way matching (matching invoice line it
  name: Yokoy Purchase order API
  slug: yokoy-purchase-order-api
- baseURL: https://api.yokoy.ai/v1/organizations/{organizationId}
  baseurl_source: declared
  description: 'Companies that supply your company with goods, services, items. The Supplier entity contains information on the name, address, and bank accounts of the supplier. Suppliers can be set up for different '
  name: Yokoy Supplier API
  slug: yokoy-supplier-api
- baseURL: https://api.yokoy.ai/v1/organizations/{organizationId}
  baseurl_source: declared
  description: Tag is a custom dimension that can be added to each category that help map additional information to that spend and use it at multiple levels, such as analytics or for accounting purposes. Tags are of
  name: Yokoy Tag API
  slug: yokoy-tag-api
- baseURL: https://api.yokoy.ai/v1/organizations/{organizationId}
  baseurl_source: declared
  description: Tax rates. Tax rates apply to expenses, trips, and invoices. In Yokoy, you can consult them in **Admin > VAT / Tax rates**. For invoices, you can set up advanced tax components to adjust to complex ta
  name: Yokoy Tax rates API
  slug: yokoy-tax-rates-api
- baseURL: https://api.yokoy.ai/v1/organizations/{organizationId}
  baseurl_source: declared
  description: A transaction is a cleared payment that is made using a credit, debit, or prepaid card. The card issuer can be either Yokoy or a third party that has been integrated with Yokoy.
  name: Yokoy Transaction API
  slug: yokoy-transaction-api
- baseURL: https://api.yokoy.ai/v1/organizations/{organizationId}
  baseurl_source: declared
  description: A trip is a collection of various types of expenses that occurred on a business trip over a period of time.
  name: Yokoy Trip API
  slug: yokoy-trip-api
- baseURL: https://api.yokoy.ai/v1/organizations/{organizationId}
  baseurl_source: declared
  description: Users in Yokoy reflect the fundamental roles of submitter, approver, and finance user. Mandatory user information depends on the specific organization requirements and Yokoy features enabled. Email ad
  name: Yokoy User API
  slug: yokoy-user-api
artifact_total: 53
collections:
- collection_type: open
  name: Yokoy Card account API
  slug: open-yokoy-card-account-api
- collection_type: open
  name: Yokoy Card account Company card API
  slug: open-yokoy-company-card-api
- collection_type: open
  name: Yokoy Card account Cost center API
  slug: open-yokoy-cost-center-api
- collection_type: open
  name: Yokoy Card account Daily statement API
  slug: open-yokoy-daily-statement-api
- collection_type: open
  name: Yokoy Card account Expense API
  slug: open-yokoy-expense-api
- collection_type: open
  name: Yokoy Card account Expense category API
  slug: open-yokoy-expense-category-api
- collection_type: open
  name: Yokoy Card account External invoice API
  slug: open-yokoy-external-invoice-api
- collection_type: open
  name: Yokoy Card account Finance export API
  slug: open-yokoy-finance-export-api
- collection_type: open
  name: Yokoy Card account FX rates API
  slug: open-yokoy-fx-rates-api
- collection_type: open
  name: Yokoy Card account Goods receipt API
  slug: open-yokoy-goods-receipt-api
- collection_type: open
  name: Yokoy Card account Invoice API
  slug: open-yokoy-invoice-api
- collection_type: open
  name: Yokoy Card account Invoice category API
  slug: open-yokoy-invoice-category-api
- collection_type: open
  name: Yokoy Card account Invoice payment terms API
  slug: open-yokoy-invoice-payment-terms-api
- collection_type: open
  name: Yokoy Card account Legal entity API
  slug: open-yokoy-legal-entity-api
- collection_type: open
  name: Yokoy Card account Policy API
  slug: open-yokoy-policy-api
- collection_type: open
  name: Yokoy Card account Purchase order API
  slug: open-yokoy-purchase-order-api
- collection_type: open
  name: Yokoy Card account Supplier API
  slug: open-yokoy-supplier-api
- collection_type: open
  name: Yokoy Card account Tag API
  slug: open-yokoy-tag-api
- collection_type: open
  name: Yokoy Card account Tax rates API
  slug: open-yokoy-tax-rates-api
- collection_type: open
  name: Yokoy Card account Transaction API
  slug: open-yokoy-transaction-api
- collection_type: open
  name: Yokoy Card account Trip API
  slug: open-yokoy-trip-api
- collection_type: open
  name: Yokoy Card account User API
  slug: open-yokoy-user-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.perk.com/blog/
- group: other
  href: https://artifacts.apis.io/yokoy/capabilities/yokoy-capability-edges.yml
  title: Yokoy Business Capability Map
  type: CapabilityMap
  url: capabilities/yokoy-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/yokoy/overlays/yokoy-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/yokoy-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.yokoy.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.yokoy.ai/docs/overview
- group: docs
  title: ''
  type: APIReference
  url: https://developer.yokoy.ai/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.yokoy.ai/docs/overview/getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.yokoy.ai/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.yokoy.ai/docs/release-notes
- group: operate
  title: ''
  type: StatusPage
  url: https://status.perk.com/
- group: operate
  href: https://artifacts.apis.io/yokoy/lifecycle/yokoy-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/yokoy-lifecycle.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.perk.com/security/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trustcenter.perk.com/
- group: auth
  title: ''
  type: Security
  url: https://yokoy.io/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/yokoy/security/yokoy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/yokoy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/yokoy/well-known/yokoy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/yokoy-security.txt
- group: agent
  href: https://artifacts.apis.io/yokoy/well-known/yokoy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yokoy-well-known.yml
- group: auth
  href: https://artifacts.apis.io/yokoy/security/yokoy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yokoy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/yokoy/authentication/yokoy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yokoy-authentication.yml
- group: design
  href: https://artifacts.apis.io/yokoy/conventions/yokoy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/yokoy-conventions.yml
- group: design
  href: https://artifacts.apis.io/yokoy/lifecycle/yokoy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/yokoy-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/yokoy/packages/yokoy-packages.yml
  title: ''
  type: Packages
  url: packages/yokoy-packages.yml
- group: agent
  href: https://artifacts.apis.io/yokoy/mcp/yokoy-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/yokoy-mcp.yml
- group: agent
  href: https://artifacts.apis.io/yokoy/llms/yokoy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yokoy-llms.txt
- group: agent
  href: https://artifacts.apis.io/yokoy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://yokoy.io/
created: '2026-07-17'
description: Yokoy (now part of Perk / TravelPerk) is an AI-powered spend-management platform for expenses, supplier invoices and corporate cards. Its public REST API (OpenAPI 3.0, 105 operations) imports master and configuration data into Yokoy and exports financial data — expenses, trips, invoices, transactions, journal entries and FX rates — to third-party ERP and accounting systems. Authentication uses the OAuth2 client-credentials flow; every request is scoped to an organization ID and most resources to a legal entity (company). The API spans expenses, invoices, trips, transactions, company cards and card accounts, cost centers, categories, tax rates, suppliers, users, policies, tags and finance-export tasks.
image: https://yokoy.io/favicon.ico
layout: provider
modified: '2026-10-06'
name: Yokoy
nav: Providers
network: true
overview: 'Yokoy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Card account API, Company card API, Cost center API, and 19 more. Tagged areas include Company, Spend Management, Expense Management, Invoice Management, and Finance Automation.


  The Yokoy catalog on APIs.io includes 1 Spectral governance ruleset.


  Yokoy''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, changelog, authentication, and 19 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Yokoy API Rules
  rule_count: 65
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 14
  slug: yokoy-rules
scopes:
- name: Yokoy Scopes
  scope_count: 0
  slug: yokoy-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 19.5
      score: 32.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.89
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 31.8
    contract_quality: 62.0
    developer_ergonomics: 27.3
    discoverability: 73.2
    operational_transparency: 31.0
  previous_composite: 39.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 32.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/yokoy/yokoy-2026-08-17T083017.png
security:
- kind: authentication
  name: Yokoy Authentication
  slug: yokoy-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Yokoy Domain Security
  slug: yokoy-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Yokoy Vulnerability Disclosure
  slug: yokoy-vulnerability-disclosure
  summary_line: Intigriti · security.txt · contact published
- kind: trust-center
  name: Yokoy Trust Center
  slug: yokoy-trust-center
  summary_line: ISO 27001, SOC 2, Cyber Essentials, GDPR
skill_count: 3
skills:
- name: Export approved expenses to a finance system
  slug: yokoy-export-expenses
  url: https://artifacts.apis.io/yokoy/skills/yokoy-export-expenses.md
- name: Ingest and export supplier invoices
  slug: yokoy-ingest-invoices
  url: https://artifacts.apis.io/yokoy/skills/yokoy-ingest-invoices.md
- name: Sync users and cost-center master data
  slug: yokoy-sync-master-data
  url: https://artifacts.apis.io/yokoy/skills/yokoy-sync-master-data.md
slug: yokoy
tags:
- Company
- Spend Management
- Expense Management
- Invoice Management
- Finance Automation
- Corporate Cards
- Fintech
- Software-as-a-Service
website: https://yokoy.io/
---
