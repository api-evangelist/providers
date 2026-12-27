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
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 72.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 493
  human_in_the_loop: 24
  name: Chain Daddy Agentic Access
  operation_count: 1066
  slug: chaindaddy-io-agentic-access
  summary_line: 1066 operations · 493 acting · 24 human-in-the-loop
api_count: 2
apis:
- description: 'The remote Model Context Protocol server Chain Daddy hosts for AI agents: look tokens up, check registrations and heartbeats, read creator records, prepare token launches and registrations for a perso'
  name: Chain Daddy MCP server
  slug: chaindaddy-mcp
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: The signed-in account at a glance, and what needs the person
  name: Chain Daddy Account API
  slug: chaindaddy-io-account-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: 'Reward a token''s holders: airdrop campaigns, recurring schedules, the rewards allowance, and the public claim pages holders use. Funding, activating and claiming move tokens, so they are API-only (no '
  name: Chain Daddy Airdrops API
  slug: chaindaddy-io-airdrops-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: Threshold alert rules on a token you watch (holders, liquidity, volume, price, concentration, health, copycats) and the alerts they fire.
  name: Chain Daddy Alerts API
  slug: chaindaddy-io-alerts-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: Token page analytics and creator metrics.
  name: Chain Daddy Analytics API
  slug: chaindaddy-io-analytics-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: 'Your account''s cd_live_ API key: create, revoke, usage and plan limits.'
  name: Chain Daddy API Keys API
  slug: chaindaddy-io-api-keys-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: Messages a creator sends to their verified holders (in-app, push, email, SMS, Telegram, Discord).
  name: Chain Daddy Broadcasts API
  slug: chaindaddy-io-broadcasts-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: Coin mugs on the Chain Daddy Store — a mug's QR code, fans' requests, and the crown holder's license and design approval
  name: Chain Daddy Coin Mugs API
  slug: chaindaddy-io-coin-mugs-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: Items a creator sells for their own token, item drops and unlocks, with signed receipts. An app can run its own store against these routes from its server, with a store key.
  name: Chain Daddy Creator Store API
  slug: chaindaddy-io-creator-store-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: 'The public Apps directory and an app''s own page: search, details, ratings and the token pages an app is installed on, plus what an installed app''s frame calls at run time.'
  name: Chain Daddy Crown Apps API
  slug: chaindaddy-io-crown-apps-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: 'Offers on a token''s registration and what happens after: buyouts, project sales, merges (consolidations) and collabs. Reading deals is public; making, answering and settling them needs a wallet sessio'
  name: Chain Daddy Deals API
  slug: chaindaddy-io-deals-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: 'Your own apps in the developer portal: submit a build, follow its review, edit the listing, read analytics and errors, register a runner, and price a paid app. Guide: https://docs.chaindaddy.io/develo'
  name: Chain Daddy Developer Apps API
  slug: chaindaddy-io-developer-apps-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: 'Joining the Developer Beta Program: the agreement, the Paid Apps Addendum and the Seller Terms (each signed with your wallet), and your program status.'
  name: Chain Daddy Developer Program API
  slug: chaindaddy-io-developer-program-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: Browsable directory of registered tickers by chain, with top and related tokens
  name: Chain Daddy Directory API
  slug: chaindaddy-io-directory-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: Links that open only for wallets holding a token.
  name: Chain Daddy Gated Links API
  slug: chaindaddy-io-gated-links-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: Links that open a launch or a registration on chaindaddy.io, filled in, for the person to review and confirm in their own wallet. They create, pay and sign nothing.
  name: Chain Daddy Handoff API
  slug: chaindaddy-io-handoff-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: Service health and status
  name: Chain Daddy Health API
  slug: chaindaddy-io-health-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: The public heartbeat oracle (Merkle roots, proofs and scores) any contract or client can verify. Keyless.
  name: Chain Daddy Heartbeat Oracle API
  slug: chaindaddy-io-heartbeat-oracle-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: Discord and Telegram groups that admit members by what they hold.
  name: Chain Daddy Holder Gating API
  slug: chaindaddy-io-holder-gating-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: Holder snapshots, community membership (holders who subscribe to a token's updates), contact channels, uploaded member lists and holder tiers.
  name: Chain Daddy Holders API
  slug: chaindaddy-io-holders-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: Public wallet identity and ENS/SNS names linked to registrations
  name: Chain Daddy Identity API
  slug: chaindaddy-io-identity-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: Discord and Telegram destinations for a token page's alerts and community, and gating configs
  name: Chain Daddy Integrations API
  slug: chaindaddy-io-integrations-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: The ranked comparison of every contract a token can be launched on, and launches on third-party launchpads
  name: Chain Daddy Launch Venues API
  slug: chaindaddy-io-launch-venues-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: 'Chain Daddy''s own launch pools (Uniswap v4 via Doppler on EVM, Meteora DBC on Solana): capabilities, discovery, launch building and broadcasting, buys and swaps, creator fees and holder share.'
  name: Chain Daddy Launchpad API
  slug: chaindaddy-io-launchpad-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: Getting a token listed on aggregators (CoinMarketCap, CoinGecko, DEX Screener, DEXTools); Chain Daddy submits nothing itself
  name: Chain Daddy Listings API
  slug: chaindaddy-io-listings-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: Price candles, sparklines and live market streams for tokens
  name: Chain Daddy Market Data API
  slug: chaindaddy-io-market-data-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: Pinning token metadata and media to IPFS
  name: Chain Daddy Metadata API
  slug: chaindaddy-io-metadata-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: The signed-in user's own inbox, notification preferences, push subscriptions, phone and email.
  name: Chain Daddy Notifications API
  slug: chaindaddy-io-notifications-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: The per-wallet setup checklist for a token page
  name: Chain Daddy Onboarding API
  slug: chaindaddy-io-onboarding-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: Paid token-creation orders and their post-payment setup
  name: Chain Daddy Orders API
  slug: chaindaddy-io-orders-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: 'Paying for registrations and token creations (USDC, native coin, SOL, PayPal, card on-ramps), payment receipts, claim codes and order status. Financial: never exposed as MCP tools except price and sta'
  name: Chain Daddy Payments API
  slug: chaindaddy-io-payments-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: Holder polls on a token page.
  name: Chain Daddy Polls API
  slug: chaindaddy-io-polls-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: What Chain Daddy charges for registrations, creations and bundles
  name: Chain Daddy Pricing API
  slug: chaindaddy-io-pricing-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: 'Keyless reads any site or server can call: a verified coin, the apps on its page, one wallet''s holding of a token, a registration''s verified sites, a coin''s registration as an answer Chain Daddy signe'
  name: Chain Daddy Public reads API
  slug: chaindaddy-io-public-reads-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: Referral codes, stats and rewards.
  name: Chain Daddy Referrals API
  slug: chaindaddy-io-referrals-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: Registration status, claims, and management
  name: Chain Daddy Registrations API
  slug: chaindaddy-io-registrations-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: Token and symbol search endpoints
  name: Chain Daddy Search API
  slug: chaindaddy-io-search-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: 'An OpenID Connect provider: let people sign in to your site or app with their Chain Daddy account. Register a client, send people to the consent page, swap the code for tokens, read the profile. Guide'
  name: Chain Daddy Sign in with Chain Daddy API
  slug: chaindaddy-io-sign-in-with-chain-daddy-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: 'Ask the signed-in account''s wallet on chaindaddy.io to sign something the CLI prepared (`--signer browser`). Guide: https://docs.chaindaddy.io/api-reference/cli#signing'
  name: Chain Daddy Sign requests API
  slug: chaindaddy-io-sign-requests-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: Social account verification (OAuth and bio-code flows)
  name: Chain Daddy Social Verification API
  slug: chaindaddy-io-social-verification-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: Plans, trials, plan changes and the signed attestations that waive claim fees
  name: Chain Daddy Subscriptions API
  slug: chaindaddy-io-subscriptions-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: Tip links, tip records and stream tip alerts.
  name: Chain Daddy Tips API
  slug: chaindaddy-io-tips-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: Crown Apps installed on a token page, their configuration, order, listing and analytics
  name: Chain Daddy Token Page Apps API
  slug: chaindaddy-io-token-page-apps-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: Token creation, the registered token list and fees
  name: Chain Daddy Tokens API
  slug: chaindaddy-io-tokens-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: A lighter badge-and-profile tier for tokens whose owner, deployer or majority holder proves control
  name: Chain Daddy Verified Tokens API
  slug: chaindaddy-io-verified-tokens-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: 'Sign in with a wallet from a script to get the session token (JWT) that session routes need: deals, alert rules, editing a token page. Guide: https://docs.chaindaddy.io/api-reference/authentication'
  name: Chain Daddy Wallet Sessions API
  slug: chaindaddy-io-wallet-sessions-api
- baseURL: https://api.chaindaddy.io
  baseurl_source: declared
  description: Webhook subscription management (the Developer plan, which is in beta and free while it is, and above)
  name: Chain Daddy Webhooks API
  slug: chaindaddy-io-webhooks-api
artifact_total: 69
asyncapis:
- description: ''
  name: Chaindaddy Io Webhooks
  slug: chaindaddy-io-webhooks
common:
- group: auth
  title: ''
  type: TrustCenter
  url: https://chaindaddy.io/trust/all
- group: agent
  href: https://artifacts.apis.io/chaindaddy-io/agentic-access/chaindaddy-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chaindaddy-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/chaindaddy-io/rate-limits/chaindaddy-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chaindaddy-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chaindaddy-io/plans/chaindaddy-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chaindaddy-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/chaindaddy-io/rules/chaindaddy-io-rules.yml
  title: ''
  type: Spectral
  url: rules/chaindaddy-io-rules.yml
- group: design
  href: https://artifacts.apis.io/chaindaddy-io/json-ld/chaindaddy-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chaindaddy-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/chaindaddy-io/vocabulary/chaindaddy-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chaindaddy-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/chaindaddy-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/chaindaddy-io/asyncapi/chaindaddy-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/chaindaddy-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/chaindaddy-io/data-model/chaindaddy-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chaindaddy-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/chaindaddy-io/cli/chaindaddy-io-cli.yml
  title: ''
  type: CLI
  url: cli/chaindaddy-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/chaindaddy-io/changelog/chaindaddy-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/chaindaddy-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/chaindaddy-io/conventions/chaindaddy-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/chaindaddy-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/chaindaddy-io/conventions/chaindaddy-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chaindaddy-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/chaindaddy-io/sandbox/chaindaddy-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/chaindaddy-io-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.chaindaddy.io/security
- group: auth
  href: https://artifacts.apis.io/chaindaddy-io/scopes/chaindaddy-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/chaindaddy-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.chaindaddy.io/api-reference/versioning
- group: operate
  title: ''
  type: StatusPage
  url: https://docs.chaindaddy.io/status
- group: design
  href: https://artifacts.apis.io/chaindaddy-io/lifecycle/chaindaddy-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chaindaddy-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chaindaddy-io/errors/chaindaddy-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/chaindaddy-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/chaindaddy-io/errors/chaindaddy-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chaindaddy-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chaindaddy-io/conformance/chaindaddy-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chaindaddy-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chaindaddy-io/llms/chaindaddy-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chaindaddy-io-llms.txt
- group: build
  href: https://artifacts.apis.io/chaindaddy-io/mcp/chaindaddy-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/chaindaddy-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/chaindaddy-io/well-known/chaindaddy-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chaindaddy-io-security.txt
- group: agent
  href: https://artifacts.apis.io/chaindaddy-io/well-known/chaindaddy-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chaindaddy-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/chaindaddy-io/hosts/chaindaddy-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/chaindaddy-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/chaindaddy-io/integrations/chaindaddy-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/chaindaddy-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/chaindaddy-io/vendors/chaindaddy-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/chaindaddy-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/chaindaddy-io/packages/chaindaddy-io-packages.yml
  title: ''
  type: SDKs
  url: packages/chaindaddy-io-packages.yml
- group: build
  href: https://artifacts.apis.io/chaindaddy-io/packages/chaindaddy-io-packages.yml
  title: ''
  type: Packages
  url: packages/chaindaddy-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/chaindaddy-io/authentication/chaindaddy-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chaindaddy-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/chaindaddy-io/security/chaindaddy-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chaindaddy-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chaindaddy-io/security/chaindaddy-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chaindaddy-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chaindaddy.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.chaindaddy.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.chaindaddy.io/developer/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.chaindaddy.io/api-reference/explorer
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.chaindaddy.io/getting-started/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.chaindaddy.io/whats-new
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.chaindaddy.io/pricing/plans
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.chaindaddy.io/pricing/registration
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chaindaddy.io/_terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chaindaddy.io/_privacy
- group: build
  title: ''
  type: SourceCode
  url: https://gitlab.com/opencrown
- group: start
  title: ''
  type: SignUp
  url: https://chaindaddy.io/_api
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://chaindaddy.io/_privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://chaindaddy.io/_privacy
created: '2026-12-24'
description: Chain Daddy is a registry and launchpad for verified crypto token pages. Each token's ticker on each chain can carry one registration, a non-transferable NFT held by the wallet that proved it created or controls the token, and that registration gives the coin its verified page. Creators launch or verify coins, run community alerts, airdrops, holder gating, stores and apps on the page, and developers build on it with a REST API (keyless public reads, API keys, wallet sessions, Sign in with Chain Daddy OAuth/OIDC, store keys and Standard Webhooks), a JavaScript SDK, a CLI, and remote and local MCP servers for AI agents.
image: https://chaindaddy.io/chain-daddy-og.webp
json_schemas:
- name: CallerRecord
  property_count: 12
  slug: chaindaddy-io-caller-record
- name: CreatorRecord
  property_count: 32
  slug: chaindaddy-io-creator-record
- name: IapOrder
  property_count: 43
  slug: chaindaddy-io-iap-order
- name: IapSkuInput
  property_count: 25
  slug: chaindaddy-io-iap-sku-input
- name: IapSku
  property_count: 38
  slug: chaindaddy-io-iap-sku
- name: LaunchRecord
  property_count: 10
  slug: chaindaddy-io-launch-record
- name: TokensLaunchpadBuildRequest
  property_count: 30
  slug: chaindaddy-io-tokens-launchpad-build-request
- name: TokensRegStatus
  property_count: 31
  slug: chaindaddy-io-tokens-reg-status
jsonld:
- class_count: 120
  name: Chaindaddy Io Context
  property_count: 508
  slug: chaindaddy-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.chaindaddy.io requiring OAuth; 45 tools listed.
  name: Chain Daddy MCP server
  slug: chain-daddy-mcp-server
modified: '2026-12-24'
name: Chain Daddy
nav: Providers
network: true
overview: 'Chain Daddy publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 47 APIs, including Account API, Airdrops API, Alerts API, and 44 more. Tagged areas include Company, Blockchain, Cryptocurrency, Tokens, and Launchpad.


  The Chain Daddy catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Chain Daddy''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 42 more developer resources.'
plans:
- name: Chain Daddy Plans Pricing
  plan_count: 6
  slug: chaindaddy-io-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 12
  name: Chain Daddy Rate Limits
  slug: chaindaddy-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Chain Daddy API Rules
  rule_count: 64
  severity_counts:
    error: 39
    hint: 0
    info: 4
    warn: 21
  slug: chaindaddy-io-rules
scopes:
- name: Chain Daddy Scopes
  scope_count: 16
  slug: chaindaddy-io-scopes
  summary_line: 16 scopes
score:
  band: exemplar
  composite: 75.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.9
      facet: regulatory
      mean: 15.1
      score: 54.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.95
  coverage:
    artifact_dirs: 30
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 80.4
    developer_ergonomics: 73.8
    discoverability: 85.0
    operational_transparency: 85.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 46
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 54.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Chain Daddy Authentication
  slug: chaindaddy-io-authentication
  summary_line: apiKey/http · 6 schemes
- kind: domain-security
  name: Chain Daddy Domain Security
  slug: chaindaddy-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Chain Daddy Vulnerability Disclosure
  slug: chaindaddy-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: find-and-check-a-token
  slug: chaindaddy-io-find-and-check-a-token
  url: https://artifacts.apis.io/chaindaddy-io/skills/chaindaddy-io-find-and-check-a-token.md
- name: receive-webhooks
  slug: chaindaddy-io-receive-webhooks
  url: https://artifacts.apis.io/chaindaddy-io/skills/chaindaddy-io-receive-webhooks.md
- name: take-a-checkout-payment
  slug: chaindaddy-io-take-a-checkout-payment
  url: https://artifacts.apis.io/chaindaddy-io/skills/chaindaddy-io-take-a-checkout-payment.md
slug: chaindaddy-io
tags:
- Company
- Blockchain
- Cryptocurrency
- Tokens
- Launchpad
- Web3
- NFT
- MCP
- Webhook
- OAuth
website: https://chaindaddy.io/
---
