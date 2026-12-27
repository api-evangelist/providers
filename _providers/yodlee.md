---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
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
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 47
  human_in_the_loop: 1
  name: Yodlee Agentic Access
  operation_count: 98
  slug: yodlee-agentic-access
  summary_line: 98 operations · 47 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: The Yodlee Account Verification API enables real-time verification of bank account ownership and balance. Supports verification workflows via FastLink 4, holder profile retrieval, verified account sta
  name: Yodlee Account Verification API
  slug: yodlee-account-verification-api
- description: FastLink 4 is Yodlee's white-label account aggregation widget that enables users to securely link their financial accounts. Provides a customizable embedded UI for account login, MFA, account selectio
  name: Yodlee FastLink
  slug: yodlee-fastlink
- baseURL: https://production.api.yodlee.com/ysl
  baseurl_source: declared
  description: Account verification customers looking to integrate with one of our payment partners can use the Account Token endpoints. These APIs allow creating a secure processor token for your user's verified fi
  name: Yodlee Account Token API
  phrasing_intents:
  - id: generatePaymentProcessorToken
    intent: Create a processor token for a payment processor
    question: How do I get a secure token for a user's verified account so a payment processor can access it?
  - id: revokePaymentProcessorToken
    intent: Revoke a processor token
    question: How do I stop my app from accessing a user's financial data by revoking the processor token?
  phrasing_ops: 2
  slug: yodlee-account-token-api
- baseURL: https://production.api.yodlee.com/ysl
  baseurl_source: declared
  description: Accounts API
  name: Yodlee Accounts API
  phrasing_intents:
  - id: getAssociatedAccounts
    intent: List accounts from a merged OB provider
    question: How do I see all the subsidiary accounts a financial institution merged into one Open Banking provider?
  - id: createManualAccount
    intent: Add a manual account
    question: How do I add a bank, card or investment account manually?
  - id: getAllAccounts
    intent: List a user's accounts
    question: Which accounts has the user added to their Yodlee profile?
  - id: migrateAccounts
    intent: Migrate accounts to Open Banking
    question: How do I migrate a user's accounts to Open Banking after they give consent?
  - id: evaluateAddress
    intent: Validate a real estate address
    question: How do I check that a real estate address is valid before adding it?
  - id: getAccount
    intent: Get an account's details
    question: What are the details of a specific account?
  - id: deleteAccount
    intent: Delete an account
    question: How do I remove an account from a user's profile?
  - id: updateAccount
    intent: Update an account
    question: How do I change the details of a manual or aggregated account?
  phrasing_ops: 10
  slug: yodlee-accounts-api
- baseURL: https://production.api.yodlee.com/ysl
  baseurl_source: declared
  description: Auth API
  name: Yodlee Auth API
  phrasing_intents:
  - id: generateAccessToken
    intent: Generate a client credential access token
    question: How do I get an access token for the Yodlee 1.1 APIs using my client ID and secret?
  - id: deleteToken
    intent: Revoke the current access token
    question: How do I revoke the access token I'm currently using?
  - id: deleteApiKey
    intent: Delete an API key
    question: How do I delete an API key I no longer use?
  - id: generateApiKey
    intent: Generate an API key with a public key
    question: How do I generate an API key for a customer?
  - id: getApiKeys
    intent: List a customer's API keys
    question: Which API keys exist for my customer?
  phrasing_ops: 5
  slug: yodlee-auth-api
- baseURL: https://production.api.yodlee.com/ysl
  baseurl_source: declared
  description: Cobrand API
  name: Yodlee Cobrand API
  phrasing_intents:
  - id: cobrandLogin
    intent: Log in as a cobrand
    question: How do I authenticate my cobrand and get a session token?
  - id: createSubscriptionEvent
    intent: Subscribe to a notification event
    question: How do I start receiving notifications when a refresh happens?
  - id: deleteSubscribedEvent
    intent: Unsubscribe from a notification event
    question: How do I stop receiving notifications for an event?
  - id: updateSubscribedEvent
    intent: Change a notification callback URL
    question: Can I change the callback URL for a notification event I already subscribed to?
  - id: cobrandLogout
    intent: Log out the cobrand
    question: How do I log out the cobrand session?
  - id: getSubscribedEvents
    intent: List subscribed notification events
    question: Which events am I subscribed to for notifications?
  - id: getPublicKey
    intent: Get the public key for credential encryption
    question: What public key should I use to encrypt user credentials before sending them?
  phrasing_ops: 7
  slug: yodlee-cobrand-api
- baseURL: https://production.api.yodlee.com/ysl
  baseurl_source: declared
  description: Configs API
  name: Yodlee Configs API
  phrasing_intents:
  - id: getSubscribedNotificationEvents
    intent: List webhook notification subscriptions
    question: Which events am I currently subscribed to for notifications?
  - id: getPublicEncryptionKey
    intent: Get the public key for credential encryption
    question: Where do I get the public key to encrypt user credentials?
  - id: createSubscriptionNotificationEvent
    intent: Subscribe to a notification event
    question: How do I start receiving notifications for a new event?
  - id: deleteSubscribedNotificationEvent
    intent: Unsubscribe from a notification event
    question: How do I stop receiving notifications for an event?
  - id: updateSubscribedNotificationEvent
    intent: Change a webhook callback URL
    question: How do I change the callback URL for an existing notification subscription?
  phrasing_ops: 5
  slug: yodlee-configs-api
- baseURL: https://production.api.yodlee.com/ysl
  baseurl_source: declared
  description: Consents API
  name: Yodlee Consents API
  phrasing_intents:
  - id: getConsentHistoryCount
    intent: Count a consent's history records
    question: How many history records exist for a given consent?
  - id: getConsentHistory
    intent: List a consent's history events
    question: What happened to a consent over time?
  - id: getConsentDetails
    intent: Get a consent's authorization details
    question: Where do I send a user to authorize a consent?
  - id: updateConsent
    intent: Accept a consent
    question: How do I capture a user's acceptance of a consent?
  - id: getConsentPreferences
    intent: Get a consent's preferences
    question: What preferences are set on a consent?
  - id: renewConsent
    intent: Renew a consent
    question: How do I renew a consent before it expires?
  - id: createConsent
    intent: Generate a consent for a provider
    question: How do I generate a consent for a bank or biller?
  - id: getConsents
    intent: List a user's consents
    question: Which consents has a user submitted?
  phrasing_ops: 8
  slug: yodlee-consents-api
- baseURL: https://production.api.yodlee.com/ysl
  baseurl_source: declared
  description: DataExtracts API
  name: Yodlee DataExtracts API
  phrasing_intents:
  - id: getDataExtractsUserData
    intent: Get a user's modified data for a period
    question: How do I pull updated account, transaction and holdings data for a user between two times?
  - id: getDataExtractsEvents
    intent: List data extract events for a time range
    question: Which users had data modified in the system during a given period?
  phrasing_ops: 2
  slug: yodlee-dataextracts-api
- baseURL: https://production.api.yodlee.com/ysl
  baseurl_source: declared
  description: Derived API
  name: Yodlee Derived API
  phrasing_intents:
  - id: getNetworth
    intent: Get a user's net worth
    question: What is my net worth today?
  - id: getTransactionSummary
    intent: Summarize transaction spending by category
    question: How much have I spent on groceries this month?
  - id: getHoldingSummary
    intent: Summarize asset holdings by classification
    question: What is my portfolio's asset classification?
  phrasing_ops: 3
  slug: yodlee-derived-api
- baseURL: https://production.api.yodlee.com/ysl
  baseurl_source: declared
  description: Documents API
  name: Yodlee Documents API
  phrasing_intents:
  - id: downloadDocument
    intent: Download a document
    question: How do I download a document by its ID?
  - id: deleteDocument
    intent: Delete a document
    question: How do I delete a document?
  - id: getDocuments
    intent: Search or list documents
    question: How do I find my bank statements or tax documents?
  phrasing_ops: 3
  slug: yodlee-documents-api
- baseURL: https://production.api.yodlee.com/ysl
  baseurl_source: declared
  description: Holdings API
  name: Yodlee Holdings API
  phrasing_intents:
  - id: getAssetClassificationList
    intent: List asset classifications
    question: What asset classifications like country, sector and style does the holdings service support?
  - id: getSecurities
    intent: Get security details for holdings
    question: How do I get the security information for a holding?
  - id: addHolding
    intent: Add a manual holding
    question: How do I add a manually tracked holding to an investment account?
  - id: getHoldings
    intent: List a user's holdings
    question: What holdings does a user have across their accounts?
  - id: getHoldingTypeList
    intent: List holding types
    question: Which holding types are supported, like stock, bond or future?
  phrasing_ops: 5
  slug: yodlee-holdings-api
- baseURL: https://production.api.yodlee.com/ysl
  baseurl_source: declared
  description: Institutions API
  name: Yodlee Institutions API
  phrasing_intents:
  - id: getInstitutions
    intent: Find financial institutions
    question: Which credential-based and Open Banking institutions are enabled for my customer?
  phrasing_ops: 1
  slug: yodlee-institutions-api
- baseURL: https://production.api.yodlee.com/ysl
  baseurl_source: declared
  description: 'Yodlee''s payment processor partners can use the Payment Processor endpoints to access verified account details using the <code>processorToken</code> created and shared by mutual customers. These APIs '
  name: Yodlee Payment Processor API
  phrasing_intents:
  - id: getVerifiedAccountHolder
    intent: Get the holder of a verified account
    question: Who is the account holder for the verified financial account?
  - id: getVerifiedAccountBalance
    intent: Get the balance of a verified account
    question: What is the current balance of the verified financial account?
  - id: getVerifiedAccount
    intent: Get details of the payment processor's verified account
    question: What are the name, type and balance of the bank account tied to my payment processor token?
  phrasing_ops: 3
  slug: yodlee-payment-processor-api
- baseURL: https://production.api.yodlee.com/ysl
  baseurl_source: declared
  description: Providers API
  name: Yodlee Providers API
  phrasing_intents:
  - id: getAllProviders
    intent: Search enabled financial institution providers
    question: Which banks and credit unions are enabled for my Yodlee customer?
  - id: getProvider
    intent: Get details of one provider
    question: What login form fields does a specific bank require?
  - id: getProvidersCount
    intent: Count enabled financial institution providers
    question: How many providers match my search?
  phrasing_ops: 3
  slug: yodlee-providers-api
- baseURL: https://production.api.yodlee.com/ysl
  baseurl_source: declared
  description: Risk Analytics API
  name: Yodlee Risk Analytics API
  phrasing_intents:
  - id: riskAnalytics
    intent: Get risk analytics for a verified account
    question: How risky is a consumer's bank account according to Yodlee risk analytics?
  phrasing_ops: 1
  slug: yodlee-risk-analytics-api
- baseURL: https://production.api.yodlee.com/ysl
  baseurl_source: declared
  description: Statements API
  name: Yodlee Statements API
  phrasing_intents:
  - id: getStatements
    intent: List account statements
    question: What statements are available for my accounts?
  phrasing_ops: 1
  slug: yodlee-statements-api
- baseURL: https://production.api.yodlee.com/ysl
  baseurl_source: declared
  description: Transactions API
  name: Yodlee Transactions API
  phrasing_intents:
  - id: getTransactions
    intent: List a user's transactions
    question: How do I pull a user's transaction history for the last 30 days?
  - id: updateTransaction
    intent: Update a transaction's category or description
    question: How do I change the category or merchant description on a transaction?
  - id: runTransactionCategorizationRule
    intent: Run a transaction categorization rule
    question: How do I apply a categorization rule to transactions right now?
  - id: deleteTransactionCategorizationRule
    intent: Delete a transaction categorization rule
    question: How do I delete a user-defined transaction categorization rule?
  - id: updateTransactionCategorizationRule
    intent: Update a transaction categorization rule
    question: How do I change the conditions of an existing transaction categorization rule?
  - id: getTransactionsCount
    intent: Count a user's transactions
    question: How many transactions does a user have matching certain filters?
  - id: getTransactionCategorizationRules
    intent: List transaction categorization rules
    question: What transaction categorization rules are set up for a user?
  - id: deleteTransactionCategory
    intent: Delete a transaction category
    question: How do I delete a user-defined transaction category?
  phrasing_ops: 15
  slug: yodlee-transactions-api
- baseURL: https://production.api.yodlee.com/ysl
  baseurl_source: declared
  description: Users API
  name: Yodlee User API
  phrasing_intents:
  - id: samlLogin
    intent: Log in a user with a SAML response
    question: How do I authenticate a system user with a SAML response?
  - id: getAccessTokens
    intent: Get access tokens for registered apps
    question: How do I get the access tokens for my registered applications?
  - id: getUser
    intent: Get the current user's profile
    question: What profile and preferences does the logged-in user have?
  - id: updateUser
    intent: Update the current user's details
    question: How do I change my name, address or currency preference?
  - id: unregister
    intent: Delete the current user
    question: How do I permanently delete a user from Yodlee?
  - id: registerUser
    intent: Register a new user
    question: How do I register a new user with a login name?
  - id: userLogout
    intent: Log out the current user
    question: How do I log out of the application?
  phrasing_ops: 7
  slug: yodlee-user-api
- baseURL: https://production.api.yodlee.com/ysl
  baseurl_source: declared
  description: User Documents API
  name: Yodlee User Documents API
  phrasing_intents:
  - id: getuserdocuments
    intent: Search or retrieve user document metadata
    question: Can I search the PDF documents a user uploaded through FastLink 4?
  - id: deleteuserdocuments
    intent: Delete user documents
    question: Can I delete PDF documents a user uploaded through FastLink 4?
  phrasing_ops: 2
  slug: yodlee-user-documents-api
- baseURL: https://production.api.yodlee.com/ysl
  baseurl_source: declared
  description: Verification API
  name: Yodlee Verification API
  phrasing_intents:
  - id: getVerifiedAccounts
    intent: List accounts verified for ownership
    question: Which of the user's bank accounts passed verification?
  - id: getHolderProfile
    intent: Get the user's profile from verified accounts
    question: What name, email and address does the bank hold for the user?
  - id: getClassificationSummary
    intent: Summarize transactions for a verified account
    question: What does the transaction classification look like for a verified account?
  - id: initiateMatchingOrChallengeDepositeVerification
    intent: Start matching or challenge deposit verification
    question: How do I start verifying account ownership with the matching service?
  - id: getVerificationStatus
    intent: Check verification status of accounts
    question: Has the user's account verification been completed yet?
  - id: verifyChallengeDeposit
    intent: Complete challenge deposit verification
    question: How do I confirm the microtransactions I entered during challenge deposit verification?
  phrasing_ops: 6
  slug: yodlee-verification-api
- baseURL: https://production.api.yodlee.com/ysl
  baseurl_source: declared
  description: Verify Account API
  name: Yodlee Verify Account API
  phrasing_intents:
  - id: initiateAccountVerification
    intent: Verify a user's bank account with transactions
    question: How do I prove a user owns a bank account by matching transactions?
  phrasing_ops: 1
  slug: yodlee-verify-account-api
- baseURL: https://production.api.yodlee.com/ysl
  baseurl_source: declared
  description: Provider Accounts API
  name: Yodlee Provider Accounts API
  phrasing_intents:
  - id: updatePreferences
    intent: Update a provider account's preferences
    question: How do I stop data extracts from being sent for a linked bank account?
  - id: getProviderAccount
    intent: Get a provider account's status and MFA questions
    question: Has the account linking process for a provider account finished?
  - id: deleteProviderAccount
    intent: Delete a provider account
    question: How do I remove a linked bank account from the Yodlee system?
  - id: linkProviderAccount
    intent: Link a user's account to a provider site
    question: How do I link a user's bank account to a provider site?
  - id: getAllProviderAccounts
    intent: List all provider accounts
    question: Which provider accounts has the user linked, including failed ones?
  - id: editCredentialsOrRefreshProviderAccount
    intent: Refresh accounts or update credentials
    question: How do I pull the latest data for linked accounts from the provider site?
  - id: refreshProviderAccount
    intent: Refresh provider accounts with a config
    question: How do I refresh non-MFA provider accounts against a config name?
  - id: getProviderAccountProfiles
    intent: Get user profile details for provider accounts
    question: What user profile details are stored for a provider account?
  phrasing_ops: 8
  slug: yodlee-provider-accounts-api
artifact_total: 52
collections:
- collection_type: open
  name: Yodlee Core APIs Account Token API
  slug: open-yodlee-account-token-api
- collection_type: open
  name: Yodlee Core APIs Account Token Accounts API
  slug: open-yodlee-accounts-api
- collection_type: open
  name: Yodlee Core APIs Account Token Auth API
  slug: open-yodlee-auth-api
- collection_type: open
  name: Yodlee Core APIs Account Token Cobrand API
  slug: open-yodlee-cobrand-api
- collection_type: open
  name: Yodlee Core APIs Account Token Configs API
  slug: open-yodlee-configs-api
- collection_type: open
  name: Yodlee Core APIs Account Token Consents API
  slug: open-yodlee-consents-api
- collection_type: open
  name: Yodlee Core APIs
  slug: open-yodlee-core
- collection_type: open
  name: Yodlee Core APIs Account Token DataExtracts API
  slug: open-yodlee-dataextracts-api
- collection_type: open
  name: Yodlee Core APIs Account Token Derived API
  slug: open-yodlee-derived-api
- collection_type: open
  name: Yodlee Core APIs Account Token Documents API
  slug: open-yodlee-documents-api
- collection_type: open
  name: Yodlee Core APIs Account Token Holdings API
  slug: open-yodlee-holdings-api
- collection_type: open
  name: Yodlee Core APIs Account Token Institutions API
  slug: open-yodlee-institutions-api
- collection_type: open
  name: Yodlee Core APIs Account Token Payment Processor API
  slug: open-yodlee-payment-processor-api
- collection_type: open
  name: Yodlee Core APIs Account Token ProviderAccounts API
  slug: open-yodlee-provideraccounts-api
- collection_type: open
  name: Yodlee Core APIs Account Token Providers API
  slug: open-yodlee-providers-api
- collection_type: open
  name: Yodlee Core APIs Account Token Risk Analytics API
  slug: open-yodlee-risk-analytics-api
- collection_type: open
  name: Yodlee Core APIs Account Token Statements API
  slug: open-yodlee-statements-api
- collection_type: open
  name: Yodlee Core APIs Account Token Transactions API
  slug: open-yodlee-transactions-api
- collection_type: open
  name: Yodlee Core APIs Account Token User API
  slug: open-yodlee-user-api
- collection_type: open
  name: Yodlee Core APIs Account Token User Documents API
  slug: open-yodlee-user-documents-api
- collection_type: open
  name: Yodlee Core APIs Account Token Verification API
  slug: open-yodlee-verification-api
- collection_type: open
  name: Yodlee Core APIs Account Token Verify Account API
  slug: open-yodlee-verify-account-api
common:
- group: other
  href: https://artifacts.apis.io/yodlee/capabilities/yodlee-capability-edges.yml
  title: Yodlee Business Capability Map
  type: CapabilityMap
  url: capabilities/yodlee-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/yodlee/plans/yodlee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yodlee-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/yodlee/rate-limits/yodlee-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/yodlee-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/yodlee/finops/yodlee-finops.yml
  title: ''
  type: FinOps
  url: finops/yodlee-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.yodlee.com/company/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.yodlee.com/legal/privacy-notice
- group: start
  title: ''
  type: Signup
  url: https://developer.yodlee.com/user/register
- group: agent
  href: https://artifacts.apis.io/yodlee/agentic-access/yodlee-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yodlee-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/yodlee/security/yodlee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yodlee-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/yodlee
- group: company
  title: ''
  type: Website
  url: https://www.yodlee.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.yodlee.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.yodlee.com/resources/yodlee/yodlee-api-overview/docs
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/yodlee/refs/heads/main/openapi/yodlee-core-openapi.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/yodlee
- group: build
  title: ''
  type: SDKs
  url: https://github.com/Yodlee/java-sdk
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.yodlee.com/docs/getting-started
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/yodlee/refs/heads/main/vocabulary/yodlee-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/yodlee/privacy/yodlee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/yodlee-privacy-policy.yml
created: '2026-03-27'
description: Yodlee (Envestnet | Yodlee) is a financial data aggregation platform providing unified API access to bank accounts, credit card transactions, investments, loans, and insurance data across thousands of financial institutions. The Yodlee Core APIs v1.1 enable secure account aggregation, transaction enrichment, risk analytics, consent management, and account verification for fintech applications.
examples:
- key_count: 2
  name: Yodlee Core Get Transactions Example
  slug: yodlee-core-get-transactions-example
finops:
- has_sources: true
  method: generated
  name: Yodlee Finops
  primary_unit: ''
  service_category: Financial Data Aggregation
  slug: yodlee-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/yodlee.png
layout: provider
modified: '2026-05-19'
name: Yodlee
nav: Providers
network: true
overview: 'Yodlee publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Account Token API, Accounts API, Auth API, and 20 more. Tagged areas include Financial Data, Data Aggregation, Banking, Fintech, and Open Finance.


  The Yodlee catalog on APIs.io includes 1 Spectral governance ruleset.


  Yodlee''s developer surface includes engineering blog, signup flow, documentation, getting-started guide, and 15 more developer resources.'
plans:
- name: Yodlee Plans Pricing
  plan_count: 1
  slug: yodlee-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 1
  name: Yodlee Rate Limits
  slug: yodlee-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Yodlee API Rules
  rule_count: 62
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 11
  slug: yodlee-rules
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.22
      facet: regulatory
      mean: 20.4
      score: 5.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.8
  coverage:
    artifact_dirs: 24
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 63.7
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 26.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 21
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/yodlee/yodlee-2026-06-20T201752.png
security:
- kind: domain-security
  name: Yodlee Domain Security
  slug: yodlee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: yodlee
tags:
- Financial Data
- Data Aggregation
- Banking
- Fintech
- Open Finance
website: https://www.yodlee.com/
---
