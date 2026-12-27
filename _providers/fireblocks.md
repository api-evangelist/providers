---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 255
  human_in_the_loop: 4
  name: Fireblocks Agentic Access
  operation_count: 513
  slug: fireblocks-agentic-access
  summary_line: 513 operations · 255 acting · 4 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: Create and manage vault accounts, asset wallets, deposit addresses, attached tags, and balance inquiries. Vaults are the root container for MPC-secured keys, balances, and transactions inside a Firebl
  name: Fireblocks Vaults API
  phrasing_intents:
  - id: getVaultAccounts
    intent: List vault accounts (deprecated)
    question: How do I list vault accounts with the older non-paged endpoint?
  - id: createVaultAccount
    intent: Create a vault account
    question: How do I create a vault account for a customer?
  - id: getPagedVaultAccounts
    intent: List vault accounts (paginated)
    question: How do I page through all vault accounts in my workspace?
  - id: getVaultAccount
    intent: Get a vault account
    question: What are the details of one vault account?
  - id: updateVaultAccount
    intent: Rename a vault account
    question: How do I rename an existing vault account?
  - id: getVaultAccountAsset
    intent: Get a vault account's balance for an asset
    question: How much of an asset is held in a vault account?
  - id: createVaultAccountAsset
    intent: Create a wallet in a vault account
    question: How do I create a new wallet for an asset inside a vault account?
  - id: getPublicKeyInfoForAddress
    intent: Get a vault account's public key info
    question: How do I get the public key for a vault account address?
  phrasing_ops: 43
  slug: fireblocks-vaults-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: Create, cancel, drop, and query digital-asset transactions across all supported chains. Every transaction passes the workspace Policy Engine, is signed by the MPC quorum, and is broadcast under Firebl
  name: Fireblocks Transactions API
  phrasing_intents:
  - id: estimateNetworkFee
    intent: Estimate the network fee for an asset
    question: How much will a transfer of a given asset cost in network fees?
  - id: getTransactions
    intent: List transaction history
    question: What transactions have happened in my workspace recently?
  - id: createTransaction
    intent: Create a transaction
    question: How do I send funds from one wallet to another?
  - id: getTransaction
    intent: Get a transaction by Fireblocks ID
    question: What are the details of a transaction by its Fireblocks transaction ID?
  - id: cancelTransaction
    intent: Cancel a pending transaction
    question: How do I cancel a transaction that hasn't been broadcast yet?
  - id: dropTransaction
    intent: Drop a stuck Ethereum transaction
    question: How do I replace a stuck Ethereum transaction with a zero-amount replacement?
  - id: freezeTransaction
    intent: Freeze a transaction for AML quarantine
    question: How do I quarantine incoming funds by freezing a transaction?
  - id: setTransactionConfirmationThreshold
    intent: Override confirmations needed for a transaction
    question: How do I make a transaction complete after fewer confirmations?
  phrasing_ops: 13
  slug: fireblocks-transactions-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: Deploy, mint, burn, and manage tokens across the chains supported by Fireblocks Tokenization Engine. Covers ERC-20 fungible tokens, multichain stablecoins, asset tokenization, smart contract managemen
  name: Fireblocks Tokenization API
  phrasing_intents:
  - id: getTokenAccessRegistryAddresses
    intent: List addresses in a token access registry
    question: Which addresses are currently active in my token access registry?
  - id: getTokenAccessRegistrySummary
    intent: Summarize a token access registry
    question: What is the current state summary of my token access registry?
  - id: createNewCollection
    intent: Link a new token collection
    question: How do I link a new ERC-20 or ERC-721 collection to my vault?
  - id: getLinkedCollections
    intent: List tokenized collections
    question: Which tokenized collections have I linked?
  - id: getCollectionById
    intent: Get a token collection
    question: What are the details of a linked token collection?
  - id: unlinkCollection
    intent: Delete a token collection link
    question: How do I unlink a token collection from my vault?
  - id: fetchCollectionTokenDetails
    intent: Get details of a token in a tokenized collection
    question: What does a particular token in a tokenized collection hold?
  - id: burnCollectionToken
    intent: Burn tokens in a collection
    question: How do I burn tokens from a linked collection?
  phrasing_ops: 34
  slug: fireblocks-tokenization-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: Execute and track staking operations across multiple proof-of-stake chains. Browse staking providers and validators, initiate stake / unstake / withdraw / claim-rewards actions, and query position sta
  name: Fireblocks Staking API
  phrasing_intents:
  - id: getChains
    intent: List staking chains
    question: Which blockchains support staking in my workspace?
  - id: getChainInfo
    intent: Get staking parameters for a chain
    question: What is the lockup period for staking on a given chain?
  - id: claimRewards
    intent: Claim staking rewards
    question: How do I claim staking rewards for a position on Solana or Polygon?
  - id: consolidate
    intent: Consolidate Ethereum validator positions
    question: How do I merge two Ethereum validator positions into one?
  - id: mergeStakeAccounts
    intent: Merge Solana stake accounts
    question: How do I combine two Solana stake accounts?
  - id: split
    intent: Split a Solana stake account
    question: How do I split a Solana stake account into two?
  - id: stake
    intent: Stake tokens on a chain
    question: How do I stake tokens on Ethereum, Cosmos or Solana?
  - id: unstake
    intent: Unstake staked tokens
    question: How do I start the unstaking process for a position?
  phrasing_ops: 17
  slug: fireblocks-staking-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: Discover, index, and manage non-fungible tokens held in the workspace's vault accounts. List owned NFTs, fetch token-level metadata, refresh ownership state, and update token-spam classification.
  name: Fireblocks NFTs API
  phrasing_intents:
  - id: listOwnedTokens
    intent: List tokens I own
    question: Which NFTs do I own across my vault accounts?
  - id: listOwnedCollections
    intent: List NFT collections I own
    question: What NFT collections do I hold in my workspace?
  - id: updateOwnershipTokens
    intent: Refresh token balances per vault account
    question: How do I refresh the token balances for a vault account?
  - id: getOwnershipTokens
    intent: List tokens across vault accounts
    question: How do I see every token I hold across all vault accounts?
  - id: updateTokenOwnershipStatus
    intent: Update one token's ownership status
    question: How do I mark a single token as owned or not owned?
  - id: updateTokensOwnershipSpam
    intent: Mark tokens as spam
    question: How do I flag tokens as spam?
  - id: updateTokensOwnershipStatus
    intent: Update many tokens' ownership status
    question: How do I change the ownership status of several tokens at once?
  - id: getNFTs
    intent: Get NFTs by ID
    question: How do I fetch the data for specific NFTs by ID?
  phrasing_ops: 10
  slug: fireblocks-nfts-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: AML transaction screening, Travel Rule VASP messaging (FATF Recommendation 16), address registry lookups, and the workspace Policy Editor (Beta and V2). Wire third-party screening providers (Chainalys
  name: Fireblocks Compliance and Policy API
  phrasing_intents:
  - id: getLegalEntityForAddress
    intent: Look up a legal entity by address
    question: Which legal entity owns a given blockchain address?
  - id: createAddressRegistryProofOfOwnership
    intent: Create a Proof of Ownership PDF for an address
    question: How do I prove I own a blockchain address to a counterparty?
  - id: verifyAddressRegistryProofOfOwnership
    intent: Verify a Proof of Ownership export
    question: Can I confirm a Proof of Ownership PDF is genuine?
  - id: getAddressRegistryTenantParticipationStatus
    intent: Check address registry opt-in status
    question: Is my workspace opted in to the address registry?
  - id: optInAddressRegistryTenant
    intent: Opt the workspace in to the address registry
    question: How do I opt my workspace into the address registry?
  - id: optOutAddressRegistryTenant
    intent: Opt the workspace out of the address registry
    question: How do I opt my workspace out of the address registry?
  - id: listAddressRegistryVaultOptOuts
    intent: List vaults opted out of the address registry
    question: Which vault accounts are opted out of the address registry?
  - id: addAddressRegistryVaultOptOuts
    intent: Opt vaults out of the address registry
    question: How do I opt vault accounts out of the address registry?
  phrasing_ops: 42
  slug: fireblocks-compliance-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: Receive push notifications when workspace events occur — TRANSACTION_CREATED, TRANSACTION_STATUS_UPDATED, VAULT_ACCOUNT_ADDED, EMBEDDED_WALLET_DEVICE_PAIRED, SMART_TRANSFER events, and more. Each even
  name: Fireblocks Webhooks API
  phrasing_intents:
  - id: resendWebhooks
    intent: Resend all failed webhook notifications
    question: How do I resend every webhook notification that failed to deliver?
  - id: resendTransactionWebhooks
    intent: Resend webhooks for one transaction
    question: How do I resend the webhook notifications for a single transaction?
  phrasing_ops: 2
  slug: fireblocks-webhooks-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Approval Requests API from fireblocks — 2 operation(s) for approval requests.
  name: fireblocks Approval Requests API
  phrasing_intents:
  - id: cancelApprovalRequest
    intent: Cancel a pending approval request
    question: How do I cancel an approval request that is still waiting for signers?
  phrasing_ops: 1
  slug: fireblocks-approval-requests-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Blockchains & Assets API from fireblocks — 8 operation(s) for blockchains & assets.
  name: fireblocks Blockchains & Assets API
  phrasing_intents:
  - id: listAssets
    intent: List assets supported in the workspace
    question: Which digital assets can I hold on Fireblocks in my workspace?
  - id: registerNewAsset
    intent: Register a new asset
    question: How do I add a token to a blockchain in my workspace?
  - id: getAsset
    intent: Get an asset
    question: What details are stored for a specific asset?
  - id: updateAssetUserMetadata
    intent: Update an asset's user metadata
    question: Can I attach custom metadata to an asset?
  - id: setAssetPrice
    intent: Set an asset's price
    question: How do I set a price for an asset?
  - id: listBlockchains
    intent: List blockchains supported in the workspace
    question: Which blockchains does Fireblocks support?
  - id: getBlockchain
    intent: Get a blockchain
    question: What details are stored for a specific blockchain?
  - id: getSupportedAssets
    intent: List legacy supported assets
    question: Is the legacy supported assets list still supported?
  phrasing_ops: 8
  slug: fireblocks-blockchains-assets-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Contract Interactions API from fireblocks — 4 operation(s) for contract interactions.
  name: fireblocks Contract Interactions API
  phrasing_intents:
  - id: decodeContractData
    intent: Decode a contract call, error or event log
    question: How do I read the function call data or an error from a deployed contract?
  - id: getDeployedContractAbi
    intent: Get a deployed contract's ABI
    question: What ABI does a deployed contract expose on a blockchain?
  - id: readCallFunction
    intent: Call a read function on a deployed contract
    question: How do I read a value from a smart contract without paying gas?
  - id: writeCallFunction
    intent: Call a write function on a deployed contract
    question: How do I send a transaction that changes a smart contract's state?
  - id: getContractAddress
    intent: Get a contract address from a transaction hash
    question: Which contract address was created by a given transaction?
  - id: getTransactionReceipt
    intent: Get a transaction receipt for a contract call
    question: Did my contract write transaction go through on the blockchain?
  phrasing_ops: 6
  slug: fireblocks-contract-interactions-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Contract Templates API from fireblocks — 5 operation(s) for contract templates.
  name: fireblocks Contract Templates API
  phrasing_intents:
  - id: getContractTemplates
    intent: List contract templates
    question: Which contract templates are available for tokenization in my workspace?
  - id: uploadContractTemplate
    intent: Upload a contract template
    question: How do I upload a new smart contract template so it can be deployed?
  - id: getContractTemplateById
    intent: Get a contract template
    question: What details are stored for a contract template?
  - id: deleteContractTemplateById
    intent: Delete a contract template
    question: Can I delete a contract template I no longer need?
  - id: getConstructorByContractTemplateId
    intent: Get a contract template's constructor ABI
    question: What constructor parameters does a contract template expect?
  - id: deployContract
    intent: Deploy a contract from a template
    question: How do I deploy a new contract using a contract template?
  - id: getFunctionAbiByContractTemplateId
    intent: Get a contract template's function ABI
    question: What ABI does a contract template's function have for a given signature?
  - id: getSupportedBlockchainsByTemplateId
    intent: List blockchains a contract template supports
    question: Which blockchains can a contract template be deployed on?
  phrasing_ops: 8
  slug: fireblocks-contract-templates-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Cosigners (Beta) API from fireblocks — 5 operation(s) for cosigners (beta).
  name: fireblocks Cosigners (Beta) API
  phrasing_intents:
  - id: getCosigners
    intent: List cosigners
    question: Which cosigners are set up in my workspace?
  - id: addCosigner
    intent: Add a cosigner
    question: How do I add a new cosigner to my workspace?
  - id: getCosigner
    intent: Get a cosigner
    question: What is the status of a specific cosigner?
  - id: renameCosigner
    intent: Rename a cosigner
    question: Can I rename an existing cosigner?
  - id: getApiKeys
    intent: List a cosigner's API keys
    question: Which API keys are paired to a cosigner?
  - id: getApiKey
    intent: Get a cosigner API key
    question: What are the details of one API key on a cosigner?
  - id: pairApiKey
    intent: Pair an API key to a cosigner
    question: How do I pair an API key so a cosigner can sign?
  - id: unpairApiKey
    intent: Unpair an API key from a cosigner
    question: Can I disconnect an API key from a cosigner?
  phrasing_ops: 10
  slug: fireblocks-cosigners-beta-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Deployed Contracts API from fireblocks — 5 operation(s) for deployed contracts.
  name: fireblocks Deployed Contracts API
  phrasing_intents:
  - id: getDeployedContracts
    intent: List deployed tokenization contracts
    question: Which tokenized contracts are deployed on my blockchains?
  - id: getDeployedContractByAddress
    intent: Get a deployed contract by address
    question: What contract details are stored for a given contract address?
  - id: getDeployedContractById
    intent: Get a deployed contract by id
    question: How do I fetch a deployed contract using its internal id?
  - id: addContractABI
    intent: Save a contract's ABI
    question: How do I save a contract's ABI so I can call it?
  - id: fetchContractAbi
    intent: Fetch a contract's ABI from a block explorer
    question: How do I get a contract's ABI if I don't have it?
  phrasing_ops: 5
  slug: fireblocks-deployed-contracts-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Exchange Accounts API from fireblocks — 7 operation(s) for exchange accounts.
  name: fireblocks Exchange Accounts API
  phrasing_intents:
  - id: getExchangeAccounts
    intent: List deprecated exchange accounts
    question: Is there an older endpoint that still lists my connected exchange accounts?
  - id: addExchangeAccount
    intent: Add an exchange account
    question: How do I connect my Binance or Coinbase account to Fireblocks?
  - id: getExchangeAccount
    intent: Get an exchange account
    question: What are the details of one exchange account?
  - id: getExchangeAccountAsset
    intent: Get an asset on an exchange account
    question: How much of a particular asset is held on an exchange account?
  - id: convertAssets
    intent: Convert funds on an exchange account
    question: How do I convert US dollars to USDC on an exchange account?
  - id: internalTransfer
    intent: Transfer funds between exchange accounts
    question: How do I move funds between trading accounts on the same exchange?
  - id: getExchangeAccountsCredentialsPublicKey
    intent: Get the public key for encrypting exchange credentials
    question: What public key do I need to encrypt exchange credentials before adding an account?
  - id: getPagedExchangeAccounts
    intent: List connected exchange accounts
    question: Which exchange accounts are connected to my workspace?
  phrasing_ops: 8
  slug: fireblocks-exchange-accounts-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Fiat Accounts API from fireblocks — 4 operation(s) for fiat accounts.
  name: fireblocks Fiat Accounts API
  phrasing_intents:
  - id: getFiatAccounts
    intent: List fiat accounts
    question: Which fiat accounts exist in my vault?
  - id: getFiatAccount
    intent: Get a fiat account
    question: What is the balance of one specific fiat account?
  - id: depositFundsFromLinkedDDA
    intent: Deposit funds from a linked DDA
    question: How do I move funds from my linked DDA into a fiat account?
  - id: redeemFundsToLinkedDDA
    intent: Redeem funds to a linked DDA
    question: How do I move funds from a fiat account back to its linked DDA?
  phrasing_ops: 4
  slug: fireblocks-fiat-accounts-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Job Management API from fireblocks — 6 operation(s) for job management.
  name: fireblocks Job Management API
  phrasing_intents:
  - id: getJobs
    intent: List batch jobs in a workspace
    question: Which batch jobs have run in my workspace recently?
  - id: getJob
    intent: Get a batch job's details
    question: What is the status of a particular batch job?
  - id: pauseJob
    intent: Pause a batch job
    question: How do I pause a batch job so it finishes its current task first?
  - id: continueJob
    intent: Resume a paused batch job
    question: Can I resume a batch job that I paused earlier?
  - id: cancelJob
    intent: Cancel a running batch job
    question: How do I stop a batch job that is still running?
  - id: getJobTasks
    intent: List the tasks of a batch job
    question: What tasks make up a batch job?
  phrasing_ops: 6
  slug: fireblocks-job-management-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Keys (Beta) API from fireblocks — 2 operation(s) for keys (beta).
  name: fireblocks Keys (Beta) API
  phrasing_intents:
  - id: getMpcKeysList
    intent: List MPC signing keys in the workspace
    question: Which MPC signing keys exist in my workspace?
  - id: getMpcKeysListByUser
    intent: List MPC signing keys for a user
    question: Which MPC signing keys does a particular user hold?
  phrasing_ops: 2
  slug: fireblocks-keys-beta-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Payments - Flows API from fireblocks — 5 operation(s) for payments - flows.
  name: fireblocks Payments - Flows API
  phrasing_intents:
  - id: createFlowConfiguration
    intent: Create a payments workflow configuration
    question: How do I set up a multi-step payments workflow with pre-screening?
  - id: getFlowConfiguration
    intent: Get a payments workflow configuration
    question: What operations and pre-screening does a workflow config include?
  - id: deleteFlowConfiguration
    intent: Delete a payments workflow configuration
    question: How do I remove a payments workflow config I no longer use?
  - id: createFlowExecution
    intent: Validate a payments workflow execution
    question: How do I validate a payments workflow before launching it?
  - id: getFlowExecution
    intent: Get a payments workflow execution
    question: Has my payments workflow completed yet?
  - id: launchFlowExecution
    intent: Execute a payments workflow
    question: How do I launch a payments workflow that's ready to go?
  phrasing_ops: 6
  slug: fireblocks-payments-flows-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Payments - Payout API from fireblocks — 3 operation(s) for payments - payout.
  name: fireblocks Payments - Payout API
  phrasing_intents:
  - id: createPayout
    intent: Create a payout instruction set
    question: How do I send a batch of payments out of one payment account?
  - id: getPayout
    intent: Check a payout instruction set's status
    question: Has my payout instruction set been executed yet?
  - id: executePayoutAction
    intent: Execute a payout instruction set
    question: How do I actually send the payments in a payout instruction set?
  phrasing_ops: 3
  slug: fireblocks-payments-payout-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Policy Editor (Beta) API from fireblocks — 3 operation(s) for policy editor (beta).
  name: fireblocks Policy Editor (Beta) API
  phrasing_intents:
  - id: getActivePolicyLegacy
    intent: Get the active TAP policy
    question: What is the active transaction approval policy right now?
  - id: getDraftLegacy
    intent: Get the active TAP draft
    question: What rules are in the active draft?
  - id: updateDraftLegacy
    intent: Update the TAP draft
    question: Can I change the rules in the active draft?
  - id: publishDraftLegacy
    intent: Publish a draft by draft id
    question: How do I publish a draft using its draft id?
  - id: publishPolicyRules
    intent: Publish a set of policy rules
    question: Can I publish a set of policy rules directly?
  phrasing_ops: 5
  slug: fireblocks-policy-editor-beta-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Policy Editor V2 (Beta) API from fireblocks — 2 operation(s) for policy editor v2 (beta).
  name: fireblocks Policy Editor V2 (Beta) API
  phrasing_intents:
  - id: getPolicyRuleQuota
    intent: Calculate a policy rule's AOT quota
    question: How much can a policy rule spend over time?
  phrasing_ops: 1
  slug: fireblocks-policy-editor-v2-beta-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Tags API from fireblocks — 2 operation(s) for tags.
  name: fireblocks Tags API
  phrasing_intents:
  - id: createTag
    intent: Create a tag
    question: How do I create a new tag for my vault accounts?
  - id: getTags
    intent: List tags
    question: What tags are defined in my Fireblocks account?
  - id: getTag
    intent: Get a tag
    question: What color and description does a particular tag have?
  - id: updateTag
    intent: Update a tag
    question: Can I change the color of an existing tag?
  - id: deleteTag
    intent: Delete a tag
    question: How do I remove a tag I no longer use?
  - id: getApprovalRequest
    intent: Check a tag approval request
    question: Is my tag approval request still pending?
  phrasing_ops: 6
  slug: fireblocks-tags-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Webhooks V2 API from fireblocks — 9 operation(s) for webhooks v2.
  name: fireblocks Webhooks V2 API
  phrasing_intents:
  - id: createWebhook
    intent: Create a webhook
    question: How do I get event notifications sent to my own endpoint?
  - id: getWebhooks
    intent: List webhooks
    question: Which webhooks are set up to receive events?
  - id: createWebhookMtlsConfig
    intent: Upload an mTLS certificate for webhooks
    question: How do I secure webhook deliveries with mTLS?
  - id: getWebhookMtlsConfigs
    intent: List mTLS configurations
    question: What mTLS certificates have I uploaded for webhooks?
  - id: getMtlsCsr
    intent: Get the mTLS certificate signing request
    question: What CSR do I need to sign to set up mTLS for webhooks?
  - id: getWebhookMtlsConfig
    intent: Get one mTLS configuration
    question: Which certificate does a particular mTLS config use?
  - id: updateWebhookMtlsConfig
    intent: Rename or replace an mTLS config
    question: Can I rotate the certificate on an mTLS config without touching webhooks?
  - id: deleteWebhookMtlsConfig
    intent: Delete an mTLS configuration
    question: How do I remove an mTLS certificate I no longer use?
  phrasing_ops: 26
  slug: fireblocks-webhooks-v2-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Admin Quorum API from Fireblocks — 1 operation(s) for admin quorum.
  name: Fireblocks Admin Quorum API
  phrasing_intents:
  - id: setAdminQuorumThreshold
    intent: Change the admin quorum threshold
    question: How many admins are needed to approve an operation?
  phrasing_ops: 1
  slug: fireblocks-admin-quorum-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Api User API from Fireblocks — 2 operation(s) for api user.
  name: Fireblocks Api User API
  phrasing_intents:
  - id: getApiUsers
    intent: List API keys in the workspace
    question: Which API keys exist in my Fireblocks workspace?
  - id: createApiUser
    intent: Create an API key
    question: How do I create a new API key for my workspace?
  - id: issueApiUserPairingToken
    intent: Issue a device pairing token for an API user
    question: How do I get a pairing token for an API user to install the co-signer?
  phrasing_ops: 3
  slug: fireblocks-api-user-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Approvals (Beta) API from Fireblocks — 6 operation(s) for approvals (beta).
  name: Fireblocks Approvals (Beta) API
  phrasing_intents:
  - id: getApprovals
    intent: List pending approval requests
    question: Which approval requests are waiting on me?
  - id: getApprovalById
    intent: Get one approval request
    question: What is the payload I need to sign for an approval request?
  - id: approveApproval
    intent: Approve an approval request
    question: How do I approve a pending approval request with my API key?
  - id: rejectApproval
    intent: Reject an approval request
    question: How do I reject a pending approval request?
  - id: createApprovalKey
    intent: Register an approval public key
    question: How do I register a public key so I can sign approval requests?
  - id: getApprovalKeys
    intent: List an API user's approval keys
    question: Which approval public keys are registered for a user?
  - id: deleteApprovalKey
    intent: Revoke an approval public key
    question: How do I revoke an approval public key?
  phrasing_ops: 7
  slug: fireblocks-approvals-beta-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Audit Logs API from Fireblocks — 1 operation(s) for audit logs.
  name: Fireblocks Audit Logs API
  phrasing_intents:
  - id: getAuditLogs
    intent: List audit log events
    question: Who changed settings in my workspace and when?
  phrasing_ops: 1
  slug: fireblocks-audit-logs-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Blockchain link (Beta) API from Fireblocks — 6 operation(s) for blockchain link (beta).
  name: Fireblocks Blockchain link (Beta) API
  phrasing_intents:
  - id: createBlockchainLinkChain
    intent: Register a new blockchain for the tenant
    question: How do I create a blockchain that my tenant will manage?
  - id: listBlockchainLinkChains
    intent: List blockchains
    question: Which blockchains have I registered?
  - id: getBlockchainLinkChain
    intent: Get a blockchain
    question: What are the details of one of my blockchains?
  - id: updateBlockchainLinkChain
    intent: Update a blockchain
    question: How do I rename an existing blockchain?
  - id: deleteBlockchainLinkChain
    intent: Delete a blockchain
    question: How do I permanently remove a blockchain?
  - id: activateBlockchainLinkChain
    intent: Activate a blockchain
    question: How do I activate a blockchain so I can use it?
  - id: triggerBlockchainLinkValidation
    intent: Validate a blockchain
    question: How do I validate a blockchain and its validation session?
  - id: getBlockchainLinkBillingInfo
    intent: Get blockchain activation limits
    question: How many blockchains am I allowed to activate?
  phrasing_ops: 9
  slug: fireblocks-blockchain-link-beta-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Canton (Beta) API from Fireblocks — 2 operation(s) for canton (beta).
  name: Fireblocks Canton (Beta) API
  phrasing_intents:
  - id: createCantonCall
    intent: Call a Canton contract from a vault
    question: How do I call a Canton smart contract from my vault wallet?
  - id: respondToCantonOffer
    intent: Answer an incoming Canton offer
    question: How do I accept or decline an incoming Canton offer?
  phrasing_ops: 2
  slug: fireblocks-canton-beta-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Compliance Orchestrator (Beta) API from Fireblocks — 4 operation(s) for compliance orchestrator (beta).
  name: Fireblocks Compliance Orchestrator (Beta) API
  phrasing_intents:
  - id: triggerScreening
    intent: Screen a transaction against a compliance workflow
    question: How do I screen a transaction against a compliance workflow before it goes on-chain?
  - id: getScreeningResult
    intent: Get a compliance screening's result
    question: Did my on-demand screening pass or fail?
  - id: getWorkflow
    intent: Get a compliance workflow's steps
    question: What steps does a compliance workflow contain?
  - id: updateWorkflowStatus
    intent: Activate or deactivate a compliance workflow
    question: How do I activate a compliance workflow so it can screen transactions?
  phrasing_ops: 4
  slug: fireblocks-compliance-orchestrator-beta-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Compliance Screening Configuration API from Fireblocks — 2 operation(s) for compliance screening configuration.
  name: Fireblocks Compliance Screening Configuration API
  phrasing_intents:
  - id: getAmlScreeningConfiguration
    intent: Get the Travel Rule screening policy
    question: What does the Travel Rule screening policy currently require?
  - id: getScreeningConfiguration
    intent: Get the Travel Rule screening policy
    question: What is our Travel Rule policy configuration?
  phrasing_ops: 2
  slug: fireblocks-compliance-screening-configuration-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Connected Accounts API from Fireblocks — 11 operation(s) for connected accounts.
  name: Fireblocks Connected Accounts API
  phrasing_intents:
  - id: getConnectedAccounts
    intent: List connected accounts
    question: Which exchanges have I connected to Fireblocks?
  - id: addConnectedAccount
    intent: Connect an exchange account
    question: How do I connect a Binance or Coinbase account to Fireblocks?
  - id: getConnectedAccount
    intent: Get a connected account
    question: What are the details of one connected account?
  - id: disconnectConnectedAccount
    intent: Disconnect a connected account
    question: How do I disconnect an exchange account?
  - id: getConnectedAccountAllowlist
    intent: List an account's address allowlist
    question: Which addresses are on my exchange account's allowlist?
  - id: getConnectedAccountAllowlistEntry
    intent: Get one allowlist entry
    question: What does a single allowlist entry on an account contain?
  - id: syncConnectedAccountAllowlist
    intent: Sync an account's allowlist
    question: How do I force a fresh sync of my exchange address allowlist?
  - id: getConnectedAccountBalances
    intent: Get balances for an account
    question: What balances does a connected account hold?
  phrasing_ops: 13
  slug: fireblocks-connected-accounts-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Console User API from Fireblocks — 2 operation(s) for console user.
  name: Fireblocks Console User API
  phrasing_intents:
  - id: getConsoleUsers
    intent: List console users
    question: Who are the console users in my workspace?
  - id: createConsoleUser
    intent: Create a console user
    question: How do I add a new console user to my workspace?
  - id: deleteConsoleUser
    intent: Delete a console user
    question: How do I remove a console user from my workspace?
  phrasing_ops: 3
  slug: fireblocks-console-user-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Contacts API from Fireblocks — 1 operation(s) for contacts.
  name: Fireblocks Contacts API
  phrasing_intents:
  - id: getContacts
    intent: List address book contacts
    question: Who are the contacts in my address book?
  phrasing_ops: 1
  slug: fireblocks-contacts-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Contracts API from Fireblocks — 3 operation(s) for contracts.
  name: Fireblocks Contracts API
  phrasing_intents:
  - id: getContracts
    intent: List whitelisted contracts
    question: Which smart contracts are whitelisted in my workspace?
  - id: createContract
    intent: Add a contract to the whitelist
    question: How do I add a new smart contract to the contract whitelist?
  - id: getContract
    intent: Get a whitelisted contract
    question: What details are stored for one whitelisted contract?
  - id: deleteContract
    intent: Remove a contract from the whitelist
    question: How do I remove a smart contract from the contract whitelist?
  - id: getContractAsset
    intent: Get an asset on a whitelisted contract
    question: What address is set for an asset on a whitelisted contract?
  - id: addContractAsset
    intent: Add an asset to a whitelisted contract
    question: How do I add a token address to a whitelisted contract?
  - id: deleteContractAsset
    intent: Remove an asset from a whitelisted contract
    question: How do I remove an asset from a whitelisted contract?
  phrasing_ops: 7
  slug: fireblocks-contracts-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Earn API from Fireblocks — 6 operation(s) for earn.
  name: Fireblocks Earn API
  phrasing_intents:
  - id: getEarnActions
    intent: List lending deposits and withdrawals
    question: What deposits and withdrawals have I made to earn vaults?
  - id: createEarnAction
    intent: Deposit or withdraw from an earn vault
    question: How do I move funds into an earn vault?
  - id: getEarnAction
    intent: Get one earn lending action
    question: What happened to a specific lending action?
  - id: getEarnOpportunities
    intent: List earn vaults and markets
    question: Which earn vaults and markets are available?
  - id: getEarnPositions
    intent: List earn positions across accounts
    question: How much am I earning across my vault accounts?
  - id: getEarnProviders
    intent: List earn providers
    question: Which earn providers does my workspace support?
  - id: approveTermsOfService
    intent: Approve earn provider terms
    question: How do I accept the terms of service for an earn provider?
  phrasing_ops: 7
  slug: fireblocks-earn-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Embedded Wallets API from Fireblocks — 20 operation(s) for embedded wallets.
  name: Fireblocks Embedded Wallets API
  phrasing_intents:
  - id: getPublicKeyInfoForAddressNcw
    intent: Get a public key for an address index
    question: How do I get the public key for a specific address index in a non-custodial wallet?
  - id: GetEmbeddedWallets
    intent: List non-custodial wallets
    question: Which non-custodial wallets do I have?
  - id: CreateEmbeddedWallet
    intent: Create a non-custodial wallet
    question: How do I create a new non-custodial wallet?
  - id: GetEmbeddedWallet
    intent: Get a non-custodial wallet
    question: What are the details of one non-custodial wallet?
  - id: CreateEmbeddedWalletAccount
    intent: Create an account in a non-custodial wallet
    question: How do I add a new account to a non-custodial wallet?
  - id: GetEmbeddedWalletAccount
    intent: Get an account in a Non-Custodial Wallet
    question: How do I check an account's balance inside a Non-Custodial Wallet?
  - id: getEmbeddedWalletAssets
    intent: List an account's assets in a Non-Custodial Wallet
    question: What assets are held in a specific account of a Non-Custodial Wallet?
  - id: GetEmbeddedWalletAsset
    intent: Retrieve one asset in a wallet account
    question: What are the details of a single asset held in one account of a non-custodial wallet?
  phrasing_ops: 23
  slug: fireblocks-embedded-wallets-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The External wallets API from Fireblocks — 4 operation(s) for external wallets.
  name: Fireblocks External wallets API
  phrasing_intents:
  - id: getExternalWallets
    intent: List external wallets
    question: Which external wallets are whitelisted for my users or counterparties?
  - id: createExternalWallet
    intent: Create an external wallet
    question: How do I add a new external wallet for a counterparty?
  - id: getExternalWallet
    intent: Get an external wallet
    question: What details are stored for one external wallet?
  - id: deleteExternalWallet
    intent: Delete an external wallet
    question: How do I remove an external wallet I no longer need?
  - id: getExternalWalletAsset
    intent: Get an asset in an external wallet
    question: How much of an asset is held in a particular external wallet?
  - id: addAssetToExternalWallet
    intent: Add an asset to an external wallet
    question: How do I add an asset to an existing external wallet?
  - id: removeAssetFromExternalWallet
    intent: Remove an asset from an external wallet
    question: How do I stop tracking an asset in an external wallet?
  - id: setExternalWalletCustomerRefId
    intent: Set an AML customer reference ID on an external wallet
    question: How do I set a KYT customer reference ID on an external wallet?
  phrasing_ops: 8
  slug: fireblocks-external-wallets-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Gas stations API from Fireblocks — 4 operation(s) for gas stations.
  name: Fireblocks Gas stations API
  phrasing_intents:
  - id: getGasStationInfo
    intent: Get gas station settings and ETH balance
    question: How much ETH does my gas station hold?
  - id: getGasStationByAssetId
    intent: Get gas station settings for an asset
    question: What gas station balance does a specific asset have?
  - id: updateGasStationConfiguration
    intent: Change gas station settings for ETH
    question: How do I raise the gas cap on the gas station?
  - id: updateGasStationConfigurationByAssetId
    intent: Change gas station settings for an asset
    question: Can I cap gas for a single asset?
  phrasing_ops: 4
  slug: fireblocks-gas-stations-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Genie (Beta) API from Fireblocks — 2 operation(s) for genie (beta).
  name: Fireblocks Genie (Beta) API
  phrasing_intents:
  - id: createGenieSession
    intent: Start a conversation with Genie
    question: How do I start a chat with Genie, the Fireblocks AI assistant?
  - id: sendGenieMessage
    intent: Ask Genie a question
    question: Can I ask Genie questions about my digital assets?
  phrasing_ops: 2
  slug: fireblocks-genie-beta-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Internal wallets API from Fireblocks — 5 operation(s) for internal wallets.
  name: Fireblocks Internal wallets API
  phrasing_intents:
  - id: getInternalWallets
    intent: List internal wallets
    question: Which internal wallets exist in my account?
  - id: createInternalWallet
    intent: Create an internal wallet
    question: How do I create a new internal wallet?
  - id: getInternalWallet
    intent: Get an internal wallet
    question: What are the details of one internal wallet?
  - id: deleteInternalWallet
    intent: Delete an internal wallet
    question: How do I delete an internal wallet?
  - id: getInternalWalletAsset
    intent: Get an asset in an internal wallet
    question: What is the balance of one asset in an internal wallet?
  - id: createInternalWalletAsset
    intent: Add an asset to an internal wallet
    question: How do I add a new asset to an existing internal wallet?
  - id: deleteInternalWalletAsset
    intent: Remove an asset from an internal wallet
    question: How do I remove a whitelisted address from an internal wallet?
  - id: getInternalWalletAssetsPaginated
    intent: List assets in an internal wallet
    question: Which assets are in one internal wallet?
  phrasing_ops: 9
  slug: fireblocks-internal-wallets-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Key Link (Beta) API from Fireblocks — 8 operation(s) for key link (beta).
  name: Fireblocks Key Link (Beta) API
  phrasing_intents:
  - id: createSigningKey
    intent: Register a signing key
    question: How do I register a signing key from my hardware wallet?
  - id: getSigningKeysList
    intent: List signing keys
    question: Which signing keys are registered in my workspace?
  - id: getSigningKey
    intent: Get a signing key
    question: What are the details of one signing key?
  - id: updateSigningKey
    intent: Assign a signing key to a vault account
    question: How do I assign a signing key to a vault account?
  - id: setAgentId
    intent: Change the agent user behind a signing key
    question: Can I change which agent user signs with a signing key?
  - id: createBulkSigningKeys
    intent: Register signing keys in bulk
    question: How do I register many signing keys at once?
  - id: getBulkSigningKeysJobs
    intent: List bulk signing key jobs
    question: What bulk signing key registration jobs are running in my workspace?
  - id: getBulkSigningKeysJob
    intent: Check a bulk signing key job
    question: Has my bulk signing key registration finished?
  phrasing_ops: 12
  slug: fireblocks-key-link-beta-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Network connections API from Fireblocks — 11 operation(s) for network connections.
  name: Fireblocks Network connections API
  phrasing_intents:
  - id: getNetworkConnections
    intent: List network connections
    question: Which network connections have I set up?
  - id: createNetworkConnection
    intent: Create a network connection
    question: How do I connect my network profile to another network?
  - id: getNetwork
    intent: Get a network connection
    question: What are the details of one network connection?
  - id: deleteNetworkConnection
    intent: Delete a network connection
    question: How do I remove a network connection I no longer use?
  - id: checkThirdPartyRouting
    intent: Check whether a connection routes to a third party
    question: Is a network connection routing deposits to a third-party recipient?
  - id: setRoutingPolicy
    intent: Update a network connection's routing policy
    question: How do I change the routing policy of an existing network connection?
  - id: getNetworkIds
    intent: List all network IDs
    question: What network IDs do I have?
  - id: createNetworkId
    intent: Create a network ID
    question: How do I create a new network ID for my account?
  phrasing_ops: 15
  slug: fireblocks-network-connections-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Off exchanges API from Fireblocks — 5 operation(s) for off exchanges.
  name: Fireblocks Off exchanges API
  phrasing_intents:
  - id: addOffExchange
    intent: Add collateral to Off Exchange
    question: How do I deposit collateral into my Fireblocks Off Exchange account?
  - id: getOffExchangeCollateralAccounts
    intent: Get a collateral account on an exchange
    question: What collateral account does an exchange account have?
  - id: removeOffExchange
    intent: Remove collateral from Off Exchange
    question: How do I withdraw collateral from my Fireblocks Off Exchange account?
  - id: settleOffExchangeTrades
    intent: Create a settlement for a trader
    question: How do I settle trades for a trader?
  - id: getOffExchangeSettlementTransactions
    intent: Get settlement transactions from an exchange
    question: What settlement transactions has an exchange sent?
  phrasing_ops: 5
  slug: fireblocks-off-exchanges-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Onchain Data API from Fireblocks — 8 operation(s) for onchain data.
  name: Fireblocks Onchain Data API
  phrasing_intents:
  - id: getAccessRegistryCurrentState
    intent: List addresses currently in an access registry
    question: Which addresses are currently active in an access registry?
  - id: getAccessRegistrySummary
    intent: Summarize an access registry's state
    question: How many addresses are in an access registry right now?
  - id: getContractBalanceHistory
    intent: Get a token holder's balance history
    question: How has a specific address's balance in a token contract changed over time?
  - id: getLatestBalancesForContract
    intent: Get the latest balances of a token contract
    question: What is the most recent balance of each address holding a token?
  - id: getActiveRolesForContract
    intent: List active roles on a token contract
    question: Which roles are currently active on a token contract?
  - id: getContractBalancesSummary
    intent: Summarize a token contract's balances
    question: How many unique addresses hold a token, and what is its total supply?
  - id: getContractTotalSupply
    intent: Get a token contract's total supply history
    question: How has a token's total supply changed over time?
  - id: getOnchainTransactions
    intent: List onchain transactions for a token contract
    question: What transfers happened on a token contract over a date range?
  phrasing_ops: 8
  slug: fireblocks-onchain-data-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The OTA (Beta) API from Fireblocks — 1 operation(s) for ota (beta).
  name: Fireblocks OTA (Beta) API
  phrasing_intents:
  - id: setOtaStatus
    intent: Enable or disable One Time Addresses
    question: How do I disable transactions to non-whitelisted addresses?
  - id: getOtaStatus
    intent: Check the One Time Address status
    question: Is the One Time Address feature enabled?
  phrasing_ops: 2
  slug: fireblocks-ota-beta-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Policy Editor V2 API from Fireblocks — 2 operation(s) for policy editor v2.
  name: Fireblocks Policy Editor V2 API
  phrasing_intents:
  - id: getActivePolicy
    intent: Get the active policy for a policy type
    question: What is the active policy for a given policy type?
  - id: getDraft
    intent: Get the active draft for a policy type
    question: What rules are in the active draft for a policy type?
  - id: updateDraft
    intent: Update the draft rules for a policy type
    question: How do I change the rules in a policy draft?
  - id: publishDraft
    intent: Publish a policy draft
    question: How do I make a policy draft live?
  phrasing_ops: 4
  slug: fireblocks-policy-editor-v2-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Reports (Beta) API from Fireblocks — 2 operation(s) for reports (beta).
  name: Fireblocks Reports (Beta) API
  phrasing_intents:
  - id: createReport
    intent: Create a report job
    question: How do I generate a new report asynchronously?
  - id: listReports
    intent: List report jobs
    question: Which report jobs have been run in my tenant?
  - id: getReport
    intent: Check a report job's status
    question: Has my report finished processing?
  phrasing_ops: 3
  slug: fireblocks-reports-beta-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Reset device API from Fireblocks — 1 operation(s) for reset device.
  name: Fireblocks Reset device API
  phrasing_intents:
  - id: resetDevice
    intent: Reset a user's mobile device
    question: How do I force a console user to redo mobile onboarding?
  phrasing_ops: 1
  slug: fireblocks-reset-device-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Security Posture Management API from Fireblocks — 2 operation(s) for security posture management.
  name: Fireblocks Security Posture Management API
  phrasing_intents:
  - id: getSecurityFindings
    intent: List FSPM security findings
    question: What security findings does FSPM Pro report for my workspace?
  - id: getSecurityFindingById
    intent: Get a FSPM security finding
    question: What does a specific FSPM finding say about a risk?
  - id: updateSecurityFindingById
    intent: Accept or reopen an FSPM finding
    question: How do I accept a security finding in FSPM Pro?
  phrasing_ops: 3
  slug: fireblocks-security-posture-management-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Smart Transfer API from Fireblocks — 15 operation(s) for smart transfer.
  name: Fireblocks Smart Transfer API
  phrasing_intents:
  - id: fundDvpTicket
    intent: Fund a DVP ticket
    question: How do I fund a DVP ticket so its terms can be transferred?
  - id: approveDvPTicketTerm
    intent: Set funding source and approve a DVP term
    question: How do I set the vault source and approve a DVP ticket term?
  - id: getSmartTransferStatistic
    intent: Get smart transfer statistics
    question: What are the smart transfer volumes and counts across my workspace?
  - id: createTicket
    intent: Create a smart transfer ticket
    question: How do I create a smart transfer ticket for a cross-chain payment?
  - id: searchTickets
    intent: Find smart transfer tickets
    question: How do I find a smart transfer ticket by its title or ticker?
  - id: findTicketById
    intent: Get a smart transfer ticket
    question: How do I look up a smart transfer ticket by its ID?
  - id: cancelTicket
    intent: Cancel a smart transfer ticket
    question: How do I cancel a smart transfer ticket before it is approved?
  - id: setTicketExpiration
    intent: Set a smart transfer ticket's expiration
    question: How do I extend the expiration of a smart transfer ticket?
  phrasing_ops: 19
  slug: fireblocks-smart-transfer-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Tempo (Beta) API from Fireblocks — 1 operation(s) for tempo (beta).
  name: Fireblocks Tempo (Beta) API
  phrasing_intents:
  - id: createTempoTransfer
    intent: Send a Tempo transfer
    question: How do I send a transfer over Tempo?
  phrasing_ops: 1
  slug: fireblocks-tempo-beta-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Trading API from Fireblocks — 10 operation(s) for trading.
  name: Fireblocks Trading API
  phrasing_intents:
  - id: fetchAllOffers
    intent: Get buy and sell offers for an asset pair
    question: What are the best buy and sell offers for BTC to USDC across my workspace?
  - id: createOrder
    intent: Place a buy or sell trading order
    question: How do I place an order to buy or sell an asset through Fireblocks?
  - id: getOrders
    intent: List trading orders
    question: Which buy and sell orders have I placed recently?
  - id: getOrder
    intent: Get a trading order
    question: What is the status of one specific order?
  - id: getOrderRequirements
    intent: Get missing information for an order
    question: What information is still missing for an order that's awaiting information?
  - id: submitOrderRequirements
    intent: Submit missing information for an order
    question: How do I send the KYC data an order is waiting on?
  - id: uploadOrderRequirementFile
    intent: Upload a file for an order requirement
    question: How do I upload a document to satisfy an order requirement?
  - id: getTradingProviders
    intent: List trading providers
    question: Which external providers support trading on Fireblocks?
  phrasing_ops: 11
  slug: fireblocks-trading-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Travel Rule API from Fireblocks — 8 operation(s) for travel rule.
  name: Fireblocks Travel Rule API
  phrasing_intents:
  - id: createTrustProofOfAddress
    intent: Create a TRUST proof of address
    question: How do I prove I own an address on the TRUST network?
  - id: getTrustProofOfAddress
    intent: Get a TRUST proof of address signature
    question: Where do I get the TRUST signature for an address proof?
  - id: validateTravelRuleTransaction
    intent: Validate a travel rule transaction (legacy)
    question: Is a legacy travel rule transaction valid before sending?
  - id: validateFullTravelRuleTransaction
    intent: Validate a full travel rule transaction
    question: Do I need to send both originator and beneficiary details to validate a full travel rule?
  - id: getVASPs
    intent: List VASPs
    question: Which VASPs are on the TRUST network?
  - id: getVASPByDID
    intent: Get a VASP's details
    question: What details are stored for a VASP with a given DID?
  - id: updateVasp
    intent: Add a PII DID key to a VASP
    question: How do I add my Notabene PII DID key to a VASP?
  - id: getVaspForVault
    intent: Get the VASP assigned to a vault
    question: Which VASP is my vault assigned to?
  phrasing_ops: 9
  slug: fireblocks-travel-rule-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The TRLink API from Fireblocks — 24 operation(s) for trlink.
  name: Fireblocks TR Link API
  phrasing_intents:
  - id: createTRLinkCustomer
    intent: Create a TRLink customer
    question: How do I register my organization as a legal entity in TRLink?
  - id: getTRLinkCustomers
    intent: List TRLink customers
    question: Which legal entities are configured for Travel Rule compliance?
  - id: getTRLinkCustomerById
    intent: Get a TRLink customer
    question: What are the details of one TRLink customer?
  - id: updateTRLinkCustomer
    intent: Update a TRLink customer
    question: How do I change the address or date of incorporation on a TRLink customer?
  - id: deleteTRLinkCustomer
    intent: Delete a TRLink customer
    question: How do I delete a TRLink customer and its integrations?
  - id: getTRLinkCustomerIntegrations
    intent: List a TRLink customer's integrations
    question: Which TRSupport integrations are configured for a TRLink customer?
  - id: getTRLinkCustomerIntegrationById
    intent: Get a TRLink customer integration
    question: What are the details of one TRLink integration?
  - id: createTRLinkIntegration
    intent: Create a TRLink integration
    question: How do I create a TRLink integration with a partner?
  phrasing_ops: 28
  slug: fireblocks-trlink-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The User groups (Beta) API from Fireblocks — 2 operation(s) for user groups (beta).
  name: Fireblocks User groups (Beta) API
  phrasing_intents:
  - id: getUserGroups
    intent: List user groups
    question: Which user groups exist in my workspace?
  - id: createUserGroup
    intent: Create a user group
    question: How do I create a new user group?
  - id: getUserGroup
    intent: Get a user group
    question: How do I look up one user group by ID?
  - id: updateUserGroup
    intent: Update a user group
    question: How do I rename an existing user group?
  - id: deleteUserGroup
    intent: Delete a user group
    question: How do I delete a user group?
  phrasing_ops: 5
  slug: fireblocks-user-groups-beta-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Users API from Fireblocks — 1 operation(s) for users.
  name: Fireblocks Users API
  phrasing_intents:
  - id: getUsers
    intent: List users in the workspace
    question: Who are the users in my Fireblocks workspace?
  phrasing_ops: 1
  slug: fireblocks-users-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The UTXO Management (Beta) API from Fireblocks — 4 operation(s) for utxo management (beta).
  name: Fireblocks UTXO Management (Beta) API
  phrasing_intents:
  - id: updateUtxoLabels
    intent: Attach or detach labels on UTXOs
    question: How do I tag specific UTXOs in a vault account?
  - id: getVaultAssetUtxoSelectionConfig
    intent: Get UTXO selection strategy for a vault and asset
    question: Which UTXO selection strategy is set for one vault and asset?
  - id: upsertVaultAssetUtxoSelectionConfig
    intent: Set UTXO selection strategy for a vault and asset
    question: How do I make a vault and asset spend the smallest UTXOs first?
  - id: getUtxos
    intent: List unspent outputs (UTXOs)
    question: Which UTXOs are sitting in a vault account?
  - id: getUtxoSelectionConfig
    intent: Get the workspace UTXO selection strategy
    question: What UTXO selection strategy is configured at the workspace level?
  - id: upsertUtxoSelectionConfig
    intent: Set the workspace UTXO selection strategy
    question: How do I make every vault in my workspace spend the smallest UTXOs first?
  phrasing_ops: 6
  slug: fireblocks-utxo-management-beta-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Web3 connections API from Fireblocks — 3 operation(s) for web3 connections.
  name: Fireblocks Web3 connections API
  phrasing_intents:
  - id: get
    intent: List open Web3 connections
    question: Which wallets are connected to my Web3 connection?
  - id: create
    intent: Initiate a new Web3 connection
    question: How do I start a new Web3 connection?
  - id: submit
    intent: Approve or reject a Web3 connection request
    question: How do I accept a pending Web3 connection?
  - id: remove
    intent: Remove a Web3 connection
    question: How do I disconnect a Web3 connection?
  phrasing_ops: 4
  slug: fireblocks-web3-connections-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The whitelist ip addresses API from Fireblocks — 1 operation(s) for whitelist ip addresses.
  name: Fireblocks whitelist ip addresses API
  phrasing_intents:
  - id: getWhitelistIpAddresses
    intent: List the IP addresses whitelisted for an API key
    question: Which IP addresses are allowed to call the API key of a specific user?
  phrasing_ops: 1
  slug: fireblocks-whitelist-ip-addresses-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Workspace API from Fireblocks — 2 operation(s) for workspace.
  name: Fireblocks Workspace API
  phrasing_intents:
  - id: getWorkspace
    intent: Get my workspace
    question: Which workspace am I authenticated against?
  - id: freezeWorkspace
    intent: Freeze the workspace
    question: How do I freeze a workspace during a security breach?
  phrasing_ops: 2
  slug: fireblocks-workspace-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Workspace Status (Beta) API from Fireblocks — 1 operation(s) for workspace status (beta).
  name: Fireblocks Workspace Status (Beta) API
  phrasing_intents:
  - id: getWorkspaceStatus
    intent: Check the workspace status
    question: Is my workspace currently up and running?
  phrasing_ops: 1
  slug: fireblocks-workspace-status-beta-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Manage admin action requests that require approval from another administrator.
  name: Fireblocks Dynamic Admin Actions API
  slug: fireblocks-dynamic-adminactions-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Query usage analytics and event counts for your environment.
  name: Fireblocks Dynamic Analytics API
  slug: fireblocks-dynamic-analytics-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Manage first-party clients (CLI / MCP / demo / IDE plugins) authorized to act as a dashboard user. Surfaced under Profile → Authorized Clients.
  name: Fireblocks Dynamic Authorized Clients API
  slug: fireblocks-dynamic-authorizedclients-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Administer the business accounts (multi-operator wallet containers) that end users create in an environment.
  name: Fireblocks Dynamic Business Accounts API
  slug: fireblocks-dynamic-businessaccounts-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Configure captcha verification (provider, site key, secret key) for your environment.
  name: Fireblocks Dynamic Captcha API
  slug: fireblocks-dynamic-captcha-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Configure Chainalysis integration for blockchain address screening and risk assessment.
  name: Fireblocks Dynamic Chainalysis API
  slug: fireblocks-dynamic-chainalysis-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Manage the blockchain networks available for wallet connection in your environment.
  name: Fireblocks Dynamic Chains API
  slug: fireblocks-dynamic-chains-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Accept crypto payments and deposits from any wallet. Settle in any token you choose.
  name: Fireblocks Dynamic Checkout API
  slug: fireblocks-dynamic-checkout-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: OAuth 2.0 Device Authorization Grant flow (RFC 8628) used by first-party Dynamic clients (CLI, MCP server, demo apps, IDE plugins) to obtain a revocable, 30-day client JWT without ever seeing the user
  name: Fireblocks Dynamic Client Grant API
  slug: fireblocks-dynamic-clientgrant-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Define and manage custom metadata fields collected from users at sign-up or login.
  name: Fireblocks Dynamic Custom Fields API
  slug: fireblocks-dynamic-custom-fields-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Add and manage custom EVM-compatible networks beyond the built-in chain list.
  name: Fireblocks Dynamic Custom Networks API
  slug: fireblocks-dynamic-custom-networks-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Configure deep link URLs for mobile app integration with the Dynamic SDK.
  name: Fireblocks Dynamic Deeplink URLs API
  slug: fireblocks-dynamic-deeplinkurls-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Manage environments (live and sandbox) where your authentication configuration lives.
  name: Fireblocks Dynamic Environments API
  slug: fireblocks-dynamic-environments-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Browse the event log of actions performed within your environment.
  name: Fireblocks Dynamic Events API
  slug: fireblocks-dynamic-events-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Configure exchange integrations (Coinbase, Binance, etc.) for fiat on-ramp within your environment.
  name: Fireblocks Dynamic Exchanges API
  slug: fireblocks-dynamic-exchanges-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Export user and wallet data from your environment as downloadable files.
  name: Fireblocks Dynamic Exports API
  slug: fireblocks-dynamic-exports-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Configure external JWT providers so existing auth tokens can be used with Dynamic.
  name: Fireblocks Dynamic External JWT API
  slug: fireblocks-dynamic-externaljwt-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Query aggregated analytics and paginated transaction lists for the Flow product.
  name: Fireblocks Dynamic Flow Analytics API
  slug: fireblocks-dynamic-flowanalytics-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Query billing summaries and paginated transaction lists for sponsored (gasless) transactions.
  name: Fireblocks Dynamic Gasless API
  slug: fireblocks-dynamic-gasless-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Define access gates that restrict environment entry to users who meet specific criteria.
  name: Fireblocks Dynamic Gates API
  slug: fireblocks-dynamic-gates-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Control which users and roles can access and operate global wallets.
  name: Fireblocks Dynamic Global Wallet Access Control API
  slug: fireblocks-dynamic-globalwalletaccesscontrol-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Configure which environments can access and use global wallets.
  name: Fireblocks Dynamic Global Wallet Connections API
  slug: fireblocks-dynamic-globalwalletconnections-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Manage global wallets shared across multiple environments in an organization.
  name: Fireblocks Dynamic Global Wallets API
  slug: fireblocks-dynamic-globalwallets-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Manage invitation links that grant specific external users access to your environment.
  name: Fireblocks Dynamic Invites API
  slug: fireblocks-dynamic-invites-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Verify a business's identity via AI Prise passthrough and check KYB tier status.
  name: Fireblocks Dynamic Kyb API
  slug: fireblocks-dynamic-kyb-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Manage team members and their roles within an organization.
  name: Fireblocks Dynamic Members API
  slug: fireblocks-dynamic-members-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Manage MFA enrollment and verification for individual users.
  name: Fireblocks Dynamic Mfa API
  slug: fireblocks-dynamic-mfa-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Configure name service integrations (ENS, Unstoppable Domains, etc.) for human-readable wallet addresses.
  name: Fireblocks Dynamic Name Services API
  slug: fireblocks-dynamic-nameservices-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Manage organizations — the top-level container for all environments and projects.
  name: Fireblocks Dynamic Organizations API
  slug: fireblocks-dynamic-organizations-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Read and update organization-level settings such as approval workflow configuration.
  name: Fireblocks Dynamic Organization Settings API
  slug: fireblocks-dynamic-organizationsettings-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Configure allowed origins (CORS) for SDK and API access to your environment.
  name: Fireblocks Dynamic Origins API
  slug: fireblocks-dynamic-origins-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Manage projects that group related environments under an organization.
  name: Fireblocks Dynamic Projects API
  slug: fireblocks-dynamic-projects-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: List, enable, disable, and configure authentication providers (OAuth, email, wallet, SMS, etc.) for your environment.
  name: Fireblocks Dynamic Providers API
  slug: fireblocks-dynamic-providers-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: 'Author per-provider address screening policies that map TRM and Chainalysis signals to block, alert, or allow, plus per-address exceptions. The sanctions floor sits underneath every policy and is not '
  name: Fireblocks Dynamic Screening Policies API
  slug: fireblocks-dynamic-screeningpolicies-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: SDK-facing endpoints consumed by embedded Dynamic clients.
  name: Fireblocks Dynamic SDK API
  slug: fireblocks-dynamic-sdk-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Manage SDK view configurations that customize the appearance of Dynamic modals and flows.
  name: Fireblocks Dynamic SDK Views API
  slug: fireblocks-dynamic-sdk-views-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Server-side SDK endpoints authenticated by environment API tokens.
  name: Fireblocks Dynamic Server API
  slug: fireblocks-dynamic-server-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: View and revoke active user sessions within an environment.
  name: Fireblocks Dynamic Sessions API
  slug: fireblocks-dynamic-sessions-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Manage test accounts used for automated testing and QA within an environment.
  name: Fireblocks Dynamic Test Account API
  slug: fireblocks-dynamic-testaccount-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Create and manage API tokens used to authenticate requests to the Dynamic API.
  name: Fireblocks Dynamic Tokens API
  slug: fireblocks-dynamic-tokens-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: List, search, and manage authenticated users within an environment.
  name: Fireblocks Dynamic Users API
  slug: fireblocks-dynamic-users-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Track and query user visit activity within your environment.
  name: Fireblocks Dynamic Visits API
  slug: fireblocks-dynamic-visits-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Wallet-as-a-Service endpoints for creating and managing embedded wallets.
  name: Fireblocks Dynamic Waas API
  slug: fireblocks-dynamic-waas-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Configure WalletConnect integration settings for your environment.
  name: Fireblocks Dynamic Wallet Connect API
  slug: fireblocks-dynamic-walletconnect-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: View and manage wallets linked to users in your environment.
  name: Fireblocks Dynamic Wallets API
  slug: fireblocks-dynamic-wallets-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Create and manage webhooks to receive real-time events (user.created, wallet.linked, etc.) at your endpoint.
  name: Fireblocks Dynamic Webhooks API
  slug: fireblocks-dynamic-webhooks-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: List yield vaults registered for your environment.
  name: Fireblocks Dynamic Yield API
  slug: fireblocks-dynamic-yield-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: The Zendesk API from Fireblocks, for zendesk.
  name: Fireblocks Dynamic Zendesk API
  slug: fireblocks-dynamic-zendesk-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Manage allowlists to control which wallet addresses or email addresses can access your environment.
  name: Fireblocks Dynamic Allow Lists API
  slug: fireblocks-dynamic-allow-lists-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Configure custom hostnames for white-labeling the Dynamic authentication experience.
  name: Fireblocks Dynamic Custom Hostnames API
  slug: fireblocks-dynamic-custom-hostnames-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Configure multi-factor authentication (MFA) policies for your organization.
  name: Fireblocks Dynamic MFA Settings API
  slug: fireblocks-dynamic-mfa-settings-api
- baseURL: https://app.dynamicauth.com/api/v0
  baseurl_source: declared
  description: Create and manage user-scoped API tokens for programmatic access on behalf of a user.
  name: Fireblocks Dynamic User API Tokens API
  slug: fireblocks-dynamic-user-api-tokens-api
artifact_total: 481
asyncapis:
- description: ''
  name: Fireblocks Webhooks
  slug: fireblocks-webhooks
collections:
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests API
  slug: postman-fireblocks-approval-requests-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Blockchains & Assets API
  slug: postman-fireblocks-blockchains-assets-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Compliance API
  slug: postman-fireblocks-compliance-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Connected Accounts (Beta) API
  slug: postman-fireblocks-connected-accounts-beta-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Contract Interactions API
  slug: postman-fireblocks-contract-interactions-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Contract Templates API
  slug: postman-fireblocks-contract-templates-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Cosigners (Beta) API
  slug: postman-fireblocks-cosigners-beta-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests dApp Connections API
  slug: postman-fireblocks-dapp-connections-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Deployed Contracts API
  slug: postman-fireblocks-deployed-contracts-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Exchange Accounts API
  slug: postman-fireblocks-exchange-accounts-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Fiat Accounts API
  slug: postman-fireblocks-fiat-accounts-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Fireblocks Network API
  slug: postman-fireblocks-fireblocks-network-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Gas Station API
  slug: postman-fireblocks-gas-station-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Job Management API
  slug: postman-fireblocks-job-management-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Key Link API
  slug: postman-fireblocks-key-link-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Keys (Beta) API
  slug: postman-fireblocks-keys-beta-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests NFTs API
  slug: postman-fireblocks-nfts-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Off Exchange API
  slug: postman-fireblocks-off-exchange-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Payments - Flows API
  slug: postman-fireblocks-payments-flows-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Payments - Payout API
  slug: postman-fireblocks-payments-payout-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Policy Editor (Beta) API
  slug: postman-fireblocks-policy-editor-beta-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Policy Editor V2 (Beta) API
  slug: postman-fireblocks-policy-editor-v2-beta-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Smart Transfers API
  slug: postman-fireblocks-smart-transfers-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Staking API
  slug: postman-fireblocks-staking-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Tags API
  slug: postman-fireblocks-tags-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Tokenization API
  slug: postman-fireblocks-tokenization-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Trading (Beta) API
  slug: postman-fireblocks-trading-beta-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Transactions API
  slug: postman-fireblocks-transactions-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Vaults API
  slug: postman-fireblocks-vaults-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Webhooks API
  slug: postman-fireblocks-webhooks-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Webhooks V2 API
  slug: postman-fireblocks-webhooks-v2-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Whitelisted Contracts API
  slug: postman-fireblocks-whitelisted-contracts-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Whitelisted External Wallets API
  slug: postman-fireblocks-whitelisted-external-wallets-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Whitelisted Internal Wallets API
  slug: postman-fireblocks-whitelisted-internal-wallets-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Workspace Management API
  slug: postman-fireblocks-workspace-management-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests API
  slug: open-fireblocks-approval-requests-api
- collection_type: open
  name: Fireblocks Blockchains and Assets API
  slug: open-fireblocks-assets-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Blockchains & Assets API
  slug: open-fireblocks-blockchains-assets-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Compliance API
  slug: open-fireblocks-compliance-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Connected Accounts (Beta) API
  slug: open-fireblocks-connected-accounts-beta-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Contract Interactions API
  slug: open-fireblocks-contract-interactions-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Contract Templates API
  slug: open-fireblocks-contract-templates-api
- collection_type: open
  name: Fireblocks Smart Contracts API
  slug: open-fireblocks-contracts-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Cosigners (Beta) API
  slug: open-fireblocks-cosigners-beta-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests dApp Connections API
  slug: open-fireblocks-dapp-connections-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Deployed Contracts API
  slug: open-fireblocks-deployed-contracts-api
- collection_type: open
  name: Dynamic API
  slug: open-fireblocks-dynamic
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Exchange Accounts API
  slug: open-fireblocks-exchange-accounts-api
- collection_type: open
  name: Fireblocks Exchange and Fiat Accounts API
  slug: open-fireblocks-exchange-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Fiat Accounts API
  slug: open-fireblocks-fiat-accounts-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Fireblocks Network API
  slug: open-fireblocks-fireblocks-network-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Gas Station API
  slug: open-fireblocks-gas-station-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Job Management API
  slug: open-fireblocks-job-management-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Key Link API
  slug: open-fireblocks-key-link-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Keys (Beta) API
  slug: open-fireblocks-keys-beta-api
- collection_type: open
  name: Fireblocks Network and Off-Exchange API
  slug: open-fireblocks-network-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests NFTs API
  slug: open-fireblocks-nfts-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Off Exchange API
  slug: open-fireblocks-off-exchange-api
- collection_type: open
  name: Fireblocks Payments API
  slug: open-fireblocks-payments-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Payments - Flows API
  slug: open-fireblocks-payments-flows-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Payments - Payout API
  slug: open-fireblocks-payments-payout-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Policy Editor (Beta) API
  slug: open-fireblocks-policy-editor-beta-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Policy Editor V2 (Beta) API
  slug: open-fireblocks-policy-editor-v2-beta-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Smart Transfers API
  slug: open-fireblocks-smart-transfers-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Staking API
  slug: open-fireblocks-staking-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Tags API
  slug: open-fireblocks-tags-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Tokenization API
  slug: open-fireblocks-tokenization-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Trading (Beta) API
  slug: open-fireblocks-trading-beta-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Transactions API
  slug: open-fireblocks-transactions-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Vaults API
  slug: open-fireblocks-vaults-api
- collection_type: open
  name: Fireblocks Whitelisted Wallets API
  slug: open-fireblocks-wallets-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Webhooks API
  slug: open-fireblocks-webhooks-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Webhooks V2 API
  slug: open-fireblocks-webhooks-v2-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Whitelisted Contracts API
  slug: open-fireblocks-whitelisted-contracts-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Whitelisted External Wallets API
  slug: open-fireblocks-whitelisted-external-wallets-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Whitelisted Internal Wallets API
  slug: open-fireblocks-whitelisted-internal-wallets-api
- collection_type: open
  name: Fireblocks Workspace Management API
  slug: open-fireblocks-workspace-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Workspace Management API
  slug: open-fireblocks-workspace-management-api
common:
- group: commercial
  href: https://artifacts.apis.io/fireblocks/finops/fireblocks-finops.yml
  title: ''
  type: FinOps
  url: finops/fireblocks-finops.yml
- group: operate
  href: https://artifacts.apis.io/fireblocks/rate-limits/fireblocks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fireblocks-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fireblocks/plans/fireblocks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fireblocks-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fireblocks/rules/fireblocks-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/fireblocks-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/fireblocks/rules/fireblocks-fireblocks-network-link-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/fireblocks-fireblocks-network-link-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/fireblocks/vocabulary/fireblocks-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fireblocks-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fireblocks/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fireblocks/asyncapi/fireblocks-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fireblocks-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fireblocks/data-model/fireblocks-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fireblocks-data-model.yml
- group: design
  href: https://artifacts.apis.io/fireblocks/conventions/fireblocks-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fireblocks-conventions.yml
- group: design
  href: https://artifacts.apis.io/fireblocks/conventions/fireblocks-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fireblocks-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.fireblocks.com/
- group: operate
  href: https://artifacts.apis.io/fireblocks/lifecycle/fireblocks-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/fireblocks-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fireblocks/lifecycle/fireblocks-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fireblocks-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fireblocks/errors/fireblocks-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fireblocks-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fireblocks/conformance/fireblocks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fireblocks-conformance.yml
- group: other
  href: https://artifacts.apis.io/fireblocks/overlays/fireblocks-admin-quorum-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fireblocks-admin-quorum-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/fireblocks/llms/fireblocks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fireblocks-llms.txt
- group: other
  href: https://artifacts.apis.io/fireblocks/a2a/fireblocks-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/fireblocks-a2a.yml
- group: auth
  href: https://artifacts.apis.io/fireblocks/well-known/fireblocks-academy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fireblocks-academy-security.txt
- group: agent
  href: https://artifacts.apis.io/fireblocks/well-known/fireblocks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fireblocks-well-known.yml
- group: other
  href: https://artifacts.apis.io/fireblocks/hosts/fireblocks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fireblocks-hosts.yml
- group: build
  href: https://artifacts.apis.io/fireblocks/integrations/fireblocks-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/fireblocks-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fireblocks/vendors/fireblocks-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fireblocks-vendors.yml
- group: build
  href: https://artifacts.apis.io/fireblocks/packages/fireblocks-packages.yml
  title: ''
  type: Packages
  url: packages/fireblocks-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.fireblocks.com/platforms/security
- group: other
  title: ''
  type: Leadership
  url: https://www.fireblocks.com/team
- group: docs
  title: ''
  type: APIReference
  url: https://developers.fireblocks.com/reference/monitoring-transaction-status
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fireblocks.com/pricing
- group: company
  title: ''
  type: Website
  url: https://www.fireblocks.com/
- group: other
  href: https://artifacts.apis.io/fireblocks/capabilities/fireblocks-capability-edges.yml
  title: fireblocks Business Capability Map
  type: CapabilityMap
  url: capabilities/fireblocks-capability-edges.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.fireblocks.com/changelog
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/fireblocks/overview
- group: agent
  href: https://artifacts.apis.io/fireblocks/agentic-access/fireblocks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fireblocks-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fireblocks/security/fireblocks-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fireblocks-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fireblocks/security/fireblocks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fireblocks-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fireblocks/authentication/fireblocks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fireblocks-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.fireblocks.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.fireblocks.com
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.fireblocks.com/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://developers.fireblocks.com/reference/api-overview
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fireblocks.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fireblocks
- group: docs
  title: Fireblocks OpenAPI Spec
  type: OpenAPI
  url: https://github.com/fireblocks/fireblocks-openapi-spec
- group: docs
  title: Fireblocks NCW OpenAPI Spec
  type: OpenAPI
  url: https://github.com/fireblocks/fireblocks-ncw-open-api-spec
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fireblocks.io
- group: company
  title: ''
  type: About
  url: https://www.fireblocks.com/about
- group: operate
  title: ''
  type: ContactForm
  url: https://www.fireblocks.com/contact
- group: company
  title: ''
  type: Careers
  url: https://www.fireblocks.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fireblocks.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fireblocks.com/legal/privacy-notice
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.fireblocks.com/
- group: company
  title: ''
  type: Blog
  url: https://www.fireblocks.com/blog/
- group: company
  title: ''
  type: News
  url: https://www.fireblocks.com/newsroom/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fireblocks/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/fireblocks
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/Fireblocks
- group: other
  title: Customer Stories
  type: CaseStudies
  url: https://www.fireblocks.com/customer-stories/
- group: other
  title: ''
  type: Events
  url: https://www.fireblocks.com/events/
- group: learn
  title: ''
  type: Training
  url: https://academy.fireblocks.com/
- group: build
  title: TypeScript / JavaScript SDK
  type: SDKs
  url: https://github.com/fireblocks/fireblocks-sdk-js
- group: build
  title: TypeScript SDK (next-gen)
  type: SDKs
  url: https://github.com/fireblocks/ts-sdk
- group: build
  title: Python SDK
  type: SDKs
  url: https://github.com/fireblocks/fireblocks-sdk-py
- group: build
  title: Python SDK (next-gen)
  type: SDKs
  url: https://github.com/fireblocks/py-sdk
- group: build
  title: Java SDK
  type: SDKs
  url: https://github.com/fireblocks/java-sdk
- group: build
  title: EIP-1193 Web3 Provider
  type: SDKs
  url: https://github.com/fireblocks/fireblocks-web3-provider
- group: build
  title: Hardhat plugin
  type: SDKs
  url: https://github.com/fireblocks/hardhat-fireblocks
- group: build
  title: DeFi SDK
  type: SDKs
  url: https://github.com/fireblocks/fireblocks-defi-sdk
- group: build
  title: DeFi Python SDK
  type: SDKs
  url: https://github.com/fireblocks/fireblocks-defi-sdk-py
- group: build
  title: JSON-RPC adapter
  type: SDKs
  url: https://github.com/fireblocks/fireblocks-json-rpc
- group: build
  title: Solana Web3.js adapter
  type: SDKs
  url: https://github.com/fireblocks/solana-web3-adapter
- group: build
  title: XRPL SDK
  type: SDKs
  url: https://github.com/fireblocks/fireblocks-xrp-sdk
- group: build
  title: Hedera SDK
  type: SDKs
  url: https://github.com/fireblocks/hbar-fireblocks-sdk
- group: build
  title: Cardano RAW SDK
  type: SDKs
  url: https://github.com/fireblocks/cardano-raw-sdk
- group: build
  title: Movement SDK
  type: SDKs
  url: https://github.com/fireblocks/move-fireblocks-sdk
- group: build
  title: Stacks SDK
  type: SDKs
  url: https://github.com/fireblocks/stacks-fireblocks-sdk
- group: build
  title: Seismic SDK
  type: SDKs
  url: https://github.com/fireblocks/seismic-sdk
- group: build
  title: Fireblocks CLI
  type: CLI
  url: https://github.com/fireblocks/fireblocks-cli
- group: build
  title: Fireblocks CLI (Homebrew tap)
  type: CLI
  url: https://github.com/fireblocks/homebrew-fireblocks-cli
- group: build
  title: Fireblocks Recovery Utility
  type: Tools
  url: https://github.com/fireblocks/recovery
- group: build
  title: Key Recovery Tool
  type: Tools
  url: https://github.com/fireblocks/fireblocks-key-recovery-tool
- group: build
  title: On-prem agent for external key management
  type: Tools
  url: https://github.com/fireblocks/fireblocks-agent
- group: build
  title: Fireblocks MCP Server
  type: Tools
  url: https://github.com/fireblocks/fireblocks-mcp
- group: build
  title: x402 Payment Facilitator
  type: Tools
  url: https://github.com/fireblocks/x402-facilitator
- group: build
  title: x402 Payment Agent
  type: Tools
  url: https://github.com/fireblocks/x402-agent
- group: build
  title: MPC Cryptography Library
  type: Tools
  url: https://github.com/fireblocks/mpc-lib
- group: build
  title: Developers Hub (mono-repo of snippets)
  type: CodeExamples
  url: https://github.com/fireblocks/developers-hub
- group: build
  title: Retail Demo Application
  type: CodeExamples
  url: https://github.com/fireblocks/retail-demo
- group: build
  title: Tokenization Lab
  type: CodeExamples
  url: https://github.com/fireblocks/tokenization-lab
- group: build
  title: NCW Web Demo
  type: CodeExamples
  url: https://github.com/fireblocks/ncw-web-demo
- group: build
  title: NCW Web Demo V2
  type: CodeExamples
  url: https://github.com/fireblocks/ncw-web-demo-v2
- group: build
  title: NCW Backend Demo
  type: CodeExamples
  url: https://github.com/fireblocks/ncw-backend-demo
- group: build
  title: NCW Android Demo
  type: CodeExamples
  url: https://github.com/fireblocks/android-ncw-demo
- group: build
  title: NCW iOS SDK
  type: SDKs
  url: https://github.com/fireblocks/ncw-ios-sdk
- group: build
  title: NCW iOS Demo
  type: CodeExamples
  url: https://github.com/fireblocks/ncw-ios-demo
- group: build
  title: React Native NCW SDK
  type: SDKs
  url: https://github.com/fireblocks/react-native-ncw-sdk
- group: build
  title: Embedded Wallets iOS SDK
  type: SDKs
  url: https://github.com/fireblocks/ew-ios-sdk
- group: build
  title: Embedded Wallets Node Demo
  type: CodeExamples
  url: https://github.com/fireblocks/ew-node-demo
- group: build
  title: Embedded Wallets Backend Demo
  type: CodeExamples
  url: https://github.com/fireblocks/ew-backend-demo
- group: build
  title: API Cosigner Callback Handler Boilerplate
  type: CodeExamples
  url: https://github.com/fireblocks/plugin-based-callback-handler
- group: build
  title: BTC RAW TX Validation
  type: CodeExamples
  url: https://github.com/fireblocks/btc_tx_validation
- group: build
  title: ETH RAW TX Validation
  type: CodeExamples
  url: https://github.com/fireblocks/eth_tx_validation
- group: commercial
  title: ''
  type: Plans
  url: https://plans/fireblocks-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://rate-limits/fireblocks-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://finops/fireblocks-finops.yml
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/fireblocks/fireblocks-network-link/blob/b2b60ccd079efe2f3ec327a632850791cddb9ee6/v2/openapi/fireblocks-openapi-ruleset.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.fireblocks.com/developers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dynamic-labs
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dynamic.xyz
created: '2026-05-25'
description: Fireblocks is an institutional digital-asset and stablecoin infrastructure company providing MPC-secured custody, wallets (custodial and non-custodial / embedded), payments, tokenization, staking, smart contracts, off-exchange settlement, and DeFi security to trading firms, fintechs, exchanges, payment service providers, banks, financial institutions, and Web3 companies. The Fireblocks REST API exposes 236+ operations across 15 surface areas — Vaults, Transactions, Wallets, Assets, Exchange, Tokenization, Contracts, Staking, NFTs, Payments, Network/Off-Exchange, Compliance, Gas Station, Workspace Management, and Webhooks — alongside the separate Non-Custodial Wallet (NCW) API for embedded wallets.
features:
- Institutional-grade digital-asset custody secured by Multi-Party Computation (MPC)
- Vault account hierarchy with 100+ blockchains and 1000s of assets supported
- Workspace Policy Engine — quorum-based transaction authorization rules
- Webhooks V2 with replay-from-history and RSA-SHA512 signature verification
- Fireblocks Network — point-to-point connectivity layer between Fireblocks workspaces and exchanges
- Off-Exchange — collateral remains in MPC custody while mirroring balances to exchanges
- Tokenization Engine — deploy/mint/burn fungible tokens and stablecoins across chains (3-30 bps on AUC)
- Staking — managed validators for ETH, SOL, ADA, DOT, KSM, NEAR, TEZOS, MATIC, and more
- Smart Transfers — atomic multi-leg asset settlement between two counterparties
- Payments Platform and Agentic Payments Suite (agent-initiated payments)
- Embedded Wallets / Non-Custodial Wallets (NCW) — wallet-as-a-service with mobile and web SDKs
- Gas Station — auto-fuel native-asset balances so contract calls don't fail for lack of gas
- dApp Connections via WalletConnect with full policy-engine + simulation protection
- DeFi security suite — transaction simulation, contract whitelisting, dApp protection
- Travel Rule (FATF R.16) compliance with TRLink partner integrations
- AML transaction screening with Chainalysis / Elliptic / TRM Labs integration
- Compliance & AML integrations, address registry, screening events
- Multi-language SDKs — TypeScript (fireblocks-sdk-js, ts-sdk), Python (fireblocks-sdk-py, py-sdk), Java
- EIP-1193 Web3 provider, Hardhat plugin, Solana web3.js adapter
- Chain-specific SDKs for XRPL, Hedera, Cardano, Movement, Stacks, Seismic
- Fireblocks CLI plus Homebrew tap
- Fireblocks Agent — on-prem external key management
- Fireblocks MCP Server for AI agents
- x402 Payment Facilitator and x402 Agent for HTTP 402 micropayments
- Open-source MPC cryptography library (mpc-lib)
- Recovery Utility and Key Recovery Tool for disaster recovery
- JWT signing with RSA 4096 private key — per-request token with body-hash claim
- Sandbox environment with pre-funded test assets and communal test co-signer
- 'Production and Sandbox base URLs: https://api.fireblocks.io/v1, https://sandbox-api.fireblocks.io/v1'
- 'Pricing tiers: Developer Sandbox (free), Essentials ($699/mo + $1M outbound), Pro (from $18k/yr), Enterprise, Enterprise+'
finops:
- has_sources: true
  method: derived
  name: Fireblocks Finops
  primary_unit: workspace
  service_category: ''
  slug: fireblocks-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fireblocks.png
json_schemas:
- name: AbiFunction
  property_count: 6
  slug: fireblocks-abi-function
- name: AccessRegistryCurrentStateResponse-2
  property_count: 4
  slug: fireblocks-access-registry-current-state-response-2
- name: AddAbiRequestDto
  property_count: 4
  slug: fireblocks-add-abi-request-dto
- name: AddAssetToExternalWalletRequest
  property_count: 0
  slug: fireblocks-add-asset-to-external-wallet-request
- name: AddCollateralRequestBody
  property_count: 2
  slug: fireblocks-add-collateral-request-body
- name: AddConnectedAccountRequest
  property_count: 7
  slug: fireblocks-add-connected-account-request
- name: AddContractAssetRequest
  property_count: 2
  slug: fireblocks-add-contract-asset-request
- name: AddCosignerRequest
  property_count: 3
  slug: fireblocks-add-cosigner-request
- name: AddCosignerResponse
  property_count: 4
  slug: fireblocks-add-cosigner-response
- name: AddExchangeAccountRequest
  property_count: 5
  slug: fireblocks-add-exchange-account-request
- name: AddressBalancePagedResponse-2
  property_count: 4
  slug: fireblocks-address-balance-paged-response-2
- name: AddressRegistryCreateProofOfOwnershipResponse
  property_count: 4
  slug: fireblocks-address-registry-create-proof-of-ownership-response
- name: AddressRegistryLegalEntity
  property_count: 7
  slug: fireblocks-address-registry-legal-entity
- name: AddressRegistryVerifyProofOfOwnershipRequest
  property_count: 4
  slug: fireblocks-address-registry-verify-proof-of-ownership-request
- name: ApiKey
  property_count: 3
  slug: fireblocks-api-key
- name: ApiToken
  property_count: 5
  slug: fireblocks-api-token
- name: ApprovalRequestItem
  property_count: 4
  slug: fireblocks-approval-request-item
- name: ApprovalRequest
  property_count: 3
  slug: fireblocks-approval-request
- name: ApproveApprovalRequest
  property_count: 2
  slug: fireblocks-approve-approval-request
- name: AssetPriceResponse
  property_count: 5
  slug: fireblocks-asset-price-response
- name: AssetResponse
  property_count: 4
  slug: fireblocks-asset-response
- name: Asset
  property_count: 12
  slug: fireblocks-asset
- name: AttachDetachUtxoLabelsRequest
  property_count: 3
  slug: fireblocks-attach-detach-utxo-labels-request
- name: AttachDetachUtxoLabelsResponse
  property_count: 1
  slug: fireblocks-attach-detach-utxo-labels-response
- name: BalanceHistoryPagedResponse-2
  property_count: 4
  slug: fireblocks-balance-history-paged-response-2
- name: BlockchainDeclaredProperties
  property_count: 20
  slug: fireblocks-blockchain-declared-properties
- name: BlockchainResponse
  property_count: 6
  slug: fireblocks-blockchain-response
- name: BulkSigningKeyJob
  property_count: 10
  slug: fireblocks-bulk-signing-key-job
- name: ByorkConfigResponse
  property_count: 7
  slug: fireblocks-byork-config-response
- name: CallAccepted
  property_count: 2
  slug: fireblocks-call-accepted
- name: CantonCall
  property_count: 0
  slug: fireblocks-canton-call
- name: CollectionMintRequestDto
  property_count: 7
  slug: fireblocks-collection-mint-request-dto
- name: ConsoleUser
  property_count: 8
  slug: fireblocks-console-user
- name: ContactsPagedResponse
  property_count: 3
  slug: fireblocks-contacts-paged-response
- name: ContractAbiResponseDto
  property_count: 2
  slug: fireblocks-contract-abi-response-dto
- name: ContractAddressResponse
  property_count: 1
  slug: fireblocks-contract-address-response
- name: ContractDataDecodeRequest
  property_count: 3
  slug: fireblocks-contract-data-decode-request
- name: ContractDataDecodedResponse
  property_count: 2
  slug: fireblocks-contract-data-decoded-response
- name: ContractDeployRequest
  property_count: 6
  slug: fireblocks-contract-deploy-request
- name: ContractTemplateDto
  property_count: 14
  slug: fireblocks-contract-template-dto
- name: ContractUploadRequest
  property_count: 10
  slug: fireblocks-contract-upload-request
- name: ContractWithAbiDto
  property_count: 7
  slug: fireblocks-contract-with-abi-dto
- name: ConvertAssetsRequest
  property_count: 3
  slug: fireblocks-convert-assets-request
- name: Cosigner
  property_count: 5
  slug: fireblocks-cosigner
- name: CosignersPaginatedResponse
  property_count: 2
  slug: fireblocks-cosigners-paginated-response
- name: CounterpartyGroup
  property_count: 7
  slug: fireblocks-counterparty-group
- name: CreateApiTokenRequest
  property_count: 2
  slug: fireblocks-create-api-token-request
- name: CreateAPIUser
  property_count: 5
  slug: fireblocks-create-apiuser
- name: CreateBlockchainRequest
  property_count: 1
  slug: fireblocks-create-blockchain-request
- name: CreateBlockchainResponse
  property_count: 2
  slug: fireblocks-create-blockchain-response
- name: CreateBulkSigningKeys
  property_count: 2
  slug: fireblocks-create-bulk-signing-keys
- name: CreateConnectionRequest
  property_count: 0
  slug: fireblocks-create-connection-request
- name: CreateConnectionResponse
  property_count: 2
  slug: fireblocks-create-connection-response
- name: CreateConsoleUser
  property_count: 4
  slug: fireblocks-create-console-user
- name: CreateContractRequest
  property_count: 1
  slug: fireblocks-create-contract-request
- name: CreateEarnActionRequest
  property_count: 4
  slug: fireblocks-create-earn-action-request
- name: CreateInternalWalletAssetRequest
  property_count: 2
  slug: fireblocks-create-internal-wallet-asset-request
- name: CreateMultichainTokenRequest
  property_count: 8
  slug: fireblocks-create-multichain-token-request
- name: CreateNetworkIdRequest
  property_count: 2
  slug: fireblocks-create-network-id-request
- name: CreateOrderRequest
  property_count: 7
  slug: fireblocks-create-order-request
- name: CreatePayoutRequest
  property_count: 2
  slug: fireblocks-create-payout-request
- name: CreateQuote
  property_count: 10
  slug: fireblocks-create-quote
- name: CreateReportRequest
  property_count: 0
  slug: fireblocks-create-report-request
- name: CreateReportResponse
  property_count: 1
  slug: fireblocks-create-report-response
- name: CreateSigningKeyDto
  property_count: 4
  slug: fireblocks-create-signing-key-dto
- name: CreateTagRequest
  property_count: 6
  slug: fireblocks-create-tag-request
- name: CreateTempoTransferRequest
  property_count: 23
  slug: fireblocks-create-tempo-transfer-request
- name: CreateTempoTransferResponse
  property_count: 2
  slug: fireblocks-create-tempo-transfer-response
- name: CreateTokenRequestDto
  property_count: 10
  slug: fireblocks-create-token-request-dto
- name: CreateTransactionResponse
  property_count: 3
  slug: fireblocks-create-transaction-response
- name: CreateUserGroupResponse
  property_count: 4
  slug: fireblocks-create-user-group-response
- name: CreateValidationKeyResponseDto
  property_count: 4
  slug: fireblocks-create-validation-key-response-dto
- name: CreateWalletRequest
  property_count: 2
  slug: fireblocks-create-wallet-request
- name: CreateWebhookOauthRequest
  property_count: 9
  slug: fireblocks-create-webhook-oauth-request
- name: CreateWebhookRequest
  property_count: 7
  slug: fireblocks-create-webhook-request
- name: CreateWorkflowConfigurationRequest
  property_count: 4
  slug: fireblocks-create-workflow-configuration-request
- name: CreateWorkflowExecutionRequest
  property_count: 4
  slug: fireblocks-create-workflow-execution-request
- name: Delegation
  property_count: 18
  slug: fireblocks-delegation
- name: DelegationSummary
  property_count: 4
  slug: fireblocks-delegation-summary
- name: DeleteApprovalApiKeyResponse
  property_count: 1
  slug: fireblocks-delete-approval-api-key-response
- name: DeployLayerZeroAdaptersRequest
  property_count: 7
  slug: fireblocks-deploy-layer-zero-adapters-request
- name: DeployedContractResponseDto
  property_count: 9
  slug: fireblocks-deployed-contract-response-dto
- name: DeployedContractsPaginatedResponse
  property_count: 2
  slug: fireblocks-deployed-contracts-paginated-response
- name: DispatchPayoutResponse
  property_count: 1
  slug: fireblocks-dispatch-payout-response
- name: DraftReviewAndValidationResponse
  property_count: 2
  slug: fireblocks-draft-review-and-validation-response
- name: EditGasStationConfigurationResponse
  property_count: 1
  slug: fireblocks-edit-gas-station-configuration-response
- name: EmbeddedWalletAddressDetails
  property_count: 16
  slug: fireblocks-embedded-wallet-address-details
- name: EmbeddedWalletAssetBalance
  property_count: 9
  slug: fireblocks-embedded-wallet-asset-balance
- name: EmbeddedWalletAssetResponse
  property_count: 17
  slug: fireblocks-embedded-wallet-asset-response
- name: EmbeddedWalletDeviceKeySetupResponse
  property_count: 4
  slug: fireblocks-embedded-wallet-device-key-setup-response
- name: EmbeddedWalletSetupStatusResponse
  property_count: 3
  slug: fireblocks-embedded-wallet-setup-status-response
- name: ExchangeAccount
  property_count: 9
  slug: fireblocks-exchange-account
- name: ExchangeAsset
  property_count: 10
  slug: fireblocks-exchange-asset
- name: ExchangeSettlementTransactionsResponse
  property_count: 2
  slug: fireblocks-exchange-settlement-transactions-response
- name: ExternalWalletAsset
  property_count: 8
  slug: fireblocks-external-wallet-asset
- name: FetchAbiRequestDto
  property_count: 2
  slug: fireblocks-fetch-abi-request-dto
- name: FiatAccount
  property_count: 5
  slug: fireblocks-fiat-account
- name: GasStationConfiguration
  property_count: 3
  slug: fireblocks-gas-station-configuration
- name: GasStationPropertiesResponse
  property_count: 2
  slug: fireblocks-gas-station-properties-response
- name: GenieChatMessage
  property_count: 5
  slug: fireblocks-genie-chat-message
- name: GenieCreateSessionResponse
  property_count: 3
  slug: fireblocks-genie-create-session-response
- name: GenieSendMessageRequest
  property_count: 1
  slug: fireblocks-genie-send-message-request
- name: GetActionResponse
  property_count: 12
  slug: fireblocks-get-action-response
- name: GetActionsResponse
  property_count: 4
  slug: fireblocks-get-actions-response
- name: GetAPIUsersResponse
  property_count: 1
  slug: fireblocks-get-apiusers-response
- name: GetAuditLogsResponse
  property_count: 3
  slug: fireblocks-get-audit-logs-response
- name: GetBillingInfoResponse
  property_count: 2
  slug: fireblocks-get-billing-info-response
- name: GetConnectionsResponse
  property_count: 2
  slug: fireblocks-get-connections-response
- name: GetConsoleUsersResponse
  property_count: 1
  slug: fireblocks-get-console-users-response
- name: GetContractsResponse
  property_count: 0
  slug: fireblocks-get-contracts-response
- name: GetDeployableAddressRequest
  property_count: 4
  slug: fireblocks-get-deployable-address-request
- name: GetExternalWalletsResponse
  property_count: 0
  slug: fireblocks-get-external-wallets-response
- name: GetFindingsExternalResponse
  property_count: 3
  slug: fireblocks-get-findings-external-response
- name: GetMpcKeysResponse
  property_count: 2
  slug: fireblocks-get-mpc-keys-response
- name: GetNFTsResponse
  property_count: 2
  slug: fireblocks-get-nfts-response
- name: GetOpportunitiesResponse
  property_count: 4
  slug: fireblocks-get-opportunities-response
- name: GetOwnershipTokensResponse
  property_count: 2
  slug: fireblocks-get-ownership-tokens-response
- name: GetPagedExchangeAccountsResponse
  property_count: 4
  slug: fireblocks-get-paged-exchange-accounts-response
- name: GetPositionsResponse
  property_count: 4
  slug: fireblocks-get-positions-response
- name: GetProvidersResponse
  property_count: 4
  slug: fireblocks-get-providers-response
- name: GetScreeningResultResponse
  property_count: 6
  slug: fireblocks-get-screening-result-response
- name: GetUsersResponse
  property_count: 0
  slug: fireblocks-get-users-response
- name: GetWhitelistIpAddressesResponse
  property_count: 2
  slug: fireblocks-get-whitelist-ip-addresses-response
- name: GetWorkflowResponse
  property_count: 7
  slug: fireblocks-get-workflow-response
- name: GetWorkspaceStatusResponse
  property_count: 1
  slug: fireblocks-get-workspace-status-response
- name: InternalTransferResponse
  property_count: 4
  slug: fireblocks-internal-transfer-response
- name: IssueApiUserPairingTokenResponse
  property_count: 7
  slug: fireblocks-issue-api-user-pairing-token-response
- name: Job
  property_count: 8
  slug: fireblocks-job
- name: Jobs
  property_count: 0
  slug: fireblocks-jobs
- name: LegacyDraftReviewAndValidationResponse
  property_count: 2
  slug: fireblocks-legacy-draft-review-and-validation-response
- name: LegacyPolicyAndValidationResponse
  property_count: 2
  slug: fireblocks-legacy-policy-and-validation-response
- name: LegacyPolicyRules
  property_count: 1
  slug: fireblocks-legacy-policy-rules
- name: LegacyPublishDraftRequest
  property_count: 1
  slug: fireblocks-legacy-publish-draft-request
- name: LegacyPublishResult
  property_count: 4
  slug: fireblocks-legacy-publish-result
- name: LegalEntityRegistration
  property_count: 9
  slug: fireblocks-legal-entity-registration
- name: ListApprovalApiKeysResponse
  property_count: 2
  slug: fireblocks-list-approval-api-keys-response
- name: ListApprovalsResponse
  property_count: 2
  slug: fireblocks-list-approvals-response
- name: ListBlockchainsResponse-2
  property_count: 4
  slug: fireblocks-list-blockchains-response-2
- name: ListBlockchainsResponse
  property_count: 2
  slug: fireblocks-list-blockchains-response
- name: ListOwnedCollectionsResponse
  property_count: 2
  slug: fireblocks-list-owned-collections-response
- name: ListOwnedTokensResponse
  property_count: 2
  slug: fireblocks-list-owned-tokens-response
- name: ListUtxosResponse
  property_count: 2
  slug: fireblocks-list-utxos-response
- name: MergeStakeAccountsRequest
  property_count: 5
  slug: fireblocks-merge-stake-accounts-request
- name: NetworkConnectionResponse
  property_count: 7
  slug: fireblocks-network-connection-response
- name: NetworkConnection
  property_count: 3
  slug: fireblocks-network-connection
- name: NetworkIdResponse
  property_count: 4
  slug: fireblocks-network-id-response
- name: OfferResponseAccepted
  property_count: 3
  slug: fireblocks-offer-response-accepted
- name: OfferResponse
  property_count: 0
  slug: fireblocks-offer-response
- name: OnchainTransactionsPagedResponse-2
  property_count: 4
  slug: fireblocks-onchain-transactions-paged-response-2
- name: OnchainTransactionsPagedResponse
  property_count: 4
  slug: fireblocks-onchain-transactions-paged-response
- name: OrderDetails
  property_count: 17
  slug: fireblocks-order-details
- name: OrderRequirementDetails
  property_count: 4
  slug: fireblocks-order-requirement-details
- name: PaginatedAssetsResponse
  property_count: 3
  slug: fireblocks-paginated-assets-response
- name: PayoutResponse
  property_count: 9
  slug: fireblocks-payout-response
- name: PolicyAndValidationResponse
  property_count: 2
  slug: fireblocks-policy-and-validation-response
- name: PolicyRuleQuotaRequest
  property_count: 4
  slug: fireblocks-policy-rule-quota-request
- name: PolicyRuleQuotaResponse
  property_count: 6
  slug: fireblocks-policy-rule-quota-response
- name: ProvidersListResponse
  property_count: 3
  slug: fireblocks-providers-list-response
- name: PublicKeyInformation
  property_count: 3
  slug: fireblocks-public-key-information
- name: PublishDraftRequest
  property_count: 2
  slug: fireblocks-publish-draft-request
- name: PublishResult
  property_count: 4
  slug: fireblocks-publish-result
- name: QuotesResponse
  property_count: 2
  slug: fireblocks-quotes-response
- name: RegisterApprovalApiKeyResponse
  property_count: 2
  slug: fireblocks-register-approval-api-key-response
- name: RegisterNewAssetRequest
  property_count: 3
  slug: fireblocks-register-new-asset-request
- name: RemoveCollateralRequestBody
  property_count: 2
  slug: fireblocks-remove-collateral-request-body
- name: ReportJobResponse
  property_count: 12
  slug: fireblocks-report-job-response
- name: ReportListResponse
  property_count: 3
  slug: fireblocks-report-list-response
- name: RespondToConnectionRequest
  property_count: 1
  slug: fireblocks-respond-to-connection-request
- name: ScreeningConfigurationsRequest
  property_count: 3
  slug: fireblocks-screening-configurations-request
- name: SearchNetworkIdsResponse
  property_count: 2
  slug: fireblocks-search-network-ids-response
- name: SecurityFindingDetailed
  property_count: 13
  slug: fireblocks-security-finding-detailed
- name: SetAdminQuorumThresholdRequest
  property_count: 1
  slug: fireblocks-set-admin-quorum-threshold-request
- name: SetAdminQuorumThresholdResponse
  property_count: 1
  slug: fireblocks-set-admin-quorum-threshold-response
- name: SetCustomerRefIdRequest
  property_count: 1
  slug: fireblocks-set-customer-ref-id-request
- name: SetOtaStatusRequest
  property_count: 1
  slug: fireblocks-set-ota-status-request
- name: SetOtaStatusResponse
  property_count: 0
  slug: fireblocks-set-ota-status-response
- name: SetRoutingPolicyRequest
  property_count: 1
  slug: fireblocks-set-routing-policy-request
- name: SettlementResponse
  property_count: 5
  slug: fireblocks-settlement-response
- name: SigningKeyDto
  property_count: 8
  slug: fireblocks-signing-key-dto
- name: SmartTransferApproveTerm
  property_count: 6
  slug: fireblocks-smart-transfer-approve-term
- name: SmartTransferCreateTicket
  property_count: 7
  slug: fireblocks-smart-transfer-create-ticket
- name: SmartTransferCreateTicketTerm
  property_count: 4
  slug: fireblocks-smart-transfer-create-ticket-term
- name: SmartTransferFundTerm
  property_count: 8
  slug: fireblocks-smart-transfer-fund-term
- name: SmartTransferStatistic
  property_count: 4
  slug: fireblocks-smart-transfer-statistic
- name: SmartTransferUpdateTicketTerm
  property_count: 4
  slug: fireblocks-smart-transfer-update-ticket-term
- name: StakeRequest
  property_count: 9
  slug: fireblocks-stake-request
- name: Status
  property_count: 2
  slug: fireblocks-status
- name: SupportedBlockChainsResponse
  property_count: 2
  slug: fireblocks-supported-block-chains-response
- name: Tag
  property_count: 9
  slug: fireblocks-tag
- name: TagsPagedResponse
  property_count: 2
  slug: fireblocks-tags-paged-response
- name: Tasks
  property_count: 0
  slug: fireblocks-tasks
- name: TemplatesPaginatedResponse
  property_count: 2
  slug: fireblocks-templates-paginated-response
- name: TokenContractSummaryResponse
  property_count: 4
  slug: fireblocks-token-contract-summary-response
- name: TokenResponse
  property_count: 11
  slug: fireblocks-token-response
- name: TotalSupplyPagedResponse-2
  property_count: 4
  slug: fireblocks-total-supply-paged-response-2
- name: TransactionReceiptResponse
  property_count: 14
  slug: fireblocks-transaction-receipt-response
- name: Fireblocks Transaction
  property_count: 26
  slug: fireblocks-transaction
- name: TravelRuleValidateFullTransactionRequest
  property_count: 24
  slug: fireblocks-travel-rule-validate-full-transaction-request
- name: TravelRuleValidateTransactionRequest
  property_count: 12
  slug: fireblocks-travel-rule-validate-transaction-request
- name: TravelRuleValidateTransactionResponse
  property_count: 7
  slug: fireblocks-travel-rule-validate-transaction-response
- name: TravelRuleVASP
  property_count: 81
  slug: fireblocks-travel-rule-vasp
- name: TriggerScreeningRequest
  property_count: 2
  slug: fireblocks-trigger-screening-request
- name: TriggerScreeningResponse
  property_count: 2
  slug: fireblocks-trigger-screening-response
- name: TRLinkAssessTravelRuleRequest
  property_count: 13
  slug: fireblocks-trlink-assess-travel-rule-request
- name: TRLinkCreateCustomerRequest
  property_count: 9
  slug: fireblocks-trlink-create-customer-request
- name: TRLinkCreateTrmRequest
  property_count: 14
  slug: fireblocks-trlink-create-trm-request
- name: TRLinkCustomerResponse
  property_count: 12
  slug: fireblocks-trlink-customer-response
- name: TRLinkTrmInfoResponse
  property_count: 14
  slug: fireblocks-trlink-trm-info-response
- name: TRLinkUpdateCustomerRequest
  property_count: 9
  slug: fireblocks-trlink-update-customer-request
- name: TrustProofOfAddressRequest
  property_count: 5
  slug: fireblocks-trust-proof-of-address-request
- name: TrustProofOfAddressResponse
  property_count: 4
  slug: fireblocks-trust-proof-of-address-response
- name: UnmanagedWallet
  property_count: 4
  slug: fireblocks-unmanaged-wallet
- name: UnstakeRequest
  property_count: 5
  slug: fireblocks-unstake-request
- name: UpdateBlockchainResponse
  property_count: 2
  slug: fireblocks-update-blockchain-response
- name: UpdateDraftRequest
  property_count: 2
  slug: fireblocks-update-draft-request
- name: UpdateFindingExternalRequest
  property_count: 0
  slug: fireblocks-update-finding-external-request
- name: UpdateTagRequest
  property_count: 3
  slug: fireblocks-update-tag-request
- name: UpdateTokenOwnershipStatusDto
  property_count: 1
  slug: fireblocks-update-token-ownership-status-dto
- name: UpdateWebhookOauthRequest
  property_count: 9
  slug: fireblocks-update-webhook-oauth-request
- name: UpdateWebhookRequest
  property_count: 7
  slug: fireblocks-update-webhook-request
- name: UpdateWorkflowStatusRequest
  property_count: 1
  slug: fireblocks-update-workflow-status-request
- name: UpdateWorkflowStatusResponse
  property_count: 2
  slug: fireblocks-update-workflow-status-response
- name: UpsertUtxoSelectionConfigRequest
  property_count: 1
  slug: fireblocks-upsert-utxo-selection-config-request
- name: UserGroupCreateRequest
  property_count: 2
  slug: fireblocks-user-group-create-request
- name: UserGroupCreateResponse
  property_count: 4
  slug: fireblocks-user-group-create-response
- name: UserGroupResponse
  property_count: 4
  slug: fireblocks-user-group-response
- name: UserGroupUpdateRequest
  property_count: 2
  slug: fireblocks-user-group-update-request
- name: UserGroupsResponse
  property_count: 0
  slug: fireblocks-user-groups-response
- name: UtxoSelectionConfigResponse
  property_count: 2
  slug: fireblocks-utxo-selection-config-response
- name: ValidationKeyDto
  property_count: 5
  slug: fireblocks-validation-key-dto
- name: Fireblocks Vault Account
  property_count: 6
  slug: fireblocks-vault-account
- name: WalletAnalytics
  property_count: 4
  slug: fireblocks-wallet-analytics
- name: WalletAsset
  property_count: 7
  slug: fireblocks-wallet-asset
- name: Fireblocks Webhook Event
  property_count: 4
  slug: fireblocks-webhook-event
- name: WebhookOauthCredentials
  property_count: 11
  slug: fireblocks-webhook-oauth-credentials
- name: Webhook
  property_count: 10
  slug: fireblocks-webhook
- name: WithdrawRequest
  property_count: 5
  slug: fireblocks-withdraw-request
- name: WorkflowConfigurationId
  property_count: 1
  slug: fireblocks-workflow-configuration-id
- name: WorkflowConfiguration
  property_count: 7
  slug: fireblocks-workflow-configuration
- name: WorkflowExecution
  property_count: 9
  slug: fireblocks-workflow-execution
- name: Workspace
  property_count: 2
  slug: fireblocks-workspace
- name: WriteCallFunctionDto
  property_count: 8
  slug: fireblocks-write-call-function-dto
jsonld:
- class_count: 0
  name: Fireblocks Context
  property_count: 12
  slug: fireblocks-context
layout: provider
modified: '2026-09-16'
name: Fireblocks
nav: Providers
network: true
overview: 'Fireblocks publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 114 APIs, including Vaults API, Transactions API, Tokenization API, and 111 more. Tagged areas include Digital Assets, Custody, Vault, Transaction, and Tokenization.


  The Fireblocks catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Fireblocks'' developer surface includes API reference, pricing, changelog, authentication, developer portal, documentation, getting-started guide, and 102 more developer resources.'
plans:
- name: Fireblocks Plans Pricing
  plan_count: 2
  slug: fireblocks-plans-pricing
- name: Fireblocks Price Estimates
  plan_count: 0
  slug: fireblocks-price-estimates
random_paper: 20
rate_limits:
- limit_count: 6
  name: Fireblocks Rate Limits
  slug: fireblocks-rate-limits
rules:
- authorship: provider
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Fireblocks — fireblocks network link rules
  rule_count: 10
  severity_counts:
    error: 10
    hint: 0
    info: 0
    warn: 0
  slug: fireblocks-fireblocks-network-link-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Fireblocks — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: fireblocks-jsonschema-spectral-rules
score:
  band: exemplar
  composite: 79.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 19.5
      score: 27.5
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 72.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 79.24
  coverage:
    artifact_dirs: 44
    catalog_earned: 87.3
    catalog_earned_first_party: 26.0
    catalog_gap: 27.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 62.9
    contract_quality: 78.8
    developer_ergonomics: 79.7
    discoverability: 87.5
    operational_transparency: 64.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 79.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 97.4
      total: 114
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/fireblocks/fireblocks-2026-06-20T181228.png
security:
- kind: authentication
  name: Fireblocks Authentication
  slug: fireblocks-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Fireblocks Domain Security
  slug: fireblocks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Fireblocks Trust Center
  slug: fireblocks-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018
skill_count: 5
skills:
- name: fireblocks-create-and-manage-webhook
  slug: fireblocks-create-and-manage-webhook
  url: https://artifacts.apis.io/fireblocks/skills/fireblocks-create-and-manage-webhook.md
- name: fireblocks-create-and-view-vault-account
  slug: fireblocks-create-and-view-vault-account
  url: https://artifacts.apis.io/fireblocks/skills/fireblocks-create-and-view-vault-account.md
- name: fireblocks-create-transaction
  slug: fireblocks-create-transaction
  url: https://artifacts.apis.io/fireblocks/skills/fireblocks-create-transaction.md
- name: fireblocks-payments-flows-execute
  slug: fireblocks-payments-flows-execute
  url: https://artifacts.apis.io/fireblocks/skills/fireblocks-payments-flows-execute.md
- name: fireblocks-payments-payout
  slug: fireblocks-payments-payout
  url: https://artifacts.apis.io/fireblocks/skills/fireblocks-payments-payout.md
slug: fireblocks
tags:
- Digital Assets
- Custody
- Vault
- Transaction
- Tokenization
- Stablecoins
- Web3
- Authentication
- Embedded Wallets
- Wallets
- MPC
- Onboarding
- Cryptocurrency
website: https://www.fireblocks.com/
---
