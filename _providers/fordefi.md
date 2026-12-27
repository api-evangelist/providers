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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 43
  human_in_the_loop: 0
  name: Fordefi Agentic Access
  operation_count: 75
  slug: fordefi-agentic-access
  summary_line: 75 operations · 43 acting
api_count: 1
apis:
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  description: These endpoints allow you to list the contacts in your address book.<br><br>To add/remove contacts, visit the Fordefi web console. See the <a href='https://docs.fordefi.com/user-guide/address-book'>us
  name: Fordefi Address Book API
  phrasing_intents:
  - id: create_contact_api_v1_addressbook_contacts_post
    intent: Add an address book contact
    question: How do I add a new recipient address to the address book?
  - id: list_contacts_api_v1_addressbook_contacts_get
    intent: List address book contacts
    question: Which addresses are in my organization's address book?
  - id: create_batch_contacts_api_v1_addressbook_contacts_batch_post
    intent: Add several address book contacts at once
    question: Can I bulk add many addresses to the address book in one request?
  - id: abort_contact_change_proposal_api_v1_addressbook_contacts_proposals__proposal_id__abort_post
    intent: Abort an address book change proposal
    question: How do I cancel a pending change to an address book contact?
  - id: edit_contact_api_v1_addressbook_contacts__id__proposals_post
    intent: Edit an address book contact
    question: Can I change a contact's name or chain in the address book?
  phrasing_ops: 5
  slug: fordefi-address-book-api
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  description: These endpoints allow you to get information about the assets in your organization, including metadata, balances, and prices. <br><br> Fordefi supports native assets and fungible tokens on each of the
  name: Fordefi Assets API
  phrasing_intents:
  - id: get_owned_asset_api_v1_assets_owned_assets__id__get
    intent: Get one asset owned by my org
    question: How do I look up a single asset my organization holds?
  - id: list_owned_assets_api_v1_assets_owned_assets_get
    intent: List assets owned by my org
    question: Which assets does my organization hold?
  - id: update_asset_configuration_api_v1_assets_put
    intent: Hide or show an asset across the org
    question: How do I hide an asset so it doesn't show up in my asset list?
  - id: fetch_asset_prices_api_v1_assets_prices_post
    intent: Get prices for assets
    question: What is the current price of a set of assets?
  - id: create_asset_info_api_v1_assets_asset_infos_post
    intent: Add asset info to the platform
    question: How do I add metadata for a token that isn't in the platform yet?
  phrasing_ops: 5
  slug: fordefi-assets-api
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  description: These endpoints allow you to manage audit logs. <br><br> Audit logs are used to track the actions of users in your organization.
  name: Fordefi Audit Log API
  phrasing_intents:
  - id: list_audit_log_records_api_v1_audit_log_get
    intent: List audit log records
    question: Who changed settings in my organization recently?
  - id: export_audit_log_api_v1_audit_log_export_get
    intent: Export audit log as CSV
    question: Can I download the audit log as a CSV file?
  phrasing_ops: 2
  slug: fordefi-audit-log-api
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  description: These endpoints allow you to manage end-user authorization tokens used for Fordefi's WaaS solution.<br><br>Authorization tokens allow end users to authenticate with Fordefi. Each end user can have a m
  name: Fordefi Authorization Tokens API
  phrasing_intents:
  - id: issue_authorization_token_api_v1_authorization_tokens_post
    intent: Issue an authorization token for an end user
    question: How do I give an end user an authorization token to use the WaaS solution?
  - id: list_authorization_tokens_api_v1_authorization_tokens_get
    intent: List end users' authorization tokens
    question: Which authorization tokens have my end users issued?
  - id: delete_authorization_token_api_v1_authorization_tokens__id__delete
    intent: Revoke an end user's authorization token
    question: How do I revoke an end user's authorization token?
  phrasing_ops: 3
  slug: fordefi-authorization-tokens-api
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  description: These endpoints allow you to manage batch transactions on the Fordefi platform. <br><br> Batch transactions are currently supported only on Solana, for the purpose of supporting the `signAllTransactio
  name: Fordefi Batch Transactions API
  phrasing_intents:
  - id: create_batch_transaction_api_v1_batch_transactions_post
    intent: Create a batch of Solana transactions
    question: How do I send a batch of transactions from a vault on Solana?
  - id: predict_batch_transaction_api_v1_batch_transactions_predict_post
    intent: Simulate a batch transaction
    question: Can I see how a batch of transactions would change token balances before sending it?
  - id: abort_batch_transaction_api_v1_batch_transactions__batch_id__abort_post
    intent: Abort a batch transaction
    question: How do I cancel a batch of transactions that is still pending?
  - id: approve_batch_transaction_api_v1_batch_transactions__batch_id__approve_post
    intent: Approve a batch transaction
    question: What do I need to approve a batch of transactions?
  phrasing_ops: 4
  slug: fordefi-batch-transactions-api
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  description: These endpoints allow you to get information about blockchains supported by Fordefi.
  name: Fordefi Blockchains API
  phrasing_intents:
  - id: list_chains_api_v1_blockchains_get
    intent: List supported blockchains
    question: Which blockchains does Fordefi support?
  - id: get_suggested_fees_api_v1_blockchains_suggested_fees_get
    intent: Get suggested fees for a network
    question: What fee should I suggest for a transaction on a given network?
  phrasing_ops: 2
  slug: fordefi-blockchains-api
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  conformant_ops: 1
  description: The Enclave Keys API from Fordefi — 1 operation(s) for enclave keys.
  name: Fordefi Enclave Keys API
  phrasing_intents:
  - id: list_enclave_keys_api_v1_enclave_keys_get
    intent: Get the public keys of the enclave
    question: What public keys does the enclave publish?
  phrasing_ops: 1
  slug: fordefi-enclave-keys-api
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  description: 'These endpoints allow you to manage WaaS end-users. <br><br> End users correspond to users of the platform who has integrated the Fordefi WaaS solution. For example, in the case of a retail platform, '
  name: Fordefi End Users API
  phrasing_intents:
  - id: list_end_users_api_v1_end_users_get
    intent: List end users
    question: Which end users have I created in Fordefi?
  - id: create_end_user_api_v1_end_users_post
    intent: Create an end user
    question: How do I register a new end user with an external ID?
  - id: get_current_end_user_api_v1_end_users_current_get
    intent: Get the current end user
    question: Which end user is my app signed in as?
  - id: get_end_user_api_v1_end_users__id__get
    intent: Get an end user
    question: What details are stored for a specific end user?
  - id: delete_end_user_api_v1_end_users__id__delete
    intent: Delete an end user
    question: How do I remove an end user I no longer need?
  - id: set_export_end_user_keys_permissions_api_v1_end_users__id__set_export_end_user_keys_permissions_put
    intent: Allow or block end user key exports
    question: Can I stop an end user from exporting their keyset?
  phrasing_ops: 6
  slug: fordefi-end-users-api
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  description: These endpoints allow you to manage asynchronous actions such as data exports.
  name: Fordefi Exports API
  phrasing_intents:
  - id: get_export_api_v1_exports__id__get
    intent: Get an export
    question: Has my data export finished yet?
  - id: abort_export_api_v1_exports__id__abort_post
    intent: Abort an export
    question: How do I stop a data export that's still running?
  phrasing_ops: 2
  slug: fordefi-exports-api
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  description: The Organizations API from Fordefi — 4 operation(s) for organizations.
  name: Fordefi Organizations API
  phrasing_intents:
  - id: import_keys_api_v1_organizations_import_keys_post
    intent: Import keys into an organization
    question: How do I import a Fireblocks backup zip into my organization?
  - id: abort_import_keys_api_v1_organizations_abort_import_keys_post
    intent: Abort an organization key import
    question: How do I stop a key import that's in progress?
  - id: get_import_keys_status_api_v1_organizations_import_keys_status_get
    intent: Check the status of a key import
    question: Is my organization key import finished?
  - id: list_keys_api_v1_organizations_list_keys_get
    intent: List imported keys for an organization
    question: Which keys have I imported into my organization?
  phrasing_ops: 4
  slug: fordefi-organizations-api
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  description: These endpoints allow you to manage swaps.
  name: Fordefi Swaps API
  phrasing_intents:
  - id: get_providers_api_v1_swaps_providers__chain_type__get
    intent: List swap providers for a chain
    question: Which swap providers are available on a given chain?
  - id: get_quotes_api_v1_swaps_quotes_post
    intent: Get swap quotes between assets
    question: What will I get when I swap a given amount of one token for another?
  - id: create_transaction_api_v1_swaps_post
    intent: Execute a spot swap
    question: How do I actually execute a swap once I have a quote?
  - id: predict_transaction_api_v1_swaps_predict_post
    intent: Simulate a swap before executing
    question: Can I simulate a swap and see the fee estimate before I send it?
  phrasing_ops: 4
  slug: fordefi-swaps-api
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  description: 'These endpoints allow you to manage transactions on the Fordefi platform. <br><br> A transaction represents an operation that can be one of the following: <ul> <li>An on-chain action that modifies blo'
  name: Fordefi Transactions API
  phrasing_intents:
  - id: export_transactions_api_v1_transactions_export_get
    intent: Export filtered transactions
    question: How do I export transactions that moved funds on a particular chain?
  - id: index_transaction_by_hash_api_v1_transactions_index_by_hash_post
    intent: Index a transaction by its hash
    question: How do I index a transaction on-chain by its hash so it shows up in my vault?
  - id: get_transaction_api_v1_transactions__id__get
    intent: Get a transaction
    question: What are the details of a specific transaction?
  - id: list_transactions_api_v1_transactions_get
    intent: List transactions
    question: Which transactions have been created in my organization?
  - id: create_transaction_api_v1_transactions_post
    intent: Create a transaction
    question: How do I create a new transaction on a vault?
  - id: create_transfer_api_v1_transactions_transfer_post
    intent: Create a basic transfer
    question: How do I send funds from a vault to an address?
  - id: create_transaction_and_wait_api_v1_transactions_create_and_wait_post
    intent: Create a transaction and wait for a state
    question: How do I create a transaction and wait until it reaches a given state?
  - id: approve_transaction_api_v1_transactions__id__approve_post
    intent: Approve a transaction
    question: How do I approve a transaction that is waiting for approval?
  phrasing_ops: 16
  slug: fordefi-transactions-api
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  description: These endpoints allow you to view your user groups. <br><br> User Groups are used to collectively manage policies and view permissions for a group of users. <br><br> The API is read-only. To manage us
  name: Fordefi User Groups API
  phrasing_intents:
  - id: list_user_groups_api_v1_user_groups_get
    intent: List user groups
    question: Which user groups exist in my account?
  - id: get_user_group_api_v1_user_groups__id__get
    intent: Get a user group
    question: What are the details of one user group?
  phrasing_ops: 2
  slug: fordefi-user-groups-api
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  description: 'These endpoints allow you to get information about users in your Fordefi organization. There are several types of users in the Fordefi platform: - **Person**: A human user of the platform. - **API Use'
  name: Fordefi Users API
  phrasing_intents:
  - id: list_users_api_v1_users_get
    intent: List users in the organization
    question: Who are the users in my Fordefi organization?
  - id: get_user_api_v1_users__id__get
    intent: Get a user by ID
    question: How do I look up one user's details from their ID?
  phrasing_ops: 2
  slug: fordefi-users-api
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  description: These endpoints allow you to view your vault groups. <br><br> Vault Groups are used to collectively manage policies and view permissions for a group of vaults. <br><br> The API is read-only. To manage
  name: Fordefi Vault Groups API
  phrasing_intents:
  - id: list_vault_groups_api_v1_vault_groups_get
    intent: List vault groups
    question: Which vault groups exist in my organization?
  phrasing_ops: 1
  slug: fordefi-vault-groups-api
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  description: These endpoints allow you to manage vaults. <br><br> A vault is the basic unit to manage funds. Each vault supports a single "chain family", such as EVM, Bitcoin, Solana, Cosmos, etc., determined by t
  name: Fordefi Vaults API
  phrasing_intents:
  - id: list_vaults_api_v1_vaults_get
    intent: List vaults
    question: Which vaults exist in my organization?
  - id: create_vault_api_v1_vaults_post
    intent: Create a vault
    question: How do I create a vault for a new end user?
  - id: export_vaults_with_assets_async_api_v1_vaults_export_async_get
    intent: Export vault balances as CSV
    question: Can I get a CSV of every vault's balances across all chains?
  - id: get_vault_api_v1_vaults__id__get
    intent: Get a vault
    question: What are the details of one vault?
  - id: get_vault_asset_api_v1_vaults__id__assets__asset_id__get
    intent: Get one asset in a vault
    question: How much of a specific asset is in a vault?
  - id: get_vault_assets_api_v1_vaults__id__assets_get
    intent: List all assets in a vault
    question: Which assets does a vault hold?
  - id: submit_update_vault_change_proposal_api_v1_vaults__id__proposals_post
    intent: Propose a vault change
    question: How do I propose a change to a vault's settings?
  - id: archive_vault_api_v1_vaults__id__archive_post
    intent: Archive a vault
    question: How do I archive a vault I no longer use?
  phrasing_ops: 13
  slug: fordefi-vaults-api
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  description: 'These endpoints allow you to manually trigger your pre-configured webhooks.<br><br><a href=''https://docs.fordefi.com/reference/webhooks''>Use Webhooks</a> describes how to configure webhooks, validate '
  name: Fordefi Webhooks API
  phrasing_intents:
  - id: test_webhook_api_v1_webhooks_test_post
    intent: Send a test webhook to an endpoint
    question: How do I test that my webhook endpoint actually receives events?
  - id: trigger_transaction_webhook_api_v1_webhooks_trigger_transaction__id__post
    intent: Trigger webhooks for a transaction
    question: How do I send transaction create and latest state webhooks for a transaction?
  - id: trigger_audit_log_webhook_api_v1_webhooks_trigger_audit_log__id__post
    intent: Trigger webhooks for an audit log record
    question: How do I send audit log webhooks for a record?
  phrasing_ops: 3
  slug: fordefi-webhooks-api
artifact_total: 43
asyncapis:
- description: ''
  name: Fordefi Webhooks
  slug: fordefi-webhooks
collections:
- collection_type: open
  name: Fordefi Address Book API
  slug: open-fordefi-address-book-api
- collection_type: open
  name: Fordefi Address Book Assets API
  slug: open-fordefi-assets-api
- collection_type: open
  name: Fordefi Address Book Audit Log API
  slug: open-fordefi-audit-log-api
- collection_type: open
  name: Fordefi Address Book Authorization Tokens API
  slug: open-fordefi-authorization-tokens-api
- collection_type: open
  name: Fordefi Address Book Batch Transactions API
  slug: open-fordefi-batch-transactions-api
- collection_type: open
  name: Fordefi Address Book Blockchains API
  slug: open-fordefi-blockchains-api
- collection_type: open
  name: Fordefi Address Book Enclave Keys API
  slug: open-fordefi-enclave-keys-api
- collection_type: open
  name: Fordefi Address Book End Users API
  slug: open-fordefi-end-users-api
- collection_type: open
  name: Fordefi Address Book Exports API
  slug: open-fordefi-exports-api
- collection_type: open
  name: Fordefi Address Book Organizations API
  slug: open-fordefi-organizations-api
- collection_type: open
  name: Fordefi Address Book Swaps API
  slug: open-fordefi-swaps-api
- collection_type: open
  name: Fordefi Address Book Transactions API
  slug: open-fordefi-transactions-api
- collection_type: open
  name: Fordefi Address Book User Groups API
  slug: open-fordefi-user-groups-api
- collection_type: open
  name: Fordefi Address Book Users API
  slug: open-fordefi-users-api
- collection_type: open
  name: Fordefi Address Book Vault Groups API
  slug: open-fordefi-vault-groups-api
- collection_type: open
  name: Fordefi Address Book Vaults API
  slug: open-fordefi-vaults-api
- collection_type: open
  name: Fordefi Address Book Webhooks API
  slug: open-fordefi-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/fordefi/capabilities/fordefi-capability-edges.yml
  title: Fordefi Business Capability Map
  type: CapabilityMap
  url: capabilities/fordefi-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/fordefi/overview
- group: company
  title: ''
  type: Blog
  url: https://medium.com/fordefi
- group: company
  title: ''
  type: BlogRSS
  url: https://medium.com/feed/fordefi
- group: company
  title: ''
  type: Website
  url: https://fordefi.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fordefi.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fordefi.com/developers/api-overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fordefi.com/api/openapi
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fordefi.com/developers/getting-started/create-an-api-user
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FordefiHQ
- group: company
  title: ''
  type: Blog
  url: https://blog.fordefi.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fordefi.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.fordefi.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fordefi.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fordefi.com/privacy-policy
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.fordefi.com/changelog/upcoming
- group: auth
  title: ''
  type: Compliance
  url: https://fordefi.com/solutions/mpc-security
- group: operate
  href: https://artifacts.apis.io/fordefi/changelog/fordefi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fordefi-changelog.yml
- group: design
  href: https://artifacts.apis.io/fordefi/lifecycle/fordefi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fordefi-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/fordefi/authentication/fordefi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fordefi-authentication.yml
- group: design
  href: https://artifacts.apis.io/fordefi/conventions/fordefi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fordefi-conventions.yml
- group: design
  href: https://artifacts.apis.io/fordefi/conventions/fordefi-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fordefi-conventions.yml
- group: design
  href: https://artifacts.apis.io/fordefi/errors/fordefi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fordefi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fordefi/data-model/fordefi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fordefi-data-model.yml
- group: design
  href: https://artifacts.apis.io/fordefi/asyncapi/fordefi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fordefi-webhooks.yml
- group: build
  href: https://artifacts.apis.io/fordefi/packages/fordefi-packages.yml
  title: ''
  type: Packages
  url: packages/fordefi-packages.yml
- group: build
  href: https://artifacts.apis.io/fordefi/packages/fordefi-packages.yml
  title: ''
  type: SDKs
  url: packages/fordefi-packages.yml
- group: agent
  href: https://artifacts.apis.io/fordefi/mcp/fordefi-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/fordefi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fordefi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/fordefi/llms/fordefi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fordefi-llms.txt
- group: other
  href: https://artifacts.apis.io/fordefi/overlays/fordefi-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fordefi-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/fordefi/conformance/fordefi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fordefi-conformance.yml
- group: auth
  href: https://artifacts.apis.io/fordefi/security/fordefi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fordefi-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fordefi/security/fordefi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fordefi-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/fordefi/agentic-access/fordefi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fordefi-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fordefi/terms/fordefi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fordefi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fordefi/privacy/fordefi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fordefi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fordefi/compliance/fordefi-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fordefi-compliance.yml
- group: other
  href: https://artifacts.apis.io/fordefi/eligibility/fordefi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fordefi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fordefi/ai-preferences/fordefi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fordefi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fordefi/data-license/fordefi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fordefi-data-license.yml
created: '2026-07-17'
description: Fordefi is an institutional MPC (multi-party computation) wallet and digital-asset security platform for DeFi, trading, and on-chain payments. Its developer API lets teams programmatically create vaults across 10+ blockchain families (EVM, Bitcoin, Solana, Cosmos and more), manage addresses and assets, and build, approve, sign, and broadcast transactions under a policy engine with built-in AML screening and audit logging. Authentication combines a Bearer JWT access token with ECDSA (NIST P-256) request signing by a registered API Signer; state-changing calls support idempotency and a signed webhook event surface for real-time monitoring. Fordefi is SOC 2 Type II certified. This profile was enriched by the API Evangelist pipeline from Fordefi's public OpenAPI and developer documentation.
image: https://cdn.prod.website-files.com/634ff29071ccb50e6fb7f68e/6368e19b2728473fafde3adb_fordefi.jpeg
layout: provider
modified: '2026-10-06'
name: Fordefi
nav: Providers
network: true
overview: 'Fordefi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Address Book API, Assets API, Audit Log API, and 14 more. Tagged areas include Company, Security, Cryptocurrency, Digital Assets, and Wallets.


  The Fordefi catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Fordefi''s developer surface includes engineering blog, documentation, API reference, getting-started guide, signup flow, changelog, authentication, and 34 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Fordefi API Rules
  rule_count: 61
  severity_counts:
    error: 41
    hint: 0
    info: 4
    warn: 16
  slug: fordefi-rules
score:
  band: strong
  composite: 55.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.43
      facet: regulatory
      mean: 19.5
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.88
  coverage:
    artifact_dirs: 35
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 67.4
    developer_ergonomics: 61.0
    discoverability: 73.2
    operational_transparency: 47.6
  previous_composite: 55.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fordefi/fordefi-2026-07-25T214929.png
security:
- kind: authentication
  name: Fordefi Authentication
  slug: fordefi-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Fordefi Domain Security
  slug: fordefi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Fordefi Trust Center
  slug: fordefi-trust-center
  summary_line: SOC 2 Type II
skill_count: 3
skills:
- name: Create, sign and monitor a transaction
  slug: fordefi-create-and-approve-transaction
  url: https://artifacts.apis.io/fordefi/skills/fordefi-create-and-approve-transaction.md
- name: Create a vault and generate a receiving address
  slug: fordefi-create-vault-and-address
  url: https://artifacts.apis.io/fordefi/skills/fordefi-create-vault-and-address.md
- name: Transfer assets and track to completion
  slug: fordefi-transfer-and-track
  url: https://artifacts.apis.io/fordefi/skills/fordefi-transfer-and-track.md
slug: fordefi
tags:
- Company
- Security
- Cryptocurrency
- Digital Assets
- Wallets
- Custody
- Blockchain
- DeFi
- MPC
- Payments
website: https://fordefi.com/
---
