---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 38.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: freee Agentic Access
  operation_count: 42
  slug: freee-agentic-access
  summary_line: 42 operations · 18 acting
api_count: 2
apis:
- baseURL: https://api.freee.co.jp/api/1
  baseurl_source: declared
  description: Accounting account items / chart of accounts (勘定科目).
  name: freee Account Items API
  slug: freee-account-items-api
- baseURL: https://api.freee.co.jp/api/1
  baseurl_source: declared
  description: Time clocks (打刻) and work records (勤怠).
  name: freee Attendance API
  slug: freee-attendance-api
- baseURL: https://api.freee.co.jp/api/1
  baseurl_source: declared
  description: freee companies (事業所) the authenticated user can access.
  name: freee Companies API
  slug: freee-companies-api
- baseURL: https://api.freee.co.jp/api/1
  baseurl_source: declared
  description: Accounting deals / transactions (取引) - income and expense records.
  name: freee Deals API
  slug: freee-deals-api
- baseURL: https://api.freee.co.jp/api/1
  baseurl_source: declared
  description: HR employees (従業員).
  name: freee Employees API
  slug: freee-employees-api
- baseURL: https://api.freee.co.jp/api/1
  baseurl_source: declared
  description: Authenticated HR user context.
  name: freee HR Users API
  slug: freee-hr-users-api
- baseURL: https://api.freee.co.jp/api/1
  baseurl_source: declared
  description: Issued invoices and quotations (請求書・見積書).
  name: freee Invoices API
  slug: freee-invoices-api
- baseURL: https://api.freee.co.jp/api/1
  baseurl_source: declared
  description: Journals (仕訳帳), manual journals, and trial-balance reports.
  name: freee Journals API
  slug: freee-journals-api
- baseURL: https://api.freee.co.jp/api/1
  baseurl_source: declared
  description: Trading partners / counterparties (取引先).
  name: freee Partners API
  slug: freee-partners-api
- baseURL: https://api.freee.co.jp/api/1
  baseurl_source: declared
  description: Employee payroll statements (給与明細) and bonuses.
  name: freee Payroll API
  slug: freee-payroll-api
- baseURL: https://api.freee.co.jp/api/1
  baseurl_source: declared
  description: Tax codes (税区分) available to a company.
  name: freee Taxes API
  slug: freee-taxes-api
- baseURL: https://api.freee.co.jp/api/1
  baseurl_source: declared
  description: Wallet transactions / statement lines (明細) and walletables (口座).
  name: freee Wallet Transactions API
  slug: freee-wallet-transactions-api
- baseURL: https://api.freee.co.jp
  baseurl_source: declared
  description: <p>決算書表示名</p>
  name: freee Account groups API
  slug: freee-account-groups-api
- baseURL: https://api.freee.co.jp
  baseurl_source: declared
  description: <p>申請経路</p>
  name: freee Approval flow routes API
  slug: freee-approval-flow-routes-api
- baseURL: https://api.freee.co.jp
  baseurl_source: declared
  description: <p>各種申請</p>
  name: freee Approval requests API
  slug: freee-approval-requests-api
- baseURL: https://api.freee.co.jp
  baseurl_source: declared
  description: <p>連携サービス</p>
  name: freee Banks API
  slug: freee-banks-api
- baseURL: https://api.freee.co.jp
  baseurl_source: declared
  description: <p>経費申請の金額の自動計算</p>
  name: freee Expense application amount calculations API
  slug: freee-expense-application-amount-calculations-api
- baseURL: https://api.freee.co.jp
  baseurl_source: declared
  description: <p>経費精算の外貨</p>
  name: freee Expense application currencies API
  slug: freee-expense-application-currencies-api
- baseURL: https://api.freee.co.jp
  baseurl_source: declared
  description: The Expense application forms API from freee, for expense application forms.
  name: freee Expense application forms API
  slug: freee-expense-application-forms-api
- baseURL: https://api.freee.co.jp
  baseurl_source: declared
  description: <p>経費科目</p>
  name: freee Expense application line templates API
  slug: freee-expense-application-line-templates-api
- baseURL: https://api.freee.co.jp
  baseurl_source: declared
  description: <p>経費精算</p>
  name: freee Expense applications API
  slug: freee-expense-applications-api
- baseURL: https://api.freee.co.jp
  baseurl_source: declared
  description: <p>固定資産台帳</p>
  name: freee Fixed assets API
  slug: freee-fixed-assets-api
- baseURL: https://api.freee.co.jp
  baseurl_source: declared
  description: <p>総勘定元帳</p>
  name: freee General ledgers API
  slug: freee-general-ledgers-api
- baseURL: https://api.freee.co.jp
  baseurl_source: declared
  description: <p>品目</p>
  name: freee Items API
  slug: freee-items-api
- baseURL: https://api.freee.co.jp
  baseurl_source: declared
  description: <p>振替伝票</p>
  name: freee Manual Journals API
  slug: freee-manualjournals-api
- baseURL: https://api.freee.co.jp
  baseurl_source: declared
  description: <p>支払依頼</p>
  name: freee Payment requests API
  slug: freee-payment-requests-api
- baseURL: https://api.freee.co.jp
  baseurl_source: declared
  description: <p>取引（収入・支出）の支払行</p>
  name: freee Payments API
  slug: freee-payments-api
- baseURL: https://api.freee.co.jp
  baseurl_source: declared
  description: <p>購買申請</p>
  name: freee Purchase requests API
  slug: freee-purchase-requests-api
- baseURL: https://api.freee.co.jp
  baseurl_source: declared
  description: <p>見積書</p>
  name: freee Quotations API
  slug: freee-quotations-api
- baseURL: https://api.freee.co.jp
  baseurl_source: declared
  description: <p>ファイルボックス（証憑ファイル）</p>
  name: freee Receipts API
  slug: freee-receipts-api
- baseURL: https://api.freee.co.jp
  baseurl_source: declared
  description: <p>取引（収入・支出）の+更新</p>
  name: freee Renews API
  slug: freee-renews-api
- baseURL: https://api.freee.co.jp
  baseurl_source: declared
  description: <p>部門</p>
  name: freee Sections API
  slug: freee-sections-api
- baseURL: https://api.freee.co.jp
  baseurl_source: declared
  description: <p>セグメントタグ</p>
  name: freee Segment tags API
  slug: freee-segment-tags-api
- baseURL: https://api.freee.co.jp
  baseurl_source: declared
  description: <p>フォーム用選択項目情報</p>
  name: freee Selectables API
  slug: freee-selectables-api
- baseURL: https://api.freee.co.jp
  baseurl_source: declared
  description: <p>メモタグ</p>
  name: freee Tags API
  slug: freee-tags-api
- baseURL: https://api.freee.co.jp
  baseurl_source: declared
  description: <p>取引（振替）</p>
  name: freee Transfers API
  slug: freee-transfers-api
- baseURL: https://api.freee.co.jp
  baseurl_source: declared
  description: <p>試算表</p>
  name: freee Trial balance API
  slug: freee-trial-balance-api
- baseURL: https://api.freee.co.jp
  baseurl_source: declared
  description: <p>自動登録ルール</p>
  name: freee User matchers API
  slug: freee-user-matchers-api
- baseURL: https://api.freee.co.jp
  baseurl_source: declared
  description: <p>ユーザー</p>
  name: freee Users API
  slug: freee-users-api
- baseURL: https://api.freee.co.jp
  baseurl_source: declared
  description: <p>口座明細</p>
  name: freee Wallet txns API
  slug: freee-wallet-txns-api
- baseURL: https://api.freee.co.jp
  baseurl_source: declared
  description: <p>口座</p>
  name: freee Walletables API
  slug: freee-walletables-api
artifact_total: 172
collections:
- collection_type: open
  name: freee API (Accounting and HR/Payroll) Account Items API
  slug: open-freee-account-items-api
- collection_type: open
  name: freee API (Accounting and HR/Payroll) Account Items Attendance API
  slug: open-freee-attendance-api
- collection_type: open
  name: freee API (Accounting and HR/Payroll) Account Items Companies API
  slug: open-freee-companies-api
- collection_type: open
  name: freee API (Accounting and HR/Payroll) Account Items Deals API
  slug: open-freee-deals-api
- collection_type: open
  name: freee API (Accounting and HR/Payroll) Account Items Employees API
  slug: open-freee-employees-api
- collection_type: open
  name: freee API (Accounting and HR/Payroll) Account Items HR Users API
  slug: open-freee-hr-users-api
- collection_type: open
  name: freee API (Accounting and HR/Payroll) Account Items Invoices API
  slug: open-freee-invoices-api
- collection_type: open
  name: freee API (Accounting and HR/Payroll) Account Items Journals API
  slug: open-freee-journals-api
- collection_type: open
  name: freee API (Accounting and HR/Payroll) Account Items Partners API
  slug: open-freee-partners-api
- collection_type: open
  name: freee API (Accounting and HR/) Account Items Payroll API
  slug: open-freee-payroll-api
- collection_type: open
  name: freee API (Accounting and HR/Payroll) Account Items Taxes API
  slug: open-freee-taxes-api
- collection_type: open
  name: freee API (Accounting and HR/Payroll) Account Items Wallet Transactions API
  slug: open-freee-wallet-transactions-api
- collection_type: open
  name: freee API (Accounting and HR/Payroll)
  slug: open-freee
common:
- group: agent
  href: https://artifacts.apis.io/freee/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/freee/packages/freee-packages.yml
  title: ''
  type: SDKs
  url: packages/freee-packages.yml
- group: build
  href: https://artifacts.apis.io/freee/packages/freee-packages.yml
  title: ''
  type: Packages
  url: packages/freee-packages.yml
- group: design
  href: https://artifacts.apis.io/freee/rules/freee-rules.yml
  title: ''
  type: Spectral
  url: rules/freee-rules.yml
- group: design
  href: https://artifacts.apis.io/freee/json-ld/freee-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/freee-context.jsonld
- group: design
  href: https://artifacts.apis.io/freee/vocabulary/freee-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/freee-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/freee/data-model/freee-data-model.yml
  title: ''
  type: DataModel
  url: data-model/freee-data-model.yml
- group: design
  href: https://artifacts.apis.io/freee/errors/freee-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/freee-problem-types.yml
- group: design
  href: https://artifacts.apis.io/freee/conformance/freee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/freee-conformance.yml
- group: agent
  href: https://artifacts.apis.io/freee/well-known/freee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/freee-well-known.yml
- group: other
  href: https://artifacts.apis.io/freee/hosts/freee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freee-hosts.yml
- group: build
  href: https://artifacts.apis.io/freee/integrations/freee-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/freee-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/freee/vendors/freee-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freee-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.freee.co.jp/terms/
- group: operate
  title: ''
  type: Support
  url: https://support.freee.co.jp/hc/ja
- group: operate
  title: ''
  type: StatusPage
  url: https://status.freee.co.jp/
- group: auth
  title: ''
  type: Security
  url: https://www.freee.co.jp/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.freee.co.jp/privacy_policy?referral=helppage
- group: commercial
  title: ''
  type: Pricing
  url: https://www.freee.co.jp/pricing/
- group: start
  title: ''
  type: Login
  url: https://www.freee.co.jp/login/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.freee.co.jp/reference
- group: auth
  href: https://artifacts.apis.io/freee/scopes/freee-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/freee-scopes.yml
- group: company
  title: ''
  type: Blog
  url: https://www.freee.co.jp/blog/
- group: other
  href: https://artifacts.apis.io/freee/capabilities/freee-capability-edges.yml
  title: freee Business Capability Map
  type: CapabilityMap
  url: capabilities/freee-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/freee/agentic-access/freee-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/freee-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/freee/security/freee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freee-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/freee/authentication/freee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/freee-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/freee
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/freeekk
- group: company
  title: ''
  type: Website
  url: https://www.freee.co.jp/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.freee.co.jp/
- group: commercial
  href: https://artifacts.apis.io/freee/plans/freee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/freee-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/freee/rate-limits/freee-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/freee-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/freee/finops/freee-finops.yml
  title: ''
  type: FinOps
  url: finops/freee-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/freee/freee-mcp
coverage:
  checked: '2026-12-09'
  detail: API endpoints require OAuth 2.0 authentication and return 401/403 on unauthenticated requests.
  evidence:
  - status: 401
    url: https://api.freee.co.jp/openapi.json
  reason: auth-required
  state: gated
created: '2026-07-12'
description: freee K.K. (freee株式会社) is a Japanese cloud business-management SaaS company. Its core products are freee Accounting (会計freee) - cloud accounting and bookkeeping - and freee HR & Payroll (人事労務freee) - HR, attendance, and payroll - plus invoicing (freee請求書) and sales management. freee exposes well-documented public REST APIs for both accounting and HR, authenticated with OAuth 2.0 (authorization code). Accounting endpoints live under https://api.freee.co.jp/api/1 and HR / payroll endpoints under https://api.freee.co.jp/hr/api/v1, and freee publishes machine-readable OpenAPI schemas for its platform.
finops:
- has_sources: true
  method: generated
  name: freee Finops
  primary_unit: ''
  service_category: Business Applications
  slug: freee-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/freee.png
json_schemas:
- name: accountGroupCreateParams
  property_count: 4
  slug: freee-account-group-create-params
- name: accountGroupCreateResponse
  property_count: 1
  slug: freee-account-group-create-response
- name: AccountItem
  property_count: 5
  slug: freee-account-item
- name: approvalFlowRouteResponse
  property_count: 1
  slug: freee-approval-flow-route-response
- name: approvalFlowRoutesIndexResponse
  property_count: 1
  slug: freee-approval-flow-routes-index-response
- name: approvalRequestCreateParams
  property_count: 10
  slug: freee-approval-request-create-params
- name: approvalRequestFormIndexResponse
  property_count: 1
  slug: freee-approval-request-form-index-response
- name: approvalRequestFormResponse
  property_count: 1
  slug: freee-approval-request-form-response
- name: approvalRequestResponse
  property_count: 1
  slug: freee-approval-request-response
- name: approvalRequestUpdateParams
  property_count: 8
  slug: freee-approval-request-update-params
- name: approvalRequestsIndexResponse
  property_count: 1
  slug: freee-approval-requests-index-response
- name: bankResponse
  property_count: 1
  slug: freee-bank-response
- name: bank
  property_count: 4
  slug: freee-bank
- name: Company
  property_count: 5
  slug: freee-company
- name: DealCreateParams
  property_count: 6
  slug: freee-deal-create-params
- name: dealResponse
  property_count: 1
  slug: freee-deal-response
- name: Deal
  property_count: 10
  slug: freee-deal
- name: Employee
  property_count: 5
  slug: freee-employee
- name: expenseApplicationActionCreateParams
  property_count: 6
  slug: freee-expense-application-action-create-params
- name: expenseApplicationAmountCalculationCreateParams
  property_count: 4
  slug: freee-expense-application-amount-calculation-create-params
- name: expenseApplicationAmountCalculationResponse
  property_count: 3
  slug: freee-expense-application-amount-calculation-response
- name: expenseApplicationCreateParams
  property_count: 18
  slug: freee-expense-application-create-params
- name: expenseApplicationCurrenciesIndexResponse
  property_count: 1
  slug: freee-expense-application-currencies-index-response
- name: expenseApplicationCurrencyParams
  property_count: 5
  slug: freee-expense-application-currency-params
- name: expense_application_currency
  property_count: 6
  slug: freee-expense-application-currency
- name: expenseApplicationFormParams
  property_count: 21
  slug: freee-expense-application-form-params
- name: expense_application_form
  property_count: 20
  slug: freee-expense-application-form
- name: expenseApplicationLineTemplateParams
  property_count: 13
  slug: freee-expense-application-line-template-params
- name: expenseApplicationLineTemplateResponse
  property_count: 1
  slug: freee-expense-application-line-template-response
- name: expense_application_line_template
  property_count: 13
  slug: freee-expense-application-line-template
- name: expenseApplicationParentApprovableRequestUpdateParams
  property_count: 2
  slug: freee-expense-application-parent-approvable-request-update-params
- name: expenseApplicationResponse
  property_count: 1
  slug: freee-expense-application-response
- name: expenseApplicationUpdateParams
  property_count: 17
  slug: freee-expense-application-update-params
- name: expenseApplicationsIndexResponse
  property_count: 1
  slug: freee-expense-applications-index-response
- name: fixedAssetResponse
  property_count: 4
  slug: freee-fixed-asset-response
- name: generalLedgersResponse
  property_count: 1
  slug: freee-general-ledgers-response
- name: Invoice
  property_count: 7
  slug: freee-invoice
- name: itemParams
  property_count: 5
  slug: freee-item-params
- name: itemResponse
  property_count: 1
  slug: freee-item-response
- name: item
  property_count: 8
  slug: freee-item
- name: journalStatusResponse
  property_count: 1
  slug: freee-journal-status-response
- name: manualJournalCreateParams
  property_count: 7
  slug: freee-manual-journal-create-params
- name: manualJournalResponse
  property_count: 1
  slug: freee-manual-journal-response
- name: manual_journal
  property_count: 8
  slug: freee-manual-journal
- name: manualJournalUpdateParams
  property_count: 6
  slug: freee-manual-journal-update-params
- name: meResponse
  property_count: 1
  slug: freee-me-response
- name: Partner
  property_count: 6
  slug: freee-partner
- name: paymentParams
  property_count: 5
  slug: freee-payment-params
- name: paymentRequestActionCreateParams
  property_count: 6
  slug: freee-payment-request-action-create-params
- name: paymentRequestCreateParams
  property_count: 29
  slug: freee-payment-request-create-params
- name: paymentRequestResponse
  property_count: 1
  slug: freee-payment-request-response
- name: paymentRequestUpdateParams
  property_count: 29
  slug: freee-payment-request-update-params
- name: paymentRequestsIndexResponse
  property_count: 1
  slug: freee-payment-requests-index-response
- name: purchaseRequestCreateParams
  property_count: 17
  slug: freee-purchase-request-create-params
- name: purchaseRequestDetailResponse
  property_count: 1
  slug: freee-purchase-request-detail-response
- name: purchaseRequestFormDetailResponse
  property_count: 4
  slug: freee-purchase-request-form-detail-response
- name: purchaseRequestFormIndexResponse
  property_count: 2
  slug: freee-purchase-request-form-index-response
- name: purchaseRequestPurchaseBudgetResponse
  property_count: 8
  slug: freee-purchase-request-purchase-budget-response
- name: purchaseRequestUpdateParams
  property_count: 13
  slug: freee-purchase-request-update-params
- name: quotationIndexResponse
  property_count: 1
  slug: freee-quotation-index-response
- name: quotationResponse
  property_count: 1
  slug: freee-quotation-response
- name: receipt
  property_count: 11
  slug: freee-receipt
- name: renewCreateParams
  property_count: 4
  slug: freee-renew-create-params
- name: renewUpdateParams
  property_count: 3
  slug: freee-renew-update-params
- name: reportJournalsCostAllocationOption
  property_count: 0
  slug: freee-report-journals-cost-allocation-option
- name: reportJournalsDetailAmountBasis
  property_count: 0
  slug: freee-report-journals-detail-amount-basis
- name: reportJournalsJournal
  property_count: 16
  slug: freee-report-journals-journal
- name: reportJournalsOrderByOption
  property_count: 0
  slug: freee-report-journals-order-by-option
- name: reportJournalsReverseJournalOption
  property_count: 0
  slug: freee-report-journals-reverse-journal-option
- name: sectionParams
  property_count: 7
  slug: freee-section-params
- name: sectionResponse
  property_count: 1
  slug: freee-section-response
- name: section
  property_count: 11
  slug: freee-section
- name: segmentTagParams
  property_count: 6
  slug: freee-segment-tag-params
- name: segmentTagResponse
  property_count: 1
  slug: freee-segment-tag-response
- name: segment_tag
  property_count: 7
  slug: freee-segment-tag
- name: selectablesIndexResponse
  property_count: 2
  slug: freee-selectables-index-response
- name: tagParams
  property_count: 4
  slug: freee-tag-params
- name: tagResponse
  property_count: 1
  slug: freee-tag-response
- name: tag
  property_count: 6
  slug: freee-tag
- name: taxResponse
  property_count: 1
  slug: freee-tax-response
- name: TimeClock
  property_count: 4
  slug: freee-time-clock
- name: transferParams
  property_count: 16
  slug: freee-transfer-params
- name: transferResponse
  property_count: 1
  slug: freee-transfer-response
- name: transfer
  property_count: 23
  slug: freee-transfer
- name: trialBsResponse
  property_count: 3
  slug: freee-trial-bs-response
- name: trialBsThreeYearsResponse
  property_count: 3
  slug: freee-trial-bs-three-years-response
- name: trialCrResponse
  property_count: 3
  slug: freee-trial-cr-response
- name: trialCrThreeYearsResponse
  property_count: 3
  slug: freee-trial-cr-three-years-response
- name: trialPlResponse
  property_count: 3
  slug: freee-trial-pl-response
- name: trialPlThreeYearsResponse
  property_count: 3
  slug: freee-trial-pl-three-years-response
- name: userCapabilityWithConfirm
  property_count: 5
  slug: freee-user-capability-with-confirm
- name: userCapabilityWithSelfOnly
  property_count: 5
  slug: freee-user-capability-with-self-only
- name: userCapabilityWithSync
  property_count: 5
  slug: freee-user-capability-with-sync
- name: userParams
  property_count: 5
  slug: freee-user-params
- name: user
  property_count: 7
  slug: freee-user
- name: walletTxnDealLine
  property_count: 13
  slug: freee-wallet-txn-deal-line
- name: walletTxnReconcileAdjustmentDeal
  property_count: 4
  slug: freee-wallet-txn-reconcile-adjustment-deal
- name: WalletTxn
  property_count: 8
  slug: freee-wallet-txn
- name: walletTxnTransferChargeLine
  property_count: 13
  slug: freee-wallet-txn-transfer-charge-line
- name: walletTxnTransferFromLine
  property_count: 3
  slug: freee-wallet-txn-transfer-from-line
- name: walletTxnTransferToLine
  property_count: 5
  slug: freee-wallet-txn-transfer-to-line
- name: walletableCreateParams
  property_count: 5
  slug: freee-walletable-create-params
- name: walletableCreateResponse
  property_count: 1
  slug: freee-walletable-create-response
- name: walletable
  property_count: 9
  slug: freee-walletable
- name: walletableUpdateParams
  property_count: 2
  slug: freee-walletable-update-params
- name: walletableUpdateResponse
  property_count: 6
  slug: freee-walletable-update-response
jsonld:
- class_count: 120
  name: Freee Context
  property_count: 186
  slug: freee-context
layout: provider
modified: '2026-10-06'
name: freee
nav: Providers
network: true
overview: 'freee publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 41 APIs, including Account Items API, Attendance API, Companies API, and 38 more. Tagged areas include Accounting, Bookkeeping, Human Resources, Payroll, and Invoicing.


  The freee catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  freee''s developer surface includes support, pricing, API reference, engineering blog, authentication, documentation, and 29 more developer resources.'
plans:
- name: freee Plans Pricing
  plan_count: 5
  slug: freee-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: freee Rate Limits
  slug: freee-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: freee API Rules
  rule_count: 62
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 11
  slug: freee-rules
scopes:
- name: freee Scopes
  scope_count: 2
  slug: freee-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 56.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 18.8
      score: 34.6
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 51.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.08
  coverage:
    artifact_dirs: 31
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 80.1
    developer_ergonomics: 44.8
    discoverability: 66.1
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 56.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 90.2
      total: 41
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/freee/freee-2026-07-25T215132.png
security:
- kind: authentication
  name: freee Authentication
  slug: freee-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: freee Domain Security
  slug: freee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: freee-items-create-and-retrieve
  slug: freee-items-create-and-retrieve
  url: https://artifacts.apis.io/freee/skills/freee-items-create-and-retrieve.md
- name: freee-receipts-upload-and-download
  slug: freee-receipts-upload-and-download
  url: https://artifacts.apis.io/freee/skills/freee-receipts-upload-and-download.md
- name: freee-wallet-transactions-create-and-retrieve
  slug: freee-wallet-transactions-create-and-retrieve
  url: https://artifacts.apis.io/freee/skills/freee-wallet-transactions-create-and-retrieve.md
slug: freee
tags:
- Accounting
- Bookkeeping
- Human Resources
- Payroll
- Invoicing
- Finance
- Software-as-a-Service
- Japan
website: https://www.freee.co.jp/
---
