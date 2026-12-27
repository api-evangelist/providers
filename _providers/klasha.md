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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.6
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Collect payments from customers in Africa via card, bank transfer, USSD, M-Pesa, mobile money and the Klasha wallet, including charge validation, refunds and exchange rates.
  name: Klasha Payments API
  slug: payments-api
- description: Send money locally to bank accounts and mobile money wallets across Africa and to China, with bank-code lookup, account resolution, wallet balances and Triple-DES encrypted transfer payloads.
  name: Klasha Payout API
  slug: payout-api
- description: Generate a quote and swap funds between merchant wallets using internal Klasha foreign-exchange rates, then fetch the resulting swap by reference or quote token.
  name: Klasha Swap API
  slug: swap-api
- description: Create virtual accounts on demand in NGN and GHS, receive customer funds through them, requery accounts, poll collection status and pull balances and statements.
  name: Klasha Virtual Account API
  slug: virtual-accounts-api
- description: Generate payment links for merchants and sub-merchants to collect payments without a code integration, from the dashboard or over the API.
  name: Klasha Payment Link API
  slug: payment-link-api
artifact_total: 16
asyncapis:
- description: ''
  name: Klasha Webhooks
  slug: klasha-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/klasha/plans/klasha-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/klasha-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/klasha/security/klasha-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/klasha-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/klasha/security/klasha-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/klasha-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.klasha.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.klasha.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.klasha.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.klasha.com/accepting-payments/payments-api
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.klasha.com/integrating-klasha/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.klasha.com/
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.klasha.com/signup
- group: start
  title: ''
  type: Login
  url: https://dashboard.klasha.com/auth/login
- group: company
  title: ''
  type: Blog
  url: https://www.klasha.com/blog
- group: operate
  title: ''
  type: Community
  url: https://join.slack.com/t/klashadev/shared_invite/zt-xnnmdpo0-5Dx6gNuj9b9oiQIuKvqYgw
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.klasha.com/legal#terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.klasha.com/legal#privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.klasha.com/legal#information-security-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.klasha.com/compliance
- group: operate
  title: ''
  type: StatusPage
  url: https://status.klasha.com/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/klasha-hq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/klasha-apps
- group: auth
  href: https://artifacts.apis.io/klasha/authentication/klasha-authentication.yml
  title: ''
  type: Authentication
  url: authentication/klasha-authentication.yml
- group: build
  href: https://artifacts.apis.io/klasha/packages/klasha-packages.yml
  title: ''
  type: Packages
  url: packages/klasha-packages.yml
- group: build
  href: https://artifacts.apis.io/klasha/packages/klasha-packages.yml
  title: ''
  type: SDKs
  url: packages/klasha-packages.yml
- group: design
  href: https://artifacts.apis.io/klasha/components/klasha-components.yml
  title: ''
  type: Components
  url: components/klasha-components.yml
- group: start
  href: https://artifacts.apis.io/klasha/sandbox/klasha-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/klasha-sandbox.yml
- group: design
  href: https://artifacts.apis.io/klasha/conventions/klasha-conventions.yml
  title: ''
  type: Conventions
  url: conventions/klasha-conventions.yml
- group: design
  href: https://artifacts.apis.io/klasha/errors/klasha-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/klasha-problem-types.yml
- group: design
  href: https://artifacts.apis.io/klasha/lifecycle/klasha-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/klasha-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/klasha/asyncapi/klasha-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/klasha-webhooks.yml
- group: design
  href: https://artifacts.apis.io/klasha/data-model/klasha-data-model.yml
  title: ''
  type: DataModel
  url: data-model/klasha-data-model.yml
- group: design
  href: https://artifacts.apis.io/klasha/conformance/klasha-conformance.yml
  title: ''
  type: Conformance
  url: conformance/klasha-conformance.yml
- group: agent
  href: https://artifacts.apis.io/klasha/llms/klasha-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/klasha-llms.txt
- group: agent
  href: https://artifacts.apis.io/klasha/mcp/klasha-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/klasha-mcp.yml
- group: agent
  href: https://artifacts.apis.io/klasha/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/klasha/terms/klasha-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/klasha-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/klasha/privacy/klasha-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/klasha-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/klasha/compliance/klasha-compliance.yml
  title: ''
  type: Attestations
  url: compliance/klasha-compliance.yml
- group: other
  href: https://artifacts.apis.io/klasha/eligibility/klasha-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/klasha-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/klasha/data-license/klasha-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/klasha-data-license.yml
created: '2026-07-17'
description: Klasha is a cross-border payments company for emerging markets that lets international businesses sell into Africa and accept payments online in local African currencies. The Klasha platform covers payment collection (cards, bank transfer, USSD, M-Pesa and mobile money, Klasha wallet), payouts to bank accounts and mobile money wallets across Africa and to China, currency swap between merchant wallets at internal Klasha rates, virtual account creation for bank-account collection, payment links, and an embeddable JavaScript checkout. Developers integrate through the documented REST APIs at developers.klasha.com, the Klasha Inline JavaScript library, first-party web and mobile SDKs (Angular, React, Vue 2/3, iOS, Android, Flutter, Ionic, React Native), or ready-made e-commerce plugins for WooCommerce, Magento 2, BigCommerce, OpenCart, Ecwid, Wix and Weebly.
finops:
- has_sources: true
  method: derived
  name: Klasha Finops
  primary_unit: transaction
  service_category: ''
  slug: klasha-finops
  template: false
image: https://klasha.com/icon.svg
layout: provider
modified: '2026-07-19'
name: Klasha
nav: Providers
network: true
overview: 'Klasha is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Cross-Border Payments, Africa, and Emerging Markets.


  The Klasha catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Klasha''s developer surface includes documentation, API reference, getting-started guide, support, signup flow, engineering blog, authentication, and 32 more developer resources.'
plans:
- name: Klasha Plans Pricing
  plan_count: 8
  slug: klasha-plans-pricing
- name: Klasha Price Estimates
  plan_count: 0
  slug: klasha-price-estimates
random_paper: 28
score:
  band: strong
  composite: 57.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 19.5
      score: 38.3
      weight: 0.15
    base: 54.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.76
  coverage:
    artifact_dirs: 30
    catalog_earned: 55.0
    catalog_earned_first_party: 12.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 73.8
    discoverability: 78.6
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 57.8
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 38.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/klasha/klasha-2026-07-25T223937.png
security:
- kind: authentication
  name: Klasha Authentication
  slug: klasha-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Klasha Domain Security
  slug: klasha-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Klasha Trust Center
  slug: klasha-trust-center
  summary_line: ISO 27001, PCI DSS
skill_count: 4
skills:
- name: Collect a card payment with Klasha
  slug: klasha-collect-card-payment
  url: https://artifacts.apis.io/klasha/skills/klasha-collect-card-payment.md
- name: Pay out to an African bank account or mobile money wallet
  slug: klasha-payout-to-africa
  url: https://artifacts.apis.io/klasha/skills/klasha-payout-to-africa.md
- name: Swap currency between Klasha merchant wallets
  slug: klasha-swap-wallet-currency
  url: https://artifacts.apis.io/klasha/skills/klasha-swap-wallet-currency.md
- name: Collect funds through a Klasha virtual account
  slug: klasha-virtual-account-collection
  url: https://artifacts.apis.io/klasha/skills/klasha-virtual-account-collection.md
slug: klasha
tags:
- Company
- Payments
- Cross-Border Payments
- Africa
- Emerging Markets
- Mobile Money
- Payouts
- Foreign Exchange
- Virtual Accounts
- Checkout
- Financial Services
website: https://www.klasha.com
---
