---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
api_count: 1
apis:
- description: The El Dorado onramp/offramp trading API for converting between Latin American fiat currencies and crypto (USDT on Arbitrum). Create buy/sell quotes and orders, manage KYC, and fetch supported currenc
  name: El Dorado API
  slug: el-dorado-api
artifact_total: 6
asyncapis:
- description: ''
  name: Eldorado Webhooks
  slug: eldorado-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://eldorado.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.eldorado.io/
- group: docs
  title: ''
  type: Documentation
  url: https://api.eldorado.io/
- group: docs
  title: ''
  type: APIReference
  url: https://api.eldorado.io/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://api.eldorado.io/guides/quick-start
- group: start
  title: ''
  type: Sandbox
  url: https://api.eldorado.io/guides/sandbox
- group: company
  title: ''
  type: Blog
  url: https://eldorado.io/en/blog
- group: start
  title: ''
  type: SignUp
  url: https://eldorado.io/en/api
- group: operate
  title: ''
  type: Support
  url: mailto:api@eldorado.io
- group: auth
  href: https://artifacts.apis.io/eldorado/authentication/eldorado-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eldorado-authentication.yml
- group: design
  href: https://artifacts.apis.io/eldorado/conventions/eldorado-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eldorado-conventions.yml
- group: design
  href: https://artifacts.apis.io/eldorado/errors/eldorado-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eldorado-problem-types.yml
- group: start
  href: https://artifacts.apis.io/eldorado/sandbox/eldorado-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/eldorado-sandbox.yml
- group: design
  href: https://artifacts.apis.io/eldorado/components/eldorado-components.yml
  title: ''
  type: Components
  url: components/eldorado-components.yml
- group: design
  href: https://artifacts.apis.io/eldorado/data-model/eldorado-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eldorado-data-model.yml
- group: design
  href: https://artifacts.apis.io/eldorado/lifecycle/eldorado-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/eldorado-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/eldorado/asyncapi/eldorado-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/eldorado-webhooks.yml
- group: design
  href: https://artifacts.apis.io/eldorado/conformance/eldorado-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eldorado-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eldorado/mcp/eldorado-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/eldorado-mcp.yml
- group: agent
  href: https://artifacts.apis.io/eldorado/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/eldorado/llms/eldorado-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eldorado-llms.txt
- group: auth
  href: https://artifacts.apis.io/eldorado/security/eldorado-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eldorado-domain-security.yml
created: '2026-07-17'
description: El Dorado is a stablecoin-powered payments SuperApp for Latin America whose public API provides crypto onramp/offramp (buy and sell) infrastructure across Argentina, Brazil, Colombia, Peru, Bolivia, Panama, Paraguay, the Dominican Republic and more. The API lets partners create buy and sell quotes and orders that convert between local fiat currencies (USD, ARS, BRL, COP, PEN and others) and crypto (settled in USDT on Arbitrum), with built-in KYC verification, 80+ local payment methods, and an embeddable Exchange Widget for no-code or low-code integration. Authentication uses per-partner ClientID and ReferralID headers plus a JWT bearer token obtained via an OTP login flow. El Dorado is backed by Multicoin Capital, Coinbase Ventures and Berkeley SkyDeck and has surpassed 500,000 users.
image: https://api.eldorado.io/img/index/og_image.jpg
layout: provider
modified: '2026-07-19'
name: Eldorado
nav: Providers
network: true
overview: 'Eldorado is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Stablecoins, Payments, and On-Ramp.


  The Eldorado catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Eldorado''s developer surface includes documentation, API reference, getting-started guide, sandbox, engineering blog, signup flow, support, and 15 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 19.5
      score: 12.4
      weight: 0.15
    base: 24.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.65
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 20.3
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 23.6
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eldorado/eldorado-2026-07-25T213057.png
security:
- kind: authentication
  name: Eldorado Authentication
  slug: eldorado-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Eldorado Domain Security
  slug: eldorado-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: Buy crypto with local fiat (onramp)
  slug: eldorado-buy-crypto-onramp
  url: https://artifacts.apis.io/eldorado/skills/eldorado-buy-crypto-onramp.md
- name: Sell crypto for local fiat (offramp)
  slug: eldorado-sell-crypto-offramp
  url: https://artifacts.apis.io/eldorado/skills/eldorado-sell-crypto-offramp.md
slug: eldorado
tags:
- Company
- Web3
- Stablecoins
- Payments
- On-Ramp
- Off-Ramp
- Cryptocurrency
- Latin America
- KYC
- Compliance
- Fintech
- Trading
website: https://eldorado.io
---
