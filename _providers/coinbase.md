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
    agent_skills: true
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_server: platform
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 117
  human_in_the_loop: 6
  name: Coinbase Agentic Access
  operation_count: 224
  slug: coinbase-agentic-access
  summary_line: 224 operations · 117 acting · 6 human-in-the-loop
api_count: 4
apis:
- description: The Coinbase Wallet SDK allows developers to integrate Coinbase Wallet connectivity into decentralized applications. It provides a streamlined interface for users to connect their wallets, sign transa
  name: Coinbase Wallet SDK
  slug: wallet-sdk
- description: The Coinbase Data API provides developers with access to cryptocurrency market data, blockchain analytics, and pricing information. It delivers real-time and historical data for a wide range of digita
  name: Coinbase Data API
  slug: data-api
- description: Coinbase AgentKit is a toolkit that enables AI agents to interact with blockchain networks through secure wallet management and comprehensive onchain capabilities. Built on the Coinbase Developer Plat
  name: Coinbase AgentKit
  slug: agentkit
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: Manage user accounts and retrieve account information including balances and holds.
  name: Coinbase Accounts API
  phrasing_intents:
  - id: listFoundationAccounts
    intent: List accounts
    question: Which accounts can my API key access?
  - id: createFoundationAccount
    intent: Create an account
    question: How do I create an account owned by my own entity?
  - id: getFoundationAccountById
    intent: Get an account
    question: What are the details of a specific account?
  - id: listBalances
    intent: List an account's balances
    question: What balances does an account hold?
  - id: getBalanceByAsset
    intent: Get an account's balance for an asset
    question: How much of a particular asset does an account hold?
  phrasing_ops: 5
  slug: coinbase-accounts-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: View activity history for portfolios including trades, transfers, and other events.
  name: Coinbase Activities API
  phrasing_intents:
  - id: listActivities
    intent: List a portfolio's activities
    question: What trades, deposits and withdrawals happened in my portfolio?
  phrasing_ops: 1
  slug: coinbase-activities-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: Manage approved withdrawal addresses in the address book.
  name: Coinbase Address Book API
  phrasing_intents:
  - id: listAddressBook
    intent: List approved withdrawal addresses
    question: Which addresses are approved for withdrawals in my portfolio?
  phrasing_ops: 1
  slug: coinbase-address-book-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: View and manage order allocations across sub-portfolios.
  name: Coinbase Allocations API
  phrasing_intents:
  - id: listPortfolioAllocations
    intent: List a portfolio's allocations
    question: How are fills distributed across a portfolio's sub-portfolios?
  phrasing_ops: 1
  slug: coinbase-allocations-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: Retrieve information about supported assets and products.
  name: Coinbase Assets API
  phrasing_intents:
  - id: listProducts
    intent: List tradeable products in a portfolio
    question: Which assets can I trade in my portfolio?
  phrasing_ops: 1
  slug: coinbase-assets-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: Retrieve portfolio balance information across all assets.
  name: Coinbase Balances API
  phrasing_intents:
  - id: listPortfolioBalances
    intent: List balances for a portfolio
    question: What is the available, held and total balance of each currency in a portfolio?
  phrasing_ops: 1
  slug: coinbase-balances-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: Endpoints for discovering buy options, generating buy quotes, and retrieving buy configuration for fiat-to-crypto purchases.
  name: Coinbase Buy API
  phrasing_intents:
  - id: getBuyOptions
    intent: List fiat-to-crypto buy options
    question: What fiat currencies and crypto assets can my users buy in a given country?
  - id: createBuyQuote
    intent: Quote a crypto buy
    question: How much crypto will I get for a given fiat amount?
  - id: getBuyConfig
    intent: Get the onramp buy config
    question: Which countries and payment methods does the onramp buy widget support?
  phrasing_ops: 3
  slug: coinbase-buy-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: Create and manage payment charges. A charge represents a request for cryptocurrency payment from a customer.
  name: Coinbase Charges API
  phrasing_intents:
  - id: listCharges
    intent: List crypto payment charges
    question: Which crypto payment charges have I created?
  - id: createCharge
    intent: Create a crypto payment charge
    question: How do I accept a crypto payment from a customer?
  - id: getCharge
    intent: Get a crypto charge
    question: What is the status of a specific crypto charge?
  - id: cancelCharge
    intent: Cancel a crypto charge
    question: Can I cancel a crypto charge before it is paid?
  - id: resolveCharge
    intent: Mark a crypto charge as resolved
    question: How do I mark a crypto charge as resolved after manual review?
  phrasing_ops: 5
  slug: coinbase-charges-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: Create and manage reusable checkout pages for accepting recurring or standardized payments.
  name: Coinbase Checkouts API
  phrasing_intents:
  - id: listCheckouts
    intent: List payment checkout pages
    question: Which payment checkout pages have I created?
  - id: createCheckout
    intent: Create a payment checkout page
    question: How do I create a reusable checkout page for customers?
  - id: getCheckout
    intent: Get a payment checkout page
    question: What are the details of one checkout page?
  - id: updateCheckout
    intent: Update a payment checkout page
    question: Can I change the price or description of an existing checkout?
  - id: deleteCheckout
    intent: Delete a payment checkout page
    question: Can I delete a checkout page I no longer use?
  phrasing_ops: 5
  slug: coinbase-checkouts-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: Retrieve webhook events that track the lifecycle of charges, checkouts, and invoices.
  name: Coinbase Events API
  phrasing_intents:
  - id: listEvents
    intent: List webhook events
    question: What events have been fired for my checkouts and invoices?
  - id: getEvent
    intent: Get a webhook event
    question: What happened in a specific webhook event?
  phrasing_ops: 2
  slug: coinbase-events-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: Create and manage invoices for billing customers with cryptocurrency payment options.
  name: Coinbase Invoices API
  phrasing_intents:
  - id: listInvoices
    intent: List invoices
    question: Which invoices have I issued?
  - id: createInvoice
    intent: Bill a customer by email
    question: How do I bill a customer for an amount in crypto?
  - id: getInvoice
    intent: Get an invoice
    question: Has a customer paid an invoice?
  - id: voidInvoice
    intent: Void an unpaid invoice
    question: Can I cancel an invoice before it is paid?
  - id: resolveInvoice
    intent: Resolve an invoice needing review
    question: How do I mark an invoice as resolved after manual review?
  phrasing_ops: 5
  slug: coinbase-invoices-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: Create, cancel, and manage trading orders including market, limit, and stop-limit order types.
  name: Coinbase Orders API
  phrasing_intents:
  - id: listPortfolioOrders
    intent: List a portfolio's historical orders
    question: What orders have I placed in a specific portfolio?
  - id: createOrder
    intent: Place an order in a portfolio
    question: How do I buy or sell a product through a portfolio?
  - id: getOrder
    intent: Get an order in a portfolio
    question: What are the details of one order in a portfolio?
  - id: cancelOrder
    intent: Cancel an open order in a portfolio
    question: How do I cancel an open order inside a portfolio?
  - id: listOrderFills
    intent: List fills for an order in a portfolio
    question: Which trades filled my order in a portfolio?
  - id: listOrders
    intent: List my user-level orders
    question: What orders have I placed across all my portfolios?
  - id: postOrders
    intent: Place a market, limit, stop or stop-limit order
    question: How do I buy or sell crypto with a market or limit order?
  - id: cancelAllOrders
    intent: Cancel all my open orders
    question: How do I cancel every open order on the exchange?
  phrasing_ops: 14
  slug: coinbase-orders-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: Create and manage portfolios for organizing trading activity and asset allocation.
  name: Coinbase Portfolios API
  phrasing_intents:
  - id: listPortfolios
    intent: List my trading portfolios
    question: Which trading portfolios do I have?
  - id: createPortfolio
    intent: Create a new trading portfolio
    question: How do I create a separate portfolio for a client?
  - id: getPortfolio
    intent: Get a portfolio's details
    question: What entity and organization does a portfolio belong to?
  - id: editPortfolio
    intent: Rename a portfolio
    question: Can I rename a portfolio I already created?
  - id: deletePortfolio
    intent: Delete a portfolio
    question: How do I delete a portfolio?
  - id: getPortfolioCommission
    intent: Get a portfolio's commission rate
    question: What commission and fee rate does a portfolio charge?
  - id: moveFunds
    intent: Move funds between my portfolios
    question: How do I move funds from one of my portfolios to another?
  phrasing_ops: 7
  slug: coinbase-portfolios-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: Endpoints for discovering sell options and generating sell quotes for crypto-to-fiat transactions.
  name: Coinbase Sell API
  phrasing_intents:
  - id: getSellOptions
    intent: List sell options for a country
    question: Which fiat currencies and crypto assets can I sell in a given country?
  - id: createSellQuote
    intent: Get a sell quote for crypto
    question: How much fiat will I get for selling a set amount of crypto?
  phrasing_ops: 2
  slug: coinbase-sell-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: Manage session tokens for embedded onramp widget authentication.
  name: Coinbase Session API
  phrasing_intents:
  - id: createSessionToken
    intent: Create a session token for the onramp widget
    question: How do I authenticate the embedded Coinbase Onramp widget?
  phrasing_ops: 1
  slug: coinbase-session-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: View and create transactions including withdrawals and transfers.
  name: Coinbase Transactions API
  phrasing_intents:
  - id: listTransactions
    intent: List transactions in a portfolio
    question: What deposits, withdrawals and transfers happened in my portfolio?
  - id: getTransaction
    intent: Get a portfolio transaction
    question: What are the details of one transaction in my portfolio?
  - id: createWithdrawal
    intent: Withdraw from a portfolio wallet
    question: How do I move crypto out of a portfolio wallet?
  phrasing_ops: 3
  slug: coinbase-transactions-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: Manage users associated with a portfolio.
  name: Coinbase Users API
  phrasing_intents:
  - id: listPortfolioUsers
    intent: List users with access to a portfolio
    question: Who has access to a particular portfolio?
  phrasing_ops: 1
  slug: coinbase-users-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: Manage wallets within a portfolio for different asset types.
  name: Coinbase Wallets API
  phrasing_intents:
  - id: listPortfolioWallets
    intent: List wallets in a portfolio
    question: Which wallets are in my portfolio?
  - id: getWallet
    intent: Get a portfolio wallet
    question: What are the details of one wallet in my portfolio?
  phrasing_ops: 2
  slug: coinbase-wallets-api
- description: Core CDP API v2 for onchain wallets, payments, trading, faucets, policies, and JSON-RPC access, authenticated with short-lived JWTs.
  name: Coinbase Developer Platform (CDP) API
  slug: coinbase-developer-platform-cdp-api
- description: Programmatic spot trading, order management, and market data for the Coinbase retail exchange (Advanced Trade).
  name: Coinbase Advanced Trade API
  slug: coinbase-advanced-trade-api
- description: Retail Coinbase App API v2 for accounts, addresses, transactions, buys/sells, with OAuth2 and API-key HMAC authentication.
  name: Coinbase App API (Sign in with Coinbase)
  slug: coinbase-app-api-sign-in-with-coinbase
- description: Institutional/pro exchange REST and WebSocket API for order books, trading, and market data.
  name: Coinbase Exchange API
  slug: coinbase-exchange-api
- description: Institutional trading, custody, and portfolio management API for Coinbase Prime.
  name: Coinbase Prime API
  slug: coinbase-prime-api
- description: Crypto payments/checkout API for accepting cryptocurrency payments.
  name: Coinbase Commerce API
  slug: coinbase-commerce-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: The Customers APIs enable developers to create and manage their end-user customers. Customers can be individuals or businesses and have various capabilities like sending/receiving fiat and crypto, tra
  name: Coinbase Customers API
  phrasing_intents:
  - id: createCustomer
    intent: Create a customer
    question: How do I create a new customer record?
  - id: listCustomers
    intent: List customers
    question: Which customers have I created through the API?
  - id: getCustomerRequirements
    intent: Preview the requirements for a new customer
    question: What documents would a new customer need to open an account?
  - id: getCustomerById
    intent: Get a customer
    question: What information is stored for a customer?
  - id: deleteCustomerById
    intent: Delete a customer
    question: How do I delete a customer and their data?
  - id: updateCustomerById
    intent: Update a customer
    question: How do I add capabilities to an existing customer?
  phrasing_ops: 6
  slug: coinbase-customers-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: 'Deposit Destinations allow you to manage where funds can be deposited into your accounts. ## Crypto Deposit Destinations Crypto deposit destinations are cryptocurrency addresses that you can generate '
  name: Coinbase Deposit Destinations API
  phrasing_intents:
  - id: listDepositDestinations
    intent: List deposit destinations
    question: Which deposit addresses have I set up for my account?
  - id: createDepositDestination
    intent: Create a deposit destination
    question: How do I add a new cryptocurrency deposit address?
  - id: getDepositDestinationById
    intent: Get a deposit destination
    question: What are the details of one deposit destination?
  phrasing_ops: 3
  slug: coinbase-deposit-destinations-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: Send funds from a CDP account you own to a Coinbase user account or an onchain address. Use disbursements for standalone refunds, rebates, and other payouts that are not associated with a payment sess
  name: Coinbase Disbursements API
  phrasing_intents:
  - id: createDisbursement
    intent: Send a disbursement
    question: How do I send funds from my CDP account to a user or onchain address?
  - id: listDisbursements
    intent: List disbursements
    question: Which disbursements have I sent out?
  - id: getDisbursement
    intent: Get a disbursement
    question: What is the status of a disbursement I sent?
  phrasing_ops: 3
  slug: coinbase-disbursements-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: The End User Account Management APIs enable developers to manage the accounts belonging to their end users. End user accounts are typically created by end users themselves when they sign in to the dev
  name: Coinbase End User Account Management API
  phrasing_intents:
  - id: createEndUser
    intent: Create an end user with authentication
    question: How do I create an end user who can own EVM or Solana accounts?
  - id: listEndUsers
    intent: List end users in my CDP project
    question: Which end users belong to my developer project?
  - id: validateEndUserAccessToken
    intent: Validate an end user's access token
    question: How do I check that an end user's access token is valid?
  - id: getEndUser
    intent: Get an end user by ID
    question: What details are stored for one end user?
  - id: lookupEndUser
    intent: Look up end users by email, phone or address
    question: How do I find an end user by their email address?
  - id: addEndUserEvmAccount
    intent: Add an EVM account to an end user
    question: How do I add a new EVM account to an existing end user?
  - id: addEndUserEvmSmartAccount
    intent: Create a smart account for an end user
    question: How do I create a smart account for an existing end user?
  - id: addEndUserSolanaAccount
    intent: Add a Solana account to an end user
    question: How do I add a Solana account to an existing end user?
  phrasing_ops: 9
  slug: coinbase-end-user-account-management-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: The End User Accounts APIs enable end users to directly create, manage, and use their accounts. They are typically accessed via the CDP Web SDK, which handles end-user authentication and Temporary Wal
  name: Coinbase End User Accounts API
  phrasing_intents:
  - id: listEvmBorrowProducts
    intent: List EVM borrow products
    question: Which EVM lending protocols and borrowable markets are available?
  - id: getEvmBorrowProduct
    intent: Get an EVM borrow product
    question: What collateral and debt capabilities does a specific borrow product have?
  - id: signEvmTransactionWithEndUserAccount
    intent: Sign an EVM transaction for an end user
    question: How do I sign a raw EIP-1559 transaction for an end user's wallet?
  - id: sendEvmTransactionWithEndUserAccount
    intent: Send an EVM transaction for an end user
    question: How do I send a transaction from an end user's wallet with gas and nonce handled?
  - id: sendEvmAssetWithEndUserAccount
    intent: Send USDC from an end user's EVM account
    question: How do I send USDC from an end user's EVM account to a recipient?
  - id: signEvmMessageWithEndUserAccount
    intent: Sign an EIP-191 message for an end user
    question: How do I get an end user to sign a message for EIP-191 verification?
  - id: signEvmTypedDataWithEndUserAccount
    intent: Sign EIP-712 typed data for an end user
    question: How do I get an end user to sign structured EIP-712 typed data?
  - id: getDelegationForEndUser
    intent: Get an end user's active delegation
    question: Is there an active delegation for this end user?
  phrasing_ops: 26
  slug: coinbase-end-user-accounts-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: The EVM Account APIs enable you to create and use accounts across blockchains that are compatible with the Ethereum Virtual Machine (EVM). An **account** is a private/public key pair that is used to s
  name: Coinbase EVM Accounts API
  phrasing_intents:
  - id: listEvmAccounts
    intent: List EVM accounts in my CDP project
    question: Which EVM accounts belong to my CDP project?
  - id: createEvmAccount
    intent: Create an EVM account
    question: How do I create a new EVM account for my project?
  - id: getEvmAccount
    intent: Get an EVM account by address
    question: What is the name and policy of an EVM account at a given address?
  - id: updateEvmAccount
    intent: Rename or re-policy an EVM account
    question: How do I rename an existing EVM account?
  - id: getEvmAccountByName
    intent: Get an EVM account by name
    question: Which EVM account has a given name?
  - id: sendEvmTransaction
    intent: Send a signed EVM transaction
    question: How do I send a signed transaction from an EVM account?
  - id: signEvmTransaction
    intent: Sign an unsigned EVM transaction
    question: How do I sign an unsigned transaction with an EVM account?
  - id: signEvmHash
    intent: Sign an arbitrary 32-byte hash
    question: How do I sign a hash with an EVM account?
  phrasing_ops: 15
  slug: coinbase-evm-accounts-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: The EVM Smart Account APIs enable you to create and manage Smart Account wallets across EVM-compatible blockchains. A **Smart Account** is an EVM account that enables enhanced functionality such as ac
  name: Coinbase EVM Smart Accounts API
  phrasing_intents:
  - id: listEvmSmartAccounts
    intent: List EVM smart accounts
    question: Which EVM smart accounts belong to my CDP project?
  - id: createEvmSmartAccount
    intent: Create an EVM smart account
    question: How do I create a smart account with a single owner?
  - id: getEvmSmartAccountByName
    intent: Get a smart account by name
    question: What is the address of a smart account with a given name?
  - id: getEvmSmartAccount
    intent: Get a smart account by address
    question: What details can I see for a smart account at a given address?
  - id: updateEvmSmartAccount
    intent: Rename an EVM smart account
    question: How do I rename an existing smart account?
  - id: prepareUserOperation
    intent: Prepare a user operation for a smart account
    question: How do I prepare a user operation on a smart account for a network?
  - id: prepareAndSendUserOperation
    intent: Prepare, sign and send a user operation
    question: How do I prepare, sign and send a user operation from a smart account?
  - id: getUserOperation
    intent: Get a user operation by hash
    question: What is the status of a user operation I prepared earlier?
  phrasing_ops: 12
  slug: coinbase-evm-smart-accounts-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: 'A swap refers to the act of exchanging one token for another. The EVM Swap APIs enable you to create and manage swaps. A swap process involves: 1. A user approves token spending via smart contract. 2.'
  name: Coinbase EVM Swaps API
  phrasing_intents:
  - id: getEvmSwapPrice
    intent: Estimate an EVM swap price
    question: How much will I receive when swapping one token for another on Ethereum?
  - id: createEvmSwapQuote
    intent: Create a signed EVM swap quote
    question: How do I get the transaction data to swap tokens on an EVM chain?
  phrasing_ops: 2
  slug: coinbase-evm-swaps-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: 'The EVM Token Balances APIs enable you to retrieve the balances of EVM addresses. This includes tokens (i.e. ERC-20s) and the native gas token of the network. ## Denomination - ''amount'' is denominated'
  name: Coinbase EVM Token Balances API
  phrasing_intents:
  - id: listEvmTokenBalances
    intent: List EVM token balances
    question: What ERC-20 and native token balances does an EVM address hold?
  phrasing_ops: 1
  slug: coinbase-evm-token-balances-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: The Faucet APIs enable you to request funds on supported test networks. Faucets are for testing purposes and make development easier by providing a source of funds.
  name: Coinbase Faucets API
  phrasing_intents:
  - id: requestEvmFaucet
    intent: Request testnet funds on EVM
    question: How do I get test ETH or USDC on Base Sepolia?
  - id: requestSolanaFaucet
    intent: Request testnet funds on Solana
    question: How do I get test SOL on Solana devnet?
  phrasing_ops: 2
  slug: coinbase-faucets-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: The `health.*` webhook payloads describe health status changes and maintenance window events for a CDP service or operation.
  name: Coinbase Health API
  slug: coinbase-health-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: A mandate is a durable, revocable standing authorization to debit a funding `source`. It lets a merchant debit the same source repeatedly without the customer present, which suits recurring payments a
  name: Coinbase Mandates API
  phrasing_intents:
  - id: createMandate
    intent: Create a mandate
    question: How do I create a mandate that caps monthly debits?
  - id: listMandates
    intent: List mandates
    question: Which mandates have I created that are still pending approval?
  - id: getMandate
    intent: Get a mandate
    question: What is the current status and policy of a mandate?
  - id: cancelMandate
    intent: Cancel a mandate
    question: How do I cancel a mandate before the customer approves it?
  - id: listMandateRevocations
    intent: List a mandate's revocations
    question: Has the customer revoked a mandate on-chain?
  - id: getMandateRevocation
    intent: Get a mandate revocation
    question: What happened to a specific revocation of a mandate?
  - id: revokeWalletMandate
    intent: Revoke a mandate with a wallet
    question: How does a customer remove a mandate's spending allowance on-chain?
  - id: getWalletRevocationOptions
    intent: Get payloads to revoke a mandate
    question: What must a customer sign to remove a mandate's spending allowance?
  phrasing_ops: 12
  slug: coinbase-mandates-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: 'Query and analyze blockchain data with high performance and reliability. Features include real-time token balances, token discovery, and transaction history with freshness, accuracy, and completeness '
  name: Coinbase Onchain Data API
  phrasing_intents:
  - id: listTokensForAccount
    intent: List ERC-20 token addresses an account received tokens from
    question: Which ERC-20 token contract addresses has an account received tokens from?
  - id: listDataTokenBalances
    intent: List token balances for an EVM address
    question: What are the token balances of an EVM address on a network?
  phrasing_ops: 2
  slug: coinbase-onchain-data-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: The v2 Onramp APIs are an evolution of our [v1 APIs](https://docs.cdp.coinbase.com/api-reference/rest-api/onramp-offramp/), designed to make the fiat-to-crypto experience feel native to your applicati
  name: Coinbase Onramp API
  phrasing_intents:
  - id: initiateOnrampVerification
    intent: Send an OTP to verify a user
    question: How do I send a phone or email code to verify a user before onramping?
  - id: submitOnrampVerification
    intent: Submit an OTP to complete verification
    question: How do I confirm the code a user received for onramp verification?
  - id: createOnrampOrder
    intent: Create an onramp order or get a quote
    question: How do I buy crypto through onramp with a payment method and amount?
  - id: getOnrampOrderById
    intent: Get an onramp order
    question: What is the status of a specific onramp order?
  - id: createOnrampSession
    intent: Create a single-use onramp session URL
    question: How do I generate a one-time link for a user to buy crypto?
  - id: getOnrampUserLimits
    intent: Get a user's onramp limits
    question: What is the maximum I can buy with a given payment method?
  - id: requestLimitsUpgrade
    intent: Request a higher onramp limit
    question: How do I ask an onramp user to verify identity for a higher limit?
  phrasing_ops: 7
  slug: coinbase-onramp-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: The Payment Methods APIs enable you to create and manage payment methods for accounts. Payment methods represent ways to send and receive payments, such as ACH transfers and Fedwire transfers. These A
  name: Coinbase Payment Methods API
  phrasing_intents:
  - id: listPaymentMethods
    intent: List linked payment methods
    question: Which bank accounts and payment methods are linked to my entity?
  - id: getPaymentMethod
    intent: Get a payment method
    question: What are the details of one payment method?
  phrasing_ops: 2
  slug: coinbase-payment-methods-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: Payment Sessions track the full lifecycle of a merchant payment, from authorization through capture, void, or refund. Each session records every operation and balance change across its lifecycle. **Wh
  name: Coinbase Payment Sessions API
  phrasing_intents:
  - id: createPaymentSession
    intent: Create a payment session
    question: How do I create a payment session for a customer?
  - id: listPaymentSessions
    intent: List payment sessions
    question: Which payment sessions have I created?
  - id: getPaymentSession
    intent: Get a payment session
    question: What is the status and balances of a payment session?
  - id: cancelPaymentSession
    intent: Cancel a payment session
    question: How do I cancel a payment session before it is authorized?
  - id: getWalletAuthorizationOptions
    intent: Get wallet authorization options
    question: Which wallet addresses can a payer use to authorize a session?
  - id: authorizeWalletPaymentSession
    intent: Authorize a session with a payer's wallet
    question: How does a payer authorize a session with their own wallet?
  - id: authorizeX402PaymentSession
    intent: Authorize a session with x402
    question: Can a payer authorize a session with an x402 payment payload?
  - id: authorizeCoinbasePaymentSession
    intent: Authorize a session with a Coinbase account
    question: How does a merchant charge a payer's Coinbase account?
  phrasing_ops: 20
  slug: coinbase-payment-sessions-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: The Policy Engine APIs evaluate policies (a set of rules) to govern the behavior of accounts or projects, such as enforce allowlists and denylists. - A **policy** is a collection of `rules` with defin
  name: Coinbase Policy Engine API
  phrasing_intents:
  - id: listPolicies
    intent: List account governance policies
    question: Which policies are governing my accounts?
  - id: createPolicy
    intent: Create a policy to govern account behavior
    question: How do I create a policy that governs what accounts are allowed to do?
  - id: getPolicyById
    intent: Get an account policy
    question: What rules does a particular policy contain?
  - id: deletePolicy
    intent: Delete an account policy
    question: How do I delete a policy so it stops applying to accounts?
  - id: updatePolicy
    intent: Update an account policy
    question: How do I change the rules of a policy that's already in use?
  phrasing_ops: 5
  slug: coinbase-policy-engine-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: 'The Solana Account APIs enable you to create and use Solana accounts across SVM-compatible blockchains. An **account** is a private/public key pair that is used to sign transactions and messages. The '
  name: Coinbase Solana Accounts API
  phrasing_intents:
  - id: listSolanaAccounts
    intent: List Solana accounts
    question: Which Solana accounts belong to my developer account?
  - id: createSolanaAccount
    intent: Create a Solana account
    question: How do I create a new Solana account for my project?
  - id: getSolanaAccount
    intent: Get a Solana account by address
    question: What is the name and policy of a Solana account at a given address?
  - id: updateSolanaAccount
    intent: Update a Solana account
    question: How do I rename an existing Solana account?
  - id: getSolanaAccountByName
    intent: Get a Solana account by name
    question: Which Solana account has a particular name?
  - id: importSolanaAccount
    intent: Import an existing Solana account
    question: How do I import an existing Solana account into my CDP project?
  - id: exportSolanaAccount
    intent: Export a Solana account's private key
    question: How do I export the private key of a Solana account?
  - id: exportSolanaAccountByName
    intent: Export a Solana account's private key
    question: Can I export a Solana account's private key from its name?
  phrasing_ops: 11
  slug: coinbase-solana-accounts-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: 'The Solana Token Balances APIs enable you to retrieve the balances of Solana addresses. This includes SPL tokens and the native SOL token of the network. ## Denomination - ''amount'' is denominated in t'
  name: Coinbase Solana Token Balances API
  phrasing_intents:
  - id: listSolanaTokenBalances
    intent: List SPL token balances on Solana
    question: How much SOL and SPL token balance does a Solana address have?
  phrasing_ops: 1
  slug: coinbase-solana-token-balances-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: The SQL API enables you to write performant, high-freshness, and endlessly flexible SQL queries against onchain data.
  name: Coinbase SQL API
  phrasing_intents:
  - id: runSQLQuery
    intent: Query indexed blockchain data with SQL
    question: How do I run a SQL query against indexed transactions and decoded logs from Coinbase data?
  - id: getSQLGrammar
    intent: Get the SQL grammar for the SQL API
    question: What SQL syntax does the SQL API accept?
  - id: getSQLSchema
    intent: Get the schema of indexed blockchain tables
    question: Which tables and columns are available in the SQL API?
  phrasing_ops: 3
  slug: coinbase-sql-api-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: A Top-Up Link is a shareable hosted URL that lets a payer add funds to their balance. Create a link with **Create a Top-Up Link** and share the returned `topUpUrl` only with the intended payer. The UR
  name: Coinbase Top-Up Links API
  phrasing_intents:
  - id: createTopUpLink
    intent: Create a shareable top-up link
    question: How do I let a customer add funds to their balance with a shareable link?
  phrasing_ops: 1
  slug: coinbase-top-up-links-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: '**Transfers** represent both the request and execution of fund transfers from a source to a target. They provide upfront fee quotes and track the complete lifecycle from initiation through completion,'
  name: Coinbase Transfers API
  phrasing_intents:
  - id: createTransfer
    intent: Move funds between accounts
    question: How do I send funds from one of my accounts to another?
  - id: listTransfers
    intent: List transfers
    question: Which transfers has my organization made?
  - id: getTransferById
    intent: Get a transfer
    question: What is the status of a specific transfer?
  - id: executeFundTransfer
    intent: Execute a transfer
    question: How do I move a transfer from quoted to processing?
  - id: submitDepositTravelRule
    intent: Submit travel rule info for a deposit transfer
    question: How do I give the originator and beneficiary identity details for a deposit held on compliance review?
  phrasing_ops: 5
  slug: coinbase-transfers-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: The `wallet.activity.*` webhook payloads describe wallet activity, transaction, delegation, and signing events emitted by CDP.
  name: Coinbase Wallet Webhooks API
  slug: coinbase-wallet-webhooks-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  description: Subscribe to real-time events across CDP products. Monitor onchain activity on Base mainnet, track onramp/offramp transactions, and receive instant notifications for wallet events.
  name: Coinbase Webhooks API
  phrasing_intents:
  - id: listWebhookSubscriptions
    intent: List webhook subscriptions
    question: Which webhook subscriptions exist for my project?
  - id: createWebhookSubscription
    intent: Subscribe to CDP events
    question: How do I get real-time events for onchain activity?
  - id: getWebhookSubscription
    intent: Get a webhook subscription
    question: What target and secret does a webhook subscription use?
  - id: updateWebhookSubscription
    intent: Update a webhook subscription
    question: Can I change the target URL of an existing webhook?
  - id: deleteWebhookSubscription
    intent: Delete a webhook subscription
    question: How do I stop all events going to a webhook URL?
  - id: listWebhookSubscriptionEvents
    intent: List webhook delivery attempts
    question: Did my webhook receive a particular event?
  phrasing_ops: 6
  slug: coinbase-webhooks-api
- baseURL: https://api.coinbase.com
  baseurl_source: declared
  conformant_ops: 1
  description: The x402 payment protocol is an HTTP-based payment protocol that enables developers running resource servers to accept payments from users using a variety of payment methods. For more details on the x
  name: Coinbase x402 Facilitator API
  phrasing_intents:
  - id: verifyX402Payment
    intent: Verify an x402 payment
    question: How do I check that a payment payload meets the x402 requirements before settling?
  - id: settleX402Payment
    intent: Settle an x402 payment
    question: How do I settle an x402 payment after verifying it?
  - id: supportedX402PaymentKinds
    intent: List supported x402 schemes and networks
    question: Which x402 payment schemes and networks does the facilitator support?
  - id: listX402DiscoveryResources
    intent: List discovered x402 resources
    question: Which x402 resources has the facilitator discovered and cached?
  - id: listX402DiscoveryMerchant
    intent: Look up x402 resources for a merchant
    question: What payment-gated resources does a merchant expose?
  - id: searchX402Resources
    intent: Search discovered x402 resources
    question: How do I find x402 resources by keyword or price?
  - id: postX402DiscoveryMcp
    intent: Handle MCP JSON-RPC requests
    question: How do I discover x402 resources through the Model Context Protocol?
  - id: listX402Bundles
    intent: List curated x402 workflow bundles
    question: What curated x402 workflow bundles are available?
  phrasing_ops: 10
  slug: coinbase-x402-facilitator-api
artifact_total: 192
asyncapis:
- description: The Coinbase Advanced Trade WebSocket API provides real-time market data streaming including heartbeats, ticker updates, candle data, market trades, level2 order book updates, and user order status ch
  name: Coinbase Advanced Trade WebSocket
  slug: coinbase-advanced-trade-asyncapi
- description: Coinbase Commerce sends webhook events to notify your application when charges are created, confirmed, delayed, pending, failed, or resolved. Each webhook event is signed with a SHA-256 HMAC signature
  name: Coinbase Commerce Webhooks
  slug: coinbase-commerce-webhooks-asyncapi
- description: The Coinbase Exchange WebSocket Feed provides real-time market data for the Exchange platform. It supports multiple channels including heartbeat, ticker, level2 order book, full order feed, and user o
  name: Coinbase Exchange WebSocket Feed
  slug: coinbase-exchange-asyncapi
- description: ''
  name: Coinbase Webhooks
  slug: coinbase-webhooks
collections:
- collection_type: postman
  name: Coinbase Advanced Trade Accounts API
  slug: postman-coinbase-accounts-api
- collection_type: postman
  name: Coinbase Advanced Trade Accounts Activities API
  slug: postman-coinbase-activities-api
- collection_type: postman
  name: Coinbase Advanced Trade Accounts Address Book API
  slug: postman-coinbase-address-book-api
- collection_type: postman
  name: Coinbase Advanced Trade Accounts Allocations API
  slug: postman-coinbase-allocations-api
- collection_type: postman
  name: Coinbase Advanced Trade Accounts Assets API
  slug: postman-coinbase-assets-api
- collection_type: postman
  name: Coinbase Advanced Trade Accounts Balances API
  slug: postman-coinbase-balances-api
- collection_type: postman
  name: Coinbase Advanced Trade Accounts Buy API
  slug: postman-coinbase-buy-api
- collection_type: postman
  name: Coinbase Advanced Trade Accounts Charges API
  slug: postman-coinbase-charges-api
- collection_type: postman
  name: Coinbase Advanced Trade Accounts Checkouts API
  slug: postman-coinbase-checkouts-api
- collection_type: postman
  name: Coinbase Advanced Trade Accounts Conversions API
  slug: postman-coinbase-conversions-api
- collection_type: postman
  name: Coinbase Advanced Trade Accounts Currencies API
  slug: postman-coinbase-currencies-api
- collection_type: postman
  name: Coinbase Advanced Trade Accounts Deposits API
  slug: postman-coinbase-deposits-api
- collection_type: postman
  name: Coinbase Advanced Trade Accounts Events API
  slug: postman-coinbase-events-api
- collection_type: postman
  name: Coinbase Advanced Trade Accounts Fees API
  slug: postman-coinbase-fees-api
- collection_type: postman
  name: Coinbase Advanced Trade Accounts Invoices API
  slug: postman-coinbase-invoices-api
- collection_type: postman
  name: Coinbase Advanced Trade Accounts Market Data API
  slug: postman-coinbase-market-data-api
- collection_type: postman
  name: Coinbase Advanced Trade Accounts Orders API
  slug: postman-coinbase-orders-api
- collection_type: postman
  name: Coinbase Advanced Trade Accounts Portfolios API
  slug: postman-coinbase-portfolios-api
- collection_type: postman
  name: Coinbase Advanced Trade Accounts Products API
  slug: postman-coinbase-products-api
- collection_type: postman
  name: Coinbase Advanced Trade Accounts Profiles API
  slug: postman-coinbase-profiles-api
- collection_type: postman
  name: Coinbase Advanced Trade Accounts Sell API
  slug: postman-coinbase-sell-api
- collection_type: postman
  name: Coinbase Advanced Trade Accounts Session API
  slug: postman-coinbase-session-api
- collection_type: postman
  name: Coinbase Advanced Trade Accounts Transactions API
  slug: postman-coinbase-transactions-api
- collection_type: postman
  name: Coinbase Advanced Trade Accounts Users API
  slug: postman-coinbase-users-api
- collection_type: postman
  name: Coinbase Advanced Trade Accounts Wallets API
  slug: postman-coinbase-wallets-api
- collection_type: postman
  name: Coinbase Advanced Trade Accounts Withdrawals API
  slug: postman-coinbase-withdrawals-api
- collection_type: open
  name: Coinbase Advanced Trade Accounts API
  slug: open-coinbase-accounts-api
- collection_type: open
  name: Coinbase Advanced Trade Accounts Activities API
  slug: open-coinbase-activities-api
- collection_type: open
  name: Coinbase Advanced Trade Accounts Address Book API
  slug: open-coinbase-address-book-api
- collection_type: open
  name: Coinbase Advanced Trade API
  slug: open-coinbase-advanced-trade
- collection_type: open
  name: Coinbase Advanced Trade Accounts Allocations API
  slug: open-coinbase-allocations-api
- collection_type: open
  name: Coinbase Advanced Trade Accounts Assets API
  slug: open-coinbase-assets-api
- collection_type: open
  name: Coinbase Advanced Trade Accounts Balances API
  slug: open-coinbase-balances-api
- collection_type: open
  name: Coinbase Advanced Trade Accounts Buy API
  slug: open-coinbase-buy-api
- collection_type: open
  name: Coinbase Advanced Trade Accounts Charges API
  slug: open-coinbase-charges-api
- collection_type: open
  name: Coinbase Advanced Trade Accounts Checkouts API
  slug: open-coinbase-checkouts-api
- collection_type: open
  name: Coinbase Commerce API
  slug: open-coinbase-commerce
- collection_type: open
  name: Coinbase Advanced Trade Accounts Conversions API
  slug: open-coinbase-conversions-api
- collection_type: open
  name: Coinbase Advanced Trade Accounts Currencies API
  slug: open-coinbase-currencies-api
- collection_type: open
  name: Coinbase Advanced Trade Accounts Deposits API
  slug: open-coinbase-deposits-api
- collection_type: open
  name: Coinbase Advanced Trade Accounts Events API
  slug: open-coinbase-events-api
- collection_type: open
  name: Coinbase Exchange API
  slug: open-coinbase-exchange
- collection_type: open
  name: Coinbase Advanced Trade Accounts Fees API
  slug: open-coinbase-fees-api
- collection_type: open
  name: Coinbase Advanced Trade Accounts Invoices API
  slug: open-coinbase-invoices-api
- collection_type: open
  name: Coinbase Advanced Trade Accounts Market Data API
  slug: open-coinbase-market-data-api
- collection_type: open
  name: Coinbase Onramp API
  slug: open-coinbase-onramp
- collection_type: open
  name: Coinbase Advanced Trade Accounts Orders API
  slug: open-coinbase-orders-api
- collection_type: open
  name: Coinbase Advanced Trade Accounts Portfolios API
  slug: open-coinbase-portfolios-api
- collection_type: open
  name: Coinbase Prime API
  slug: open-coinbase-prime
- collection_type: open
  name: Coinbase Advanced Trade Accounts Products API
  slug: open-coinbase-products-api
- collection_type: open
  name: Coinbase Advanced Trade Accounts Profiles API
  slug: open-coinbase-profiles-api
- collection_type: open
  name: Coinbase Advanced Trade Accounts Sell API
  slug: open-coinbase-sell-api
- collection_type: open
  name: Coinbase Advanced Trade Accounts Session API
  slug: open-coinbase-session-api
- collection_type: open
  name: Coinbase Advanced Trade Accounts Transactions API
  slug: open-coinbase-transactions-api
- collection_type: open
  name: Coinbase Advanced Trade Accounts Users API
  slug: open-coinbase-users-api
- collection_type: open
  name: Coinbase Advanced Trade Accounts Wallets API
  slug: open-coinbase-wallets-api
- collection_type: open
  name: Coinbase Advanced Trade Accounts Withdrawals API
  slug: open-coinbase-withdrawals-api
common:
- group: design
  href: https://artifacts.apis.io/coinbase/conventions/coinbase-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/coinbase-conventions.yml
- group: design
  href: https://artifacts.apis.io/coinbase/conventions/coinbase-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coinbase-conventions.yml
- group: design
  href: https://artifacts.apis.io/coinbase/rules/coinbase-rules.yml
  title: ''
  type: Spectral
  url: rules/coinbase-rules.yml
- group: design
  href: https://artifacts.apis.io/coinbase/rules/coinbase-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/coinbase-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/coinbase/rules/coinbase-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/coinbase-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/coinbase/vocabulary/coinbase-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coinbase-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/coinbase/asyncapi/coinbase-commerce-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/coinbase-commerce-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/coinbase/data-model/coinbase-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coinbase-data-model.yml
- group: auth
  href: https://artifacts.apis.io/coinbase/security/coinbase-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/coinbase-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/coinbase/errors/coinbase-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coinbase-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coinbase/conformance/coinbase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coinbase-conformance.yml
- group: agent
  href: https://artifacts.apis.io/coinbase/llms/coinbase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coinbase-llms.txt
- group: agent
  href: https://artifacts.apis.io/coinbase/mcp/coinbase-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coinbase-mcp.yml
- group: build
  href: https://artifacts.apis.io/coinbase/integrations/coinbase-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/coinbase-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/coinbase/plans/coinbase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coinbase-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/coinbase/rate-limits/coinbase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coinbase-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coinbase/finops/coinbase-finops.yml
  title: ''
  type: FinOps
  url: finops/coinbase-finops.yml
- group: other
  href: https://artifacts.apis.io/coinbase/capabilities/coinbase-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/coinbase-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/coinbase/overview
- group: agent
  href: https://artifacts.apis.io/coinbase/agentic-access/coinbase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coinbase-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/coinbase/security/coinbase-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/coinbase-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/coinbase/security/coinbase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coinbase-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/coinbase/authentication/coinbase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coinbase-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/coinbase
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.coinbase.com/developer-platform
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cdp.coinbase.com/
- group: company
  title: ''
  type: Website
  url: https://www.coinbase.com/
- group: company
  title: ''
  type: Blog
  url: https://www.coinbase.com/blog
- group: build
  title: ''
  type: GitHub
  url: https://github.com/coinbase
- group: start
  title: ''
  type: Login
  url: https://login.coinbase.com/
- group: operate
  title: ''
  type: Support
  url: https://help.coinbase.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coinbase.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coinbase.com/legal/user-agreement
- group: design
  href: https://artifacts.apis.io/coinbase/json-ld/coinbase-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coinbase-context.jsonld
- group: docs
  href: https://artifacts.apis.io/coinbase/json-schema/coinbase-order-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/coinbase-order-schema.json
- group: docs
  href: https://artifacts.apis.io/coinbase/json-schema/coinbase-charge-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/coinbase-charge-schema.json
- group: docs
  href: https://artifacts.apis.io/coinbase/json-schema/coinbase-product-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/coinbase-product-schema.json
- group: design
  href: https://artifacts.apis.io/coinbase/rules/coinbase-rules.yml
  title: ''
  type: Spectral Ruleset
  url: rules/coinbase-rules.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.cdp.coinbase.com/llms.txt
- group: build
  href: https://artifacts.apis.io/coinbase/packages/coinbase-packages.yml
  title: ''
  type: Packages
  url: packages/coinbase-packages.yml
- group: build
  href: https://artifacts.apis.io/coinbase/packages/coinbase-packages.yml
  title: ''
  type: SDKs
  url: packages/coinbase-packages.yml
- group: build
  href: https://artifacts.apis.io/coinbase/cli/coinbase-cli.yml
  title: ''
  type: CLI
  url: cli/coinbase-cli.yml
- group: agent
  href: https://artifacts.apis.io/coinbase/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/coinbase/well-known/coinbase-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coinbase-well-known.yml
- group: auth
  href: https://artifacts.apis.io/coinbase/well-known/coinbase-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/coinbase-security.txt
- group: design
  href: https://artifacts.apis.io/coinbase/asyncapi/coinbase-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/coinbase-webhooks.yml
- group: other
  href: https://artifacts.apis.io/coinbase/privacy/coinbase-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coinbase-privacy-policy.yml
created: '2026-03-20'
description: Coinbase is a leading cryptocurrency platform providing trading, custody, and payment infrastructure for individuals, businesses, and institutions. The Coinbase Developer Platform (CDP) exposes a wide product surface across retail trading (Advanced Trade), professional and institutional trading (Exchange and Prime), merchant payments (Commerce), fiat onboarding (Onramp), developer wallet integration (Wallet SDK), market and on-chain data (Data API), and AI agent toolkits (AgentKit). Authentication is performed using API keys with HMAC-SHA256 signatures (Advanced Trade, Exchange) or JWT bearer tokens (Prime, CDP), with WebSocket and FIX feeds available for low-latency market data and order management.
finops:
- has_sources: true
  method: generated
  name: Coinbase Finops
  primary_unit: ''
  service_category: Financial Services
  slug: coinbase-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coinbase.png
json_schemas:
- name: Account
  property_count: 11
  slug: coinbase-account
- name: Activity
  property_count: 8
  slug: coinbase-activity
- name: AddressBookEntry
  property_count: 5
  slug: coinbase-address-book-entry
- name: AddressBookEntry
  property_count: 5
  slug: coinbase-addressbookentry
- name: Allocation
  property_count: 10
  slug: coinbase-allocation
- name: Balance
  property_count: 2
  slug: coinbase-balance
- name: BuyConfig
  property_count: 1
  slug: coinbase-buy-config
- name: BuyQuoteRequest
  property_count: 6
  slug: coinbase-buy-quote-request
- name: BuyQuote
  property_count: 6
  slug: coinbase-buy-quote
- name: BuyConfig
  property_count: 1
  slug: coinbase-buyconfig
- name: BuyQuote
  property_count: 6
  slug: coinbase-buyquote
- name: BuyQuoteRequest
  property_count: 6
  slug: coinbase-buyquoterequest
- name: Candle
  property_count: 6
  slug: coinbase-candle
- name: Coinbase Commerce Charge
  property_count: 17
  slug: coinbase-charge
- name: Checkout
  property_count: 7
  slug: coinbase-checkout
- name: Conversion
  property_count: 6
  slug: coinbase-conversion
- name: CreateChargeRequest
  property_count: 7
  slug: coinbase-create-charge-request
- name: CreateCheckoutRequest
  property_count: 5
  slug: coinbase-create-checkout-request
- name: CreateInvoiceRequest
  property_count: 5
  slug: coinbase-create-invoice-request
- name: CreateOrderRequest_3
  property_count: 10
  slug: coinbase-create-order-request-3
- name: CreateChargeRequest
  property_count: 7
  slug: coinbase-createchargerequest
- name: CreateCheckoutRequest
  property_count: 5
  slug: coinbase-createcheckoutrequest
- name: CreateInvoiceRequest
  property_count: 5
  slug: coinbase-createinvoicerequest
- name: CreateOrderRequest
  property_count: 4
  slug: coinbase-createorderrequest
- name: Currency
  property_count: 5
  slug: coinbase-currency
- name: Event
  property_count: 6
  slug: coinbase-event
- name: Fill_2
  property_count: 10
  slug: coinbase-fill-2
- name: Fill_3
  property_count: 10
  slug: coinbase-fill-3
- name: Fill
  property_count: 10
  slug: coinbase-fill
- name: Hold
  property_count: 5
  slug: coinbase-hold
- name: Invoice
  property_count: 11
  slug: coinbase-invoice
- name: LedgerEntry
  property_count: 6
  slug: coinbase-ledger-entry
- name: LedgerEntry
  property_count: 6
  slug: coinbase-ledgerentry
- name: Order_3
  property_count: 15
  slug: coinbase-order-3
- name: OrderBook
  property_count: 3
  slug: coinbase-order-book
- name: Coinbase Order
  property_count: 22
  slug: coinbase-order
- name: OrderBook
  property_count: 3
  slug: coinbase-orderbook
- name: Pagination
  property_count: 6
  slug: coinbase-pagination
- name: PaymentCurrency
  property_count: 5
  slug: coinbase-payment-currency
- name: PaymentMethod
  property_count: 8
  slug: coinbase-payment-method
- name: Payment
  property_count: 5
  slug: coinbase-payment
- name: PaymentCurrency
  property_count: 5
  slug: coinbase-paymentcurrency
- name: PaymentMethod
  property_count: 8
  slug: coinbase-paymentmethod
- name: PortfolioBreakdown
  property_count: 3
  slug: coinbase-portfolio-breakdown
- name: Portfolio
  property_count: 4
  slug: coinbase-portfolio
- name: PortfolioBreakdown
  property_count: 3
  slug: coinbase-portfoliobreakdown
- name: PriceBook
  property_count: 4
  slug: coinbase-price-book
- name: PriceBook
  property_count: 4
  slug: coinbase-pricebook
- name: Coinbase Trading Product
  property_count: 20
  slug: coinbase-product
- name: Profile
  property_count: 6
  slug: coinbase-profile
- name: PurchaseCurrency
  property_count: 5
  slug: coinbase-purchase-currency
- name: PurchaseCurrency
  property_count: 5
  slug: coinbase-purchasecurrency
- name: SellQuoteRequest
  property_count: 5
  slug: coinbase-sell-quote-request
- name: SellQuote
  property_count: 4
  slug: coinbase-sell-quote
- name: SellQuote
  property_count: 4
  slug: coinbase-sellquote
- name: SellQuoteRequest
  property_count: 5
  slug: coinbase-sellquoterequest
- name: Ticker
  property_count: 7
  slug: coinbase-ticker
- name: Trade_2
  property_count: 5
  slug: coinbase-trade-2
- name: Trade
  property_count: 6
  slug: coinbase-trade
- name: Transaction
  property_count: 11
  slug: coinbase-transaction
- name: TransactionSummary
  property_count: 5
  slug: coinbase-transaction-summary
- name: TransactionSummary
  property_count: 5
  slug: coinbase-transactionsummary
- name: Transfer
  property_count: 6
  slug: coinbase-transfer
- name: User
  property_count: 4
  slug: coinbase-user
- name: Wallet
  property_count: 5
  slug: coinbase-wallet
json_structures:
- name: Coinbase Structure
  property_count: 0
  slug: coinbase-structure
jsonld:
- class_count: 0
  name: Coinbase Context
  property_count: 9
  slug: coinbase-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.cdp.coinbase.com over HTTP; 3 tools listed.
  name: Coinbase MCP Server
  slug: coinbase
modified: '2026-05-19'
name: Coinbase
nav: Providers
network: true
overview: 'Coinbase publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 52 APIs, including Accounts API, Activities API, Address Book API, and 49 more. Tagged areas include Blockchain, Cryptocurrency, Custody, Exchange, and On-Ramp.


  The Coinbase catalog on APIs.io includes 4 event-driven AsyncAPI specifications, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Coinbase''s developer surface includes authentication, documentation, engineering blog, GitHub presence, support, CLI, and 41 more developer resources.'
plans:
- name: Coinbase Plans Pricing
  plan_count: 11
  slug: coinbase-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 4
  name: Coinbase Rate Limits
  slug: coinbase-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Coinbase — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: coinbase-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Coinbase — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: coinbase-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Coinbase API Rules
  rule_count: 12
  severity_counts:
    error: 5
    hint: 0
    info: 2
    warn: 5
  slug: coinbase-rules
score:
  band: strong
  composite: 54.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 19.5
      score: 27.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 53.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.88
  coverage:
    artifact_dirs: 38
    catalog_earned: 64.0
    catalog_earned_first_party: 0.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 31.8
    contract_quality: 76.0
    developer_ergonomics: 67.9
    discoverability: 71.7
    operational_transparency: 28.6
  previous_composite: 54.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 44.4
      total: 54
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/coinbase/coinbase-2026-06-20T174726.png
security:
- kind: authentication
  name: Coinbase Authentication
  slug: coinbase-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Coinbase Domain Security
  slug: coinbase-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Coinbase Vulnerability Disclosure
  slug: coinbase-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 1
skills:
- name: cdp-setup
  slug: coinbase-cdp-setup
slug: coinbase
tags:
- Blockchain
- Cryptocurrency
- Custody
- Exchange
- On-Ramp
- Payments
- Trading
- Wallets
- Web3
- Agentic Commerce
- x402
- Real-Time
website: https://www.coinbase.com/
---
