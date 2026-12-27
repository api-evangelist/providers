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
    error_semantics: documented
    event_surface_described: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 47
  human_in_the_loop: 1
  name: Vendy Agentic Access
  operation_count: 89
  slug: vendy-agentic-access
  summary_line: 89 operations · 47 acting · 1 human-in-the-loop
api_count: 5
apis:
- baseURL: https://api.myvendy.com
  baseurl_source: declared
  description: The Auth API from Vendy, for auth.
  name: Vendy Auth API
  slug: vendy-auth-api
- baseURL: https://api.myvendy.com
  baseurl_source: declared
  description: The Bank API from Vendy, for bank.
  name: Vendy Bank API
  slug: vendy-bank-api
- baseURL: https://api.myvendy.com
  baseurl_source: declared
  description: The Banks API from Vendy, for banks.
  name: Vendy Banks API
  slug: vendy-banks-api
- baseURL: https://api.myvendy.com
  baseurl_source: declared
  description: The Dedicated Accounts API from Vendy, for dedicated accounts.
  name: Vendy Dedicated Accounts API
  slug: vendy-dedicated-accounts-api
- baseURL: https://api.myvendy.com
  baseurl_source: declared
  description: The Payout Account API from Vendy, for payout account.
  name: Vendy Payout Account API
  slug: vendy-payout-account-api
- baseURL: https://api.myvendy.com
  baseurl_source: declared
  description: The Payout API from Vendy, for payout.
  name: Vendy Payout API
  slug: vendy-payout-api
- baseURL: https://api.myvendy.com
  baseurl_source: declared
  description: The Payouts API from Vendy, for payouts.
  name: Vendy Payouts API
  slug: vendy-payouts-api
- baseURL: https://api.myvendy.com
  baseurl_source: declared
  description: The Public API from Vendy, for public.
  name: Vendy Public API
  slug: vendy-public-api
- baseURL: https://api.myvendy.com
  baseurl_source: declared
  description: The Reversals API from Vendy, for reversals.
  name: Vendy Reversals API
  slug: vendy-reversals-api
- baseURL: https://api.myvendy.com
  baseurl_source: declared
  description: The Subscription API from Vendy, for subscription.
  name: Vendy Subscription API
  slug: vendy-subscription-api
- baseURL: https://api.myvendy.com
  baseurl_source: declared
  description: The Transactions API from Vendy, for transactions.
  name: Vendy Transactions API
  slug: vendy-transactions-api
- baseURL: https://api.myvendy.com
  baseurl_source: declared
  description: The Transfers API from Vendy, for transfers.
  name: Vendy Transfers API
  slug: vendy-transfers-api
- baseURL: https://api.myvendy.com
  baseurl_source: declared
  description: The Wallet Transfers API from Vendy, for wallet transfers.
  name: Vendy Wallet Transfers API
  slug: vendy-wallet-transfers-api
- baseURL: https://api.myvendy.com
  baseurl_source: declared
  description: The Wallets API from Vendy, for wallets.
  name: Vendy Wallets API
  slug: vendy-wallets-api
- baseURL: https://api.myvendy.com
  baseurl_source: declared
  description: The Webhooks API from Vendy, for webhooks.
  name: Vendy Webhooks API
  slug: vendy-webhooks-api
artifact_total: 27
asyncapis:
- description: ''
  name: Vendy Webhooks Catalog
  slug: vendy-webhooks-catalog
common:
- group: design
  href: https://artifacts.apis.io/vendy/conventions/vendy-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vendy-conventions.yml
- group: build
  href: https://artifacts.apis.io/vendy/integrations/vendy-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vendy-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/vendy/agentic-access/vendy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vendy-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/vendy/plans/vendy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vendy-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vendy/rules/vendy-rules.yml
  title: ''
  type: Spectral
  url: rules/vendy-rules.yml
- group: design
  href: https://artifacts.apis.io/vendy/vocabulary/vendy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vendy-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vendy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vendy/asyncapi/vendy-webhooks-catalog.yml
  title: ''
  type: Webhooks
  url: asyncapi/vendy-webhooks-catalog.yml
- group: design
  href: https://artifacts.apis.io/vendy/conventions/vendy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vendy-conventions.yml
- group: start
  href: https://artifacts.apis.io/vendy/sandbox/vendy-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/vendy-sandbox.yml
- group: design
  href: https://artifacts.apis.io/vendy/errors/vendy-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/vendy-error-codes.yml
- group: design
  href: https://artifacts.apis.io/vendy/errors/vendy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vendy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vendy/conformance/vendy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vendy-conformance.yml
- group: other
  href: https://artifacts.apis.io/vendy/hosts/vendy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vendy-hosts.yml
- group: other
  href: https://artifacts.apis.io/vendy/vendors/vendy-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vendy-vendors.yml
- group: build
  href: https://artifacts.apis.io/vendy/packages/vendy-packages.yml
  title: ''
  type: SDKs
  url: packages/vendy-packages.yml
- group: build
  href: https://artifacts.apis.io/vendy/packages/vendy-packages.yml
  title: ''
  type: Packages
  url: packages/vendy-packages.yml
- group: auth
  href: https://artifacts.apis.io/vendy/authentication/vendy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vendy-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vendy/security/vendy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vendy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myvendy.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://myvendy.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://vendy.readme.io/
- group: docs
  title: ''
  type: APIReference
  url: https://vendy.readme.io/reference/getting-started-with-your-api
- group: commercial
  title: ''
  type: Pricing
  url: https://myvendy.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://myvendy.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://myvendy.com/terms-and-conditions
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.myvendy.com
- group: operate
  title: ''
  type: Support
  url: https://myvendy.com/contact-us
- group: operate
  title: ''
  type: FAQ
  url: https://myvendy.com/faqs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VendyInc
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/paywithvendy
- group: other
  title: ''
  type: X
  url: https://x.com/paywithvendy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://myvendy.com/privacy-policy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://myvendy.com/privacy-policy
created: '2026-12-24'
description: Vendy provides agentic payments infrastructure for social platforms, letting businesses accept payments inside messaging apps, social media and AI chatbots. Its products include UPA (a payment agent for social platforms), Virtual Terminal (shops on social apps) and Sync (fast checkouts for retailers). The Vendy API collects payments by WhatsApp, payment link or bank transfer, holds funds in wallets, issues dedicated virtual accounts, sends bank transfers and payouts, handles reversals and webhooks, and runs recurring billing. Vendy Limited is a Payment Solution Service Provider licensed by the Central Bank of Nigeria.
layout: provider
modified: '2026-12-24'
name: Vendy
nav: Providers
network: true
overview: 'Vendy publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Auth API, Bank API, Banks API, and 12 more. Tagged areas include Company, Payments, Social Commerce, Conversational Commerce, and Agentic Payments.


  The Vendy catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Vendy''s developer surface includes sandbox, authentication, documentation, API reference, pricing, signup flow, support, and 27 more developer resources.'
plans:
- name: Vendy Plans Pricing
  plan_count: 3
  slug: vendy-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Vendy Rate Limits
  slug: vendy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Vendy API Rules
  rule_count: 44
  severity_counts:
    error: 33
    hint: 0
    info: 4
    warn: 7
  slug: vendy-rules
score:
  band: developing
  composite: 49.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 19.5
      score: 24.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.39
  coverage:
    artifact_dirs: 23
    catalog_earned: 55.8
    catalog_earned_first_party: 12.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 57.8
    developer_ergonomics: 57.6
    discoverability: 67.9
    operational_transparency: 11.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Vendy Authentication
  slug: vendy-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Vendy Domain Security
  slug: vendy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: vendy-bank-transfer
  slug: vendy-bank-transfer
  url: https://artifacts.apis.io/vendy/skills/vendy-bank-transfer.md
- name: vendy-create-reversal-and-list
  slug: vendy-create-reversal-and-list
  url: https://artifacts.apis.io/vendy/skills/vendy-create-reversal-and-list.md
- name: vendy-request-payment
  slug: vendy-request-payment
  url: https://artifacts.apis.io/vendy/skills/vendy-request-payment.md
- name: vendy-subscription-checkout
  slug: vendy-subscription-checkout
  url: https://artifacts.apis.io/vendy/skills/vendy-subscription-checkout.md
- name: vendy-webhook-setup
  slug: vendy-webhook-setup
  url: https://artifacts.apis.io/vendy/skills/vendy-webhook-setup.md
slug: vendy
tags:
- Company
- Payments
- Social Commerce
- Conversational Commerce
- Agentic Payments
- Virtual Accounts
- Payouts
- Subscription
- Fintech
- Nigeria
website: https://myvendy.com
---
