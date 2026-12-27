---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
    idempotency: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.6
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: 'Deposit (formerly Direct Deposit Switching) lets users redirect all or part of their paycheck to a new account. Atomic connects to thousands of payroll providers and employers, signs in on the user''s '
  name: Atomic Deposit API
  slug: atomic-deposit-api
- description: Verify provides instant income and employment verification by connecting to the consumer's payroll provider or employer. Lenders, landlords, and fintechs use it to retrieve verified pay statements, gr
  name: Atomic Verify API
  slug: atomic-verify-api
- description: PayLink lets consumers update their card-on-file across merchants and subscription services. It is also the foundation for subscription discovery, bill management, and Atomic's Manage / Switch product
  name: Atomic PayLink API
  slug: atomic-paylink-api
- description: Tax retrieves W-2s, 1099s, and other tax documents directly from the user's payroll provider, and unlocks tax-refund use cases such as early-deposit and refund-advance products for banks and credit un
  name: Atomic Tax API
  slug: atomic-tax-api
- description: Atomic's authentication layer powers user-permissioned access to third-party payroll, employer, and merchant systems. Three flavors are supported - StandardAuth (credential / 2FA proxy), TrueAuth (dev
  name: Atomic Authentication API
  slug: atomic-authentication-api
- description: Atomic delivers task, company, and continuous-access events to your endpoint using the CloudEvents binary content mode. Events include task-status-updated, task-workflow-finished, payroll-data-fetched
  name: Atomic Webhooks API
  slug: atomic-webhooks-api
- description: The Transact SDK is the user-facing client that drives every Atomic flow — authentication, account selection, consent, and task execution. It ships as an embeddable web component plus native libraries
  name: Atomic Transact SDK
  slug: atomic-transact-sdk
artifact_total: 36
common:
- group: auth
  href: https://artifacts.apis.io/atomic-financial/security/atomic-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atomic-financial-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atomic.financial/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.atomicfi.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.atomicfi.com/reference/api
- group: start
  title: ''
  type: Portal
  url: https://console.atomicfi.com/
- group: start
  title: ''
  type: Signup
  url: https://console.atomicfi.com/signup
- group: start
  title: ''
  type: Login
  url: https://console.atomicfi.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/atomicfi
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/atomic-fi/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@atomic.financial
- group: operate
  title: ''
  type: Support
  url: https://atomic.financial/help-center/
- group: company
  title: ''
  type: Blog
  url: https://atomic.financial/insights/
- group: design
  title: ''
  type: Webhooks
  url: https://docs.atomicfi.com/reference/webhooks
- group: auth
  title: ''
  type: Authentication
  url: https://docs.atomicfi.com/reference/api
- group: start
  title: ''
  type: Sandbox
  url: https://docs.atomicfi.com/reference/api
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://atomic.financial/.well-known/agent-skills/index.json
created: '2026-05-25'
description: Atomic is the connected-banking infrastructure for income, payroll, and merchant data. Their user-permissioned APIs let banks, lenders, fintechs, and HR platforms link consumers to thousands of payroll providers, gig platforms, employers, and merchants — and then read or update that data in real time. Core use cases include direct-deposit switching, paycheck-linked income and employment verification, tax-document retrieval, and card-on-file / subscription management. Integration is done through the Transact SDK (web, iOS, Android, React Native, Flutter, Capacitor) plus a REST API at api.atomicfi.com that manages access tokens, tasks, companies, deposit accounts, and webhooks. Atomic is headquartered in Salt Lake City, Utah.
features:
- description: Reroute all or part of a user's paycheck to a new account at thousands of payroll providers, with total, fixed-amount, or percentage allocations.
  name: Deposit (Direct Deposit Switching)
- description: Instant payroll-sourced income and employment verification for lenders, landlords, and fintechs.
  name: Verify (Income & Employment)
- description: User-permissioned card-on-file updating across merchants and subscription services.
  name: PayLink
- description: AI-assisted subscription and recurring-bill management with pause / cancel / reactivate.
  name: Manage
- description: Bulk payment-method updates and card switching across merchants.
  name: Switch
- description: W-2 and 1099 document retrieval direct from payroll providers; powers refund-advance products.
  name: Tax
- description: StandardAuth (credential / 2FA), TrueAuth (deviceless, fully automated), and CoAuth (assisted) auth modes.
  name: Authentication suite
- description: Embeddable web component plus native libraries for iOS, Android, React Native, Flutter, and Capacitor.
  name: Transact SDK
- description: Long-lived linked-account connections that emit webhooks when payroll, deposit accounts, statements, timesheets, or taxes change.
  name: Continuous Access
- description: Task, company, and data-sync events delivered using CloudEvents binary content mode.
  name: CloudEvents webhooks
- description: Web dashboard for API keys, webhook endpoints, secrets, and task monitoring.
  name: Console
image: https://atomic.financial/wp-content/uploads/2023/02/atomic-logo.svg
integrations:
- description: Strategic partnership for card-switching and subscription management at scale.
  name: Mastercard
- description: Identity and credit-bureau ecosystem integration.
  name: Experian
- description: Open-banking and data-aggregation partnership.
  name: MX
- description: Core-banking distribution to community banks and credit unions.
  name: Jack Henry
- description: Card-issuing platform integration.
  name: Galileo
- description: Consumer-finance platform integration.
  name: MoneyLion
- description: Direct-deposit-switching customer.
  name: Frost Bank
layout: provider
modified: '2026-05-25'
name: Atomic
nav: Providers
network: true
overview: 'Atomic is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Income, Payroll, Direct Deposit, Employment Verification, and Open Banking.


  Atomic''s developer surface includes documentation, API reference, developer portal, signup flow, YouTube channel, support, engineering blog, and 9 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.49
      facet: regulatory
      mean: 18.8
      score: 8.9
      weight: 0.15
    base: 21.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.9
  coverage:
    artifact_dirs: 5
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 64.4
    discoverability: 69.6
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atomic-financial/atomic-financial-2026-06-20T172532.png
security:
- kind: domain-security
  name: Atomic Domain Security
  slug: atomic-financial-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: atomic-financial
solutions:
- description: Win primacy through direct-deposit capture, retain through subscription management, and advance through tax refunds.
  name: Banks & Credit Unions
- description: Underwrite with payroll-sourced income, employment, and tax data.
  name: Lenders
- description: Connect to payroll for employment status, pay history, and timesheet data.
  name: HR & Earned-Wage-Access
- description: Subscription discovery, bill optimization, and direct-deposit setup as embedded features.
  name: Fintech & Neobank
tags:
- Income
- Payroll
- Direct Deposit
- Employment Verification
- Open Banking
- Finance
- Subscription
- Bill Pay
use_cases:
- description: Banks and credit unions use Deposit to move new account holders' paychecks into their institution.
  name: Primacy / Direct-Deposit Capture
- description: Lenders verify applicant pay and employer identity instantly during underwriting.
  name: Lending Income & Employment Verification
- description: Issuers retrieve W-2 / 1099 data to power early-refund and refund-advance products.
  name: Tax-Refund Advance
- description: Issuers, neobanks, and PFM apps surface and manage recurring subscriptions and bills.
  name: Subscription Discovery & Management
- description: Issuers move card-on-file across merchants when a customer gets a new card.
  name: Card-on-File Switching
- description: Lenders and PFM apps pull gig-platform pay history for underwriting and budgeting.
  name: Gig / 1099 Income Streams
website: https://atomic.financial/
---
