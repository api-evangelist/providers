---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-26'
api_count: 17
apis:
- description: The Enrollments API is typically the first API used in a partner integration and establishes the initial banking relationship for a new end user. It covers account creation, identity capture, KYC (Kno
  name: Green Dot Enrollments API
  slug: enrollments-api
- description: 'Account and user management endpoints for the BaaS platform: retrieve and update account details, manage account status and terms acceptances, manage users on an account, joint accounts, purses (prima'
  name: Green Dot Accounts & Users API
  slug: accounts-users-api
- description: Transaction history and enrichment endpoints for retrieving posted and pending transactions on an account, transaction events, and transaction categorization. Used by partner applications to render ac
  name: Green Dot Transaction History API
  slug: transaction-history-api
- description: Transfers APIs enable customers to move funds to and from internal accounts, purses, and external bank accounts. Includes single- and multi-phase transfers, instant transfer service, auto money moveme
  name: Green Dot Transfers & Money Movement API
  slug: transfers-money-movement-api
- description: 'ACH APIs support ACH transfers into and out of BaaS accounts, including retrieval and filtering of ACH transfers by status and date range, external account linking, and ACH transfer methods. Supports '
  name: Green Dot ACH API
  slug: ach-api
- description: The BillPay API enables bill payment functionality within partner applications, allowing end users to pay billers from their embedded account. Covers payee/biller management, payment scheduling, and p
  name: Green Dot BillPay API
  slug: billpay-api
- description: Payment Instruments APIs manage the cards and tokens tied to an account — issuing and managing payment instruments, custom card options, PCI data access (Full PCI Data Access V2), payment-instrument t
  name: Green Dot Payment Instruments API
  slug: payment-instruments-api
- description: External Card Management APIs let account holders link, list, and remove external debit or credit cards, and support card-funded flows. Used to attach outside cards to a BaaS account for funding and m
  name: Green Dot External Card Management API
  slug: external-card-management-api
- description: The Disbursements API supports paying out funds to recipients — creating recipients, linking payee accounts, executing single-phase transfers with webhook confirmation, and querying maintenance/status
  name: Green Dot Disbursements API
  slug: disbursements-api
- description: Cash Deposits and Payments APIs — Green Dot's retail cash network capability — let end users add cash or make cash payments at retail locations. Covers eCash, barcode generation and lookup, retailer a
  name: Green Dot Cash Deposits & eCash API
  slug: cash-deposits-ecash-api
- description: MRDC (Mobile Remote Deposit Capture) APIs manage mobile check deposits — submitting checks, retrieving MRDC transfers and lists, check images, on-hold transfers, MRDC funding, and paper checks. Includ
  name: Green Dot MRDC (Mobile Check Deposit) API
  slug: mrdc-check-deposit-api
- description: Closed Loop P2P (Peer-to-Peer) APIs move money between two account holders within the same program. Endpoints retrieve individual and listed P2P transfers, track states (accepted, cancelled, rejected,
  name: Green Dot Closed Loop P2P API
  slug: closed-loop-p2p-api
- description: Webhooks provide asynchronous event notifications to partner systems for account updates, transactions, and money-movement events. Documented with webhook samples, transaction webhook samples, and cal
  name: Green Dot Webhooks & Event Notifications
  slug: webhooks-api
- description: Interest Rate APIs add and manage interest rates on primary and savings purses and process accrued-interest calculations for a program, including interest-bearing statement details and INT-1099 tax re
  name: Green Dot Interest Rate & Accrued Interest API
  slug: interest-rate-api
- description: Cashback Rewards APIs manage cashback rewards programs on partner accounts — creating and managing rewards, plus related eGift capability. Lets partners layer loyalty and rewards experiences on top of
  name: Green Dot Cashback Rewards API
  slug: cashback-rewards-api
- description: Customer Care APIs create and manage customer support cases, customize UI for customer support, and enable customers to open support cases directly. Includes dispute automation endpoints so partners c
  name: Green Dot Customer Care API
  slug: customer-care-api
- description: ATM & Retail Locator APIs locate nearby ATMs and Green Dot retail locations for cash deposits, withdrawals, and reload, returning geospatial location and store data. Used to surface the nearest networ
  name: Green Dot ATM & Retail Locators API
  slug: atm-retail-locators-api
artifact_total: 27
asyncapis:
- description: ''
  name: Green Dot Webhooks
  slug: green-dot-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/green-dot/plans/green-dot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/green-dot-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/green-dot/rate-limits/green-dot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/green-dot-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/green-dot/finops/green-dot-finops.yml
  title: ''
  type: FinOps
  url: finops/green-dot-finops.yml
- group: agent
  href: https://artifacts.apis.io/green-dot/skills/green-dot-disburse-funds.md
  title: ''
  type: AgentSkill
  url: skills/green-dot-disburse-funds.md
- group: start
  title: ''
  type: Login
  url: https://secure.greendot.com/greendot/login
- group: auth
  href: https://artifacts.apis.io/green-dot/security/green-dot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/green-dot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.greendot.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.greendot.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.greendot.com/embedded-finance/docs/apis-overview
- group: docs
  title: ''
  type: APIReference
  url: https://developer.greendot.com/embedded-finance/reference/getting-started-with-your-api
- group: auth
  title: ''
  type: Authentication
  url: https://developer.greendot.com/embedded-finance/docs/baas-api-authentication
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.greendot.com/embedded-finance/docs/terms-of-use
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Green-Dot-Corporation
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/green-dot-corporation
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.greendot.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/green-dot/llms/green-dot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/green-dot-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.greendot.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://secure.greendot.com/greendot/account/technology-privacy-statement
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.greendot.com/embedded-finance/changelog
- group: design
  href: https://artifacts.apis.io/green-dot/conventions/green-dot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/green-dot-conventions.yml
- group: design
  href: https://artifacts.apis.io/green-dot/conventions/green-dot-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/green-dot-conventions.yml
- group: auth
  href: https://artifacts.apis.io/green-dot/authentication/green-dot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/green-dot-authentication.yml
- group: auth
  href: https://artifacts.apis.io/green-dot/scopes/green-dot-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/green-dot-scopes.yml
- group: start
  href: https://artifacts.apis.io/green-dot/sandbox/green-dot-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/green-dot-sandbox.yml
- group: design
  href: https://artifacts.apis.io/green-dot/errors/green-dot-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/green-dot-error-codes.yml
- group: design
  href: https://artifacts.apis.io/green-dot/lifecycle/green-dot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/green-dot-lifecycle.yml
- group: operate
  title: ''
  type: DeprecationPolicy
  url: https://developer.greendot.com/embedded-finance/docs/release-notes
- group: design
  href: https://artifacts.apis.io/green-dot/asyncapi/green-dot-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/green-dot-webhooks.yml
- group: design
  href: https://artifacts.apis.io/green-dot/conformance/green-dot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/green-dot-conformance.yml
- group: design
  href: https://artifacts.apis.io/green-dot/data-model/green-dot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/green-dot-data-model.yml
- group: agent
  href: https://artifacts.apis.io/green-dot/skills/_index.yml
  title: ''
  type: AgentSkills
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/green-dot/changelog/green-dot-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/green-dot-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/green-dot/terms/green-dot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/green-dot-terms-of-service.yml
- group: operate
  href: https://artifacts.apis.io/green-dot/deprecation/green-dot-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/green-dot-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/green-dot/eligibility/green-dot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/green-dot-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/green-dot/ai-preferences/green-dot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/green-dot-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/green-dot/data-license/green-dot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/green-dot-data-license.yml
created: '2026-04-19'
description: 'Green Dot Corporation (NYSE: GDOT) is a US fintech and bank holding company whose subsidiary Green Dot Bank is a chartered, FDIC-insured member bank. Its Green Dot Arc embedded-finance / Banking-as-a-Service (BaaS) platform lets brands and fintech partners embed banking and payments — account enrollment, KYC/KYB, DDA and prepaid accounts, ACH, transfers, bill pay, card issuing, cash deposits, mobile check deposit, disbursements, and P2P — through a REST API surface. The public developer portal (developer.greendot.com) documents 300+ JSON/OAuth2 endpoints; production access, credentials, and the full Swagger definition are provisioned per-partner after a commercial onboarding.'
finops:
- has_sources: true
  method: generated
  name: Green Dot Finops
  primary_unit: ''
  service_category: Banking-as-a-Service / Embedded Finance
  slug: green-dot-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/green-dot.png
layout: provider
modified: '2026-07-23'
name: Green Dot
nav: Providers
network: true
overview: 'Green Dot is listed with 17 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Banking as a Service, Embedded Finance, Prepaid Cards, and Banking.


  The Green Dot catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Green Dot''s developer surface includes documentation, API reference, authentication, engineering blog, changelog, sandbox, and 31 more developer resources.'
plans:
- name: Green Dot Plans Pricing
  plan_count: 1
  slug: green-dot-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: Green Dot Rate Limits
  slug: green-dot-rate-limits
scopes:
- name: Green Dot Scopes
  scope_count: 3
  slug: green-dot-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 43.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 19.5
      score: 34.4
      weight: 0.15
    base: 40.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.03
  coverage:
    artifact_dirs: 27
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 39.0
    discoverability: 69.6
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 43.0
  provenance:
    conformance: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: glba
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/green-dot/green-dot-2026-06-20T182350.png
security:
- kind: authentication
  name: Green Dot Authentication
  slug: green-dot-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Green Dot Domain Security
  slug: green-dot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Disburse funds to a recipient
  slug: green-dot-disburse-funds
  url: https://artifacts.apis.io/green-dot/skills/green-dot-disburse-funds.md
- name: Enroll an end user and service their account
  slug: green-dot-enroll-and-service-account
  url: https://artifacts.apis.io/green-dot/skills/green-dot-enroll-and-service-account.md
- name: Pay a bill for an account holder
  slug: green-dot-pay-a-bill
  url: https://artifacts.apis.io/green-dot/skills/green-dot-pay-a-bill.md
slug: green-dot
tags:
- Fintech
- Banking as a Service
- Embedded Finance
- Prepaid Cards
- Banking
- Payments
- Money Movement
- United States
website: https://www.greendot.com
---
