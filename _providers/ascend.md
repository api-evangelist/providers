---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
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
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 49
  human_in_the_loop: 0
  name: Ascend Agentic Access
  operation_count: 86
  slug: ascend-agentic-access
  summary_line: 86 operations · 49 acting
api_count: 1
apis:
- baseURL: https://api.useascend.com
  baseurl_source: declared
  description: The Accounts API from Ascend — 2 operation(s) for accounts.
  name: Ascend Accounts API
  slug: ascend-accounts-api
- baseURL: https://api.useascend.com
  baseurl_source: declared
  description: Represents a file that is associated with a program.
  name: Ascend Attachments API
  slug: ascend-attachments-api
- baseURL: https://api.useascend.com
  baseurl_source: declared
  description: Represents an insurance quote or endorsement to be billed to the insured.
  name: Ascend Billables API
  slug: ascend-billables-api
- baseURL: https://api.useascend.com
  baseurl_source: declared
  description: Represents the cancelation of an insurance quote
  name: Ascend CancelationReturns API
  slug: ascend-cancelationreturns-api
- baseURL: https://api.useascend.com
  baseurl_source: declared
  description: Represents the carriers Ascend supports for quote creation.
  name: Ascend Carriers API
  slug: ascend-carriers-api
- baseURL: https://api.useascend.com
  baseurl_source: declared
  description: Represents the contacts that may be associated with an Insured account.
  name: Ascend Contacts API
  slug: ascend-contacts-api
- baseURL: https://api.useascend.com
  baseurl_source: declared
  description: Represents the coverage types Ascend supports for quote creation.
  name: Ascend CoverageTypes API
  slug: ascend-coveragetypes-api
- baseURL: https://api.useascend.com
  baseurl_source: declared
  description: Estimated financing terms.
  name: Ascend FinanceEstimate API
  slug: ascend-financeestimate-api
- baseURL: https://api.useascend.com
  baseurl_source: declared
  description: An single installment on a installment plan
  name: Ascend Installments API
  slug: ascend-installments-api
- baseURL: https://api.useascend.com
  baseurl_source: declared
  description: Represents the person or business entity that is purchasing the collection of insurance quotes.
  name: Ascend Insureds API
  slug: ascend-insureds-api
- baseURL: https://api.useascend.com
  baseurl_source: declared
  description: Represents records of a transaction between the insured and Ascend.
  name: Ascend Invoices API
  slug: ascend-invoices-api
- baseURL: https://api.useascend.com
  baseurl_source: declared
  description: Loan details for a financed program
  name: Ascend Loans API
  slug: ascend-loans-api
- baseURL: https://api.useascend.com
  baseurl_source: declared
  description: The Organization Account Users API from Ascend — 2 operation(s) for organization account users.
  name: Ascend Organization Account Users API
  slug: ascend-organization-account-users-api
- baseURL: https://api.useascend.com
  baseurl_source: declared
  description: The PaymentProposals API from Ascend — 1 operation(s) for paymentproposals.
  name: Ascend PaymentProposals API
  slug: ascend-paymentproposals-api
- baseURL: https://api.useascend.com
  baseurl_source: declared
  description: Money transfers between accounts triggered after an insured pays a quote.
  name: Ascend Payouts API
  slug: ascend-payouts-api
- baseURL: https://api.useascend.com
  baseurl_source: declared
  description: Represents a premium reducing endorsement for an insurance quote.
  name: Ascend PremiumReducingEndorsements (Beta) API
  slug: ascend-premiumreducingendorsements-beta-api
- baseURL: https://api.useascend.com
  baseurl_source: declared
  description: A collection of insurance quotes pooled to produce 1 checkout link.
  name: Ascend Programs API
  slug: ascend-programs-api
- baseURL: https://api.useascend.com
  baseurl_source: declared
  description: A collection of refunds to the insured.
  name: Ascend Refunds API
  slug: ascend-refunds-api
- baseURL: https://api.useascend.com
  baseurl_source: declared
  description: A collection of returns on one time payments or installment plans.
  name: Ascend Returns API
  slug: ascend-returns-api
- baseURL: https://api.useascend.com
  baseurl_source: declared
  description: Represent users that manage programs. They can be analysts, producers, support & admins.
  name: Ascend Users API
  slug: ascend-users-api
- baseURL: https://api.useascend.com
  baseurl_source: declared
  description: The Wholesalers API from Ascend — 1 operation(s) for wholesalers.
  name: Ascend Wholesalers API
  slug: ascend-wholesalers-api
- baseURL: https://api.useascend.com
  baseurl_source: declared
  description: A payment plan broken down over a seriies of regular installments
  name: Ascend Installment Plans API
  slug: ascend-installment-plans-api
- baseURL: https://api.useascend.com
  baseurl_source: declared
  description: Represents records of a transaction between an insured and an agency or MGA.
  name: Ascend One-Time Payments API
  slug: ascend-one-time-payments-api
artifact_total: 78
asyncapis:
- description: ''
  name: Ascend Webhooks
  slug: ascend-webhooks
collections:
- collection_type: open
  name: Ascend API V1 Accounts API
  slug: open-ascend-accounts-api
- collection_type: open
  name: Ascend API V1 Accounts Attachments API
  slug: open-ascend-attachments-api
- collection_type: open
  name: Ascend API V1 Accounts Billables API
  slug: open-ascend-billables-api
- collection_type: open
  name: Ascend API V1 Accounts CancelationReturns API
  slug: open-ascend-cancelationreturns-api
- collection_type: open
  name: Ascend API V1 Accounts Carriers API
  slug: open-ascend-carriers-api
- collection_type: open
  name: Ascend API V1 Accounts Contacts API
  slug: open-ascend-contacts-api
- collection_type: open
  name: Ascend API V1 Accounts CoverageTypes API
  slug: open-ascend-coveragetypes-api
- collection_type: open
  name: Ascend API V1 Accounts FinanceEstimate API
  slug: open-ascend-financeestimate-api
- collection_type: open
  name: Ascend API V1 Accounts InstallmentPlans API
  slug: open-ascend-installmentplans-api
- collection_type: open
  name: Ascend API V1 Accounts Installments API
  slug: open-ascend-installments-api
- collection_type: open
  name: Ascend API V1 Accounts Insureds API
  slug: open-ascend-insureds-api
- collection_type: open
  name: Ascend API V1 Accounts Invoices API
  slug: open-ascend-invoices-api
- collection_type: open
  name: Ascend API V1 Accounts Loans API
  slug: open-ascend-loans-api
- collection_type: open
  name: Ascend API V1 Accounts OneTimePayments API
  slug: open-ascend-onetimepayments-api
- collection_type: open
  name: Ascend API V1 Accounts Organization Account Users API
  slug: open-ascend-organization-account-users-api
- collection_type: open
  name: Ascend API V1 Accounts PaymentProposals API
  slug: open-ascend-paymentproposals-api
- collection_type: open
  name: Ascend API V1 Accounts Payouts API
  slug: open-ascend-payouts-api
- collection_type: open
  name: Ascend API V1 Accounts PremiumReducingEndorsements (Beta) API
  slug: open-ascend-premiumreducingendorsements-beta-api
- collection_type: open
  name: Ascend API V1 Accounts Programs API
  slug: open-ascend-programs-api
- collection_type: open
  name: Ascend API V1 Accounts Refunds API
  slug: open-ascend-refunds-api
- collection_type: open
  name: Ascend API V1 Accounts Returns API
  slug: open-ascend-returns-api
- collection_type: open
  name: Ascend API V1 Accounts Users API
  slug: open-ascend-users-api
- collection_type: open
  name: Ascend API V1 Accounts Wholesalers API
  slug: open-ascend-wholesalers-api
common:
- group: design
  href: https://artifacts.apis.io/ascend/rules/ascend-rules.yml
  title: ''
  type: Spectral
  url: rules/ascend-rules.yml
- group: design
  href: https://artifacts.apis.io/ascend/json-ld/ascend-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ascend-context.jsonld
- group: design
  href: https://artifacts.apis.io/ascend/vocabulary/ascend-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ascend-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/ascend/hosts/ascend-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ascend-hosts.yml
- group: build
  href: https://artifacts.apis.io/ascend/integrations/ascend-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ascend-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ascend/vendors/ascend-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ascend-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://useascend.com/blog
- group: other
  href: https://artifacts.apis.io/ascend/capabilities/ascend-capability-edges.yml
  title: Ascend Business Capability Map
  type: CapabilityMap
  url: capabilities/ascend-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/ascend/overlays/ascend-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ascend-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ascend/agentic-access/ascend-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ascend-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ascend/security/ascend-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ascend-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ascend/authentication/ascend-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ascend-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://useascend.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.useascend.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.useascend.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developers.useascend.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.useascend.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.useascend.com/
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.useascend.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.useascend.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://useascend.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://useascend.com/legal/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://useascend.com/legal/security-policy
- group: agent
  href: https://artifacts.apis.io/ascend/llms/ascend-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ascend-llms.txt
- group: design
  href: https://artifacts.apis.io/ascend/asyncapi/ascend-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ascend-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ascend/conventions/ascend-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ascend-conventions.yml
- group: design
  href: https://artifacts.apis.io/ascend/errors/ascend-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ascend-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ascend/data-model/ascend-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ascend-data-model.yml
- group: design
  href: https://artifacts.apis.io/ascend/lifecycle/ascend-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ascend-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/ascend/sandbox/ascend-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ascend-sandbox.yml
- group: design
  href: https://artifacts.apis.io/ascend/conformance/ascend-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ascend-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ascend/conformance/ascend-conformance.yml
  title: ''
  type: Compliance
  url: conformance/ascend-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ascend/mcp/ascend-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ascend-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ascend/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/ascend/security/ascend-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ascend-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/ascend/terms/ascend-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ascend-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ascend/privacy/ascend-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ascend-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ascend/eligibility/ascend-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ascend-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ascend/ai-preferences/ascend-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ascend-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ascend/data-license/ascend-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ascend-data-license.yml
coverage:
  checked: '2026-12-12'
  detail: Developer portal https://developers.useascend.com returns HTTP 429 and API host https://api.useascend.com blocks with 403, preventing access to OpenAPI spec.
  evidence:
  - status: 403
    url: https://api.useascend.com/openapi.json
  - status: 429
    url: https://developers.useascend.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: Ascend is a financial operations platform built for the insurance industry, offering AI-powered accounting automation, payments, and premium financing in a single vertically integrated solution. Its REST API (v1) lets insurance agencies, wholesalers, MGAs, and carriers automate billing and invoicing, premium financing and installment plans, cash application, carrier payables, and direct bill workflows — managing insureds, programs, billables, invoices, loans, payouts, refunds, and one-time payments programmatically, secured with bearer tokens and HMAC-signed webhooks for invoice, payout, and refund events. Trusted by over 4,000 insurance businesses, including over half of the 50 largest brokers.
image: https://www.useascend.com/favicons/icon-512.png
json_schemas:
- name: Account
  property_count: 8
  slug: ascend-account
- name: Attachment
  property_count: 4
  slug: ascend-attachment
- name: Billable
  property_count: 28
  slug: ascend-billable
- name: CancelationReturn
  property_count: 7
  slug: ascend-cancelation-return
- name: FinanceEstimate
  property_count: 7
  slug: ascend-finance-estimate
- name: InstallmentPlan
  property_count: 11
  slug: ascend-installment-plan
- name: Installment
  property_count: 8
  slug: ascend-installment
- name: Insured
  property_count: 13
  slug: ascend-insured
- name: InvoiceItem
  property_count: 2
  slug: ascend-invoice-item
- name: Invoice
  property_count: 20
  slug: ascend-invoice
- name: LoanPayoffEstimate
  property_count: 2
  slug: ascend-loan-payoff-estimate
- name: Loan
  property_count: 11
  slug: ascend-loan
- name: OneTimePayment
  property_count: 18
  slug: ascend-one-time-payment
- name: PaymentMethod
  property_count: 5
  slug: ascend-payment-method
- name: Payout
  property_count: 21
  slug: ascend-payout
- name: PremiumReducingEndorsement
  property_count: 12
  slug: ascend-premium-reducing-endorsement
- name: Program
  property_count: 24
  slug: ascend-program
- name: Refund
  property_count: 9
  slug: ascend-refund
- name: Return
  property_count: 7
  slug: ascend-return
- name: StateAnsiCodes
  property_count: 0
  slug: ascend-state-ansi-codes
- name: User
  property_count: 5
  slug: ascend-user
- name: UserWithArchivedStatus
  property_count: 7
  slug: ascend-user-with-archived-status
jsonld:
- class_count: 25
  name: Ascend Context
  property_count: 137
  slug: ascend-context
layout: provider
modified: '2026-07-18'
name: Ascend
nav: Providers
network: true
overview: 'Ascend publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Accounts API, Attachments API, Billables API, and 20 more. Tagged areas include Company, Fintech, Insurance, Insurtech, and Payments.


  The Ascend catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Ascend''s developer surface includes engineering blog, authentication, documentation, API reference, getting-started guide, support, signup flow, and 33 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Ascend API Rules
  rule_count: 54
  severity_counts:
    error: 46
    hint: 0
    info: 3
    warn: 5
  slug: ascend-rules
score:
  band: strong
  composite: 55.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.31
      facet: regulatory
      mean: 16.6
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.65
  coverage:
    artifact_dirs: 42
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 67.9
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 55.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 32.0
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ascend/ascend-2026-07-25T201401.png
security:
- kind: authentication
  name: Ascend Authentication
  slug: ascend-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Ascend Domain Security
  slug: ascend-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ascend Vulnerability Disclosure
  slug: ascend-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 3
skills:
- name: bill-and-invoice-an-insured
  slug: ascend-bill-and-invoice-an-insured
- name: reconcile-payouts-and-invoices
  slug: ascend-reconcile-payouts
- name: set-up-premium-financing-for-a-program
  slug: ascend-set-up-premium-financing
slug: ascend
tags:
- Company
- Fintech
- Insurance
- Insurtech
- Payments
- Premium Financing
- Billing
- Invoicing
- Embedded Finance
- REST API
- Webhook
website: https://useascend.com/
---
