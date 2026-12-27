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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://business.mamopay.com/manage_api/v1
  baseurl_source: declared
  description: The Business Details API from Mamo — 2 operation(s) for business details.
  name: Mamo Business Details API
  phrasing_intents:
  - id: getFinances
    intent: Check my Mamo account balances
    question: What are the current balances across my Mamo business accounts?
  - id: getMe
    intent: Get my business profile info
    question: Which business details does Mamo hold for my company?
  phrasing_ops: 2
  slug: mamo-business-details-api
- baseURL: https://business.mamopay.com/manage_api/v1
  baseurl_source: declared
  description: The Cards API from Mamo — 5 operation(s) for cards.
  name: Mamo Cards API
  phrasing_intents:
  - id: getPartnerCardsIdentifierTransactionsTransactionIdentifier
    intent: Get one partner card transaction
    question: Can I see the full details of a single purchase made on a partner card?
  - id: getPartnerCardsIdentifierTransactions
    intent: List a partner card's transactions
    question: How do I see every purchase made with one partner card?
  - id: getPartnerCardsIdentifier
    intent: Get a partner card's details
    question: What is the status and limit of a specific partner card?
  - id: patchPartnerCardsIdentifier
    intent: Change a partner card's spend limit
    question: Can I raise or lower the amount limit on an active partner card?
  - id: getPartnerCards
    intent: List my partner cards
    question: Which partner cards has my business issued?
  - id: postPartnerCards
    intent: Issue a virtual partner card
    question: How do I issue a virtual card with a spending limit for a booking?
  - id: patchPartnerCardsIdentifierCancel
    intent: Cancel a partner card
    question: How do I stop a partner card from being used for any more transactions?
  phrasing_ops: 7
  slug: mamo-cards-api
- baseURL: https://business.mamopay.com/manage_api/v1
  baseurl_source: declared
  description: The Expenses API from Mamo — 1 operation(s) for expenses.
  name: Mamo Expenses API
  phrasing_intents:
  - id: patchExpensesExpenseid
    intent: Update an expense
    question: Can I change the description or invoice number on an expense?
  phrasing_ops: 1
  slug: mamo-expenses-api
- baseURL: https://business.mamopay.com/manage_api/v1
  baseurl_source: declared
  description: The Getting Started API from Mamo — 1 operation(s) for getting started.
  name: Mamo Getting Started API
  phrasing_intents:
  - id: get
    intent: Run the quick-start check
    question: What is the quickest call to confirm my Mamo API setup works?
  phrasing_ops: 1
  slug: mamo-getting-started-api
- baseURL: https://business.mamopay.com/manage_api/v1
  baseurl_source: declared
  description: The Invoices API from Mamo — 1 operation(s) for invoices.
  name: Mamo Invoices API
  phrasing_intents:
  - id: postInvoices
    intent: Create and email an invoice
    question: How do I send an invoice to a customer by email with Mamo?
  phrasing_ops: 1
  slug: mamo-invoices-api
- baseURL: https://business.mamopay.com/manage_api/v1
  baseurl_source: declared
  description: The Payment Links API from Mamo — 2 operation(s) for payment links.
  name: Mamo Payment Links API
  phrasing_intents:
  - id: deleteLinksLinkid
    intent: Delete a payment link
    question: How do I remove a payment link I no longer want customers to use?
  - id: getLinksLinkid
    intent: Get a payment link's details
    question: What are the settings of one specific payment link?
  - id: patchLinksLinkid
    intent: Edit an existing payment link
    question: Can I change the amount or deactivate a payment link I already created?
  - id: getLinks
    intent: List my payment links
    question: Which payment links has my business created?
  - id: postLinks
    intent: Create a payment link
    question: How do I create a link customers can pay me through?
  phrasing_ops: 5
  slug: mamo-payment-links-api
- baseURL: https://business.mamopay.com/manage_api/v1
  baseurl_source: declared
  description: The Payouts API from Mamo — 2 operation(s) for payouts.
  name: Mamo Payouts API
  phrasing_intents:
  - id: getDisbursementsDisbursementid
    intent: Get a disbursement's status
    question: Did a specific payout go through?
  - id: postDisbursements
    intent: Send payouts in bulk
    question: Can I pay out to several recipients in one request?
  phrasing_ops: 2
  slug: mamo-payouts-api
- baseURL: https://business.mamopay.com/manage_api/v1
  baseurl_source: declared
  description: The Receipts API from Mamo — 2 operation(s) for receipts.
  name: Mamo Receipts API
  phrasing_intents:
  - id: getExpensesReceiptsIdentifier
    intent: Get an expense receipt
    question: Can I see the details of one expense receipt?
  - id: getExpensesReceipts
    intent: List expense receipts
    question: Which expense receipts has my business collected?
  phrasing_ops: 2
  slug: mamo-receipts-api
- baseURL: https://business.mamopay.com/manage_api/v1
  baseurl_source: declared
  description: The Recipients API from Mamo — 2 operation(s) for recipients.
  name: Mamo Recipients API
  phrasing_intents:
  - id: deleteAccountsRecipientsRecipientidentifier
    intent: Delete a payout recipient
    question: How do I remove a recipient I no longer pay?
  - id: getAccountsRecipientsRecipientidentifier
    intent: Get a payout recipient
    question: What bank details are stored for one of my recipients?
  - id: patchAccountsRecipientsRecipientidentifier
    intent: Update a payout recipient
    question: Can I change the bank account or email on an existing recipient?
  - id: getAccountsRecipients
    intent: List payout recipients
    question: Who are all the recipients saved on my business?
  - id: postAccountsRecipients
    intent: Add a payout recipient
    question: How do I add a new person or business I want to pay?
  phrasing_ops: 5
  slug: mamo-recipients-api
- baseURL: https://business.mamopay.com/manage_api/v1
  baseurl_source: declared
  description: The Subscriptions API from Mamo — 6 operation(s) for subscriptions.
  name: Mamo Subscriptions API
  phrasing_intents:
  - id: deleteSubscriptionsSubscriptionidSubscribersSubscriberid
    intent: Unsubscribe a customer from a plan
    question: How do I take one subscriber off a subscription?
  - id: deleteSubscriptionsSubscriptionid
    intent: Cancel a subscription plan
    question: How do I cancel an entire subscription plan I created?
  - id: getSubscriptionsSubscriptionidPayments
    intent: List a subscription's payments
    question: Which payments have been collected on a subscription?
  - id: getSubscriptionsSubscriptionidSubscribers
    intent: List a subscription's subscribers
    question: Who is subscribed to one of my plans?
  - id: patchSubscriptionsSubscriptionidSubscribersSubscriberidChangeCustomerSubscription
    intent: Move a subscriber to another plan
    question: Can I upgrade a subscriber to a different plan without them paying again?
  - id: postSubscriptions
    intent: Create a subscription billing schedule
    question: How do I set up a recurring billing schedule?
  phrasing_ops: 6
  slug: mamo-subscriptions-api
- baseURL: https://business.mamopay.com/manage_api/v1
  baseurl_source: declared
  description: The Transactions API from Mamo — 7 operation(s) for transactions.
  name: Mamo Transactions API
  phrasing_intents:
  - id: getCardsTransactionsTransactionid
    intent: Get a card transaction
    question: Can I see details of one card transaction?
  - id: getCardsTransactions
    intent: List card transactions
    question: Which purchases have been made on my business cards?
  - id: getChargesChargeid
    intent: Get a payment charge
    question: Did a customer's payment succeed?
  - id: getCharges
    intent: List incoming payments
    question: Which payments has my business received?
  - id: postCharges
    intent: Charge a saved card
    question: How do I charge a customer's saved card without them present?
  - id: postChargesChargeidCaptures
    intent: Capture an on-hold payment
    question: How do I collect money from a charge that's on hold?
  - id: postChargesChargeidRefunds
    intent: Refund a payment
    question: How do I give a customer their money back?
  - id: postChargesChargeidReverses
    intent: Release an on-hold payment
    question: How do I release a hold instead of capturing it?
  phrasing_ops: 8
  slug: mamo-transactions-api
- baseURL: https://business.mamopay.com/manage_api/v1
  baseurl_source: declared
  description: The Webhooks API from Mamo — 2 operation(s) for webhooks.
  name: Mamo Webhooks API
  phrasing_intents:
  - id: deleteWebhooksWebhookid
    intent: Delete a webhook
    question: How do I stop receiving payment notifications at an endpoint?
  - id: patchWebhooksWebhookid
    intent: Update a webhook
    question: Can I change the URL or events of a webhook I already registered?
  - id: getWebhooks
    intent: List my webhooks
    question: Which webhook endpoints are registered for my business?
  - id: postWebhooks
    intent: Register a webhook
    question: How do I get notified when a payment or subscription payment status changes?
  phrasing_ops: 4
  slug: mamo-webhooks-api
artifact_total: 47
asyncapis:
- description: Webhook event surface for the Mamo Business API. Merchants register a webhook URL via POST /webhooks with a set of enabled_events; Mamo POSTs a JSON event payload to that URL when the corresponding ev
  name: Mamo Business Webhooks
  slug: mamo-webhooks-asyncapi
collections:
- collection_type: postman
  name: Mamo Business Business Details API
  slug: postman-mamo-business-details-api
- collection_type: postman
  name: Mamo Business Business Details Cards API
  slug: postman-mamo-cards-api
- collection_type: postman
  name: Mamo Business Business Details Expenses API
  slug: postman-mamo-expenses-api
- collection_type: postman
  name: Mamo Business Business Details Getting Started API
  slug: postman-mamo-getting-started-api
- collection_type: postman
  name: Mamo Business Business Details Invoices API
  slug: postman-mamo-invoices-api
- collection_type: postman
  name: Mamo Business Business Details Payment Links API
  slug: postman-mamo-payment-links-api
- collection_type: postman
  name: Mamo Business Business Details Payouts API
  slug: postman-mamo-payouts-api
- collection_type: postman
  name: Mamo Business Business Details Receipts API
  slug: postman-mamo-receipts-api
- collection_type: postman
  name: Mamo Business Business Details Recipients API
  slug: postman-mamo-recipients-api
- collection_type: postman
  name: Mamo Business Business Details Subscriptions API
  slug: postman-mamo-subscriptions-api
- collection_type: postman
  name: Mamo Business Business Details Transactions API
  slug: postman-mamo-transactions-api
- collection_type: postman
  name: Mamo Business Business Details Webhooks API
  slug: postman-mamo-webhooks-api
- collection_type: open
  name: Mamo Business Business Details API
  slug: open-mamo-business-details-api
- collection_type: open
  name: Mamo Business Business Details Cards API
  slug: open-mamo-cards-api
- collection_type: open
  name: Mamo Business Business Details Expenses API
  slug: open-mamo-expenses-api
- collection_type: open
  name: Mamo Business Business Details Getting Started API
  slug: open-mamo-getting-started-api
- collection_type: open
  name: Mamo Business Business Details Invoices API
  slug: open-mamo-invoices-api
- collection_type: open
  name: Mamo Business Business Details Payment Links API
  slug: open-mamo-payment-links-api
- collection_type: open
  name: Mamo Business Business Details Payouts API
  slug: open-mamo-payouts-api
- collection_type: open
  name: Mamo Business Business Details Receipts API
  slug: open-mamo-receipts-api
- collection_type: open
  name: Mamo Business Business Details Recipients API
  slug: open-mamo-recipients-api
- collection_type: open
  name: Mamo Business Business Details Subscriptions API
  slug: open-mamo-subscriptions-api
- collection_type: open
  name: Mamo Business Business Details Transactions API
  slug: open-mamo-transactions-api
- collection_type: open
  name: Mamo Business Business Details Webhooks API
  slug: open-mamo-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/mamo/plans/mamo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mamo-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/mamo/capabilities/mamo-capability-edges.yml
  title: Mamo Business Capability Map
  type: CapabilityMap
  url: capabilities/mamo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mamo/mcp/mamo-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/mamo-mcp.yml
- group: other
  href: https://artifacts.apis.io/mamo/overlays/mamo-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mamo-openapi-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/mamo/overview
- group: auth
  href: https://artifacts.apis.io/mamo/security/mamo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mamo-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.mamopay.com/security
- group: auth
  href: https://artifacts.apis.io/mamo/security/mamo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mamo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mamopay.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mamopay.readme.io/
- group: docs
  title: ''
  type: Documentation
  url: https://mamopay.readme.io/reference/get_
- group: docs
  title: ''
  type: APIReference
  url: https://mamopay.readme.io/reference/get_
- group: start
  title: ''
  type: GettingStarted
  url: https://mamopay.readme.io/reference/get_
- group: auth
  title: ''
  type: Authentication
  url: https://mamopay.readme.io/reference/authentication
- group: operate
  title: ''
  type: ChangeLog
  url: https://mamopay.readme.io/reference/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://mamo.instatus.com/
- group: operate
  title: ''
  type: Support
  url: https://help.mamopay.com/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.mamopay.com/en/collections/7614470-developers
- group: company
  title: ''
  type: Blog
  url: https://mamopay.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://mamopay.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.mamopay.com/onboarding/signup
- group: start
  title: ''
  type: Login
  url: https://dashboard.mamopay.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mamopay.com/legal/terms-business
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mamopay.com/legal/privacy
- group: agent
  href: https://artifacts.apis.io/mamo/llms/mamo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mamo-llms.txt
- group: start
  href: https://artifacts.apis.io/mamo/sandbox/mamo-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mamo-sandbox.yml
- group: design
  href: https://artifacts.apis.io/mamo/lifecycle/mamo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mamo-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/mamo/changelog/mamo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mamo-changelog.yml
- group: agent
  href: https://artifacts.apis.io/mamo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mamopay
- group: auth
  href: https://artifacts.apis.io/mamo/security/mamo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mamo-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.mamopay.com/security
- group: commercial
  href: https://artifacts.apis.io/mamo/terms/mamo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mamo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mamo/privacy/mamo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mamo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mamo/compliance/mamo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mamo-compliance.yml
- group: other
  href: https://artifacts.apis.io/mamo/eligibility/mamo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mamo-eligibility.yml
created: '2026-07-17'
description: Mamo is a UAE-based fintech platform (Mamo Pay / Mamo Business) offering integrated payment solutions for businesses across the Gulf. Its products include hosted payment links and checkout, subscriptions and recurring billing, merchant-initiated charges with saved cards, refunds/captures/holds, invoicing, global payouts and disbursements to recipients, virtual and physical corporate cards with expense management, and partner cards for instant payouts. The Mamo Business API is a REST/JSON API hosted on readme.io that lets merchants automate payment link generation, charges, subscriptions, disbursements, recipients, card transactions, expenses, and webhooks. The platform serves 4,000+ businesses and has processed over AED 12 billion in total payment volume.
finops:
- has_sources: true
  method: derived
  name: Mamo Finops
  primary_unit: subscription
  service_category: ''
  slug: mamo-finops
  template: false
image: https://cdn.prod.website-files.com/62662ec945767b19355b5c00/695f9da901d5bfde3a81193b_Website%20thumbnail2.png
layout: provider
modified: '2026-07-20'
name: Mamo
nav: Providers
network: true
overview: 'Mamo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Business Details API, Cards API, Expenses API, and 9 more. Tagged areas include Company, Payments, Fintech, Payment Links, and Subscription.


  The Mamo catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Mamo''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, support, engineering blog, and 29 more developer resources.'
plans:
- name: Mamo Plans Pricing
  plan_count: 6
  slug: mamo-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Mamo API Rules
  rule_count: 54
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 5
  slug: mamo-rules
score:
  band: strong
  composite: 65.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.78
      facet: regulatory
      mean: 19.5
      score: 44.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.38
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 63.0
    developer_ergonomics: 65.7
    discoverability: 73.2
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 65.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 44.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mamo/mamo-2026-07-25T230010.png
security:
- kind: authentication
  name: Mamo Authentication
  slug: mamo-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Mamo Domain Security
  slug: mamo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mamo Vulnerability Disclosure
  slug: mamo-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Mamo Trust Center
  slug: mamo-trust-center
  summary_line: PCI DSS
skill_count: 3
skills:
- name: Charge a saved card and refund
  slug: mamo-charge-and-refund
  url: https://artifacts.apis.io/mamo/skills/mamo-charge-and-refund.md
- name: Create and track a Mamo payment link
  slug: mamo-create-payment-link
  url: https://artifacts.apis.io/mamo/skills/mamo-create-payment-link.md
- name: Pay out to a recipient
  slug: mamo-payouts
  url: https://artifacts.apis.io/mamo/skills/mamo-payouts.md
slug: mamo
tags:
- Company
- Payments
- Fintech
- Payment Links
- Subscription
- Corporate Cards
- Payouts
- Expense Management
- United Arab Emirates
- Middle East
- MENA
website: https://mamopay.com
---
