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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 2
  name: philidor-io Agentic Access
  operation_count: 120
  slug: philidor-io-agentic-access
  summary_line: 120 operations · 17 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.philidor.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Access API from philidor-io — 2 operation(s) for access.
  name: philidor-io Access API
  phrasing_intents:
  - id: getMe
    intent: Check my API key's limits and usage
    question: What rate limits apply to my API key?
  - id: listGatedFamilyRefusals
    intent: List data families I'm not served
    question: Which data families am I not served and what plan unlocks each?
  phrasing_ops: 2
  slug: philidor-io-access-api
- baseURL: https://api.philidor.io
  baseurl_source: declared
  conformant_ops: 2
  description: The Assets API from philidor-io — 2 operation(s) for assets.
  name: philidor-io Assets API
  phrasing_intents:
  - id: getV1StablecoinsAllocators
    intent: Look up institutional backing allocators
    question: Which institutions hold Sky, Grove and Spark capital?
  - id: getV1StablecoinsBacking
    intent: Look up stablecoin collateral backing
    question: What collateral backs tracked stablecoins?
  phrasing_ops: 2
  slug: philidor-io-assets-api
- baseURL: https://api.philidor.io
  baseurl_source: declared
  description: The Baskets API from philidor-io — 11 operation(s) for baskets.
  name: philidor-io Baskets API
  phrasing_intents:
  - id: getV1BasketsWebhooks
    intent: List webhook subscriptions across baskets
    question: Which webhook subscriptions exist across all baskets in my organisation?
  - id: getV1Baskets
    intent: List published reference baskets
    question: What reference baskets have been published?
  - id: getV1BasketsId
    intent: Get a basket's current or historical version
    question: What does a basket contain right now?
  - id: getV1BasketsIdVersions
    intent: List a basket's version history
    question: Which versions has a basket had?
  - id: getV1BasketsIdMethodologyVersions
    intent: List a basket's methodology version history
    question: Which methodology versions has a basket published and when did each become active?
  - id: getV1BasketsIdChanges
    intent: Get per-rebalance diffs for a basket
    question: What changed in a basket between rebalances?
  - id: getV1BasketsIdVersionVersionId
    intent: Get an immutable basket version snapshot
    question: Can I read an immutable snapshot of a basket version?
  - id: postV1BasketsIdWebhooks
    intent: Subscribe a webhook to a basket
    question: How do I get basket events pushed to my endpoint?
  phrasing_ops: 12
  slug: philidor-io-baskets-api
- baseURL: https://api.philidor.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Curators API from philidor-io — 3 operation(s) for curators.
  name: philidor-io Curators API
  phrasing_intents:
  - id: getV1Curators
    intent: List fund curators
    question: Which fund curators manage vaults and what are their TVL and APR?
  - id: getV1CuratorsId
    intent: Get a curator and its vaults
    question: What vaults does a particular fund curator manage?
  - id: getV1CuratorsIdEvents
    intent: List a curator's events
    question: What events has a fund curator been involved in?
  phrasing_ops: 3
  slug: philidor-io-curators-api
- baseURL: https://api.philidor.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Events API from philidor-io — 4 operation(s) for events.
  name: philidor-io Events API
  phrasing_intents:
  - id: getV1Events
    intent: List DeFi events
    question: Which DeFi events have happened on a protocol or chain recently?
  - id: getV1EventsGroupGroupKey
    intent: Get the current event in a headline group
    question: What is the latest headline for a deduplicated event group?
  - id: getV1EventsId
    intent: Get a DeFi event's detail
    question: What happened in a specific DeFi event, including affected vaults?
  - id: streamEvents
    intent: Stream DeFi events live
    question: Can I get DeFi events as they happen?
  phrasing_ops: 4
  slug: philidor-io-events-api
- baseURL: https://api.philidor.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Evidence API from philidor-io — 1 operation(s) for evidence.
  name: philidor-io Evidence API
  phrasing_intents:
  - id: getV1EvidenceSigners
    intent: List addresses that can sign incident evidence
    question: Which Philidor addresses are trusted to sign incident evidence packs?
  phrasing_ops: 1
  slug: philidor-io-evidence-api
- baseURL: https://api.philidor.io
  baseurl_source: declared
  description: The Graph API from philidor-io — 13 operation(s) for graph.
  name: philidor-io Graph API
  phrasing_intents:
  - id: getV1GraphLookThrough
    intent: Look through vaults to underlying exposures
    question: How do I resolve vault positions to their underlying collateral and oracle dependencies?
  - id: getV1GraphIncidentExposure
    intent: Exposure to issuers with incident history
    question: Which issuers in my vaults have a history of external incidents?
  - id: getV1GraphIncidentExposureSummary
    intent: Summary of issuer incident exposure
    question: What is the aggregate issuer breakdown of incident-experienced exposure?
  - id: getV1GraphCuratorExposure
    intent: Exposure graph for a curator
    question: What vaults does a curator manage and what is their TVL?
  - id: getV1GraphExpectedDependencyLoss
    intent: Expected dependency loss for vaults
    question: How much dependency loss is expected for my vaults over three months?
  - id: getV1GraphExpectedDependencyLossSummary
    intent: Summary of dependency loss bands
    question: How many vaults fall into each dependency loss band?
  - id: getV1GraphDecisionIdVerify
    intent: Verify a signed decision
    question: How do I check that a signed decision envelope is valid?
  - id: getV1GraphAttestationIdVerify
    intent: Verify a compliance attestation
    question: How do I verify a compliance attestation?
  phrasing_ops: 13
  slug: philidor-io-graph-api
- baseURL: https://api.philidor.io
  baseurl_source: declared
  description: The Integrations API from philidor-io — 1 operation(s) for integrations.
  name: philidor-io Integrations API
  phrasing_intents:
  - id: getV1IntegrationsRoycoMarketsSlug
    intent: Get a Royco Dawn market
    question: What are the senior and junior tranche metrics for a Royco Dawn market?
  phrasing_ops: 1
  slug: philidor-io-integrations-api
- baseURL: https://api.philidor.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Markets API from philidor-io — 3 operation(s) for markets.
  name: philidor-io Markets API
  phrasing_intents:
  - id: getV1Markets
    intent: List lending markets
    question: Which lending markets are available on a chain?
  - id: getV1MarketsId
    intent: Get a lending market
    question: What are the reserves and rates of one lending market?
  - id: getV1MarketsIdEvents
    intent: List risk events for a market
    question: What incidents or liquidations happened on a lending market?
  phrasing_ops: 3
  slug: philidor-io-markets-api
- baseURL: https://api.philidor.io
  baseurl_source: declared
  conformant_ops: 2
  description: The Methodology API from philidor-io — 2 operation(s) for methodology.
  name: philidor-io Methodology API
  phrasing_intents:
  - id: getV1Methodology
    intent: List the per-category scoring methodology
    question: What per-category weights are in force for scoring?
  - id: getV1MethodologyVault
    intent: List the vault composite scoring methodology
    question: What weights make up the vault score?
  phrasing_ops: 2
  slug: philidor-io-methodology-api
- baseURL: https://api.philidor.io
  baseurl_source: declared
  description: The Ondo API from philidor-io — 5 operation(s) for ondo.
  name: philidor-io Ondo API
  phrasing_intents:
  - id: getV1AssetsMachineScoresAssetId
    intent: Get an automated asset score
    question: How do I check the automated score for an asset?
  - id: getV1OndoGlobalMarkets
    intent: List Ondo global markets
    question: Which Ondo assets are available globally?
  - id: getV1OndoGlobalMarketsSymbol
    intent: Look up an Ondo asset by symbol
    question: What are the facts for an Ondo asset by symbol?
  - id: getV1OndoGlobalMarketsSymbolData
    intent: Get Ondo historical and per-chain data
    question: What is the full share-multiplier history for an Ondo asset?
  - id: getV1OndoGlobalMarketsSymbolStream
    intent: Get latest Ondo stream observations
    question: What are the latest display prices and OHLC for an Ondo asset?
  phrasing_ops: 5
  slug: philidor-io-ondo-api
- baseURL: https://api.philidor.io
  baseurl_source: declared
  description: The Oracle Vector API from philidor-io — 1 operation(s) for oracle vector.
  name: philidor-io Oracle Vector API
  phrasing_intents:
  - id: getV1OracleVectorFreshness
    intent: Check Oracle feed freshness and deviation
    question: How fresh is the Oracle price feed right now?
  phrasing_ops: 1
  slug: philidor-io-oracle-vector-api
- baseURL: https://api.philidor.io
  baseurl_source: declared
  description: The Portfolio API from philidor-io — 2 operation(s) for portfolio.
  name: philidor-io Portfolio API
  phrasing_intents:
  - id: postV1PortfolioOverlap
    intent: Compute effective-N and overlap of a portfolio
    question: How independent are the positions in my portfolio?
  - id: getV1AddressAddressPositions
    intent: Get an address's DeFi vault positions
    question: What DeFi vault positions does an Ethereum address hold?
  phrasing_ops: 2
  slug: philidor-io-portfolio-api
- baseURL: https://api.philidor.io
  baseurl_source: declared
  description: The Proof of Reserve API from philidor-io — 3 operation(s) for proof of reserve.
  name: philidor-io Proof of Reserve API
  phrasing_intents:
  - id: getV1Por
    intent: List proof-of-reserve KPIs for all issuers
    question: What is the collateral ratio across all stablecoin issuers?
  - id: getV1PorIssuer
    intent: Get one issuer's proof-of-reserve dashboard
    question: What collateral ratio does one issuer report?
  - id: getV1PorIssuerHistory
    intent: Get an issuer's daily reserve history
    question: How has one issuer's collateral ratio changed day by day?
  phrasing_ops: 3
  slug: philidor-io-proof-of-reserve-api
- baseURL: https://api.philidor.io
  baseurl_source: declared
  description: The Protocols API from philidor-io — 2 operation(s) for protocols.
  name: philidor-io Protocols API
  phrasing_intents:
  - id: getV1Protocols
    intent: List DeFi protocols with active vaults
    question: Which DeFi protocols have active vaults and what are their TVLs?
  - id: getV1ProtocolsId
    intent: Get a protocol's details and vaults
    question: What vaults, versions and incidents does a specific protocol have?
  phrasing_ops: 2
  slug: philidor-io-protocols-api
- baseURL: https://api.philidor.io
  baseurl_source: declared
  description: The Reference API from philidor-io — 10 operation(s) for reference.
  name: philidor-io Reference API
  phrasing_intents:
  - id: getV1Chains
    intent: List chains with active vaults and TVL
    question: Which blockchains have active vaults and how much TVL do they hold?
  - id: getV1AssetsByNetworkCaip2AddressFinancials
    intent: Get issuer financials for a native token
    question: What are the issuer-reported financials for a native token on a specific chain?
  - id: getV1AssetsByNetworkCaip2AddressAssessment
    intent: Get the verified assessment of a native token
    question: Is this native token on a specific chain currently assessed and verified?
  - id: getV1Assets
    intent: List deposit and collateral assets
    question: Which assets can I deposit or use as collateral?
  - id: getV1AssetsSymbolCollateral
    intent: View collateral exposure for an asset
    question: How much collateral exposure does an asset have across vaults?
  - id: getV1AssetsSymbolHistory
    intent: Get investable TVL and APR history for an asset
    question: How has the investable TVL and APR of an asset changed over time?
  - id: getV1AssetsSymbolPegHistory
    intent: Get peg price history for an asset
    question: How has an asset's peg price moved over the last days?
  - id: getV1AssetsEnrichedFacets
    intent: Count enriched assets by category and risk tier
    question: How many enriched assets are in each risk tier across all categories?
  phrasing_ops: 10
  slug: philidor-io-reference-api
- baseURL: https://api.philidor.io
  baseurl_source: declared
  description: The Research API from philidor-io — 6 operation(s) for research.
  name: philidor-io Research API
  phrasing_intents:
  - id: listResearchPredictions
    intent: List research predictions
    question: Which research predictions are available for a given outcome and horizon?
  - id: listResearchBacktests
    intent: List research backtests
    question: What backtest results exist for a model version?
  - id: listResearchModelHealth
    intent: Check research model health
    question: How healthy are the research models?
  - id: listResearchSources
    intent: List research sources
    question: Where do the research tables come from?
  - id: listResearchValidationReports
    intent: List research validation reports
    question: Which precomputed research validation reports exist for a model version?
  - id: listResearchClaims
    intent: List research claims
    question: What research claims have been made?
  phrasing_ops: 6
  slug: philidor-io-research-api
- baseURL: https://api.philidor.io
  baseurl_source: declared
  description: The Reviewers API from philidor-io — 1 operation(s) for reviewers.
  name: philidor-io Reviewers API
  phrasing_intents:
  - id: getV1Reviewers
    intent: List methodology reviewers
    question: Who are the methodology reviewers at Philidor?
  phrasing_ops: 1
  slug: philidor-io-reviewers-api
- baseURL: https://api.philidor.io
  baseurl_source: declared
  description: The Royco API from philidor-io — 1 operation(s) for royco.
  name: philidor-io Royco API
  phrasing_intents:
  - id: getV1IntegrationsRoycoMarketsSlug
    intent: Get a Royco Dawn market
    question: What are the senior and junior tranche metrics for a Royco Dawn market?
  phrasing_ops: 1
  slug: philidor-io-royco-api
- baseURL: https://api.philidor.io
  baseurl_source: declared
  description: The RWA API from philidor-io — 5 operation(s) for rwa.
  name: philidor-io RWA API
  phrasing_intents:
  - id: getV1Rwa
    intent: List tokenized real-world assets
    question: Which tokenized treasury, T-bill-backed stable or RWA credit assets are in the universe?
  - id: getV1RwaFacets
    intent: Count RWA assets by filter
    question: How many RWA assets exist in each category?
  - id: getV1RwaCoverage
    intent: Report RWA field coverage and source quality
    question: How complete is the data coverage across the RWA universe?
  - id: getV1RwaStatsHistory
    intent: Get tokenized fund AUM history
    question: How has the AUM of tokenized funds changed over time?
  - id: getV1RwaAssetId
    intent: Get an RWA asset's full record
    question: What issuer, dimensions and basket membership does a tokenized asset have?
  phrasing_ops: 5
  slug: philidor-io-rwa-api
- baseURL: https://api.philidor.io
  baseurl_source: declared
  description: The Security events API from philidor-io — 2 operation(s) for security events.
  name: philidor-io Security events API
  phrasing_intents:
  - id: listSecurityEventLosses
    intent: List security incidents with a USD loss
    question: Which DeFi hacks have caused a dollar loss?
  - id: listSecurityEvents
    intent: List published security events
    question: What security incidents have been published by an editor?
  phrasing_ops: 2
  slug: philidor-io-security-events-api
- baseURL: https://api.philidor.io
  baseurl_source: declared
  description: The Signals API from philidor-io — 2 operation(s) for signals.
  name: philidor-io Signals API
  phrasing_intents:
  - id: listSignals
    intent: List news signals
    question: What news signals are published about a company or entity?
  - id: getSignal
    intent: Get a news signal
    question: What does a specific news signal say?
  phrasing_ops: 2
  slug: philidor-io-signals-api
- baseURL: https://api.philidor.io
  baseurl_source: declared
  description: The Stats API from philidor-io — 3 operation(s) for stats.
  name: philidor-io Stats API
  phrasing_intents:
  - id: getV1Stats
    intent: Get platform-wide TVL and vault stats
    question: What is the total value locked across the platform?
  - id: getV1StatsHistory
    intent: Get platform stats as a time series
    question: How has total value locked changed day by day?
  - id: getV1StatsRatingDynamics
    intent: Track vault tier migration over time
    question: How many vaults were upgraded or downgraded recently?
  phrasing_ops: 3
  slug: philidor-io-stats-api
- baseURL: https://api.philidor.io
  baseurl_source: declared
  description: The System API from philidor-io — 2 operation(s) for system.
  name: philidor-io System API
  phrasing_intents:
  - id: getV1Health
    intent: Check the platform health
    question: Is the platform up and responding to health checks?
  - id: getV1Status
    intent: Get the platform status
    question: What is the current status of the platform?
  phrasing_ops: 2
  slug: philidor-io-system-api
- baseURL: https://api.philidor.io
  baseurl_source: declared
  description: The User agents API from philidor-io — 2 operation(s) for user agents.
  name: philidor-io User agents API
  phrasing_intents:
  - id: getV1UsersAddressAgents
    intent: Get a wallet's persisted agents
    question: What agents and config are persisted for a wallet?
  - id: putV1UsersAddressAgents
    intent: Replace a wallet's agents
    question: How do I replace the agents stored for a wallet?
  - id: getV1UsersAddressAgentsAuthMessage
    intent: Get the message to sign for wallet agents
    question: What message do I need to sign before fetching or replacing a wallet's agents?
  phrasing_ops: 3
  slug: philidor-io-user-agents-api
- baseURL: https://api.philidor.io
  baseurl_source: declared
  description: The User chat API from philidor-io — 1 operation(s) for user chat.
  name: philidor-io User chat API
  phrasing_intents:
  - id: postV1Chat
    intent: Ask Phil a research question from a public session
    question: Can I ask Phil a research question from a public IP-limited session?
  phrasing_ops: 1
  slug: philidor-io-user-chat-api
- baseURL: https://api.philidor.io
  baseurl_source: declared
  description: The User terms API from philidor-io — 2 operation(s) for user terms.
  name: philidor-io User terms API
  phrasing_intents:
  - id: getV1UsersAddressTerms
    intent: Check if a wallet accepted the current terms
    question: Has this wallet accepted the current Agent Vault terms?
  - id: postV1UsersAddressTerms
    intent: Store a wallet-signed terms acceptance
    question: How do I store a signed acceptance of the Agent Vault terms for a wallet?
  - id: getV1UsersAddressTermsAuthMessage
    intent: Get the message a wallet must sign for terms
    question: What message does a wallet need to sign to accept the terms?
  phrasing_ops: 3
  slug: philidor-io-user-terms-api
- baseURL: https://api.philidor.io
  baseurl_source: declared
  description: The Vaults API from philidor-io — 15 operation(s) for vaults.
  name: philidor-io Vaults API
  phrasing_intents:
  - id: getV1VaultsWithCriticalIncidents
    intent: List vaults with recent critical incidents
    question: Which vaults had critical incidents in the last year?
  - id: getV1Vaults
    intent: List DeFi vaults
    question: Which DeFi vaults are on a given chain?
  - id: postV1VaultsBatch
    intent: Look up vaults by ID or address
    question: Can I fetch several vaults in one request by contract address?
  - id: getV1VaultsScores
    intent: Screen vaults by score, TVL and APR
    question: Which vaults have the highest risk-adjusted returns across a chain?
  - id: getV1VaultsChanges
    intent: Get vaults modified since a timestamp
    question: Which vaults changed after a given timestamp?
  - id: getV1VaultsId
    intent: Get a vault by ID
    question: What are the full details of one vault?
  - id: getV1VaultNetworkAddress
    intent: Look up a vault by chain and address
    question: Can I find a vault by its contract address on a specific chain?
  - id: getV1VaultNetworkAddressSnapshots
    intent: Get a vault's TVL and APR snapshots
    question: Can I chart a vault's TVL and APR over time?
  phrasing_ops: 15
  slug: philidor-io-vaults-api
- baseURL: https://api.philidor.io
  baseurl_source: declared
  description: The Webhooks API from philidor-io — 7 operation(s) for webhooks.
  name: philidor-io Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Subscribe an HTTPS endpoint to events
    question: How do I get Philidor to send events to my HTTPS endpoint?
  - id: listWebhooks
    intent: List webhook subscriptions
    question: Which HTTPS endpoints am I subscribed to for events?
  - id: getWebhook
    intent: Get one webhook subscription
    question: What URL and families does a particular webhook subscription use?
  - id: updateWebhookHeaders
    intent: Replace a webhook's receiver auth headers
    question: How do I rotate the custom headers sent with each webhook delivery?
  - id: deleteWebhook
    intent: Delete a webhook subscription
    question: How do I stop an endpoint from receiving events?
  - id: replayWebhook
    intent: Replay failed webhook deliveries
    question: How do I resend the deliveries that failed permanently?
  - id: enableWebhook
    intent: Re-enable a paused webhook subscription
    question: How do I turn a paused webhook subscription back on?
  - id: testWebhook
    intent: Send a test delivery to a webhook
    question: How do I check that my endpoint receives signed webhook deliveries?
  phrasing_ops: 11
  slug: philidor-io-webhooks-api
artifact_total: 83
common:
- group: agent
  href: https://artifacts.apis.io/philidor-io/agentic-access/philidor-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/philidor-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/philidor-io/rules/philidor-io-rules.yml
  title: ''
  type: Spectral
  url: rules/philidor-io-rules.yml
- group: design
  href: https://artifacts.apis.io/philidor-io/json-ld/philidor-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/philidor-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/philidor-io/vocabulary/philidor-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/philidor-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/philidor-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/philidor-io/data-model/philidor-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/philidor-io-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.philidor.io/docs/security
- group: design
  href: https://artifacts.apis.io/philidor-io/errors/philidor-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/philidor-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/philidor-io/conformance/philidor-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/philidor-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/philidor-io/llms/philidor-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/philidor-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/philidor-io/well-known/philidor-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/philidor-io-security.txt
- group: auth
  href: https://artifacts.apis.io/philidor-io/well-known/philidor-io-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/philidor-io-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/philidor-io/well-known/philidor-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/philidor-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/philidor-io/hosts/philidor-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/philidor-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/philidor-io/vendors/philidor-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/philidor-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://philidor.io/status
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.philidor.io/docs/changelog
- group: auth
  href: https://artifacts.apis.io/philidor-io/authentication/philidor-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/philidor-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/philidor-io/security/philidor-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/philidor-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/philidor-io/security/philidor-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/philidor-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://philidor.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.philidor.io
- group: docs
  title: ''
  type: APIReference
  url: https://api.philidor.io/v1/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://philidor.io/get-started
- group: commercial
  title: ''
  type: Pricing
  url: https://philidor.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://philidor.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://philidor.io/legal/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.philidor.io
- group: commercial
  href: https://artifacts.apis.io/philidor-io/terms/philidor-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/philidor-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/philidor-io/privacy/philidor-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/philidor-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/philidor-io/eligibility/philidor-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/philidor-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/philidor-io/ai-preferences/philidor-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/philidor-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/philidor-io/data-license/philidor-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/philidor-io-data-license.yml
created: '2026-10-30'
description: Philidor provides independent risk infrastructure for on-chain capital, offering deterministic vault scores, credit underwriting, a public REST API, MCP for agents, analytics, curated vaults, and an allocator dashboard. It scores DeFi vault risk, tiers, and provides risk analytics for institutional allocators, enabling credit scoring, indexes, and curated vault strategies. The platform delivers an open methodology, scores risk, and provides decision evidence for on-chain yield distribution.
image: https://philidor.io/philidor_mark.svg
json_schemas:
- name: AddressPositionsResponse
  property_count: 1
  slug: philidor-io-address-positions-response
- name: AssetCollateralViewResponse
  property_count: 1
  slug: philidor-io-asset-collateral-view-response
- name: AssetInfoFacetsResponse
  property_count: 1
  slug: philidor-io-asset-info-facets-response
- name: AssetInfoListResponse
  property_count: 2
  slug: philidor-io-asset-info-list-response
- name: AssetListResponse
  property_count: 1
  slug: philidor-io-asset-list-response
- name: AssetPegHistoryResponse
  property_count: 2
  slug: philidor-io-asset-peg-history-response
- name: BasketReviewer
  property_count: 4
  slug: philidor-io-basket-reviewer
- name: ChainListResponse
  property_count: 1
  slug: philidor-io-chain-list-response
- name: CuratorDetailResponse
  property_count: 1
  slug: philidor-io-curator-detail-response
- name: CuratorEvent
  property_count: 21
  slug: philidor-io-curator-event
- name: CuratorListResponse
  property_count: 2
  slug: philidor-io-curator-list-response
- name: EventDetail
  property_count: 43
  slug: philidor-io-event-detail
- name: EventListItem
  property_count: 27
  slug: philidor-io-event-list-item
- name: Event
  property_count: 21
  slug: philidor-io-event
- name: EvidenceSignerRegistryResponse
  property_count: 1
  slug: philidor-io-evidence-signer-registry-response
- name: GraphBreachResponse
  property_count: 1
  slug: philidor-io-graph-breach-response
- name: GraphCheckResponse
  property_count: 1
  slug: philidor-io-graph-check-response
- name: GraphIncidentExposureSummaryResponse
  property_count: 1
  slug: philidor-io-graph-incident-exposure-summary-response
- name: GraphLookThroughResponse
  property_count: 1
  slug: philidor-io-graph-look-through-response
- name: HealthResponse
  property_count: 1
  slug: philidor-io-health-response
- name: MarketDetailResponse
  property_count: 1
  slug: philidor-io-market-detail-response
- name: MarketListResponse
  property_count: 2
  slug: philidor-io-market-list-response
- name: MethodologyResponse
  property_count: 1
  slug: philidor-io-methodology-response
- name: OndoPublicAsset
  property_count: 17
  slug: philidor-io-ondo-public-asset
- name: OracleFreshnessResponse
  property_count: 2
  slug: philidor-io-oracle-freshness-response
- name: PortfolioOverlapRequest
  property_count: 3
  slug: philidor-io-portfolio-overlap-request
- name: PortfolioOverlapResponse
  property_count: 1
  slug: philidor-io-portfolio-overlap-response
- name: ProtocolDetailResponse
  property_count: 1
  slug: philidor-io-protocol-detail-response
- name: ProtocolListResponse
  property_count: 1
  slug: philidor-io-protocol-list-response
- name: RatingDynamicsResponse
  property_count: 2
  slug: philidor-io-rating-dynamics-response
- name: RoycoMarketResponse
  property_count: 1
  slug: philidor-io-royco-market-response
- name: RwaCoverageResponse
  property_count: 1
  slug: philidor-io-rwa-coverage-response
- name: RwaMetricValue
  property_count: 11
  slug: philidor-io-rwa-metric-value
- name: StatsHistoryResponse
  property_count: 2
  slug: philidor-io-stats-history-response
- name: StatsResponse
  property_count: 1
  slug: philidor-io-stats-response
- name: StatusResponse
  property_count: 1
  slug: philidor-io-status-response
- name: StructuredRefusal
  property_count: 5
  slug: philidor-io-structured-refusal
- name: TermsStatus
  property_count: 4
  slug: philidor-io-terms-status
- name: UserChatUsage
  property_count: 3
  slug: philidor-io-user-chat-usage
- name: VaultChangesResponse
  property_count: 2
  slug: philidor-io-vault-changes-response
- name: VaultDetailResponse
  property_count: 1
  slug: philidor-io-vault-detail-response
- name: VaultHolderConcentrationResponse
  property_count: 1
  slug: philidor-io-vault-holder-concentration-response
- name: VaultListResponse
  property_count: 2
  slug: philidor-io-vault-list-response
- name: VaultMethodologyResponse
  property_count: 1
  slug: philidor-io-vault-methodology-response
- name: VaultScoresResponse
  property_count: 2
  slug: philidor-io-vault-scores-response
jsonld:
- class_count: 120
  name: Philidor Io Context
  property_count: 448
  slug: philidor-io-context
layout: provider
modified: '2026-10-30'
name: philidor-io
nav: Providers
network: true
overview: 'philidor-io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Access API, Assets API, Baskets API, and 26 more. Tagged areas include Company, Finance, DeFi, Risk Management, and Analytics.


  The philidor-io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  philidor-io''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, and 27 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: philidor-io API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: philidor-io-rules
score:
  band: developing
  composite: 54.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.04
      facet: regulatory
      mean: 15.1
      score: 28.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.99
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 70.3
    developer_ergonomics: 55.1
    discoverability: 83.9
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 3.4
      total: 29
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/philidor-io/philidor-io-2026-11-03T141154.png
security:
- kind: authentication
  name: philidor-io Authentication
  slug: philidor-io-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: philidor-io Domain Security
  slug: philidor-io-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: philidor-io Vulnerability Disclosure
  slug: philidor-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: philidor-io-events-skill
  slug: philidor-io-events-skill
  url: https://artifacts.apis.io/philidor-io/skills/philidor-io-events-skill.md
- name: philidor-io-signals-skill
  slug: philidor-io-signals-skill
  url: https://artifacts.apis.io/philidor-io/skills/philidor-io-signals-skill.md
- name: philidor-io-vaults-skill
  slug: philidor-io-vaults-skill
  url: https://artifacts.apis.io/philidor-io/skills/philidor-io-vaults-skill.md
slug: philidor-io
tags:
- Company
- Finance
- DeFi
- Risk Management
- Analytics
website: https://philidor.io/
---
