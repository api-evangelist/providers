---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 463
  human_in_the_loop: 0
  name: Chainstack Agentic Access
  operation_count: 758
  slug: chainstack-agentic-access
  summary_line: 758 operations · 463 acting
api_count: 26
apis:
- baseURL: https://api.chainstack.com
  baseurl_source: spec
  description: Public Chainstack-operated testnet faucet for Hoodi, Sepolia, BNB Testnet, zkSync Testnet, Scroll Sepolia, and Polygon Amoy. JWT-authenticated POST /v1/faucet/{chain} request endpoint plus a transacti
  name: Chainstack Faucet API
  phrasing_intents:
  - id: faucetGoerli
    intent: Request Goerli test tokens
    question: How do I get test Ether on Goerli?
  - id: sepoliaGoerli
    intent: Request Sepolia test tokens
    question: How do I get test Ether on Sepolia?
  phrasing_ops: 2
  slug: chainstack-faucet-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The Account Info API from Chainstack — 6 operation(s) for account info.
  name: Chainstack Account Info API
  phrasing_intents:
  - id: tempo-eth-accounts
    intent: List accounts on the Tempo node
    question: Which accounts does my Tempo node have?
  - id: tempo-eth-getBalance
    intent: Check an address's balance on Tempo
    question: Does my Tempo address have any native token balance?
  - id: tempo-eth-getCode
    intent: Get a contract's bytecode
    question: How do I read the bytecode of a contract on my Tempo node?
  - id: tempo-eth-getProof
    intent: Get Merkle proofs for an address
    question: Can I get Merkle proofs for an address on my Tempo node?
  - id: tempo-eth-getStorageAt
    intent: Read a contract storage slot
    question: How do I read a single storage slot of a contract on my Tempo node?
  - id: tempo-eth-getTransactionCount
    intent: Get a sender's transaction count
    question: How many transactions has an address sent on my Tempo node?
  phrasing_ops: 6
  slug: chainstack-account-info-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The Configuration Info API from Chainstack — 5 operation(s) for configuration info.
  name: Chainstack Configuration Info API
  phrasing_intents:
  - id: getConfigDepositContract
    intent: Get the deposit contract address
    question: What is the address of the Ethereum deposit contract?
  - id: getConfigForkSchedule
    intent: Get the Ethereum fork schedule
    question: When are the next Ethereum forks scheduled?
  - id: getForkInformation
    intent: Get fork version for a state
    question: Which fork version was active at a given slot or epoch?
  - id: getBeaconGenesis
    intent: Get beacon chain genesis data
    question: What are the genesis values of the beacon chain?
  - id: getConfigSpec
    intent: Get the beacon chain node config
    question: What config values does my beacon chain node use?
  phrasing_ops: 5
  slug: chainstack-configuration-info-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The Debug API from Chainstack — 3 operation(s) for debug.
  name: Chainstack Debug API
  phrasing_intents:
  - id: getDebugBeaconHeadsV2
    intent: List fork choice leaves
    question: Which chain heads is my beacon node tracking right now?
  - id: getDebugBeaconStateV2
    intent: Get a full beacon state
    question: How do I see the complete beacon state at a given state ID?
  - id: getDebugForkChoice
    intent: Get the fork choice tree
    question: What are the justified and finalized checkpoints right now?
  phrasing_ops: 3
  slug: chainstack-debug-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The Events API from Chainstack — 1 operation(s) for events.
  name: Chainstack Events API
  phrasing_intents:
  - id: subscribeToBeaconEvents
    intent: Subscribe to beacon chain events
    question: How do I subscribe to beacon chain events over JSON-RPC?
  phrasing_ops: 1
  slug: chainstack-events-api
- baseURL: https://api.chainstack.com
  baseurl_source: spec
  description: The Network API from Chainstack — 2 operation(s) for network.
  name: Chainstack Network API
  phrasing_intents:
  - id: listAllNetworks
    intent: List my organization's networks
    question: Which blockchain networks is my organization part of?
  - id: createNetwork
    intent: Create a new network
    question: How do I spin up a new blockchain network?
  - id: retrieveNetwork
    intent: Get a network's details
    question: What protocol and status does a specific network have?
  - id: updateNetwork
    intent: Rename a consortium network
    question: Can I rename a consortium network?
  - id: deleteNetwork
    intent: Delete a network
    question: How do I tear down a network I no longer need?
  phrasing_ops: 5
  slug: chainstack-network-api
- baseURL: https://api.chainstack.com
  baseurl_source: spec
  description: The Node API from Chainstack — 2 operation(s) for node.
  name: Chainstack Node API
  phrasing_intents:
  - id: listAllNodes
    intent: List nodes in my organization
    question: Which nodes does my organization have access to?
  - id: createNode
    intent: Create a node on a network
    question: How do I spin up a new node on a blockchain network?
  - id: retrieveNode
    intent: Get a node's details
    question: What are the details of a specific node?
  - id: updateNode
    intent: Rename a node
    question: Can I rename an existing node?
  - id: deleteNode
    intent: Delete a node
    question: How do I tear down a node I no longer need?
  phrasing_ops: 5
  slug: chainstack-node-api
- baseURL: https://api.chainstack.com
  baseurl_source: spec
  description: The Organization API from Chainstack — 1 operation(s) for organization.
  name: Chainstack Organization API
  phrasing_intents:
  - id: getOrganizatonInfo
    intent: Get my organization's name and ID
    question: What is the name and ID of my Chainstack organization?
  - id: updateOrganizationInfo
    intent: Rename my organization
    question: How do I change the name of my organization?
  phrasing_ops: 2
  slug: chainstack-organization-api
- baseURL: https://api.chainstack.com
  baseurl_source: spec
  description: The Project API from Chainstack — 3 operation(s) for project.
  name: Chainstack Project API
  phrasing_intents:
  - id: listAllProjects
    intent: List my organization's projects
    question: Which projects is my organization part of?
  - id: createProject
    intent: Create a project
    question: How do I create a new project?
  - id: retrieveProject
    intent: Get a project's details
    question: What are the details of one project?
  - id: updateProject
    intent: Rename or redescribe a project
    question: Can I rename a project?
  - id: deleteProject
    intent: Delete a project
    question: How do I delete a project?
  - id: retrieveProjectMembers
    intent: List members of a consortium project
    question: Who are the members of a consortium project?
  phrasing_ops: 6
  slug: chainstack-project-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The State API from Chainstack — 10 operation(s) for state.
  name: Chainstack State API
  phrasing_intents:
  - id: getBeaconBlockRootByBlockId
    intent: Get a beacon block's root
    question: How do I get the root hash of a beacon block?
  - id: getBeaconBlocksByBlockId
    intent: Get beacon blocks
    question: How do I fetch the full beacon blocks for a block id?
  - id: getBeaconHeadersByBlockId
    intent: Get beacon headers for a block
    question: How do I get the beacon headers of a block?
  - id: getBeaconHeadersBySlotAndParentRoot
    intent: Get beacon headers by slot and parent root
    question: How do I find beacon headers that descend from a given parent root?
  - id: getBlobsByBlockId
    intent: Get blobs for a beacon block
    question: How do I fetch the blobs included in a beacon block?
  - id: getCommitteesByStateIdEpochIndexAndSlot
    intent: Get beacon committees for a state
    question: How do I get the beacon committees for a given state, epoch and slot?
  - id: getFinalityCheckpoints
    intent: Get finality checkpoints for a state
    question: How do I read the finality checkpoints for a state?
  - id: getStateRoot
    intent: Get the root of a beacon state
    question: How do I get the root hash of a beacon state?
  phrasing_ops: 10
  slug: chainstack-state-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The Tempo Specific API from Chainstack — 2 operation(s) for tempo specific.
  name: Chainstack Tempo Specific API
  phrasing_intents:
  - id: tempo-eth-sendRawTransactionSync
    intent: Send a raw Tempo transaction
    question: How do I send a signed transaction to the Tempo network?
  - id: tempo-tempo-fundAddress
    intent: Fund an address with testnet coins
    question: How do I get testnet stablecoins for an address on Tempo?
  phrasing_ops: 2
  slug: chainstack-tempo-specific-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The Txpool API from Chainstack — 2 operation(s) for txpool.
  name: Chainstack Txpool API
  phrasing_intents:
  - id: tempo-txpool-content
    intent: Get the transaction pool content
    question: What transactions are sitting in the Tempo transaction pool right now?
  - id: tempo-txpool-status
    intent: Check the transaction pool status
    question: Is the transaction pool currently accepting new transactions?
  phrasing_ops: 2
  slug: chainstack-txpool-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The Validatiors Info API from Chainstack — 12 operation(s) for validatiors info.
  name: Chainstack Validatiors Info API
  phrasing_intents:
  - id: getAttestationData
    intent: Get attestation data for a slot and committee
    question: What attestation data was produced in a given slot and committee?
  - id: getBeaconBlockAttestationsByBlockId
    intent: List attestations of a beacon block
    question: Which validators attested to a particular beacon block?
  - id: getBeaconPoolAttesterSlashings
    intent: List attester slashings in the pool
    question: What attester slashings are waiting to be processed?
  - id: getBeaconPoolAttestationsBySlotAndCommitteeIndex
    intent: List attestations in the pool
    question: Which attestations are in the pool for a slot and committee?
  - id: produceBlindedBlock
    intent: Produce an unsigned blinded beacon block
    question: How do I produce a blinded block for a slot?
  - id: produceBlock
    intent: Produce an unsigned beacon block
    question: Can I produce a regular (non-blinded) block for a slot?
  - id: getProposerDuties
    intent: Get proposer duties for an epoch
    question: Who is scheduled to propose blocks in a given epoch?
  - id: getBeaconPoolProposerSlashings
    intent: List proposer slashings in the pool
    question: What proposer slashings are in the beacon pool?
  phrasing_ops: 12
  slug: chainstack-validatiors-info-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The Zkevm Methods API from Chainstack — 8 operation(s) for zkevm methods.
  name: Chainstack Zkevm Methods API
  phrasing_intents:
  - id: zkevm_batchNumber
    intent: Get the current zkEVM batch number
    question: What zkEVM batch number is the sequencer currently on?
  - id: zkevm_batchNumberByBlockNumber
    intent: Get the zkEVM batch a block belongs to
    question: Which zkEVM batch did a particular block end up in?
  - id: zkevm_consolidatedBlockNumber
    intent: Get the highest consolidated zkEVM block
    question: What is the highest zkEVM block that has been consolidated?
  - id: zkevm_getBatchByNumber
    intent: Get a zkEVM batch by number
    question: Can I fetch the details of a zkEVM batch by its number?
  - id: zkevm_isBlockConsolidated
    intent: Check if a zkEVM block is consolidated
    question: Has a given zkEVM block been consolidated yet?
  - id: zkevm_isBlockVirtualized
    intent: Check if a zkEVM block is virtualized
    question: Is a zkEVM block virtualized?
  - id: zkevm_verifiedBatchNumber
    intent: Get the latest verified zkEVM batch
    question: What is the most recently verified zkEVM batch?
  - id: zkevm_virtualBatchNumber
    intent: Get the latest zkEVM virtual batch number
    question: What is the current virtual batch number on Polygon zkEVM?
  phrasing_ops: 8
  slug: chainstack-zkevm-methods-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The DetectAddress API from Chainstack — 1 operation(s) for detectaddress.
  name: Chainstack Detect Address API
  phrasing_intents:
  - id: detectAddress
    intent: Detect a TON address type
    question: Is a given TON address a user, a contract or a wallet?
  phrasing_ops: 1
  slug: chainstack-detectaddress-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The EstimateFee API from Chainstack — 1 operation(s) for estimatefee.
  name: Chainstack Estimate Fee API
  phrasing_intents:
  - id: estimateFee
    intent: Estimate the fee for a TON message
    question: How much will it cost to send a message to a TON address?
  phrasing_ops: 1
  slug: chainstack-estimatefee-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetAccountInfo API from Chainstack — 1 operation(s) for getaccountinfo.
  name: Chainstack Get Account Info API
  phrasing_intents:
  - id: getAccountInfo
    intent: Get information about a TON account
    question: What is the balance and state of a TON account?
  phrasing_ops: 1
  slug: chainstack-getaccountinfo-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetAccountStates API from Chainstack — 1 operation(s) for getaccountstates.
  name: Chainstack Get Account States API
  phrasing_intents:
  - id: getAccountStates
    intent: Get an account's state history
    question: How do I see the state history of a TON account?
  phrasing_ops: 1
  slug: chainstack-getaccountstates-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetActions API from Chainstack — 1 operation(s) for getactions.
  name: Chainstack Get Actions API
  phrasing_intents:
  - id: getActions
    intent: Get decoded actions from TON transactions
    question: What actions did a transaction on my account contain?
  phrasing_ops: 1
  slug: chainstack-getactions-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetAddressBalance API from Chainstack — 1 operation(s) for getaddressbalance.
  name: Chainstack Get Address Balance API
  phrasing_intents:
  - id: getAddressBalance
    intent: Get the balance of a TON address
    question: How much TON does a wallet address hold?
  phrasing_ops: 1
  slug: chainstack-getaddressbalance-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetAddressBookInfo API from Chainstack — 1 operation(s) for getaddressbookinfo.
  name: Chainstack Get Address Book Info API
  phrasing_intents:
  - id: getAddressBookInfo
    intent: Look up an address book entry
    question: What name and details are stored for an address in the address book?
  phrasing_ops: 1
  slug: chainstack-getaddressbookinfo-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetAddressInformation API from Chainstack — 1 operation(s) for getaddressinformation.
  name: Chainstack Get Address Information API
  phrasing_intents:
  - id: getAddressInformation
    intent: Get information about a TON address
    question: What is the balance and state of a TON address?
  phrasing_ops: 1
  slug: chainstack-getaddressinformation-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetAddressState API from Chainstack — 1 operation(s) for getaddressstate.
  name: Chainstack Get Address State API
  phrasing_intents:
  - id: getAddressState
    intent: Get the state of a TON address
    question: What is the current state of a TON address?
  phrasing_ops: 1
  slug: chainstack-getaddressstate-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetAdjacentTransactions API from Chainstack — 1 operation(s) for getadjacenttransactions.
  name: Chainstack Get Adjacent Transactions API
  phrasing_intents:
  - id: getAdjacentTransactions
    intent: Get transactions before or after a hash
    question: Can I get the transactions that came right before or after a transaction hash?
  phrasing_ops: 1
  slug: chainstack-getadjacenttransactions-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetBlockHeader API from Chainstack — 1 operation(s) for getblockheader.
  name: Chainstack Get Block Header API
  phrasing_intents:
  - id: getBlockHeader
    intent: Get a TON block header
    question: How do I fetch the header of a specific TON block?
  phrasing_ops: 1
  slug: chainstack-getblockheader-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetBlocks API from Chainstack — 1 operation(s) for getblocks.
  name: Chainstack Get Blocks API
  phrasing_intents:
  - id: getBlocks
    intent: Get TON blocks
    question: How do I fetch recent blocks from the TON blockchain?
  phrasing_ops: 1
  slug: chainstack-getblocks-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetBlockTransactions API from Chainstack — 1 operation(s) for getblocktransactions.
  name: Chainstack Get Block Transactions API
  phrasing_intents:
  - id: getBlockTransactions
    intent: Get transactions from a TON block
    question: How do I read the transactions in a TON block?
  phrasing_ops: 1
  slug: chainstack-getblocktransactions-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetBlockTransactionsExt API from Chainstack — 1 operation(s) for getblocktransactionsext.
  name: Chainstack Get Block Transactions Ext API
  phrasing_intents:
  - id: getBlockTransactionsExt
    intent: Get transactions of a TON block
    question: Can I fetch the transactions in a specific TON block?
  phrasing_ops: 1
  slug: chainstack-getblocktransactionsext-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetConfigParam API from Chainstack — 1 operation(s) for getconfigparam.
  name: Chainstack Get Config Param API
  phrasing_intents:
  - id: getConfigParam
    intent: Get a TON node config parameter
    question: How do I read a configuration parameter from my Chainstack TON node?
  phrasing_ops: 1
  slug: chainstack-getconfigparam-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetConsensusBlock API from Chainstack — 1 operation(s) for getconsensusblock.
  name: Chainstack Get Consensus Block API
  phrasing_intents:
  - id: getConsensusBlock
    intent: Get the latest consensus block
    question: What is the latest block that has reached consensus on TON?
  phrasing_ops: 1
  slug: chainstack-getconsensusblock-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetEvents API from Chainstack — 1 operation(s) for getevents.
  name: Chainstack Get Events API
  phrasing_intents:
  - id: getEvents
    intent: Query TON blockchain events with decoded actions
    question: How do I see the decoded actions on a TON account over a time range?
  phrasing_ops: 1
  slug: chainstack-getevents-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetExtendedAddressInformation API from Chainstack — 1 operation(s) for getextendedaddressinformation.
  name: Chainstack Get Extended Address Information API
  phrasing_intents:
  - id: getExtendedAddressInformation
    intent: Get extended information for a TON address
    question: What is the balance, last activity and storage used for a TON address?
  phrasing_ops: 1
  slug: chainstack-getextendedaddressinformation-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetJettonBurns API from Chainstack — 1 operation(s) for getjettonburns.
  name: Chainstack Get Jetton Burns API
  phrasing_intents:
  - id: getJettonBurns
    intent: List Jetton burn events
    question: How do I see when a Jetton was burned on TON?
  phrasing_ops: 1
  slug: chainstack-getjettonburns-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetJettonMasters API from Chainstack — 1 operation(s) for getjettonmasters.
  name: Chainstack Get Jetton Masters API
  phrasing_intents:
  - id: getJettonMasters
    intent: List Jetton master contracts
    question: Which Jetton master contracts exist on the TON blockchain?
  phrasing_ops: 1
  slug: chainstack-getjettonmasters-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetJettonTransfers API from Chainstack — 1 operation(s) for getjettontransfers.
  name: Chainstack Get Jetton Transfers API
  phrasing_intents:
  - id: getJettonTransfers
    intent: List Jetton transfers
    question: How do I see all Jetton transfers to or from an address?
  phrasing_ops: 1
  slug: chainstack-getjettontransfers-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetJettonWallets API from Chainstack — 1 operation(s) for getjettonwallets.
  name: Chainstack Get Jetton Wallets API
  phrasing_intents:
  - id: getJettonWallets
    intent: List Jetton wallets on TON
    question: Which Jetton wallets exist on the TON blockchain?
  phrasing_ops: 1
  slug: chainstack-getjettonwallets-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetMasterchainBlockShards API from Chainstack — 1 operation(s) for getmasterchainblockshards.
  name: Chainstack Get Masterchain Block Shards API
  phrasing_intents:
  - id: getMasterchainBlockShards
    intent: Get shards of a masterchain block
    question: Which shard blocks make up a particular masterchain block?
  phrasing_ops: 1
  slug: chainstack-getmasterchainblockshards-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetMasterchainBlockShardState API from Chainstack — 1 operation(s) for getmasterchainblockshardstate.
  name: Chainstack Get Masterchain Block Shard State API
  phrasing_intents:
  - id: getMasterchainBlockShardState
    intent: Get shard state of a masterchain block
    question: What shard state did a particular masterchain block have?
  phrasing_ops: 1
  slug: chainstack-getmasterchainblockshardstate-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetMasterchainBlockSignatures API from Chainstack — 1 operation(s) for getmasterchainblocksignatures.
  name: Chainstack Get Masterchain Block Signatures API
  phrasing_intents:
  - id: getMasterchainBlockSignatures
    intent: Get masterchain block signatures
    question: Who signed the masterchain block at a given sequence number?
  phrasing_ops: 1
  slug: chainstack-getmasterchainblocksignatures-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetMasterchainInfo API from Chainstack — 1 operation(s) for getmasterchaininfo.
  name: Chainstack Get Masterchain Info API
  phrasing_intents:
  - id: getMasterchainInfo
    intent: Get the masterchain info
    question: What is the current masterchain info of the TON network?
  phrasing_ops: 1
  slug: chainstack-getmasterchaininfo-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetMessages API from Chainstack — 1 operation(s) for getmessages.
  name: Chainstack Get Messages API
  phrasing_intents:
  - id: getMessages
    intent: List messages from the TON blockchain
    question: How do I fetch messages from the TON blockchain?
  phrasing_ops: 1
  slug: chainstack-getmessages-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetMetadata API from Chainstack — 1 operation(s) for getmetadata.
  name: Chainstack Get Metadata API
  phrasing_intents:
  - id: getMetadata
    intent: Get metadata for a TON address
    question: Can I look up the name and labels of a TON address?
  phrasing_ops: 1
  slug: chainstack-getmetadata-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetMultisigOrders API from Chainstack — 1 operation(s) for getmultisigorders.
  name: Chainstack Get Multisig Orders API
  phrasing_intents:
  - id: getMultisigOrders
    intent: List pending multisig wallet orders
    question: What pending multisig orders are waiting on a wallet?
  phrasing_ops: 1
  slug: chainstack-getmultisigorders-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetMultisigWallets API from Chainstack — 1 operation(s) for getmultisigwallets.
  name: Chainstack Get Multisig Wallets API
  phrasing_intents:
  - id: getMultisigWallets
    intent: Get multisig wallet contracts and config
    question: What multisig wallet contracts are configured on my node?
  phrasing_ops: 1
  slug: chainstack-getmultisigwallets-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetNFTCollections API from Chainstack — 1 operation(s) for getnftcollections.
  name: Chainstack Get NFT Collections API
  phrasing_intents:
  - id: getNFTCollections
    intent: List NFT collections on TON
    question: Which NFT collections exist on the TON blockchain?
  phrasing_ops: 1
  slug: chainstack-getnftcollections-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetNFTItems API from Chainstack — 1 operation(s) for getnftitems.
  name: Chainstack Get NFT Items API
  phrasing_intents:
  - id: getNFTItems
    intent: List NFT items on TON
    question: Which NFT items does a given address own on TON?
  phrasing_ops: 1
  slug: chainstack-getnftitems-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetNFTTransfers API from Chainstack — 1 operation(s) for getnfttransfers.
  name: Chainstack Get NFT Transfers API
  phrasing_intents:
  - id: getNFTTransfers
    intent: List NFT transfers
    question: Who owns an NFT after a transfer?
  phrasing_ops: 1
  slug: chainstack-getnfttransfers-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetPendingTraces API from Chainstack — 1 operation(s) for getpendingtraces.
  name: Chainstack Get Pending Traces API
  phrasing_intents:
  - id: getPendingTraces
    intent: List pending traces
    question: Which traces are still pending on my TON node?
  phrasing_ops: 1
  slug: chainstack-getpendingtraces-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetPendingTransactions API from Chainstack — 1 operation(s) for getpendingtransactions.
  name: Chainstack Get Pending Transactions API
  phrasing_intents:
  - id: getPendingTransactions
    intent: List pending TON transactions
    question: Which transactions on my TON account are still pending finalization?
  phrasing_ops: 1
  slug: chainstack-getpendingtransactions-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetShardBlockProof API from Chainstack — 1 operation(s) for getshardblockproof.
  name: Chainstack Get Shard Block Proof API
  phrasing_intents:
  - id: getShardBlockProof
    intent: Get a shard block proof
    question: How do I get a Merkle proof for a shard block?
  phrasing_ops: 1
  slug: chainstack-getshardblockproof-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetTokenData API from Chainstack — 1 operation(s) for gettokendata.
  name: Chainstack Get Token Data API
  phrasing_intents:
  - id: getTokenData
    intent: Get token data for a TON contract
    question: How do I fetch the name, symbol and decimals of a TON token?
  phrasing_ops: 1
  slug: chainstack-gettokendata-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetTopAccountsByBalance API from Chainstack — 1 operation(s) for gettopaccountsbybalance.
  name: Chainstack Get Top Accounts By Balance API
  phrasing_intents:
  - id: getTopAccountsByBalance
    intent: Get the top TON accounts by balance
    question: Which TON accounts hold the most TON?
  phrasing_ops: 1
  slug: chainstack-gettopaccountsbybalance-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetTraces API from Chainstack — 1 operation(s) for gettraces.
  name: Chainstack Get Traces API
  phrasing_intents:
  - id: getTraces
    intent: Get transaction traces by filter
    question: How do I get the trace of a transaction by its hash?
  phrasing_ops: 1
  slug: chainstack-gettraces-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetTransactions API from Chainstack — 1 operation(s) for gettransactions.
  name: Chainstack Get Transactions API
  phrasing_intents:
  - id: getTransactions
    intent: Get transactions for an address
    question: How do I see the transaction history of a TON address?
  phrasing_ops: 1
  slug: chainstack-gettransactions-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetTransactionsByMasterchainBlock API from Chainstack — 1 operation(s) for gettransactionsbymasterchainblock.
  name: Chainstack Get Transactions By Masterchain Block API
  phrasing_intents:
  - id: getTransactionsByMasterchainBlock
    intent: List transactions in a masterchain block
    question: What transactions were included in a particular masterchain block?
  phrasing_ops: 1
  slug: chainstack-gettransactionsbymasterchainblock-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetTransactionsByMessage API from Chainstack — 1 operation(s) for gettransactionsbymessage.
  name: Chainstack Get Transactions By Message API
  phrasing_intents:
  - id: getTransactionsByMessage
    intent: Get transactions related to a message
    question: Which transactions were sent or received for a message hash?
  phrasing_ops: 1
  slug: chainstack-gettransactionsbymessage-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetWalletInfo API from Chainstack — 1 operation(s) for getwalletinfo.
  name: Chainstack Get Wallet Info API
  phrasing_intents:
  - id: getWalletInfo
    intent: Get information about a TON wallet
    question: How do I check the balance and state of a TON wallet?
  phrasing_ops: 1
  slug: chainstack-getwalletinfo-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetWalletInformation API from Chainstack — 1 operation(s) for getwalletinformation.
  name: Chainstack Get Wallet Information API
  phrasing_intents:
  - id: getWalletInformation
    intent: Get wallet information for a TON address
    question: How do I check the balance and state of a TON wallet address?
  phrasing_ops: 1
  slug: chainstack-getwalletinformation-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The GetWalletStates API from Chainstack — 1 operation(s) for getwalletstates.
  name: Chainstack Get Wallet States API
  phrasing_intents:
  - id: getWalletStates
    intent: Get wallet states for an address
    question: What is the current state of a TON wallet address?
  phrasing_ops: 1
  slug: chainstack-getwalletstates-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The JsonRPC API from Chainstack — 1 operation(s) for jsonrpc.
  name: Chainstack JSON RPC API
  phrasing_intents:
  - id: jsonrpc_handler_jsonRPC_post
    intent: Send a JSON-RPC request to the TON node
    question: How do I call a TON JSON-RPC method over HTTPS?
  phrasing_ops: 1
  slug: chainstack-jsonrpc-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The LookupBlock API from Chainstack — 1 operation(s) for lookupblock.
  name: Chainstack Lookup Block API
  phrasing_intents:
  - id: lookupBlock
    intent: Look up a TON block by workchain, shard and seqno
    question: How do I fetch a TON block header by workchain, shard and sequence number?
  phrasing_ops: 1
  slug: chainstack-lookupblock-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The PackAddress API from Chainstack — 1 operation(s) for packaddress.
  name: Chainstack Pack Address API
  phrasing_intents:
  - id: packAddress
    intent: Pack a TON address
    question: How do I pack a raw TON address into its packed form?
  phrasing_ops: 1
  slug: chainstack-packaddress-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The RunGetMethod API from Chainstack — 1 operation(s) for rungetmethod.
  name: Chainstack Run Get Method API
  phrasing_intents:
  - id: runGetMethod
    intent: Read a value from a TON smart contract
    question: How do I read a value from a TON smart contract without sending a transaction?
  phrasing_ops: 1
  slug: chainstack-rungetmethod-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The SendBoc API from Chainstack — 1 operation(s) for sendboc.
  name: Chainstack Send Boc API
  phrasing_intents:
  - id: sendBoc
    intent: Send a serialized cell to the TON network
    question: How do I push a serialized bag-of-cells onto the TON blockchain?
  phrasing_ops: 1
  slug: chainstack-sendboc-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The SendBocReturnHash API from Chainstack — 1 operation(s) for sendbocreturnhash.
  name: Chainstack Send Boc Return Hash API
  phrasing_intents:
  - id: sendBocReturnHash
    intent: Send a serialized cell to the TON network
    question: How do I send a serialized bag-of-cells to the TON network?
  phrasing_ops: 1
  slug: chainstack-sendbocreturnhash-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The SendMessage API from Chainstack — 1 operation(s) for sendmessage.
  name: Chainstack Send Message API
  phrasing_intents:
  - id: sendMessage
    intent: Send an external message to the TON network
    question: How do I send a raw external message to the TON network?
  phrasing_ops: 1
  slug: chainstack-sendmessage-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The SendQuery API from Chainstack — 1 operation(s) for sendquery.
  name: Chainstack Send Query API
  phrasing_intents:
  - id: sendQuery
    intent: Send a message to a TON address
    question: How do I send a message to a TON address over RPC?
  phrasing_ops: 1
  slug: chainstack-sendquery-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The Shards API from Chainstack — 1 operation(s) for shards.
  name: Chainstack Shards API
  phrasing_intents:
  - id: shards
    intent: List shards of a masterchain block
    question: Which shards make up a given masterchain block?
  phrasing_ops: 1
  slug: chainstack-shards-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The TryLocateResultTx API from Chainstack — 1 operation(s) for trylocateresulttx.
  name: Chainstack Try Locate Result Tx API
  phrasing_intents:
  - id: tryLocateResultTx
    intent: Locate the result of a TON transaction
    question: How do I find the result of a TON transaction from its source, destination and logical time?
  phrasing_ops: 1
  slug: chainstack-trylocateresulttx-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The TryLocateSourceTx API from Chainstack — 1 operation(s) for trylocatesourcetx.
  name: Chainstack Try Locate Source Tx API
  phrasing_intents:
  - id: tryLocateSourceTx
    intent: Try to locate the source transaction
    question: Can I find the transaction that sent funds to a given address?
  phrasing_ops: 1
  slug: chainstack-trylocatesourcetx-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The TryLocateTx API from Chainstack — 1 operation(s) for trylocatetx.
  name: Chainstack Try Locate Tx API
  phrasing_intents:
  - id: tryLocateTx
    intent: Locate an inbound transaction
    question: How do I find the source transaction for an inbound TON transfer?
  phrasing_ops: 1
  slug: chainstack-trylocatetx-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The UnpackAddress API from Chainstack — 1 operation(s) for unpackaddress.
  name: Chainstack Unpack Address API
  phrasing_intents:
  - id: unpackAddress
    intent: Unpack a TON user-friendly address
    question: How do I turn a TON user-friendly address into an account ID?
  phrasing_ops: 1
  slug: chainstack-unpackaddress-api
- baseURL_template: https://{node_id}.p2pify.com/{api_key}
  baseurl_source: spec_template
  description: The Vesting API from Chainstack — 1 operation(s) for vesting.
  name: Chainstack Vesting API
  phrasing_intents:
  - id: api_v3_get_vesting_contracts
    intent: List vesting contracts
    question: Which vesting contracts exist on my TON node?
  phrasing_ops: 1
  slug: chainstack-vesting-api
- baseURL: https://api.chainstack.com
  baseurl_source: declared
  description: The Marketplace API from Chainstack — 1 operation(s) for marketplace.
  name: Chainstack Marketplace API
  phrasing_intents:
  - id: retrieveToken
    intent: Get an app token for a marketplace application
    question: How do I get the token to access a third-party application from the Chainstack Marketplace?
  phrasing_ops: 1
  slug: chainstack-marketplace-api
- baseURL: https://api.chainstack.com
  baseurl_source: declared
  description: The Accounts Info API from Chainstack — 6 operation(s) for accounts info.
  name: Chainstack Accounts Info API
  phrasing_intents:
  - id: getBalance
    intent: Get an account's balance
    question: What is the ETH balance of an account on Arbitrum?
  - id: getCode
    intent: Get an account's contract code
    question: What contract code is deployed on an address?
  - id: getStorageAt
    intent: Read an account's storage slot
    question: What value is stored at a contract storage slot?
  - id: getTransactionCount
    intent: Get an account's transaction count
    question: How many transactions has an account sent so far?
  - id: getProof
    intent: Get Merkle proofs for an account
    question: Can I verify an account's storage by Merkle proof?
  - id: getAccount
    intent: Get an account's details by address
    question: What account details can I fetch for an address on Arbitrum?
  phrasing_ops: 6
  slug: chainstack-accounts-info-api
- baseURL: https://api.chainstack.com
  baseurl_source: declared
  description: The Blocks Info API from Chainstack — 13 operation(s) for blocks info.
  name: Chainstack Blocks Info API
  phrasing_intents:
  - id: eth_blockNumber
    intent: Get the current block number
    question: What is the latest block number on Arbitrum?
  - id: getBlockByHash
    intent: Get a block by its hash
    question: How do I read the full contents of a block given its hash?
  - id: getBlockByNumber
    intent: Get an Arbitrum block by its number
    question: Can I fetch a full Arbitrum block by its height or a tag like latest?
  - id: getBlockTransactionCountByHash
    intent: Count transactions in a block by hash
    question: How many transactions are in a block with a given hash?
  - id: getBlockTransactionCountByNumber
    intent: Count the transactions in a block
    question: How many transactions are in a given block on Arbitrum?
  - id: newBlockFilter
    intent: Create a block filter
    question: How do I set up a filter that fires for every new block?
  - id: getBlockReceipts
    intent: Get receipts for all transactions in a block
    question: How do I get the receipts for every transaction in a block?
  - id: getHeaderByHash
    intent: Get a block header by hash
    question: How do I fetch just the header of a block by its hash?
  phrasing_ops: 13
  slug: chainstack-blocks-info-api
- baseURL: https://api.chainstack.com
  baseurl_source: declared
  description: The Chain Info API from Chainstack — 5 operation(s) for chain info.
  name: Chainstack Chain Info API
  phrasing_intents:
  - id: getChainId
    intent: Get the Arbitrum chain ID
    question: What is the chain ID of the Arbitrum network?
  - id: syncing
    intent: Check if the node is syncing
    question: Is my Arbitrum node still syncing?
  - id: accounts
    intent: List accounts on the node
    question: Which accounts does the node have?
  - id: hashrate
    intent: Get the node's hashrate
    question: What is the mining hashrate of my node?
  - id: protocolVersion
    intent: Get the network protocol version
    question: Which protocol version does the network use?
  phrasing_ops: 5
  slug: chainstack-chain-info-api
- baseURL: https://api.chainstack.com
  baseurl_source: declared
  description: The Client Info API from Chainstack — 5 operation(s) for client info.
  name: Chainstack Client Info API
  phrasing_intents:
  - id: clientVersion
    intent: Get the client version of the node
    question: Which client version is my Arbitrum node running?
  - id: listening
    intent: Check if the node is listening for peers
    question: Is my Arbitrum node currently listening for incoming connections?
  - id: peerCount
    intent: Get the number of peers connected
    question: How many peers is my Arbitrum node connected to?
  - id: netVersion
    intent: Get the network ID of the node
    question: What network ID is my Arbitrum node on?
  - id: web3Sha3
    intent: Compute a Keccak-256 hash of a value
    question: How do I hash a value with Keccak-256 on Arbitrum?
  phrasing_ops: 5
  slug: chainstack-client-info-api
- baseURL: https://api.chainstack.com
  baseurl_source: declared
  description: The Debug And Trace API from Chainstack — 37 operation(s) for debug and trace.
  name: Chainstack Debug And Trace API
  phrasing_intents:
  - id: arbtraceBlock
    intent: Trace a block with Arbtrace
    question: How do I trace every transaction in a block with Arbtrace?
  - id: arbtraceCall
    intent: Trace a contract call with Arbtrace
    question: How do I trace a single contract call with Arbtrace?
  - id: arbtraceCallMany
    intent: Trace many contract calls with Arbtrace
    question: Can I trace several contract calls in one Arbtrace request?
  - id: arbtraceFilter
    intent: Trace a transaction with Arbtrace
    question: How do I trace a transaction using Arbtrace?
  - id: arbtraceGet
    intent: Get a trace result from Arbtrace
    question: How do I fetch an Arbtrace result once it's done?
  - id: arbtraceReplayBlockTransactions
    intent: Replay all transactions in a block
    question: How do I replay every transaction in a block?
  - id: arbtraceReplayTransaction
    intent: Replay a single transaction
    question: How do I replay one transaction with Arbtrace?
  - id: arbtraceTransaction
    intent: Trace a transaction using the Arbtrace method
    question: Can I trace a transaction with the Arbtrace method?
  phrasing_ops: 37
  slug: chainstack-debug-and-trace-api
- baseURL: https://api.chainstack.com
  baseurl_source: declared
  description: The Execute Transactions API from Chainstack — 6 operation(s) for execute transactions.
  name: Chainstack Execute Transactions API
  phrasing_intents:
  - id: ethCall
    intent: Call a contract function without sending a transaction
    question: How do I read a value from an Arbitrum smart contract without paying gas?
  - id: sendRawTransaction
    intent: Send a signed transaction to Arbitrum
    question: How do I broadcast a signed transaction to the Arbitrum network?
  - id: sendRawTransactionSync
    intent: Send a raw signed transaction
    question: How do I submit a signed Ethereum transaction to Arbitrum?
  - id: simulateV1
    intent: Simulate a transaction before sending it
    question: Can I check a transaction will succeed before sending it to Arbitrum?
  - id: createAccessList
    intent: Create an access list for a transaction
    question: How do I get the storage access list a transaction will need?
  - id: estimateGas
    intent: Estimate gas for a transaction
    question: How much gas will a transaction cost before I send it?
  phrasing_ops: 6
  slug: chainstack-execute-transactions-api
- baseURL: https://api.chainstack.com
  baseurl_source: declared
  description: The Filter Handling API from Chainstack — 5 operation(s) for filter handling.
  name: Chainstack Filter Handling API
  phrasing_intents:
  - id: getFilterChanges
    intent: Get changes since a filter was last polled
    question: How do I fetch new blocks or transactions a filter has seen since my last poll?
  - id: uninstallFilter
    intent: Uninstall a filter
    question: How do I stop a block or transaction filter from polling?
  - id: newBlockFilter
    intent: Create a filter for new blocks
    question: How do I get notified of every new block on Arbitrum?
  - id: newFilter
    intent: Create a filter for logs
    question: How do I filter Arbitrum logs by address or topic?
  - id: newPendingTransactionFilter
    intent: Create a filter for pending transactions
    question: How do I get notified of pending transactions before they are mined?
  phrasing_ops: 5
  slug: chainstack-filter-handling-api
- baseURL: https://api.chainstack.com
  baseurl_source: declared
  description: The Gas Data API from Chainstack — 5 operation(s) for gas data.
  name: Chainstack Gas Data API
  phrasing_intents:
  - id: estimateGas
    intent: Estimate gas for a transaction
    question: How much gas will a transaction cost on Arbitrum?
  - id: getGasPrice
    intent: Get the current gas price
    question: What is the current gas price on Arbitrum?
  - id: maxPriorityFeePerGas
    intent: Get the maximum priority fee per gas
    question: What is the highest priority fee per gas I should pay?
  - id: blobBaseFee
    intent: Get the base fee for blobs
    question: What is the base fee for Arbitrum data blobs?
  - id: feeHistory
    intent: Get Arbitrum fee history
    question: What have gas prices been over the last few blocks?
  phrasing_ops: 5
  slug: chainstack-gas-data-api
- baseURL: https://api.chainstack.com
  baseurl_source: declared
  description: The General API from Chainstack — 520 operation(s) for general.
  name: Chainstack General API
  slug: chainstack-general-api
- baseURL: https://api.chainstack.com
  baseurl_source: declared
  description: The Logs And Events API from Chainstack — 3 operation(s) for logs and events.
  name: Chainstack Logs And Events API
  phrasing_intents:
  - id: getLogs
    intent: Get Arbitrum logs
    question: How do I fetch Arbitrum logs matching a contract filter?
  - id: newFilter
    intent: Create an Arbitrum log filter
    question: How do I create a filter to watch Arbitrum logs?
  - id: tempo-eth-getFilterLogs
    intent: Get logs from an existing filter
    question: How do I read the logs from a filter I already created?
  phrasing_ops: 3
  slug: chainstack-logs-and-events-api
- baseURL: https://api.chainstack.com
  baseurl_source: declared
  description: The Transaction Info API from Chainstack — 14 operation(s) for transaction info.
  name: Chainstack Transaction Info API
  phrasing_intents:
  - id: getTransactionByBlockHashAndIndex
    intent: Get a transaction by block hash and index
    question: How do I look up a transaction when I only know the block hash and its index?
  - id: getTransactionByBlockNumberAndIndex
    intent: Look up a transaction by block number and index
    question: Can I fetch an Arbitrum transaction using a block number and its position in that block?
  - id: getTransactionByHash
    intent: Get a transaction by its hash
    question: How do I look up a transaction when I already have its hash?
  - id: getTransactionReceipt
    intent: Get a transaction receipt
    question: How do I check whether a transaction was mined and what its status was?
  - id: simulateV1
    intent: Simulate a transaction call
    question: How do I simulate a transaction call before sending it?
  - id: getBlockReceipts
    intent: Get all receipts for a block
    question: How do I get every transaction receipt from a single block?
  - id: newPendingTransactionFilter
    intent: Watch pending transactions
    question: How do I set up a filter that notifies me of transactions waiting in the pending queue?
  - id: getRawTransactionByBlockHashAndIndex
    intent: Get a raw transaction by block hash and index
    question: How do I fetch the raw RLP-encoded transaction from a block hash and index?
  phrasing_ops: 14
  slug: chainstack-transaction-info-api
artifact_total: 202
asyncapis:
- description: AsyncAPI 2.6 specification for Chainstack's JSON-RPC WebSocket (WSS) subscription APIs. Chainstack-managed nodes expose a persistent WebSocket endpoint per node that accepts JSON-RPC 2.0 messages. Cli
  name: Chainstack RPC WebSocket APIs
  slug: chainstack-asyncapi
collections:
- collection_type: postman
  name: Chainstack Arbitrum Node Account Info API
  slug: postman-chainstack-account-info-api
- collection_type: postman
  name: Chainstack Arbitrum Node Account Info Accounts Info API
  slug: postman-chainstack-accounts-info-api
- collection_type: postman
  name: Chainstack Arbitrum Node Account Info Blocks Info API
  slug: postman-chainstack-blocks-info-api
- collection_type: postman
  name: Chainstack Arbitrum Node Account Info Chain Info API
  slug: postman-chainstack-chain-info-api
- collection_type: postman
  name: Chainstack Arbitrum Node Account Info Client Info API
  slug: postman-chainstack-client-info-api
- collection_type: postman
  name: Chainstack Arbitrum Node Account Info Configuration Info API
  slug: postman-chainstack-configuration-info-api
- collection_type: postman
  name: Chainstack Arbitrum Node Account Info Debug And Trace API
  slug: postman-chainstack-debug-and-trace-api
- collection_type: postman
  name: Chainstack Arbitrum Node Account Info Debug API
  slug: postman-chainstack-debug-api
- collection_type: postman
  name: Chainstack Arbitrum Node Account Info Deployment Options API
  slug: postman-chainstack-deployment-options-api
- collection_type: postman
  name: Chainstack Arbitrum Node Account Info Events API
  slug: postman-chainstack-events-api
- collection_type: postman
  name: Chainstack Arbitrum Node Account Info Execute Transactions API
  slug: postman-chainstack-execute-transactions-api
- collection_type: postman
  name: Chainstack Arbitrum Node Account Info faucet API
  slug: postman-chainstack-faucet-api
- collection_type: postman
  name: Chainstack Arbitrum Node Account Info Filter Handling API
  slug: postman-chainstack-filter-handling-api
- collection_type: postman
  name: Chainstack Arbitrum Node Account Info Gas Data API
  slug: postman-chainstack-gas-data-api
- collection_type: postman
  name: Chainstack Arbitrum Node Account Info General API
  slug: postman-chainstack-general-api
- collection_type: postman
  name: Chainstack Arbitrum Node Account Info History API
  slug: postman-chainstack-history-api
- collection_type: postman
  name: Chainstack Arbitrum Node Account Info Logs And Events API
  slug: postman-chainstack-logs-and-events-api
- collection_type: postman
  name: Chainstack Arbitrum Node Account Info Network API
  slug: postman-chainstack-network-api
- collection_type: postman
  name: Chainstack Arbitrum Account Info Node API
  slug: postman-chainstack-node-api
- collection_type: postman
  name: Chainstack Arbitrum Node Account Info Node V2 API
  slug: postman-chainstack-node-v2-api
- collection_type: postman
  name: Chainstack Arbitrum Node Account Info Organization API
  slug: postman-chainstack-organization-api
- collection_type: postman
  name: Chainstack Arbitrum Node Account Info Project API
  slug: postman-chainstack-project-api
- collection_type: postman
  name: Chainstack Arbitrum Node Account Info Project V2 API
  slug: postman-chainstack-project-v2-api
- collection_type: postman
  name: Chainstack Arbitrum Node Account Info State API
  slug: postman-chainstack-state-api
- collection_type: postman
  name: Chainstack Arbitrum Node Account Info Tempo Specific API
  slug: postman-chainstack-tempo-specific-api
- collection_type: postman
  name: Chainstack Arbitrum Node Account Info Transaction Info API
  slug: postman-chainstack-transaction-info-api
- collection_type: postman
  name: Chainstack Arbitrum Node Account Info Transactions Info API
  slug: postman-chainstack-transactions-info-api
- collection_type: postman
  name: Chainstack Arbitrum Node Account Info Txpool API
  slug: postman-chainstack-txpool-api
- collection_type: postman
  name: Chainstack Arbitrum Node Account Info V2 API
  slug: postman-chainstack-v2-api
- collection_type: postman
  name: Chainstack Arbitrum Node Account Info V3 API
  slug: postman-chainstack-v3-api
- collection_type: postman
  name: Chainstack Arbitrum Node Account Info Validatiors Info API
  slug: postman-chainstack-validatiors-info-api
- collection_type: postman
  name: Chainstack Arbitrum Node Account Info Zkevm Methods API
  slug: postman-chainstack-zkevm-methods-api
- collection_type: open
  name: Chainstack Arbitrum Node Account Info API
  slug: open-chainstack-account-info-api
- collection_type: open
  name: Chainstack Arbitrum Node Account Info Accounts Info API
  slug: open-chainstack-accounts-info-api
- collection_type: open
  name: Chainstack Arbitrum Node API
  slug: open-chainstack-arbitrum-node-api
- collection_type: open
  name: Chainstack Aurora Node API
  slug: open-chainstack-aurora-node-api
- collection_type: open
  name: Chainstack Avalanche Node API
  slug: open-chainstack-avalanche-node-api
- collection_type: open
  name: Chainstack Base Node API
  slug: open-chainstack-base-node-api
- collection_type: open
  name: Chainstack Bitcoin Node API
  slug: open-chainstack-bitcoin-node-api
- collection_type: open
  name: Chainstack Arbitrum Node Account Info Blocks Info API
  slug: open-chainstack-blocks-info-api
- collection_type: open
  name: Chainstack BNB Smart Chain Node API
  slug: open-chainstack-bnb-node-api
- collection_type: open
  name: Chainstack Arbitrum Node Account Info Chain Info API
  slug: open-chainstack-chain-info-api
- collection_type: open
  name: Chainstack Arbitrum Node Account Info Client Info API
  slug: open-chainstack-client-info-api
- collection_type: open
  name: Chainstack Arbitrum Node Account Info Configuration Info API
  slug: open-chainstack-configuration-info-api
- collection_type: open
  name: Chainstack Cronos Node API
  slug: open-chainstack-cronos-node-api
- collection_type: open
  name: Chainstack Arbitrum Node Account Info Debug And Trace API
  slug: open-chainstack-debug-and-trace-api
- collection_type: open
  name: Chainstack Arbitrum Node Account Info Debug API
  slug: open-chainstack-debug-api
- collection_type: open
  name: Chainstack Arbitrum Node Account Info Deployment Options API
  slug: open-chainstack-deployment-options-api
- collection_type: open
  name: Chainstack Ethereum Beacon Chain API
  slug: open-chainstack-ethereum-beacon-chain-api
- collection_type: open
  name: Chainstack Ethereum Node API
  slug: open-chainstack-ethereum-node-api
- collection_type: open
  name: Chainstack Arbitrum Node Account Info Events API
  slug: open-chainstack-events-api
- collection_type: open
  name: Chainstack Arbitrum Node Account Info Execute Transactions API
  slug: open-chainstack-execute-transactions-api
- collection_type: open
  name: Chainstack Fantom Node API
  slug: open-chainstack-fantom-node-api
- collection_type: open
  name: Chainstack Arbitrum Node Account Info faucet API
  slug: open-chainstack-faucet-api
- collection_type: open
  name: Chainstack Arbitrum Node Account Info Filter Handling API
  slug: open-chainstack-filter-handling-api
- collection_type: open
  name: Chainstack Arbitrum Node Account Info Gas Data API
  slug: open-chainstack-gas-data-api
- collection_type: open
  name: Chainstack Arbitrum Node Account Info General API
  slug: open-chainstack-general-api
- collection_type: open
  name: Chainstack Gnosis Node API
  slug: open-chainstack-gnosis-node-api
- collection_type: open
  name: Chainstack Arbitrum Node Account Info History API
  slug: open-chainstack-history-api
- collection_type: open
  name: Chainstack Hyperliquid Node API
  slug: open-chainstack-hyperliquid-node-api
- collection_type: open
  name: Chainstack Arbitrum Node Account Info Logs And Events API
  slug: open-chainstack-logs-and-events-api
- collection_type: open
  name: Chainstack Monad Node API
  slug: open-chainstack-monad-node-api
- collection_type: open
  name: Chainstack Arbitrum Node Account Info Network API
  slug: open-chainstack-network-api
- collection_type: open
  name: Chainstack Arbitrum Account Info Node API
  slug: open-chainstack-node-api
- collection_type: open
  name: Chainstack Arbitrum Node Account Info Node V2 API
  slug: open-chainstack-node-v2-api
- collection_type: open
  name: Chainstack Optimism Node API
  slug: open-chainstack-optimism-node-api
- collection_type: open
  name: Chainstack Arbitrum Node Account Info Organization API
  slug: open-chainstack-organization-api
- collection_type: open
  name: Chainstack Plasma Node API
  slug: open-chainstack-plasma-node-api
- collection_type: open
  name: 💙 CHAINSTACK PLATFORM API
  slug: open-chainstack-platform-api
- collection_type: open
  name: Chainstack Polygon Node API
  slug: open-chainstack-polygon-node-api
- collection_type: open
  name: Chainstack Polygon zkEVM Node API
  slug: open-chainstack-polygon-zkevm-node-api
- collection_type: open
  name: Chainstack Arbitrum Node Account Info Project API
  slug: open-chainstack-project-api
- collection_type: open
  name: Chainstack Arbitrum Node Account Info Project V2 API
  slug: open-chainstack-project-v2-api
- collection_type: open
  name: Chainstack Ronin Node API
  slug: open-chainstack-ronin-node-api
- collection_type: open
  name: Chainstack Solana Node API
  slug: open-chainstack-solana-node-api
- collection_type: open
  name: Chainstack Starknet Node API
  slug: open-chainstack-starknet-node-api
- collection_type: open
  name: Chainstack Arbitrum Node Account Info State API
  slug: open-chainstack-state-api
- collection_type: open
  name: Chainstack Tempo Node API
  slug: open-chainstack-tempo-node-api
- collection_type: open
  name: Chainstack Arbitrum Node Account Info Tempo Specific API
  slug: open-chainstack-tempo-specific-api
- collection_type: open
  name: Chainstack TON Node API
  slug: open-chainstack-ton-node-api
- collection_type: open
  name: Chainstack Arbitrum Node Account Info Transaction Info API
  slug: open-chainstack-transaction-info-api
- collection_type: open
  name: Chainstack Arbitrum Node Account Info Transactions Info API
  slug: open-chainstack-transactions-info-api
- collection_type: open
  name: Chainstack TRON Node API
  slug: open-chainstack-tron-node-api
- collection_type: open
  name: Chainstack Arbitrum Node Account Info Txpool API
  slug: open-chainstack-txpool-api
- collection_type: open
  name: Chainstack Arbitrum Node Account Info V2 API
  slug: open-chainstack-v2-api
- collection_type: open
  name: Chainstack Arbitrum Node Account Info V3 API
  slug: open-chainstack-v3-api
- collection_type: open
  name: Chainstack Arbitrum Node Account Info Validatiors Info API
  slug: open-chainstack-validatiors-info-api
- collection_type: open
  name: Chainstack Arbitrum Node Account Info Zkevm Methods API
  slug: open-chainstack-zkevm-methods-api
- collection_type: open
  name: Chainstack zkSync Era Node API
  slug: open-chainstack-zksync-node-api
common:
- group: agent
  href: https://artifacts.apis.io/chainstack/mcp/chainstack-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chainstack-mcp.yml
- group: start
  title: ''
  type: SignUp
  url: https://console.chainstack.com/sign-up
- group: operate
  href: https://artifacts.apis.io/chainstack/rate-limits/chainstack-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chainstack-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/chainstack/rules/chainstack-rules.yml
  title: ''
  type: Spectral
  url: rules/chainstack-rules.yml
- group: design
  href: https://artifacts.apis.io/chainstack/rules/chainstack-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/chainstack-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/chainstack/rules/chainstack-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/chainstack-asyncapi-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/chainstack/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/chainstack/data-model/chainstack-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chainstack-data-model.yml
- group: design
  href: https://artifacts.apis.io/chainstack/errors/chainstack-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chainstack-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chainstack/conformance/chainstack-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chainstack-conformance.yml
- group: other
  href: https://artifacts.apis.io/chainstack/overlays/chainstack-account-info-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chainstack-account-info-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/chainstack/llms/chainstack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chainstack-llms.txt
- group: other
  href: https://artifacts.apis.io/chainstack/a2a/chainstack-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/chainstack-a2a.yml
- group: auth
  href: https://artifacts.apis.io/chainstack/well-known/chainstack-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chainstack-security.txt
- group: agent
  href: https://artifacts.apis.io/chainstack/well-known/chainstack-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chainstack-well-known.yml
- group: other
  href: https://artifacts.apis.io/chainstack/hosts/chainstack-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chainstack-hosts.yml
- group: build
  href: https://artifacts.apis.io/chainstack/integrations/chainstack-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/chainstack-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/chainstack/vendors/chainstack-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chainstack-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chainstacklabs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.chainstack.com/reference/gettransaction
- group: commercial
  href: https://artifacts.apis.io/chainstack/plans/chainstack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chainstack-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/chainstack/capabilities/chainstack-capability-edges.yml
  title: Chainstack Business Capability Map
  type: CapabilityMap
  url: capabilities/chainstack-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/chainstack/overview
- group: agent
  href: https://artifacts.apis.io/chainstack/agentic-access/chainstack-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chainstack-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/chainstack/security/chainstack-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chainstack-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chainstack/security/chainstack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chainstack-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/chainstack/authentication/chainstack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chainstack-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chainstack/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/chainstackhq
- group: build
  title: ''
  type: Github
  url: https://github.com/chainstack
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/Cymtg2f7pX
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Chainstack
- group: company
  title: Chainstack
  type: Website
  url: https://chainstack.com
- group: start
  title: Chainstack Developer Portal
  type: Portal
  url: https://docs.chainstack.com
- group: docs
  title: Platform API Reference
  type: Documentation
  url: https://docs.chainstack.com/reference/platform-api-getting-started
- group: docs
  title: RPC API Reference
  type: Documentation
  url: https://docs.chainstack.com/reference/getting-started
- group: operate
  title: Limits and Quotas
  type: RateLimits
  url: https://docs.chainstack.com/docs/about-limits
- group: docs
  title: Billing and Compute Units
  type: Documentation
  url: https://docs.chainstack.com/docs/about-billing
- group: docs
  title: Pricing Documentation
  type: Documentation
  url: https://docs.chainstack.com/docs/pricing
- group: commercial
  title: Chainstack Pricing
  type: Pricing
  url: https://chainstack.com/pricing/
- group: other
  title: Chainstack Faucet
  type: Faucet
  url: https://faucet.chainstack.com/
- group: operate
  title: Chainstack Support
  type: Support
  url: https://support.chainstack.com
- group: other
  title: Chainstack Ideas
  type: Feedback
  url: https://ideas.chainstack.com/
- group: company
  title: Chainstack Blog
  type: Blog
  url: https://chainstack.com/blog/
- group: operate
  title: Chainstack Changelog
  type: ChangeLog
  url: https://chainstack.com/changelog/
- group: operate
  title: Chainstack Status
  type: StatusPage
  url: https://chainstack.status.io
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://chainstack.com/terms-of-service/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://chainstack.com/privacy-policy/
- group: auth
  title: Security
  type: Security
  url: https://chainstack.com/security/
- group: other
  title: Chainstack Developer Portal (Source)
  type: Source
  url: https://github.com/chainstack/dev-portal
- group: other
  title: Chainstack Erigon Fork
  type: Source
  url: https://github.com/chainstack/erigon
- group: other
  title: Chainstack BSC Erigon
  type: Source
  url: https://github.com/chainstack/bsc-erigon
- group: other
  title: Chainstack Optimism Erigon
  type: Source
  url: https://github.com/chainstack/op-erigon
- group: build
  title: Solana Prometheus Exporter
  type: Tools
  url: https://github.com/chainstack/solana-exporter
- group: build
  title: Solana RPC Ruby Client
  type: SDKs
  url: https://github.com/chainstack/solana-rpc-ruby
- group: build
  title: MultiChain Python CLI Wrapper
  type: SDKs
  url: https://github.com/chainstack/multichaincli
- group: build
  title: Bitcoin Python JSON-RPC Wrapper
  type: SDKs
  url: https://github.com/chainstack/bitcoincli
- group: build
  title: web3.py Quorum Extension
  type: SDKs
  url: https://github.com/chainstack/web3quorum
- group: build
  title: Terraform Module for RKE2 on OpenStack
  type: Tools
  url: https://github.com/chainstack/terraform-openstack-rke2
- group: other
  title: Global Nodes Product
  type: Product
  url: https://chainstack.com/products/global-nodes/
- group: other
  title: Dedicated Nodes Product
  type: Product
  url: https://chainstack.com/products/dedicated-nodes/
- group: other
  title: Unlimited Nodes Product
  type: Product
  url: https://chainstack.com/products/unlimited-nodes/
- group: other
  title: Trader Nodes Product
  type: Product
  url: https://chainstack.com/products/trader-nodes/
- group: other
  title: Yellowstone gRPC for Solana
  type: Product
  url: https://chainstack.com/products/yellowstone-grpc/
- group: docs
  title: Supported Protocols
  type: Documentation
  url: https://chainstack.com/build-better/
- group: design
  href: https://artifacts.apis.io/chainstack/vocabulary/chainstack-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chainstack-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/chainstack/rules/chainstack-rules.yml
  title: ''
  type: SpectralRules
  url: rules/chainstack-rules.yml
- group: commercial
  href: https://artifacts.apis.io/chainstack/finops/chainstack-finops.yml
  title: ''
  type: FinOps
  url: finops/chainstack-finops.yml
description: Chainstack is a managed multi-chain RPC and node infrastructure platform supporting 70+ blockchain protocols including Ethereum, Solana, Bitcoin, BNB Smart Chain, Polygon, Arbitrum, Optimism, Base, Avalanche, TON, TRON, Starknet, zkSync Era, Hyperliquid, Monad, and many more. The platform exposes a REST Platform API for organization, project, network, and node lifecycle management, JSON-RPC endpoints for every supported chain, a Faucet API for testnet funding, real- time Solana streaming via Yellowstone gRPC, low-latency Trader Nodes via bloXroute, archive data with debug and trace namespaces, MEV protection, Flashblocks preconfirmations, and a Chainstack MCP server for AI agents.
finops:
- has_sources: true
  method: derived
  name: Chainstack Finops
  primary_unit: support plan
  service_category: ''
  slug: chainstack-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chainstack.png
json_schemas:
- name: AccessToken
  property_count: 1
  slug: chainstack-access-token
- name: FaucetGoerliRequest
  property_count: 1
  slug: chainstack-faucet-goerli-request
- name: FaucetGoerliResponse
  property_count: 2
  slug: chainstack-faucet-goerli-response
- name: FaucetSepoliaRequest
  property_count: 1
  slug: chainstack-faucet-sepolia-request
- name: FaucetSepoliaResponse
  property_count: 2
  slug: chainstack-faucet-sepolia-response
- name: JsonRpcRequestForBytecodeByHash
  property_count: 4
  slug: chainstack-json-rpc-request-for-bytecode-by-hash
- name: JsonRpcRequestForTransactionDetails
  property_count: 4
  slug: chainstack-json-rpc-request-for-transaction-details
- name: JsonRpcRequestGasL1ToL2
  property_count: 4
  slug: chainstack-json-rpc-request-gas-l1-to-l2
- name: JsonRpcRequest
  property_count: 4
  slug: chainstack-json-rpc-request
- name: JsonRpcResponseForL1BatchDetails
  property_count: 3
  slug: chainstack-json-rpc-response-for-l1-batch-details
- name: JsonRpcResponseForL2ToL1LogProof
  property_count: 3
  slug: chainstack-json-rpc-response-for-l2-to-l1-log-proof
- name: ChainstackJsonRpcEnvelope
  property_count: 0
  slug: chainstack-jsonrpc-envelope
- name: ChainstackNode
  property_count: 11
  slug: chainstack-node
jsonld:
- class_count: 0
  name: Chainstack Context
  property_count: 8
  slug: chainstack-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.chainstack.com.
  name: Chainstack MCP Server
  slug: chainstack-mcp-yml
modified: '2026-05-29'
name: Chainstack
nav: Providers
network: true
overview: 'Chainstack publishes 26 API contracts, indexed on the [APIs.io](https://apis.io/) network as 85 APIs, including Faucet API, Account Info API, Configuration Info API, and 82 more. Tagged areas include Blockchain, Multi-Chain, RPC, Node Infrastructure, and Web3.


  The Chainstack catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Chainstack''s developer surface includes signup flow, API reference, authentication, GitHub presence, YouTube channel, developer portal, documentation, and 61 more developer resources.'
plans:
- name: Chainstack Plans Pricing
  plan_count: 15
  slug: chainstack-plans-pricing
- name: Chainstack Price Estimates
  plan_count: 0
  slug: chainstack-price-estimates
random_paper: 9
rate_limits:
- limit_count: 10
  name: Chainstack Rate Limits
  slug: chainstack-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Chainstack — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 6
  slug: chainstack-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Chainstack — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: chainstack-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Chainstack API Rules
  rule_count: 7
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 5
  slug: chainstack-rules
score:
  band: strong
  composite: 61.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.34
  coverage:
    artifact_dirs: 38
    catalog_earned: 73.0
    catalog_earned_first_party: 12.0
    catalog_gap: 42.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 60.9
    developer_ergonomics: 63.4
    discoverability: 76.7
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 7.1
      total: 85
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/chainstack/chainstack-2026-06-20T174203.png
security:
- kind: authentication
  name: Chainstack Authentication
  slug: chainstack-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Chainstack Domain Security
  slug: chainstack-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Chainstack Vulnerability Disclosure
  slug: chainstack-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: chainstack-transaction-info
  slug: chainstack-transaction-info
  url: https://artifacts.apis.io/chainstack/skills/chainstack-transaction-info.md
slug: chainstack
tags:
- Blockchain
- Multi-Chain
- RPC
- Node Infrastructure
- Web3
- Cryptocurrency
- Ethereum
- Solana
- Bitcoin
- DeFi
- MEV
- Trader Node
- Archive Data
- MCP
- AI Agents
- Real-Time
website: https://chainstack.com
---
