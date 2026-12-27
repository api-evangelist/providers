---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: full
    pagination_ratio: paginated
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 46
  human_in_the_loop: 1
  name: MadeOnSol Agentic Access
  operation_count: 233
  slug: madeonsol-agentic-access
  summary_line: 233 operations · 46 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: The primary keyed MadeOnSol REST API (Bearer msk_ API keys, free and paid tiers), version 1.20.0 with 198 operations across Solana and Robinhood Chain (78 Robinhood Chain operations under /rhc/*) - KO
  name: MadeOnSol API
  slug: madeonsol-api
- baseURL: https://madeonsol.com/api/v1
  baseurl_source: declared
  description: Self-service account inspection — quota, tier, feature usage. 1 operation(s) of the keyed MadeOnSol API (Bearer msk_ key).
  name: MadeOnSol Account API
  phrasing_intents:
  - id: getMe
    intent: Check my tier and quota usage
    question: What tier am I on and how many of my daily quotas are left?
  phrasing_ops: 1
  slug: madeonsol-account-api
- baseURL: https://madeonsol.com/api/v1
  baseurl_source: declared
  description: Profitable non-KOL alpha wallets — leaderboard + per-wallet drilldown. 5 operation(s) of the keyed MadeOnSol API (Bearer msk_ key).
  name: MadeOnSol Alpha API
  phrasing_intents:
  - id: getAlphaLeaderboard
    intent: Rank profitable non-KOL alpha wallets
    question: Which non-KOL wallets are consistently profitable across Solana and Robinhood Chain?
  - id: getAlphaByWallet
    intent: Drill down on one alpha wallet
    question: What are the recent winners and losers of a specific alpha wallet?
  - id: getAlphaByWalletLinked
    intent: Find wallets that trade with an alpha wallet
    question: Which wallets trade the same tokens as a given alpha wallet within a time window?
  - id: getSignals
    intent: Browse the signal scorecard catalog
    question: What signals are available for enriching alpha wallets?
  - id: getSignalsByNamePerformance
    intent: Check a signal's out-of-sample performance
    question: What is the out-of-sample hit rate and lift of a signal?
  phrasing_ops: 5
  slug: madeonsol-alpha-api
- baseURL: https://madeonsol.com/api/v1
  baseurl_source: declared
  description: Rule-based copy-trade subscriptions (PRO+). 6 operation(s) of the keyed MadeOnSol API (Bearer msk_ key).
  name: MadeOnSol Copy Trade API
  phrasing_intents:
  - id: postCopytradeSubscriptions
    intent: Create a copy-trade subscription
    question: How do I mirror a KOL's trades into my own wallet?
  - id: getCopytradeSubscriptions
    intent: List my copy-trade subscriptions
    question: Which wallets am I currently copying across Solana and Robinhood Chain?
  - id: getCopytradeSignals
    intent: List copy-trade signals
    question: Which trades matched my copy-trade rules recently?
  - id: getCopytradeSubscriptionsById
    intent: Get one copy-trade subscription
    question: What wallets and sizing does a specific copy-trade rule use?
  - id: patchCopytradeSubscriptionsById
    intent: Edit an existing copy-trade subscription
    question: How do I rename or deactivate a copy-trade subscription I already created?
  - id: deleteCopytradeSubscriptionsById
    intent: Delete a copy-trade subscription
    question: How do I stop a copy-trade rule from firing?
  phrasing_ops: 6
  slug: madeonsol-copy-trade-api
- baseURL: https://madeonsol.com/api/v1
  baseurl_source: declared
  description: Pump.fun deployer reputation alerts, leaderboard, and per-deployer drilldowns. 13 operation(s) of the keyed MadeOnSol API (Bearer msk_ key).
  name: MadeOnSol Deployer Hunter API
  phrasing_intents:
  - id: getDeployerHunterAlerts
    intent: List new token alerts from graded deployers
    question: Which new tokens are launching from deployers with a graded reputation?
  - id: getDeployerHunterByWallet
    intent: Get a single deployer's profile
    question: What is the reputation tier and bonding rate of one deployer?
  - id: getDeployerHunterByWalletTokens
    intent: List tokens launched by a deployer
    question: Which tokens has a particular deployer launched?
  - id: getDeployerHunterByWalletTrajectory
    intent: Show a deployer's skill curve over time
    question: Is a deployer getting better or worse at launching successful tokens?
  - id: getDeployerHunterByWalletAsOf
    intent: Get a deployer's reputation as of a past date
    question: What was a deployer's reputation exactly as of a past date?
  - id: getDeployerHunterByWalletRewards
    intent: Compare a deployer's collected vs attributed rewards
    question: How much creator-fee revenue has a deployer actually collected versus what they were attributed?
  - id: getDeployerHunterByWalletActivity
    intent: List a deployer's activity timeline
    question: What has a deployer wallet done recently?
  - id: getDeployerHunterByWalletHistory
    intent: Get a deployer's daily reputation snapshots
    question: How has a deployer's reputation changed day by day?
  phrasing_ops: 13
  slug: madeonsol-deployer-hunter-api
- baseURL: https://madeonsol.com/api/v1
  baseurl_source: declared
  description: Bulk Parquet exports of every fully archived closed month (token_trades, rhc_trades, token_ohlc_1m, rhc_ohlc_1m) via presigned S3 links. BUSINESS+. 1 operation(s) of the keyed MadeOnSol API (Bearer ms
  name: MadeOnSol Exports API
  phrasing_intents:
  - id: getExports
    intent: List or download archived trade exports
    question: Which months of token trades are archived and ready to download?
  phrasing_ops: 1
  slug: madeonsol-exports-api
- baseURL: https://madeonsol.com/api/v1
  baseurl_source: declared
  description: KOL wallet trade feed, leaderboard, coordination, hot tokens, and per-KOL profile. 29 operation(s) of the keyed MadeOnSol API (Bearer msk_ key).
  name: MadeOnSol KOL API
  phrasing_intents:
  - id: getKolFeed
    intent: Read the KOL trade feed
    question: Which KOLs are buying or selling tokens right now?
  - id: getKolWallets
    intent: List tracked KOL wallets
    question: Who are the tracked KOL wallets?
  - id: getKolLeaderboard
    intent: Rank KOLs by PnL
    question: Which KOLs have made the most on-chain profit?
  - id: getKolByWallet
    intent: Get one KOL's profile
    question: What is a specific KOL's winrate and PnL?
  - id: getKolByWalletPnl
    intent: Break down one KOL's PnL per token
    question: How much profit has a KOL made on each token?
  - id: getKolByWalletTiming
    intent: See one KOL's trading timing
    question: When does a KOL tend to trade?
  - id: getKolAlertsRecent
    intent: List recently fired KOL alerts
    question: What KOL alerts fired recently?
  - id: getKolPairs
    intent: Find KOLs who trade together
    question: Which KOLs trade the same tokens over short periods?
  phrasing_ops: 29
  slug: madeonsol-kol-api
- baseURL: https://madeonsol.com/api/v1
  baseurl_source: declared
  description: Nightly dataset manifests — per-dataset fingerprint and schema hash to cite an exact data state. Any key. 1 operation(s) of the keyed MadeOnSol API (Bearer msk_ key).
  name: MadeOnSol Meta API
  phrasing_intents:
  - id: getManifests
    intent: List dataset manifests
    question: Which dataset manifests are available for a given dataset?
  phrasing_ops: 1
  slug: madeonsol-meta-api
- baseURL: https://madeonsol.com/api/v1
  baseurl_source: declared
  description: Token MC dip/recovery alerts, evaluated every 250 ms. PRO+ (PRO 5 / ULTRA 25 / BUSINESS 125 rules). 6 operation(s) of the keyed MadeOnSol API (Bearer msk_ key).
  name: MadeOnSol Price Alerts API
  phrasing_intents:
  - id: getPriceAlerts
    intent: List my price alerts
    question: Which price alerts have I set up?
  - id: postPriceAlerts
    intent: Create a price alert
    question: How do I get an alert when a token's market cap drops by a set percentage?
  - id: getPriceAlertsById
    intent: Get one price alert
    question: What are the settings of a specific price alert?
  - id: patchPriceAlertsById
    intent: Update a price alert
    question: How do I pause or rename a price alert?
  - id: deletePriceAlertsById
    intent: Delete a price alert
    question: How do I permanently remove a price alert?
  - id: getPriceAlertsEvents
    intent: List price alert events
    question: What market cap dips and recoveries have my price alerts fired?
  phrasing_ops: 6
  slug: madeonsol-price-alerts-api
- baseURL: https://madeonsol.com/api/v1
  baseurl_source: declared
  description: Robinhood Chain (chain id 4663) coverage — same intel, EVM-native contracts (0x addresses, eth_amount, tx_hash). Bundled into existing tiers at no extra cost. 78 operation(s) of the keyed MadeOnSol AP
  name: MadeOnSol Robinhood Chain API
  phrasing_intents:
  - id: getRhcKolFeed
    intent: Read tracked KOL trades on Robinhood Chain
    question: Which KOLs on Robinhood Chain bought or sold a token recently?
  - id: getRhcKolLeaderboard
    intent: Rank KOLs by RHC trade activity
    question: Which KOLs trade most on Robinhood Chain?
  - id: getRhcKolHotTokens
    intent: Find tokens bought by 2+ KOLs
    question: Which tokens are showing up on the Robinhood Chain consensus list?
  - id: getRhcTokensHot
    intent: Find tokens bought by 2+ KOLs
    question: How do I find tokens bought by multiple KOLs on Robinhood Chain?
  - id: getRhcTokensTrending
    intent: Find tokens bought by 2+ KOLs
    question: Are any Robinhood Chain tokens moving up because several KOLs bought them?
  - id: getRhcKolCoordination
    intent: Find tokens KOLs are coordinating on
    question: Which tokens on Robinhood Chain are KOLs buying together?
  - id: getRhcKolFirstTouches
    intent: Find the first KOL buy of each token on RHC
    question: When did a tracked KOL first buy each token on Robinhood Chain?
  - id: getRhcKolByWallet
    intent: Get one KOL's RHC activity
    question: What has a specific KOL been doing on Robinhood Chain?
  phrasing_ops: 78
  slug: madeonsol-robinhood-chain-api
- baseURL: https://madeonsol.com/api/v1
  baseurl_source: declared
  description: Pre-confirmation pump.fun deploy detection — recent deploys, by-deployer feed, custom watchlist. PRO+ (curated to elite/good deployers); ULTRA gets every tier + watchlist + by-deployer. 5 operation(s)
  name: MadeOnSol Sniper API
  phrasing_intents:
  - id: getSniperRecent
    intent: List pre-confirm pump.fun deploys
    question: Which pump.fun token deploys are detected before the chain confirms them?
  - id: getSniperByDeployerByWallet
    intent: List a deployer's recent pre-confirm deploys
    question: What has a particular deployer deployed recently?
  - id: getSniperWatchlist
    intent: List my sniper watchlist
    question: Which deployers are on my sniper watchlist?
  - id: postSniperWatchlist
    intent: Add deployers to my sniper watchlist
    question: How do I add a deployer to my sniper watchlist?
  - id: deleteSniperWatchlistByWallet
    intent: Remove a deployer from my sniper watchlist
    question: How do I remove a deployer from my sniper watchlist?
  phrasing_ops: 5
  slug: madeonsol-sniper-api
- baseURL: https://madeonsol.com/api/v1
  baseurl_source: declared
  description: Public service health + data-quality status (no auth). 1 operation(s) of the keyed MadeOnSol API (Bearer msk_ key).
  name: MadeOnSol Status API
  phrasing_intents:
  - id: getStatus
    intent: Check the status of core services
    question: Are all core MadeOnSol services up and running?
  phrasing_ops: 1
  slug: madeonsol-status-api
- baseURL: https://madeonsol.com/api/v1
  baseurl_source: declared
  description: WebSocket stream tokens and live session management — 30 channels (16 Solana + 14 Robinhood Chain) on one socket, with seq/id on event frames and resume (memory, then up to 60 minutes of backfill from
  name: MadeOnSol Streaming API
  phrasing_intents:
  - id: postStreamToken
    intent: Get a WebSocket stream token
    question: How do I connect to the MadeOnSol realtime stream?
  - id: getStreamSessions
    intent: List live WebSocket stream sessions
    question: Which of my WebSocket stream sessions are still live?
  - id: deleteStreamSessionsById
    intent: Close a live WebSocket stream session
    question: How do I free a stream connection slot I'm holding?
  phrasing_ops: 3
  slug: madeonsol-streaming-api
- baseURL: https://madeonsol.com/api/v1
  baseurl_source: declared
  description: Token-level buyer-quality, cap-table, and filtered token directory. 26 operation(s) of the keyed MadeOnSol API (Bearer msk_ key).
  name: MadeOnSol Tokens API
  phrasing_intents:
  - id: getTokenByMint
    intent: Get a per-mint snapshot
    question: What is the price, market cap and 24h volume of a token?
  - id: getTokens
    intent: Browse tokens by market cap and liquidity
    question: Which tokens have market cap over $100B?
  - id: getTokensSearch
    intent: Resolve a ticker or name to token mints
    question: Which mint does the ticker BTC point to?
  - id: getTokensAlmostBonded
    intent: Find pump.fun tokens nearing graduation
    question: Which pump.fun tokens are close to bonding and moving fast?
  - id: postTokenBatch
    intent: Batch per-mint snapshots for up to 50 mints
    question: Can I get per-mint snapshots for many tokens in one call?
  - id: getTokensByMintBuyerQuality
    intent: Score a token's early buyers
    question: How good are the top 20 early buyers of a token?
  - id: getTokensByMintFlow
    intent: See organic vs fake volume for a token
    question: Is there wash trading on a token?
  - id: getTokensByMintTrades
    intent: Get a token's trade tape
    question: Who bought and sold a token, and at what price?
  phrasing_ops: 26
  slug: madeonsol-tokens-api
- baseURL: https://madeonsol.com/api/v1
  baseurl_source: declared
  description: Public Solana & Robinhood Chain tools directory search. 1 operation(s) of the keyed MadeOnSol API (Bearer msk_ key).
  name: MadeOnSol Tools API
  phrasing_intents:
  - id: getToolsSearch
    intent: Search the Solana and Robinhood Chain tools directory
    question: Which Solana dApps and Robinhood Chain tools are in the MadeOnSol directory?
  phrasing_ops: 1
  slug: madeonsol-tools-api
- baseURL: https://madeonsol.com/api/v1
  baseurl_source: declared
  description: 'Universal per-wallet endpoints: aggregate stats with cross-product flags, FIFO cost-basis PnL with daily curve, open positions with live unrealized, and cursor-paginated raw trades. PRO+. 10 operation'
  name: MadeOnSol Wallet API
  phrasing_intents:
  - id: getWalletByAddressFunding
    intent: See who funds a tracked wallet
    question: Which addresses have sent SOL to this wallet and to other tracked wallets?
  - id: getWalletByAddressFlags
    intent: Read a wallet's flags at a point in time
    question: What did you know about this wallet on a past date?
  - id: postWalletBatchTrades
    intent: Get recent trades for many wallets
    question: Can I pull recent trades for up to 50 wallets in one call?
  - id: postWalletBatchClassify
    intent: Classify many wallets as snipers, bundlers, etc.
    question: Is each of these wallets a sniper, bundler or dumper?
  - id: postWalletListScore
    intent: Score a custom list of wallets
    question: Can I score my own list of Solana wallets on trading performance?
  - id: getWalletByAddress
    intent: Get a wallet's stats and flags
    question: What are the 90-day stats and flags for a Solana wallet?
  - id: getWalletByAddressPnl
    intent: Get a wallet's PnL and daily curve
    question: What is the realized and unrealized PnL for a wallet?
  - id: getWalletByAddressPositions
    intent: Get only a wallet's open positions
    question: Which positions does a wallet hold right now?
  phrasing_ops: 10
  slug: madeonsol-wallet-api
- baseURL: https://madeonsol.com/api/v1
  baseurl_source: declared
  description: Track any Solana wallet — aggregate stats and recent trades. 6 operation(s) of the keyed MadeOnSol API (Bearer msk_ key).
  name: MadeOnSol Wallet Tracker API
  phrasing_intents:
  - id: getWalletTrackerSummary
    intent: Summarize tracked wallets
    question: How active are the wallets on my tracker?
  - id: getWalletTrackerTrades
    intent: Watch tracker wallets for trades
    question: What swaps and transfers have my tracked wallets made?
  - id: getWalletTrackerWatchlist
    intent: List tracked wallets
    question: Which wallets am I tracking?
  - id: postWalletTrackerWatchlist
    intent: Add a wallet to the tracker
    question: How do I start tracking a new wallet?
  - id: patchWalletTrackerWatchlistByAddress
    intent: Rename a tracked wallet
    question: Can I rename a wallet on my tracker?
  - id: deleteWalletTrackerWatchlistByAddress
    intent: Remove a wallet from the tracker
    question: How do I stop tracking a wallet?
  phrasing_ops: 6
  slug: madeonsol-wallet-tracker-api
- baseURL: https://madeonsol.com/api/v1
  baseurl_source: declared
  description: 'HMAC-signed webhook registrations for KOL, deployer, wallet-tracker, sniper, token momentum, RHC KOL and realtime developer activity (dev:activity, live since 2026-10-05) events. PRO+. 6 operation(s) '
  name: MadeOnSol Webhooks API
  phrasing_intents:
  - id: getWebhooks
    intent: List my registered webhooks
    question: Which webhooks have I registered to receive events?
  - id: postWebhooks
    intent: Register a webhook to receive events
    question: How do I get MadeOnSol events pushed to my own HTTPS endpoint?
  - id: getWebhooksById
    intent: Fetch one webhook
    question: What events and filters is a specific webhook subscribed to?
  - id: patchWebhooksById
    intent: Update or reactivate a webhook
    question: Can I change a webhook's URL or events after it's created?
  - id: deleteWebhooksById
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events for good?
  - id: postWebhooksTest
    intent: Send a test event to a webhook
    question: Can I test my HMAC verifier against a sample payload?
  phrasing_ops: 6
  slug: madeonsol-webhooks-api
- baseURL: https://madeonsol.com/api/x402/rhc
  baseurl_source: declared
  description: 'Keyless x402 pay-per-call subset of MadeOnSol for Robinhood Chain: 10 operations priced per call in USDG on Robinhood Chain (EIP-3009), no API key. A separate, smaller surface than the keyed MadeOnSol'
  name: MadeOnSol x402 Robinhood Chain API
  phrasing_intents:
  - id: rhc_kol_feed
    intent: Follow Robinhood Chain KOL trades
    question: Which Robinhood Chain KOLs are buying and selling right now?
  - id: rhc_kol_hot-tokens
    intent: Find tokens with KOL momentum
    question: Which tokens are showing accelerating buy interest from Robinhood Chain KOLs?
  - id: rhc_kol_leaderboard
    intent: Rank Robinhood Chain KOLs by PnL
    question: Who are the top Robinhood Chain KOL traders by PnL?
  - id: rhc_tokens_mint
    intent: Get a token's snapshot
    question: What is the current price, market cap and liquidity of a Robinhood Chain token?
  - id: rhc_tokens_mint_buyer-quality
    intent: Assess a token's early buyer quality
    question: Are the early buyers of this token dump clusters or recycled wallets?
  - id: rhc_tokens_mint_kol-consensus
    intent: See which KOLs bought a token
    question: Which Robinhood Chain KOLs bought a particular token?
  - id: rhc_tokens_mint_risk
    intent: Score a token's risk
    question: How risky is a Robinhood Chain token on a 0-100 scale?
  - id: rhc_tokens_mint_holders
    intent: List a token's top holders
    question: Who are the largest holders of a Robinhood Chain token?
  phrasing_ops: 10
  slug: madeonsol-x402-robinhood-chain-api
- baseURL: https://madeonsol.com/api/x402
  baseurl_source: declared
  description: 'Keyless x402 pay-per-call subset of MadeOnSol for Solana: 25 operations priced per call in USDC on Solana, no API key. A separate, smaller surface than the keyed MadeOnSol API.'
  name: MadeOnSol x402 Solana API
  phrasing_intents:
  - id: kol_coordination
    intent: Find tokens where many KOLs are accumulating
    question: Which tokens are several KOLs buying at once?
  - id: kol_feed
    intent: Follow real-time KOL trades
    question: What are the top KOLs buying and selling right now?
  - id: kol_leaderboard
    intent: Rank KOLs by PnL and win rate
    question: Who are the top-performing KOLs over a given period?
  - id: kol_pairs
    intent: See which KOLs co-trade the same tokens
    question: Which KOLs frequently trade the same tokens together?
  - id: kol_tokens_hot
    intent: Find tokens with accelerating KOL buy momentum
    question: Which tokens are seeing a surge in KOL buying interest?
  - id: kol_tokens_trending
    intent: Rank tokens by KOL buy volume
    question: Which tokens are seeing the most KOL buying volume right now?
  - id: kol_tokens_mint_entry-order
    intent: See who bought a token first
    question: Who were the first KOLs to buy a given token?
  - id: kol_compare
    intent: Compare several KOL wallets side by side
    question: How do two or more KOL wallets compare in performance?
  phrasing_ops: 25
  slug: madeonsol-x402-solana-api
artifact_total: 30
common:
- group: other
  href: https://artifacts.apis.io/madeonsol/capabilities/madeonsol-capability-edges.yml
  title: MadeOnSol Business Capability Map
  type: CapabilityMap
  url: capabilities/madeonsol-capability-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://madeonsol.com/feed.xml
- group: agent
  href: https://artifacts.apis.io/madeonsol/agentic-access/madeonsol-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/madeonsol-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/madeonsol/plans/madeonsol-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/madeonsol-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/madeonsol/rules/madeonsol-rules.yml
  title: ''
  type: Spectral
  url: rules/madeonsol-rules.yml
- group: build
  href: https://artifacts.apis.io/madeonsol/cli/madeonsol-cli.yml
  title: ''
  type: CLI
  url: cli/madeonsol-cli.yml
- group: operate
  href: https://artifacts.apis.io/madeonsol/changelog/madeonsol-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/madeonsol-changelog.yml
- group: design
  href: https://artifacts.apis.io/madeonsol/conventions/madeonsol-conventions.yml
  title: ''
  type: Conventions
  url: conventions/madeonsol-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://madeonsol.com/security
- group: auth
  href: https://artifacts.apis.io/madeonsol/authentication/madeonsol-authentication.yml
  title: ''
  type: Authentication
  url: authentication/madeonsol-authentication.yml
- group: design
  href: https://artifacts.apis.io/madeonsol/errors/madeonsol-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/madeonsol-problem-types.yml
- group: design
  href: https://artifacts.apis.io/madeonsol/conformance/madeonsol-conformance.yml
  title: ''
  type: Conformance
  url: conformance/madeonsol-conformance.yml
- group: agent
  href: https://artifacts.apis.io/madeonsol/llms/madeonsol-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/madeonsol-llms.txt
- group: auth
  href: https://artifacts.apis.io/madeonsol/well-known/madeonsol-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/madeonsol-security.txt
- group: agent
  href: https://artifacts.apis.io/madeonsol/well-known/madeonsol-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/madeonsol-well-known.yml
- group: other
  href: https://artifacts.apis.io/madeonsol/hosts/madeonsol-hosts.yml
  title: ''
  type: Hosts
  url: hosts/madeonsol-hosts.yml
- group: other
  href: https://artifacts.apis.io/madeonsol/vendors/madeonsol-vendors.yml
  title: ''
  type: Vendors
  url: vendors/madeonsol-vendors.yml
- group: build
  href: https://artifacts.apis.io/madeonsol/packages/madeonsol-packages.yml
  title: ''
  type: Packages
  url: packages/madeonsol-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://madeonsol.com/status
- group: auth
  title: ''
  type: Security
  url: https://madeonsol.com/security
- group: build
  title: ''
  type: SDKs
  url: https://madeonsol.com/best/sdks
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/madeonsol
- group: start
  title: ''
  type: DeveloperPortal
  url: https://madeonsol.com/developer
- group: operate
  title: ''
  type: ChangeLog
  url: https://madeonsol.com/changelog
- group: auth
  href: https://artifacts.apis.io/madeonsol/security/madeonsol-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/madeonsol-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/madeonsol/security/madeonsol-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/madeonsol-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/madeonsol/security/madeonsol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/madeonsol-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://madeonsol.com
- group: other
  title: ''
  type: APIsJSON
  url: https://madeonsol.com/.well-known/apis.json
- group: other
  title: ''
  type: APICatalog
  url: https://madeonsol.com/.well-known/api-catalog
- group: docs
  title: ''
  type: AsyncAPI
  url: https://madeonsol.com/api/v1/asyncapi.json
- group: agent
  title: ''
  type: AgentSkills
  url: https://madeonsol.com/skills/index.json
- group: docs
  title: ''
  type: MCPDocumentation
  url: https://madeonsol.com/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://madeonsol.com/api/agent-gateway/mcp
- group: agent
  title: ''
  type: MCPPackages
  url: https://madeonsol.com/mcp-packages.json
- group: other
  title: ''
  type: AgentsJSON
  url: https://madeonsol.com/agents.json
- group: other
  title: ''
  type: X402
  url: https://madeonsol.com/.well-known/x402
- group: agent
  title: ''
  type: LLMsFullTxt
  url: https://madeonsol.com/llms-full.txt
- group: docs
  title: ''
  type: Documentation
  url: https://madeonsol.com/api-docs
- group: operate
  title: ''
  type: Support
  url: https://madeonsol.com/about
- group: company
  title: ''
  type: Blog
  url: https://madeonsol.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://madeonsol.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://madeonsol.com/auth/login?next=%2F
- group: commercial
  title: ''
  type: TermsOfService
  url: https://madeonsol.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://madeonsol.com/privacy
- group: commercial
  href: https://artifacts.apis.io/madeonsol/terms/madeonsol-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/madeonsol-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/madeonsol/privacy/madeonsol-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/madeonsol-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/madeonsol/eligibility/madeonsol-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/madeonsol-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/madeonsol/ai-preferences/madeonsol-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/madeonsol-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/madeonsol/data-license/madeonsol-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/madeonsol-data-license.yml
created: '2026-09-28'
description: MadeOnSol provides on-chain intelligence APIs for Solana and Robinhood Chain, offering real-time KOL wallet tracking, deployer reputation scoring, and all-DEX trade streams. It also hosts a directory of tools and a developer API with SDKs and a pay-per-call x402 model.
finops:
- has_sources: true
  method: derived
  name: MadeOnSol Finops
  primary_unit: ''
  service_category: ''
  slug: madeonsol-finops
  template: true
image: https://madeonsol.com/opengraph-image?v=3
layout: provider
mcp_servers:
- description: ''
  name: MadeOnSol MCP Server
  slug: mcp
modified: '2026-10-06'
name: MadeOnSol
nav: Providers
network: true
overview: 'MadeOnSol publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Account API, Alpha API, and 18 more. Tagged areas include Blockchain, Analytics, Solana, and Robinhood Chain.


  The MadeOnSol catalog on APIs.io includes 1 Spectral governance ruleset.


  MadeOnSol''s developer surface includes CLI, changelog, authentication, documentation, support, engineering blog, pricing, and 43 more developer resources.'
plans:
- name: MadeOnSol Plans Pricing
  plan_count: 5
  slug: madeonsol-plans-pricing
- name: MadeOnSol Price Estimates
  plan_count: 0
  slug: madeonsol-price-estimates
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: MadeOnSol API Rules
  rule_count: 12
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 0
  slug: madeonsol-rules
score:
  band: exemplar
  composite: 68.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.57
      facet: regulatory
      mean: 15.1
      score: 38.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.72
  coverage:
    artifact_dirs: 35
    catalog_earned: 47.8
    catalog_earned_first_party: 12.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 15.9
    contract_quality: 71.7
    developer_ergonomics: 71.4
    discoverability: 76.7
    operational_transparency: 47.6
  previous_composite: 68.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 19
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/madeonsol/madeonsol-2026-10-11T110633.png
security:
- kind: authentication
  name: MadeOnSol Authentication
  slug: madeonsol-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MadeOnSol Domain Security
  slug: madeonsol-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: MadeOnSol Vulnerability Disclosure
  slug: madeonsol-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: MadeOnSol Trust Center
  slug: madeonsol-trust-center
  summary_line: GDPR
slug: madeonsol
tags:
- Blockchain
- Analytics
- Solana
- Robinhood Chain
website: https://madeonsol.com
---
