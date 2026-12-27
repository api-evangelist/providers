---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Consumer-permissioned banking, lending and energy data for Australia and New Zealand, through one API.
  name: Fiskil API
  slug: fiskil-api
- baseURL: https://api.fiskil.com
  baseurl_source: declared
  description: Consent authorisation sessions.
  name: FISKIL Auth API
  phrasing_intents:
  - id: create-auth-session
    intent: Start an authentication session
    question: How do I start an authentication session for a user before they consent?
  phrasing_ops: 1
  slug: fiskil-auth-api
- baseURL: https://api.fiskil.com
  baseurl_source: declared
  description: Accounts, balances, transactions, income, payees, scheduled payments, direct debits and products.
  name: FISKIL Banking API
  phrasing_intents:
  - id: getDirectDebits
    intent: List a user's direct debits
    question: Which direct debits are set up on a user's bank accounts?
  - id: getBankingAccountsV2
    intent: List a user's connected bank accounts
    question: What bank accounts has a user connected to their profile?
  - id: getBankingBalances
    intent: Get a user's bank balances
    question: What are the current balances in a user's connected bank accounts?
  - id: getBankingIncome
    intent: Summarise a user's income
    question: How much income does a user have across all connected accounts?
  - id: getBankingPayees
    intent: List a user's payees
    question: Who has a user paid from their bank accounts?
  - id: getScheduledPayments
    intent: List a user's scheduled payments
    question: Which payments are scheduled to go out from a user's account?
  - id: listBankingProducts
    intent: List products offered by an institution
    question: What bank accounts and cards does a financial institution offer?
  - id: getBankingProductDetailV2
    intent: Get details of a banking product
    question: What features does a specific bank account or card product have?
  phrasing_ops: 12
  slug: fiskil-banking-api
- baseURL: https://api.fiskil.com
  baseurl_source: declared
  description: Identity and data-freshness endpoints shared across sectors.
  name: FISKIL Common API
  phrasing_intents:
  - id: getCustomerIdentity
    intent: Get a consumer's identity details
    question: How do I get the most recent identity details for a consumer?
  - id: getDataFreshness
    intent: Check how fresh a dataset's data is
    question: When was the last time the banking transactions data was updated?
  phrasing_ops: 2
  slug: fiskil-common-api
- baseURL: https://api.fiskil.com
  baseurl_source: declared
  conformant_ops: 1
  description: Consent arrangements and permissions.
  name: FISKIL Consent API
  phrasing_intents:
  - id: revoke-consent
    intent: Revoke a data consent
    question: How do I revoke a customer's consent to share their data?
  - id: list-permissions
    intent: List Fiskil permissions
    question: What permissions does my client have in Fiskil?
  - id: list-consents
    intent: List a client's data consents
    question: Which data consents does a client hold?
  phrasing_ops: 3
  slug: fiskil-consent-api
- baseURL: https://api.fiskil.com
  baseurl_source: declared
  description: The people whose data is shared.
  name: FISKIL End users API
  phrasing_intents:
  - id: create-end-user
    intent: Create an end user
    question: How do I add a new end user for a client?
  - id: list-end-users
    intent: List end users
    question: Which end users belong to my client?
  - id: update-end-user
    intent: Update an end user
    question: How do I change an end user's phone number?
  - id: delete-end-user
    intent: Delete an end user
    question: Can I remove an end user from a client?
  - id: get-end-user-by-id
    intent: Get an end user
    question: What details are stored for one end user?
  phrasing_ops: 5
  slug: fiskil-end-users-api
- baseURL: https://api.fiskil.com
  baseurl_source: declared
  description: Energy accounts, smart-meter usage, billing, invoices, plans, service points, concessions and DER.
  name: FISKIL Energy API
  phrasing_intents:
  - id: getEnergyAccounts
    intent: List energy accounts
    question: Which energy accounts does a customer have?
  - id: getEnergyBalances
    intent: List energy account balances
    question: What is the current balance on each of a customer's energy accounts?
  - id: getEnergyBilling
    intent: List energy billing transactions
    question: What energy bills has a customer been charged?
  - id: getEnergyConcessions
    intent: List energy concessions
    question: What discounts or concessions apply to a customer's energy accounts?
  - id: getEnergyDer
    intent: List distributed energy resources
    question: Which solar panels or batteries does a customer have?
  - id: getEnergyInvoices
    intent: List energy invoices
    question: What energy invoices has a customer received?
  - id: getEnergyPaymentSchedules
    intent: List energy payment schedules
    question: What payment schedules are agreed for a customer's energy accounts?
  - id: getEnergyPlans
    intent: List energy plans
    question: What energy plans are available to a retailer?
  phrasing_ops: 11
  slug: fiskil-energy-api
- baseURL: https://api.fiskil.com
  baseurl_source: declared
  description: Banks, lenders and energy providers available to connect to.
  name: FISKIL Institutions API
  phrasing_intents:
  - id: list-institutions-by-client
    intent: List institutions a client subscribes to
    question: Which banks and energy providers does my client have access to?
  - id: get-institution-by-id
    intent: Get an institution
    question: What details are available for one institution?
  phrasing_ops: 2
  slug: fiskil-institutions-api
- baseURL: https://api.fiskil.com
  baseurl_source: declared
  description: The Transactions API from FISKIL — 2 operation(s) for transactions.
  name: FISKIL Transactions API
  phrasing_intents:
  - id: refreshBankingTransactions
    intent: Refresh all connected bank transactions
    question: How do I pull the latest transactions from every bank account a user has connected?
  - id: getBankingTransactionRefresh
    intent: Check a bank transaction refresh job
    question: Has my bank transaction refresh finished?
  phrasing_ops: 2
  slug: fiskil-transactions-api
artifact_total: 19
asyncapis:
- description: ''
  name: Fiskil Webhooks
  slug: fiskil-webhooks
common:
- group: other
  href: https://artifacts.apis.io/fiskil/capabilities/fiskil-capability-edges.yml
  title: FISKIL Business Capability Map
  type: CapabilityMap
  url: capabilities/fiskil-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/fiskil/rules/fiskil-rules.yml
  title: ''
  type: Spectral
  url: rules/fiskil-rules.yml
- group: design
  href: https://artifacts.apis.io/fiskil/json-ld/fiskil-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fiskil-context.jsonld
- group: design
  href: https://artifacts.apis.io/fiskil/vocabulary/fiskil-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fiskil-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fiskil/conformance/fiskil-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fiskil-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fiskil/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fiskil/asyncapi/fiskil-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fiskil-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fiskil/data-model/fiskil-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fiskil-data-model.yml
- group: operate
  href: https://artifacts.apis.io/fiskil/changelog/fiskil-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fiskil-changelog.yml
- group: design
  href: https://artifacts.apis.io/fiskil/conventions/fiskil-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fiskil-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.fiskil.com/security
- group: auth
  href: https://artifacts.apis.io/fiskil/authentication/fiskil-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fiskil-authentication.yml
- group: design
  href: https://artifacts.apis.io/fiskil/errors/fiskil-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fiskil-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/fiskil/llms/fiskil-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fiskil-llms.txt
- group: other
  href: https://artifacts.apis.io/fiskil/hosts/fiskil-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fiskil-hosts.yml
- group: other
  href: https://artifacts.apis.io/fiskil/vendors/fiskil-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fiskil-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.fiskil.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.fiskil.com/press
- group: start
  title: ''
  type: Login
  url: https://console.fiskil.com/auth/login
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fiskil.com/data-api/guides/getting-started/authentication
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fiskil.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fiskil.com/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/fiskil/security/fiskil-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fiskil-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fiskil/security/fiskil-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fiskil-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fiskil/security/fiskil-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fiskil-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fiskil.com/
- group: operate
  title: ''
  type: Support
  url: https://www.fiskil.com/contact
- group: company
  title: ''
  type: Blog
  url: https://blog.fiskil.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fiskil.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fiskil.com/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/fiskil/terms/fiskil-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fiskil-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fiskil/privacy/fiskil-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fiskil-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fiskil/compliance/fiskil-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fiskil-compliance.yml
- group: other
  href: https://artifacts.apis.io/fiskil/eligibility/fiskil-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fiskil-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/fiskil/data-license/fiskil-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fiskil-data-license.yml
created: '2026-10-08'
description: Fiskil provides an Open Banking and Open Data platform enabling banks and financial institutions to securely share consumer‑permissioned data via standardized APIs. Their solutions support data portability, partner onboarding, credential‑free access, and regulatory readiness, helping organizations reduce compliance risk, eliminate screen‑scraping, and transform data access into a competitive advantage. Targeted at the North American market, Fiskil’s platform offers scalable, auditable data sharing that meets industry standards and modern consumer expectations.
image: https://www.fiskil.com/images/open-graph-main.png
jsonld:
- class_count: 120
  name: Fiskil Context
  property_count: 372
  slug: fiskil-context
layout: provider
modified: '2026-10-08'
name: FISKIL
nav: Providers
network: true
overview: 'FISKIL publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Auth API, Banking API, Common API, and 6 more. Tagged areas include Open Banking, Data Sharing, Financial Services, API Platform, and North America.


  The FISKIL catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  FISKIL''s developer surface includes changelog, authentication, getting-started guide, documentation, API reference, support, engineering blog, and 28 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: FISKIL API Rules
  rule_count: 15
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 2
  slug: fiskil-rules
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 20.4
      score: 28.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.18
  coverage:
    artifact_dirs: 34
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 73.2
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 54.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fiskil/fiskil-2026-11-03T132107.png
security:
- kind: authentication
  name: FISKIL Authentication
  slug: fiskil-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FISKIL Domain Security
  slug: fiskil-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FISKIL Vulnerability Disclosure
  slug: fiskil-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: FISKIL Trust Center
  slug: fiskil-trust-center
  summary_line: SOC 2
skill_count: 3
skills:
- name: fiskil-get-account-overview
  slug: fiskil-get-account-overview
  url: https://artifacts.apis.io/fiskil/skills/fiskil-get-account-overview.md
- name: fiskil-manage-end-users
  slug: fiskil-manage-end-users
  url: https://artifacts.apis.io/fiskil/skills/fiskil-manage-end-users.md
- name: fiskil-refresh-banking-transactions
  slug: fiskil-refresh-banking-transactions
  url: https://artifacts.apis.io/fiskil/skills/fiskil-refresh-banking-transactions.md
slug: fiskil
tags:
- Open Banking
- Data Sharing
- Financial Services
- API Platform
- North America
website: https://www.fiskil.com/
---
