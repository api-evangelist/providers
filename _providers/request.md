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
  - rate-limits
  - security
  - sandbox
  - '{''url'': ''https://www.request.finance/'', ''status'': 302, ''note'': ''declared website redirects to https://www.requestfinance.com/ — a different registrable domain (request.finance -> requestfinance.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: true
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
    error_semantics: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Accounts Payable and Receivable REST API for issuing invoices, accepting crypto and fiat payments, running payroll, and managing organizations and clients. JSON request and response bodies, Bearer
  name: Request Finance AP and AR API
  slug: request-finance-ap-and-ar-api
artifact_total: 12
asyncapis:
- description: ''
  name: Request Webhooks
  slug: request-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/request/plans/request-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/request-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/request/mcp/request-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/request-mcp.yml
- group: auth
  href: https://artifacts.apis.io/request/security/request-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/request-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/request/security/request-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/request-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.request.finance/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.request.finance/developers/apps
- group: docs
  title: ''
  type: Documentation
  url: https://docs.request.finance/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.request.finance/invoices
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.request.finance/getting-started
- group: agent
  href: https://artifacts.apis.io/request/llms/request-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/request-llms.txt
- group: operate
  title: ''
  type: StatusPage
  url: https://status.request.finance/
- group: operate
  title: ''
  type: Support
  url: mailto:support@request.finance
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.request.finance/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RequestFinance
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/request-finance/workspace/request-finance-api-public/
- group: start
  title: ''
  type: SignUp
  url: https://app.request.finance/
- group: agent
  href: https://artifacts.apis.io/request/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/request/asyncapi/request-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/request-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/request/authentication/request-authentication.yml
  title: ''
  type: Authentication
  url: authentication/request-authentication.yml
- group: auth
  href: https://artifacts.apis.io/request/scopes/request-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/request-scopes.yml
- group: start
  href: https://artifacts.apis.io/request/sandbox/request-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/request-sandbox.yml
- group: design
  href: https://artifacts.apis.io/request/conventions/request-conventions.yml
  title: ''
  type: Conventions
  url: conventions/request-conventions.yml
- group: design
  href: https://artifacts.apis.io/request/lifecycle/request-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/request-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/request/lifecycle/request-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/request-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/request/conformance/request-conformance.yml
  title: ''
  type: Conformance
  url: conformance/request-conformance.yml
- group: auth
  href: https://artifacts.apis.io/request/security/request-trust-center.yml
  title: ''
  type: Compliance
  url: security/request-trust-center.yml
- group: design
  href: https://artifacts.apis.io/request/data-model/request-data-model.yml
  title: ''
  type: DataModel
  url: data-model/request-data-model.yml
- group: operate
  href: https://artifacts.apis.io/request/rate-limits/request-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/request-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/request/compliance/request-compliance.yml
  title: ''
  type: Attestations
  url: compliance/request-compliance.yml
created: '2026-07-17'
description: Request Finance is a crypto and fiat invoicing, payments, and payroll platform that lets businesses issue invoices, accept payments in crypto and fiat, pay contractors and employees, and manage accounts payable and receivable. Its Accounts Payable and Receivable (AP/AR) REST API lets developers programmatically create and send invoices, run off-chain and on-chain payroll payments, track invoice status without polling blockchains or bank accounts, manage organizations and clients, and download invoice PDFs. Invoices are settled through the Request Network protocol across many EVM chains and stablecoins, with crypto-to-fiat settlement via banking partners. The API uses Bearer authentication (API keys for quick starts, OAuth 2.0 / OIDC via Auth0 for production), real-time webhooks with HMAC-signed payloads, and a Sepolia testnet sandbox. Request Finance is backed by Balderton Capital.
finops:
- has_sources: true
  method: derived
  name: Request Finance Finops
  primary_unit: top-up
  service_category: ''
  slug: request-finops
  template: false
image: https://www.request.finance/
layout: provider
modified: '2026-07-20'
name: Request Finance
nav: Providers
network: true
overview: 'Request Finance is listed with 1 API on the [APIs.io](https://apis.io/) network: AP and AR API. Tagged areas include Company, Payments, Invoicing, Cryptocurrency, and Web3.


  The Request Finance catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Request Finance''s developer surface includes documentation, API reference, getting-started guide, support, signup flow, authentication, sandbox, and 22 more developer resources.'
plans:
- name: Request Finance Plans Pricing
  plan_count: 8
  slug: request-plans-pricing
- name: Request Finance Price Estimates
  plan_count: 0
  slug: request-price-estimates
random_paper: 17
rate_limits:
- limit_count: 3
  name: Request Finance Rate Limits
  slug: request-rate-limits
scopes:
- name: Request Finance Scopes
  scope_count: 5
  slug: request-scopes
  summary_line: 5 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 49.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 19.5
      score: 25.1
      weight: 0.15
    base: 48.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.96
  coverage:
    artifact_dirs: 22
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 61.9
  previous_composite: 49.0
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/request/request-2026-08-17T081526.png
security:
- kind: authentication
  name: Request Finance Authentication
  slug: request-authentication
  summary_line: apiKey/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Request Finance Domain Security
  slug: request-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Request Finance Trust Center
  slug: request-trust-center
  summary_line: SOC 2
skill_count: 2
skills:
- name: Create and send a crypto/fiat invoice
  slug: request-create-and-send-invoice
  url: https://artifacts.apis.io/request/skills/request-create-and-send-invoice.md
- name: Run a payroll payment
  slug: request-run-payroll-payment
  url: https://artifacts.apis.io/request/skills/request-run-payroll-payment.md
slug: request
tags:
- Company
- Payments
- Invoicing
- Cryptocurrency
- Web3
- Payroll
- Stablecoins
- Accounts Payable
- Accounts Receivable
- Fintech
- Blockchain
- REST API
website: https://www.request.finance/
---
