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
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Benji Pays Agentic Access
  operation_count: 56
  slug: benjipays-com-agentic-access
  summary_line: 56 operations · 23 acting
api_count: 2
apis:
- baseURL: https://api.benjipays.com
  baseurl_source: declared
  description: Live Xero chart accounts for deposit charges
  name: Benji Pays Accounting Accounts API
  slug: benjipays-com-accounting-accounts-api
- baseURL: https://api.benjipays.com
  baseurl_source: declared
  description: Auto-processing forecast for authenticated organizations
  name: Benji Pays Autoprocessing API
  slug: benjipays-com-autoprocessing-api
- baseURL: https://api.benjipays.com
  baseurl_source: declared
  description: Finalized billing data for invoicing (locked/completed months only)
  name: Benji Pays Billing API
  slug: benjipays-com-billing-api
- baseURL: https://api.benjipays.com
  baseurl_source: declared
  description: Accounting customers for authenticated organizations
  name: Benji Pays Customers API
  slug: benjipays-com-customers-api
- baseURL: https://api.benjipays.com
  baseurl_source: declared
  description: Sent emails for authenticated organizations
  name: Benji Pays Emails API
  slug: benjipays-com-emails-api
- baseURL: https://api.benjipays.com
  baseurl_source: declared
  description: Payment gateway discovery for authenticated organizations
  name: Benji Pays Gateways API
  slug: benjipays-com-gateways-api
- baseURL: https://api.benjipays.com
  baseurl_source: declared
  description: Accounting invoices for authenticated organizations
  name: Benji Pays Invoices API
  slug: benjipays-com-invoices-api
- baseURL: https://api.benjipays.com
  baseurl_source: declared
  description: Merchant-internal customer notes, categories, and statuses for authenticated organizations
  name: Benji Pays Notes API
  slug: benjipays-com-notes-api
- baseURL: https://api.benjipays.com
  baseurl_source: declared
  description: Profile (company details) for the authenticated organization
  name: Benji Pays Organization API
  slug: benjipays-com-organization-api
- baseURL: https://api.benjipays.com
  baseurl_source: declared
  description: Organization (end-customer) management under partners
  name: Benji Pays Organizations API
  slug: benjipays-com-organizations-api
- baseURL: https://api.benjipays.com
  baseurl_source: declared
  description: Partner account management (MSPs, accountants, ISOs)
  name: Benji Pays Partners API
  slug: benjipays-com-partners-api
- baseURL: https://api.benjipays.com
  baseurl_source: declared
  description: Unapplied (no-invoice) and applied (invoice-tied) payment links for authenticated organizations
  name: Benji Pays Payment Links API
  slug: benjipays-com-payment-links-api
- baseURL: https://api.benjipays.com
  baseurl_source: declared
  description: Customer payment-method-on-file requests for authenticated organizations
  name: Benji Pays Payment Method Requests API
  slug: benjipays-com-payment-method-requests-api
- baseURL: https://api.benjipays.com
  baseurl_source: declared
  description: Saved payment methods (profiles) for authenticated organizations
  name: Benji Pays Payment Methods API
  slug: benjipays-com-payment-methods-api
- baseURL: https://api.benjipays.com
  baseurl_source: declared
  description: Billing plan management for distributors
  name: Benji Pays Plans API
  slug: benjipays-com-plans-api
- baseURL: https://api.benjipays.com
  baseurl_source: declared
  description: The Settings API from Benji Pays — 1 operation(s) for settings.
  name: Benji Pays Settings API
  slug: benjipays-com-settings-api
- baseURL: https://api.benjipays.com
  baseurl_source: declared
  description: Payment transactions for authenticated organizations
  name: Benji Pays Transactions API
  slug: benjipays-com-transactions-api
- baseURL: https://api.benjipays.com
  baseurl_source: declared
  description: Usage and consumption reporting for billing (real-time calculation)
  name: Benji Pays Usage API
  slug: benjipays-com-usage-api
- baseURL: https://api.benjipays.com
  baseurl_source: declared
  description: Login accounts for authenticated organizations
  name: Benji Pays Users API
  slug: benjipays-com-users-api
- baseURL: https://api.benjipays.com
  baseurl_source: declared
  description: Authentication verification and testing endpoints
  name: Benji Pays Whoami API
  slug: benjipays-com-whoami-api
artifact_total: 65
common:
- group: other
  href: https://artifacts.apis.io/benjipays-com/capabilities/benjipays-com-capability-edges.yml
  title: Benji Pays Business Capability Map
  type: CapabilityMap
  url: capabilities/benjipays-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/benjipays-com/agentic-access/benjipays-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/benjipays-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/benjipays-com/rate-limits/benjipays-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/benjipays-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/benjipays-com/plans/benjipays-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/benjipays-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/benjipays-com/rules/benjipays-com-rules.yml
  title: ''
  type: Spectral
  url: rules/benjipays-com-rules.yml
- group: design
  href: https://artifacts.apis.io/benjipays-com/json-ld/benjipays-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/benjipays-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/benjipays-com/vocabulary/benjipays-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/benjipays-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/benjipays-com/data-model/benjipays-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/benjipays-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/benjipays-com/conventions/benjipays-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/benjipays-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/benjipays-com/conventions/benjipays-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/benjipays-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://benjipays.com/trust/
- group: auth
  href: https://artifacts.apis.io/benjipays-com/authentication/benjipays-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/benjipays-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/benjipays-com/scopes/benjipays-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/benjipays-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/benjipays-com/errors/benjipays-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/benjipays-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/benjipays-com/conformance/benjipays-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/benjipays-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/benjipays-com/llms/benjipays-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/benjipays-com-llms.txt
- group: build
  href: https://artifacts.apis.io/benjipays-com/mcp/benjipays-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/benjipays-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/benjipays-com/mcp/benjipays-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/benjipays-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/benjipays-com/well-known/benjipays-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/benjipays-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/benjipays-com/hosts/benjipays-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/benjipays-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/benjipays-com/vendors/benjipays-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/benjipays-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://benjipays.com/security/
- group: company
  title: ''
  type: Newsroom
  url: https://benjipays.com/category/news/
- group: auth
  href: https://artifacts.apis.io/benjipays-com/security/benjipays-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/benjipays-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/benjipays-com/security/benjipays-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/benjipays-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://benjipays.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.benjipays.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.benjipays.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.benjipays.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.benjipays.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.benjipays.com
- group: company
  title: ''
  type: Blog
  url: https://benjipays.com/category/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://benjipays.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://benjipays.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://benjipays.com/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.benjipays.com/
- group: operate
  title: ''
  type: Roadmap
  url: https://feedback.benjipays.com/roadmap
- group: commercial
  href: https://artifacts.apis.io/benjipays-com/terms/benjipays-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/benjipays-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/benjipays-com/privacy/benjipays-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/benjipays-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/benjipays-com/compliance/benjipays-com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/benjipays-com-compliance.yml
- group: other
  href: https://artifacts.apis.io/benjipays-com/eligibility/benjipays-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/benjipays-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/benjipays-com/ai-preferences/benjipays-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/benjipays-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/benjipays-com/data-license/benjipays-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/benjipays-com-data-license.yml
created: '2026-11-02'
description: Benji Pays connects QuickBooks Online, QuickBooks Desktop, Xero, and Business Central to Benji Payments and other gateways so invoice payments post to your books automatically. Not a general ledger. Benji Pays is invoice-to-cash software that sits between your accounting system and your payment rails, automating collections for managed service providers.
finops:
- has_sources: true
  method: derived
  name: Benji Pays Finops
  primary_unit: ''
  service_category: ''
  slug: benjipays-com-finops
  template: true
image: https://benjipays.com/wp-content/uploads/2026/10/benji-mark-512.png
json_schemas:
- name: BillingResponse
  property_count: 2
  slug: benjipays-com-billing-response
- name: CreateAppliedPaymentLinkResponse
  property_count: 2
  slug: benjipays-com-create-applied-payment-link-response
- name: CreatePartnerResponse
  property_count: 1
  slug: benjipays-com-create-partner-response
- name: CreateTransactionResponse
  property_count: 2
  slug: benjipays-com-create-transaction-response
- name: CreateUnappliedPaymentLinkResponse
  property_count: 2
  slug: benjipays-com-create-unapplied-payment-link-response
- name: CustomerNoteComment
  property_count: 11
  slug: benjipays-com-customer-note-comment
- name: CustomerNote
  property_count: 16
  slug: benjipays-com-customer-note
- name: CustomerNoteSummary
  property_count: 18
  slug: benjipays-com-customer-note-summary
- name: EchoResponse
  property_count: 3
  slug: benjipays-com-echo-response
- name: GetCustomerResponse
  property_count: 1
  slug: benjipays-com-get-customer-response
- name: GetEmailResponse
  property_count: 1
  slug: benjipays-com-get-email-response
- name: GetInvoiceResponse
  property_count: 1
  slug: benjipays-com-get-invoice-response
- name: GetPlanResponse
  property_count: 1
  slug: benjipays-com-get-plan-response
- name: ListAccountingAccountsResponse
  property_count: 2
  slug: benjipays-com-list-accounting-accounts-response
- name: ListAutoprocessingForecastResponse
  property_count: 2
  slug: benjipays-com-list-autoprocessing-forecast-response
- name: ListCustomersResponse
  property_count: 2
  slug: benjipays-com-list-customers-response
- name: ListEmailsResponse
  property_count: 2
  slug: benjipays-com-list-emails-response
- name: ListInvoicesResponse
  property_count: 2
  slug: benjipays-com-list-invoices-response
- name: ListOrganizationGatewayCapabilitiesResponse
  property_count: 2
  slug: benjipays-com-list-organization-gateway-capabilities-response
- name: ListOrganizationGatewaysResponse
  property_count: 1
  slug: benjipays-com-list-organization-gateways-response
- name: ListOrganizationUsersResponse
  property_count: 2
  slug: benjipays-com-list-organization-users-response
- name: ListOrganizationsResponse
  property_count: 2
  slug: benjipays-com-list-organizations-response
- name: ListPaymentMethodRequestsResponse
  property_count: 2
  slug: benjipays-com-list-payment-method-requests-response
- name: ListPlansResponse
  property_count: 2
  slug: benjipays-com-list-plans-response
- name: ListTransactionsResponse
  property_count: 2
  slug: benjipays-com-list-transactions-response
- name: OrganizationProfileResponse
  property_count: 1
  slug: benjipays-com-organization-profile-response
- name: OrganizationSettingsResponse
  property_count: 1
  slug: benjipays-com-organization-settings-response
- name: PaymentMethodRequest
  property_count: 8
  slug: benjipays-com-payment-method-request
- name: PaymentMethodWithMandate
  property_count: 25
  slug: benjipays-com-payment-method-with-mandate
- name: ResendTransactionReceiptResponse
  property_count: 2
  slug: benjipays-com-resend-transaction-receipt-response
- name: RetryChargeAccountingResponse
  property_count: 2
  slug: benjipays-com-retry-charge-accounting-response
- name: UpdateCustomerSettingsBody
  property_count: 3
  slug: benjipays-com-update-customer-settings-body
- name: UsageResponse
  property_count: 2
  slug: benjipays-com-usage-response
- name: WhoamiResponse
  property_count: 7
  slug: benjipays-com-whoami-response
jsonld:
- class_count: 74
  name: Benjipays Com Context
  property_count: 226
  slug: benjipays-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at developer.benjipays.com.
  name: Benji Pays MCP Server
  slug: benjipays-com-mcp-yml
modified: '2026-11-02'
name: Benji Pays
nav: Providers
network: true
overview: 'Benji Pays publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Accounting Accounts API, Autoprocessing API, Billing API, and 17 more. Tagged areas include Payments, Accounting, Integration, QuickBooks, and Xero.


  The Benji Pays catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Benji Pays'' developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 36 more developer resources.'
plans:
- name: Benji Pays Plans Pricing
  plan_count: 4
  slug: benjipays-com-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 2
  name: Benji Pays Rate Limits
  slug: benjipays-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Benji Pays API Rules
  rule_count: 64
  severity_counts:
    error: 46
    hint: 0
    info: 4
    warn: 14
  slug: benjipays-com-rules
scopes:
- name: Benji Pays Scopes
  scope_count: 18
  slug: benjipays-com-scopes
  summary_line: 18 scopes
score:
  band: exemplar
  composite: 66.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 19.5
      score: 35.9
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 62.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.7
  coverage:
    artifact_dirs: 41
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 82.5
    developer_ergonomics: 37.2
    discoverability: 86.7
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 20
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 35.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
security:
- kind: authentication
  name: Benji Pays Authentication
  slug: benjipays-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Benji Pays Domain Security
  slug: benjipays-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Benji Pays Trust Center
  slug: benjipays-com-trust-center
  summary_line: PCI DSS, GDPR
slug: benjipays-com
tags:
- Payments
- Accounting
- Integration
- QuickBooks
- Xero
website: https://benjipays.com/
---
