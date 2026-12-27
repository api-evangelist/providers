---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 26.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  description: 'The public Substrate JSON-RPC 2.0 interface to the Kusama relay chain. Probed live on 2026-07-19: 130 methods are advertised by rpc_methods, spanning chain (blocks/headers), state (storage, metadata, '
  name: Kusama JSON-RPC API
  slug: json-rpc
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  description: The accounts API from Kusama — 11 operation(s) for accounts.
  name: Kusama Accounts API
  phrasing_intents:
  - id: getAssetBalances
    intent: Get an account's asset balances
    question: What balances does an account hold in its parachain assets?
  - id: getAssetApprovals
    intent: Get an account's asset approval
    question: Has an account approved a delegate to spend its assets?
  - id: getAccountBalanceInfo
    intent: Get an account's balance
    question: What is the balance of an account on a parachain?
  - id: accountConvert
    intent: Convert an account ID to an SS58 address
    question: How do I turn an account ID into an SS58 address?
  - id: getPoolAssetBalances
    intent: Get an account's pool asset balances
    question: What pool asset balances does an account hold?
  - id: getPoolAssetApprovals
    intent: Get an account's pool asset approval
    question: Has an account approved a delegate to spend its pool assets?
  - id: getForeignAssetBalances
    intent: Get an account's foreign asset balances
    question: What balances does an account hold in foreign assets?
  - id: getProxyInfo
    intent: Get proxy account information
    question: Which accounts does a proxy account delegate to and how much is held in deposits?
  phrasing_ops: 11
  slug: kusama-accounts-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  conformant_ops: 0
  description: Asset Hub Migration information
  name: Kusama Ahm API
  phrasing_intents:
  - id: getAhmInfo
    intent: Get Asset Hub Migration block numbers
    question: When does the Asset Hub Migration start and end on the relay chain?
  phrasing_ops: 1
  slug: kusama-ahm-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  conformant_ops: 1
  description: The blocks API from Kusama — 8 operation(s) for blocks.
  name: Kusama Blocks API
  phrasing_intents:
  - id: getBlock
    intent: Get a range of blocks by height
    question: How do I fetch all blocks between two relay chain heights?
  - id: getBlockById
    intent: Get a block by height or hash
    question: Can I fetch a block using its hash instead of its height?
  - id: getBlockHeaderById
    intent: Get a block's header by height or hash
    question: What does a block header contain, and can I fetch it by hash?
  - id: getExtrinsicByTimepoint
    intent: Get one extrinsic from a block
    question: How do I read a single extrinsic from a block by its index?
  - id: getHeadBlock
    intent: Get the most recently finalized block
    question: What is the latest finalized block on the chain?
  - id: getLatestBlockHeader
    intent: Get the header of the latest finalized block
    question: What is the hash and height of the latest finalized block header?
  - id: getBlockRawExtrinsics
    intent: Get a block's header and extrinsics as hex
    question: Can I get a block's extrinsics as raw hex bytes?
  - id: getBlockParaInclusions
    intent: Get parachain inclusion events for a relay block
    question: Which parachain blocks were included in a relay chain block?
  phrasing_ops: 8
  slug: kusama-blocks-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  description: The contracts API from Kusama — 1 operation(s) for contracts.
  name: Kusama Contracts API
  phrasing_intents:
  - id: callContractQuery
    intent: Query an Ink contract's state
    question: How do I read a contract's state without sending a transaction?
  phrasing_ops: 1
  slug: kusama-contracts-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  description: The coretime API from Kusama — 6 operation(s) for coretime.
  name: Kusama Coretime API
  phrasing_intents:
  - id: getCoretimeLeases
    intent: List coretime leases
    question: Which coretime leases are currently registered?
  - id: getCoretimeRegions
    intent: List coretime regions
    question: What regions are registered on coretime?
  - id: getCoretimeRenewals
    intent: List coretime renewals
    question: Which coretime renewals are pending?
  - id: getCoretimeReservations
    intent: List coretime reservations
    question: Which coretime reservations exist?
  - id: getCoretimeInfo
    intent: Get coretime information
    question: What is the coretime information on the chain?
  - id: getCoretimeCores
    intent: Get coretime core information
    question: How many cores does coretime have?
  phrasing_ops: 6
  slug: kusama-coretime-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  conformant_ops: 2
  description: node connected to sidecar
  name: Kusama Node API
  phrasing_intents:
  - id: getNodeNetworking
    intent: Get the node's P2P network activity
    question: How active is my node in the peer-to-peer network?
  - id: getNodeTransactionPool
    intent: List pending extrinsics on the node
    question: Which extrinsics are waiting to be included in a block?
  - id: getNodeVersion
    intent: Get the node's implementation version
    question: Which version of the node software is running?
  phrasing_ops: 3
  slug: kusama-node-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  conformant_ops: 1
  description: pallets employed in the runtime
  name: Kusama Pallets API
  phrasing_intents:
  - id: getAssetById
    intent: Get an asset's details and metadata
    question: How do I look up the details and metadata of an asset?
  - id: getPalletsAssetConversionLiquidityPools
    intent: List existing liquidity pools
    question: Which liquidity pools exist for asset conversion?
  - id: getPalletsAssetConversionNextAvailableId
    intent: Get the next liquidity pool ID
    question: What pool ID is next available for a new liquidity pool?
  - id: getForeignAssets
    intent: List foreign assets
    question: Which foreign assets exist on the chain?
  - id: getNominationPoolInfo
    intent: Get nomination pool counters and limits
    question: What counters and limits apply to nomination pools?
  - id: getNominationPoolById
    intent: Get a nomination pool's details
    question: How do I read the bonded and reward pools of one nomination pool?
  - id: getPalletOnGoingReferenda
    intent: List on-going referenda
    question: Which referenda are still ongoing?
  - id: getPalletsByPalletIdConsts
    intent: List constants of a pallet
    question: What constants does a pallet define?
  phrasing_ops: 20
  slug: kusama-pallets-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  conformant_ops: 4
  description: The paras API from Kusama — 9 operation(s) for paras.
  name: Kusama Paras API
  phrasing_intents:
  - id: getParas
    intent: List parachains and parathreads with lifecycle info
    question: Which parachains and parathreads are registered on Kusama?
  - id: getParasLeasesCurrent
    intent: Get the current lease period overview
    question: Who holds leases on parachains right now?
  - id: getParasAuctionsCurrent
    intent: Get the status of the current auction
    question: Is there an auction running right now?
  - id: getParasCrowdloans
    intent: List parachains with crowdloans
    question: Which parachains have crowdloans?
  - id: getParasByParaIdCrowdloanInfo
    intent: Get a parachain's crowdloan fund info
    question: What fund info and lease periods does a parachain's crowdloan cover?
  - id: getParasByParaIdLeaseInfo
    intent: Get a parachain's lease and lifecycle info
    question: Which leases does a parachain hold and what stage is it in?
  - id: getParasHeadIncludedCandidates
    intent: Get headers of parachains included in the relay chain
    question: Which parachains have been included in the relay chain?
  - id: getParasHeadBackedCandidates
    intent: Get headers of parachains backed by validators
    question: Which parachains have validators backing them?
  phrasing_ops: 9
  slug: kusama-paras-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  description: The rc accounts API from Kusama — 5 operation(s) for rc accounts.
  name: Kusama rc accounts API
  phrasing_intents:
  - id: getRcAccountBalanceInfo
    intent: Get an account's relay chain balance
    question: How much DOT does a Kusama account hold on the relay chain?
  - id: getRcAccountProxyInfo
    intent: Get an account's proxy settings
    question: Which accounts does an account proxy for on Kusama?
  - id: getRcAccountVestingInfo
    intent: Get an account's vesting schedule
    question: How much of an account's funds are locked up in vesting?
  - id: getRcAccountStakingInfo
    intent: Get a stash account's staking activity
    question: Is a stash account a validator or nominator on Kusama?
  - id: getRcAccountStakingPayouts
    intent: Get a stash account's relay chain payouts
    question: How much staking reward did a stash account earn on the Kusama relay chain?
  phrasing_ops: 5
  slug: kusama-rc-accounts-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  description: relay chain specific endpoints for asset hub
  name: Kusama Rc API
  phrasing_intents:
  - id: getRcBlockHeadTraces
    intent: Get the latest relay chain block traces
    question: What did the latest relay chain block trace?
  - id: getRcBlockTraces
    intent: Get a relay chain block's traces
    question: Can I get the trace of a relay chain block by its hash?
  - id: getRcBlockHeadTraceOperations
    intent: Get the latest relay chain block's trace operations
    question: Which operations were traced in the latest block?
  - id: getRcBlockTraceOperations
    intent: Get a relay chain block's trace operations
    question: Can I get trace operations for a block by its height?
  phrasing_ops: 4
  slug: kusama-rc-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  description: The rc blocks API from Kusama — 8 operation(s) for rc blocks.
  name: Kusama rc blocks API
  phrasing_intents:
  - id: getRcBlocks
    intent: Get a range of relay chain blocks
    question: Can I fetch many relay chain blocks by height in one request?
  - id: getRcBlock
    intent: Get a relay chain block by height or hash
    question: How do I fetch a single relay chain block by its height?
  - id: getRcBlockHeader
    intent: Get a relay chain block's header
    question: Where do I get just the header of a relay chain block?
  - id: getRcBlockExtrinsic
    intent: Get one extrinsic from a relay chain block
    question: How do I read a single extrinsic from a relay chain block?
  - id: getRcBlockHead
    intent: Get the latest relay chain block
    question: What is the most recent relay chain block?
  - id: getRcBlockHeadHeader
    intent: Get the latest relay chain block header
    question: What does the most recent relay chain block header look like?
  - id: getRcBlockRawExtrinsics
    intent: Get raw extrinsics of a relay chain block
    question: How do I get the raw encoded extrinsics of a relay chain block?
  - id: getRcBlockParaInclusions
    intent: Get parachain inclusion info for a relay chain block
    question: Which parachains were included in a relay chain block?
  phrasing_ops: 8
  slug: kusama-rc-blocks-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  description: The rc node API from Kusama — 3 operation(s) for rc node.
  name: Kusama rc node API
  phrasing_intents:
  - id: getRcNodeNetworking
    intent: Get relay chain node network info
    question: What network info does the relay chain node report?
  - id: getRcNodeTransactionPool
    intent: List relay chain pending extrinsics
    question: Which extrinsics are pending on the relay chain?
  - id: getRcNodeVersion
    intent: Get relay chain node version
    question: Which version is the relay chain node running?
  phrasing_ops: 3
  slug: kusama-rc-node-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  description: The rc pallets API from Kusama — 13 operation(s) for rc pallets.
  name: Kusama rc pallets API
  phrasing_intents:
  - id: getRcPalletsOnGoingReferenda
    intent: List ongoing relay chain referenda
    question: Which referenda are currently active on the Kusama relay chain?
  - id: getRcPalletsConsts
    intent: List a relay chain pallet's constants
    question: What constants does a relay chain pallet expose?
  - id: getRcPalletsConstsItem
    intent: Get one relay chain pallet constant
    question: What is the value of a specific constant in a relay chain pallet?
  - id: getRcPalletsDispatchables
    intent: List a relay chain pallet's dispatchables
    question: Which extrinsics can I call on a relay chain pallet?
  - id: getRcPalletsDispatchablesItem
    intent: Get one relay chain pallet dispatchable
    question: What does a specific relay chain pallet dispatchable take as arguments?
  - id: getRcPalletsErrors
    intent: List a relay chain pallet's errors
    question: What error codes can a relay chain pallet throw?
  - id: getRcPalletsErrorsItem
    intent: Get one relay chain pallet error
    question: What does a specific relay chain pallet error mean?
  - id: getRcPalletsEvents
    intent: List a relay chain pallet's events
    question: Which events does a relay chain pallet emit?
  phrasing_ops: 13
  slug: kusama-rc-pallets-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  description: The rc runtime API from Kusama — 5 operation(s) for rc runtime.
  name: Kusama rc runtime API
  phrasing_intents:
  - id: getRcRuntimeSpec
    intent: Get the relay chain runtime version
    question: Which runtime version is the relay chain running?
  - id: getRcRuntimeMetadata
    intent: Get the relay chain runtime metadata
    question: What does the relay chain runtime metadata look like?
  - id: getRcRuntimeMetadataVersions
    intent: List available relay chain metadata versions
    question: Which metadata versions are available for the relay chain?
  - id: getRcRuntimeMetadataByMetadataVersion
    intent: Get relay chain runtime metadata at a version
    question: What runtime metadata is available at a specific Kusama metadata version?
  - id: getRcRuntimeCode
    intent: Get the relay chain Wasm runtime code
    question: Where do I get the Wasm blob of the relay chain runtime?
  phrasing_ops: 5
  slug: kusama-rc-runtime-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  description: The rc staking API from Kusama — 4 operation(s) for rc staking.
  name: Kusama rc staking API
  phrasing_intents:
  - id: getRcAccountStakingInfo
    intent: Get a stash account's staking activity on Kusama
    question: How much has a stash account earned in Kusama staking rewards?
  - id: getRcAccountStakingPayouts
    intent: Get a stash account's Kusama staking payouts
    question: Which eras has a stash account been paid for on Kusama?
  - id: getRcStakingProgress
    intent: Get progress on Kusama staking
    question: How far along is Kusama staking progress toward the next era?
  - id: getRcStakingValidators
    intent: List Kusama validators
    question: Who are the active and waiting validators on Kusama?
  phrasing_ops: 4
  slug: kusama-rc-staking-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  description: The rc transaction API from Kusama — 5 operation(s) for rc transaction.
  name: Kusama rc transaction API
  phrasing_intents:
  - id: submitRcTransaction
    intent: Submit a relay chain transaction
    question: How do I send a signed extrinsic to the Kusama relay chain?
  - id: dryrunRcTransaction
    intent: Dry run a relay chain transaction
    question: Can I simulate a relay chain transaction without it being executed?
  - id: feeEstimateRcTransaction
    intent: Estimate the fee of a relay chain transaction
    question: How much will a relay chain transaction cost me?
  - id: getRcTransactionMaterial
    intent: Get relay chain transaction construction material
    question: What do I need to sign a relay chain transaction offline?
  - id: getRcTransactionMaterialwithVersionedMetadata
    intent: Get relay chain material for a metadata version
    question: Can I fetch relay chain construction material for a specific metadata version?
  phrasing_ops: 5
  slug: kusama-rc-transaction-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  conformant_ops: 3
  description: The runtime API from Kusama — 5 operation(s) for runtime.
  name: Kusama Runtime API
  phrasing_intents:
  - id: getRuntimeMetadata
    intent: Get the runtime metadata as JSON
    question: What does the runtime metadata look like in decoded JSON form?
  - id: getRuntimeMetadataByMetadataVersion
    intent: Get a specific version of runtime metadata
    question: How do I fetch a particular version of the runtime metadata?
  - id: getRuntimeMetadataVersions
    intent: List available runtime metadata versions
    question: Which versions of runtime metadata are available?
  - id: getRuntimeCode
    intent: Get the runtime Wasm blob
    question: Where do I download the runtime Wasm blob?
  - id: getRuntimeSpec
    intent: Get version information of the runtime
    question: What version and chain information does the runtime report?
  phrasing_ops: 5
  slug: kusama-runtime-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  description: The staking API from Kusama — 4 operation(s) for staking.
  name: Kusama Staking API
  phrasing_intents:
  - id: getStakingSummaryByAccountId
    intent: Get a stash account's staking activity
    question: How much has a stash account earned in staking rewards?
  - id: getStakingPayoutsByAccountId
    intent: Get a stash account's staking payouts
    question: Which eras has a stash account been paid for?
  - id: getStakingProgress
    intent: Get progress on the staking system
    question: How far along is the staking system's progress?
  - id: getStakingValidators
    intent: List active and waiting validators
    question: Who are the active validators on this chain?
  phrasing_ops: 4
  slug: kusama-staking-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  description: The trace API from Kusama — 4 operation(s) for trace.
  name: Kusama Trace API
  phrasing_intents:
  - id: getExperimentalBlocksHeadTraces
    intent: Get traces of the latest finalized block
    question: Can I see the spans and events from the most recently finalized block?
  - id: getExperimentalBlocksByBlockIdTraces
    intent: Get traces for a specific block
    question: How do I get the spans and events for a particular block?
  - id: getExperimentalBlocksHeadTracesOperations
    intent: Get balance operations of the latest block
    question: Which balance operations changed in the most recently finalized block?
  - id: getExperimentalBlocksByBlockIdTracesOperations
    intent: Get balance operations for a specific block
    question: What balance operations happened in a given block?
  phrasing_ops: 4
  slug: kusama-trace-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  conformant_ops: 1
  description: The transaction API from Kusama — 6 operation(s) for transaction.
  name: Kusama Transaction API
  phrasing_intents:
  - id: submitTransaction
    intent: Submit a signed transaction to the node
    question: How do I send a signed transaction to the Kusama node?
  - id: dryrunTransaction
    intent: Dry run a transaction without submitting it
    question: Can I simulate a transaction before sending it to catch errors?
  - id: feeEstimateTransaction
    intent: Estimate the fee for a transaction
    question: What will a transaction cost me before I send it?
  - id: getTransactionMaterial
    intent: Get materials to build a transaction offline
    question: What do I need to sign a transaction offline?
  - id: getTransactionMaterialwithVersionedMetadata
    intent: Get materials to sign transactions offline
    question: What do I need to build and sign a transaction without an online connection?
  - id: getTransactionMetadataBlob
    intent: Get the metadata blob for an offline signer
    question: How does an offline signer decode what I'm signing?
  phrasing_ops: 6
  slug: kusama-transaction-api
artifact_total: 52
asyncapis:
- description: The event/streaming surface of the Kusama relay chain, served over WebSocket at wss://kusama-rpc.polkadot.io. Kusama publishes no webhooks — there is no vendor to register a callback URL with. Push de
  name: Kusama JSON-RPC Subscription API
  slug: kusama-jsonrpc-asyncapi
collections:
- collection_type: open
  name: Substrate API Sidecar accounts API
  slug: open-kusama-accounts-api
- collection_type: open
  name: Substrate API Sidecar accounts ahm API
  slug: open-kusama-ahm-api
- collection_type: open
  name: Substrate API Sidecar accounts blocks API
  slug: open-kusama-blocks-api
- collection_type: open
  name: Substrate API Sidecar accounts contracts API
  slug: open-kusama-contracts-api
- collection_type: open
  name: Substrate API Sidecar accounts coretime API
  slug: open-kusama-coretime-api
- collection_type: open
  name: Substrate API Sidecar accounts node API
  slug: open-kusama-node-api
- collection_type: open
  name: Substrate API Sidecar accounts pallets API
  slug: open-kusama-pallets-api
- collection_type: open
  name: Substrate API Sidecar accounts paras API
  slug: open-kusama-paras-api
- collection_type: open
  name: Substrate API Sidecar accounts rc accounts API
  slug: open-kusama-rc-accounts-api
- collection_type: open
  name: Substrate API Sidecar accounts rc API
  slug: open-kusama-rc-api
- collection_type: open
  name: Substrate API Sidecar accounts rc blocks API
  slug: open-kusama-rc-blocks-api
- collection_type: open
  name: Substrate API Sidecar accounts rc node API
  slug: open-kusama-rc-node-api
- collection_type: open
  name: Substrate API Sidecar accounts rc pallets API
  slug: open-kusama-rc-pallets-api
- collection_type: open
  name: Substrate API Sidecar accounts rc runtime API
  slug: open-kusama-rc-runtime-api
- collection_type: open
  name: Substrate API Sidecar accounts rc staking API
  slug: open-kusama-rc-staking-api
- collection_type: open
  name: Substrate API Sidecar accounts rc transaction API
  slug: open-kusama-rc-transaction-api
- collection_type: open
  name: Substrate API Sidecar accounts runtime API
  slug: open-kusama-runtime-api
- collection_type: open
  name: Substrate API Sidecar accounts staking API
  slug: open-kusama-staking-api
- collection_type: open
  name: Substrate API Sidecar accounts trace API
  slug: open-kusama-trace-api
- collection_type: open
  name: Substrate API Sidecar accounts transaction API
  slug: open-kusama-transaction-api
common:
- group: other
  href: https://artifacts.apis.io/kusama/overlays/kusama-sidecar-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kusama-sidecar-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://kusama.network/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.polkadot.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.polkadot.com/chain-interactions/
- group: docs
  title: ''
  type: APIReference
  url: https://paritytech.github.io/json-rpc-interface-spec/
- group: start
  title: ''
  type: GettingStarted
  url: https://wiki.polkadot.com/kusama/kusama-getting-started/
- group: operate
  title: ''
  type: Support
  url: https://docs.polkadot.com/get-support/
- group: operate
  title: ''
  type: Community
  url: https://forum.polkadot.network/tag/kusama
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paritytech
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kusama.network/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kusama.network/privacy
- group: build
  href: https://artifacts.apis.io/kusama/packages/kusama-packages.yml
  title: ''
  type: Packages
  url: packages/kusama-packages.yml
- group: build
  href: https://artifacts.apis.io/kusama/packages/kusama-packages.yml
  title: ''
  type: SDKs
  url: packages/kusama-packages.yml
- group: build
  href: https://artifacts.apis.io/kusama/cli/kusama-cli.yml
  title: ''
  type: CLI
  url: cli/kusama-cli.yml
- group: agent
  href: https://artifacts.apis.io/kusama/mcp/kusama-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/kusama-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kusama/llms/kusama-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kusama-llms.txt
- group: agent
  href: https://artifacts.apis.io/kusama/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/kusama/well-known/kusama-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kusama-well-known.yml
- group: auth
  href: https://artifacts.apis.io/kusama/authentication/kusama-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kusama-authentication.yml
- group: design
  href: https://artifacts.apis.io/kusama/conventions/kusama-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kusama-conventions.yml
- group: design
  href: https://artifacts.apis.io/kusama/conventions/kusama-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kusama-conventions.yml
- group: design
  href: https://artifacts.apis.io/kusama/conformance/kusama-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kusama-conformance.yml
- group: design
  href: https://artifacts.apis.io/kusama/lifecycle/kusama-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kusama-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/kusama/lifecycle/kusama-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/kusama-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/kusama/changelog/kusama-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kusama-changelog.yml
- group: start
  href: https://artifacts.apis.io/kusama/sandbox/kusama-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/kusama-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/kusama/security/kusama-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kusama-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kusama/security/kusama-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kusama-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kusama/security/kusama-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/kusama-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/kusama/asyncapi/kusama-jsonrpc-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/kusama-jsonrpc-asyncapi.yml
- group: commercial
  href: https://artifacts.apis.io/kusama/terms/kusama-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kusama-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/kusama/data-license/kusama-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kusama-data-license.yml
created: '2026-07-17'
description: 'Kusama is the permissionless, unaudited canary network of the Polkadot ecosystem, running the same Polkadot SDK (Substrate/FRAME) runtime as Polkadot but with faster governance, lower barriers to entry, and real economic conditions — it is where runtime upgrades, parachain/coretime mechanics, and governance changes ship first before reaching Polkadot. Its developer surface is a chain interface rather than a hosted SaaS API: a public Substrate JSON-RPC 2.0 endpoint at kusama-rpc.polkadot.io exposing 130 live methods (chain, state, author, system, payment, plus the newer chainHead/archive/transaction v1 families) over HTTP and WebSocket, and a REST projection of the same chain state via Substrate API Sidecar at kusama-public-sidecar.parity-chains.parity.io, documented by a 119-operation OpenAPI 3.0 specification. Access is unauthenticated and public-read; write access happens by submitting SCALE-encoded, key-signed extrinsics. The native token is KSM (12 decimals, SS58 prefix
  2).'
examples:
- key_count: 6
  name: Kusama Jsonrpc Examples
  slug: kusama-jsonrpc-examples
- key_count: 3
  name: Kusama Rpc Methods
  slug: kusama-rpc-methods
image: https://kusama.network/images/kusama-logo-canary-white.png
layout: provider
modified: '2026-07-19'
name: Kusama
nav: Providers
network: true
overview: 'Kusama publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including JSON-RPC API, Accounts API, Ahm API, and 18 more. Tagged areas include Company, Cryptocurrency, Blockchain, Web3, and Polkadot.


  The Kusama catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Kusama''s developer surface includes documentation, API reference, getting-started guide, support, CLI, authentication, changelog, and 25 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Kusama API Rules
  rule_count: 58
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 11
  slug: kusama-rules
score:
  band: developing
  composite: 51.5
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
    base: 49.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.54
  coverage:
    artifact_dirs: 31
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 57.0
    developer_ergonomics: 78.5
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 51.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: derived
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
screenshot: https://apis.io/screenshots/kusama/kusama-2026-07-25T224336.png
security:
- kind: authentication
  name: Kusama Authentication
  slug: kusama-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Kusama Domain Security
  slug: kusama-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Kusama Vulnerability Disclosure
  slug: kusama-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 4
skills:
- name: kusama-explore-chain-state
  slug: kusama-explore-chain-state
  url: https://artifacts.apis.io/kusama/skills/kusama-explore-chain-state.md
- name: kusama-follow-finalized-blocks
  slug: kusama-follow-finalized-blocks
  url: https://artifacts.apis.io/kusama/skills/kusama-follow-finalized-blocks.md
- name: kusama-read-account-state
  slug: kusama-read-account-state
  url: https://artifacts.apis.io/kusama/skills/kusama-read-account-state.md
- name: kusama-submit-transaction
  slug: kusama-submit-transaction
  url: https://artifacts.apis.io/kusama/skills/kusama-submit-transaction.md
slug: kusama
tags:
- Company
- Cryptocurrency
- Blockchain
- Web3
- Polkadot
- Substrate
- JSON-RPC
- Blockchain Data
- Staking
- Governance
- Real-Time
website: https://kusama.network/
---
