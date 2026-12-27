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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: signal
    delegated_identity: false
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Read-only JSON API for Braiins Pool, the oldest active Bitcoin mining pool (first block 2010, 1.29M+ BTC mined). Six documented endpoints: pool stats and recent blocks, user profile and rewards, daily'
  name: Braiins Pool API
  slug: braiins-pool-api
- baseURL: http://miner/api/v1
  baseurl_source: declared
  description: Read caller-owned balances and accounting transactions.
  name: Braiins Accounts API
  phrasing_intents:
  - id: getAccountBalances
    intent: Get my account balance
    question: How much satoshi is in my account right now?
  - id: getTransactions
    intent: List legacy mixed account transactions
    question: Can I still read the old combined stream of account transactions?
  - id: getSettlementTransactions
    intent: List settlement transactions
    question: Where can I see only my spot and contract settlement transactions?
  - id: getLockTransactions
    intent: List fund lock and unlock transactions
    question: Which transactions locked or released my funds?
  - id: getOnChainTransactions
    intent: List on-chain deposits and withdrawals
    question: What Bitcoin deposits and withdrawals have happened on-chain?
  phrasing_ops: 5
  slug: braiins-academy-accounts-api
- baseURL: http://miner/api/v1
  baseurl_source: declared
  description: The Actions API from Braiins — 8 operation(s) for actions.
  name: Braiins Actions API
  phrasing_intents:
  - id: factory_reset
    intent: Reset the miner to factory settings
    question: How do I factory reset my miner and wipe its network settings?
  - id: getLocateDeviceStatus
    intent: Check whether the locate LED is blinking
    question: Is the locate LED on my miner blinking?
  - id: setLocateDeviceStatus
    intent: Turn the locate LED on or off
    question: How do I make the locate LED blink to find a miner?
  - id: pauseMining
    intent: Pause mining temporarily
    question: How do I pause mining without rebooting the miner?
  - id: reboot
    intent: Reboot the miner
    question: How do I reboot the miner?
  - id: restart
    intent: Restart mining
    question: How do I restart mining after a pause?
  - id: resumeMining
    intent: Resume mining after a pause
    question: How do I resume mining after pausing it?
  - id: start
    intent: Start mining
    question: How do I start mining on the miner?
  phrasing_ops: 9
  slug: braiins-academy-actions-api
- baseURL: http://miner/api/v1
  baseurl_source: declared
  description: The Advanced Settings API from Braiins — 2 operation(s) for advanced settings.
  name: Braiins Advanced Settings API
  phrasing_intents:
  - id: getAdvancedSettings
    intent: Get advanced settings values
    question: What advanced settings have I changed from the defaults?
  - id: resetAllAdvancedSettings
    intent: Reset all advanced settings to defaults
    question: How do I reset every advanced setting back to its default value?
  - id: setAdvancedSettings
    intent: Set advanced settings values
    question: How do I change several advanced settings in one request?
  - id: getAdvancedSettingsSchema
    intent: Get the advanced settings schema
    question: What types and constraints do the advanced settings have?
  phrasing_ops: 4
  slug: braiins-academy-advanced-settings-api
- baseURL: http://miner/api/v1
  baseurl_source: declared
  description: The Authentication API from Braiins — 2 operation(s) for authentication.
  name: Braiins Authentication API
  phrasing_intents:
  - id: login
    intent: Log in with username and password
    question: How do I get an API token to call the Braiins OS API?
  - id: setPassword
    intent: Set or remove a user password
    question: How do I change my password on the Braiins OS API?
  phrasing_ops: 2
  slug: braiins-academy-authentication-api
- baseURL: http://miner/api/v1
  baseurl_source: declared
  description: Create, update, cancel, and inspect caller-owned spot-market bids.
  name: Braiins Bid orders API
  phrasing_intents:
  - id: spotGetCurrentBids
    intent: List my active spot bids
    question: Which of my spot bids are still active right now?
  - id: spotGetBids
    intent: List all my spot bids
    question: What has been the full history of my spot bids?
  - id: spotPlaceBid
    intent: Place a spot bid to buy hashrate
    question: How do I buy hashrate on the spot market right now?
  - id: spotEditBid
    intent: Change an existing spot bid
    question: Can I raise the price of a spot bid I already placed?
  - id: spotCancelBid
    intent: Cancel a spot bid
    question: Can I cancel a spot bid I placed before it fills?
  - id: spotGetBidDetail
    intent: Get a spot bid's details
    question: What state is a specific spot bid in, and how much has it delivered?
  - id: spotGetBidSpeedHistory
    intent: Get a spot bid's hashrate history
    question: How much hashrate has a spot bid delivered over time?
  - id: spotGetBidDeliveryHistory
    intent: Get a spot bid's share delivery history
    question: How many shares has a spot bid accepted, rejected or purchased?
  phrasing_ops: 8
  slug: braiins-academy-bid-orders-api
- baseURL: http://miner/api/v1
  baseurl_source: declared
  description: The Configuration API from Braiins — 2 operation(s) for configuration.
  name: Braiins Configuration API
  phrasing_intents:
  - id: getConstraints
    intent: List configuration constraints
    question: What constraints apply to my miner's configuration?
  - id: getMinerConfiguration
    intent: Get the miner's configuration
    question: What is my miner currently configured to do?
  phrasing_ops: 2
  slug: braiins-academy-configuration-api
- baseURL: http://miner/api/v1
  baseurl_source: declared
  description: Quote, schedule, manage, and inspect caller-owned fixed-duration contracts.
  name: Braiins Contracts API
  phrasing_intents:
  - id: getContracts
    intent: List my hashrate contracts
    question: Which SHA-256 contracts have I scheduled?
  - id: scheduleContract
    intent: Schedule a hashrate contract
    question: How do I reserve a fixed-duration contract for my mining pool?
  - id: quoteContractCreation
    intent: Quote a hashrate contract
    question: What would a new contract cost before I schedule it?
  - id: getCurrentContractPricing
    intent: Get current hashrate pricing
    question: What is the current price per PH for SHA-256 mining?
  - id: getCurrentContractCancelFees
    intent: Get current hashrate cancellation fees
    question: How much do I pay to cancel a contract early?
  - id: checkContractSpeedAvailability
    intent: Check hashrate capacity for a contract
    question: Is the hashrate I want still available?
  - id: getActiveContracts
    intent: List my pending, running or paused contracts
    question: Which of my contracts are still running or paused?
  - id: getContractDetail
    intent: Get a hashrate contract's details
    question: What are the schedule and status of one contract?
  phrasing_ops: 16
  slug: braiins-academy-contracts-api
- baseURL: http://miner/api/v1
  baseurl_source: declared
  description: The Cooling API from Braiins — 2 operation(s) for cooling.
  name: Braiins Cooling API
  phrasing_intents:
  - id: setCoolingMode
    intent: Set the miner's cooling mode
    question: How do I switch my miner's cooling mode to auto or manual?
  - id: getCoolingState
    intent: Get the miner's cooling state
    question: What are the current fan states and temperatures on my miner?
  phrasing_ops: 2
  slug: braiins-academy-cooling-api
- baseURL: http://miner/api/v1
  baseurl_source: declared
  description: The Documentation API from Braiins — 1 operation(s) for documentation.
  name: Braiins Documentation API
  phrasing_intents:
  - id: getOpenApiSchema
    intent: Get the OpenAPI schema
    question: Where can I download the OpenAPI JSON schema for Braiins OS?
  phrasing_ops: 1
  slug: braiins-academy-documentation-api
- baseURL: http://miner/api/v1
  baseurl_source: declared
  description: The License API from Braiins — 2 operation(s) for license.
  name: Braiins License API
  phrasing_intents:
  - id: applyContractKey
    intent: Apply a custom contract key
    question: How do I install a custom contract key on my miner?
  - id: getLicenseState
    intent: Check the miner's license state
    question: Is my miner's license valid or expired?
  phrasing_ops: 2
  slug: braiins-academy-license-api
- baseURL: http://miner/api/v1
  baseurl_source: declared
  description: Spot-market rules, units, and fees needed to construct valid orders.
  name: Braiins Market configuration API
  phrasing_intents:
  - id: spotGetMarketSettings
    intent: Read spot market settings and rules
    question: Is the spot market currently open for bids?
  - id: getFeeStructure
    intent: Read spot market fee structure
    question: What fees apply when a spot bid settles?
  phrasing_ops: 2
  slug: braiins-academy-market-configuration-api
- baseURL: http://miner/api/v1
  baseurl_source: declared
  description: Public statistics, order-book snapshots, trades, and OHLCV bars.
  name: Braiins Market data API
  phrasing_intents:
  - id: spotGetMarketStats
    intent: Get spot market statistics
    question: What are the headline values of the spot hashpower market right now?
  - id: spotGetOrderbookSnapshot
    intent: Get the spot order book snapshot
    question: What are the current bid and ask depths on the spot market?
  - id: spotGetMarketTrades
    intent: Get recent spot market trades
    question: What has been traded on the spot market recently?
  - id: spotGetMarketBars
    intent: Get OHLCV bars for the spot market
    question: What are the open, high, low, close and volume bars for the spot market?
  phrasing_ops: 4
  slug: braiins-academy-market-data-api
- baseURL: http://miner/api/v1
  baseurl_source: declared
  description: The Miner API from Braiins — 8 operation(s) for miner.
  name: Braiins Miner API
  phrasing_intents:
  - id: getMinerDetails
    intent: Get the miner's hardware and firmware details
    question: What hardware model and firmware version is my miner running?
  - id: getMinerErrors
    intent: List errors reported by the miner
    question: Which errors has my miner reported recently?
  - id: getHashboards
    intent: Get hashboard status and stats
    question: How are each of my hashboards performing?
  - id: updateHashboards
    intent: Enable or disable hashboards
    question: Can I turn off a faulty hashboard without rebooting?
  - id: getLog
    intent: Stream a miner log file
    question: Can I stream the miner's error log?
  - id: getMinerStats
    intent: Get miner hashrate and pool stats
    question: What is my current hashrate and pool performance?
  - id: getMinerStatus
    intent: Stream the miner's status
    question: Is my miner currently running, paused or restricted?
  - id: getMinerDetailedStatus
    intent: Stream detailed miner status
    question: Is the miner stopped, starting, running or stopping?
  phrasing_ops: 9
  slug: braiins-academy-miner-api
- baseURL: http://miner/api/v1
  baseurl_source: declared
  description: The Network API from Braiins — 2 operation(s) for network.
  name: Braiins Network API
  phrasing_intents:
  - id: getNetwork
    intent: Get detailed network information
    question: What IP, MAC and DNS settings does my miner have?
  - id: getNetworkConfiguration
    intent: Get the miner's network settings
    question: What IP configuration and routing does the miner use?
  - id: updateNetworkConfiguration
    intent: Change the miner's network settings
    question: How do I change the miner's hostname?
  phrasing_ops: 3
  slug: braiins-academy-network-api
- baseURL: http://miner/api/v1
  baseurl_source: declared
  description: The Performance API from Braiins — 18 operation(s) for performance.
  name: Braiins Performance API
  phrasing_intents:
  - id: setDps
    intent: Set Dynamic Performance Scaling (DPS)
    question: How do I turn on Dynamic Performance Scaling on my miner?
  - id: getEfficiencyProfile
    intent: Get the miner's efficiency profile
    question: What performance curve points does my miner use?
  - id: setHashrateTarget
    intent: Set a hashrate target
    question: How do I set a fixed hashrate target for my miner?
  - id: decrementHashrateTarget
    intent: Lower the hashrate target by a value
    question: How do I reduce the hashrate target by a fixed amount?
  - id: setDefaultHashrateTarget
    intent: Set the default hashrate target
    question: How do I save my current hashrate target as the default?
  - id: incrementHashrateTarget
    intent: Raise the hashrate target by a value
    question: How do I increase the hashrate target by a fixed amount?
  - id: relativeHashrateTarget
    intent: Set hashrate target as a percentage of a reference
    question: How do I set mining power as a percentage of sticker hashrate?
  - id: getPerformanceMode
    intent: Get the miner's performance mode
    question: Is my miner in manual or tuner mode?
  phrasing_ops: 19
  slug: braiins-academy-performance-api
- baseURL: http://miner/api/v1
  baseurl_source: declared
  description: The Pools API from Braiins — 3 operation(s) for pools.
  name: Braiins Pools API
  phrasing_intents:
  - id: getPools
    intent: List pool groups
    question: Which mining pool groups are configured on my device?
  - id: createPoolGroup
    intent: Create a pool group
    question: How do I group several mining pools together?
  - id: setBatchPools
    intent: Replace all pool groups
    question: Can I overwrite every pool group in one request?
  - id: updatePoolGroup
    intent: Update a pool group
    question: How do I change the pools in an existing group?
  - id: deletePool
    intent: Delete a pool group
    question: How do I remove a pool group I no longer use?
  phrasing_ops: 5
  slug: braiins-academy-pools-api
- baseURL: http://miner/api/v1
  baseurl_source: declared
  description: The Upgrade API from Braiins — 3 operation(s) for upgrade.
  name: Braiins Upgrade API
  phrasing_intents:
  - id: getAutoUpgradeStatus
    intent: Get auto-upgrade settings
    question: Is auto-upgrade enabled on my miner?
  - id: updateAutoUpgradeConfig
    intent: Turn auto-upgrade on or off
    question: How do I enable auto-upgrade for my miners?
  - id: restoreStock
    intent: Restore the miner to stock firmware
    question: How do I restore my miner to its original stock firmware?
  - id: systemUpgrade
    intent: Upgrade the miner's system
    question: How do I install a new BraiinsOS version on my miner?
  phrasing_ops: 4
  slug: braiins-academy-upgrade-api
- baseURL: http://miner/api/v1
  baseurl_source: declared
  description: The Version API from Braiins — 1 operation(s) for version.
  name: Braiins Version API
  phrasing_intents:
  - id: getApiVersion
    intent: Get the API version
    question: Which major, minor and patch version of the API is the server on?
  phrasing_ops: 1
  slug: braiins-academy-version-api
artifact_total: 31
common:
- group: other
  href: https://artifacts.apis.io/braiins-academy/capabilities/braiins-academy-capability-edges.yml
  title: Braiins Business Capability Map
  type: CapabilityMap
  url: capabilities/braiins-academy-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/braiins-academy/overlays/braiins-academy-braiins-os-public-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/braiins-academy-braiins-os-public-rest-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/braiins-academy/overlays/braiins-academy-braiins-hashpower-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/braiins-academy-braiins-hashpower-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://braiins.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://academy.braiins.com
- group: docs
  title: ''
  type: Documentation
  url: https://academy.braiins.com
- group: docs
  title: ''
  type: APIReference
  url: https://developer.braiins-os.com/latest/openapi.html
- group: start
  title: ''
  type: GettingStarted
  url: https://academy.braiins.com/braiins-hashpower/quick-start.md
- group: company
  title: ''
  type: Blog
  url: https://braiins.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/braiins
- group: operate
  title: ''
  type: Support
  url: https://help.braiins.com/en/support/tickets/new
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.braiins.com
- group: start
  title: ''
  type: SignUp
  url: https://manager.braiins.com/sign-up
- group: commercial
  title: ''
  type: Pricing
  url: https://braiins.com/manager/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://braiins.com/legal/braiins-general-terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://braiins.com/legal/privacy-policy
- group: learn
  title: ''
  type: X-Academy
  url: https://academy.braiins.com
- group: other
  title: ''
  type: X-Product-Pool
  url: https://braiins.com/pool
- group: other
  title: ''
  type: X-Product-Firmware
  url: https://braiins.com/os/plus
- group: other
  title: ''
  type: X-StratumV2
  url: https://braiins.com/stratum-v2
- group: build
  title: ''
  type: Integrations
  url: https://braiins.com/marketplace
- group: auth
  href: https://artifacts.apis.io/braiins-academy/authentication/braiins-academy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/braiins-academy-authentication.yml
- group: design
  href: https://artifacts.apis.io/braiins-academy/conventions/braiins-academy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/braiins-academy-conventions.yml
- group: design
  href: https://artifacts.apis.io/braiins-academy/errors/braiins-academy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/braiins-academy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/braiins-academy/lifecycle/braiins-academy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/braiins-academy-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/braiins-academy/lifecycle/braiins-academy-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/braiins-academy-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/braiins-academy/changelog/braiins-academy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/braiins-academy-changelog.yml
- group: design
  href: https://artifacts.apis.io/braiins-academy/conformance/braiins-academy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/braiins-academy-conformance.yml
- group: auth
  href: https://artifacts.apis.io/braiins-academy/security/braiins-academy-trust-center.yml
  title: ''
  type: Compliance
  url: security/braiins-academy-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/braiins-academy/security/braiins-academy-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/braiins-academy-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/braiins-academy/security/braiins-academy-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/braiins-academy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/braiins-academy/security/braiins-academy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/braiins-academy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/braiins-academy/well-known/braiins-academy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/braiins-academy-security.txt
- group: agent
  href: https://artifacts.apis.io/braiins-academy/well-known/braiins-academy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/braiins-academy-well-known.yml
- group: auth
  href: https://artifacts.apis.io/braiins-academy/security/braiins-academy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/braiins-academy-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/braiins-academy/rate-limits/braiins-academy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/braiins-academy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/braiins-academy/plans/braiins-academy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/braiins-academy-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/braiins-academy/finops/braiins-academy-finops.yml
  title: ''
  type: FinOps
  url: finops/braiins-academy-finops.yml
- group: build
  href: https://artifacts.apis.io/braiins-academy/packages/braiins-academy-packages.yml
  title: ''
  type: Packages
  url: packages/braiins-academy-packages.yml
- group: build
  href: https://artifacts.apis.io/braiins-academy/cli/braiins-academy-cli.yml
  title: ''
  type: CLI
  url: cli/braiins-academy-cli.yml
- group: start
  href: https://artifacts.apis.io/braiins-academy/sandbox/braiins-academy-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/braiins-academy-sandbox.yml
- group: design
  href: https://artifacts.apis.io/braiins-academy/data-model/braiins-academy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/braiins-academy-data-model.yml
- group: agent
  href: https://artifacts.apis.io/braiins-academy/llms/braiins-academy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/braiins-academy-llms.txt
- group: agent
  href: https://artifacts.apis.io/braiins-academy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/braiins-academy/mcp/braiins-academy-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/braiins-academy-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/braiins-academy/terms/braiins-academy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/braiins-academy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/braiins-academy/privacy/braiins-academy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/braiins-academy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/braiins-academy/eligibility/braiins-academy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/braiins-academy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/braiins-academy/ai-preferences/braiins-academy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/braiins-academy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/braiins-academy/data-license/braiins-academy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/braiins-academy-data-license.yml
created: '2025-03-01'
description: 'Braiins is a Prague-based Bitcoin mining technology company that operates the world''s longest-running Bitcoin mining pool (Slush Pool, now Braiins Pool, mining since 2010), builds Braiins OS autotuning ASIC firmware, and co-developed Stratum V2, the successor mining-pool protocol. Three of its products publish an API: Braiins OS ships a Public API over both gRPC and REST that runs on the miner itself (63 REST operations, 16 proto3 service files); Braiins Hashpower publishes an OpenAPI 3.1 contract for its spot hashrate marketplace and fixed-duration contracts (35 operations); and Braiins Pool exposes six read-only JSON endpoints for pool, worker and reward statistics. Braiins Manager gates its own public API behind a paid tier. Braiins completed a SOC 2 Type 2 audit in 2025 and publishes a vulnerability disclosure policy with a five-business-day response commitment.'
finops:
- has_sources: true
  method: derived
  name: Braiins Finops
  primary_unit: settled amount during order execution
  service_category: ''
  slug: braiins-academy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/braiins-academy.png
layout: provider
modified: '2026-09-04'
name: Braiins
nav: Providers
network: true
overview: 'Braiins publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Accounts API, Actions API, Advanced Settings API, and 16 more. Tagged areas include Bitcoin Mining, Cryptocurrency, Mining Pool, Mining Firmware, and Blockchain.


  The Braiins catalog on APIs.io includes 1 Spectral governance ruleset.


  Braiins'' developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, pricing, and 43 more developer resources.'
plans:
- name: Braiins Plans Pricing
  plan_count: 1
  slug: braiins-academy-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 4
  name: Braiins Rate Limits
  slug: braiins-academy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Braiins API Rules
  rule_count: 56
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 14
  slug: braiins-academy-rules
score:
  band: strong
  composite: 65.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.81
      facet: regulatory
      mean: 13.2
      score: 31.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.39
  coverage:
    artifact_dirs: 38
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 31.8
    contract_quality: 56.1
    developer_ergonomics: 66.9
    discoverability: 83.9
    operational_transparency: 64.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - czech-republic
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 65.4
  provenance:
    conformance: first-party
    contracts:
      callable: 27.8
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/braiins-academy/braiins-academy-2026-06-20T173627.png
security:
- kind: authentication
  name: Braiins Authentication
  slug: braiins-academy-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Braiins Domain Security
  slug: braiins-academy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Braiins Vulnerability Disclosure
  slug: braiins-academy-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Braiins Trust Center
  slug: braiins-academy-trust-center
  summary_line: SOC 2 Type 2, ISO 27001
skill_count: 4
skills:
- name: buy-hashrate-on-the-spot-market
  slug: braiins-academy-buy-hashrate-on-the-spot-market
  url: https://artifacts.apis.io/braiins-academy/skills/braiins-academy-buy-hashrate-on-the-spot-market.md
- name: curtail-a-miner-on-an-energy-signal
  slug: braiins-academy-curtail-a-miner-on-an-energy-signal
  url: https://artifacts.apis.io/braiins-academy/skills/braiins-academy-curtail-a-miner-on-an-energy-signal.md
- name: roll-a-fleet-onto-braiins-os
  slug: braiins-academy-roll-a-fleet-onto-braiins-os
  url: https://artifacts.apis.io/braiins-academy/skills/braiins-academy-roll-a-fleet-onto-braiins-os.md
- name: schedule-and-unwind-a-hashrate-contract
  slug: braiins-academy-schedule-and-unwind-a-hashrate-contract
  url: https://artifacts.apis.io/braiins-academy/skills/braiins-academy-schedule-and-unwind-a-hashrate-contract.md
slug: braiins-academy
tags:
- Bitcoin Mining
- Cryptocurrency
- Mining Pool
- Mining Firmware
- Blockchain
- Hashrate Marketplace
- Mining Management
- ASIC
- Energy
website: https://braiins.com
---
