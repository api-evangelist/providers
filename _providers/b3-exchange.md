---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 10
apis:
- baseURL: https://developers.b3.com.br:8065
  baseurl_source: declared
  description: D-1 investor data for authorized fintechs and custodians - investment positions, account transactions, listed-asset buy/sell activity, public offering participation, and provisioned corporate events -
  name: B3 Investor Area (Área do Investidor) APIs
  slug: b3-investor-area-apis
- baseURL: https://developers.b3.com.br:8065
  baseurl_source: declared
  description: Treasury Direct platform APIs - the Bonds API serves reference data for Brazilian public bonds (name, maturity, Selic code, platform identifiers), Positions serves investor position balances, and Orde
  name: B3 Tesouro Direto APIs
  slug: b3-tesouro-direto-apis
- baseURL: https://developers.b3.com.br:8065
  baseurl_source: declared
  description: Registration, custody, and consultation APIs for the OTC segment - bank funding instruments (CDB, RDB, LCA, LCI, LF, LIG), credit notes (CCB, CPR, NC), OTC derivatives (swaps, flexible options, term c
  name: B3 OTC (Balcão) APIs
  slug: b3-otc-balcao-apis
- baseURL: https://developers.b3.com.br:8065
  baseurl_source: declared
  description: Post-trade APIs for the listed segment - iMercado investment fund registration and equities fee details, CORE risk calculation and simulation, unified client registration, asset lending, reconciliatio
  name: B3 Listed Markets (Listados) APIs
  slug: b3-listed-markets-apis
- baseURL: https://developers.b3.com.br:8065
  baseurl_source: declared
  description: ISIN issuance and management for financial instruments - B3 is the Brazilian numbering agency - covering ISIN requests, updates, and consultation of instrument identifier records.
  name: B3 ISIN API
  slug: b3-isin-api
- baseURL: https://developers.b3.com.br:8065
  baseurl_source: declared
  description: Banco B3 Custody API for operation billing, position reports, and fund quote validation, plus the Settlement API for Pix statement consultation.
  name: Banco B3 APIs
  slug: b3-banco-b3-apis
- baseURL: https://developers.b3.com.br:8065
  baseurl_source: declared
  description: Insurance-segment registration APIs (V3) covering accepted co-insurance registration, claim registration, document registration, and batch processing return with data-quality feedback.
  name: B3 Insurance (Seguros) APIs
  slug: b3-insurance-apis
- baseURL: https://developers.b3.com.br:8065
  baseurl_source: declared
  description: OAuth 2.0 token issuance APIs used across the B3 API catalog - Client Credentials flows (plain, plus category_ID, key, or scope parameter variants) and Resource Owner Password Credentials flows.
  name: B3 Authentication APIs
  slug: b3-authentication-apis
- description: 'B3''s real-time market data distribution over the Unified Market Data Feed (UMDF) - event-based bid, ask, trade, and statistics data in L1 (top of book) or L2 (full book) depth, real-time or 15-minute '
  name: B3 Market Data Feed (UMDF)
  slug: b3-market-data-feed-umdf
- description: End-of-day and reference data service covering fixed income, equities, currencies, and debentures for mark-to-market, risk, and pricing workflows - standardized files in TXT, CSV, JSON, or XML deliver
  name: B3 UP2DATA
  slug: b3-up2data
artifact_total: 31
collections:
- collection_type: open
  name: API Collection
  slug: open-b3-exchange-auth-client-credentials
- collection_type: open
  name: API Collection
  slug: open-b3-exchange-auth-ropc
- collection_type: open
  name: API Collection
  slug: open-b3-exchange-banco-b3-custody
- collection_type: open
  name: API Collection
  slug: open-b3-exchange-banco-b3-settlement
- collection_type: open
  name: API Collection
  slug: open-b3-exchange-core-calculation
- collection_type: open
  name: API Collection
  slug: open-b3-exchange-insurance-claim
- collection_type: open
  name: API Collection
  slug: open-b3-exchange-investor-position
- collection_type: open
  name: API Collection
  slug: open-b3-exchange-investor-transactions
- collection_type: open
  name: API Collection
  slug: open-b3-exchange-isin
- collection_type: open
  name: API Collection
  slug: open-b3-exchange-otc-public-info
- collection_type: open
  name: API Collection
  slug: open-b3-exchange-securities-lending
- collection_type: open
  name: API Collection
  slug: open-b3-exchange-tesouro-direto-bonds
- collection_type: open
  name: API Collection
  slug: open-b3-exchange-tesouro-direto-orders
- collection_type: open
  name: API Collection
  slug: open-b3-exchange-tesouro-direto-positions
common:
- group: auth
  href: https://artifacts.apis.io/b3-exchange/security/b3-exchange-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/b3-exchange-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/b3-exchange/security/b3-exchange-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/b3-exchange-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.b3.com.br/en_us/
- group: start
  title: ''
  type: Portal
  url: https://developers.b3.com.br/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.b3.com.br/apis
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/b3
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.b3.com.br/en_us/terms-of-use-and-data-protection/
- group: operate
  title: ''
  type: Support
  url: https://developers.b3.com.br/contato
- group: build
  href: https://artifacts.apis.io/b3-exchange/packages/b3-exchange-packages.yml
  title: ''
  type: Packages
  url: packages/b3-exchange-packages.yml
- group: agent
  href: https://artifacts.apis.io/b3-exchange/well-known/b3-exchange-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/b3-exchange-well-known.yml
- group: auth
  href: https://artifacts.apis.io/b3-exchange/well-known/b3-exchange-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/b3-exchange-security.txt
- group: agent
  href: https://artifacts.apis.io/b3-exchange/mcp/b3-exchange-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/b3-exchange-mcp.yml
- group: agent
  href: https://artifacts.apis.io/b3-exchange/llms/b3-exchange-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/b3-exchange-llms.txt
- group: design
  href: https://artifacts.apis.io/b3-exchange/conformance/b3-exchange-conformance.yml
  title: ''
  type: Conformance
  url: conformance/b3-exchange-conformance.yml
- group: design
  href: https://artifacts.apis.io/b3-exchange/errors/b3-exchange-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/b3-exchange-problem-types.yml
- group: design
  href: https://artifacts.apis.io/b3-exchange/lifecycle/b3-exchange-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/b3-exchange-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/b3-exchange/scopes/b3-exchange-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/b3-exchange-scopes.yml
- group: auth
  href: https://artifacts.apis.io/b3-exchange/authentication/b3-exchange-authentication.yml
  title: ''
  type: Authentication
  url: authentication/b3-exchange-authentication.yml
- group: design
  href: https://artifacts.apis.io/b3-exchange/conventions/b3-exchange-conventions.yml
  title: ''
  type: Conventions
  url: conventions/b3-exchange-conventions.yml
- group: start
  href: https://artifacts.apis.io/b3-exchange/sandbox/b3-exchange-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/b3-exchange-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/b3-exchange/changelog/b3-exchange-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/b3-exchange-changelog.yml
- group: design
  href: https://artifacts.apis.io/b3-exchange/data-model/b3-exchange-data-model.yml
  title: ''
  type: DataModel
  url: data-model/b3-exchange-data-model.yml
- group: agent
  href: https://artifacts.apis.io/b3-exchange/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://developers.b3.com.br/seguranca
- group: docs
  title: ''
  type: APIReference
  url: https://developers.b3.com.br/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.b3.com.br/faq
- group: start
  title: ''
  type: Login
  url: https://developers.b3.com.br/sign-in
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.b3.com.br/en_us/terms-of-use-and-data-protection/
created: '2026-07-21'
description: B3 S.A. - Brasil, Bolsa, Balcão is the Brazilian exchange and financial market infrastructure operator formed by the 2017 merger of BM&FBOVESPA and Cetip, running trading, clearing, central depository, and OTC registration for equities, derivatives, fixed income, and FX. Its public B3 for Developers portal documents 114 B2B REST APIs (OAuth 2.0 client credentials and ROPC) across investor-area, OTC (Balcão), listed-markets, Tesouro Direto, Banco B3, and insurance domains. Real-time market data is distributed through the UMDF multicast feed (FIX/FAST and Binary SBE, L1/L2) via authorized distributors, and end-of-day plus reference data through the UP2DATA file service (TXT/CSV/JSON/XML via client software or cloud). All API and data access is contract-gated for institutions - B3 explicitly offers no self-serve access for individuals.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-22'
name: B3 (Brasil Bolsa Balcão)
nav: Providers
network: true
overview: 'B3 (Brasil Bolsa Balcão) is listed with 10 APIs on the [APIs.io](https://apis.io/) network, including B3 Investor Area (Área do Investidor) APIs, B3 Tesouro Direto APIs, B3 OTC (Balcão) APIs, and 7 more. Tagged areas include Finance, Market Data, Stocks, Trading, and Exchange.


  B3 (Brasil Bolsa Balcão)''s developer surface includes developer portal, documentation, support, authentication, sandbox, changelog, API reference, and 21 more developer resources.'
random_paper: 29
scopes:
- name: B3 (Brasil Bolsa Balcão) Scopes
  scope_count: 2
  slug: b3-exchange-scopes
  summary_line: 2 scopes · clientCredentials/password
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.94
      facet: regulatory
      mean: 20.6
      score: 40.2
      weight: 0.15
    base: 36.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.6
  coverage:
    artifact_dirs: 21
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 28.6
    developer_ergonomics: 62.2
    discoverability: 62.5
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 39.6
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/b3-exchange/b3-exchange-2026-07-22T202200.png
security:
- kind: authentication
  name: B3 (Brasil Bolsa Balcão) Authentication
  slug: b3-exchange-authentication
  summary_line: oauth2 · 3 schemes
- kind: domain-security
  name: B3 (Brasil Bolsa Balcão) Domain Security
  slug: b3-exchange-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: B3 (Brasil Bolsa Balcão) Vulnerability Disclosure
  slug: b3-exchange-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: Retrieve an investor's consolidated portfolio
  slug: b3-exchange-investor-portfolio
  url: https://artifacts.apis.io/b3-exchange/skills/b3-exchange-investor-portfolio.md
- name: Manage a securities lending offer lifecycle
  slug: b3-exchange-securities-lending-offer
  url: https://artifacts.apis.io/b3-exchange/skills/b3-exchange-securities-lending-offer.md
- name: Look up Tesouro Direto bond reference data
  slug: b3-exchange-tesouro-direto-bond-lookup
  url: https://artifacts.apis.io/b3-exchange/skills/b3-exchange-tesouro-direto-bond-lookup.md
slug: b3-exchange
tags:
- Finance
- Market Data
- Stocks
- Trading
- Exchange
- Derivatives
- Fixed Income
- Real-Time
- Reference Data
- Brazil
website: https://www.b3.com.br/en_us/
---
