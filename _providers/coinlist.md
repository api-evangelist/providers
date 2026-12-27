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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: CoinList Agentic Access
  operation_count: 25
  slug: coinlist-agentic-access
  summary_line: 25 operations · 10 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.coinlist.co
  baseurl_source: declared
  description: The KYC API from CoinList — 1 operation(s) for kyc.
  name: CoinList KYC API
  slug: coinlist-kyc-api
- baseURL: https://api.coinlist.co
  baseurl_source: declared
  description: The Offers API from CoinList — 4 operation(s) for offers.
  name: CoinList Offers API
  slug: coinlist-offers-api
- baseURL: https://api.coinlist.co
  baseurl_source: declared
  description: The Participations API from CoinList — 2 operation(s) for participations.
  name: CoinList Participations API
  slug: coinlist-participations-api
- baseURL: https://api.coinlist.co
  baseurl_source: declared
  description: The Pii API from CoinList — 1 operation(s) for pii.
  name: CoinList Pii API
  slug: coinlist-pii-api
- baseURL: https://api.coinlist.co
  baseurl_source: declared
  description: The Requirements API from CoinList — 2 operation(s) for requirements.
  name: CoinList Requirements API
  slug: coinlist-requirements-api
- baseURL: https://api.coinlist.co
  baseurl_source: declared
  description: The Swap API from CoinList — 3 operation(s) for swap.
  name: CoinList Swap API
  slug: coinlist-swap-api
- baseURL: https://api.coinlist.co
  baseurl_source: declared
  description: The Token API from CoinList — 2 operation(s) for token.
  name: CoinList Token API
  slug: coinlist-token-api
- baseURL: https://api.coinlist.co
  baseurl_source: declared
  description: The Wallet API from CoinList — 1 operation(s) for wallet.
  name: CoinList Wallet API
  slug: coinlist-wallet-api
- baseURL: https://api.coinlist.co
  baseurl_source: declared
  description: The Wallet Ownership API from CoinList — 1 operation(s) for wallet ownership.
  name: CoinList Wallet Ownership API
  slug: coinlist-wallet-ownership-api
- baseURL: https://api.coinlist.co
  baseurl_source: declared
  description: The OAuth API from CoinList — 3 operation(s) for oauth.
  name: CoinList O Auth API
  slug: coinlist-oauth-api
- baseURL: https://api.coinlist.co
  baseurl_source: declared
  description: The Ondo API from CoinList — 3 operation(s) for ondo.
  name: CoinList Ondo API
  slug: coinlist-ondo-api
- baseURL: https://api.coinlist.co
  baseurl_source: declared
  description: The document submissions API from CoinList — 1 operation(s) for document submissions.
  name: CoinList document submissions API
  slug: coinlist-document-submissions-api
arazzos:
- description: Load an offer, check on-chain balance/allowance, prove and allow-list the wallet, then create and track a participation.
  name: CoinList Passage - Invest flow
  slug: coinlist-invest-flow
- description: Start a Sumsub KYC session, read stored PII, and create a tax-document signing submission for a Passage user.
  name: CoinList Passage - KYC and document onboarding
  slug: coinlist-kyc-onboarding
artifact_total: 33
collections:
- collection_type: open
  name: Frontline DocumentSubmissions API
  slug: open-coinlist-documentsubmissions-api
- collection_type: open
  name: Frontline DocumentSubmissions KYC API
  slug: open-coinlist-kyc-api
- collection_type: open
  name: Frontline DocumentSubmissions OAuth API
  slug: open-coinlist-oauth-api
- collection_type: open
  name: Frontline DocumentSubmissions Offers API
  slug: open-coinlist-offers-api
- collection_type: open
  name: Frontline DocumentSubmissions Participations API
  slug: open-coinlist-participations-api
- collection_type: open
  name: Frontline DocumentSubmissions Pii API
  slug: open-coinlist-pii-api
- collection_type: open
  name: Frontline DocumentSubmissions Requirements API
  slug: open-coinlist-requirements-api
- collection_type: open
  name: Frontline DocumentSubmissions Swap API
  slug: open-coinlist-swap-api
- collection_type: open
  name: Frontline DocumentSubmissions Token API
  slug: open-coinlist-token-api
- collection_type: open
  name: Frontline DocumentSubmissions Wallet API
  slug: open-coinlist-wallet-api
- collection_type: open
  name: Frontline DocumentSubmissions Wallet Ownership API
  slug: open-coinlist-wallet-ownership-api
common:
- group: other
  href: https://artifacts.apis.io/coinlist/capabilities/coinlist-capability-edges.yml
  title: CoinList Business Capability Map
  type: CapabilityMap
  url: capabilities/coinlist-capability-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.coinlist.co/rss/
- group: other
  href: https://artifacts.apis.io/coinlist/overlays/coinlist-passage-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coinlist-passage-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/coinlist/terms/coinlist-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coinlist-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coinlist/privacy/coinlist-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coinlist-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coinlist/eligibility/coinlist-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coinlist-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/coinlist/data-license/coinlist-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coinlist-data-license.yml
- group: auth
  href: https://artifacts.apis.io/coinlist/authentication/coinlist-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coinlist-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coinlist/scopes/coinlist-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/coinlist-scopes.yml
- group: auth
  href: https://artifacts.apis.io/coinlist/security/coinlist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coinlist-domain-security.yml
- group: build
  href: https://artifacts.apis.io/coinlist/packages/coinlist-packages.yml
  title: ''
  type: Packages
  url: packages/coinlist-packages.yml
- group: build
  href: https://artifacts.apis.io/coinlist/packages/coinlist-packages.yml
  title: ''
  type: SDKs
  url: packages/coinlist-packages.yml
- group: design
  href: https://artifacts.apis.io/coinlist/components/coinlist-components.yml
  title: ''
  type: Components
  url: components/coinlist-components.yml
- group: agent
  href: https://artifacts.apis.io/coinlist/mcp/coinlist-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/coinlist-mcp.yml
- group: agent
  href: https://artifacts.apis.io/coinlist/llms/coinlist-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coinlist-llms.txt
- group: agent
  href: https://artifacts.apis.io/coinlist/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/coinlist/agentic-access/coinlist-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coinlist-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/coinlist/conventions/coinlist-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coinlist-conventions.yml
- group: design
  href: https://artifacts.apis.io/coinlist/errors/coinlist-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coinlist-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coinlist/data-model/coinlist-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coinlist-data-model.yml
- group: design
  href: https://artifacts.apis.io/coinlist/conformance/coinlist-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coinlist-conformance.yml
- group: design
  href: https://artifacts.apis.io/coinlist/lifecycle/coinlist-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coinlist-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.coinlist.co
- group: operate
  href: https://artifacts.apis.io/coinlist/changelog/coinlist-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/coinlist-changelog.yml
- group: design
  href: https://artifacts.apis.io/coinlist/arazzo/coinlist-invest-flow.yml
  title: Invest flow
  type: Arazzo
  url: arazzo/coinlist-invest-flow.yml
- group: design
  href: https://artifacts.apis.io/coinlist/arazzo/coinlist-kyc-onboarding.yml
  title: KYC and document onboarding
  type: Arazzo
  url: arazzo/coinlist-kyc-onboarding.yml
- group: company
  title: ''
  type: Website
  url: https://coinlist.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://passage.coinlist.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.passage.coinlist.co/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.passage.coinlist.co/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.passage.coinlist.co/sdk/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coinlist
- group: company
  title: ''
  type: Blog
  url: https://blog.coinlist.co
- group: operate
  title: ''
  type: Support
  url: https://support.coinlist.co/
- group: operate
  title: ''
  type: HelpCenter
  url: https://coinlist.co/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coinlist.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coinlist.co/privacy
- group: start
  title: ''
  type: Login
  url: https://coinlist.co/login
created: '2026-07-17'
description: 'CoinList is a fintech platform for the token economy - it runs compliant token sales, tokenized equities, trading, staking, and wallet services for crypto projects and investors. Its developer surface is Passage (the "Frontline API"), a partner API that lets third parties embed CoinList-managed token sales and tokenized equities directly inside their own apps: OAuth 2.0 (PKCE) partner and user authentication, Sumsub KYC token issuance, tax-document signing, offers, eligibility requirements, participations, wallet ownership proof and allow-listing, and on-chain swap/token reads. Passage runs the regulated infrastructure and back office; the partner focuses on the product. Shipped with a React SDK (@coinlist-co/react) of UI components, hooks, and server helpers. Added to the API Evangelist network from the electric-capital and polychain portfolios and enriched from CoinList''s public developer surface.'
image: https://logo.clearbit.com/coinlist.co
layout: provider
modified: '2026-10-06'
name: CoinList
nav: Providers
network: true
overview: 'CoinList publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including KYC API, Offers API, Participations API, and 9 more. Tagged areas include Company, Fintech, Cryptocurrency, Token Sales, and Tokenized Equities.


  The CoinList catalog on APIs.io includes 1 Spectral governance ruleset.


  CoinList''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, engineering blog, support, and 31 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: CoinList API Rules
  rule_count: 60
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 7
  slug: coinlist-rules
scopes:
- name: CoinList Scopes
  scope_count: 0
  slug: coinlist-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.99
      facet: regulatory
      mean: 20.6
      score: 33.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.38
  coverage:
    artifact_dirs: 35
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 61.1
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 91.7
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/coinlist/coinlist-2026-08-17T123123.png
security:
- kind: authentication
  name: CoinList Authentication
  slug: coinlist-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: CoinList Domain Security
  slug: coinlist-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Embed a CoinList token sale offer
  slug: coinlist-embed-token-sale
  url: https://artifacts.apis.io/coinlist/skills/coinlist-embed-token-sale.md
- name: Complete the Passage invest flow
  slug: coinlist-invest-flow
  url: https://artifacts.apis.io/coinlist/skills/coinlist-invest-flow.md
- name: Onboard a user through KYC and tax documents
  slug: coinlist-kyc-onboarding
  url: https://artifacts.apis.io/coinlist/skills/coinlist-kyc-onboarding.md
slug: coinlist
tags:
- Company
- Fintech
- Cryptocurrency
- Token Sales
- Tokenized Equities
- KYC
- OAuth
- Blockchain
- Digital Assets
- Embedded Finance
- Authentication
website: https://coinlist.co/
---
