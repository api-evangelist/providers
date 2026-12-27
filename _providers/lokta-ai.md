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
    error_semantics: derived
    event_surface_described: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 154
  human_in_the_loop: 2
  name: Lokta Agentic Access
  operation_count: 314
  slug: lokta-ai-agentic-access
  summary_line: 314 operations · 154 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: Accounting closures, rules and the financial-activity to ledger mappings.
  name: Lokta Accounting Setup API
  slug: lokta-ai-accounting-setup-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: 'The record of who did what: search and retrieve audit entries.'
  name: Lokta Audit Trail API
  slug: lokta-ai-audit-trail-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: 'How a session begins: HTTP Basic authentication against the tenant.'
  name: Lokta Authentication API
  slug: lokta-ai-authentication-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: The business date and the ordered business steps of the close-of-business run.
  name: Lokta Business Date & Steps API
  slug: lokta-ai-business-date-steps-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: Fee and penalty definitions that products and accounts draw from.
  name: Lokta Charges API
  slug: lokta-ai-charges-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: System and custom lookup lists that dropdowns are built from.
  name: Lokta Codes & Code Values API
  slug: lokta-ai-codes-code-values-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: 'The people and businesses who borrow: onboarding, identifiers, addresses, family members, charges and search.'
  name: Lokta Customers API
  slug: lokta-ai-customers-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: 'Custom fields: register data tables against entities and read or write their rows.'
  name: Lokta Data Tables API
  slug: lokta-ai-data-tables-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: 'Delinquency ranges and buckets: how overdue loans are classified for collections and early warning.'
  name: Lokta Delinquency API
  slug: lokta-ai-delinquency-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: 'Files attached to platform entities: upload, list, download.'
  name: Lokta Documents API
  slug: lokta-ai-documents-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: 'The chart of accounts: ledger accounts assets, liabilities, income and expenses post to.'
  name: Lokta General Ledger API
  slug: lokta-ai-general-ledger-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: Tenant-wide settings that change how the platform behaves.
  name: Lokta Global Configuration API
  slug: lokta-ai-global-configuration-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: 'Push changes out: webhooks and external event configuration.'
  name: Lokta Hooks & Events API
  slug: lokta-ai-hooks-events-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: Pause interest accrual on a loan for a set period, and manage those pauses.
  name: Lokta Interest Pause API
  slug: lokta-ai-interest-pause-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: 'Double-entry postings: search, create and reverse journal entries.'
  name: Lokta Journal Entries API
  slug: lokta-ai-journal-entries-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: 'A loan from application through closure: create, approve, disburse, and manage the account lifecycle.'
  name: Lokta Loan Accounts API
  slug: lokta-ai-loan-accounts-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: Attribute each loan to the partner that sourced it, and correct that attribution with a record.
  name: Lokta Loan Attribution API
  slug: lokta-ai-loan-attribution-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: 'Fees and penalties on a live loan: add, pay, waive, adjust and reverse.'
  name: Lokta Loan Charges API
  slug: lokta-ai-loan-charges-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: 'The lending catalogue: product definitions, terms, charges and accounting mappings.'
  name: Lokta Loan Products API
  slug: lokta-ai-loan-products-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: 'Term changes to a live loan: reschedule requests, approvals and schedule variations.'
  name: Lokta Loan Rescheduling API
  slug: lokta-ai-loan-rescheduling-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: 'Money movements on a loan: repayments, adjustments, waivers, write-offs and their undo commands.'
  name: Lokta Loan Transactions API
  slug: lokta-ai-loan-transactions-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: 'Four-eye approval: review and act on commands waiting for a second person.'
  name: Lokta Maker Checker API
  slug: lokta-ai-maker-checker-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: 'Partner fee runs, draft invoices and invoices: generate, approve, pay and reverse.'
  name: Lokta Partner Invoicing API
  slug: lokta-ai-partner-invoicing-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: 'The payment instrument catalogue: cash, transfer, cheque and friends.'
  name: Lokta Payment Types API
  slug: lokta-ai-payment-types-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: Provisioning criteria, categories and entries, plus periodic income accrual.
  name: Lokta Provisioning & Accruals API
  slug: lokta-ai-provisioning-accruals-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: 'The reporting engine: catalogue, parameters, and execution.'
  name: Lokta Reports API
  slug: lokta-ai-reports-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: 'What a user may do: roles and the permission catalogue.'
  name: Lokta Roles & Permissions API
  slug: lokta-ai-roles-permissions-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: 'Scheduled jobs: list, run, activate and inspect their history.'
  name: Lokta Scheduler API
  slug: lokta-ai-scheduler-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: Search across clients, loans and other records.
  name: Lokta Search API
  slug: lokta-ai-search-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: 'The partners who source loans: onboarding, activation, bank accounts, contacts, documents, terms and state changes.'
  name: Lokta Sourcing Partners API
  slug: lokta-ai-sourcing-partners-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: Branch staff and loan officers.
  name: Lokta Staff API
  slug: lokta-ai-staff-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: Tax components and tax groups applied through charges.
  name: Lokta Tax on Charges API
  slug: lokta-ai-tax-on-charges-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: Read-only facts about the tenant the request is running against.
  name: Lokta Tenant Info API
  slug: lokta-ai-tenant-info-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: Tenant OIDC configuration and two-factor authentication.
  name: Lokta Tenant Security API
  slug: lokta-ai-tenant-security-api
- baseURL: https://default.lokta.tech/lokta-lms/api
  baseurl_source: declared
  description: 'Application user accounts: creation, updates and passwords.'
  name: Lokta User Management API
  slug: lokta-ai-user-management-api
artifact_total: 52
common:
- group: agent
  href: https://artifacts.apis.io/lokta-ai/agentic-access/lokta-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lokta-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/lokta-ai/plans/lokta-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lokta-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lokta-ai/rules/lokta-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/lokta-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/lokta-ai/json-ld/lokta-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lokta-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/lokta-ai/vocabulary/lokta-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lokta-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lokta-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lokta-ai/data-model/lokta-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lokta-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/lokta-ai/conventions/lokta-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lokta-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/lokta-ai/conventions/lokta-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lokta-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/lokta-ai/authentication/lokta-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lokta-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/lokta-ai/errors/lokta-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lokta-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lokta-ai/conformance/lokta-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lokta-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lokta-ai/llms/lokta-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lokta-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/lokta-ai/well-known/lokta-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lokta-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/lokta-ai/hosts/lokta-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lokta-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/lokta-ai/vendors/lokta-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lokta-ai-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lokta.ai/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://lokta.ai/pricing/
- group: other
  title: ''
  type: Leadership
  url: https://lokta.ai/about/team/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.lokta.ai/guides/quickstart
- group: auth
  href: https://artifacts.apis.io/lokta-ai/security/lokta-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lokta-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lokta.ai
- group: docs
  title: ''
  type: Documentation
  url: https://developer.lokta.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.lokta.ai/
- group: build
  title: ''
  type: Postman
  url: https://developer.lokta.ai/lokta.postman_collection.json
- group: agent
  title: ''
  type: LLMs
  url: https://developer.lokta.ai/llms.txt
- group: other
  title: ''
  type: APIcatalog
  url: https://lokta.ai/.well-known/api-catalog
created: '2026-12-06'
description: Lokta provides an agentic loan servicing platform offering comprehensive loan management software for NBFCs and fintech lenders. Its API enables integration of loan servicing, accounting, collections, partner payouts, and detailed reporting, facilitating seamless financial operations for loan service providers.
image: https://lokta.ai/og/home.png
json_schemas:
- name: GetLoanProductsProductIdResponse
  property_count: 100
  slug: lokta-ai-get-loan-products-product-id-response
- name: GetLoanProductsTemplateResponse
  property_count: 67
  slug: lokta-ai-get-loan-products-template-response
- name: PostLoanProductsRequest
  property_count: 137
  slug: lokta-ai-post-loan-products-request
- name: PostLoanProductsV2Request
  property_count: 159
  slug: lokta-ai-post-loan-products-v2-request
- name: PutLoanProductsProductIdRequest
  property_count: 136
  slug: lokta-ai-put-loan-products-product-id-request
- name: PutLoanProductsV2ProductIdRequest
  property_count: 157
  slug: lokta-ai-put-loan-products-v2-product-id-request
jsonld:
- class_count: 120
  name: Lokta Ai Context
  property_count: 389
  slug: lokta-ai-context
layout: provider
modified: '2026-12-06'
name: Lokta
nav: Providers
network: true
overview: 'Lokta publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 35 APIs, including Accounting Setup API, Audit Trail API, Authentication API, and 32 more. Tagged areas include Company, Loan Management, Fintech, and Software-as-a-Service.


  The Lokta catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lokta''s developer surface includes authentication, pricing, getting-started guide, documentation, API reference, and 22 more developer resources.'
plans:
- name: Lokta Plans Pricing
  plan_count: 3
  slug: lokta-ai-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Lokta API Rules
  rule_count: 55
  severity_counts:
    error: 38
    hint: 0
    info: 4
    warn: 13
  slug: lokta-ai-rules
score:
  band: developing
  composite: 46.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.05
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 71.5
    developer_ergonomics: 45.9
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 35
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lokta-ai/lokta-ai-2026-12-08T225232.png
security:
- kind: authentication
  name: Lokta Authentication
  slug: lokta-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Lokta Domain Security
  slug: lokta-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: lokta-ai-create-client-with-address
  slug: lokta-ai-create-client-with-address
  url: https://artifacts.apis.io/lokta-ai/skills/lokta-ai-create-client-with-address.md
- name: lokta-ai-create-loan-transaction
  slug: lokta-ai-create-loan-transaction
  url: https://artifacts.apis.io/lokta-ai/skills/lokta-ai-create-loan-transaction.md
- name: lokta-ai-hooks-create-update-delete
  slug: lokta-ai-hooks-create-update-delete
  url: https://artifacts.apis.io/lokta-ai/skills/lokta-ai-hooks-create-update-delete.md
- name: lokta-ai-manage-payment-types
  slug: lokta-ai-manage-payment-types
  url: https://artifacts.apis.io/lokta-ai/skills/lokta-ai-manage-payment-types.md
- name: lokta-ai-submit-and-retrieve-loan
  slug: lokta-ai-submit-and-retrieve-loan
  url: https://artifacts.apis.io/lokta-ai/skills/lokta-ai-submit-and-retrieve-loan.md
slug: lokta-ai
tags:
- Company
- Loan Management
- Fintech
- Software-as-a-Service
website: https://lokta.ai
---
