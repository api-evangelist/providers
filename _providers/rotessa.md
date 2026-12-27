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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Rotessa Agentic Access
  operation_count: 13
  slug: rotessa-agentic-access
  summary_line: 13 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.rotessa.com/v1
  baseurl_source: declared
  description: Create, retrieve, and update the customers (bank-account holders) that Rotessa withdraws recurring payments from. Supports lookup by Rotessa customer ID or by a merchant-supplied custom identifier, an
  name: Rotessa Customers API
  phrasing_intents:
  - id: listCustomers
    intent: List customers on file
    question: Which customers have I set up for recurring debit?
  - id: createCustomer
    intent: Add a customer with a bank account
    question: How do I add a customer who pays by Canadian pre-authorized debit?
  - id: updateCustomer
    intent: Patch an existing customer
    question: Can I change an existing customer's phone number with a PATCH request?
  - id: getCustomer
    intent: Get a customer by Rotessa ID
    question: How do I look up a single customer when I know its Rotessa ID?
  - id: showCustomerByCustomIdentifier
    intent: Find a customer by my own ID
    question: Can I find a customer using the identifier I assigned myself?
  - id: updateCustomerViaPost
    intent: Update a customer with a POST request
    question: How do I update a customer when my client can't send PATCH?
  phrasing_ops: 6
  slug: rotessa-customers-api
- baseURL: https://api.rotessa.com/v1
  baseurl_source: declared
  description: Retrieve financial transaction records and their status (and status reasons) for reconciliation and reporting via the transaction report endpoint. Base URL https://api.rotessa.com/v1; API-key authenti
  name: Rotessa Transaction Report API
  phrasing_intents:
  - id: showTransactionReport
    intent: Get PAD and ACH transaction records
    question: How do I reconcile my PAD and ACH transactions?
  phrasing_ops: 1
  slug: rotessa-transaction-report-api
- baseURL: https://api.rotessa.com/v1
  baseurl_source: declared
  description: Create and manage one-time and recurring pre-authorized debit / ACH transaction schedules against a customer's bank account, including schedule frequency, creation by Rotessa customer ID or custom ide
  name: Rotessa Transaction Schedules API
  phrasing_intents:
  - id: createTransactionSchedule
    intent: Schedule a recurring PAD or ACH withdrawal
    question: How do I set up a recurring bank debit for a customer?
  - id: createTransactionScheduleWithCustomIdentifier
    intent: Schedule recurring payments with a custom customer ID
    question: How do I bill a customer who doesn't have a Rotessa customer ID yet?
  - id: getTransactionSchedule
    intent: Get a transaction schedule
    question: What amount and frequency is a transaction schedule set to?
  - id: updateTransactionSchedule
    intent: Update a transaction schedule via PATCH
    question: Can I change the amount of a schedule with a PATCH request?
  - id: deleteTransactionSchedule
    intent: Delete a transaction schedule
    question: How do I stop a recurring schedule permanently?
  - id: updateTransactionScheduleViaPost
    intent: Update a transaction schedule with a POST
    question: Can I update a transaction schedule with a POST instead of a PATCH?
  phrasing_ops: 6
  slug: rotessa-transaction-schedules-api
artifact_total: 12
collections:
- collection_type: open
  name: Rotessa API
  slug: open-rotessa
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://rotessa.com/blog/feed/
- group: commercial
  href: https://artifacts.apis.io/rotessa/plans/rotessa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rotessa-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/rotessa/capabilities/rotessa-capability-edges.yml
  title: Rotessa Business Capability Map
  type: CapabilityMap
  url: capabilities/rotessa-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rotessa/agentic-access/rotessa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rotessa-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rotessa/security/rotessa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rotessa-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rotessa/authentication/rotessa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rotessa-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://rotessa.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://rotessa.com/our-customers/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://rotessa.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://rotessa.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.rotessa.com/rotessas-sandbox-and-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Rotessa
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rotessa
- group: commercial
  title: ''
  type: Pricing
  url: https://rotessa.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://rotessa.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://support.rotessa.com/
- group: start
  title: ''
  type: SignUp
  url: https://rotessa.com/sign-up/
- group: start
  title: ''
  type: Login
  url: https://app.rotessa.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rotessa.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rotessa.com/legal/privacy/
- group: docs
  href: https://artifacts.apis.io/rotessa/openapi/_original/rotessa-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/rotessa-openapi.yml
- group: agent
  href: https://artifacts.apis.io/rotessa/llms/rotessa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rotessa-llms.txt
- group: design
  href: https://artifacts.apis.io/rotessa/conventions/rotessa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rotessa-conventions.yml
- group: design
  href: https://artifacts.apis.io/rotessa/errors/rotessa-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rotessa-problem-types.yml
- group: build
  href: https://artifacts.apis.io/rotessa/errors/rotessa-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/rotessa-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/rotessa/lifecycle/rotessa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rotessa-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/rotessa/sandbox/rotessa-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/rotessa-sandbox.yml
- group: design
  href: https://artifacts.apis.io/rotessa/conformance/rotessa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rotessa-conformance.yml
- group: design
  href: https://artifacts.apis.io/rotessa/data-model/rotessa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rotessa-data-model.yml
- group: build
  href: https://artifacts.apis.io/rotessa/packages/rotessa-packages.yml
  title: ''
  type: Packages
  url: packages/rotessa-packages.yml
- group: agent
  href: https://artifacts.apis.io/rotessa/mcp/rotessa-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/rotessa-mcp.yml
- group: build
  href: https://artifacts.apis.io/rotessa/mcp/rotessa-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/rotessa-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/rotessa/overlays/rotessa-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rotessa-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/rotessa/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/rotessa/privacy/rotessa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rotessa-privacy-policy.yml
created: '2026-07-24'
description: Rotessa is a Winnipeg, Manitoba-based fintech that helps small and mid-sized North American businesses collect recurring payments directly from their customers' bank accounts. In Canada it moves money over the pre-authorized debit (PAD) rails and in the United States over ACH, positioning itself as a low-cost, bank-account-native alternative to card processing for invoices, memberships, subscriptions, tuition, and rent. Rotessa exposes a genuine public REST API (https://api.rotessa.com/v1) that lets platforms and businesses programmatically create customers, verify bank details (including via the Flinks aggregator), and schedule one-time or recurring transactions, backed by a free sandbox (sandbox.rotessa.com) and API-key authentication. As an API-native SMB money-movement fintech, it sits in the thin-but-real account-to-account layer of Canada's payments market, alongside peers like VoPay, Plooto, and Helcim, operating through bank rails and aggregators rather than any live
  open-banking payment mandate.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-10-06'
name: Rotessa
nav: Providers
network: true
overview: 'Rotessa publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Customers API, Transaction Report API, and Transaction Schedules API. Tagged areas include Payments, Canada, Pre-Authorized Debit, ACH, and Account-to-Account.


  The Rotessa catalog on APIs.io includes 1 Spectral governance ruleset.


  Rotessa''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, engineering blog, support, and 28 more developer resources.'
plans:
- name: Rotessa Plans Pricing
  plan_count: 7
  slug: rotessa-plans-pricing
- name: Rotessa Price Estimates
  plan_count: 0
  slug: rotessa-price-estimates
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Rotessa API Rules
  rule_count: 66
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 2
  slug: rotessa-rules
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 20.4
      score: 10.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.78
  coverage:
    artifact_dirs: 28
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 62.5
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 36.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 10.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rotessa/rotessa-2026-08-17T081633.png
security:
- kind: authentication
  name: Rotessa Authentication
  slug: rotessa-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Rotessa Domain Security
  slug: rotessa-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Onboard a customer and start a recurring debit
  slug: rotessa-onboard-customer-and-schedule
  url: https://artifacts.apis.io/rotessa/skills/rotessa-onboard-customer-and-schedule.md
- name: Reconcile transactions and handle declines
  slug: rotessa-reconcile-transactions
  url: https://artifacts.apis.io/rotessa/skills/rotessa-reconcile-transactions.md
slug: rotessa
tags:
- Payments
- Canada
- Pre-Authorized Debit
- ACH
- Account-to-Account
- Bank Payments
- Recurring Payments
- Subscription
- Direct Debit
- Money Movement
- Open Banking
website: https://rotessa.com/
---
