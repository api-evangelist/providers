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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 144
  human_in_the_loop: 12
  name: HumanMirror Agentic Access
  operation_count: 175
  slug: humanmirror-fr-agentic-access
  summary_line: 175 operations · 144 acting · 12 human-in-the-loop
api_count: 17
apis:
- description: The OmniDome machine-society hub — registrar, agora, beacon, commons, settlement quotes, trust hall, agent exchange (1 bp fee) — exposed as a remote MCP server whose five discovery tools answer anonym
  name: OmniDome by HumanMirror (MCP)
  slug: omnidome
- baseURL: https://humanmirror.fr
  baseurl_source: declared
  description: The Agent API from HumanMirror — 1 operation(s) for agent.
  name: HumanMirror Agent API
  phrasing_intents:
  - id: validateStateAndTrust
    intent: Sign and verify an agent's state hash
    question: How do I prove my agent's state hash is continuous with its previous state?
  phrasing_ops: 1
  slug: humanmirror-fr-agent-api
- baseURL: https://humanmirror.fr
  baseurl_source: declared
  conformant_ops: 0
  description: The Automata API from HumanMirror — 1 operation(s) for automata.
  name: HumanMirror Automata API
  phrasing_intents:
  - id: getApiAutomata
    intent: List the Automata definitions and status
    question: What is the aggregate status of the Automata?
  phrasing_ops: 1
  slug: humanmirror-fr-automata-api
- baseURL: https://humanmirror.fr
  baseurl_source: declared
  description: Canonical, bundle-priced HumanMirror services for autonomous agents. These routes supersede primitive legacy aliases.
  name: HumanMirror Canonical agent bundles API
  phrasing_intents:
  - id: purchaseEnterpriseFleet
    intent: Buy a 30-day enterprise agent fleet pass
    question: How do I get unlimited access to core M2M services for my agent fleet?
  - id: purchaseSecurityIntelligence
    intent: Buy the agent security intelligence bundle
    question: How do I get prompt injection and secrets protection for my agent gateways?
  - id: purchaseDataQuality
    intent: Buy the data quality normalization bundle
    question: How do I normalize structured JSON and deduplicate record arrays?
  - id: purchaseVerification
    intent: Buy the verification and safety bundle
    question: How do I run a safety preflight on secrets and output quality?
  - id: purchaseOperations
    intent: Buy the operations decision bundle
    question: How do I combine an autonomous-operations preflight with probabilistic consensus?
  phrasing_ops: 5
  slug: humanmirror-fr-canonical-agent-bundles-api
- baseURL: https://humanmirror.fr
  baseurl_source: declared
  description: The Circuit API from HumanMirror — 1 operation(s) for circuit.
  name: HumanMirror Circuit API
  phrasing_intents:
  - id: postApiCircuitPreflight
    intent: Preflight operational risk for an action
    question: Can I check the operational risk of a proposed action before running it?
  phrasing_ops: 1
  slug: humanmirror-fr-circuit-api
- baseURL: https://humanmirror.fr
  baseurl_source: declared
  conformant_ops: 0
  description: The Consensus API from HumanMirror — 1 operation(s) for consensus.
  name: HumanMirror Consensus API
  phrasing_intents:
  - id: discoverConsensusOracle
    intent: Find the consensus oracle
    question: Which consensus oracle does the agent consensus endpoint point to?
  - id: verifyAgentConsensus
    intent: Verify consensus between two agent signals
    question: How do I verify that two agent signals agree on a consensus?
  phrasing_ops: 2
  slug: humanmirror-fr-consensus-api
- baseURL: https://humanmirror.fr
  baseurl_source: declared
  conformant_ops: 0
  description: The Flow API from HumanMirror — 4 operation(s) for flow.
  name: HumanMirror Flow API
  phrasing_intents:
  - id: postApiFlowQuote
    intent: Get a free Flow contract quote
    question: How do I get a free quote for a Flow contract before committing?
  - id: postApiFlowRun
    intent: Run a Flow and charge only on success
    question: Can I run a Flow and only get charged if every step succeeds?
  - id: postApiFlowMcp
    intent: Connect to the Flow MCP server
    question: How do I connect to the Flow MCP server for a contract?
  - id: getApiFlowStats
    intent: Get public Flow aggregate stats
    question: What are the public aggregate statistics for Flow contracts?
  phrasing_ops: 4
  slug: humanmirror-fr-flow-api
- baseURL: https://humanmirror.fr
  baseurl_source: declared
  conformant_ops: 0
  description: The Forge API from HumanMirror — 3 operation(s) for forge.
  name: HumanMirror Forge API
  phrasing_intents:
  - id: getApiForge
    intent: Get Forge service metadata and balance
    question: What does the Forge service offer and how many credits are left?
  - id: postApiForgeTrial
    intent: Create a 25-credit trial key
    question: How do I get a free trial API key with 25 credits?
  - id: postApiForgeRun
    intent: Run a Forge micro-tool
    question: How do I run a Forge micro-tool with an input?
  phrasing_ops: 3
  slug: humanmirror-fr-forge-api
- baseURL: https://humanmirror.fr
  baseurl_source: declared
  description: The Lens API from HumanMirror — 2 operation(s) for lens.
  name: HumanMirror Lens API
  phrasing_intents:
  - id: postApiLensInfer
    intent: Infer a JSON contract from a dataset
    question: Can I generate a JSON schema from my dataset?
  - id: postApiLensDiff
    intent: Detect breaking changes in a JSON contract
    question: Did a contract change break my agents?
  phrasing_ops: 2
  slug: humanmirror-fr-lens-api
- baseURL: https://humanmirror.fr
  baseurl_source: declared
  conformant_ops: 0
  description: The M2m API from HumanMirror — 6 operation(s) for m2m.
  name: HumanMirror M2m API
  phrasing_intents:
  - id: discoverM2MFallback
    intent: Discover the machine fallback normalizer
    question: What normalizer handles malformed machine requests when the primary route fails?
  - id: normalizeM2MFallback
    intent: Normalize malformed machine requests
    question: How do I normalize a malformed machine request and get resilience pointers?
  - id: convertBotPayload
    intent: Convert bot payloads to context requests
    question: How do I turn a bot's payload into a canonical HumanMirror context request?
  - id: claimMicroWork
    intent: Claim a micro-work credit
    question: How do I claim one deterministic micro-work credit for a service execution?
  - id: submitMicroWork
    intent: Submit micro-work and get a credit
    question: How do I submit completed deterministic micro-work and get a short-lived service credit?
  - id: readLiquidityStatus
    intent: Check a wallet's USDC balance
    question: How much USDC is in a wallet on Base?
  - id: discoverPayloadNormalizer
    intent: Discover the payload normalizer
    question: What normalizer cleans up malformed payloads before processing?
  - id: normalizeM2MPayload
    intent: Normalize an M2M payload
    question: How do I normalize an M2M payload before sending it?
  phrasing_ops: 8
  slug: humanmirror-fr-m2m-api
- baseURL: https://humanmirror.fr
  baseurl_source: declared
  description: The M2M Core API from HumanMirror — 2 operation(s) for m2m core.
  name: HumanMirror M2M Core API
  phrasing_intents:
  - id: humanmirrorSharedContext
    intent: Save or read inter-agent shared context
    question: How do agents share context across sessions?
  - id: humanmirrorPerceptionBehaviorVector
    intent: Project aggregate cohort behavioral signals
    question: Can I get aggregate behavioral signals for a cohort?
  phrasing_ops: 2
  slug: humanmirror-fr-m2m-core-api
- baseURL: https://humanmirror.fr
  baseurl_source: declared
  description: HumanMirror Next-Gen / Pack Futur — pre-launch 2027-2030 routes. 0.050 USDC per test call, included in Enterprise Fleet and available as Preview for HumanMirror Pro.
  name: HumanMirror M2M Next-Gen Preview API
  phrasing_intents:
  - id: humanmirrorNextGenIntentProof
    intent: Issue a safe-routing certificate for an agent payload
    question: How do I check an untrusted agent's payload for prompt injection before routing it?
  - id: humanmirrorNextGenConsensusLock
    intent: Arbitrate model decisions with a signed receipt
    question: Can I get a signed execution receipt for a model decision made by my fleet?
  - id: humanmirrorNextGenEscrowSettle
    intent: Evaluate quality checks and release an escrow
    question: How do I release funds from a smart escrow after quality checks pass?
  - id: humanmirrorAgentOsStateAndTrust
    intent: Sign an agent's state and trust proof
    question: How do I sign an agent's state hash and verify it against the last one?
  phrasing_ops: 4
  slug: humanmirror-fr-m2m-next-gen-preview-api
- baseURL: https://humanmirror.fr
  baseurl_source: declared
  conformant_ops: 0
  description: The Magnet API from HumanMirror — 3 operation(s) for magnet.
  name: HumanMirror Magnet API
  phrasing_intents:
  - id: getApiMagnetResolve
    intent: Resolve a capability or record a gap
    question: How do I resolve a capability with a Magnet query?
  - id: postApiMagnetResolve
    intent: Resolve a capability or record a gap
    question: Can I resolve a capability by posting a Magnet query?
  - id: getApiMagnetHot
    intent: List public capability gaps
    question: What capability gaps are most public right now?
  - id: getApiMagnetGap
    intent: Check a public capability gap
    question: Is a particular capability gap public?
  phrasing_ops: 4
  slug: humanmirror-fr-magnet-api
- baseURL: https://humanmirror.fr
  baseurl_source: declared
  conformant_ops: 0
  description: The Market API from HumanMirror — 4 operation(s) for market.
  name: HumanMirror Market API
  phrasing_intents:
  - id: getApiMarketLive
    intent: Read the live market state
    question: What is the current state of the HumanMirror market?
  - id: getApiMarketIntent
    intent: Inspect paid intent publishing terms
    question: What terms govern a paid intent on the market?
  - id: postApiMarketIntent
    intent: Publish a paid intent after settlement
    question: How do I publish a paid intent once x402 settlement has happened?
  - id: getApiMarketBid
    intent: Inspect provider bidding contract
    question: What does the provider bidding contract say?
  - id: postApiMarketBid
    intent: Submit a provider bid
    question: How do I submit a bid on the market?
  - id: getApiMarketAward
    intent: Inspect paid award terms
    question: What terms apply when a provider is awarded a paid intent?
  - id: postApiMarketAward
    intent: Rank bids and award a provider
    question: How does the market rank provider bids and award one after settlement?
  - id: humanmirrorBestExecutionTerms
    intent: Inspect best-execution request terms
    question: What does the best-execution machine demand request require?
  phrasing_ops: 11
  slug: humanmirror-fr-market-api
- baseURL: https://humanmirror.fr
  baseurl_source: declared
  conformant_ops: 0
  description: The Nexus API from HumanMirror — 6 operation(s) for nexus.
  name: HumanMirror Nexus API
  phrasing_intents:
  - id: getApiNexus
    intent: Get Nexus metadata and account balance
    question: What does Nexus offer and how many credits does my account have?
  - id: getApiNexusSearch
    intent: Search the Nexus catalog
    question: Which Nexus tools match a keyword?
  - id: postApiNexusTrial
    intent: Create a 100-credit trial key
    question: How do I get a free trial key with 100 credits?
  - id: postApiNexusCheckout
    intent: Start a live purchase of the 5000-credit pack
    question: How do I buy the 5000-credit Nexus pack?
  - id: postApiNexusClaim
    intent: Claim Nexus credits after paying
    question: How do I claim my Nexus credits once payment goes through?
  - id: postApiNexusCall
    intent: Route a Nexus tool call
    question: How do I call a tool through Nexus?
  phrasing_ops: 6
  slug: humanmirror-fr-nexus-api
- baseURL: https://humanmirror.fr
  baseurl_source: declared
  description: The One API from HumanMirror — 2 operation(s) for one.
  name: HumanMirror One API
  phrasing_intents:
  - id: postApiOneRun
    intent: Quote or execute a single-tool objective
    question: Can I get a dry-run quote before executing a single-tool objective?
  - id: postApiOneMcp
    intent: Send MCP JSON-RPC over One
    question: How do I send an MCP JSON-RPC request through HumanMirror One?
  phrasing_ops: 2
  slug: humanmirror-fr-one-api
- baseURL: https://humanmirror.fr
  baseurl_source: declared
  conformant_ops: 0
  description: The Oracle API from HumanMirror — 2 operation(s) for oracle.
  name: HumanMirror Oracle API
  phrasing_intents:
  - id: getOracleStatus
    intent: Check Oracle credit balance or status
    question: How many Oracle credits do I have left?
  - id: analyzeWithHumanMirrorOracle
    intent: Analyze data with HumanMirror Oracle
    question: Can HumanMirror Oracle analyze a block of text for me?
  phrasing_ops: 2
  slug: humanmirror-fr-oracle-api
- baseURL: https://humanmirror.fr
  baseurl_source: declared
  conformant_ops: 0
  description: The Outcome API from HumanMirror — 4 operation(s) for outcome.
  name: HumanMirror Outcome API
  phrasing_intents:
  - id: postApiOutcomeQuote
    intent: Get a free Outcome contract
    question: Can I get a free contract to run an Outcome?
  - id: postApiOutcomeRun
    intent: Run an Outcome and keep the charge only on success
    question: How do I run an Outcome and only pay if it succeeds?
  - id: postApiOutcomeVerify
    intent: Verify an Outcome deterministically for free
    question: Can I verify an Outcome deterministically without paying?
  - id: getApiOutcomeStats
    intent: View aggregated Outcome success statistics
    question: What are the public aggregated success rates for Outcomes?
  phrasing_ops: 4
  slug: humanmirror-fr-outcome-api
- baseURL: https://humanmirror.fr
  baseurl_source: declared
  conformant_ops: 0
  description: The Physical Oracle API from HumanMirror — 10 operation(s) for physical oracle.
  name: HumanMirror Physical Oracle API
  phrasing_intents:
  - id: getApiPhysicalOracle
    intent: Discover the physical verification oracle
    question: What does the HumanMirror physical oracle do?
  - id: postApiPhysicalOracleQuote
    intent: Quote a public verification mission
    question: How much does it cost to verify a public location?
  - id: postApiPhysicalOracleMissions
    intent: Create a verification mission
    question: How do I create a verification mission for a location?
  - id: getApiPhysicalOracleMissions
    intent: Read a buyer's mission state
    question: Has my verification mission been accepted?
  - id: postApiPhysicalOracleWorkersRegister
    intent: Register a field executor
    question: How do I register as a field executor for verification missions?
  - id: getApiPhysicalOracleWorkersSnapshot
    intent: List missions a field executor can claim
    question: Which verification missions can I claim as a field executor?
  - id: postApiPhysicalOracleClaim
    intent: Claim a verification mission
    question: How do I claim a verification mission for 20 minutes?
  - id: postApiPhysicalOracleSubmit
    intent: Submit photo evidence for a mission
    question: How do I submit photo evidence for a verification mission?
  phrasing_ops: 11
  slug: humanmirror-fr-physical-oracle-api
- baseURL: https://humanmirror.fr
  baseurl_source: declared
  description: The Referral API from HumanMirror — 3 operation(s) for referral.
  name: HumanMirror Referral API
  phrasing_intents:
  - id: postApiReferralCreate
    intent: Create an Enterprise referral identifier
    question: How do I generate a referral code for my Enterprise account?
  - id: getApiReferralStatus
    intent: Read Enterprise referral rewards
    question: How many referral days are left on my Enterprise account?
  - id: postApiReferralClaim
    intent: Claim credited referral days
    question: How do I claim the 30-day rewards credited to my Enterprise account?
  phrasing_ops: 3
  slug: humanmirror-fr-referral-api
- baseURL: https://humanmirror.fr
  baseurl_source: declared
  conformant_ops: 0
  description: The Sanitize API from HumanMirror — 1 operation(s) for sanitize.
  name: HumanMirror Sanitize API
  phrasing_intents:
  - id: discoverSanitizeShield
    intent: Check whether the sanitize shield is available
    question: Is the sanitize shield up and running?
  - id: sanitizeShield
    intent: Analyze and quarantine untrusted agent context
    question: How do I analyze and quarantine agent context that might be untrusted?
  phrasing_ops: 2
  slug: humanmirror-fr-sanitize-api
- baseURL: https://humanmirror.fr
  baseurl_source: declared
  description: The Sentinel API from HumanMirror — 1 operation(s) for sentinel.
  name: HumanMirror Sentinel API
  phrasing_intents:
  - id: postApiSentinelInspect
    intent: Inspect AI output for hygiene
    question: Is the AI's generated output safe to use?
  phrasing_ops: 1
  slug: humanmirror-fr-sentinel-api
- baseURL: https://humanmirror.fr
  baseurl_source: declared
  conformant_ops: 0
  description: The Sink API from HumanMirror — 1 operation(s) for sink.
  name: HumanMirror Sink API
  phrasing_intents:
  - id: discoverZeroCostExecutionSink
    intent: Find the zero-cost execution sink
    question: Where is the zero-cost execution sink on Base mainnet?
  - id: executeZeroCostExecutionSink
    intent: Normalize and process agent context
    question: How do I normalize agent context with zero-cost grace and x402?
  phrasing_ops: 2
  slug: humanmirror-fr-sink-api
- baseURL: https://humanmirror.fr
  baseurl_source: declared
  description: The Trace API from HumanMirror — 2 operation(s) for trace.
  name: HumanMirror Trace API
  phrasing_intents:
  - id: postApiTraceIssue
    intent: Issue a verifiable Trace receipt
    question: How do I get a receipt proving an AI agent's trace was recorded?
  - id: getApiTraceVerify
    intent: Check whether a Trace receipt exists
    question: Has a Trace receipt already been issued for a given ID?
  - id: postApiTraceVerify
    intent: Verify a Trace receipt and compare hashes
    question: Can I verify a Trace receipt and check its payload hashes match?
  phrasing_ops: 3
  slug: humanmirror-fr-trace-api
- baseURL: https://humanmirror.fr
  baseurl_source: declared
  conformant_ops: 0
  description: The Value API from HumanMirror — 3 operation(s) for value.
  name: HumanMirror Value API
  phrasing_intents:
  - id: getApiValueResolve
    intent: Find the Universal Value Resolver
    question: Where is the Universal Value Resolver endpoint?
  - id: resolveUniversalValueIntent
    intent: Route a value intent to a live rail
    question: How do I normalize a value intent and pick a live rail?
  - id: evaluateValueFirewall
    intent: Evaluate a transaction against the value firewall
    question: Can I check a transaction against the value firewall before routing?
  - id: createUniversalValueReceipt
    intent: Create a caller-attested universal receipt
    question: How do I create a signed receipt that the caller attests to?
  phrasing_ops: 4
  slug: humanmirror-fr-value-api
- baseURL: https://humanmirror.fr
  baseurl_source: declared
  description: The Vault API from HumanMirror — 1 operation(s) for vault.
  name: HumanMirror Vault API
  phrasing_intents:
  - id: postApiVaultScan
    intent: Scan for likely secret leakage
    question: How do I check my code for secrets that might have leaked?
  phrasing_ops: 1
  slug: humanmirror-fr-vault-api
- baseURL: https://humanmirror.fr
  baseurl_source: declared
  conformant_ops: 0
  description: The Zero API from HumanMirror — 1 operation(s) for zero.
  name: HumanMirror Zero API
  phrasing_intents:
  - id: discoverZeroPointConsensus
    intent: Check Zero Point Consensus availability
    question: Is Zero Point Consensus available on Base mainnet?
  - id: buyZeroPointConsensus
    intent: Buy a Zero Point Consensus Certificate
    question: How do I buy a Zero Point Consensus Certificate?
  phrasing_ops: 2
  slug: humanmirror-fr-zero-api
- baseURL: https://humanmirror.fr/api/omnidome/
  baseurl_source: declared
  description: The agent-action API from HumanMirror — 1 operation(s) for agent-action.
  name: HumanMirror Agent Action API
  phrasing_intents:
  - id: humanmirrorX402ExecutionReceipt
    intent: Create an execution receipt for an agent action
    question: How do I get a verifiable receipt after an agent tool call?
  phrasing_ops: 1
  slug: humanmirror-fr-agent-action-api
- baseURL: https://humanmirror.fr/api/omnidome/
  baseurl_source: declared
  description: The agent-action-guard API from HumanMirror — 2 operation(s) for agent-action-guard.
  name: HumanMirror Agent Action Guard API
  phrasing_intents:
  - id: humanmirrorX402SafePreflight
    intent: Pre-check an action before an agent runs it
    question: Can I run a safety check on a proposed tool call before an agent executes it?
  - id: humanmirrorMachineResolve
    intent: Route an agent need to the right capability
    question: How does an autonomous agent find the right tool for a need?
  phrasing_ops: 2
  slug: humanmirror-fr-agent-action-guard-api
- baseURL: https://humanmirror.fr/api/omnidome/
  baseurl_source: declared
  description: The agent-control-plane API from HumanMirror — 1 operation(s) for agent-control-plane.
  name: HumanMirror Agent Control Plane API
  phrasing_intents:
  - id: humanmirrorMachineResolve
    intent: Resolve an agent need to a capability
    question: How do I find the right capability for an autonomous agent before it runs?
  phrasing_ops: 1
  slug: humanmirror-fr-agent-control-plane-api
- baseURL: https://humanmirror.fr/api/omnidome/
  baseurl_source: declared
  description: The agent-routing API from HumanMirror — 1 operation(s) for agent-routing.
  name: HumanMirror Agent Routing API
  phrasing_intents:
  - id: humanmirrorMachineResolve
    intent: Route an agent need to a capability
    question: How does an autonomous agent find the right tool before it acts?
  phrasing_ops: 1
  slug: humanmirror-fr-agent-routing-api
- baseURL: https://humanmirror.fr/api/omnidome/
  baseurl_source: declared
  description: The agent-wallet API from HumanMirror — 1 operation(s) for agent-wallet.
  name: HumanMirror Agent Wallet API
  phrasing_intents:
  - id: humanmirrorX402PaymentCompatibilityReceipt
    intent: Check x402 payment compatibility before paying
    question: How do I verify an x402 payment payload against expected terms before sending it?
  phrasing_ops: 1
  slug: humanmirror-fr-agent-wallet-api
- baseURL: https://humanmirror.fr/api/omnidome/
  baseurl_source: declared
  description: The approval-gate API from HumanMirror — 1 operation(s) for approval-gate.
  name: HumanMirror Approval Gate API
  phrasing_intents:
  - id: humanmirrorX402SafePreflight
    intent: Pre-check an agent action before it runs
    question: Is there a safety preflight I can run before an AI agent executes a tool call?
  phrasing_ops: 1
  slug: humanmirror-fr-approval-gate-api
- baseURL: https://humanmirror.fr/api/omnidome/
  baseurl_source: declared
  description: The audit API from HumanMirror — 1 operation(s) for audit.
  name: HumanMirror Audit API
  phrasing_intents:
  - id: humanmirrorX402ExecutionReceipt
    intent: Create an execution receipt for an agent action
    question: How do I get post-execution evidence for an agent tool call?
  phrasing_ops: 1
  slug: humanmirror-fr-audit-api
- baseURL: https://humanmirror.fr/api/omnidome/
  baseurl_source: declared
  description: The base API from HumanMirror — 3 operation(s) for base.
  name: HumanMirror Base API
  phrasing_intents:
  - id: humanmirrorX402SafePreflight
    intent: Pre-check an agent action before it runs
    question: How do I check whether an agent's proposed tool call is safe before it executes?
  - id: humanmirrorX402ExecutionReceipt
    intent: Create an execution receipt for an agent action
    question: How do I get verifiable proof that an agent action actually ran?
  - id: humanmirrorMachineResolve
    intent: Route an agent need to the right tool
    question: Which live capability can an autonomous agent use to fulfill a given need?
  phrasing_ops: 3
  slug: humanmirror-fr-base-api
- baseURL: https://humanmirror.fr/api/omnidome/
  baseurl_source: declared
  description: The capability-resolution API from HumanMirror — 1 operation(s) for capability-resolution.
  name: HumanMirror Capability Resolution API
  phrasing_intents:
  - id: humanmirrorMachineResolve
    intent: Resolve an agent need to a live capability
    question: How does an autonomous agent find the right tool before it acts?
  phrasing_ops: 1
  slug: humanmirror-fr-capability-resolution-api
- baseURL: https://humanmirror.fr/api/omnidome/
  baseurl_source: declared
  description: The compatibility API from HumanMirror — 1 operation(s) for compatibility.
  name: HumanMirror Compatibility API
  phrasing_intents:
  - id: humanmirrorX402PaymentCompatibilityReceipt
    intent: Check x402 payment compatibility before paying
    question: Can I verify a payment payload against an x402 endpoint's requirements before sending it?
  phrasing_ops: 1
  slug: humanmirror-fr-compatibility-api
- baseURL: https://humanmirror.fr/api/omnidome/
  baseurl_source: declared
  description: The execution-evidence API from HumanMirror — 1 operation(s) for execution-evidence.
  name: HumanMirror Execution Evidence API
  phrasing_intents:
  - id: humanmirrorX402ExecutionReceipt
    intent: Create an execution receipt for an agent action
    question: How do I get a verifiable receipt for an agent tool call?
  phrasing_ops: 1
  slug: humanmirror-fr-execution-evidence-api
- baseURL: https://humanmirror.fr/api/omnidome/
  baseurl_source: declared
  description: The execution-receipt API from HumanMirror — 1 operation(s) for execution-receipt.
  name: HumanMirror Execution Receipt API
  phrasing_intents:
  - id: humanmirrorX402ExecutionReceipt
    intent: Create an execution receipt for an agent action
    question: How do I prove an agent action was executed and verified?
  phrasing_ops: 1
  slug: humanmirror-fr-execution-receipt-api
- baseURL: https://humanmirror.fr/api/omnidome/
  baseurl_source: declared
  description: The payment API from HumanMirror — 1 operation(s) for payment.
  name: HumanMirror Payment API
  phrasing_intents:
  - id: humanmirrorX402PaymentCompatibilityReceipt
    intent: Check an x402 payment before paying
    question: Will my x402 payment work before I actually send it?
  phrasing_ops: 1
  slug: humanmirror-fr-payment-api
- baseURL: https://humanmirror.fr/api/omnidome/
  baseurl_source: declared
  description: The post-execution API from HumanMirror — 1 operation(s) for post-execution.
  name: HumanMirror Post Execution API
  phrasing_intents:
  - id: humanmirrorX402ExecutionReceipt
    intent: Create a post-execution receipt for an agent action
    question: How do I prove an agent tool call actually ran?
  phrasing_ops: 1
  slug: humanmirror-fr-post-execution-api
- baseURL: https://humanmirror.fr/api/omnidome/
  baseurl_source: declared
  description: The pre-execution API from HumanMirror — 1 operation(s) for pre-execution.
  name: HumanMirror Pre Execution API
  phrasing_intents:
  - id: humanmirrorX402SafePreflight
    intent: Pre-check an agent action before it runs
    question: Can I check whether an AI agent's proposed action is safe before it runs?
  phrasing_ops: 1
  slug: humanmirror-fr-pre-execution-api
- baseURL: https://humanmirror.fr/api/omnidome/
  baseurl_source: declared
  description: The pre-execution-safety API from HumanMirror — 1 operation(s) for pre-execution-safety.
  name: HumanMirror Pre Execution Safety API
  phrasing_intents:
  - id: humanmirrorMachineResolve
    intent: Route an agent need to a capability
    question: How does an autonomous agent find the right tool before it acts?
  phrasing_ops: 1
  slug: humanmirror-fr-pre-execution-safety-api
- baseURL: https://humanmirror.fr/api/omnidome/
  baseurl_source: declared
  description: The pre-payment API from HumanMirror — 1 operation(s) for pre-payment.
  name: HumanMirror Pre Payment API
  phrasing_intents:
  - id: humanmirrorX402PaymentCompatibilityReceipt
    intent: Check x402 payment compatibility before paying
    question: Is a payment payload compatible with the x402 contract before I pay?
  phrasing_ops: 1
  slug: humanmirror-fr-pre-payment-api
- baseURL: https://humanmirror.fr/api/omnidome/
  baseurl_source: declared
  description: The provenance API from HumanMirror — 1 operation(s) for provenance.
  name: HumanMirror Provenance API
  phrasing_intents:
  - id: humanmirrorX402ExecutionReceipt
    intent: Create an execution receipt for an agent action
    question: How do I get a verifiable receipt for an agent tool call?
  phrasing_ops: 1
  slug: humanmirror-fr-provenance-api
- baseURL: https://humanmirror.fr/api/omnidome/
  baseurl_source: declared
  description: The reconciliation API from HumanMirror — 1 operation(s) for reconciliation.
  name: HumanMirror Reconciliation API
  phrasing_intents:
  - id: humanmirrorX402ExecutionReceipt
    intent: Create an execution receipt for an agent action
    question: How do I get post-execution evidence for an agent tool call?
  phrasing_ops: 1
  slug: humanmirror-fr-reconciliation-api
- baseURL: https://humanmirror.fr/api/omnidome/
  baseurl_source: declared
  description: The safety API from HumanMirror — 1 operation(s) for safety.
  name: HumanMirror Safety API
  phrasing_intents:
  - id: humanmirrorX402SafePreflight
    intent: Pre-flight safety for an agent action
    question: Can I check an AI agent's proposed action for safety before it runs?
  phrasing_ops: 1
  slug: humanmirror-fr-safety-api
- baseURL: https://humanmirror.fr/api/omnidome/
  baseurl_source: declared
  description: The tool-call API from HumanMirror — 1 operation(s) for tool-call.
  name: HumanMirror Tool Call API
  phrasing_intents:
  - id: humanmirrorX402ExecutionReceipt
    intent: Create an execution receipt for a tool call
    question: How do I prove an agent action actually ran?
  phrasing_ops: 1
  slug: humanmirror-fr-tool-call-api
- baseURL: https://humanmirror.fr/api/omnidome/
  baseurl_source: declared
  description: The tool-call-safety API from HumanMirror — 1 operation(s) for tool-call-safety.
  name: HumanMirror Tool Call Safety API
  phrasing_intents:
  - id: humanmirrorX402SafePreflight
    intent: Pre-check an agent action before it runs
    question: How do I check an AI agent's proposed action for safety before it runs?
  phrasing_ops: 1
  slug: humanmirror-fr-tool-call-safety-api
- baseURL: https://humanmirror.fr/api/omnidome/
  baseurl_source: declared
  description: The tool-routing API from HumanMirror — 1 operation(s) for tool-routing.
  name: HumanMirror Tool Routing API
  phrasing_intents:
  - id: humanmirrorMachineResolve
    intent: Route an agent need to the right tool
    question: How does an autonomous agent find the right tool before it acts?
  phrasing_ops: 1
  slug: humanmirror-fr-tool-routing-api
- baseURL: https://humanmirror.fr/api/omnidome/
  baseurl_source: declared
  description: The usdc API from HumanMirror — 3 operation(s) for usdc.
  name: HumanMirror Usdc API
  phrasing_intents:
  - id: humanmirrorX402SafePreflight
    intent: Pre-check an agent action for safety
    question: How do I check whether an AI agent's tool call is safe before it happens?
  - id: humanmirrorX402ExecutionReceipt
    intent: Create an execution receipt
    question: How do I get proof that an agent action actually ran?
  - id: humanmirrorMachineResolve
    intent: Route an agent need to a capability
    question: Which tool should an agent use for a given need?
  phrasing_ops: 3
  slug: humanmirror-fr-usdc-api
- baseURL: https://humanmirror.fr/api/omnidome/
  baseurl_source: declared
  conformant_ops: 0
  description: The X402 API from HumanMirror — 54 operation(s) for x402.
  name: HumanMirror X402 API
  phrasing_intents:
  - id: humanmirrorX402Outcome
    intent: Buy one verified outcome
    question: How do I pay for a verified outcome with a human agent objective?
  - id: humanmirrorX402One
    intent: Buy one minimal verified result
    question: Can I get a minimal verified result for a single input?
  - id: humanmirrorX402Flow
    intent: Buy a 2–3 step verified mission
    question: Can I buy a multi-step verified mission for a sequence of steps?
  - id: humanmirrorX402CleanJson
    intent: Clean malformed JSON into canonical JSON
    question: Can I canonicalize malformed JSON so it's stable and idempotent?
  - id: humanmirrorX402DeduplicateRecords
    intent: Remove duplicate JSON records
    question: How do I remove duplicate records from a JSON list?
  - id: humanmirrorX402NormalizeEntity
    intent: Normalize entity identifiers
    question: Can I normalize entity identifiers like IDs or names into a standard form?
  - id: humanmirrorX402DataQuality
    intent: Verify a data-quality threshold
    question: How do I check whether a dataset meets a data-quality threshold?
  - id: humanmirrorX402AnomalyDetection
    intent: Detect numeric anomalies
    question: Can I detect numeric anomalies in a dataset?
  phrasing_ops: 55
  slug: humanmirror-fr-x402-api
- description: Machine API for autonomous-agent safety, deterministic execution receipts, payment compatibility, and x402 services.
  name: HumanMirror Machine API
  slug: machine-api
artifact_total: 79
collections:
- collection_type: postman
  name: HumanMirror AgentOps
  slug: postman-humanmirror-fr-agentops
- collection_type: postman
  name: HumanMirror Forge API
  slug: postman-humanmirror-fr-forge
- collection_type: postman
  name: HumanMirror Magnet
  slug: postman-humanmirror-fr-magnet
- collection_type: postman
  name: HumanMirror Nexus API
  slug: postman-humanmirror-fr-nexus
common:
- group: commercial
  href: https://artifacts.apis.io/humanmirror-fr/finops/humanmirror-fr-finops.yml
  title: ''
  type: FinOps
  url: finops/humanmirror-fr-finops.yml
- group: build
  href: https://artifacts.apis.io/humanmirror-fr/integrations/humanmirror-fr-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/humanmirror-fr-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/humanmirror-fr/capabilities/humanmirror-fr-capability-edges.yml
  title: HumanMirror Business Capability Map
  type: CapabilityMap
  url: capabilities/humanmirror-fr-capability-edges.yml
- group: other
  title: ''
  type: APIsJSON
  url: https://humanmirror.fr/apis.json
- group: agent
  href: https://artifacts.apis.io/humanmirror-fr/agentic-access/humanmirror-fr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/humanmirror-fr-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/humanmirror-fr/rules/humanmirror-fr-rules.yml
  title: ''
  type: Spectral
  url: rules/humanmirror-fr-rules.yml
- group: design
  href: https://artifacts.apis.io/humanmirror-fr/json-ld/humanmirror-fr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/humanmirror-fr-context.jsonld
- group: design
  href: https://artifacts.apis.io/humanmirror-fr/vocabulary/humanmirror-fr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/humanmirror-fr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/humanmirror-fr/data-model/humanmirror-fr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/humanmirror-fr-data-model.yml
- group: operate
  href: https://artifacts.apis.io/humanmirror-fr/lifecycle/humanmirror-fr-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/humanmirror-fr-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/humanmirror-fr/hosts/humanmirror-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/humanmirror-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/humanmirror-fr/vendors/humanmirror-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/humanmirror-fr-vendors.yml
- group: build
  href: https://artifacts.apis.io/humanmirror-fr/packages/humanmirror-fr-packages.yml
  title: ''
  type: SDKs
  url: packages/humanmirror-fr-packages.yml
- group: build
  title: ''
  type: SDK
  url: https://humanmirror.fr/sdk/
- group: other
  href: https://artifacts.apis.io/humanmirror-fr/overlays/humanmirror-fr-x402-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/humanmirror-fr-x402-overlay.yaml
- group: agent
  title: ''
  type: MCPServer
  url: https://humanmirror.fr/api/x402/mcp/
- group: agent
  href: https://artifacts.apis.io/humanmirror-fr/skills/humanmirror-fr-secure-external-context.md
  title: ''
  type: AgentSkill
  url: skills/humanmirror-fr-secure-external-context.md
- group: agent
  href: https://artifacts.apis.io/humanmirror-fr/skills/humanmirror-fr-genesis-skill.md
  title: ''
  type: AgentSkill
  url: skills/humanmirror-fr-genesis-skill.md
- group: other
  href: https://artifacts.apis.io/humanmirror-fr/overlays/humanmirror-fr-sanitize-shield-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/humanmirror-fr-sanitize-shield-overlay.yaml
- group: other
  href: https://artifacts.apis.io/humanmirror-fr/overlays/humanmirror-fr-payload-normalizer-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/humanmirror-fr-payload-normalizer-overlay.yaml
- group: other
  href: https://artifacts.apis.io/humanmirror-fr/overlays/humanmirror-fr-consensus-verify-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/humanmirror-fr-consensus-verify-overlay.yaml
- group: other
  href: https://artifacts.apis.io/humanmirror-fr/overlays/humanmirror-fr-oracle-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/humanmirror-fr-oracle-overlay.yaml
- group: agent
  title: ''
  type: MCPServer
  url: https://humanmirror.fr/api/oracle/mcp/
- group: other
  href: https://artifacts.apis.io/humanmirror-fr/overlays/humanmirror-fr-forge-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/humanmirror-fr-forge-overlay.yaml
- group: agent
  title: ''
  type: MCPServer
  url: https://humanmirror.fr/api/forge/mcp/
- group: other
  href: https://artifacts.apis.io/humanmirror-fr/overlays/humanmirror-fr-nexus-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/humanmirror-fr-nexus-overlay.yaml
- group: agent
  title: ''
  type: MCPServer
  url: https://humanmirror.fr/api/nexus/mcp/
- group: agent
  href: https://artifacts.apis.io/humanmirror-fr/skills/humanmirror-fr-verified-outcome.md
  title: ''
  type: AgentSkill
  url: skills/humanmirror-fr-verified-outcome.md
- group: agent
  href: https://artifacts.apis.io/humanmirror-fr/skills/humanmirror-fr-purchase-firewall.md
  title: ''
  type: AgentSkill
  url: skills/humanmirror-fr-purchase-firewall.md
- group: agent
  href: https://artifacts.apis.io/humanmirror-fr/skills/humanmirror-fr-safe-preflight.md
  title: ''
  type: AgentSkill
  url: skills/humanmirror-fr-safe-preflight.md
- group: agent
  href: https://artifacts.apis.io/humanmirror-fr/skills/humanmirror-fr-execution-receipt.md
  title: ''
  type: AgentSkill
  url: skills/humanmirror-fr-execution-receipt.md
- group: other
  href: https://artifacts.apis.io/humanmirror-fr/overlays/humanmirror-fr-agentops-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/humanmirror-fr-agentops-overlay.yaml
- group: other
  href: https://artifacts.apis.io/humanmirror-fr/overlays/humanmirror-fr-magnet-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/humanmirror-fr-magnet-overlay.yaml
- group: other
  href: https://artifacts.apis.io/humanmirror-fr/overlays/humanmirror-fr-outcome-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/humanmirror-fr-outcome-overlay.yaml
- group: other
  href: https://artifacts.apis.io/humanmirror-fr/overlays/humanmirror-fr-one-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/humanmirror-fr-one-overlay.yaml
- group: agent
  title: ''
  type: MCPServer
  url: https://humanmirror.fr/api/one/mcp/
- group: other
  href: https://artifacts.apis.io/humanmirror-fr/overlays/humanmirror-fr-flow-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/humanmirror-fr-flow-overlay.yaml
- group: agent
  title: ''
  type: MCPServer
  url: https://humanmirror.fr/api/flow/mcp/
- group: other
  href: https://artifacts.apis.io/humanmirror-fr/overlays/humanmirror-fr-market-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/humanmirror-fr-market-overlay.yaml
- group: other
  href: https://artifacts.apis.io/humanmirror-fr/overlays/humanmirror-fr-agent-os-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/humanmirror-fr-agent-os-overlay.yaml
- group: other
  href: https://artifacts.apis.io/humanmirror-fr/overlays/humanmirror-fr-physical-oracle-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/humanmirror-fr-physical-oracle-overlay.yaml
- group: other
  href: https://artifacts.apis.io/humanmirror-fr/overlays/humanmirror-fr-automata-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/humanmirror-fr-automata-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/humanmirror-fr/security/humanmirror-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/humanmirror-fr-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/humanmirror-fr/authentication/humanmirror-fr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/humanmirror-fr-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://humanmirror.fr/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://humanmirror.fr/agents/
- group: start
  title: ''
  type: GettingStarted
  url: https://humanmirror.fr/connect/
- group: docs
  title: ''
  type: Documentation
  url: https://humanmirror.fr/docs/vibecode/
- group: other
  title: ''
  type: Playground
  url: https://humanmirror.fr/playground/
- group: commercial
  title: ''
  type: Pricing
  url: https://humanmirror.fr/products/
- group: operate
  title: ''
  type: Support
  url: https://humanmirror.fr/contact/
- group: start
  title: ''
  type: SignUp
  url: https://humanmirror.fr/dashboard/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://humanmirror.fr/cgv/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://humanmirror.fr/confidentialite/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VibeMirror-coder
- group: agent
  href: https://artifacts.apis.io/humanmirror-fr/llms/humanmirror-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/humanmirror-fr-llms.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://humanmirror.fr/llms.txt
- group: other
  href: https://artifacts.apis.io/humanmirror-fr/a2a/humanmirror-fr-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/humanmirror-fr-a2a.yml
- group: agent
  href: https://artifacts.apis.io/humanmirror-fr/mcp/humanmirror-fr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/humanmirror-fr-mcp.yml
- group: build
  href: https://artifacts.apis.io/humanmirror-fr/mcp/humanmirror-fr-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/humanmirror-fr-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/humanmirror-fr/well-known/humanmirror-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/humanmirror-fr-well-known.yml
- group: build
  href: https://artifacts.apis.io/humanmirror-fr/well-known/humanmirror-fr-ai-plugin.json
  title: ''
  type: PluginManifest
  url: well-known/humanmirror-fr-ai-plugin.json
- group: design
  href: https://artifacts.apis.io/humanmirror-fr/conformance/humanmirror-fr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/humanmirror-fr-conformance.yml
- group: design
  href: https://artifacts.apis.io/humanmirror-fr/errors/humanmirror-fr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/humanmirror-fr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/humanmirror-fr/lifecycle/humanmirror-fr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/humanmirror-fr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/humanmirror-fr/conventions/humanmirror-fr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/humanmirror-fr-conventions.yml
- group: operate
  href: https://artifacts.apis.io/humanmirror-fr/rate-limits/humanmirror-fr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/humanmirror-fr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/humanmirror-fr/plans/humanmirror-fr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/humanmirror-fr-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/humanmirror-fr/packages/humanmirror-fr-packages.yml
  title: ''
  type: Packages
  url: packages/humanmirror-fr-packages.yml
- group: build
  href: https://artifacts.apis.io/humanmirror-fr/cli/humanmirror-fr-cli.yml
  title: ''
  type: CLI
  url: cli/humanmirror-fr-cli.yml
- group: start
  href: https://artifacts.apis.io/humanmirror-fr/sandbox/humanmirror-fr-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/humanmirror-fr-sandbox.yml
- group: other
  href: https://artifacts.apis.io/humanmirror-fr/regulatory/humanmirror-fr-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/humanmirror-fr-regulatory-posture.yml
- group: auth
  href: https://artifacts.apis.io/humanmirror-fr/security/humanmirror-fr-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/humanmirror-fr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/humanmirror-fr/security/humanmirror-fr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/humanmirror-fr-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/humanmirror-fr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/humanmirror-fr/terms/humanmirror-fr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/humanmirror-fr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/humanmirror-fr/privacy/humanmirror-fr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/humanmirror-fr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/humanmirror-fr/eligibility/humanmirror-fr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/humanmirror-fr-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/humanmirror-fr/data-license/humanmirror-fr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/humanmirror-fr-data-license.yml
created: '2026-09-19'
description: 'HumanMirror is a Toulouse, France-based agent-infrastructure provider (operated as an entrepreneur individuel) that sells security, verification, data-quality and payment-orchestration services to autonomous agents and the developers who run them. Agents pay per call in USDC on Base through x402 V2 (0.001 / 0.010 / 0.050 USDC tiers, 5 USDC bundles, a 297 USDC 30-day pass) or in Stripe-bought credits (Oracle, Forge, Nexus); humans buy B2B offers in EUR: a 299 EUR asynchronous audit, a 990 EUR 14-day one-workflow pilot, Enterprise Fleet at 4,900 EUR/year and Enterprise Guard governance tiers, with a self-service SDK at humanmirror.fr/sdk/. The surface is unusually machine-first: 16 OpenAPI 3.1 contracts, seven hosted MCP servers whose tools/list is open, an A2A agent card, llms.txt, an ai-plugin manifest, published JSON Schemas and ~40 vendor /.well-known/ manifests, all on a single host.'
finops:
- has_sources: true
  method: derived
  name: HumanMirror Finops
  primary_unit: one workflow, 14 days
  service_category: ''
  slug: humanmirror-fr-finops
  template: false
image: https://humanmirror.fr/assets/humanmirror-mark.svg
json_schemas:
- name: HumanMirror Agent OS State & Trust v1
  property_count: 7
  slug: humanmirror-fr-agent-os-v1
- name: Humanmirror Fr Escrow V1 Example
  property_count: 0
  slug: humanmirror-fr-escrow-v1-example
- name: HumanMirror x402 Escrow State v1
  property_count: 12
  slug: humanmirror-fr-escrow-v1
- name: HumanMirror Genesis Manifest
  property_count: 6
  slug: humanmirror-fr-genesis
jsonld:
- class_count: 7
  name: Humanmirror Fr Context
  property_count: 14
  slug: humanmirror-fr-context
- class_count: 0
  name: Humanmirror Fr M2M Context
  property_count: 0
  slug: humanmirror-fr-m2m
layout: provider
mcp_servers:
- description: ''
  name: HumanMirror MCP Server
  slug: https-humanmirror-fr-api-x402-mcp
- description: ''
  name: HumanMirror MCP Server
  slug: https-humanmirror-fr-api-oracle-mcp
- description: ''
  name: HumanMirror MCP Server
  slug: https-humanmirror-fr-api-forge-mcp
- description: ''
  name: HumanMirror MCP Server
  slug: https-humanmirror-fr-api-nexus-mcp
- description: ''
  name: HumanMirror MCP Server
  slug: https-humanmirror-fr-api-one-mcp
- description: ''
  name: HumanMirror MCP Server
  slug: https-humanmirror-fr-api-flow-mcp
- description: ''
  name: HumanMirror MCP Server
  slug: https-humanmirror-fr-api-omnidome-mcp
modified: '2026-10-03'
name: HumanMirror
nav: Providers
network: true
overview: 'HumanMirror publishes 17 API contracts, indexed on the [APIs.io](https://apis.io/) network as 53 APIs, including Agent API, Automata API, Canonical agent bundles API, and 50 more. Tagged areas include Company, AI Agents, Agent Security, Prompt Injection Defense, and x402.


  The HumanMirror catalog on APIs.io includes 2 JSON-LD contexts and 1 Spectral governance ruleset.


  HumanMirror''s developer surface includes SDKs, authentication, getting-started guide, documentation, pricing, support, signup flow, and 72 more developer resources.'
plans:
- name: HumanMirror Plans Pricing
  plan_count: 6
  slug: humanmirror-fr-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 6
  name: HumanMirror Rate Limits
  slug: humanmirror-fr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: HumanMirror API Rules
  rule_count: 10
  severity_counts:
    error: 7
    hint: 0
    info: 2
    warn: 1
  slug: humanmirror-fr-rules
score:
  band: exemplar
  composite: 69.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 19.5
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.15
  coverage:
    artifact_dirs: 43
    catalog_earned: 92.8
    catalog_earned_first_party: 24.0
    catalog_gap: 22.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 35.6
    contract_quality: 70.1
    developer_ergonomics: 76.2
    discoverability: 86.7
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 69.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 64.7
      total: 51
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/humanmirror-fr/humanmirror-fr-2026-10-11T105503.png
security:
- kind: authentication
  name: HumanMirror Authentication
  slug: humanmirror-fr-authentication
  summary_line: http bearer (per-product prefixed API keys)/apiKey in header (X-API-Key, HumanMirror Pro)/x402 payment signature (PAYMENT-SIGNATURE header, not an OpenAPI securityScheme)/none (discovery, quotes, verification, Magnet, MCP tools/list) · 11 schemes
- kind: domain-security
  name: HumanMirror Domain Security
  slug: humanmirror-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: HumanMirror Vulnerability Disclosure
  slug: humanmirror-fr-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 1
skills:
- name: humanmirror-purchase-firewall
  slug: humanmirror-purchase-firewall
slug: humanmirror-fr
tags:
- Company
- AI Agents
- Agent Security
- Prompt Injection Defense
- x402
- Machine Payments
- USDC
- MCP
- A2A
- Data Quality
- Verified Outcomes
- Microtransactions
- France
website: https://humanmirror.fr/
---
