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
  - scopes
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 71.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.mollie.com
  baseurl_source: declared
  description: The Mollie API is a REST API using HAL (application/hal+json) over HTTPS at api.mollie.com. It covers 124 documented operations across 33 API groups — Payments, Payment Links, Refunds, Chargebacks, Ca
  name: Mollie API
  phrasing_intents:
  - id: oauth-generate-tokens
    intent: Exchange an OAuth code for access tokens
    question: How does my Mollie Connect app swap an authorization code for an access token?
  - id: oauth-revoke-tokens
    intent: Revoke an OAuth access or refresh token
    question: Can I revoke an OAuth token so my app loses access to a merchant account?
  - id: list-balances
    intent: List my account balances
    question: Which balances does my account hold across currencies?
  - id: get-balance
    intent: Get a specific balance
    question: How much is currently available versus pending in one of my balances?
  - id: get-primary-balance
    intent: Get my primary balance
    question: What is in my primary balance right now?
  - id: get-balance-report
    intent: Get a balance report for a period
    question: Can I get a summary of what moved in and out of a balance over a date range?
  - id: list-balance-transactions
    intent: List the transactions on a balance
    question: Which individual movements made up the changes to one of my balances?
  - id: list-settlements
    intent: List my settlements
    question: Which payouts has Mollie settled to my bank account so far?
  phrasing_ops: 124
  slug: mollie-api
- description: Mollie's official hosted Model Context Protocol server at mcp.mollie.com/mcp. It exposes Mollie API capabilities to AI agents over streamable HTTP, authenticated with an OAuth 2.0 advanced access toke
  name: Mollie MCP Server
  slug: mollie-mcp
artifact_total: 17
asyncapis:
- description: ''
  name: Mollie Webhooks
  slug: mollie-webhooks
common:
- group: other
  href: https://artifacts.apis.io/mollie/capabilities/mollie-capability-edges.yml
  title: Mollie Business Capability Map
  type: CapabilityMap
  url: capabilities/mollie-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/mollie/plans/mollie-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mollie-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/mollie/security/mollie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mollie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mollie.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.mollie.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mollie.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mollie.com/reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mollie.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.mollie.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.mollie.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mollie
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mollie.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://my.mollie.com/dashboard/signup
- group: start
  title: ''
  type: Login
  url: https://my.mollie.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mollie.com/legal/user-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mollie.com/legal/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/molliedev/mollie-api/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mollie.com/
- group: design
  href: https://artifacts.apis.io/mollie/lifecycle/mollie-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mollie-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/mollie/changelog/mollie-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mollie-changelog.yml
- group: build
  href: https://artifacts.apis.io/mollie/packages/mollie-packages.yml
  title: ''
  type: Packages
  url: packages/mollie-packages.yml
- group: build
  href: https://artifacts.apis.io/mollie/packages/mollie-packages.yml
  title: ''
  type: SDKs
  url: packages/mollie-packages.yml
- group: agent
  href: https://artifacts.apis.io/mollie/well-known/mollie-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mollie-well-known.yml
- group: auth
  href: https://artifacts.apis.io/mollie/well-known/mollie-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mollie-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.mollie.com/legal/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/mollie/security/mollie-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mollie-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mollie/security/mollie-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mollie-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.mollie.com/security
- group: design
  href: https://artifacts.apis.io/mollie/conformance/mollie-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mollie-conformance.yml
- group: start
  href: https://artifacts.apis.io/mollie/sandbox/mollie-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mollie-sandbox.yml
- group: design
  href: https://artifacts.apis.io/mollie/components/mollie-components.yml
  title: ''
  type: Components
  url: components/mollie-components.yml
- group: agent
  href: https://artifacts.apis.io/mollie/llms/mollie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mollie-llms.txt
- group: agent
  href: https://artifacts.apis.io/mollie/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.mollie.com/changelog
- group: auth
  href: https://artifacts.apis.io/mollie/authentication/mollie-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mollie-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mollie/scopes/mollie-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mollie-scopes.yml
- group: design
  href: https://artifacts.apis.io/mollie/conventions/mollie-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mollie-conventions.yml
- group: design
  href: https://artifacts.apis.io/mollie/conventions/mollie-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mollie-conventions.yml
- group: design
  href: https://artifacts.apis.io/mollie/errors/mollie-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mollie-problem-types.yml
- group: build
  href: https://artifacts.apis.io/mollie/errors/mollie-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/mollie-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/mollie/asyncapi/mollie-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mollie-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mollie/data-model/mollie-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mollie-data-model.yml
- group: agent
  href: https://artifacts.apis.io/mollie/mcp/mollie-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mollie-mcp.yml
- group: build
  href: https://artifacts.apis.io/mollie/mcp/mollie-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/mollie-tool-crosswalk.yml
- group: docs
  href: https://artifacts.apis.io/mollie/openapi/mollie-openapi-original.yml
  title: ''
  type: OpenAPI
  url: openapi/mollie-openapi-original.yml
- group: commercial
  href: https://artifacts.apis.io/mollie/terms/mollie-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mollie-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mollie/privacy/mollie-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mollie-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mollie/compliance/mollie-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mollie-compliance.yml
- group: other
  href: https://artifacts.apis.io/mollie/eligibility/mollie-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mollie-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mollie/ai
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mollie/Shopware6
created: '2026-08-01'
description: Mollie B.V. is a Dutch payment service provider headquartered in Amsterdam that lets businesses across Europe accept online, point-of-sale and recurring payments through a single REST API and hosted checkout. The Mollie API is an HTTP+HAL (application/hal+json) interface at api.mollie.com covering Payments, Payment Links, Refunds, Chargebacks, Captures, Customers, Mandates, Subscriptions, Methods, Sessions, Terminals, Balances, Settlements, Payouts, Invoices, Sales Invoices, Business Accounts, Transfers, Onboarding, Capabilities, Clients, Client Links, Profiles, Organizations, Permissions, Delayed Routing, Verify Payee, Wallets, Webhooks and Webhook Events. Mollie supports European payment methods including iDEAL, Bancontact, SEPA Direct Debit, Klarna, PayPal, Apple Pay, Google Pay, BLIK, Przelewy24, TWINT, Vipps, MobilePay, Swish and cards. Mollie publishes an OpenAPI 3.1 specification, official SDKs for PHP, Node/TypeScript, Python, Ruby, Go, Java and C#/.NET, an OAuth 2.0
  Connect platform for marketplaces, next-gen webhook subscriptions, and a hosted Model Context Protocol server plus an official agent toolkit and Agent Skill for AI-driven integrations.
finops:
- has_sources: true
  method: derived
  name: Mollie Finops
  primary_unit: hardware
  service_category: ''
  slug: mollie-finops
  template: false
image: https://www.mollie.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.mollie.com over HTTP.
  name: Mollie MCP Server
  slug: mollie
modified: '2026-08-01'
name: Mollie
nav: Providers
network: true
overview: 'Mollie is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Fintech, Financial Services, and Checkout.


  The Mollie catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Mollie''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 44 more developer resources.'
plans:
- name: Mollie Plans Pricing
  plan_count: 10
  slug: mollie-plans-pricing
- name: Mollie Price Estimates
  plan_count: 0
  slug: mollie-price-estimates
random_paper: 2
scopes:
- name: Mollie Scopes
  scope_count: 61
  slug: mollie-scopes
  summary_line: 61 scopes · authorizationCode
score:
  band: exemplar
  composite: 68.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.31
      facet: regulatory
      mean: 19.5
      score: 54.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.68
  coverage:
    artifact_dirs: 36
    catalog_earned: 54.0
    catalog_earned_first_party: 12.0
    catalog_gap: 61.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 24.2
    contract_quality: 63.4
    developer_ergonomics: 60.5
    discoverability: 85.0
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 68.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: EU
      standard: psd2
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 54.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mollie/mollie-2026-08-07T184112.png
security:
- kind: authentication
  name: Mollie Authentication
  slug: mollie-authentication
  summary_line: http/oauth2 · 4 schemes
- kind: domain-security
  name: Mollie Domain Security
  slug: mollie-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Mollie Vulnerability Disclosure
  slug: mollie-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Mollie Trust Center
  slug: mollie-trust-center
  summary_line: SOC 2 Type 2, PCI-DSS Level 1, ISAE 3402 Type 2, GDPR
skill_count: 5
skills:
- name: mollie-accept-a-payment
  slug: mollie-accept-a-payment
  url: https://artifacts.apis.io/mollie/skills/mollie-accept-a-payment.md
- name: mollie-connect-onboarding
  slug: mollie-connect-onboarding
  url: https://artifacts.apis.io/mollie/skills/mollie-connect-onboarding.md
- name: mollie-integration
  slug: mollie-integration
  url: https://artifacts.apis.io/mollie/skills/mollie-integration.md
- name: mollie-recurring-and-subscriptions
  slug: mollie-recurring-and-subscriptions
  url: https://artifacts.apis.io/mollie/skills/mollie-recurring-and-subscriptions.md
- name: mollie-refund-and-reconcile
  slug: mollie-refund-and-reconcile
  url: https://artifacts.apis.io/mollie/skills/mollie-refund-and-reconcile.md
slug: mollie
tags:
- Company
- Payments
- Fintech
- Financial Services
- Checkout
- E-Commerce
- Subscription
- Point-of-Sale
- Europe
- Netherlands
- Payment Processing
website: https://www.mollie.com/
---
