---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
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
    error_semantics: documented
    event_surface_described: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for TRON Energy and Bandwidth rental, energy subscriptions, and AML crypto checks. Endpoints include Get Services, Check Balance, Estimate Energy, Address Info, Calculate Resource Cost, Creat
  name: TronZap REST API
  slug: tronzap-rest-api
- description: Fully public, unauthenticated Orders API for non-custodial wallet integrations. Four operations — POST /v1/orders/calculate (a true dry run whose total is guaranteed to equal the order amount), POST /
  name: TronZap Wallet Orders API
  slug: tronzap-wallet-orders-api
artifact_total: 11
collections:
- collection_type: postman
  name: Tron Energy API by TronZap.com
  slug: postman-tronzap
common:
- group: company
  title: ''
  type: Website
  url: https://www.tronzap.com/
- group: auth
  href: https://artifacts.apis.io/tronzap/security/tronzap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tronzap-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tronzap.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tronzap.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tronzap.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs-wallets.tronzap.com/getting-started.html
- group: operate
  title: ''
  type: Support
  url: https://tronzap.com/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tron-energy-market
- group: commercial
  title: ''
  type: Pricing
  url: https://tronzap.com/b2b
- group: start
  title: ''
  type: SignUp
  url: https://dash.tronzap.com/register
- group: start
  title: ''
  type: Login
  url: https://dash.tronzap.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tronzap.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tronzap.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://tronzap.com/learn
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/tron-energy/tronzap-com/overview
- group: agent
  href: https://artifacts.apis.io/tronzap/llms/tronzap-llms.txt
  title: TronZap llms.txt, harvested verbatim from https://tronzap.com/llms.txt
  type: LLMsTxt
  url: llms/tronzap-llms.txt
- group: build
  href: https://artifacts.apis.io/tronzap/packages/tronzap-packages.yml
  title: ''
  type: Packages
  url: packages/tronzap-packages.yml
- group: build
  href: https://artifacts.apis.io/tronzap/packages/tronzap-packages.yml
  title: Four official MIT SDKs - PHP, Node.js, Python, Go
  type: SDKs
  url: packages/tronzap-packages.yml
- group: design
  href: https://artifacts.apis.io/tronzap/conventions/tronzap-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tronzap-conventions.yml
- group: design
  href: https://artifacts.apis.io/tronzap/errors/tronzap-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tronzap-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/tronzap/authentication/tronzap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tronzap-authentication.yml
- group: operate
  href: https://artifacts.apis.io/tronzap/rate-limits/tronzap-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tronzap-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tronzap/plans/tronzap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tronzap-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tronzap/lifecycle/tronzap-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tronzap-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tronzap/conformance/tronzap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tronzap-conformance.yml
- group: design
  href: https://artifacts.apis.io/tronzap/data-model/tronzap-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tronzap-data-model.yml
- group: agent
  href: https://artifacts.apis.io/tronzap/mcp/tronzap-mcp.yml
  title: Candidate tool list only - TronZap publishes no MCP server
  type: X-MCPServerCandidate
  url: mcp/tronzap-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tronzap/skills/_index.yml
  title: Three packaged Agent Skills grounded in the published TronZap reference
  type: AgentSkill
  url: skills/_index.yml
created: '2026-08-30'
description: API-first TRON-network infrastructure provider offering automated TRON Energy and Bandwidth rental, energy subscriptions, and AML crypto checks to reduce USDT (TRC-20) transfer costs via delegation to non-custodial wallets.
finops:
- has_sources: true
  method: derived
  name: TronZap Finops
  primary_unit: ''
  service_category: ''
  slug: tronzap-finops
  template: true
image: https://tronzap.com/images/logo-1200x630.png
layout: provider
modified: '2026-08-30'
name: TronZap
nav: Providers
network: true
overview: 'TronZap is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 1 more. Tagged areas include Blockchain, Cryptocurrency, TRON, DeFi Infrastructure, and Stablecoins.


  TronZap''s developer surface includes documentation, API reference, getting-started guide, support, pricing, signup flow, engineering blog, and 21 more developer resources.'
plans:
- name: TronZap Plans Pricing
  plan_count: 2
  slug: tronzap-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 3
  name: TronZap Rate Limits
  slug: tronzap-rate-limits
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    base: 37.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.64
  coverage:
    artifact_dirs: 24
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 66.9
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 37.6
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tronzap/tronzap-2026-09-02T164311.png
security:
- kind: authentication
  name: TronZap Authentication
  slug: tronzap-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: TronZap Domain Security
  slug: tronzap-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 3
skills:
- name: tronzap-aml-screen-tron-address
  slug: tronzap-aml-screen-tron-address
  url: https://artifacts.apis.io/tronzap/skills/tronzap-aml-screen-tron-address.md
- name: tronzap-rent-energy-for-usdt-transfer
  slug: tronzap-rent-energy-for-usdt-transfer
  url: https://artifacts.apis.io/tronzap/skills/tronzap-rent-energy-for-usdt-transfer.md
- name: tronzap-wallet-orders-public-api
  slug: tronzap-wallet-orders-public-api
  url: https://artifacts.apis.io/tronzap/skills/tronzap-wallet-orders-public-api.md
slug: tronzap
tags:
- Blockchain
- Cryptocurrency
- TRON
- DeFi Infrastructure
- Stablecoins
- USDT
- TRC-20
- Resource marketplace
- Payments
- Fees optimization
- Web3
- DeFi
- Payouts
- Compliance
- AML
- Developer Tools
- SDK
website: https://www.tronzap.com/
---
