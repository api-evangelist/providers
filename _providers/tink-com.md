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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 25
  human_in_the_loop: 1
  name: Tink Agentic Access
  operation_count: 63
  slug: tink-com-agentic-access
  summary_line: 63 operations · 25 acting · 1 human-in-the-loop
api_count: 9
apis:
- baseURL: https://api.tink.com
  baseurl_source: declared
  description: User bank accounts and balances.
  name: Tink Accounts API
  slug: tink-com-accounts-api
- baseURL: https://api.tink.com
  baseurl_source: declared
  description: Account ownership verification reports.
  name: Tink AccountVerificationReports API
  slug: tink-com-accountverificationreports-api
- baseURL: https://api.tink.com
  baseurl_source: declared
  description: On-demand balance refresh.
  name: Tink BalanceRefresh API
  slug: tink-com-balancerefresh-api
- baseURL: https://api.tink.com
  baseurl_source: declared
  description: Personal and business budgets.
  name: Tink Budgets API
  slug: tink-com-budgets-api
- baseURL: https://api.tink.com
  baseurl_source: declared
  description: Business account ownership verification reports.
  name: Tink BusinessAccountVerificationReports API
  slug: tink-com-businessaccountverificationreports-api
- baseURL: https://api.tink.com
  baseurl_source: declared
  description: Tink categorisation taxonomy.
  name: Tink Categories API
  slug: tink-com-categories-api
- baseURL: https://api.tink.com
  baseurl_source: declared
  description: Partner-ingested accounts.
  name: Tink ConnectorAccounts API
  slug: tink-com-connectoraccounts-api
- baseURL: https://api.tink.com
  baseurl_source: declared
  description: Partner-ingested transactions.
  name: Tink ConnectorTransactions API
  slug: tink-com-connectortransactions-api
- baseURL: https://api.tink.com
  baseurl_source: declared
  description: Categorised and merchant-enriched transactions.
  name: Tink EnrichedTransactions API
  slug: tink-com-enrichedtransactions-api
- baseURL: https://api.tink.com
  baseurl_source: declared
  description: Expense verification reports.
  name: Tink ExpenseChecks API
  slug: tink-com-expensechecks-api
- baseURL: https://api.tink.com
  baseurl_source: declared
  description: Financial calendar events and reconciliations.
  name: Tink FinancialCalendar API
  slug: tink-com-financialcalendar-api
- baseURL: https://api.tink.com
  baseurl_source: declared
  description: Account holder identities returned by the bank.
  name: Tink Identities API
  slug: tink-com-identities-api
- baseURL: https://api.tink.com
  baseurl_source: declared
  description: Income verification reports.
  name: Tink IncomeChecks API
  slug: tink-com-incomechecks-api
- baseURL: https://api.tink.com
  baseurl_source: declared
  description: Investment accounts and holdings.
  name: Tink Investments API
  slug: tink-com-investments-api
- baseURL: https://api.tink.com
  baseurl_source: declared
  description: Loan accounts.
  name: Tink Loans API
  slug: tink-com-loans-api
- baseURL: https://api.tink.com
  baseurl_source: declared
  description: Recurring payment mandates.
  name: Tink Mandates API
  slug: tink-com-mandates-api
- baseURL: https://api.tink.com
  baseurl_source: declared
  description: Payment initiation, status, cancel, and refund.
  name: Tink Payments API
  slug: tink-com-payments-api
- baseURL: https://api.tink.com
  baseurl_source: declared
  description: Recurring transaction detection and prediction.
  name: Tink RecurringTransactions API
  slug: tink-com-recurringtransactions-api
- baseURL: https://api.tink.com
  baseurl_source: declared
  description: Risk categorisation reports.
  name: Tink RiskCategorisation API
  slug: tink-com-riskcategorisation-api
- baseURL: https://api.tink.com
  baseurl_source: declared
  description: Risk decisioning reports.
  name: Tink RiskInsights API
  slug: tink-com-riskinsights-api
- baseURL: https://api.tink.com
  baseurl_source: declared
  description: User bank transactions.
  name: Tink Transactions API
  slug: tink-com-transactions-api
- baseURL: https://api.tink.com
  baseurl_source: declared
  description: Permanent user lifecycle management.
  name: Tink User API
  slug: tink-com-user-api
- baseURL: https://api.tink.com
  baseurl_source: declared
  description: Token, authorization, and delegated grant endpoints.
  name: Tink O Auth API
  slug: tink-com-oauth-api
- baseURL: https://api.tink.com
  baseurl_source: declared
  description: Cash flow summaries.
  name: Tink Cash Flow API
  slug: tink-com-cash-flow-api
- baseURL: https://api.tink.com
  baseurl_source: declared
  description: Webhook endpoint management.
  name: Tink Webhook Endpoints API
  slug: tink-com-webhook-endpoints-api
arazzos:
- description: List a user's accounts, read the balances of a chosen account, then list its transactions.
  name: Tink Account And Transactions Overview
  slug: tink-com-account-transactions-overview-workflow
- description: Create a Tink Link session pre-loaded with identity, then retrieve the resulting Account Check report as JSON and PDF.
  name: Tink Account Check Verification And Report Retrieval
  slug: tink-com-account-verification-report-workflow
- description: Trigger an on-demand balance refresh for a credentials object, then poll until it finishes, then read fresh balances.
  name: Tink Trigger A Balance Refresh And Poll It
  slug: tink-com-balance-refresh-poll-workflow
- description: Initiate a Pay by Bank payment, then poll the payment until it reaches a terminal status.
  name: Tink Initiate A Payment And Poll Its Status
  slug: tink-com-initiate-payment-poll-status-workflow
- description: Create a recurring payment mandate for a user, then read it back to confirm it is active.
  name: Tink Create A Payment Mandate And Confirm It
  slug: tink-com-mandate-setup-workflow
- description: Confirm a payment is executed, initiate a refund, then poll the refund until it reaches a terminal status.
  name: Tink Refund An Executed Payment And Poll The Refund
  slug: tink-com-payment-refund-poll-workflow
- description: List a user's provider consents and credentials, then delete the credentials object to revoke the underlying bank consent.
  name: Tink Review And Revoke A Bank Consent
  slug: tink-com-provider-consent-cleanup-workflow
- description: Read a user's confirmed recurring transactions and category taxonomy, create a business budget around them, then read the budget's progress.
  name: Tink Build A Budget From Recurring Spend
  slug: tink-com-recurring-spend-budget-workflow
- description: Create a permanent Tink user, delegate bank authorization, exchange the code for a user token, and list their accounts.
  name: Tink Onboard A User And Access Their Bank Data
  slug: tink-com-user-data-access-workflow
- description: Register a webhook endpoint for selected event types, read it back to capture its signing secret, then confirm it is enabled in the endpoint list.
  name: Tink Register And Verify A Webhook Endpoint
  slug: tink-com-webhook-endpoint-setup-workflow
artifact_total: 126
collections:
- collection_type: postman
  name: Tink Account Check API
  slug: postman-tink-account-check-api
- collection_type: postman
  name: Tink Connector API
  slug: postman-tink-connector-api
- collection_type: postman
  name: Tink Data API
  slug: postman-tink-data-api
- collection_type: postman
  name: Tink Data Enrichment API
  slug: postman-tink-data-enrichment-api
- collection_type: postman
  name: Tink Money Manager API
  slug: postman-tink-money-manager-api
- collection_type: postman
  name: Tink OAuth and Authorization API
  slug: postman-tink-oauth-api
- collection_type: postman
  name: Tink Payments API
  slug: postman-tink-payments-api
- collection_type: postman
  name: Tink Risk and Reports API
  slug: postman-tink-risk-reports-api
- collection_type: postman
  name: Tink Webhooks API
  slug: postman-tink-webhooks-api
- collection_type: open
  name: Tink Account Check API
  slug: open-tink-account-check-api
- collection_type: open
  name: Tink Account Check Accounts API
  slug: open-tink-com-accounts-api
- collection_type: open
  name: Tink Account Check Accounts AccountVerificationReports API
  slug: open-tink-com-accountverificationreports-api
- collection_type: open
  name: Tink Account Check Accounts BalanceRefresh API
  slug: open-tink-com-balancerefresh-api
- collection_type: open
  name: Tink Account Check Accounts Budgets API
  slug: open-tink-com-budgets-api
- collection_type: open
  name: Tink Account Check Accounts BusinessAccountVerificationReports API
  slug: open-tink-com-businessaccountverificationreports-api
- collection_type: open
  name: Tink Account Check Accounts CashFlow API
  slug: open-tink-com-cashflow-api
- collection_type: open
  name: Tink Account Check Accounts Categories API
  slug: open-tink-com-categories-api
- collection_type: open
  name: Tink Account Check Accounts ConnectorAccounts API
  slug: open-tink-com-connectoraccounts-api
- collection_type: open
  name: Tink Account Check Accounts ConnectorTransactions API
  slug: open-tink-com-connectortransactions-api
- collection_type: open
  name: Tink Account Check Accounts EnrichedTransactions API
  slug: open-tink-com-enrichedtransactions-api
- collection_type: open
  name: Tink Account Check Accounts ExpenseChecks API
  slug: open-tink-com-expensechecks-api
- collection_type: open
  name: Tink Account Check Accounts FinancialCalendar API
  slug: open-tink-com-financialcalendar-api
- collection_type: open
  name: Tink Account Check Accounts Identities API
  slug: open-tink-com-identities-api
- collection_type: open
  name: Tink Account Check Accounts IncomeChecks API
  slug: open-tink-com-incomechecks-api
- collection_type: open
  name: Tink Account Check Accounts Investments API
  slug: open-tink-com-investments-api
- collection_type: open
  name: Tink Account Check Accounts Loans API
  slug: open-tink-com-loans-api
- collection_type: open
  name: Tink Account Check Accounts Mandates API
  slug: open-tink-com-mandates-api
- collection_type: open
  name: Tink Account Check Accounts OAuth API
  slug: open-tink-com-oauth-api
- collection_type: open
  name: Tink Account Check Accounts Payments API
  slug: open-tink-com-payments-api
- collection_type: open
  name: Tink Account Check Accounts RecurringTransactions API
  slug: open-tink-com-recurringtransactions-api
- collection_type: open
  name: Tink Account Check Accounts RiskCategorisation API
  slug: open-tink-com-riskcategorisation-api
- collection_type: open
  name: Tink Account Check Accounts RiskInsights API
  slug: open-tink-com-riskinsights-api
- collection_type: open
  name: Tink Account Check Accounts Transactions API
  slug: open-tink-com-transactions-api
- collection_type: open
  name: Tink Account Check Accounts User API
  slug: open-tink-com-user-api
- collection_type: open
  name: Tink Account Check Accounts WebhookEndpoints API
  slug: open-tink-com-webhookendpoints-api
- collection_type: open
  name: Tink Connector API
  slug: open-tink-connector-api
- collection_type: open
  name: Tink Data API
  slug: open-tink-data-api
- collection_type: open
  name: Tink Data Enrichment API
  slug: open-tink-data-enrichment-api
- collection_type: open
  name: Tink Money Manager API
  slug: open-tink-money-manager-api
- collection_type: open
  name: Tink OAuth and Authorization API
  slug: open-tink-oauth-api
- collection_type: open
  name: Tink Payments API
  slug: open-tink-payments-api
- collection_type: open
  name: Tink Risk and Reports API
  slug: open-tink-risk-reports-api
- collection_type: open
  name: Tink Webhooks API
  slug: open-tink-webhooks-api
common:
- group: design
  href: https://artifacts.apis.io/tink-com/rules/tink-rules.yml
  title: ''
  type: Spectral
  url: rules/tink-rules.yml
- group: design
  href: https://artifacts.apis.io/tink-com/rules/tink-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tink-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tink-com/rules/tink-com-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/tink-com-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/tink-com/data-model/tink-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tink-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/tink-com/conventions/tink-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tink-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/tink-com/conventions/tink-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tink-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tink-com/scopes/tink-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tink-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/tink-com/lifecycle/tink-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tink-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tink-com/errors/tink-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/tink-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/tink-com/errors/tink-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tink-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tink-com/conformance/tink-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tink-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tink-com/llms/tink-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tink-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/tink-com/well-known/tink-com-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tink-com-status-security.txt
- group: agent
  href: https://artifacts.apis.io/tink-com/well-known/tink-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tink-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tink-com/hosts/tink-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tink-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tink-com/vendors/tink-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tink-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/tink-com/packages/tink-com-packages.yml
  title: ''
  type: Packages
  url: packages/tink-com-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.tink.com/press/
- group: start
  title: ''
  type: Login
  url: https://console.tink.com/login
- group: company
  title: ''
  type: Website
  url: https://www.tink.com/
- group: other
  href: https://artifacts.apis.io/tink-com/capabilities/tink-com-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/tink-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tink-com/agentic-access/tink-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tink-com-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tink-com/security/tink-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tink-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tink-com/security/tink-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tink-com-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tink-com/authentication/tink-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tink-com-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/tink/overview
- group: design
  href: https://artifacts.apis.io/tink-com/arazzo/tink-com-account-transactions-overview-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/tink-com-account-transactions-overview-workflow.yml
- group: design
  href: https://artifacts.apis.io/tink-com/arazzo/tink-com-account-verification-report-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/tink-com-account-verification-report-workflow.yml
- group: design
  href: https://artifacts.apis.io/tink-com/arazzo/tink-com-balance-refresh-poll-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/tink-com-balance-refresh-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/tink-com/arazzo/tink-com-initiate-payment-poll-status-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/tink-com-initiate-payment-poll-status-workflow.yml
- group: design
  href: https://artifacts.apis.io/tink-com/arazzo/tink-com-mandate-setup-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/tink-com-mandate-setup-workflow.yml
- group: design
  href: https://artifacts.apis.io/tink-com/arazzo/tink-com-payment-refund-poll-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/tink-com-payment-refund-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/tink-com/arazzo/tink-com-provider-consent-cleanup-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/tink-com-provider-consent-cleanup-workflow.yml
- group: design
  href: https://artifacts.apis.io/tink-com/arazzo/tink-com-recurring-spend-budget-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/tink-com-recurring-spend-budget-workflow.yml
- group: design
  href: https://artifacts.apis.io/tink-com/arazzo/tink-com-user-data-access-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/tink-com-user-data-access-workflow.yml
- group: design
  href: https://artifacts.apis.io/tink-com/arazzo/tink-com-webhook-endpoint-setup-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/tink-com-webhook-endpoint-setup-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://tink.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tink.com/
- group: start
  title: ''
  type: Console
  url: https://console.tink.com/
- group: start
  title: ''
  type: Signup
  url: https://tink.com/contact-sales/
- group: commercial
  title: ''
  type: Pricing
  url: https://tink.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tink.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.tink.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://tink.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tink.com/terms-and-conditions/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tink.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tink.com/resources/getting-started/set-up-your-account
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tink-ab
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tink-ab/
- group: build
  title: ''
  type: Postman
  url: https://github.com/tink-ab/tink-postman
- group: build
  title: ''
  type: Postman
  url: https://github.com/tink-ab/tink-postman-us
- group: build
  title: ''
  type: SDKs
  url: https://github.com/tink-ab/tink-link-android
- group: build
  title: ''
  type: SDKs
  url: https://github.com/tink-ab/tink-link-ios
- group: build
  title: ''
  type: SDKs
  url: https://github.com/tink-ab/tink-money-manager-android
- group: build
  title: ''
  type: SDKs
  url: https://github.com/tink-ab/tink-money-manager-ios
- group: build
  title: ''
  type: Tools
  url: https://github.com/tink-ab/terraform-provider-buildkite
- group: design
  href: https://artifacts.apis.io/tink-com/rules/tink-rules.yml
  title: ''
  type: SpectralRules
  url: rules/tink-rules.yml
- group: design
  href: https://artifacts.apis.io/tink-com/vocabulary/tink-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tink-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tink-com/json-ld/tink-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tink-com-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/tink-com/plans/tink-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tink-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tink-com/rate-limits/tink-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tink-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tink-com/finops/tink-com-finops.yml
  title: ''
  type: FinOps
  url: finops/tink-com-finops.yml
- group: commercial
  href: https://artifacts.apis.io/tink-com/terms/tink-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tink-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tink-com/eligibility/tink-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tink-com-eligibility.yml
created: '2026-05-25'
description: Tink, a Visa solution acquired in 2022, is a European Open Banking platform with 6,000+ bank connections across Europe and a US Pay by Bank stack. Tink exposes a single API for PSD2-aggregated bank data (Accounts, Transactions, Balances, Identities, Investments, Loans), value-added risk reports (Account Check, Business Account Check, Income Check, Expense Check, Risk Insights, Risk Categorisation), Money Manager BFM, Data Enrichment, and PSD2 Payment Initiation Services (Pay by Bank, Auto Payments, Variable Recurring Payments, Mandates, Refunds, Payouts). Authentication is OAuth 2.0 with delegated user consent through the Tink Link hosted flow.
examples:
- key_count: 7
  name: Tink Account Verification Report Example
  slug: tink-account-verification-report-example
- key_count: 11
  name: Tink Payment Example
  slug: tink-payment-example
- key_count: 9
  name: Tink Transaction Example
  slug: tink-transaction-example
features:
- description: PSD2 and non-PSD2 connectivity across the Nordics, UK, DACH, Benelux, France, Iberia, Italy, Ireland, and Poland.
  name: 6,000+ Bank Connections
- description: Single API for one-off payments, Variable Recurring Payments, Auto Payments, payouts, refunds, and mandates.
  name: PSD2 Payment Initiation
- description: Verified account ownership for individuals and businesses with optional identity match (name, DOB, address).
  name: Account Check and Business Account Check
- description: Lender-grade affordability and risk-decisioning reports built on aggregated bank data.
  name: Risk Insights and Risk Categorisation
- description: Verified income streams and categorised expenses for underwriting and KYC.
  name: Income Check and Expense Check
- description: Cash-flow summaries, budgets, financial calendar, and reconciliations for SMB and personal apps.
  name: Money Manager
- description: Tink categorisation taxonomy, merchant identification, and recurring-transaction detection and prediction.
  name: Data Enrichment
- description: Push partner-collected data into the Tink platform for downstream enrichment and reporting.
  name: Connector API
- description: Hosted bank-consent UX handling SCA and bank app-to-app redirects on mobile.
  name: Tink Link
- description: Asynchronous notifications for report completion, payment and refund status, and credentials updates.
  name: Webhooks
- description: Single PSD2 licensed integration removes the need for customers to obtain their own PSD2 authorisation.
  name: SOC 2 Type II and PSD2 Licence
finops:
- has_sources: true
  method: derived
  name: Tink Finops
  primary_unit: ''
  service_category: ''
  slug: tink-com-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tink-com.png
integrations:
- description: Tink is a Visa solution following the 2022 acquisition; integrates with Visa's payment and risk products.
  name: Visa
- description: Pay by Bank rails for Adyen merchants.
  name: Adyen
- description: Open Banking data and payments connectivity for Revolut.
  name: Revolut
- description: Risk decisioning powered by Tink for the European consumer lender.
  name: Younited
- description: Account aggregation and risk reports for the Nordic digital bank.
  name: Bank Norwegian
- description: Payment Initiation Services for the Nordic communications and logistics group.
  name: PostNord Strålfors
json_schemas:
- name: Tink Account Verification Report
  property_count: 7
  slug: tink-account-verification-report
- name: Tink Payment
  property_count: 11
  slug: tink-payment
- name: Tink Transaction
  property_count: 9
  slug: tink-transaction
jsonld:
- class_count: 52
  name: Tink Com Context
  property_count: 0
  slug: tink-com-context
layout: provider
modified: '2026-05-25'
name: Tink
nav: Providers
network: true
overview: 'Tink publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Accounts API, AccountVerificationReports API, BalanceRefresh API, and 22 more. Tagged areas include Open Banking, PSD2, Payment Initiation, Account Aggregation, and Risk Decisioning.


  The Tink catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Tink''s developer surface includes authentication, developer portal, documentation, developer console, signup flow, pricing, changelog, and 57 more developer resources.'
plans:
- name: Tink Plans Pricing
  plan_count: 2
  slug: tink-com-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: Tink Rate Limits
  slug: tink-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Tink — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: tink-com-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Tink API Rules
  rule_count: 15
  severity_counts:
    error: 11
    hint: 0
    info: 2
    warn: 2
  slug: tink-com-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Tink — tink rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 3
  slug: tink-rules
scopes:
- name: Tink Scopes
  scope_count: 6
  slug: tink-com-scopes
  summary_line: 6 scopes
score:
  band: strong
  composite: 63.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.61
      facet: regulatory
      mean: 20.4
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.4
  coverage:
    artifact_dirs: 41
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 75.6
    developer_ergonomics: 71.4
    discoverability: 91.1
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 63.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 25
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 37.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tink-com/tink-com-2026-06-20T195409.png
security:
- kind: authentication
  name: Tink Authentication
  slug: tink-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tink Domain Security
  slug: tink-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tink Vulnerability Disclosure
  slug: tink-com-vulnerability-disclosure
  summary_line: security.txt
slug: tink-com
solutions:
- description: Aggregation, money management, and PIS for retail and business banking platforms.
  name: Banking
- description: Income, expense, risk, and account verification for credit underwriting.
  name: Lending
- description: Pay by Bank, VRP, mandates, refunds, and payouts for ecommerce, billers, and PSPs.
  name: Payments
- description: Holdings, loans, and balance aggregation for wealth-management and PFM apps.
  name: Wealth and Investments
- description: Money Manager BFM, business budgets, cash-flow, and Business Account Check for SMB platforms.
  name: SMB
tags:
- Open Banking
- PSD2
- Payment Initiation
- Account Aggregation
- Risk Decisioning
- Pay by Bank
- Finance
- Banking
- Europe
- Visa
- Data Aggregation
use_cases:
- description: Verify bank ownership and identity match in seconds with Account Check.
  name: Onboarding and KYC
- description: Risk Insights, Income Check, and Expense Check inform consumer and SMB lending decisions.
  name: Affordability and Underwriting
- description: Initiate account-to-account payments at checkout with one-off PIS or Auto Payments.
  name: Pay by Bank Checkout
- description: Sweeping Variable Recurring Payments collect recurring charges directly from the customer's bank.
  name: Subscription Billing
- description: Embed Money Manager dashboards in SMB banking and accounting apps.
  name: Business Financial Management
- description: Power personal finance experiences with categorised transactions and recurring detection.
  name: PFM and Personal Banking
- description: Disburse funds back to a verified bank account using PIS payouts.
  name: Payouts
- description: Stitch PSD2 data with partner-collected data via Connector API for a unified view.
  name: Open Finance Composition
website: https://www.tink.com/
---
