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
  dimensions:
    agent_card: false
    agent_skills: false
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
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 207
  human_in_the_loop: 12
  name: Marqeta Agentic Access
  operation_count: 443
  slug: marqeta-agentic-access
  summary_line: 443 operations · 207 acting · 12 human-in-the-loop
api_count: 2
apis:
- description: Outbound HTTP webhook delivery for card events, authorization requests, advice messages, transactions, and account events.
  name: Marqeta Webhooks
  slug: webhooks
- description: Synchronous webhook-style HTTP endpoint customers expose for Marqeta to call during card authorization for approve/decline decisions.
  name: Marqeta Risk Controller / Real-Time Decisioning
  slug: risk-controller
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The accepted countries API from Marqeta — 2 operation(s) for accepted countries.
  name: Marqeta accepted countries API
  slug: marqeta-accepted-countries-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The Account API from Marqeta — 2 operation(s) for account.
  name: Marqeta Account API
  slug: marqeta-account-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The Account Bundle Transitions API from Marqeta — 2 operation(s) for account bundle transitions.
  name: Marqeta Account Bundle Transitions API
  slug: marqeta-account-bundle-transitions-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: // Conditional snippet for beta or internal content include::../../maturity-admonition-banner.adoc[] Use the account cards endpoints to create and retrieve credit cards that can access the credit line
  name: Marqeta Account Cards API
  slug: marqeta-account-cards-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The Account Documents API from Marqeta — 3 operation(s) for account documents.
  name: Marqeta Account Documents API
  slug: marqeta-account-documents-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The account holder groups API from Marqeta — 2 operation(s) for account holder groups.
  name: Marqeta account holder groups API
  slug: marqeta-account-holder-groups-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: // Conditional snippet for beta or internal content include::../../maturity-admonition-banner.adoc[] Use the account refunds endpoints to create and retrieve account refunds on Marqeta's credit platfo
  name: Marqeta Account Refunds API
  slug: marqeta-account-refunds-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: // Conditional snippet for beta or internal content include::../../maturity-admonition-banner.adoc[] Use the `/credit/accounts/{account_token}/rewards` endpoint to create a one-time reward on a <</cor
  name: Marqeta Account Rewards API
  slug: marqeta-account-rewards-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The Account Signup Bonus API from Marqeta — 1 operation(s) for account signup bonus.
  name: Marqeta Account Signup Bonus API
  slug: marqeta-account-signup-bonus-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: // Conditional snippet for beta or internal content include::../../maturity-admonition-banner.adoc[] Use the account transitions endpoints to create and retrieve account transitions on Marqeta's credi
  name: Marqeta Account Transitions API
  slug: marqeta-account-transitions-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The Accounts API from Marqeta — 1 operation(s) for accounts.
  name: Marqeta Accounts API
  slug: marqeta-accounts-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: // Conditional snippet for beta or internal content include::../../maturity-admonition-banner.adoc[] Use the adjustments endpoints to create and retrieve account adjustments on Marqeta's credit platfo
  name: Marqeta Adjustments API
  slug: marqeta-adjustments-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The Admin API from Marqeta — 5 operation(s) for admin.
  name: Marqeta Admin API
  slug: marqeta-admin-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The auth controls API from Marqeta — 4 operation(s) for auth controls.
  name: Marqeta auth controls API
  slug: marqeta-auth-controls-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The auto reloads API from Marqeta — 2 operation(s) for auto reloads.
  name: Marqeta auto reloads API
  slug: marqeta-auto-reloads-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: // Conditional snippet for beta or internal content include::../../maturity-admonition-banner.adoc[] Use the credit balance refunds endpoint to issue a credit balance refund on <</core-api/credit-acco
  name: Marqeta Balance Refunds API
  slug: marqeta-balance-refunds-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The bank transfers API from Marqeta — 4 operation(s) for bank transfers.
  name: Marqeta bank transfers API
  slug: marqeta-bank-transfers-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The bulk issuances API from Marqeta — 2 operation(s) for bulk issuances.
  name: Marqeta bulk issuances API
  slug: marqeta-bulk-issuances-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: // Conditional snippet for beta or internal content include::../../maturity-admonition-banner.adoc[] The bundles feature on Marqeta's credit platform enables you to create and manage bundles by choosi
  name: Marqeta Bundles API
  slug: marqeta-bundles-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The business transitions API from Marqeta — 3 operation(s) for business transitions.
  name: Marqeta business transitions API
  slug: marqeta-business-transitions-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The businesses API from Marqeta — 10 operation(s) for businesses.
  name: Marqeta Businesses API
  slug: marqeta-businesses-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The Card Group API from Marqeta — 2 operation(s) for card group.
  name: Marqeta Card Group API
  slug: marqeta-card-group-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The card products API from Marqeta — 2 operation(s) for card products.
  name: Marqeta card products API
  slug: marqeta-card-products-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The card transitions API from Marqeta — 3 operation(s) for card transitions.
  name: Marqeta card transitions API
  slug: marqeta-card-transitions-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The cardholder balances API from Marqeta — 3 operation(s) for cardholder balances.
  name: Marqeta cardholder balances API
  slug: marqeta-cardholder-balances-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The cards API from Marqeta — 11 operation(s) for cards.
  name: Marqeta Cards API
  slug: marqeta-cards-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The chargebacks API from Marqeta — 9 operation(s) for chargebacks.
  name: Marqeta Chargebacks API
  slug: marqeta-chargebacks-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The commando modes API from Marqeta — 4 operation(s) for commando modes.
  name: Marqeta commando modes API
  slug: marqeta-commando-modes-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: // Conditional snippet for beta or internal content include::../../maturity-admonition-banner.adoc[] Use the credit account disputes endpoints to create and manage disputes on a <</core-api/credit-acc
  name: Marqeta Credit Account Disputes API
  slug: marqeta-credit-account-disputes-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: // Conditional snippet for beta or internal content include::../../maturity-admonition-banner.adoc[] Use the credit accounts endpoints to create and manage accounts on Marqeta's credit platform. A cre
  name: Marqeta Credit Accounts API
  slug: marqeta-credit-accounts-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: // Conditional snippet for beta or internal content include::../../maturity-admonition-banner.adoc[] [IMPORTANT] This feature is deprecated and replaced by credit product policies, which is part of th
  name: Marqeta Credit Products API
  slug: marqeta-credit-products-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: '// Conditional snippet for beta or internal content include::../../maturity-admonition-banner.adoc[] Credit substatuses can be applied to credit accounts or credit account holders. Substatuses should '
  name: Marqeta Credit Substatuses API
  slug: marqeta-credit-substatuses-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: // Conditional snippet for beta or internal content include::../../maturity-admonition-banner.adoc[] Use the delinquency endpoints to retrieve details on a credit account's delinquency state and trans
  name: Marqeta Delinquency API
  slug: marqeta-delinquency-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: '// Conditional snippet for beta or internal content include::../../maturity-admonition-banner.adoc[] The Marqeta platform facilitates the use of digital wallets for storing tokenized cards and making '
  name: Marqeta Digital Wallets Management API
  slug: marqeta-digital-wallets-management-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The direct deposit accounts API from Marqeta — 9 operation(s) for direct deposit accounts.
  name: Marqeta direct deposit accounts API
  slug: marqeta-direct-deposit-accounts-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The direct deposits API from Marqeta — 5 operation(s) for direct deposits.
  name: Marqeta direct deposits API
  slug: marqeta-direct-deposits-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The fee charges API from Marqeta — 3 operation(s) for fee charges.
  name: Marqeta fee charges API
  slug: marqeta-fee-charges-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The fee refunds API from Marqeta — 1 operation(s) for fee refunds.
  name: Marqeta fee refunds API
  slug: marqeta-fee-refunds-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The Feedback API from Marqeta — 1 operation(s) for feedback.
  name: Marqeta Feedback API
  slug: marqeta-feedback-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: // Conditional snippet for beta or internal content include::../../maturity-admonition-banner.adoc[] // This source file is used by InfoDev to generate API reference documentation. File location in Gi
  name: Marqeta Fees API
  slug: marqeta-fees-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The funding sources API from Marqeta — 20 operation(s) for funding sources.
  name: Marqeta funding sources API
  slug: marqeta-funding-sources-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The gpa orders API from Marqeta — 4 operation(s) for gpa orders.
  name: Marqeta gpa orders API
  slug: marqeta-gpa-orders-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The Internal - BIN Pools API from Marqeta — 2 operation(s) for internal - bin pools.
  name: Marqeta Internal - BIN Pools API
  slug: marqeta-internal-bin-pools-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: // Conditional snippet for beta or internal content include::../../maturity-admonition-banner.adoc[] Use the journal entries endpoints to retrieve journal entries made on an <</core-api/credit-account
  name: Marqeta Journal Entries API
  slug: marqeta-journal-entries-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The kyc API from Marqeta — 4 operation(s) for kyc.
  name: Marqeta Kyc API
  slug: marqeta-kyc-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: // Conditional snippet for beta or internal content include::../../maturity-admonition-banner.adoc[] [IMPORTANT] ==== This feature is deprecated and replaced by journal entries. &#160; + For documenta
  name: Marqeta Ledger Entries API
  slug: marqeta-ledger-entries-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: Retrieve funding load transaction data at a specified aggregation level. Covers all load types including ACH, push-to-card, and program transfers.
  name: Marqeta Loads API
  slug: marqeta-loads-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The mcc groups API from Marqeta — 2 operation(s) for mcc groups.
  name: Marqeta mcc groups API
  slug: marqeta-mcc-groups-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The merchantgroups API from Marqeta — 2 operation(s) for merchantgroups.
  name: Marqeta Merchantgroups API
  slug: marqeta-merchantgroups-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The Migrations API from Marqeta — 3 operation(s) for migrations.
  name: Marqeta Migrations API
  slug: marqeta-migrations-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: // Conditional snippet for beta or internal content include::../../maturity-admonition-banner.adoc[] Use the payment schedule endpoints to create and retrieve payment schedules and payment schedule tr
  name: Marqeta Payment Schedules API
  slug: marqeta-payment-schedules-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: // Conditional snippet for beta or internal content include::../../maturity-admonition-banner.adoc[] Use the payment sources endpoint to link an external payment source to an <</core-api/credit-accoun
  name: Marqeta Payment Sources API
  slug: marqeta-payment-sources-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: // Conditional snippet for beta or internal content include::../../maturity-admonition-banner.adoc[] Use the payments endpoints to create and retrieve payments made on a <</core-api/credit-accounts, c
  name: Marqeta Payments API
  slug: marqeta-payments-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The peer transfers API from Marqeta — 5 operation(s) for peer transfers.
  name: Marqeta peer transfers API
  slug: marqeta-peer-transfers-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The ping API from Marqeta — 1 operation(s) for ping.
  name: Marqeta Ping API
  slug: marqeta-ping-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: '// Conditional snippet for beta or internal content include::../../maturity-admonition-banner.adoc[] Use the `/pins` endpoint to create, update, or reveal a personal identification number (PIN) for a '
  name: Marqeta PINs API
  slug: marqeta-pins-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: // Conditional snippet for beta or internal content include::../../maturity-admonition-banner.adoc[] The Marqeta credit platform's policies feature enables you to customize the configurations of polic
  name: Marqeta Policies API
  slug: marqeta-policies-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: Retrieve program funding balance data for financial reconciliation. Includes beginning and ending bank balances, amounts to send, and settlement details aggregated over configurable time periods.
  name: Marqeta Program Balances API
  slug: marqeta-program-balances-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: // Conditional snippet for beta or internal content include::../../maturity-admonition-banner.adoc[] Use the Credit Program Gateways endpoints to create, retrieve, and update Program Gateways for your
  name: Marqeta Program Gateways API
  slug: marqeta-program-gateways-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: // Conditional snippet for beta or internal content include::../../maturity-admonition-banner.adoc[] Use the Program Reserve API to retrieve program reserve account balances and transactions.
  name: Marqeta Program Reserve API
  slug: marqeta-program-reserve-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: '// Conditional snippet for beta or internal content include::../../maturity-admonition-banner.adoc[] A program transfer moves funds from an account holder''s general purpose account (GPA) to a program '
  name: Marqeta Program Transfers API
  slug: marqeta-program-transfers-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The ProgramFunding API from Marqeta — 2 operation(s) for programfunding.
  name: Marqeta ProgramFunding API
  slug: marqeta-programfunding-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The push to card API from Marqeta — 4 operation(s) for push to card.
  name: Marqeta push to card API
  slug: marqeta-push-to-card-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: Marqeta enables you to assess fees in real time through the use of real-time fee groups. A real-time fee group is a collection of fees associated with an account holder group (and thereby associated w
  name: Marqeta Real-Time Fee Groups API
  slug: marqeta-real-time-fee-groups-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The Refunds API from Marqeta — 1 operation(s) for refunds.
  name: Marqeta Refunds API
  slug: marqeta-refunds-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The Rewards API from Marqeta — 1 operation(s) for rewards.
  name: Marqeta Rewards API
  slug: marqeta-rewards-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The simulate API from Marqeta — 10 operation(s) for simulate.
  name: Marqeta Simulate API
  slug: marqeta-simulate-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The Spaces API from Marqeta — 3 operation(s) for spaces.
  name: Marqeta Spaces API
  slug: marqeta-spaces-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: // Conditional snippet for beta or internal content include::../../maturity-admonition-banner.adoc[] Use the statements endpoints to retrieve statement information or statement files for a <</core-api
  name: Marqeta Statements API
  slug: marqeta-statements-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: // Conditional snippet for beta or internal content include::../../maturity-admonition-banner.adoc[] // This source file is used by InfoDev to generate API reference documentation. // File location in
  name: Marqeta Transactions API
  slug: marqeta-transactions-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: // Conditional snippet for beta or internal content include::../../maturity-admonition-banner.adoc[] // This source file is used by InfoDev to generate API reference documentation. // File location in
  name: Marqeta User Transitions API
  slug: marqeta-user-transitions-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: // Conditional snippet for beta or internal content include::../../maturity-admonition-banner.adoc[] // This source file is used by InfoDev to generate API reference documentation. // File location in
  name: Marqeta Users API
  slug: marqeta-users-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: // Conditional snippet for beta or internal content include::../../maturity-admonition-banner.adoc[] A velocity control limits how much users can spend. You can configure velocity controls to limit ho
  name: Marqeta Velocity Controls API
  slug: marqeta-velocity-controls-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The Velocity Controls Card Group Balance API from Marqeta — 1 operation(s) for velocity controls card group balance.
  name: Marqeta Velocity Controls Card Group Balance API
  slug: marqeta-velocity-controls-card-group-balance-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: View endpoints provide programmatic access to aggregated platform data derived from card program activity. Each view represents a specific dataset such as transactions, balances, or card states, aggre
  name: Marqeta Views API
  slug: marqeta-views-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: The web push provisioning API from Marqeta — 1 operation(s) for web push provisioning.
  name: Marqeta web push provisioning API
  slug: marqeta-web-push-provisioning-api
- baseURL: https://sandbox-api.marqeta.com/v3
  baseurl_source: declared
  description: // Conditional snippet for beta or internal content include::../../maturity-admonition-banner.adoc[] Webhooks are notifications about API events, sent as they occur. The Marqeta platform sends these n
  name: Marqeta Webhooks API
  slug: marqeta-webhooks-api
- baseURL: https://sandbox-api.marqeta.com/v3/webhooks
  baseurl_source: declared
  description: The Account Users API from Marqeta — 1 operation(s) for account users.
  name: Marqeta Account Users API
  slug: marqeta-account-users-api
- baseURL: https://sandbox-api.marqeta.com/v3/webhooks
  baseurl_source: declared
  description: The Deposit Accounts API from Marqeta — 1 operation(s) for deposit accounts.
  name: Marqeta Deposit Accounts API
  slug: marqeta-deposit-accounts-api
artifact_total: 177
asyncapis:
- description: Marqeta delivers real-time event notifications to a developer-configured HTTPS endpoint when specific events occur within a card program. Each program supports up to five active webhook configurations
  name: Marqeta Webhooks
  slug: marqeta-webhooks-asyncapi
collections:
- collection_type: open
  name: Core accepted countries API
  slug: open-marqeta-accepted-countries-api
- collection_type: open
  name: Core accepted countries Account API
  slug: open-marqeta-account-api
- collection_type: open
  name: Core accepted countries Account Bundle Transitions API
  slug: open-marqeta-account-bundle-transitions-api
- collection_type: open
  name: Core accepted countries Account Cards API
  slug: open-marqeta-account-cards-api
- collection_type: open
  name: Core accepted countries Account Documents API
  slug: open-marqeta-account-documents-api
- collection_type: open
  name: Core accepted countries account holder groups API
  slug: open-marqeta-account-holder-groups-api
- collection_type: open
  name: Core accepted countries Account Refunds API
  slug: open-marqeta-account-refunds-api
- collection_type: open
  name: Core accepted countries Account Rewards API
  slug: open-marqeta-account-rewards-api
- collection_type: open
  name: Core accepted countries Account Signup Bonus API
  slug: open-marqeta-account-signup-bonus-api
- collection_type: open
  name: Core accepted countries Account Transitions API
  slug: open-marqeta-account-transitions-api
- collection_type: open
  name: Core accepted countries Accounts API
  slug: open-marqeta-accounts-api
- collection_type: open
  name: Core accepted countries AccountUsers API
  slug: open-marqeta-accountusers-api
- collection_type: open
  name: Core accepted countries Adjustments API
  slug: open-marqeta-adjustments-api
- collection_type: open
  name: Core accepted countries Admin API
  slug: open-marqeta-admin-api
- collection_type: open
  name: Core accepted countries auth controls API
  slug: open-marqeta-auth-controls-api
- collection_type: open
  name: Core accepted countries auto reloads API
  slug: open-marqeta-auto-reloads-api
- collection_type: open
  name: Core accepted countries Balance Refunds API
  slug: open-marqeta-balance-refunds-api
- collection_type: open
  name: Core accepted countries bank transfers API
  slug: open-marqeta-bank-transfers-api
- collection_type: open
  name: Core accepted countries bulk issuances API
  slug: open-marqeta-bulk-issuances-api
- collection_type: open
  name: Core accepted countries Bundles API
  slug: open-marqeta-bundles-api
- collection_type: open
  name: Core accepted countries business transitions API
  slug: open-marqeta-business-transitions-api
- collection_type: open
  name: Core accepted countries businesses API
  slug: open-marqeta-businesses-api
- collection_type: open
  name: Core accepted countries Card Group API
  slug: open-marqeta-card-group-api
- collection_type: open
  name: Core accepted countries card products API
  slug: open-marqeta-card-products-api
- collection_type: open
  name: Core accepted countries card transitions API
  slug: open-marqeta-card-transitions-api
- collection_type: open
  name: Core accepted countries cardholder balances API
  slug: open-marqeta-cardholder-balances-api
- collection_type: open
  name: Core accepted countries cards API
  slug: open-marqeta-cards-api
- collection_type: open
  name: Core accepted countries chargebacks API
  slug: open-marqeta-chargebacks-api
- collection_type: open
  name: Core accepted countries commando modes API
  slug: open-marqeta-commando-modes-api
- collection_type: open
  name: Core API
  slug: open-marqeta-core-api
- collection_type: open
  name: Core accepted countries Credit Account Disputes API
  slug: open-marqeta-credit-account-disputes-api
- collection_type: open
  name: Core accepted countries Credit Accounts API
  slug: open-marqeta-credit-accounts-api
- collection_type: open
  name: Core accepted countries Credit Products API
  slug: open-marqeta-credit-products-api
- collection_type: open
  name: Core accepted countries Credit Substatuses API
  slug: open-marqeta-credit-substatuses-api
- collection_type: open
  name: Core accepted countries Delinquency API
  slug: open-marqeta-delinquency-api
- collection_type: open
  name: Core accepted countries Depositaccounts API
  slug: open-marqeta-depositaccounts-api
- collection_type: open
  name: Core accepted countries Digital Wallets Management API
  slug: open-marqeta-digital-wallets-management-api
- collection_type: open
  name: Core accepted countries direct deposit accounts API
  slug: open-marqeta-direct-deposit-accounts-api
- collection_type: open
  name: Core accepted countries direct deposits API
  slug: open-marqeta-direct-deposits-api
- collection_type: open
  name: Marqeta DiVA API
  slug: open-marqeta-diva-api
- collection_type: open
  name: Core accepted countries fee charges API
  slug: open-marqeta-fee-charges-api
- collection_type: open
  name: Core accepted countries fee refunds API
  slug: open-marqeta-fee-refunds-api
- collection_type: open
  name: Core accepted countries Feedback API
  slug: open-marqeta-feedback-api
- collection_type: open
  name: Core accepted countries Fees API
  slug: open-marqeta-fees-api
- collection_type: open
  name: Core accepted countries funding sources API
  slug: open-marqeta-funding-sources-api
- collection_type: open
  name: Core accepted countries gpa orders API
  slug: open-marqeta-gpa-orders-api
- collection_type: open
  name: Core accepted countries Internal - BIN Pools API
  slug: open-marqeta-internal-bin-pools-api
- collection_type: open
  name: Core accepted countries Journal Entries API
  slug: open-marqeta-journal-entries-api
- collection_type: open
  name: Core accepted countries kyc API
  slug: open-marqeta-kyc-api
- collection_type: open
  name: Core accepted countries Ledger Entries API
  slug: open-marqeta-ledger-entries-api
- collection_type: open
  name: Core accepted countries Loads API
  slug: open-marqeta-loads-api
- collection_type: open
  name: Core accepted countries mcc groups API
  slug: open-marqeta-mcc-groups-api
- collection_type: open
  name: Core accepted countries merchantgroups API
  slug: open-marqeta-merchantgroups-api
- collection_type: open
  name: Core accepted countries Migrations API
  slug: open-marqeta-migrations-api
- collection_type: open
  name: Core accepted countries Payment Schedules API
  slug: open-marqeta-payment-schedules-api
- collection_type: open
  name: Core accepted countries Payment Sources API
  slug: open-marqeta-payment-sources-api
- collection_type: open
  name: Core accepted countries Payments API
  slug: open-marqeta-payments-api
- collection_type: open
  name: Core accepted countries peer transfers API
  slug: open-marqeta-peer-transfers-api
- collection_type: open
  name: Core accepted countries ping API
  slug: open-marqeta-ping-api
- collection_type: open
  name: Core accepted countries PINs API
  slug: open-marqeta-pins-api
- collection_type: open
  name: Core accepted countries Policies API
  slug: open-marqeta-policies-api
- collection_type: open
  name: Core accepted countries Program Balances API
  slug: open-marqeta-program-balances-api
- collection_type: open
  name: Core accepted countries Program Gateways API
  slug: open-marqeta-program-gateways-api
- collection_type: open
  name: Core accepted countries Program Reserve API
  slug: open-marqeta-program-reserve-api
- collection_type: open
  name: Core accepted countries Program Transfers API
  slug: open-marqeta-program-transfers-api
- collection_type: open
  name: Core accepted countries ProgramFunding API
  slug: open-marqeta-programfunding-api
- collection_type: open
  name: Core accepted countries push to card API
  slug: open-marqeta-push-to-card-api
- collection_type: open
  name: Core accepted countries Real-Time Fee Groups API
  slug: open-marqeta-real-time-fee-groups-api
- collection_type: open
  name: Core accepted countries Refunds API
  slug: open-marqeta-refunds-api
- collection_type: open
  name: Core accepted countries Rewards API
  slug: open-marqeta-rewards-api
- collection_type: open
  name: Core accepted countries simulate API
  slug: open-marqeta-simulate-api
- collection_type: open
  name: Core accepted countries Spaces API
  slug: open-marqeta-spaces-api
- collection_type: open
  name: Core accepted countries Statements API
  slug: open-marqeta-statements-api
- collection_type: open
  name: Core accepted countries Transactions API
  slug: open-marqeta-transactions-api
- collection_type: open
  name: Core accepted countries User Transitions API
  slug: open-marqeta-user-transitions-api
- collection_type: open
  name: Core accepted countries Users API
  slug: open-marqeta-users-api
- collection_type: open
  name: Core accepted countries Velocity Controls API
  slug: open-marqeta-velocity-controls-api
- collection_type: open
  name: Core accepted countries Velocity Controls Card Group Balance API
  slug: open-marqeta-velocity-controls-card-group-balance-api
- collection_type: open
  name: Core accepted countries Views API
  slug: open-marqeta-views-api
- collection_type: open
  name: Core accepted countries web push provisioning API
  slug: open-marqeta-web-push-provisioning-api
- collection_type: open
  name: Core accepted countries Webhooks API
  slug: open-marqeta-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/marqeta/capabilities/marqeta-capability-edges.yml
  title: Marqeta Business Capability Map
  type: CapabilityMap
  url: capabilities/marqeta-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://www.marqeta.com/blog
- group: auth
  title: ''
  type: Security
  url: https://www.marqeta.com/responsible-disclosure
- group: operate
  title: ''
  type: StatusPage
  url: https://status.marqeta.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.marqeta.com/developer-guides/release-notes/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.marqeta.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.marqeta.com/terms
- group: agent
  href: https://artifacts.apis.io/marqeta/agentic-access/marqeta-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/marqeta-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/marqeta/security/marqeta-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/marqeta-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/marqeta/security/marqeta-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/marqeta-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/marqeta/security/marqeta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marqeta-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/marqeta/authentication/marqeta-authentication.yml
  title: ''
  type: Authentication
  url: authentication/marqeta-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/marqeta
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/marqeta
- group: company
  title: ''
  type: Website
  url: https://www.marqeta.com/
- group: commercial
  href: https://artifacts.apis.io/marqeta/plans/marqeta-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marqeta-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/marqeta/rate-limits/marqeta-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/marqeta-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/marqeta/finops/marqeta-finops.yml
  title: ''
  type: FinOps
  url: finops/marqeta-finops.yml
- group: commercial
  href: https://artifacts.apis.io/marqeta/terms/marqeta-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/marqeta-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/marqeta/privacy/marqeta-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/marqeta-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/marqeta/eligibility/marqeta-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/marqeta-eligibility.yml
created: '2026-05-08'
description: Marqeta is a modern card-issuing and embedded-finance platform. The Core API is a large RESTful surface covering cards, users, businesses, GPA orders, KYC/KYB, fee transfer, transactions, real-time decisioning, MCC groups, programs, and webhooks. The Diva (Digital Wallets, Tokenization, 3DS) API extends the Core API.
finops:
- has_sources: true
  method: generated
  name: Marqeta Finops
  primary_unit: ''
  service_category: FinTech
  slug: marqeta-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/marqeta.png
json_schemas:
- name: Marqeta Card
  property_count: 20
  slug: marqeta-card
- name: Marqeta Cardholder
  property_count: 26
  slug: marqeta-cardholder
- name: Marqeta Transaction
  property_count: 25
  slug: marqeta-transaction
jsonld:
- class_count: 0
  name: Marqeta Context
  property_count: 13
  slug: marqeta-context
layout: provider
modified: '2026-05-08'
name: Marqeta
nav: Providers
network: true
overview: 'Marqeta publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 81 APIs, including accepted countries API, Account API, Account Bundle Transitions API, and 78 more. Tagged areas include Fintech, Banking as a Service, Card Issuing, Payments, and Embedded Finance.


  The Marqeta catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Marqeta''s developer surface includes engineering blog, changelog, authentication, and 18 more developer resources.'
plans:
- name: Marqeta Plans Pricing
  plan_count: 2
  slug: marqeta-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 2
  name: Marqeta Rate Limits
  slug: marqeta-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Marqeta — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: marqeta-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Marqeta — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: marqeta-jsonschema-spectral-rules
score:
  band: developing
  composite: 47.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.12
      facet: regulatory
      mean: 19.5
      score: 33.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 44.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.68
  coverage:
    artifact_dirs: 24
    catalog_earned: 53.5
    catalog_earned_first_party: 0.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 13.6
    contract_quality: 69.2
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 47.6
  previous_composite: 47.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 10.0
      derived: 0
      marker_coverage: 91.1
      total: 79
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 33.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/marqeta/marqeta-2026-06-20T185001.png
security:
- kind: authentication
  name: Marqeta Authentication
  slug: marqeta-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Marqeta Domain Security
  slug: marqeta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Marqeta Vulnerability Disclosure
  slug: marqeta-vulnerability-disclosure
  summary_line: Bugcrowd
- kind: trust-center
  name: Marqeta Trust Center
  slug: marqeta-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
slug: marqeta
tags:
- Fintech
- Banking as a Service
- Card Issuing
- Payments
- Embedded Finance
website: https://www.marqeta.com/
---
