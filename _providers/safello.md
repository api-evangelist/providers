---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.6
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Safello Agentic Access
  operation_count: 52
  slug: safello-agentic-access
  summary_line: 52 operations · 21 acting
api_count: 2
apis:
- baseURL: https://app.safello.com
  baseurl_source: contract
  description: Account management
  name: Safello Account API
  slug: safello-account-api
- baseURL: https://app.safello.com
  baseurl_source: contract
  description: Authentication flow
  name: Safello Auth API
  slug: safello-auth-api
- baseURL: https://api.safello.com
  baseurl_source: declared
  description: User's compliance information/status
  name: Safello Compliance API
  slug: safello-compliance-api
- baseURL: https://api.safello.com
  baseurl_source: declared
  description: Market endpoints
  name: Safello Market API
  slug: safello-market-api
- baseURL: https://app.safello.com
  baseurl_source: contract
  description: Buy and sell crypto
  name: Safello Orders API
  slug: safello-orders-api
- baseURL: https://app.safello.com
  baseurl_source: contract
  description: Price endpoints
  name: Safello Prices API
  slug: safello-prices-api
- baseURL: https://app.safello.com
  baseurl_source: contract
  description: User's wallet
  name: Safello Wallet API
  slug: safello-wallet-api
arazzos:
- description: Verify buy compliance, quote fees, create a buy order, and poll it to completion.
  name: Safello — buy cryptocurrency
  slug: safello-buy-crypto
- description: BankID auth, email verification, terms acceptance, and KYC to reach a trade-ready customer.
  name: Safello — onboard a customer with BankID
  slug: safello-onboard-customer
artifact_total: 26
collections:
- collection_type: open
  name: Safello account API
  slug: open-safello-account-api
- collection_type: open
  name: Safello account auth API
  slug: open-safello-auth-api
- collection_type: open
  name: Safello account compliance API
  slug: open-safello-compliance-api
- collection_type: open
  name: Safello account market API
  slug: open-safello-market-api
- collection_type: open
  name: Safello account orders API
  slug: open-safello-orders-api
- collection_type: open
  name: Safello account prices API
  slug: open-safello-prices-api
- collection_type: open
  name: Safello account wallet API
  slug: open-safello-wallet-api
common:
- group: other
  href: https://artifacts.apis.io/safello/capabilities/safello-capability-edges.yml
  title: Safello Business Capability Map
  type: CapabilityMap
  url: capabilities/safello-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/safello/overlays/safello-institutional-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/safello-institutional-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://safello.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://safello.github.io/safello-api/docs/intro
- group: docs
  title: ''
  type: Documentation
  url: https://safello.github.io/safello-api/docs/intro
- group: docs
  title: ''
  type: APIReference
  url: https://safello.github.io/safello-api/api
- group: start
  title: ''
  type: GettingStarted
  url: https://safello.github.io/safello-api/docs/getting-started/getting-started-intro
- group: operate
  title: ''
  type: Support
  url: https://help.safello.com/en/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/safello
- group: commercial
  title: ''
  type: Pricing
  url: https://help.safello.com/en/articles/166728-what-are-safello-s-fees
- group: start
  title: ''
  type: SignUp
  url: https://app.safello.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://safello.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://safello.com/legal/privacy
- group: auth
  href: https://artifacts.apis.io/safello/authentication/safello-authentication.yml
  title: ''
  type: Authentication
  url: authentication/safello-authentication.yml
- group: auth
  href: https://artifacts.apis.io/safello/scopes/safello-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/safello-scopes.yml
- group: design
  href: https://artifacts.apis.io/safello/conventions/safello-conventions.yml
  title: ''
  type: Conventions
  url: conventions/safello-conventions.yml
- group: design
  href: https://artifacts.apis.io/safello/errors/safello-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/safello-error-codes.yml
- group: design
  href: https://artifacts.apis.io/safello/errors/safello-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/safello-problem-types.yml
- group: design
  href: https://artifacts.apis.io/safello/data-model/safello-data-model.yml
  title: ''
  type: DataModel
  url: data-model/safello-data-model.yml
- group: design
  href: https://artifacts.apis.io/safello/lifecycle/safello-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/safello-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/safello/sandbox/safello-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/safello-sandbox.yml
- group: design
  href: https://artifacts.apis.io/safello/conformance/safello-conformance.yml
  title: ''
  type: Conformance
  url: conformance/safello-conformance.yml
- group: agent
  href: https://artifacts.apis.io/safello/well-known/safello-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/safello-well-known.yml
- group: agent
  href: https://artifacts.apis.io/safello/mcp/safello-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/safello-mcp.yml
- group: agent
  href: https://artifacts.apis.io/safello/llms/safello-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/safello-llms.txt
- group: agent
  href: https://artifacts.apis.io/safello/agentic-access/safello-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/safello-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/safello/security/safello-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/safello-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/safello/security/safello-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/safello-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://safello.com/security-bug-bounty
- group: agent
  href: https://artifacts.apis.io/safello/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/safello/arazzo/safello-onboard-customer.yml
  title: Onboard a customer with BankID
  type: Arazzo
  url: arazzo/safello-onboard-customer.yml
- group: design
  href: https://artifacts.apis.io/safello/arazzo/safello-buy-crypto.yml
  title: Buy cryptocurrency
  type: Arazzo
  url: arazzo/safello-buy-crypto.yml
- group: other
  href: https://artifacts.apis.io/safello/privacy/safello-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/safello-privacy-policy.yml
created: '2026-07-17'
description: Safello is a Swedish cryptocurrency brokerage founded in 2013, registered with the Swedish Financial Supervisory Authority (Finansinspektionen) and listed on Nasdaq First North Growth Market since 2021. It lets people buy, sell, trade, and store digital assets, and exposes a "Cryptocurrency as a Service" (CaaS) Institutional API so third-party organisations can embed crypto buying/selling, BankID customer onboarding, KYC and compliance verification, market data, order management, and wallet balances. The v2 Institutional API (base https://api.safello.com) uses OAuth2 with client-credentials, authorization-code, and a custom Swedish BankID grant, plus a staging environment at api.s4f3.io for testing.
image: https://framerusercontent.com/images/vWXBsKx9A6eh2AJFSk6wXzmHYNo.png
layout: provider
modified: '2026-07-21'
name: Safello
nav: Providers
network: true
overview: 'Safello publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Auth API, Compliance API, and 4 more. Tagged areas include Company, Fintech, Cryptocurrency, Bitcoin, and Brokerage.


  The Safello catalog on APIs.io includes 1 Spectral governance ruleset.


  Safello''s developer surface includes documentation, API reference, getting-started guide, support, pricing, signup flow, authentication, and 26 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Safello API Rules
  rule_count: 58
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 14
  slug: safello-rules
scopes:
- name: Safello Scopes
  scope_count: 8
  slug: safello-scopes
  summary_line: 8 scopes · urn:safello:params:oauth:grant-type:bankid/clientCredentials/authorizationCode
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 19.5
      score: 36.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 48.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.22
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 31.8
    contract_quality: 58.4
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 36.8
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/safello/safello-2026-08-17T081705.png
security:
- kind: authentication
  name: Safello Authentication
  slug: safello-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Safello Domain Security
  slug: safello-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Safello Vulnerability Disclosure
  slug: safello-vulnerability-disclosure
  summary_line: contact published
skill_count: 4
skills:
- name: Place a Safello buy order
  slug: safello-buy-crypto
- name: Read Safello market data
  slug: safello-market-data
- name: Onboard a Safello customer with BankID
  slug: safello-onboard-customer-bankid
- name: Place a Safello sell order
  slug: safello-sell-crypto
slug: safello
tags:
- Company
- Fintech
- Cryptocurrency
- Bitcoin
- Brokerage
- Payments
- Sweden
- Trading
- KYC
- BankID
- Financial Services
website: https://safello.com
---
