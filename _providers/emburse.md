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
    openapi_examples: partial
    operation_distinctiveness: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 117
  human_in_the_loop: 1
  name: Emburse Agentic Access
  operation_count: 213
  slug: emburse-agentic-access
  summary_line: 213 operations · 117 acting · 1 human-in-the-loop
api_count: 14
apis:
- description: REST API for Emburse Professional (formerly Certify) supporting push/pull of users, departments, categories, expense reports, expense lines, receipt data, and invoices. Base URL is https://api.certify
  name: Emburse Professional API
  slug: emburse-professional-api
- description: Modern REST API for Emburse Spend (formerly Abacus) using OAuth 2.0 authentication and JSON for expense and card management. Available to Partners and customers on the Plus plan or higher.
  name: Emburse Spend API
  slug: emburse-spend-api
- baseURL: https://api.emburse.com/v1/
  baseurl_source: declared
  description: The Accounts API from Emburse — 4 operation(s) for accounts.
  name: Emburse Accounts API
  slug: emburse-accounts-api
- baseURL: https://service.chromeriver.com
  baseurl_source: declared
  description: The allocation-api-controller-v-1 API from Emburse — 1 operation(s) for allocation-api-controller-v-1.
  name: Emburse Allocation API Controller V 1 API
  slug: emburse-allocation-api-controller-v-1-api
- baseURL: https://service.chromeriver.com
  baseurl_source: declared
  description: The allocation-api-controller-v-2 API from Emburse — 1 operation(s) for allocation-api-controller-v-2.
  name: Emburse Allocation API Controller V 2 API
  slug: emburse-allocation-api-controller-v-2-api
- baseURL: https://service.chromeriver.com
  baseurl_source: declared
  description: V3 endpoints include better support and error handling for allocation user defined attributes (UDA).
  name: Emburse Allocation API Controller V 3 API
  slug: emburse-allocation-api-controller-v-3-api
- baseURL: https://api.emburse.com/v1/
  baseurl_source: declared
  description: The Allowances API from Emburse — 1 operation(s) for allowances.
  name: Emburse Allowances API
  slug: emburse-allowances-api
- baseURL: https://api.emburse.com/v1/
  baseurl_source: declared
  description: The Cards API from Emburse — 3 operation(s) for cards.
  name: Emburse Cards API
  slug: emburse-cards-api
- baseURL: https://api.emburse.com/v1/
  baseurl_source: declared
  description: The Categories API from Emburse — 2 operation(s) for categories.
  name: Emburse Categories API
  slug: emburse-categories-api
- baseURL: https://api.emburse.com/v1/
  baseurl_source: declared
  description: The Company API from Emburse — 2 operation(s) for company.
  name: Emburse Company API
  slug: emburse-company-api
- baseURL: https://api.emburse.com/v1/
  baseurl_source: declared
  description: The Departments API from Emburse — 2 operation(s) for departments.
  name: Emburse Departments API
  slug: emburse-departments-api
- baseURL: https://service.chromeriver.com
  baseurl_source: declared
  description: Entity Type Controller
  name: Emburse Entity Type API
  slug: emburse-entity-type-api
- baseURL: https://service.chromeriver.com
  baseurl_source: declared
  description: V1 Entity Controller
  name: Emburse Entity (V1) API
  slug: emburse-entity-v1-api
- baseURL: https://service.chromeriver.com
  baseurl_source: declared
  description: V2 Entity Controller
  name: Emburse Entity (V2) API
  slug: emburse-entity-v2-api
- baseURL: https://service.chromeriver.com
  baseurl_source: declared
  description: Approve, return and reassign expense reports.
  name: Emburse Expense Approval Controller V1 API
  slug: emburse-expense-approval-controller-v1-api
- baseURL: https://service.chromeriver.com
  baseurl_source: declared
  description: Approve, return and reassign expense reports using username or email of approver.
  name: Emburse Expense Approval Controller V2 API
  slug: emburse-expense-approval-controller-v2-api
- baseURL: https://service.chromeriver.com
  baseurl_source: declared
  description: Retrieve expense report information and create draft expense reports
  name: Emburse Expense Controller V1 API
  slug: emburse-expense-controller-v1-api
- baseURL: https://service.chromeriver.com
  baseurl_source: declared
  description: Retrieve expense reports by filter(s)
  name: Emburse Expense Controller V3 API
  slug: emburse-expense-controller-v3-api
- baseURL: https://service.chromeriver.com
  baseurl_source: declared
  description: Get and post expense export information.
  name: Emburse Expense Export Controller V1 API
  slug: emburse-expense-export-controller-v1-api
- baseURL: https://service.chromeriver.com
  baseurl_source: declared
  description: Get and post expense or invoice export information.
  name: Emburse Expense Export Controller V2 API
  slug: emburse-expense-export-controller-v2-api
- baseURL: https://service.chromeriver.com
  baseurl_source: declared
  description: Retrieve Expense Report Receipts / Images
  name: Emburse Expense Image API
  slug: emburse-expense-image-api-api
- baseURL: https://service.chromeriver.com
  baseurl_source: declared
  description: Retrieve expense receipt PDF
  name: Emburse Expense Receipts Controller API
  slug: emburse-expense-receipts-controller-api
- baseURL: https://service.chromeriver.com
  baseurl_source: declared
  description: Retrieve expense report line items
  name: Emburse Expense Report Line Item Controller API
  slug: emburse-expense-report-line-item-controller-api
- baseURL: https://service.chromeriver.com
  baseurl_source: declared
  description: Retrieve expense type information
  name: Emburse Expense Types Controller API
  slug: emburse-expense-types-controller-api
- baseURL: https://service.chromeriver.com
  baseurl_source: declared
  description: Operations in Invoice Api
  name: Emburse Invoice API External Controller API
  slug: emburse-invoice-api-external-controller-api
- baseURL: https://api.emburse.com/v1/
  baseurl_source: declared
  description: The Labels API from Emburse — 2 operation(s) for labels.
  name: Emburse Labels API
  slug: emburse-labels-api
- baseURL: https://api.emburse.com/v1/
  baseurl_source: declared
  description: The Locations API from Emburse — 2 operation(s) for locations.
  name: Emburse Locations API
  slug: emburse-locations-api
- baseURL: https://api.emburse.com/v1/
  baseurl_source: declared
  description: The Members API from Emburse — 3 operation(s) for members.
  name: Emburse Members API
  slug: emburse-members-api
- baseURL: https://api.emburse.com/v1/
  baseurl_source: declared
  conformant_ops: 0
  description: The Merchant Categories API from Emburse — 1 operation(s) for merchant categories.
  name: Emburse Merchant Categories API
  slug: emburse-merchant-categories-api
- baseURL: https://service.chromeriver.com
  baseurl_source: declared
  description: Post payments
  name: Emburse Paid Expense Controller API
  slug: emburse-paid-expense-controller-api
- baseURL: http://hades.pool
  baseurl_source: contract
  description: Person Controller v2
  name: Emburse Person Controller V2 API
  slug: emburse-person-controller-v2-api
- baseURL: http://hades.pool
  baseurl_source: contract
  description: Person Controller v3
  name: Emburse Person Controller V3 API
  slug: emburse-person-controller-v3-api
- baseURL: http://hades.pool
  baseurl_source: contract
  description: Person Web Services
  name: Emburse Person Controller V4 API
  slug: emburse-person-controller-v4-api
- baseURL: https://service.chromeriver.com
  baseurl_source: declared
  description: Operations in PO APIs
  name: Emburse Po API Controller API
  slug: emburse-po-api-controller-api
- baseURL: https://service.chromeriver.com
  baseurl_source: declared
  description: Operations in PO Receipts APIs
  name: Emburse Po API Receipt Controller API
  slug: emburse-po-api-receipt-controller-api
- baseURL: https://service.chromeriver.com
  baseurl_source: declared
  description: The pre-approval-api-controller API from Emburse — 9 operation(s) for pre-approval-api-controller.
  name: Emburse Pre Approval API Controller API
  slug: emburse-pre-approval-api-controller-api
- baseURL: https://service.chromeriver.com
  baseurl_source: declared
  description: The pre-approval-api-controller-v-2 API from Emburse — 3 operation(s) for pre-approval-api-controller-v-2.
  name: Emburse Pre Approval API Controller V 2 API
  slug: emburse-pre-approval-api-controller-v-2-api
- baseURL: https://service.chromeriver.com
  baseurl_source: declared
  description: The pre-approval-api-export-controller API from Emburse — 4 operation(s) for pre-approval-api-export-controller.
  name: Emburse Pre Approval API Export Controller API
  slug: emburse-pre-approval-api-export-controller-api
- baseURL: https://service.chromeriver.com
  baseurl_source: declared
  description: The pre-approval-import-controller API from Emburse — 1 operation(s) for pre-approval-import-controller.
  name: Emburse Pre Approval Import Controller API
  slug: emburse-pre-approval-import-controller-api
- baseURL: https://api.emburse.com/v1/
  baseurl_source: declared
  description: The Requisitions API from Emburse — 2 operation(s) for requisitions.
  name: Emburse Requisitions API
  slug: emburse-requisitions-api
- baseURL: https://service.chromeriver.com
  baseurl_source: declared
  description: Retrieve information concerning returned payments
  name: Emburse Returned Payments Controller API
  slug: emburse-returned-payments-controller-api
- baseURL: http://hades.pool
  baseurl_source: contract
  description: Sap Person Controller
  name: Emburse Sap Person Controller API
  slug: emburse-sap-person-controller-api
- baseURL: https://api.emburse.com/v1/
  baseurl_source: declared
  description: The Shared Links API from Emburse — 2 operation(s) for shared links.
  name: Emburse Shared Links API
  slug: emburse-shared-links-api
- baseURL: https://api.emburse.com/v1/
  baseurl_source: declared
  description: The Shipping Addresses API from Emburse — 2 operation(s) for shipping addresses.
  name: Emburse Shipping Addresses API
  slug: emburse-shipping-addresses-api
- baseURL: https://api.emburse.com/v1/
  baseurl_source: declared
  description: The Transactions API from Emburse — 2 operation(s) for transactions.
  name: Emburse Transactions API
  slug: emburse-transactions-api
- baseURL: http://hades.pool
  baseurl_source: contract
  description: The /v1/contacts API from Emburse — 1 operation(s) for /v1/contacts.
  name: Emburse /v1/contacts API
  slug: emburse-v1-contacts-api
- baseURL: https://service.chromeriver.com
  baseurl_source: declared
  description: Operations in Vendor API application service
  name: Emburse Vendor API Controller API
  slug: emburse-vendor-api-controller-api
- baseURL: https://api.emburse.com/v1
  baseurl_source: declared
  description: The Oauth API from Emburse — 3 operation(s) for oauth.
  name: Emburse OAUTH API
  slug: emburse-oauth-api
artifact_total: 178
collections:
- collection_type: open
  name: Api Documentation Accounts API
  slug: open-emburse-accounts-api
- collection_type: open
  name: Api Documentation Accounts allocation-api-controller-v-1 API
  slug: open-emburse-allocation-api-controller-v-1-api
- collection_type: open
  name: Api Documentation Accounts allocation-api-controller-v-2 API
  slug: open-emburse-allocation-api-controller-v-2-api
- collection_type: open
  name: Api Documentation Accounts allocation-api-controller-v-3 API
  slug: open-emburse-allocation-api-controller-v-3-api
- collection_type: open
  name: Api Documentation Accounts Allowances API
  slug: open-emburse-allowances-api
- collection_type: open
  name: Api Documentation Accounts Cards API
  slug: open-emburse-cards-api
- collection_type: open
  name: Api Documentation Accounts Categories API
  slug: open-emburse-categories-api
- collection_type: open
  name: Api Documentation Accounts Company API
  slug: open-emburse-company-api
- collection_type: open
  name: Api Documentation Accounts Departments API
  slug: open-emburse-departments-api
- collection_type: open
  name: Api Documentation Accounts Entity Type API
  slug: open-emburse-entity-type-api
- collection_type: open
  name: Api Documentation Accounts Entity (V1) API
  slug: open-emburse-entity-v1-api
- collection_type: open
  name: Api Documentation Accounts Entity (V2) API
  slug: open-emburse-entity-v2-api
- collection_type: open
  name: Api Documentation Accounts expense-approval-controller-v1 API
  slug: open-emburse-expense-approval-controller-v1-api
- collection_type: open
  name: Api Documentation Accounts expense-approval-controller-v2 API
  slug: open-emburse-expense-approval-controller-v2-api
- collection_type: open
  name: Api Documentation Accounts expense-controller-v1 API
  slug: open-emburse-expense-controller-v1-api
- collection_type: open
  name: Api Documentation Accounts expense-controller-v3 API
  slug: open-emburse-expense-controller-v3-api
- collection_type: open
  name: Api Documentation Accounts expense-export-controller-v1 API
  slug: open-emburse-expense-export-controller-v1-api
- collection_type: open
  name: Api Documentation Accounts expense-export-controller-v2 API
  slug: open-emburse-expense-export-controller-v2-api
- collection_type: open
  name: Api Documentation Accounts expense-image-api API
  slug: open-emburse-expense-image-api-api
- collection_type: open
  name: Api Documentation Accounts expense-receipts-controller API
  slug: open-emburse-expense-receipts-controller-api
- collection_type: open
  name: Api Documentation Accounts expense-report-line-item-controller API
  slug: open-emburse-expense-report-line-item-controller-api
- collection_type: open
  name: Api Documentation Accounts expense-types-controller API
  slug: open-emburse-expense-types-controller-api
- collection_type: open
  name: Api Documentation Accounts invoice-api-external-controller API
  slug: open-emburse-invoice-api-external-controller-api
- collection_type: open
  name: Api Documentation Accounts Labels API
  slug: open-emburse-labels-api
- collection_type: open
  name: Api Documentation Accounts Locations API
  slug: open-emburse-locations-api
- collection_type: open
  name: Api Documentation Accounts Members API
  slug: open-emburse-members-api
- collection_type: open
  name: Api Documentation Accounts Merchant Categories API
  slug: open-emburse-merchant-categories-api
- collection_type: open
  name: Api Documentation Accounts Oauth API
  slug: open-emburse-oauth-api
- collection_type: open
  name: Api Documentation Accounts paid-expense-controller API
  slug: open-emburse-paid-expense-controller-api
- collection_type: open
  name: Api Documentation Accounts person-controller-v2 API
  slug: open-emburse-person-controller-v2-api
- collection_type: open
  name: Api Documentation Accounts person-controller-v3 API
  slug: open-emburse-person-controller-v3-api
- collection_type: open
  name: Api Documentation Accounts person-controller-v4 API
  slug: open-emburse-person-controller-v4-api
- collection_type: open
  name: Api Documentation Accounts po-api-controller API
  slug: open-emburse-po-api-controller-api
- collection_type: open
  name: Api Documentation Accounts po-api-receipt-controller API
  slug: open-emburse-po-api-receipt-controller-api
- collection_type: open
  name: Api Documentation Accounts pre-approval-api-controller API
  slug: open-emburse-pre-approval-api-controller-api
- collection_type: open
  name: Api Documentation Accounts pre-approval-api-controller-v-2 API
  slug: open-emburse-pre-approval-api-controller-v-2-api
- collection_type: open
  name: Api Documentation Accounts pre-approval-api-export-controller API
  slug: open-emburse-pre-approval-api-export-controller-api
- collection_type: open
  name: Api Documentation Accounts pre-approval-import-controller API
  slug: open-emburse-pre-approval-import-controller-api
- collection_type: open
  name: Api Documentation Accounts Requisitions API
  slug: open-emburse-requisitions-api
- collection_type: open
  name: Api Documentation Accounts returned-payments-controller API
  slug: open-emburse-returned-payments-controller-api
- collection_type: open
  name: Api Documentation Accounts sap-person-controller API
  slug: open-emburse-sap-person-controller-api
- collection_type: open
  name: Api Documentation Accounts Shared Links API
  slug: open-emburse-shared-links-api
- collection_type: open
  name: Api Documentation Accounts Shipping Addresses API
  slug: open-emburse-shipping-addresses-api
- collection_type: open
  name: Api Documentation Accounts Transactions API
  slug: open-emburse-transactions-api
- collection_type: open
  name: Api Documentation Accounts /v1/contacts API
  slug: open-emburse-v1-contacts-api
- collection_type: open
  name: Api Documentation Accounts vendor-api-controller API
  slug: open-emburse-vendor-api-controller-api
common:
- group: operate
  href: https://artifacts.apis.io/emburse/changelog/emburse-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/emburse-changelog.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.cards.emburse.com/hc/en-us/categories/5469494344973-Getting-Started
- group: commercial
  href: https://artifacts.apis.io/emburse/finops/emburse-finops.yml
  title: ''
  type: FinOps
  url: finops/emburse-finops.yml
- group: operate
  href: https://artifacts.apis.io/emburse/rate-limits/emburse-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/emburse-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/emburse/plans/emburse-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/emburse-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/emburse/rules/emburse-rules.yml
  title: ''
  type: Spectral
  url: rules/emburse-rules.yml
- group: design
  href: https://artifacts.apis.io/emburse/rules/emburse-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/emburse-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/emburse/json-ld/emburse-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/emburse-context.jsonld
- group: design
  href: https://artifacts.apis.io/emburse/vocabulary/emburse-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/emburse-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/emburse/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/emburse/data-model/emburse-data-model.yml
  title: ''
  type: DataModel
  url: data-model/emburse-data-model.yml
- group: design
  href: https://artifacts.apis.io/emburse/errors/emburse-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/emburse-problem-types.yml
- group: design
  href: https://artifacts.apis.io/emburse/conformance/emburse-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emburse-conformance.yml
- group: other
  href: https://artifacts.apis.io/emburse/overlays/emburse-allocation-api-controller-v-1-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emburse-allocation-api-controller-v-1-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/emburse/llms/emburse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emburse-llms.txt
- group: auth
  href: https://artifacts.apis.io/emburse/well-known/emburse-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/emburse-security.txt
- group: agent
  href: https://artifacts.apis.io/emburse/well-known/emburse-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/emburse-well-known.yml
- group: other
  href: https://artifacts.apis.io/emburse/hosts/emburse-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emburse-hosts.yml
- group: build
  href: https://artifacts.apis.io/emburse/integrations/emburse-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/emburse-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/emburse/vendors/emburse-vendors.yml
  title: ''
  type: Vendors
  url: vendors/emburse-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.emburse.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.emburse.com/fr/legal/mentions-legales
- group: operate
  title: ''
  type: Support
  url: https://help.emburse.com/hc/en-us
- group: auth
  title: ''
  type: Security
  url: https://www.emburse.com/uk/legal/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.emburse.com/uk/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.emburse.com/products/spend/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.emburse.com/company/news
- group: start
  title: ''
  type: Login
  url: https://www.emburse.com/login
- group: other
  title: ''
  type: Leadership
  url: https://www.emburse.com/company/leadership
- group: other
  href: https://artifacts.apis.io/emburse/capabilities/emburse-capability-edges.yml
  title: Emburse Business Capability Map
  type: CapabilityMap
  url: capabilities/emburse-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/emburse/agentic-access/emburse-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/emburse-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/emburse/security/emburse-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/emburse-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/emburse/security/emburse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emburse-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/emburse/authentication/emburse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/emburse-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.emburse.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.emburse.com/api-docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/emburse
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/emburse
- group: other
  title: ''
  type: X
  url: https://twitter.com/emburse
- group: company
  title: ''
  type: Blog
  url: https://www.emburse.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.billing.emburse.com/
coverage:
  checked: '2026-12-08'
  detail: Emburse API documentation requires authentication; no public OpenAPI spec was found.
  evidence:
  - status: 404
    url: https://api.emburse.com/openapi.json
  - status: 404
    url: https://api.emburse.com/v2/openapi.json
  reason: auth-required
  state: gated
created: '2026-06-12'
description: Emburse is an expense management and accounts payable automation platform serving over 4 million finance leaders and business travelers worldwide. The company offers REST APIs across its product lines including Emburse Professional (formerly Certify), Emburse Spend (formerly Abacus), and Emburse Enterprise (Chrome River), enabling integrations for expense reports, corporate card management, invoice processing, receipt capture, and reimbursement workflows. The Virtual Cards API provides OAuth2-secured endpoints for creating and managing virtual and physical cards, transactions, members, and accounting data. Emburse Enterprise exposes Swagger-documented APIs for Expense, Invoice, Person, PreApproval, Purchase Order, Vendor, and Allocation resources. API access for the Spend product is available to Partners and customers on the Plus plan or higher.
examples:
- key_count: 13
  name: Emburse Account Example
  slug: emburse-account-example
- key_count: 22
  name: Emburse Card Example
  slug: emburse-card-example
- key_count: 11
  name: Emburse Member Example
  slug: emburse-member-example
- key_count: 28
  name: Emburse Transaction Example
  slug: emburse-transaction-example
finops:
- has_sources: false
  method: generated
  name: Emburse Finops
  primary_unit: ''
  service_category: ''
  slug: emburse-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/emburse.png
json_schemas:
- name: APIAccount
  property_count: 13
  slug: emburse-account
- name: AllocationPaginationResponse
  property_count: 2
  slug: emburse-allocation-pagination-response
- name: AllocationView
  property_count: 20
  slug: emburse-allocation-view
- name: APIAllowance
  property_count: 14
  slug: emburse-allowance
- name: Answer
  property_count: 1
  slug: emburse-answer
- name: ApiResponse
  property_count: 3
  slug: emburse-api-response
- name: APIAccount
  property_count: 13
  slug: emburse-apiaccount
- name: APIAllowance
  property_count: 14
  slug: emburse-apiallowance
- name: APICardPAN
  property_count: 2
  slug: emburse-apicard-pan
- name: APICard
  property_count: 22
  slug: emburse-apicard
- name: APICompany
  property_count: 9
  slug: emburse-apicompany
- name: APIMember
  property_count: 11
  slug: emburse-apimember
- name: APIRequisition
  property_count: 23
  slug: emburse-apirequisition
- name: APISharedLink
  property_count: 10
  slug: emburse-apishared-link
- name: APIShippingAddress
  property_count: 10
  slug: emburse-apishipping-address
- name: APIStatementLine
  property_count: 16
  slug: emburse-apistatement-line
- name: APITransaction
  property_count: 28
  slug: emburse-apitransaction
- name: APICard
  property_count: 22
  slug: emburse-card
- name: ContactsView
  property_count: 10
  slug: emburse-contacts-view
- name: CountModel
  property_count: 1
  slug: emburse-count-model
- name: Entity
  property_count: 12
  slug: emburse-entity
- name: EntityTypeLanguage
  property_count: 3
  slug: emburse-entity-type-language
- name: EntityTypeModel
  property_count: 5
  slug: emburse-entity-type-model
- name: EntityType
  property_count: 6
  slug: emburse-entity-type
- name: ExpenseHeaderNote
  property_count: 10
  slug: emburse-expense-header-note
- name: ExpenseReportHeaderCreateModel
  property_count: 3
  slug: emburse-expense-report-header-create-model
- name: ExpenseReportLineItemV3
  property_count: 66
  slug: emburse-expense-report-line-item-v3
- name: ExpenseReport
  property_count: 24
  slug: emburse-expense-report
- name: ExpenseReportV3
  property_count: 28
  slug: emburse-expense-report-v3
- name: ExpenseRoutingTrackingItem
  property_count: 38
  slug: emburse-expense-routing-tracking-item
- name: ExpenseSubmitResponse
  property_count: 3
  slug: emburse-expense-submit-response
- name: ExpenseTypes
  property_count: 2
  slug: emburse-expense-types
- name: ExportIdsModel
  property_count: 1
  slug: emburse-export-ids-model
- name: GetEntitiesApiResponse
  property_count: 2
  slug: emburse-get-entities-api-response
- name: InvoiceAssignOptionsExternal
  property_count: 9
  slug: emburse-invoice-assign-options-external
- name: InvoicePaymentCustomer
  property_count: 10
  slug: emburse-invoice-payment-customer
- name: InvoicePaymentExternal
  property_count: 17
  slug: emburse-invoice-payment-external
- name: InvoicePaymentFilter
  property_count: 3
  slug: emburse-invoice-payment-filter
- name: InvoicePaymentOutput
  property_count: 9
  slug: emburse-invoice-payment-output
- name: Invoice
  property_count: 5
  slug: emburse-invoice
- name: ItemCatalog
  property_count: 13
  slug: emburse-item-catalog
- name: lineItemVoucherInvoiceList
  property_count: 0
  slug: emburse-line-item-voucher-invoice-list
- name: MatterFilter
  property_count: 3
  slug: emburse-matter-filter
- name: MatterTO
  property_count: 40
  slug: emburse-matter-to
- name: APIMember
  property_count: 11
  slug: emburse-member
- name: NotesModel
  property_count: 1
  slug: emburse-notes-model
- name: OpenExpenseReport
  property_count: 3
  slug: emburse-open-expense-report
- name: PaidExpense
  property_count: 10
  slug: emburse-paid-expense
- name: PaidExpenseV2
  property_count: 11
  slug: emburse-paid-expense-v2
- name: PersonEntityView
  property_count: 5
  slug: emburse-person-entity-view
- name: PersonUdaView
  property_count: 2
  slug: emburse-person-uda-view
- name: PersonView
  property_count: 29
  slug: emburse-person-view
- name: PoExternal
  property_count: 27
  slug: emburse-po-external
- name: PoReceiptExternal
  property_count: 16
  slug: emburse-po-receipt-external
- name: PoRequestNumberSearchRequest
  property_count: 2
  slug: emburse-po-request-number-search-request
- name: PreApprovalExport
  property_count: 6
  slug: emburse-pre-approval-export
- name: PreApprovalImportOutput
  property_count: 1
  slug: emburse-pre-approval-import-output
- name: PreApprovalNoteTO
  property_count: 2
  slug: emburse-pre-approval-note-to
- name: PreApprovalV2TO
  property_count: 39
  slug: emburse-pre-approval-v2-to
- name: ReassignModelV2
  property_count: 7
  slug: emburse-reassign-model-v2
- name: Response
  property_count: 3
  slug: emburse-response
- name: RevokeToken
  property_count: 4
  slug: emburse-revoke-token
- name: _Segment
  property_count: 7
  slug: emburse-segment
- name: APIShippingAddress
  property_count: 10
  slug: emburse-shippingaddress
- name: APITransaction
  property_count: 28
  slug: emburse-transaction
- name: TripReportSummaryHeader
  property_count: 2
  slug: emburse-trip-report-summary-header
- name: VendorAddressData
  property_count: 36
  slug: emburse-vendor-address-data
- name: VoucherInvoiceTO
  property_count: 6
  slug: emburse-voucher-invoice-to
jsonld:
- class_count: 21
  name: Emburse Context
  property_count: 15
  slug: emburse-context
layout: provider
modified: '2026-09-16'
name: Emburse
nav: Providers
network: true
overview: 'Emburse publishes 14 API contracts, indexed on the [APIs.io](https://apis.io/) network as 48 APIs, including Accounts API, Allocation API Controller V 1 API, Allocation API Controller V 2 API, and 45 more. Tagged areas include Expense Management, AP Automation, Corporate Cards, Virtual Cards, and Receipt Capture.


  The Emburse catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Emburse''s developer surface includes changelog, getting-started guide, support, pricing, authentication, documentation, engineering blog, and 34 more developer resources.'
plans:
- name: Emburse Plans Pricing
  plan_count: 7
  slug: emburse-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 5
  name: Emburse Rate Limits
  slug: emburse-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Emburse — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: emburse-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Emburse API Rules
  rule_count: 55
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 20
  slug: emburse-rules
score:
  band: strong
  composite: 56.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 19.5
      score: 32.5
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 51.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.28
  coverage:
    artifact_dirs: 33
    catalog_earned: 70.5
    catalog_earned_first_party: 0.0
    catalog_gap: 44.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 70.2
    developer_ergonomics: 41.3
    discoverability: 92.9
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 89.1
      derived: 0
      marker_coverage: 0.0
      total: 46
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 32.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/emburse/emburse-2026-06-20T180630.png
security:
- kind: authentication
  name: Emburse Authentication
  slug: emburse-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Emburse Domain Security
  slug: emburse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Emburse Vulnerability Disclosure
  slug: emburse-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: get-accounts
  slug: emburse-get-accounts
  url: https://artifacts.apis.io/emburse/skills/emburse-get-accounts.md
- name: get-pre-approval
  slug: emburse-get-preapproval
  url: https://artifacts.apis.io/emburse/skills/emburse-get-preapproval.md
slug: emburse
tags:
- Expense Management
- AP Automation
- Corporate Cards
- Virtual Cards
- Receipt Capture
- Reimbursement
- Invoice Processing
- Finance
- Fintech
- Ai Apps
- Travel And Expense
- Invoice Management
- Spend Management
- Enterprise Software
- Software-as-a-Service
- Enterprise
- Travel
website: https://www.emburse.com/
---
