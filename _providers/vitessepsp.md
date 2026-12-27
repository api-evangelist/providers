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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 1
  name: Vitesse Agentic Access
  operation_count: 99
  slug: vitessepsp-agentic-access
  summary_line: 99 operations · 35 acting · 1 human-in-the-loop
api_count: 4
apis:
- baseURL: https://api.staging.vitesse.io/v1/recipient
  baseurl_source: declared
  description: Stored Recipient API for Vitesse PSP
  name: Stored Recipient API
  slug: stored-recipient-api
- baseURL: https://api.staging.vitesse.io/v1/webhooks
  baseurl_source: declared
  description: Webhooks API for Vitesse PSP
  name: Webhooks API
  slug: webhooks-api
- baseURL: https://api.staging.vitesse.io/v1/payment-initiation
  baseurl_source: declared
  description: The Account Balances API from Vitesse, for account balances.
  name: Vitesse Account Balances API
  slug: vitessepsp-account-balances-api
- baseURL: https://api.staging.vitesse.io/v1/payment-initiation
  baseurl_source: declared
  description: The Account Movements API from Vitesse, for account movements.
  name: Vitesse Account Movements API
  slug: vitessepsp-account-movements-api
- baseURL: https://api.staging.vitesse.io/v1/payment-initiation
  baseurl_source: declared
  description: The Accounts API from Vitesse, for accounts.
  name: Vitesse Accounts API
  slug: vitessepsp-accounts-api
- baseURL: https://api.staging.vitesse.io/v1/payment-initiation
  baseurl_source: declared
  description: The Cancellationreasons API from Vitesse, for cancellationreasons.
  name: Vitesse Cancellationreasons API
  slug: vitessepsp-cancellationreasons-api
- baseURL: https://api.staging.vitesse.io/v1/payment-initiation
  baseurl_source: declared
  description: The Cheque file copies API from Vitesse, for cheque file copies.
  name: Vitesse Cheque file copies API
  slug: vitessepsp-cheque-file-copies-api
- baseURL: https://api.staging.vitesse.io/v1/payment-initiation
  baseurl_source: declared
  description: The Currencies API from Vitesse, for currencies.
  name: Vitesse Currencies API
  slug: vitessepsp-currencies-api
- baseURL: https://api.staging.vitesse.io/v1/payment-initiation
  baseurl_source: declared
  description: The DeferredTransactionGroups API from Vitesse, for deferredtransactiongroups.
  name: Vitesse Deferred Transaction Groups API
  slug: vitessepsp-deferredtransactiongroups-api
- baseURL: https://api.staging.vitesse.io/v1/payment-initiation
  baseurl_source: declared
  description: The DeferredTransactionRequests API from Vitesse, for deferredtransactionrequests.
  name: Vitesse Deferred Transaction Requests API
  slug: vitessepsp-deferredtransactionrequests-api
- baseURL: https://api.staging.vitesse.io/v1/payment-initiation
  baseurl_source: declared
  description: The Foreign exchange API from Vitesse, for foreign exchange.
  name: Vitesse Foreign exchange API
  slug: vitessepsp-foreign-exchange-api
- baseURL: https://api.staging.vitesse.io/v1/payment-initiation
  baseurl_source: declared
  description: The Immediate Transaction Requests API from Vitesse, for immediate transaction requests.
  name: Vitesse Immediate Transaction Requests API
  slug: vitessepsp-immediate-transaction-requests-api
- baseURL: https://api.staging.vitesse.io/v1/payment-initiation
  baseurl_source: declared
  description: The Merchantaccounts API from Vitesse, for merchantaccounts.
  name: Vitesse Merchantaccounts API
  slug: vitessepsp-merchantaccounts-api
- baseURL: https://api.staging.vitesse.io/v1/payment-initiation
  baseurl_source: declared
  description: The Notifications API from Vitesse, for notifications.
  name: Vitesse Notifications API
  slug: vitessepsp-notifications-api
- baseURL: https://api.staging.vitesse.io/v1/payment-initiation
  baseurl_source: declared
  description: The Paymentrequests API from Vitesse, for paymentrequests.
  name: Vitesse Paymentrequests API
  slug: vitessepsp-paymentrequests-api
- baseURL: https://api.staging.vitesse.io/v1/payment-initiation
  baseurl_source: declared
  description: The Paymentschedulers API from Vitesse, for paymentschedulers.
  name: Vitesse Paymentschedulers API
  slug: vitessepsp-paymentschedulers-api
- baseURL: https://api.staging.vitesse.io/v1/payment-initiation
  baseurl_source: declared
  description: The Payoutdetailsspecifications API from Vitesse, for payoutdetailsspecifications.
  name: Vitesse Payoutdetailsspecifications API
  slug: vitessepsp-payoutdetailsspecifications-api
- baseURL: https://api.staging.vitesse.io/v1/payment-initiation
  baseurl_source: declared
  description: The Programmes API from Vitesse, for programmes.
  name: Vitesse Programmes API
  slug: vitessepsp-programmes-api
- baseURL: https://api.staging.vitesse.io/v1/payment-initiation
  baseurl_source: declared
  description: The Recipient-Details API from Vitesse, for recipient-details.
  name: Vitesse Recipient Details API
  slug: vitessepsp-recipient-details-api
- baseURL: https://api.staging.vitesse.io/v1/payment-initiation
  baseurl_source: declared
  description: The Rules API from Vitesse, for rules.
  name: Vitesse Rules API
  slug: vitessepsp-rules-api
- baseURL: https://api.staging.vitesse.io/v1/payment-initiation
  baseurl_source: declared
  description: The StoredRecipients API from Vitesse, for storedrecipients.
  name: Vitesse Stored Recipients API
  slug: vitessepsp-storedrecipients-api
- baseURL: https://api.staging.vitesse.io/v1/payment-initiation
  baseurl_source: declared
  description: The Transaction Requests API from Vitesse, for transaction requests.
  name: Vitesse Transaction Requests API
  slug: vitessepsp-transaction-requests-api
- baseURL: https://api.staging.vitesse.io/v1/payment-initiation
  baseurl_source: declared
  description: The TransactionKey API from Vitesse, for transactionkey.
  name: Vitesse Transaction Key API
  slug: vitessepsp-transactionkey-api
- baseURL: https://api.staging.vitesse.io/v1/payment-initiation
  baseurl_source: declared
  description: The Voided cheques API from Vitesse, for voided cheques.
  name: Vitesse Voided cheques API
  slug: vitessepsp-voided-cheques-api
- baseURL: https://api.staging.vitesse.io/v1/recipient
  baseurl_source: declared
  description: The Payment Methods API from Vitesse, for payment methods.
  name: Vitesse Payment Methods API
  slug: vitessepsp-payment-methods-api
artifact_total: 58
common:
- group: agent
  href: https://artifacts.apis.io/vitessepsp/agentic-access/vitessepsp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vitessepsp-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vitessepsp/rules/vitessepsp-rules.yml
  title: ''
  type: Spectral
  url: rules/vitessepsp-rules.yml
- group: design
  href: https://artifacts.apis.io/vitessepsp/json-ld/vitessepsp-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vitessepsp-context.jsonld
- group: design
  href: https://artifacts.apis.io/vitessepsp/vocabulary/vitessepsp-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vitessepsp-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vitessepsp/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vitessepsp/data-model/vitessepsp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vitessepsp-data-model.yml
- group: design
  href: https://artifacts.apis.io/vitessepsp/conventions/vitessepsp-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vitessepsp-conventions.yml
- group: design
  href: https://artifacts.apis.io/vitessepsp/conventions/vitessepsp-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vitessepsp-conventions.yml
- group: design
  href: https://artifacts.apis.io/vitessepsp/errors/vitessepsp-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vitessepsp-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vitessepsp/conformance/vitessepsp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vitessepsp-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vitessepsp/llms/vitessepsp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vitessepsp-llms.txt
- group: agent
  href: https://artifacts.apis.io/vitessepsp/well-known/vitessepsp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vitessepsp-well-known.yml
- group: other
  href: https://artifacts.apis.io/vitessepsp/hosts/vitessepsp-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vitessepsp-hosts.yml
- group: other
  href: https://artifacts.apis.io/vitessepsp/vendors/vitessepsp-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vitessepsp-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vitesse.io/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.vitesse.io/hc/en-us/requests/new?ticket_form
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vitesse.io/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.vitesse.io/newsroom
- group: auth
  href: https://artifacts.apis.io/vitessepsp/authentication/vitessepsp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vitessepsp-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vitessepsp/security/vitessepsp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vitessepsp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vitessepsp.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vitessepsp.com/
created: '2026-12-24'
description: Vitesse provides financial infrastructure for the insurance industry, offering treasury, payments, risk‑sharing, and data reconciliation solutions. It serves global carriers, MGAs, TPAs, and partners, with regulated entities in the UK, Netherlands, and US. The platform enables fast, reliable claim payments and centralized control over claim funds, aiming to modernize insurance finance.
image: https://cdn.prod.website-files.com/68b168aacee04dffb6f8d5fa/69713b07802e35e0efc9e7e1_Open%20Graph%20Image.jpg
json_schemas:
- name: AccountBalanceInfo
  property_count: 22
  slug: vitessepsp-account-balance-info
- name: AmendStoredRecipientContract
  property_count: 10
  slug: vitessepsp-amend-stored-recipient-contract
- name: AmendStoredRecipientDetailsContract
  property_count: 8
  slug: vitessepsp-amend-stored-recipient-details-contract
- name: CreatePaymentRequestResponse
  property_count: 36
  slug: vitessepsp-create-payment-request-response
- name: CreateWebhookSubscriptionResponse
  property_count: 6
  slug: vitessepsp-create-webhook-subscription-response
- name: DeferredTransactionModel
  property_count: 21
  slug: vitessepsp-deferred-transaction-model
- name: ExternalRuleFieldData
  property_count: 9
  slug: vitessepsp-external-rule-field-data
- name: ExternalTransactionRequest
  property_count: 26
  slug: vitessepsp-external-transaction-request
- name: ExternalTransaction
  property_count: 36
  slug: vitessepsp-external-transaction
- name: ListStoredRecipientsResponse
  property_count: 4
  slug: vitessepsp-list-stored-recipients-response
- name: ListWebhookEventsResponse
  property_count: 3
  slug: vitessepsp-list-webhook-events-response
- name: ListWebhookSubscriptionsResponse
  property_count: 3
  slug: vitessepsp-list-webhook-subscriptions-response
- name: PaymentRequestWriteContract
  property_count: 22
  slug: vitessepsp-payment-request-write-contract
- name: RetrieveMerchantAccountResponse
  property_count: 16
  slug: vitessepsp-retrieve-merchant-account-response
- name: RetrievePaymentRequestByIdResponse
  property_count: 34
  slug: vitessepsp-retrieve-payment-request-by-id-response
- name: RetrieveProgrammeByIdResponse
  property_count: 14
  slug: vitessepsp-retrieve-programme-by-id-response
- name: SearchStoredRecipientsResponse
  property_count: 4
  slug: vitessepsp-search-stored-recipients-response
- name: StoredRecipientContract
  property_count: 14
  slug: vitessepsp-stored-recipient-contract
- name: StoredRecipient
  property_count: 16
  slug: vitessepsp-stored-recipient
- name: StoredRecipientWithIdContract
  property_count: 19
  slug: vitessepsp-stored-recipient-with-id-contract
- name: ValidateRecipientDetailsBody
  property_count: 6
  slug: vitessepsp-validate-recipient-details-body
- name: WebhookAuthContract
  property_count: 4
  slug: vitessepsp-webhook-auth-contract
- name: WebhookSubscriptionContract
  property_count: 3
  slug: vitessepsp-webhook-subscription-contract
- name: WebhookSubscriptionWithAuthContract
  property_count: 4
  slug: vitessepsp-webhook-subscription-with-auth-contract
jsonld:
- class_count: 120
  name: Vitessepsp Context
  property_count: 277
  slug: vitessepsp-context
layout: provider
modified: '2026-12-24'
name: Vitesse
nav: Providers
network: true
overview: 'Vitesse publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Stored Recipient API, Webhooks API, Account Balances API, and 22 more. Tagged areas include Company, Finance, Insurance, Payments, and Treasury.


  The Vitesse catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vitesse''s developer surface includes support, authentication, documentation, and 19 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Vitesse API Rules
  rule_count: 47
  severity_counts:
    error: 35
    hint: 0
    info: 6
    warn: 6
  slug: vitessepsp-rules
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 16.6
      score: 20.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.99
  coverage:
    artifact_dirs: 22
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 78.1
    developer_ergonomics: 27.3
    discoverability: 80.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 25
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 20.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Vitesse Authentication
  slug: vitessepsp-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Vitesse Domain Security
  slug: vitessepsp-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: vitessepsp-create-and-process-payment-request
  slug: vitessepsp-create-and-process-payment-request
  url: https://artifacts.apis.io/vitessepsp/skills/vitessepsp-create-and-process-payment-request.md
- name: vitessepsp-create-and-retrieve-webhook
  slug: vitessepsp-create-and-retrieve-webhook
  url: https://artifacts.apis.io/vitessepsp/skills/vitessepsp-create-and-retrieve-webhook.md
- name: vitessepsp-deferred-transaction-workflow
  slug: vitessepsp-deferred-transaction-workflow
  url: https://artifacts.apis.io/vitessepsp/skills/vitessepsp-deferred-transaction-workflow.md
- name: vitessepsp-immediate-transaction-requests
  slug: vitessepsp-immediate-transaction-requests
  url: https://artifacts.apis.io/vitessepsp/skills/vitessepsp-immediate-transaction-requests.md
slug: vitessepsp
tags:
- Company
- Finance
- Insurance
- Payments
- Treasury
website: https://www.vitessepsp.com
---
