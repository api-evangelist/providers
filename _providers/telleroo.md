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
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'RESTful API (v1) to automate outbound payments from your own Telleroo account: manage recipients, query accounts and transactions, and create bank transfers (to a saved recipient or adhoc). Token auth'
  name: Telleroo Business API
  slug: telleroo-business-api
- description: 'RESTful Embedded Payments API (v3) to build Telleroo into your own platform: authorize against client companies over OAuth 2.0 (authorization code, scope "create"), enumerate companies and accounts, a'
  name: Telleroo Partner API
  slug: telleroo-partner-api
artifact_total: 9
asyncapis:
- description: Outbound webhook events emitted by the Telleroo Business API (v1) and Partner API (v3). Each delivery is an HTTP POST to the subscriber URL configured in the Telleroo dashboard and carries a subscribe
  name: Telleroo Webhooks
  slug: telleroo-webhooks-asyncapi
common:
- group: commercial
  href: https://artifacts.apis.io/telleroo/plans/telleroo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/telleroo-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.telleroo.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.telleroo.com/api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.telleroo.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.telleroo.com/#introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://www.telleroo.com/api
- group: operate
  title: ''
  type: Support
  url: http://help.telleroo.com/en/
- group: operate
  title: ''
  type: HelpCenter
  url: http://help.telleroo.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.telleroo.com/blog-feed
- group: operate
  title: ''
  type: StatusPage
  url: https://status.telleroo.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.telleroo.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.telleroo.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.telleroo.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.telleroo.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.telleroo.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/telleroo/llms/telleroo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/telleroo-llms.txt
- group: auth
  href: https://artifacts.apis.io/telleroo/authentication/telleroo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/telleroo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/telleroo/scopes/telleroo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/telleroo-scopes.yml
- group: design
  href: https://artifacts.apis.io/telleroo/conventions/telleroo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/telleroo-conventions.yml
- group: design
  href: https://artifacts.apis.io/telleroo/conventions/telleroo-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/telleroo-conventions.yml
- group: design
  href: https://artifacts.apis.io/telleroo/errors/telleroo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/telleroo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/telleroo/lifecycle/telleroo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/telleroo-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/telleroo/lifecycle/telleroo-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/telleroo-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/telleroo/sandbox/telleroo-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/telleroo-sandbox.yml
- group: design
  href: https://artifacts.apis.io/telleroo/conformance/telleroo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/telleroo-conformance.yml
- group: design
  href: https://artifacts.apis.io/telleroo/data-model/telleroo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/telleroo-data-model.yml
- group: auth
  href: https://artifacts.apis.io/telleroo/security/telleroo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/telleroo-domain-security.yml
- group: docs
  href: https://artifacts.apis.io/telleroo/asyncapi/telleroo-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/telleroo-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/telleroo/asyncapi/telleroo-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/telleroo-webhooks-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/telleroo/mcp/telleroo-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/telleroo-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/telleroo/terms/telleroo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/telleroo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/telleroo/privacy/telleroo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/telleroo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/telleroo/eligibility/telleroo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/telleroo-eligibility.yml
created: '2026-07-17'
description: 'Telleroo is a UK bulk payments platform that automates supplier and payroll payments for businesses, accountants and bookkeepers. It provisions a ring-fenced e-money wallet in the customer''s name and sends bulk Faster Payments 24/7 (including bank holidays), plus international payments in 25+ currencies over SEPA, ACH and SWIFT. Built-in fraud controls include Confirmation of Payee, new/updated payee alerts and multi-level approval workflows, and it integrates with accounting and payroll software such as Xero, QuickBooks, Employment Hero and Staffology. Telleroo exposes two RESTful APIs: a Business API (v1, token auth) for automating outbound payments from your own account, and a Partner/Embedded Payments API (v3, OAuth 2.0) for building pay runs into your own platform on behalf of client companies. Both support idempotent requests, real-time webhooks and a dedicated sandbox environment.'
finops:
- has_sources: true
  method: derived
  name: Telleroo Finops
  primary_unit: subscription
  service_category: ''
  slug: telleroo-finops
  template: false
image: https://www.telleroo.com/favicon.ico
layout: provider
modified: '2026-07-21'
name: Telleroo
nav: Providers
network: true
overview: 'Telleroo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Bulk Payments, Payroll, and Faster Payments.


  The Telleroo catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Telleroo''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 26 more developer resources.'
plans:
- name: Telleroo Plans Pricing
  plan_count: 7
  slug: telleroo-plans-pricing
- name: Telleroo Price Estimates
  plan_count: 0
  slug: telleroo-price-estimates
random_paper: 30
scopes:
- name: Telleroo Scopes
  scope_count: 1
  slug: telleroo-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 50.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.62
      facet: regulatory
      mean: 20.4
      score: 24.5
      weight: 0.15
    base: 50.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.88
  coverage:
    artifact_dirs: 27
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 59.3
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 50.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/telleroo/telleroo-2026-08-17T082305.png
security:
- kind: authentication
  name: Telleroo Authentication
  slug: telleroo-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Telleroo Domain Security
  slug: telleroo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: telleroo
tags:
- Company
- Payments
- Bulk Payments
- Payroll
- Faster Payments
- E-Money
- Fintech
- Banking
- International Payments
- Embedded Finance
website: https://www.telleroo.com
---
