---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 133
  human_in_the_loop: 2
  name: Cardda Agentic Access
  operation_count: 257
  slug: cardda-agentic-access
  summary_line: 257 operations · 133 acting · 2 human-in-the-loop
api_count: 7
apis:
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: Banking API for Cardda.
  name: Banking API
  slug: banking-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Bank account API from Cardda, for bank account.
  name: Cardda Bank account API
  slug: cardda-bank-account-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Bank API from Cardda, for bank.
  name: Cardda Bank API
  slug: cardda-bank-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Bank device API from Cardda, for bank device.
  name: Cardda Bank device API
  slug: cardda-bank-device-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Bank key API from Cardda, for bank key.
  name: Cardda Bank key API
  slug: cardda-bank-key-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Bank payroll API from Cardda, for bank payroll.
  name: Cardda Bank payroll API
  slug: cardda-bank-payroll-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Bank recipient API from Cardda, for bank recipient.
  name: Cardda Bank recipient API
  slug: cardda-bank-recipient-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Bank transaction API from Cardda, for bank transaction.
  name: Cardda Bank transaction API
  slug: cardda-bank-transaction-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Bill API from Cardda, for bill.
  name: Cardda Bill API
  slug: cardda-bill-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Budget API from Cardda, for budget.
  name: Cardda Budget API
  slug: cardda-budget-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Budget request API from Cardda, for budget request.
  name: Cardda Budget request API
  slug: cardda-budget-request-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Business Partner API from Cardda, for business partner.
  name: Cardda Business Partner API
  slug: cardda-business-partner-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Card issuing request API from Cardda, for card issuing request.
  name: Cardda Card issuing request API
  slug: cardda-card-issuing-request-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Card transaction API from Cardda, for card transaction.
  name: Cardda Card transaction API
  slug: cardda-card-transaction-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Cartola API from Cardda, for cartola.
  name: Cardda Cartola API
  slug: cardda-cartola-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Company API from Cardda, for company.
  name: Cardda Company API
  slug: cardda-company-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Company membership API from Cardda, for company membership.
  name: Cardda Company membership API
  slug: cardda-company-membership-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Company role API from Cardda, for company role.
  name: Cardda Company role API
  slug: cardda-company-role-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Company settings API from Cardda, for company settings.
  name: Cardda Company settings API
  slug: cardda-company-settings-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Convenio API from Cardda, for convenio.
  name: Cardda Convenio API
  slug: cardda-convenio-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Credit Note API from Cardda, for credit note.
  name: Cardda Credit Note API
  slug: cardda-credit-note-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Custom column API from Cardda, for custom column.
  name: Cardda Custom column API
  slug: cardda-custom-column-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Debit Note API from Cardda, for debit note.
  name: Cardda Debit Note API
  slug: cardda-debit-note-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Exchange rate API from Cardda, for exchange rate.
  name: Cardda Exchange rate API
  slug: cardda-exchange-rate-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: Chilean electronic tax documents (DTEs) mirrored from the SII.
  name: Cardda Fiscal Invoice API
  slug: cardda-fiscal-invoice-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Imprest Fund API from Cardda, for imprest fund.
  name: Cardda Imprest Fund API
  slug: cardda-imprest-fund-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Integrations key API from Cardda, for integrations key.
  name: Cardda Integrations key API
  slug: cardda-integrations-key-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Integrations key service API from Cardda, for integrations key service.
  name: Cardda Integrations key service API
  slug: cardda-integrations-key-service-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Invoice API from Cardda, for invoice.
  name: Cardda Invoice API
  slug: cardda-invoice-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Merchant API from Cardda, for merchant.
  name: Cardda Merchant API
  slug: cardda-merchant-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Notification API from Cardda, for notification.
  name: Cardda Notification API
  slug: cardda-notification-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Operation type API from Cardda, for operation type.
  name: Cardda Operation type API
  slug: cardda-operation-type-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Payable API from Cardda, for payable.
  name: Cardda Payable API
  slug: cardda-payable-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Payable Comment API from Cardda, for payable comment.
  name: Cardda Payable Comment API
  slug: cardda-payable-comment-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Payable Transaction API from Cardda, for payable transaction.
  name: Cardda Payable Transaction API
  slug: cardda-payable-transaction-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Payment API from Cardda, for payment.
  name: Cardda Payment API
  slug: cardda-payment-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Permission API from Cardda, for permission.
  name: Cardda Permission API
  slug: cardda-permission-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Purchase Order API from Cardda, for purchase order.
  name: Cardda Purchase Order API
  slug: cardda-purchase-order-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Purchase Order Items API from Cardda, for purchase order items.
  name: Cardda Purchase Order Items API
  slug: cardda-purchase-order-items-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Reconciliation API from Cardda, for reconciliation.
  name: Cardda Reconciliation API
  slug: cardda-reconciliation-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Recurring charge API from Cardda, for recurring charge.
  name: Cardda Recurring charge API
  slug: cardda-recurring-charge-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Refund request API from Cardda, for refund request.
  name: Cardda Refund request API
  slug: cardda-refund-request-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Review API from Cardda, for review.
  name: Cardda Review API
  slug: cardda-review-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Reviewer API from Cardda, for reviewer.
  name: Cardda Reviewer API
  slug: cardda-reviewer-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Rule API from Cardda, for rule.
  name: Cardda Rule API
  slug: cardda-rule-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: SII digital-certificate credentials used to sync and issue DTEs.
  name: Cardda SII Key API
  slug: cardda-sii-key-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Tradable API from Cardda, for tradable.
  name: Cardda Tradable API
  slug: cardda-tradable-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Transaction API from Cardda, for transaction.
  name: Cardda Transaction API
  slug: cardda-transaction-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Transaction label API from Cardda, for transaction label.
  name: Cardda Transaction label API
  slug: cardda-transaction-label-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Transaction rule API from Cardda, for transaction rule.
  name: Cardda Transaction rule API
  slug: cardda-transaction-rule-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The User API from Cardda, for user.
  name: Cardda User API
  slug: cardda-user-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The User settings API from Cardda, for user settings.
  name: Cardda User settings API
  slug: cardda-user-settings-api
- baseURL: https://api.cardda.com
  baseurl_source: declared
  description: The Vendor card API from Cardda, for vendor card.
  name: Cardda Vendor card API
  slug: cardda-vendor-card-api
artifact_total: 70
common:
- group: other
  href: https://artifacts.apis.io/cardda/capabilities/cardda-capability-edges.yml
  title: Cardda Business Capability Map
  type: CapabilityMap
  url: capabilities/cardda-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cardda/agentic-access/cardda-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cardda-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cardda/rate-limits/cardda-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cardda-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/cardda/rules/cardda-rules.yml
  title: ''
  type: Spectral
  url: rules/cardda-rules.yml
- group: design
  href: https://artifacts.apis.io/cardda/json-ld/cardda-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cardda-context.jsonld
- group: design
  href: https://artifacts.apis.io/cardda/vocabulary/cardda-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cardda-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cardda/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cardda/data-model/cardda-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cardda-data-model.yml
- group: operate
  href: https://artifacts.apis.io/cardda/changelog/cardda-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cardda-changelog.yml
- group: design
  href: https://artifacts.apis.io/cardda/conventions/cardda-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cardda-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cardda/authentication/cardda-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cardda-authentication.yml
- group: design
  href: https://artifacts.apis.io/cardda/errors/cardda-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cardda-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/cardda/llms/cardda-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cardda-llms.txt
- group: other
  href: https://artifacts.apis.io/cardda/hosts/cardda-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cardda-hosts.yml
- group: other
  href: https://artifacts.apis.io/cardda/vendors/cardda-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cardda-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cardda.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cardda.com/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://www.cardda.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.cardda.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://blog.cardda.com
- group: docs
  title: ''
  type: APIReference
  url: https://cardda-banking-api.readme.io/reference/listbankaccounts
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cardda.com/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cardda.com/
- group: auth
  href: https://artifacts.apis.io/cardda/security/cardda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cardda-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cardda.com
created: '2026-12-13'
description: 'Cardda is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by y-combinator) and added to the network as a stub for full-pipeline profiling.'
image: https://www.cardda.com/assets/og/cardda.png
json_schemas:
- name: Bank_account
  property_count: 13
  slug: cardda-bank-account
- name: Bank_ids
  property_count: 0
  slug: cardda-bank-ids
- name: Bank_key_create
  property_count: 8
  slug: cardda-bank-key-create
- name: Bank_payroll
  property_count: 20
  slug: cardda-bank-payroll
- name: Bank_transaction_create
  property_count: 15
  slug: cardda-bank-transaction-create
- name: Bank_transaction
  property_count: 25
  slug: cardda-bank-transaction
jsonld:
- class_count: 98
  name: Cardda Context
  property_count: 471
  slug: cardda-context
layout: provider
modified: '2026-12-13'
name: Cardda
nav: Providers
network: true
overview: 'Cardda publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 53 APIs, including Banking API, Bank account API, Bank API, and 50 more. Tagged areas include Company.


  The Cardda catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cardda''s developer surface includes changelog, authentication, engineering blog, API reference, getting-started guide, documentation, and 19 more developer resources.'
random_paper: 7
rate_limits:
- limit_count: 1
  name: Cardda Rate Limits
  slug: cardda-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Cardda API Rules
  rule_count: 58
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 15
  slug: cardda-rules
score:
  band: developing
  composite: 51.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 15.1
      score: 21.8
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 46.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.57
  coverage:
    artifact_dirs: 23
    catalog_earned: 63.8
    catalog_earned_first_party: 8.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 17.4
    contract_quality: 78.1
    developer_ergonomics: 43.6
    discoverability: 60.7
    operational_transparency: 33.3
  previous_composite: 51.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 53
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
security:
- kind: authentication
  name: Cardda Authentication
  slug: cardda-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Cardda Domain Security
  slug: cardda-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: cardda-bank-transaction-list-and-view
  slug: cardda-bank-transaction-list-and-view
  url: https://artifacts.apis.io/cardda/skills/cardda-bank-transaction-list-and-view.md
- name: cardda-create-and-list-business-partners
  slug: cardda-create-and-list-business-partners
  url: https://artifacts.apis.io/cardda/skills/cardda-create-and-list-business-partners.md
- name: cardda-create-payable-with-document
  slug: cardda-create-payable-with-document
  url: https://artifacts.apis.io/cardda/skills/cardda-create-payable-with-document.md
- name: cardda-purchase-order-create-and-download-pdf
  slug: cardda-purchase-order-create-and-download-pdf
  url: https://artifacts.apis.io/cardda/skills/cardda-purchase-order-create-and-download-pdf.md
- name: cardda-sync-bank-account-data
  slug: cardda-sync-bank-account-data
  url: https://artifacts.apis.io/cardda/skills/cardda-sync-bank-account-data.md
slug: cardda
tags:
- Company
website: https://cardda.com
---
