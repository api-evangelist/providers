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
  - '{''url'': ''https://brl.xyz'', ''status'': 301, ''note'': ''declared website redirects to https://www.crown-brlv.com/ — a different registrable domain (brl.xyz -> crown-brlv.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: BRL Agentic Access
  operation_count: 65
  slug: brl-agentic-access
  summary_line: 65 operations · 27 acting
api_count: 1
apis:
- baseURL: https://app.crown-brlv.com
  baseurl_source: declared
  description: The Accounts API from BRL — 27 operation(s) for accounts.
  name: BRL Accounts API
  slug: brl-accounts-api
- baseURL: https://app.crown-brlv.com
  baseurl_source: declared
  description: The Assets API from BRL — 4 operation(s) for assets.
  name: BRL Assets API
  slug: brl-assets-api
- baseURL: https://app.crown-brlv.com
  baseurl_source: declared
  description: The Claims API from BRL — 2 operation(s) for claims.
  name: BRL Claims API
  slug: brl-claims-api
- baseURL: https://app.crown-brlv.com
  baseurl_source: declared
  description: The Nft Transfers API from BRL — 1 operation(s) for nft transfers.
  name: BRL Nft Transfers API
  slug: brl-nft-transfers-api
- baseURL: https://app.crown-brlv.com
  baseurl_source: declared
  description: The Orders API from BRL — 2 operation(s) for orders.
  name: BRL Orders API
  slug: brl-orders-api
- baseURL: https://app.crown-brlv.com
  baseurl_source: declared
  description: The Quotes API from BRL — 1 operation(s) for quotes.
  name: BRL Quotes API
  slug: brl-quotes-api
- baseURL: https://app.crown-brlv.com
  baseurl_source: declared
  description: The Tax Exemption API from BRL — 1 operation(s) for tax exemption.
  name: BRL Tax Exemption API
  slug: brl-tax-exemption-api
- baseURL: https://app.crown-brlv.com
  baseurl_source: declared
  description: The Transfers API from BRL — 1 operation(s) for transfers.
  name: BRL Transfers API
  slug: brl-transfers-api
- baseURL: https://app.crown-brlv.com
  baseurl_source: declared
  description: The Wallets API from BRL — 4 operation(s) for wallets.
  name: BRL Wallets API
  slug: brl-wallets-api
- baseURL: https://app.crown-brlv.com
  baseurl_source: declared
  description: The Withdrawals API from BRL — 2 operation(s) for withdrawals.
  name: BRL Withdrawals API
  slug: brl-withdrawals-api
- baseURL: https://app.crown-brlv.com
  baseurl_source: declared
  description: The Crown API & Webhooks API from BRL — 0 operation(s) for crown api & webhooks.
  name: BRL Crown API & Webhooks API
  slug: brl-crown-api-webhooks-api
artifact_total: 26
asyncapis:
- description: ''
  name: Brl Webhooks
  slug: brl-webhooks
collections:
- collection_type: open
  name: Crown API & Webhooks Accounts API
  slug: open-brl-accounts-api
- collection_type: open
  name: Crown API & Webhooks Accounts Assets API
  slug: open-brl-assets-api
- collection_type: open
  name: Crown API & Webhooks Accounts Claims API
  slug: open-brl-claims-api
- collection_type: open
  name: Crown API & Webhooks Accounts Nft Transfers API
  slug: open-brl-nft-transfers-api
- collection_type: open
  name: Crown API & Webhooks Accounts Orders API
  slug: open-brl-orders-api
- collection_type: open
  name: Crown API & Webhooks Accounts Quotes API
  slug: open-brl-quotes-api
- collection_type: open
  name: Crown API & Webhooks Accounts Tax Exemption API
  slug: open-brl-tax-exemption-api
- collection_type: open
  name: Crown API & Webhooks Accounts Transfers API
  slug: open-brl-transfers-api
- collection_type: open
  name: Crown API & Webhooks Accounts Wallets API
  slug: open-brl-wallets-api
- collection_type: open
  name: Crown API & Webhooks Accounts Withdrawals API
  slug: open-brl-withdrawals-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.crown-brlv.com/blog/
- group: auth
  href: https://artifacts.apis.io/brl/security/brl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brl-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/brl/authentication/brl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brl-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://brl.xyz
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.crown-brlv.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.crown-brlv.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.crown-brlv.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.crown-brlv.com/guides/api-keys-setup
- group: start
  title: ''
  type: SignUp
  url: https://onboarding.crown-brlv.com/start
- group: start
  title: ''
  type: Login
  url: https://app.crown-brlv.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://d2bv8dtly8iz1m.cloudfront.net/crown/Crown_PT_Termo_de_Privacidade_27a36188f2.pdf
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/crown-brl/
- group: docs
  href: https://artifacts.apis.io/brl/openapi/_original/brl-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/brl-openapi-original.json
- group: agent
  href: https://artifacts.apis.io/brl/llms/brl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brl-llms.txt
- group: design
  href: https://artifacts.apis.io/brl/asyncapi/brl-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/brl-webhooks.yml
- group: design
  href: https://artifacts.apis.io/brl/conventions/brl-conventions.yml
  title: ''
  type: Conventions
  url: conventions/brl-conventions.yml
- group: design
  href: https://artifacts.apis.io/brl/errors/brl-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/brl-problem-types.yml
- group: design
  href: https://artifacts.apis.io/brl/lifecycle/brl-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/brl-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/brl/conformance/brl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brl-conformance.yml
- group: design
  href: https://artifacts.apis.io/brl/data-model/brl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/brl-data-model.yml
- group: agent
  href: https://artifacts.apis.io/brl/mcp/brl-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/brl-mcp.yml
- group: other
  href: https://artifacts.apis.io/brl/overlays/brl-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/brl-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/brl/agentic-access/brl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/brl-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/brl/privacy/brl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brl-privacy-policy.yml
created: '2026-07-17'
description: Crown (brl.xyz) is a Brazilian fintech, backed by Paradigm, Coinbase Ventures and Paxos, that issues BRLV — a stablecoin pegged 1:1 to the Brazilian Real and backed by Brazilian federal government bonds held in a bankruptcy-remote structure under temporary authorization from the Banco Central do Brasil. The Crown API lets partners create known-taxpayer accounts and sub-accounts, provision wallets, fund balances via PIX and TED, request quotes and place conversion orders across fiat (BRL/USD) and tokens (BRLV, wBRLY, USDC, USDT on Base and Ethereum mainnet), move tokens on-chain, claim accumulated yield from reward certificates (including recurring auto-claims and NFT reward-certificate transfers), withdraw via PIX/TED or token, track Brazilian monthly tax-exemption progress, and subscribe to webhooks for deposit, order, transfer, withdrawal, claim and sub-account approval events. Authentication pairs an X-API-Key identifier with a short-lived (<50s) self-signed RS256 JWT that
  binds each request's URI, nonce and SHA-256 body hash.
image: https://raw.githubusercontent.com/api-evangelist/brl/refs/heads/main/apis.yml
layout: provider
modified: '2026-10-06'
name: BRL
nav: Providers
network: true
overview: 'BRL publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Accounts API, Assets API, Claims API, and 8 more. Tagged areas include Company, Cryptocurrency, Stablecoins, Payments, and Brazil.


  The BRL catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  BRL''s developer surface includes engineering blog, authentication, documentation, API reference, getting-started guide, signup flow, and 18 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: BRL API Rules
  rule_count: 52
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 4
  slug: brl-rules
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 19.5
      score: 12.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.5
  coverage:
    artifact_dirs: 24
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 63.5
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 39.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 90.9
      total: 11
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/brl/brl-2026-07-25T203938.png
security:
- kind: authentication
  name: BRL Authentication
  slug: brl-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: BRL Domain Security
  slug: brl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brl
tags:
- Company
- Cryptocurrency
- Stablecoins
- Payments
- Brazil
- Pix
- Fintech
- Blockchain
- Digital Assets
- Wallets
- Yield
- Stablecoin Issuance
website: https://brl.xyz
---
