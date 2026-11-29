---
access_model:
  confidence: high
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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.6
  scored_at: '2026-11-28'
api_count: 1
apis:
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: The balance entity holds the total funds available in your workspace and can be calculated as the sum of its transactions (cash-in + cash-out). Therefore, you can also interpret Transactions as balanc
  name: Stark Bank Balance API
  slug: stark-bank-balance-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: A boleto is a method you can use to charge your customers or load your Stark Bank account. Here we will teach you how to create and manage boletos. You can also split a Boleto between different receiv
  name: Stark Bank Boleto API
  slug: stark-bank-boleto-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: Honoring the famous Sherlock Holmes, this feature allows your application to investigate updated boleto status according to CIP in less than an hour. Here we will teach you how to create and manage yo
  name: Stark Bank Boleto Holmes API
  slug: stark-bank-boleto-holmes-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: Here we will teach you how to create and manage boleto payments.
  name: Stark Bank Boleto Payment API
  slug: stark-bank-boleto-payment-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: Here we will teach you how to create and manage brcode payments.
  name: Stark Bank Brcode Payment API
  slug: stark-bank-brcode-payment-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: Here we will explain how to manually pay DARFs without bar codes.
  name: Stark Bank Darf Payment API
  slug: stark-bank-darf-payment-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: Deposits represent passive cash-ins received by your account from external transfers or payments. In this section, we will teach you how to manage your Deposits.
  name: Stark Bank Deposit API
  slug: stark-bank-deposit-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: Note:This is a basic Pix QR Code solution for one time payment. For a complete Pix QR Code receivable, check the Invoice resource. When a Dynamic Brcode is paid, a Deposit is created with the tags par
  name: Stark Bank Dynamic Brcode API
  slug: stark-bank-dynamic-brcode-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: Every time a log is created, a corresponding event will be generated and sent to you by webhook, if the appropriate subscription was set. Therefore, the event represents an occurrence in your workspac
  name: Stark Bank Event API
  slug: stark-bank-event-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: When an Event delivery fails, an event attempt will be registered. It carries information meant to help you debug event reception issues.
  name: Stark Bank Event Attempt API
  slug: stark-bank-event-attempt-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: An Institution is used to query institutions registered by the Brazilian Central Bank for Pix and Ted transactions.
  name: Stark Bank Institutions API
  slug: stark-bank-institutions-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: 'The Invoice resource is used to request payments from customers. Your customer can pay it by scanning the Pix QR Code or making a deposit to the indicated account number. You can set custom fields as '
  name: Stark Bank Invoice API
  slug: stark-bank-invoice-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: An Invoice Pull Request is a command sent to the payer's bank to trigger the automatic debit of a previously issued invoice linked to an active Invoice Pull Subscription. It confirms the receiver's in
  name: Stark Bank Invoice Pull Request API
  slug: stark-bank-invoice-pull-request-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: An Invoice Pull Subscription is a recurring payment agreement between a payer and a receiver, authorized through the Pix Automatic infrastructure. Once active, it allows the receiver to periodically t
  name: Stark Bank Invoice Pull Subscription API
  slug: stark-bank-invoice-pull-subscription-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: The Merchant Card resource stores information about cards used in approved purchases. These cards can be used in new purchases without the need to create a new session.
  name: Stark Bank Merchant Card API
  slug: stark-bank-merchant-card-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: Merchant Installments are created for every installment in a purchase. These resources will track its own due payment date and settlement lifecycle.
  name: Stark Bank Merchant Installment API
  slug: stark-bank-merchant-installment-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: The Merchant Purchase resource can be used to charge customers with credit or debit cards. If a card hasn't been used before, a Merchant Session Purchase must be created and approved with that specifi
  name: Stark Bank Merchant Purchase API
  slug: stark-bank-merchant-purchase-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: The Merchant Session resource can be created by a merchant and used by the card holder in order to collect their card data without having to handle it on the merchant's side. The card data can be sent
  name: Stark Bank Merchant Session API
  slug: stark-bank-merchant-session-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: A Payment Preview is used to get information from multiple types of payment to confirm any information before actually paying. If the 'scheduled' parameter is not informed, today will be assumed as th
  name: Stark Bank Payment Preview API
  slug: stark-bank-payment-preview-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: Here we will teach you how to create and manage your payment requests. The payment request is the main element of our approval flow, which can be checked out by logging into our Web Banking. The reque
  name: Stark Bank Payment Request API
  slug: stark-bank-payment-request-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: The Pix keys are saved in the DICT (Diretório de Identificadores de Contas Transacionais), the centralized Pix service managed by Bacen (Brazilian Central Bank) that allows you to search for transacti
  name: Stark Bank Pix Key API
  slug: stark-bank-pix-key-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  conformant_ops: 0
  description: Some of our responses will be signed using our own private key, such as the messages we send by webhook. In order to verify that it was really us that generated the message, you can get our public key
  name: Stark Bank Public Key API
  slug: stark-bank-public-key-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: The Split resource is used to split an Invoice or Boleto between different receivers.
  name: Stark Bank Split API
  slug: stark-bank-split-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: The Split Profile resource is used to configure the behavior of split operations.
  name: Stark Bank Split Profile API
  slug: stark-bank-split-profile-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: You can create a Receiver to an Invoice or Boleto split by using the Split Receiver resource.
  name: Stark Bank Split Receiver API
  slug: stark-bank-split-receiver-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: Here we will explain how to create and manage tax payments, such as ISS and DAS.
  name: Stark Bank Tax Payment API
  slug: stark-bank-tax-payment-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: Since Stark Bank is centralized, we have a private ledger to keep track of all transactions. It's important to understand that every financial operation in Stark Bank generates a transaction that is r
  name: Stark Bank Transaction API
  slug: stark-bank-transaction-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: Transfers are used to send money to any bank account in Brazil using the Ted or Pix systems. Here we will show you how to create and manage them.
  name: Stark Bank Transfer API
  slug: stark-bank-transfer-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: Here we will teach you how to create and manage utility payments, such as electricity and water bills.
  name: Stark Bank Utility Payment API
  slug: stark-bank-utility-payment-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: You can create webhook subscriptions to receive events whenever a new log is created. We send the event by making a POST request to your endpoint URL. The event will be delivered with a digital signat
  name: Stark Bank Webhook API
  slug: stark-bank-webhook-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: Workspaces are bank accounts. They have independent balances, statements, operations and permissions. The only property that is shared between your workspaces is the link they have to your organizatio
  name: Stark Bank Workspace API
  slug: stark-bank-workspace-api
artifact_total: 73
asyncapis:
- description: ''
  name: Stark Bank Events Webhooks
  slug: stark-bank-events-webhooks
collections:
- collection_type: open
  name: Stark Bank Balance API
  slug: open-stark-bank-balance-api
- collection_type: open
  name: Stark Bank Balance Boleto API
  slug: open-stark-bank-boleto-api
- collection_type: open
  name: Stark Bank Balance Boleto Holmes API
  slug: open-stark-bank-boleto-holmes-api
- collection_type: open
  name: Stark Bank Balance Boleto Payment API
  slug: open-stark-bank-boleto-payment-api
- collection_type: open
  name: Stark Bank Balance Brcode Payment API
  slug: open-stark-bank-brcode-payment-api
- collection_type: open
  name: Stark Bank Balance Darf Payment API
  slug: open-stark-bank-darf-payment-api
- collection_type: open
  name: Stark Bank Balance Deposit API
  slug: open-stark-bank-deposit-api
- collection_type: open
  name: Stark Bank Balance Dynamic Brcode API
  slug: open-stark-bank-dynamic-brcode-api
- collection_type: open
  name: Stark Bank Balance Event API
  slug: open-stark-bank-event-api
- collection_type: open
  name: Stark Bank Balance Event Attempt API
  slug: open-stark-bank-event-attempt-api
- collection_type: open
  name: Stark Bank Balance Institutions API
  slug: open-stark-bank-institutions-api
- collection_type: open
  name: Stark Bank Balance Invoice API
  slug: open-stark-bank-invoice-api
- collection_type: open
  name: Stark Bank Balance Invoice Pull Request API
  slug: open-stark-bank-invoice-pull-request-api
- collection_type: open
  name: Stark Bank Balance Invoice Pull Subscription API
  slug: open-stark-bank-invoice-pull-subscription-api
- collection_type: open
  name: Stark Bank Balance Merchant Card API
  slug: open-stark-bank-merchant-card-api
- collection_type: open
  name: Stark Bank Balance Merchant Installment API
  slug: open-stark-bank-merchant-installment-api
- collection_type: open
  name: Stark Bank Balance Merchant Purchase API
  slug: open-stark-bank-merchant-purchase-api
- collection_type: open
  name: Stark Bank Balance Merchant Session API
  slug: open-stark-bank-merchant-session-api
- collection_type: open
  name: Stark Bank Balance Payment Request API
  slug: open-stark-bank-payment-request-api
- collection_type: open
  name: Stark Bank Balance Pix Key API
  slug: open-stark-bank-pix-key-api
- collection_type: open
  name: Stark Bank Balance Public Key API
  slug: open-stark-bank-public-key-api
- collection_type: open
  name: Stark Bank Balance Split API
  slug: open-stark-bank-split-api
- collection_type: open
  name: Stark Bank Balance Split Profile API
  slug: open-stark-bank-split-profile-api
- collection_type: open
  name: Stark Bank Balance Split Receiver API
  slug: open-stark-bank-split-receiver-api
- collection_type: open
  name: Stark Bank Balance Tax Payment API
  slug: open-stark-bank-tax-payment-api
- collection_type: open
  name: Stark Bank Balance Transaction API
  slug: open-stark-bank-transaction-api
- collection_type: open
  name: Stark Bank Balance Transfer API
  slug: open-stark-bank-transfer-api
- collection_type: open
  name: Stark Bank Balance Utility Payment API
  slug: open-stark-bank-utility-payment-api
- collection_type: open
  name: Stark Bank Balance Webhook API
  slug: open-stark-bank-webhook-api
- collection_type: open
  name: Stark Bank Balance Workspace API
  slug: open-stark-bank-workspace-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.starkbank.com/feed/
- group: commercial
  href: https://artifacts.apis.io/stark-bank/plans/stark-bank-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stark-bank-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/stark-bank/capabilities/stark-bank-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/stark-bank-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/stark-bank/overlays/stark-bank-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/stark-bank-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.starkbank.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.starkbank.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.starkbank.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://docs.starkbank.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.starkbank.com/get-started
- group: company
  title: ''
  type: Blog
  url: https://blog.starkbank.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/starkbank
- group: operate
  title: ''
  type: StatusPage
  url: https://status.starkbank.com
- group: commercial
  title: ''
  type: Pricing
  url: https://starkbank.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://web.starkbank.com
- group: operate
  title: ''
  type: Support
  url: mailto:help@starkbank.com
- group: build
  href: https://artifacts.apis.io/stark-bank/postman/stark-bank-postman.json
  title: ''
  type: Postman
  url: postman/stark-bank-postman.json
- group: agent
  href: https://artifacts.apis.io/stark-bank/llms/stark-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stark-bank-llms.txt
- group: build
  href: https://artifacts.apis.io/stark-bank/packages/stark-bank-packages.yml
  title: ''
  type: Packages
  url: packages/stark-bank-packages.yml
- group: build
  href: https://artifacts.apis.io/stark-bank/packages/stark-bank-packages.yml
  title: ''
  type: SDKs
  url: packages/stark-bank-packages.yml
- group: agent
  href: https://artifacts.apis.io/stark-bank/mcp/stark-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/stark-bank-mcp.yml
- group: agent
  href: https://artifacts.apis.io/stark-bank/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/stark-bank/authentication/stark-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stark-bank-authentication.yml
- group: design
  href: https://artifacts.apis.io/stark-bank/conventions/stark-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stark-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/stark-bank/conventions/stark-bank-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/stark-bank-conventions.yml
- group: start
  href: https://artifacts.apis.io/stark-bank/sandbox/stark-bank-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/stark-bank-sandbox.yml
- group: design
  href: https://artifacts.apis.io/stark-bank/lifecycle/stark-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stark-bank-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/stark-bank/errors/stark-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stark-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stark-bank/data-model/stark-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stark-bank-data-model.yml
- group: design
  href: https://artifacts.apis.io/stark-bank/asyncapi/stark-bank-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/stark-bank-events-webhooks.yml
- group: design
  href: https://artifacts.apis.io/stark-bank/conformance/stark-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stark-bank-conformance.yml
- group: auth
  href: https://artifacts.apis.io/stark-bank/conformance/stark-bank-conformance.yml
  title: ''
  type: Compliance
  url: conformance/stark-bank-conformance.yml
- group: auth
  href: https://artifacts.apis.io/stark-bank/security/stark-bank-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/stark-bank-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/stark-bank/security/stark-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stark-bank-domain-security.yml
created: '2026-07-17'
description: Stark Bank is a regulated Brazilian financial institution (authorized by the Banco Central do Brasil, not a payment service provider) that exposes end-to-end money movement through a single RESTful JSON API. Businesses collect money with Pix Invoices, Pix QR codes, Pix subscriptions, Boletos, card payments and marketplace split receivables, and pay out with Pix/TED Transfers, Boleto, BR Code, utility, tax and DARF payments plus approval-gated Payment Requests. Received funds land directly in the account balance with no wallet or payout step. The v2 OpenAPI 3.1 API (143 operations) authenticates with ECDSA request signing rather than API keys or OAuth, offers a production-identical sandbox, cursor pagination, externalId idempotency and signed webhook events, and ships nine official SDKs (Python, Node, Go, Java, Ruby, PHP, .NET, Elixir, Clojure).
finops:
- has_sources: true
  method: derived
  name: Stark Bank Finops
  primary_unit: card
  service_category: ''
  slug: stark-bank-finops
  template: false
image: https://www.starkbank.com/static/icon.png
layout: provider
modified: '2026-10-06'
name: Stark Bank
nav: Providers
network: true
overview: 'Stark Bank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Balance API, Boleto API, Boleto Holmes API, and 28 more. Tagged areas include Company, Fintech, Banking, Payments, and Pix.


  The Stark Bank catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Stark Bank''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 26 more developer resources.'
plans:
- name: Stark Bank Plans Pricing
  plan_count: 17
  slug: stark-bank-plans-pricing
- name: Stark Bank Price Estimates
  plan_count: 0
  slug: stark-bank-price-estimates
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Stark Bank API Rules
  rule_count: 66
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 3
  slug: stark-bank-rules
score:
  band: strong
  composite: 55.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 20.4
      score: 12.6
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 54.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.04
  coverage:
    artifact_dirs: 33
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 58.2
    developer_ergonomics: 72.0
    discoverability: 73.2
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 55.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 31
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 12.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/stark-bank/stark-bank-2026-08-17T082105.png
security:
- kind: authentication
  name: Stark Bank Authentication
  slug: stark-bank-authentication
  summary_line: digitalSignature · 1 scheme
- kind: domain-security
  name: Stark Bank Domain Security
  slug: stark-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Stark Bank Trust Center
  slug: stark-bank-trust-center
  summary_line: PCI DSS 4.0.1, SOC 2, ISO 27001, Bacen Pix Grade A
skill_count: 4
skills:
- name: Subscribe to and process Stark Bank webhook events
  slug: stark-bank-handle-webhooks
- name: Pay a Pix BR Code or Boleto with Stark Bank
  slug: stark-bank-pay-brcode-boleto
- name: Receive a Pix payment with a Stark Bank Invoice
  slug: stark-bank-receive-pix-invoice
- name: Send money with a Stark Bank Transfer
  slug: stark-bank-send-transfer
slug: stark-bank
tags:
- Company
- Fintech
- Banking
- Payments
- Pix
- Boleto
- Banking as a Service
- Brazil
- Financial Services
website: https://www.starkbank.com
---
