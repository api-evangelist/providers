---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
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
    protected_resource_metadata: documented
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Entitlement-gated hosted Model Context Protocol server (atomadic-mcp 0.6.9) at mcp.atomadic.tech: 68 tools across agents, compliance, DeFi, escrow, identity, inference, ratchet, reputation, RNG, SLA, '
  name: Atomadic MCP Server
  slug: atomadic-mcp-server
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  conformant_ops: 1
  description: Agent registration, topology, planning, intent classification, and reputation
  name: Atomadic Tech Agents API
  phrasing_intents:
  - id: registerAgent
    intent: Register an agent in the swarm
    question: How do I register a new agent so it can join the swarm topology?
  - id: getSwarmTopology
    intent: Get live swarm topology statistics
    question: What does the swarm topology look like right now?
  - id: getAgentStatus
    intent: Look up an agent's status
    question: Is a particular agent online and ready?
  - id: getAgentCapabilities
    intent: List an agent's registered capabilities
    question: Which capabilities has a specific agent registered?
  - id: searchAgents
    intent: Find agents by capability
    question: Which agent can provide a particular capability?
  - id: getAgentHealth
    intent: Check an agent's health status
    question: Is a specific agent healthy and responding?
  - id: discoverAgents
    intent: Discover agents in the network
    question: How do I discover agents available in the network?
  - id: updateAgent
    intent: Update an agent's capabilities
    question: How do I change the capabilities an agent has registered?
  phrasing_ops: 18
  slug: atomadic-tech-agents-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: Audit event logging, trail retrieval, and export
  name: Atomadic Tech Audit API
  phrasing_intents:
  - id: logAuditEvent
    intent: Log an audit event
    question: How do I log an action for an AI agent's audit trail?
  - id: getAuditTrail
    intent: Read the audit trail
    question: Who has been acting in my AI agents' audit trail?
  - id: exportAuditLog
    intent: Export the full audit log
    question: How do I download the complete audit log?
  phrasing_ops: 3
  slug: atomadic-tech-audit-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: 'Regulatory compliance: EU AI Act, fairness, explainability, lineage, oversight, incidents, transparency'
  name: Atomadic Tech Compliance API
  phrasing_intents:
  - id: checkCompliance
    intent: Check GDPR or CCPA compliance for a data operation
    question: Is this data operation compliant with GDPR or CCPA?
  - id: euAiActCertificate
    intent: Get an EU AI Act compliance certificate
    question: How do I get an EU AI Act compliance certificate for my AI system?
  - id: fairnessProof
    intent: Generate a fairness proof certificate for a model
    question: Can I prove a model is fair across protected attributes?
  - id: explainabilityCertificate
    intent: Generate an explainability certificate for a model decision
    question: Can I explain why a model made a particular decision?
  - id: dataLineage
    intent: Verify data lineage chain integrity
    question: Is the data lineage chain for my model intact?
  - id: logOversight
    intent: Log a human oversight event
    question: How do I record that a human reviewed an AI decision?
  - id: getOversightHistory
    intent: Retrieve human oversight history
    question: What oversight events have been logged for my AI system?
  - id: reportIncident
    intent: Report a compliance incident
    question: How do I report a compliance incident involving my AI system?
  phrasing_ops: 10
  slug: atomadic-tech-compliance-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: Credit balance, usage history, and detailed usage breakdown
  name: Atomadic Tech Credits API
  phrasing_intents:
  - id: getCreditBalance
    intent: Check my credit balance
    question: How many Nexus credits do I have left on my key?
  - id: getCreditHistory
    intent: List my credit usage history
    question: Which requests have used up my credits recently?
  - id: getCreditUsage
    intent: Break down credit usage by endpoint
    question: Which endpoints cost the most credits per call?
  phrasing_ops: 3
  slug: atomadic-tech-credits-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: 'Decentralized finance: LP optimization, risk scoring, oracle guard, liquidation shield, bridge proof, contract audit, yield oracle'
  name: Atomadic Tech De Fi API
  phrasing_intents:
  - id: defiOptimize
    intent: Optimize LP parameters for a DeFi position
    question: How do I find the optimal fee tier and tick range for a liquidity position?
  - id: defiRiskScore
    intent: Score the risk of a DeFi position
    question: What is the risk score of a DeFi position under current market conditions?
  - id: defiOracleVerify
    intent: Verify an oracle's price feed for manipulation
    question: Is this price feed from a DeFi oracle trustworthy?
  - id: defiLiquidationCheck
    intent: Check liquidation risk for a DeFi position
    question: Is my position at risk of liquidation given its collateral and debt?
  - id: defiBridgeVerify
    intent: Verify a cross-chain bridge transaction
    question: Did my cross-chain bridge transaction actually go through?
  - id: defiContractAudit
    intent: Audit a smart contract for security
    question: Is this smart contract safe to deploy or interact with?
  - id: defiYieldOptimize
    intent: Optimize a yield strategy across DeFi protocols
    question: How do I maximize yield across DeFi protocols for a given principal?
  phrasing_ops: 7
  slug: atomadic-tech-defi-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: UCAN delegation chain validation, revocation, and depth queries
  name: Atomadic Tech Delegation API
  phrasing_intents:
  - id: validateDelegation
    intent: Validate a UCAN delegation chain
    question: How do I check that a UCAN delegation chain is correct and authorized?
  - id: getDelegationChain
    intent: Get an agent's full delegation chain
    question: What delegation chain does an agent have?
  - id: revokeDelegation
    intent: Revoke a UCAN delegation
    question: How do I invalidate a delegation and its sub-chain?
  - id: listDelegations
    intent: List an agent's delegations
    question: Which delegations has an agent received?
  - id: getDelegationDepth
    intent: Get an agent's delegation depth
    question: How deep is an agent's delegation chain?
  phrasing_ops: 5
  slug: atomadic-tech-delegation-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: DriftGuard model drift detection and certification
  name: Atomadic Tech Drift API
  phrasing_intents:
  - id: driftCheck
    intent: Check for model drift between windows
    question: Is my model drifting between reference and current windows?
  - id: getDriftCertificate
    intent: Get a drift certificate
    question: Where do I get a drift certificate for a model?
  phrasing_ops: 2
  slug: atomadic-tech-drift-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: 'Agent-to-agent escrow: create, release, dispute, status'
  name: Atomadic Tech Escrow API
  phrasing_intents:
  - id: createEscrow
    intent: Create an agent-to-agent escrow
    question: How do I escrow funds between two autonomous agents?
  - id: releaseEscrow
    intent: Release escrowed funds to the payee
    question: How do I release funds held in escrow to the payee?
  - id: disputeEscrow
    intent: Open a dispute on an escrow
    question: How do I open a dispute on an escrow?
  - id: getEscrowStatus
    intent: Check an escrow's status
    question: Is an escrow released yet?
  phrasing_ops: 4
  slug: atomadic-tech-escrow-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  conformant_ops: 2
  description: 'Model marketplace: leaderboard, quarantine, verification, delta submission, badges'
  name: Atomadic Tech Forge API
  phrasing_intents:
  - id: getForgeLeaderboard
    intent: Browse the Forge model leaderboard
    question: Which models rank highest on Forge?
  - id: getForgeQuarantine
    intent: View quarantined Forge models
    question: Which models failed Forge verification and are quarantined?
  - id: verifyForgeModel
    intent: Verify a model submission for Forge
    question: How do I verify a model submission for the Forge marketplace?
  - id: submitForgeDelta
    intent: Submit a model delta to Forge
    question: How do I submit an incremental update to a model on Forge?
  - id: getForgeBadge
    intent: Get a quality badge for a model
    question: What quality badge does a model have on Forge?
  phrasing_ops: 5
  slug: atomadic-tech-forge-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  conformant_ops: 10
  description: Endpoints that require no authentication or payment
  name: Atomadic Tech Free API
  phrasing_intents:
  - id: getHealth
    intent: Check service health and version
    question: Is the service up and what version is it running?
  - id: getOpenApiSpec
    intent: Get the OpenAPI specification
    question: Where can I download the full OpenAPI 3.x spec for this API?
  - id: getAgentCard
    intent: Get the A2A agent card
    question: What capabilities does my agent advertise for A2A discovery?
  - id: getMcpManifest
    intent: Get the MCP server manifest
    question: How does an MCP client discover this server?
  - id: getAiPluginManifest
    intent: Get the OpenAI plugin manifest
    question: Can I use this service as an OpenAI plugin?
  - id: getPricingManifest
    intent: Get machine-readable pricing
    question: How much does each API endpoint cost?
  - id: getAgentCardAlt
    intent: Get the alternative A2A agent card
    question: Is there an alternative path for the A2A agent card?
  - id: getEntropyEpoch
    intent: Get the entropy epoch for zero-RTT handshakes
    question: Which entropy epoch is the zero-RTT A2A handshake using?
  phrasing_ops: 27
  slug: atomadic-tech-free-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  conformant_ops: 1
  description: Agent identity registration, lookup, revocation, and challenges
  name: Atomadic Tech Identity API
  phrasing_intents:
  - id: verifyIdentity
    intent: Verify an agent's identity over a network
    question: How do I prove an agent is not a Sybil in an untrusted network?
  - id: registerIdentity
    intent: Register a new agent identity
    question: How do I register a new agent identity in the registry?
  - id: lookupIdentity
    intent: Look up a registered agent identity
    question: What is registered about a given agent ID?
  - id: revokeIdentity
    intent: Revoke an agent identity
    question: How do I revoke an agent's identity?
  - id: challengeIdentity
    intent: Issue a cryptographic challenge to an agent
    question: How do I cryptographically challenge an agent to prove its identity?
  - id: sybilCheck
    intent: Check the calling IP for Sybil resistance
    question: Is the IP address I'm calling from Sybil-resistant?
  phrasing_ops: 6
  slug: atomadic-tech-identity-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: LLM inference with built-in hallucination guard
  name: Atomadic Tech Inference API
  phrasing_intents:
  - id: chatInference
    intent: Chat with the LLM with hallucination guard
    question: How do I send a chat message to the LLM and get a safe answer with a hallucination guard?
  - id: streamInference
    intent: Stream reasoning traces with the LLM
    question: Can I stream the LLM's reasoning trace step by step?
  - id: inferenceEmbeddings
    intent: Generate text embeddings
    question: How do I turn text into embeddings with the inference engine?
  - id: inferenceClassify
    intent: Classify text with the inference engine
    question: How do I classify a piece of text into predefined labels?
  - id: listInferenceModels
    intent: List available inference models
    question: Which inference models can I call?
  - id: compressData
    intent: Compress data with HELIX tensor compression
    question: How do I compress data using HELIX tensor compression?
  phrasing_ops: 6
  slug: atomadic-tech-inference-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: Cryptographic key generation, rotation, and revocation
  name: Atomadic Tech Keys API
  phrasing_intents:
  - id: generateKeys
    intent: Generate a cryptographic key pair
    question: How do I generate a new key pair for an agent's identity?
  - id: rotateKeys
    intent: Rotate an existing key pair
    question: How do I rotate a key pair and deprecate the old one?
  - id: revokeKeys
    intent: Revoke a key pair
    question: How do I permanently revoke a key pair?
  phrasing_ops: 3
  slug: atomadic-tech-keys-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: Federated LoRA training coordination and adapter registry
  name: Atomadic Tech Lo RA API
  phrasing_intents:
  - id: postLoraBufferCapture
    intent: Store scrubbed LoRA sample metadata
    question: How do I store only the scrubbed metadata of a LoRA sample?
  - id: postLoraBufferInspect
    intent: Inspect the public-safe LoRA buffer
    question: What samples are waiting in the public-safe LoRA buffer?
  phrasing_ops: 2
  slug: atomadic-tech-lora-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  conformant_ops: 2
  description: Entropy oracle and hallucination detection
  name: Atomadic Tech Oracle API
  phrasing_intents:
  - id: getEntropyEpoch
    intent: Get the entropy epoch for zero-RTT handshakes
    question: What entropy epoch is current for zero-RTT A2A handshakes?
  - id: getQuantumRng
    intent: Get a verifiable quantum random number
    question: Can I get a quantum random number with a cryptographic proof?
  - id: verifyRng
    intent: Verify the current epoch's random value
    question: Is the current epoch random value valid and untampered?
  - id: detectHallucination
    intent: Get a hallucination probability bound
    question: What is the upper bound on hallucinations for a given claim?
  phrasing_ops: 4
  slug: atomadic-tech-oracle-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: Stripe payment sessions, price listing, and payment verification
  name: Atomadic Tech Payments API
  phrasing_intents:
  - id: createStripeSession
    intent: Open a Stripe Checkout session
    question: How do I buy credit or a prompt pack through Stripe Checkout?
  - id: getStripePrices
    intent: List active Stripe prices
    question: What credit and prompt pack prices are currently active?
  - id: verifyPayment
    intent: Verify a payment and get an API key
    question: How do I get an API key after completing a payment?
  phrasing_ops: 3
  slug: atomadic-tech-payments-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: 'Protocol discovery endpoints: MCP and A2A agent card'
  name: Atomadic Tech Protocol API
  phrasing_intents:
  - id: getAgentCard
    intent: Get the A2A agent card
    question: Where is the Google A2A agent card advertised for agent discovery?
  - id: getMcpManifest
    intent: Get the MCP server manifest
    question: Where is the MCP server manifest advertised for client auto-discovery?
  - id: getAiPluginManifest
    intent: Get the OpenAI plugin manifest
    question: Where is the OpenAI plugin manifest advertised for ChatGPT plugin discovery?
  - id: getAgentCardAlt
    intent: Get the agent card on the well-known path
    question: Where is the agent card published on the well-known path?
  - id: mcpEndpoint
    intent: Call the MCP server endpoint
    question: What tools does the MCP server expose for context and inference?
  - id: a2aEndpoint
    intent: Send an A2A agent-to-agent message
    question: How do I send a message to another agent over A2A?
  phrasing_ops: 6
  slug: atomadic-tech-protocol-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: The Rag API from Atomadic Tech — 1 operation(s) for rag.
  name: Atomadic Tech Rag API
  phrasing_intents:
  - id: postTrustedRagAugment
    intent: Augment a query with trusted RAG context
    question: How do I get grounded context and provenance hashes for a query?
  phrasing_ops: 1
  slug: atomadic-tech-rag-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: 'Reputation ledger: record interactions, score queries, history'
  name: Atomadic Tech Reputation API
  phrasing_intents:
  - id: recordReputation
    intent: Record an agent's interaction
    question: How do I log a trustworthy agent interaction?
  - id: getReputationScore
    intent: Get an agent's reputation score
    question: What is a given agent's reputation score?
  - id: getReputationHistory
    intent: Get an agent's reputation history
    question: What has happened to an agent's reputation over time?
  phrasing_ops: 3
  slug: atomadic-tech-reputation-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: RatchetGate session security, identity verification, threat scoring, and compliance
  name: Atomadic Tech Security API
  phrasing_intents:
  - id: ratchetRegisterSession
    intent: Register a RatchetGate session
    question: How do I register a new RatchetGate session to stop session fixation attacks?
  - id: ratchetAdvanceSession
    intent: Advance a RatchetGate session
    question: How do I trigger re-keying on a RatchetGate session?
  - id: ratchetProbe
    intent: Probe a RatchetGate session
    question: Is the RatchetGate session up and responding?
  - id: ratchetStatus
    intent: Check a RatchetGate session's status
    question: Is a particular RatchetGate session still active?
  - id: ratchetRevoke
    intent: Revoke a RatchetGate session
    question: How do I invalidate all keys on a RatchetGate session?
  - id: ratchetVerify
    intent: Verify a RatchetGate session's integrity
    question: Has a RatchetGate session been tampered with?
  - id: ratchetList
    intent: List active RatchetGate sessions
    question: Which RatchetGate sessions are active right now?
  - id: verifyIdentity
    intent: Verify an agent's identity
    question: How can I verify an agent's identity in an untrusted network?
  phrasing_ops: 15
  slug: atomadic-tech-security-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: 'AAAA Shield: post-quantum key exchange, session management, key rotation'
  name: Atomadic Tech Shield API
  phrasing_intents:
  - id: shieldSession
    intent: Start a post-quantum Shield session
    question: How do I start a post-quantum secure communication session?
  - id: shieldPostQuantum
    intent: Exchange a post-quantum public key
    question: How do I share my public key in a post-quantum Shield session?
  - id: shieldVerify
    intent: Verify a Shield session's integrity
    question: How do I check that a Shield session is still intact?
  - id: shieldRotate
    intent: Rotate a Shield session's keys
    question: How do I rotate the keys on a Shield session?
  - id: getShieldStatus
    intent: Check a Shield session's status
    question: Is my Shield session still active?
  phrasing_ops: 5
  slug: atomadic-tech-shield-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: 'SLA management: register, report violations, status checks'
  name: Atomadic Tech SLA API
  phrasing_intents:
  - id: registerSla
    intent: Register a service level agreement between agents
    question: How do I formalize a service level agreement between two agents?
  - id: reportSlaViolation
    intent: Report a violation of an SLA
    question: How do I report a breach of a service level agreement?
  - id: getSlaStatus
    intent: Check the status of an SLA
    question: Is my service level agreement still in effect?
  phrasing_ops: 3
  slug: atomadic-tech-sla-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: 'Swarm messaging: relay, broadcast, join, leave, topology, peers'
  name: Atomadic Tech Swarm API
  phrasing_intents:
  - id: swarmRelay
    intent: Relay a message to a swarm agent
    question: How do I send a message to a specific agent through the swarm network?
  - id: swarmBroadcast
    intent: Broadcast a message to the swarm
    question: How do I send a message to every agent in a swarm group?
  - id: swarmJoin
    intent: Join a swarm group
    question: How do I get my agent into a swarm group?
  - id: swarmLeave
    intent: Leave a swarm group
    question: How do I remove my agent from a swarm group?
  - id: getSwarmScopedTopology
    intent: Get the swarm-scoped topology
    question: What does the swarm group's topology look like?
  - id: getSwarmPeers
    intent: List swarm peers
    question: Which agents are in my swarm group?
  phrasing_ops: 6
  slug: atomadic-tech-swarm-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: 'Text processing utilities: summarization, sentiment, NER, translation, and more'
  name: Atomadic Tech Text API
  phrasing_intents:
  - id: summarizeText
    intent: Summarize a block of text
    question: How do I get a short extractive summary of a long article?
  - id: analyzeSentiment
    intent: Classify the sentiment of text
    question: Is this customer review positive, negative or neutral?
  - id: textNer
    intent: Extract named entities from text
    question: Which people, organizations and locations are mentioned in this text?
  - id: textTranslate
    intent: Translate text to another language
    question: How do I translate a sentence from English into Spanish?
  - id: textClassify
    intent: Classify text into categories
    question: How do I sort customer feedback into categories like bug or feature request?
  - id: textEmbed
    intent: Generate embeddings for text
    question: How do I turn text into vectors for semantic search?
  - id: textKeywords
    intent: Extract keywords and key phrases
    question: Which keywords and key phrases stand out in this document?
  - id: textSimilarity
    intent: Score similarity between two texts
    question: How similar are two sentences semantically?
  phrasing_ops: 12
  slug: atomadic-tech-text-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: Bounded trust scoring and trust history (TCM-100-BoundedMonotonicity)
  name: Atomadic Tech Trust API
  phrasing_intents:
  - id: getTrustDecay
    intent: Get the current trust ceiling
    question: What is the current trust ceiling value?
  - id: getTrustScore
    intent: Compute a bounded trust score
    question: How do I compute a bounded trust score for an agent?
  - id: getTrustHistory
    intent: Get an agent's trust score history
    question: What has an agent's trust score looked like over time?
  phrasing_ops: 3
  slug: atomadic-tech-trust-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: UCAN token creation, verification, revocation, and delegation
  name: Atomadic Tech UCAN API
  phrasing_intents:
  - id: createUcan
    intent: Create a UCAN delegation token
    question: How do I issue a UCAN delegation to a service?
  - id: verifyUcan
    intent: Verify a UCAN token
    question: Is a UCAN token valid and does its delegation chain check out?
  - id: revokeUcan
    intent: Revoke a UCAN token
    question: How do I invalidate a UCAN delegation?
  - id: delegateUcan
    intent: Create a narrower UCAN from an existing one
    question: Can I delegate a UCAN with fewer capabilities than the parent?
  phrasing_ops: 4
  slug: atomadic-tech-ucan-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: Premium verifiable random bytes and batch/stream RNG
  name: Atomadic Tech Veri Rand API
  phrasing_intents:
  - id: seededRng
    intent: Generate deterministic random values from a seed
    question: Can I get the same random sequence again from a seed?
  - id: batchRng
    intent: Generate a batch of random values in one request
    question: Can I get many random numbers in a single request?
  - id: streamRng
    intent: Stream random values over Server-Sent Events
    question: Can I stream random values at a set interval?
  - id: verirandBytes
    intent: Generate verifiable random bytes with proof
    question: Can I get random bytes that come with a cryptographic proof?
  phrasing_ops: 4
  slug: atomadic-tech-verirand-api
- baseURL: https://mcp.atomadic.tech
  baseurl_source: declared
  description: Verifiable random function for gaming draws and verification
  name: Atomadic Tech VRF API
  phrasing_intents:
  - id: vrfDraw
    intent: Draw a verifiable random number for gaming
    question: How do I draw a verifiable random number for a game round?
  - id: vrfVerifyDraw
    intent: Verify a VRF draw
    question: How do I check that a VRF draw was fair?
  phrasing_ops: 2
  slug: atomadic-tech-vrf-api
artifact_total: 42
common:
- group: other
  href: https://artifacts.apis.io/atomadic-tech/capabilities/atomadic-tech-capability-edges.yml
  title: Atomadic Tech Business Capability Map
  type: CapabilityMap
  url: capabilities/atomadic-tech-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://atomadic.tech/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://atomadic.tech/docs.html
- group: docs
  title: ''
  type: Documentation
  url: https://atomadic.tech/quickstart
- group: start
  title: ''
  type: GettingStarted
  url: https://atomadic.tech/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://atomadic.tech/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://atomadic.tech/pricing
- group: start
  title: ''
  type: SignUp
  url: https://atomadic.tech/pay
- group: operate
  title: ''
  type: StatusPage
  url: https://atomadic.tech/status
- group: operate
  title: ''
  type: ChangeLog
  url: https://atomadic.tech/changelog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://atomadic.tech/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atomadic.tech/legal
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/atomadictech
- group: agent
  href: https://artifacts.apis.io/atomadic-tech/llms/atomadic-tech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atomadic-tech-llms.txt
- group: agent
  href: https://artifacts.apis.io/atomadic-tech/well-known/atomadic-tech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atomadic-tech-well-known.yml
- group: auth
  href: https://artifacts.apis.io/atomadic-tech/well-known/atomadic-tech-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/atomadic-tech-security.txt
- group: other
  href: https://artifacts.apis.io/atomadic-tech/a2a/atomadic-tech-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/atomadic-tech-a2a.yml
- group: agent
  href: https://artifacts.apis.io/atomadic-tech/mcp/atomadic-tech-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/atomadic-tech-mcp.yml
- group: build
  href: https://artifacts.apis.io/atomadic-tech/packages/atomadic-tech-packages.yml
  title: ''
  type: Packages
  url: packages/atomadic-tech-packages.yml
- group: build
  href: https://artifacts.apis.io/atomadic-tech/packages/atomadic-tech-packages.yml
  title: ''
  type: SDKs
  url: packages/atomadic-tech-packages.yml
- group: build
  href: https://artifacts.apis.io/atomadic-tech/cli/atomadic-tech-cli.yml
  title: ''
  type: CLI
  url: cli/atomadic-tech-cli.yml
- group: auth
  href: https://artifacts.apis.io/atomadic-tech/authentication/atomadic-tech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/atomadic-tech-authentication.yml
- group: design
  href: https://artifacts.apis.io/atomadic-tech/conventions/atomadic-tech-conventions.yml
  title: ''
  type: Conventions
  url: conventions/atomadic-tech-conventions.yml
- group: design
  href: https://artifacts.apis.io/atomadic-tech/conformance/atomadic-tech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/atomadic-tech-conformance.yml
- group: design
  href: https://artifacts.apis.io/atomadic-tech/lifecycle/atomadic-tech-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/atomadic-tech-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/atomadic-tech/changelog/atomadic-tech-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/atomadic-tech-changelog.yml
- group: design
  href: https://artifacts.apis.io/atomadic-tech/errors/atomadic-tech-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/atomadic-tech-problem-types.yml
- group: design
  href: https://artifacts.apis.io/atomadic-tech/data-model/atomadic-tech-data-model.yml
  title: ''
  type: DataModel
  url: data-model/atomadic-tech-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/atomadic-tech/plans/atomadic-tech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/atomadic-tech-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/atomadic-tech/rate-limits/atomadic-tech-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/atomadic-tech-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/atomadic-tech/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/atomadic-tech/overlays/atomadic-tech-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/atomadic-tech-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/atomadic-tech/security/atomadic-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atomadic-tech-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/atomadic-tech/security/atomadic-tech-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/atomadic-tech-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/atomadic-tech/security/atomadic-tech-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/atomadic-tech-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/atomadic-tech/terms/atomadic-tech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atomadic-tech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atomadic-tech/privacy/atomadic-tech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atomadic-tech-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/atomadic-tech/data-license/atomadic-tech-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/atomadic-tech-data-license.yml
created: '2026-09-19'
description: 'Atomadic Tech operates AAAA-Nexus, an "agent control plane" for autonomous AI agents: a 149-operation REST API on atomadic.tech covering security and threat scoring, trust and reputation oracles, agent-to-agent escrow, SLA enforcement, EU AI Act compliance checks, agent discovery, verified randomness, RatchetGate session security and LLM inference, priced per call in USDC through the x402 protocol on Base L2 or by prepaid API-key credit packs. The company also ships an A2A agent card, four hosted MCP servers (mcp.atomadic.tech, atomadic.tech/mcp, nexus. and fuse.) sold as entitlement-keyed monthly suites, an llms.txt, and Python and TypeScript SDKs.'
finops:
- has_sources: true
  method: derived
  name: Atomadic Tech Finops
  primary_unit: subscription
  service_category: ''
  slug: atomadic-tech-finops
  template: false
image: https://atomadic.tech/logo.png
layout: provider
mcp_servers:
- description: Atomadic ships FOUR hosted MCP surfaces and one stdio package, all under its own domain. The primary is mcp.atomadic.tech ("atomadic-mcp" 0.6.9, entitlement-gated by a Bearer ato_ key, tools/list open
  name: Atomadic Tech MCP Server
  slug: atomadic-tech-mcp-yml
modified: '2026-09-19'
name: Atomadic Tech
nav: Providers
network: true
overview: 'Atomadic Tech publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Agents API, Audit API, Compliance API, and 26 more. Tagged areas include Company, AI Agents, Agent Infrastructure, MCP, and A2A.


  The Atomadic Tech catalog on APIs.io includes 1 Spectral governance ruleset.


  Atomadic Tech''s developer surface includes documentation, getting-started guide, API reference, pricing, signup flow, changelog, CLI, and 31 more developer resources.'
plans:
- name: Atomadic Tech Plans Pricing
  plan_count: 6
  slug: atomadic-tech-plans-pricing
- name: Atomadic Tech Price Estimates
  plan_count: 0
  slug: atomadic-tech-price-estimates
random_paper: 19
rate_limits:
- limit_count: 0
  name: Atomadic Tech Rate Limits
  slug: atomadic-tech-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Atomadic Tech API Rules
  rule_count: 64
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 8
  slug: atomadic-tech-rules
score:
  band: strong
  composite: 64.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.92
      facet: regulatory
      mean: 19.5
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.41
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 31.8
    contract_quality: 66.3
    developer_ergonomics: 66.9
    discoverability: 85.0
    operational_transparency: 47.6
  previous_composite: 64.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 28
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/atomadic-tech/atomadic-tech-2026-10-11T100725.png
security:
- kind: authentication
  name: Atomadic Tech Authentication
  slug: atomadic-tech-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Atomadic Tech Domain Security
  slug: atomadic-tech-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Atomadic Tech Vulnerability Disclosure
  slug: atomadic-tech-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: Check EU AI Act compliance and certify drift
  slug: atomadic-tech-check-eu-ai-act-compliance
  url: https://artifacts.apis.io/atomadic-tech/skills/atomadic-tech-check-eu-ai-act-compliance.md
- name: Pay for a call with x402
  slug: atomadic-tech-pay-per-call-with-x402
  url: https://artifacts.apis.io/atomadic-tech/skills/atomadic-tech-pay-per-call-with-x402.md
- name: Run an agent-to-agent escrow
  slug: atomadic-tech-run-an-agent-escrow
  url: https://artifacts.apis.io/atomadic-tech/skills/atomadic-tech-run-an-agent-escrow.md
- name: Secure a session with RatchetGate
  slug: atomadic-tech-secure-a-session-with-ratchetgate
  url: https://artifacts.apis.io/atomadic-tech/skills/atomadic-tech-secure-a-session-with-ratchetgate.md
slug: atomadic-tech
tags:
- Company
- AI Agents
- Agent Infrastructure
- MCP
- A2A
- x402
- Payments
- Compliance
- Security
- Trust
- Identity
- Escrow
- Inference
- Cryptography
website: https://atomadic.tech/
---
