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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Routable Agentic Access
  operation_count: 37
  slug: routable-agentic-access
  summary_line: 37 operations · 19 acting
api_count: 1
apis:
- baseURL: https://api.routable.com/v1
  baseurl_source: declared
  description: Vendor and customer companies.
  name: Routable Companies API
  phrasing_intents:
  - id: listCompanies
    intent: List vendor and customer companies
    question: How can I see all vendors and customers we work with?
  - id: createCompany
    intent: Add a vendor or customer company
    question: How do I add a new vendor or customer?
  - id: retrieveCompany
    intent: Look up a company
    question: Where can I see one vendor's or customer's details?
  - id: updateCompany
    intent: Update a company's name or email
    question: How do I change a vendor's email address?
  - id: archiveCompany
    intent: Archive a company
    question: How do I archive a vendor we no longer use?
  - id: unarchiveCompany
    intent: Restore an archived company
    question: How do I bring back a vendor I archived?
  - id: inviteCompany
    intent: Invite a company to add payment info
    question: How do I ask a vendor to enter their own bank details?
  phrasing_ops: 7
  slug: routable-companies-api
- baseURL: https://api.routable.com/v1
  baseurl_source: declared
  description: Contacts associated with companies.
  name: Routable Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List contacts
    question: Who are the contacts at our vendors and customers?
  - id: createContact
    intent: Add a contact to a company
    question: How do I add a person at a vendor to receive notices?
  - id: retrieveContact
    intent: Look up a contact
    question: Where can I see one contact's details?
  - id: updateContact
    intent: Update a contact's details
    question: How do I change a contact's email?
  phrasing_ops: 4
  slug: routable-contacts-api
- baseURL: https://api.routable.com/v1
  baseurl_source: declared
  description: Funding accounts and the Routable Balance.
  name: Routable Funding Sources API
  phrasing_intents:
  - id: listAccounts
    intent: List funding accounts
    question: Which accounts can we pay from?
  - id: retrieveAccount
    intent: Look up a funding account
    question: Where can I see one funding account's details?
  - id: retrieveBalanceAccount
    intent: Check my Routable Balance account
    question: How much is in our Routable Balance?
  - id: depositFunds
    intent: Deposit funds into Routable Balance
    question: How do I top up our Routable Balance?
  phrasing_ops: 4
  slug: routable-funding-sources-api
- baseURL: https://api.routable.com/v1
  baseurl_source: declared
  description: Bills owed to vendors.
  name: Routable Payables API
  phrasing_intents:
  - id: listPayables
    intent: List bills we owe (payables)
    question: How can I see everything we owe vendors?
  - id: createPayable
    intent: Create a payable to pay a vendor
    question: How do I pay a vendor?
  - id: retrievePayable
    intent: Look up a payable
    question: What's the status of a payment to a vendor?
  - id: updatePayable
    intent: Change an existing payable
    question: How do I change the amount on a payable already created?
  - id: cancelPayable
    intent: Cancel a payable
    question: How do I cancel a vendor payment?
  - id: remindPayable
    intent: Send a reminder about a payable
    question: How do I nudge a vendor to accept a payment?
  - id: estimatePayableFees
    intent: Estimate fees on a payable
    question: How much will it cost in fees to send a payable?
  - id: downloadPayableConfirmation
    intent: Download a payment confirmation PDF
    question: How do I get proof of payment for a vendor?
  phrasing_ops: 8
  slug: routable-payables-api
- baseURL: https://api.routable.com/v1
  baseurl_source: declared
  description: Bank, international, and check payment methods.
  name: Routable Payment Methods API
  phrasing_intents:
  - id: listPaymentMethods
    intent: List payment methods
    question: Which bank details do we have on file for companies?
  - id: createPaymentMethod
    intent: Save a payment method for a company
    question: How do I save a vendor's bank account details?
  - id: retrievePaymentMethod
    intent: Look up a payment method
    question: Where can I see one saved payment method?
  - id: updatePaymentMethod
    intent: Change a saved payment method
    question: How do I update a vendor's bank account number?
  - id: validatePaymentMethod
    intent: Check bank details before saving them
    question: Can I check a vendor's bank details are valid before saving?
  phrasing_ops: 5
  slug: routable-payment-methods-api
- baseURL: https://api.routable.com/v1
  baseurl_source: declared
  description: Amounts owed to you by customers.
  name: Routable Receivables API
  phrasing_intents:
  - id: listReceivables
    intent: List money owed to us (receivables)
    question: How can I see what customers owe us?
  - id: createReceivable
    intent: Request payment from a customer
    question: How do I request payment from a customer?
  - id: retrieveReceivable
    intent: Look up a receivable
    question: Has a customer paid a specific request?
  - id: updateReceivable
    intent: Change an existing receivable
    question: How do I change the amount on a payment request?
  - id: cancelReceivable
    intent: Cancel a receivable
    question: How do I cancel a payment request to a customer?
  - id: remindReceivable
    intent: Remind a customer to pay
    question: How do I chase a customer for a late payment?
  phrasing_ops: 6
  slug: routable-receivables-api
- baseURL: https://api.routable.com/v1
  baseurl_source: declared
  description: Webhook events.
  name: Routable Webhooks API
  phrasing_intents:
  - id: listWebhookEvents
    intent: List webhook events
    question: Which webhook events have been sent to us?
  - id: retrieveWebhookEvent
    intent: Look up a webhook event
    question: Where can I see the payload of one webhook event?
  - id: retryWebhookEvent
    intent: Resend a webhook event
    question: How do I resend a webhook we missed?
  phrasing_ops: 3
  slug: routable-webhooks-api
artifact_total: 22
collections:
- collection_type: open
  name: Routable Companies API
  slug: open-routable-companies-api
- collection_type: open
  name: Routable Companies Contacts API
  slug: open-routable-contacts-api
- collection_type: open
  name: Routable Companies Funding Sources API
  slug: open-routable-funding-sources-api
- collection_type: open
  name: Routable Companies Payables API
  slug: open-routable-payables-api
- collection_type: open
  name: Routable Companies Payment Methods API
  slug: open-routable-payment-methods-api
- collection_type: open
  name: Routable Companies Receivables API
  slug: open-routable-receivables-api
- collection_type: open
  name: Routable Companies Webhooks API
  slug: open-routable-webhooks-api
- collection_type: open
  name: Routable API
  slug: open-routable
common:
- group: company
  title: ''
  type: Blog
  url: https://www.routable.com/resources/category/articles/
- group: other
  href: https://artifacts.apis.io/routable/capabilities/routable-capability-edges.yml
  title: Routable Business Capability Map
  type: CapabilityMap
  url: capabilities/routable-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/routable/agentic-access/routable-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/routable-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/routable/security/routable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/routable-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/routable/authentication/routable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/routable-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/routablehq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/routable
- group: company
  title: ''
  type: Website
  url: https://www.routable.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.routable.com/docs
- group: commercial
  href: https://artifacts.apis.io/routable/plans/routable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/routable-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/routable/rate-limits/routable-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/routable-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/routable/finops/routable-finops.yml
  title: ''
  type: FinOps
  url: finops/routable-finops.yml
created: '2026-06-21'
description: Routable is a B2B payments platform automating accounts payable and accounts receivable, mass payouts, and vendor management. Its API-first REST API lets teams onboard vendors and customers, collect payment and tax information, create payables and receivables, and move money via ACH, SWIFT, and check to more than 200 countries, with webhook events for end-to-end automation.
finops:
- has_sources: true
  method: generated
  name: Routable Finops
  primary_unit: ''
  service_category: Financial Services
  slug: routable-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/routable.png
layout: provider
modified: '2026-10-06'
name: Routable
nav: Providers
network: true
overview: 'Routable publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Companies API, Contacts API, Funding Sources API, and 4 more. Tagged areas include Payments, Accounts Payable, Accounts Receivable, B2B Payments, and Mass Payouts.


  The Routable catalog on APIs.io includes 1 Spectral governance ruleset.


  Routable''s developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: Routable Plans Pricing
  plan_count: 2
  slug: routable-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: Routable Rate Limits
  slug: routable-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Routable API Rules
  rule_count: 53
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 2
  slug: routable-rules
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 19.5
      score: 8.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.99
  coverage:
    artifact_dirs: 18
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 48.3
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 27.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/routable/routable-2026-09-02T154136.png
security:
- kind: authentication
  name: Routable Authentication
  slug: routable-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Routable Domain Security
  slug: routable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: routable
tags:
- Payments
- Accounts Payable
- Accounts Receivable
- B2B Payments
- Mass Payouts
- Fintech
website: https://www.routable.com/
---
