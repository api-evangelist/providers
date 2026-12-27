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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    operation_distinctiveness: mostly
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 144
  human_in_the_loop: 3
  name: Saxo Bank Agentic Access
  operation_count: 301
  slug: saxo-agentic-access
  summary_line: 301 operations · 144 acting · 3 human-in-the-loop
api_count: 17
apis:
- description: The Saxo Bank FIX API delivers institutional-grade multi-asset liquidity via the industry-standard Financial Information eXchange (FIX) protocol. It provides a stable, fast, and fully documented elect
  name: Saxo Bank FIX Trading API
  slug: saxo-bank-fix-trading-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Provides account summary values, on each individual account and rolled up..
  name: Saxo Bank Account Values API
  slug: saxo-account-values-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Provide services to get account template and create account.
  name: Saxo Bank Accounts API
  slug: saxo-accounts-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Endpoints serving strategies information.
  name: Saxo Bank AlgoStrategies API
  slug: saxo-algostrategies-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Add or modify allocation keys.
  name: Saxo Bank Allocation Keys API
  slug: saxo-allocation-keys-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Provides OAuth app secrets related endpoints
  name: Saxo Bank Apps API
  slug: saxo-apps-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: End point for querying order activities
  name: Saxo Bank Audit - OrderActivities API
  slug: saxo-audit-orderactivities-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Read-only endpoint serving client and account balances. The client or account balance is identified by the supplied ClientKey, AccountGroupKey or AccountKey. Access to balance data is further restrict
  name: Saxo Bank Balances API
  slug: saxo-balances-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: This endpoint provides the functionality to manage beneficiary instructions
  name: Saxo Bank Cash Management - Beneficiary Instructions API
  slug: saxo-cash-management-beneficiary-instructions-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: This endpoint provides the functionality necessary to allow a client to withdraw money from his account
  name: Saxo Bank CashManagement - Cash Withdrawal API
  slug: saxo-cashmanagement-cash-withdrawal-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Provides endpoints for cash available for withdrawal.
  name: Saxo Bank CashManagement - Cash Withdrawal Limits API
  slug: saxo-cashmanagement-cash-withdrawal-limits-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: This endpoint provides the functionality necessary for a client to transfer money between different accounts all belonging to the same client.
  name: Saxo Bank CashManagement - Inter Account Transfer API
  slug: saxo-cashmanagement-inter-account-transfer-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Get wiretransfer instructions for specified client and account
  name: Saxo Bank CashManagement - WireTransfers API
  slug: saxo-cashmanagement-wiretransfers-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Allows you to set up subscriptions for streamed charts data.
  name: Saxo Bank Charts API
  slug: saxo-charts-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Provides subscription endpoints to stream client related events.
  name: Saxo Bank Client Activities API
  slug: saxo-client-activities-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: The Client Renewals resource is only implemented in LIVE environment. Implementation in simulation system only returns sample data and response. Provides functionality to get and update client data in
  name: Saxo Bank Client Renewals API
  slug: saxo-client-renewals-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: End points serving client related resources The set of clients is restricted by the supplied query parameters as well as whether or not the identity represented by the authorization token has access t
  name: Saxo Bank Clients API
  slug: saxo-clients-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: 'Read only end points serving closed positions and the underlying closed positions making up the net closed position. The set of closed positions is restricted by the supplied query parameters as well '
  name: Saxo Bank ClosedPositions API
  slug: saxo-closedpositions-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: The Cm API from Saxo Bank — 1 operation(s) for cm.
  name: Saxo Bank Cm API
  slug: saxo-cm-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Provides information about countries.
  name: Saxo Bank Countries API
  slug: saxo-countries-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: End points serving culture information.
  name: Saxo Bank Cultures API
  slug: saxo-cultures-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Provides information about currencies supported by Saxo Bank.
  name: Saxo Bank Currencies API
  slug: saxo-currencies-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Provides information about currency pairs supported by Saxo Bank.
  name: Saxo Bank CurrencyPairs API
  slug: saxo-currencypairs-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: This collection provides endpoints for client diagnostics and can be used to verify HTTP methods. An access token is not required for requests to any of the below endpoints. However, if a token is pro
  name: Saxo Bank Diagnostics API
  slug: saxo-diagnostics-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Provide services to save\upload documents.
  name: Saxo Bank Documents API
  slug: saxo-documents-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Endpoints for election instructions
  name: Saxo Bank Elections API
  slug: saxo-elections-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Find Corporate action voluntary events.
  name: Saxo Bank Events API
  slug: saxo-events-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: End points serving exchange information.
  name: Saxo Bank Exchanges API
  slug: saxo-exchanges-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Read only end points serving exposure of positions. The exposure results are restricted by the supplied query parameters as well as whether or not the identity represented by the authorization token h
  name: Saxo Bank Exposure API
  slug: saxo-exposure-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Extended Account provides abstraction on top of accounts and account risk-profiles to make them appear as one Account. It gives semblance of Bink style Secutity Account where it is possible to book tr
  name: Saxo Bank ExtendedAccounts API
  slug: saxo-extendedaccounts-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  conformant_ops: 0
  description: Provide feature flags related endpoints.
  name: Saxo Bank Feature Flags API
  slug: saxo-feature-flags-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Provides endpoints for querying availability of features.
  name: Saxo Bank Features API
  slug: saxo-features-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Account Statement Report.
  name: Saxo Bank Historical Report Data - Account Statement API
  slug: saxo-historical-report-data-account-statement-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Aggregated Amounts Report Data.
  name: Saxo Bank Historical Report Data - Aggregated amounts API
  slug: saxo-historical-report-data-aggregated-amounts-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Bookings Report Data.
  name: Saxo Bank Historical Report Data - Bookings API
  slug: saxo-historical-report-data-bookings-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Closed Positions Report Data.
  name: Saxo Bank Historical Report Data - Closed positions API
  slug: saxo-historical-report-data-closed-positions-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Portfolio Report
  name: Saxo Bank Historical Report Data - Portfolio Management API
  slug: saxo-historical-report-data-portfolio-management-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Trade Details Report.
  name: Saxo Bank Historical Report Data - Trade Details API
  slug: saxo-historical-report-data-trade-details-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Trades Report Data.
  name: Saxo Bank Historical Report Data - Trades API
  slug: saxo-historical-report-data-trades-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Trades Executed Report.
  name: Saxo Bank Historical Report Data - Trades Executed API
  slug: saxo-historical-report-data-trades-executed-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: End points serving historical positions (a.k.a. closed positions)
  name: Saxo Bank HistoricalPositions API
  slug: saxo-historicalpositions-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Endpoints for client holdings
  name: Saxo Bank Holdings API
  slug: saxo-holdings-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Provides end points for polling and subscribing to Info prices. Info prices are primarily intended to serve application scenarios, where the user is anonymous, or where an application wants to setup a
  name: Saxo Bank Info Prices API
  slug: saxo-info-prices-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Provides endpoints that returns a document for requested instrument.
  name: Saxo Bank Instrument Document API
  slug: saxo-instrument-document-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: End points serving instrument resources.
  name: Saxo Bank Instruments API
  slug: saxo-instruments-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: InteractiveIdVerificationV1Controller
  name: Saxo Bank InteractiveIdVerification API
  slug: saxo-interactiveidverification-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: End points for fetching and updating investment items.
  name: Saxo Bank Investments API
  slug: saxo-investments-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: End points serving ISO 639-1 language information
  name: Saxo Bank Languages API
  slug: saxo-languages-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Provides end points for polling and subscribing to messages which should be displayed to the user. Only messages, which have not yet been marked as 'seen' will be returned. The structure in this refer
  name: Saxo Bank Messages API
  slug: saxo-messages-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: 'Read only end points serving net positions and the positions making up the net position. The set of net positions is restricted by the supplied query parameters as well as whether or not the identity '
  name: Saxo Bank NetPositions API
  slug: saxo-netpositions-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: 'The Options Chain is a construct made specifically for displaying a number of options (ETOs or FxOptions) in a classic "Options Board" that orders the options according to Expiries and Strikes. It is '
  name: Saxo Bank Options Chain API
  slug: saxo-options-chain-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Read only end points serving orders.
  name: Saxo Bank Orders API
  slug: saxo-orders-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Provides partner bulk booking related endpoints.
  name: Saxo Bank Partner Bulk Bookings API
  slug: saxo-partner-bulk-bookings-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Provides AssetTransfers related endpoints.
  name: Saxo Bank Partner - Cash Transfer API
  slug: saxo-partner-cash-transfer-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Provides endpoints for cash available for transfer.
  name: Saxo Bank Partner - Cash Transfer Limits API
  slug: saxo-partner-cash-transfer-limits-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: IB can credit their client account on pre-advice
  name: Saxo Bank Partner - Prefunding API
  slug: saxo-partner-prefunding-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Provides performance metrics for historical positions.
  name: Saxo Bank Performance API
  slug: saxo-performance-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Read only end points serving individual positions. The set of positions is restricted by the supplied query parameters as well as whether or not the identity represented by the authorization token has
  name: Saxo Bank Positions API
  slug: saxo-positions-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Provides endpoints for managing price alert definitions and notification settings.
  name: Saxo Bank Price Alerts API
  slug: saxo-price-alerts-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: 'Provides end points for polling and subscribing to a stream of potentially tradable prices. Compared to "InfoPrices": * A single price subscription can only return prices for a single valid instrument'
  name: Saxo Bank Prices API
  slug: saxo-prices-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Get proxy voting events or subscribe for proxy voting
  name: Saxo Bank Proxy Voting API
  slug: saxo-proxy-voting-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Allows a user to provide a list of securities to be transfereed into or out of Saxo Bank
  name: Saxo Bank Securities Transfers API
  slug: saxo-securities-transfers-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Session management endpoints.
  name: Saxo Bank Sessions API
  slug: saxo-sessions-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: The Signups resource is only implemented in LIVE environment. Implementation in simulation system only returns sample data and response. Full client registrations. The Signups resource is intended for
  name: Saxo Bank Signups API
  slug: saxo-signups-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Provides end points for retrieving standard dates.
  name: Saxo Bank StandardDates API
  slug: saxo-standarddates-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: A Standing instruction is a rule that defines how an election should be applied automatically. Standing instructions only applicable to event types Dividend Reinvestment (DRIP) and Dividend Option (DV
  name: Saxo Bank Standing Instructions API
  slug: saxo-standing-instructions-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Central Subscriptions Management (CSM) providing broadcast commanding such as delete of multiple subscriptions in a single request.
  name: Saxo Bank Subscriptions API
  slug: saxo-subscriptions-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Endpoints to support upload and retrieval of client support cases
  name: Saxo Bank Support - Cases API
  slug: saxo-support-cases-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Provides information about time zones supported by Saxo Bank.
  name: Saxo Bank TimeZones API
  slug: saxo-timezones-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: End points for fetching follower information.
  name: Saxo Bank Trade Followers API
  slug: saxo-trade-followers-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: End points for fetching tradeLeader information.
  name: Saxo Bank Trade Leaders API
  slug: saxo-trade-leaders-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Provides trading conditions for regular instruments
  name: Saxo Bank Trading Conditions API
  slug: saxo-trading-conditions-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Provides trading conditions for contract options
  name: Saxo Bank Trading Conditions - Contract Option API
  slug: saxo-trading-conditions-contract-option-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Provides pre-trade cost illustration for regular instruments
  name: Saxo Bank Trading Conditions - Cost API
  slug: saxo-trading-conditions-cost-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: 'This resource provides access to various data-granularities of unsettled amounts of the requesting entity. The endpoints each provide a subset of the amounts structured in the hiearchy: Exchange - Cur'
  name: Saxo Bank Unsettled Amounts API
  slug: saxo-unsettled-amounts-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Provides non stream price update endpoint
  name: Saxo Bank Update pricing API
  slug: saxo-update-pricing-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Endpoints for users.
  name: Saxo Bank User API
  slug: saxo-user-api
- baseURL: https://gateway.saxobank.com/openapi
  baseurl_source: declared
  description: Provides services for resetting user passwords.
  name: Saxo Bank Users API
  slug: saxo-users-api
- baseURL: https://www.home.saxo/platforms/api
  baseurl_source: declared
  description: 'End points serving account groups. The set of account groups is restricted by the supplied query parameters as well as whether or not the identity represented by the authorization token has access to '
  name: Saxo Bank Account Groups API
  slug: saxo-account-groups-api
- baseURL: https://www.home.saxo/platforms/api
  baseurl_source: declared
  description: End point for accessing summary information for a specified client.
  name: Saxo Bank Client Info API
  slug: saxo-client-info-api
artifact_total: 168
collections:
- collection_type: open
  name: Services.AutoTrading Account Values API
  slug: open-saxo-account-values-api
- collection_type: open
  name: Services.AutoTrading Account Values AccountGroups API
  slug: open-saxo-accountgroups-api
- collection_type: open
  name: Services.AutoTrading Account Values Accounts API
  slug: open-saxo-accounts-api
- collection_type: open
  name: Services.AutoTrading Account Values AlgoStrategies API
  slug: open-saxo-algostrategies-api
- collection_type: open
  name: Services.AutoTrading Account Values Allocation Keys API
  slug: open-saxo-allocation-keys-api
- collection_type: open
  name: Services.AutoTrading Account Values Apps API
  slug: open-saxo-apps-api
- collection_type: open
  name: Services.AutoTrading Account Values Audit - OrderActivities API
  slug: open-saxo-audit-orderactivities-api
- collection_type: open
  name: Services.AutoTrading Account Values Balances API
  slug: open-saxo-balances-api
- collection_type: open
  name: Services.AutoTrading Account Values Cash Management - Beneficiary Instructions API
  slug: open-saxo-cash-management-beneficiary-instructions-api
- collection_type: open
  name: Services.AutoTrading Account Values CashManagement - Cash Withdrawal API
  slug: open-saxo-cashmanagement-cash-withdrawal-api
- collection_type: open
  name: Services.AutoTrading Account Values CashManagement - Cash Withdrawal Limits API
  slug: open-saxo-cashmanagement-cash-withdrawal-limits-api
- collection_type: open
  name: Services.AutoTrading Account Values CashManagement - Inter Account Transfer API
  slug: open-saxo-cashmanagement-inter-account-transfer-api
- collection_type: open
  name: Services.AutoTrading Account Values CashManagement - WireTransfers API
  slug: open-saxo-cashmanagement-wiretransfers-api
- collection_type: open
  name: Services.AutoTrading Account Values Charts API
  slug: open-saxo-charts-api
- collection_type: open
  name: Services.AutoTrading Account Values Client Activities API
  slug: open-saxo-client-activities-api
- collection_type: open
  name: Services.AutoTrading Account Values Client Renewals API
  slug: open-saxo-client-renewals-api
- collection_type: open
  name: Services.AutoTrading Account Values ClientInfo API
  slug: open-saxo-clientinfo-api
- collection_type: open
  name: Services.AutoTrading Account Values Clients API
  slug: open-saxo-clients-api
- collection_type: open
  name: Services.AutoTrading Account Values ClosedPositions API
  slug: open-saxo-closedpositions-api
- collection_type: open
  name: Services.AutoTrading Account Values Cm API
  slug: open-saxo-cm-api
- collection_type: open
  name: Services.AutoTrading Account Values Countries API
  slug: open-saxo-countries-api
- collection_type: open
  name: Services.AutoTrading Account Values Cultures API
  slug: open-saxo-cultures-api
- collection_type: open
  name: Services.AutoTrading Account Values Currencies API
  slug: open-saxo-currencies-api
- collection_type: open
  name: Services.AutoTrading Account Values CurrencyPairs API
  slug: open-saxo-currencypairs-api
- collection_type: open
  name: Services.AutoTrading Account Values Diagnostics API
  slug: open-saxo-diagnostics-api
- collection_type: open
  name: Services.AutoTrading Account Values Documents API
  slug: open-saxo-documents-api
- collection_type: open
  name: Services.AutoTrading Account Values Elections API
  slug: open-saxo-elections-api
- collection_type: open
  name: Services.AutoTrading Account Values Events API
  slug: open-saxo-events-api
- collection_type: open
  name: Services.AutoTrading Account Values Exchanges API
  slug: open-saxo-exchanges-api
- collection_type: open
  name: Services.AutoTrading Account Values Exposure API
  slug: open-saxo-exposure-api
- collection_type: open
  name: Services.AutoTrading Account Values ExtendedAccounts API
  slug: open-saxo-extendedaccounts-api
- collection_type: open
  name: Services.AutoTrading Account Values Feature Flags API
  slug: open-saxo-feature-flags-api
- collection_type: open
  name: Services.AutoTrading Account Values Features API
  slug: open-saxo-features-api
- collection_type: open
  name: Services.AutoTrading Account Values Historical Report Data - Account Statement API
  slug: open-saxo-historical-report-data-account-statement-api
- collection_type: open
  name: Services.AutoTrading Account Values Historical Report Data - Aggregated amounts API
  slug: open-saxo-historical-report-data-aggregated-amounts-api
- collection_type: open
  name: Services.AutoTrading Account Values Historical Report Data - Bookings API
  slug: open-saxo-historical-report-data-bookings-api
- collection_type: open
  name: Services.AutoTrading Account Values Historical Report Data - Closed positions API
  slug: open-saxo-historical-report-data-closed-positions-api
- collection_type: open
  name: Services.AutoTrading Account Values Historical Report Data - Portfolio Management API
  slug: open-saxo-historical-report-data-portfolio-management-api
- collection_type: open
  name: Services.AutoTrading Account Values Historical Report Data - Trade Details API
  slug: open-saxo-historical-report-data-trade-details-api
- collection_type: open
  name: Services.AutoTrading Account Values Historical Report Data - Trades API
  slug: open-saxo-historical-report-data-trades-api
- collection_type: open
  name: Services.AutoTrading Account Values Historical Report Data - Trades Executed API
  slug: open-saxo-historical-report-data-trades-executed-api
- collection_type: open
  name: Services.AutoTrading Account Values HistoricalPositions API
  slug: open-saxo-historicalpositions-api
- collection_type: open
  name: Services.AutoTrading Account Values Holdings API
  slug: open-saxo-holdings-api
- collection_type: open
  name: Services.AutoTrading Account Values Info Prices API
  slug: open-saxo-info-prices-api
- collection_type: open
  name: Services.AutoTrading Account Values Instrument Document API
  slug: open-saxo-instrument-document-api
- collection_type: open
  name: Services.AutoTrading Account Values Instruments API
  slug: open-saxo-instruments-api
- collection_type: open
  name: Services.AutoTrading Account Values InteractiveIdVerification API
  slug: open-saxo-interactiveidverification-api
- collection_type: open
  name: Services.AutoTrading Account Values Investments API
  slug: open-saxo-investments-api
- collection_type: open
  name: Services.AutoTrading Account Values Languages API
  slug: open-saxo-languages-api
- collection_type: open
  name: Services.AutoTrading Account Values Messages API
  slug: open-saxo-messages-api
- collection_type: open
  name: Services.AutoTrading Account Values NetPositions API
  slug: open-saxo-netpositions-api
- collection_type: open
  name: Services.AutoTrading Account Values Options Chain API
  slug: open-saxo-options-chain-api
- collection_type: open
  name: Services.AutoTrading Account Values Orders API
  slug: open-saxo-orders-api
- collection_type: open
  name: Services.AutoTrading Account Values Partner Bulk Bookings API
  slug: open-saxo-partner-bulk-bookings-api
- collection_type: open
  name: Services.AutoTrading Account Values Partner - Cash Transfer API
  slug: open-saxo-partner-cash-transfer-api
- collection_type: open
  name: Services.AutoTrading Account Values Partner - Cash Transfer Limits API
  slug: open-saxo-partner-cash-transfer-limits-api
- collection_type: open
  name: Services.AutoTrading Account Values Partner - Prefunding API
  slug: open-saxo-partner-prefunding-api
- collection_type: open
  name: Services.AutoTrading Account Values Performance API
  slug: open-saxo-performance-api
- collection_type: open
  name: Services.AutoTrading Account Values Positions API
  slug: open-saxo-positions-api
- collection_type: open
  name: Services.AutoTrading Account Values Price Alerts API
  slug: open-saxo-price-alerts-api
- collection_type: open
  name: Services.AutoTrading Account Values Prices API
  slug: open-saxo-prices-api
- collection_type: open
  name: Services.AutoTrading Account Values Proxy Voting API
  slug: open-saxo-proxy-voting-api
- collection_type: open
  name: Services.AutoTrading Account Values Securities Transfers API
  slug: open-saxo-securities-transfers-api
- collection_type: open
  name: Services.AutoTrading Account Values Sessions API
  slug: open-saxo-sessions-api
- collection_type: open
  name: Services.AutoTrading Account Values Signups API
  slug: open-saxo-signups-api
- collection_type: open
  name: Services.AutoTrading Account Values StandardDates API
  slug: open-saxo-standarddates-api
- collection_type: open
  name: Services.AutoTrading Account Values Standing Instructions API
  slug: open-saxo-standing-instructions-api
- collection_type: open
  name: Services.AutoTrading Account Values Subscriptions API
  slug: open-saxo-subscriptions-api
- collection_type: open
  name: Services.AutoTrading Account Values Support - Cases API
  slug: open-saxo-support-cases-api
- collection_type: open
  name: Services.AutoTrading Account Values TimeZones API
  slug: open-saxo-timezones-api
- collection_type: open
  name: Services.AutoTrading Account Values Trade Followers API
  slug: open-saxo-trade-followers-api
- collection_type: open
  name: Services.AutoTrading Account Values Trade Leaders API
  slug: open-saxo-trade-leaders-api
- collection_type: open
  name: Services.AutoTrading Account Values Trading Conditions API
  slug: open-saxo-trading-conditions-api
- collection_type: open
  name: Services.AutoTrading Account Values Trading Conditions - Contract Option API
  slug: open-saxo-trading-conditions-contract-option-api
- collection_type: open
  name: Services.AutoTrading Account Values Trading Conditions - Cost API
  slug: open-saxo-trading-conditions-cost-api
- collection_type: open
  name: Services.AutoTrading Account Values Unsettled Amounts API
  slug: open-saxo-unsettled-amounts-api
- collection_type: open
  name: Services.AutoTrading Account Values Update pricing API
  slug: open-saxo-update-pricing-api
- collection_type: open
  name: Services.AutoTrading Account Values User API
  slug: open-saxo-user-api
- collection_type: open
  name: Services.AutoTrading Account Values Users API
  slug: open-saxo-users-api
common:
- group: commercial
  href: https://artifacts.apis.io/saxo/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/saxo/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/saxo/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.home.saxo/insights
- group: company
  title: ''
  type: Website
  url: https://www.home.saxo/
- group: other
  href: https://artifacts.apis.io/saxo/capabilities/saxo-capability-edges.yml
  title: Saxo Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/saxo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/saxo/agentic-access/saxo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/saxo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/saxo/security/saxo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saxo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/saxo/authentication/saxo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/saxo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/saxo/scopes/saxo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/saxo-scopes.yml
created: '2026-06-13'
description: Saxo Bank provides an OpenAPI-based REST platform giving developers access to all resources and functionality required to build high-performance multi-asset trading applications. The API covers trading equities, forex, options, futures, and other instruments; real-time and streaming market data; order management; portfolio and account administration; reference data on thousands of tradable instruments; and event notification services. It is the same infrastructure that powers SaxoTraderGO, SaxoTraderPRO, and a broad ecosystem of third-party integrations including TradingView and MultiCharts.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/saxo.png
jsonld:
- class_count: 0
  name: Apis Context
  property_count: 0
  slug: apis
layout: provider
modified: '2026-10-06'
name: Saxo Bank
nav: Providers
network: true
overview: 'Saxo Bank publishes 17 API contracts, indexed on the [APIs.io](https://apis.io/) network as 80 APIs, including Account Values API, Accounts API, AlgoStrategies API, and 77 more. Tagged areas include Investment Banking, Trading, Stocks, Foreign Exchange, and Options.


  The Saxo Bank catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Saxo Bank''s developer surface includes engineering blog, authentication, and 8 more developer resources.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 3
rate_limits:
- limit_count: 3
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Saxo Bank API Rules
  rule_count: 64
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 16
  slug: saxo-rules
scopes:
- name: Saxo Bank Scopes
  scope_count: 0
  slug: saxo-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 20.6
      score: 26.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.14
  coverage:
    artifact_dirs: 19
    catalog_earned: 54.5
    catalog_earned_first_party: 0.0
    catalog_gap: 60.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 57.3
    developer_ergonomics: 11.6
    discoverability: 78.6
    operational_transparency: 7.1
  previous_composite: 28.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 79
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 26.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/saxo/saxo-2026-06-20T193446.png
security:
- kind: authentication
  name: Saxo Bank Authentication
  slug: saxo-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Saxo Bank Domain Security
  slug: saxo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: saxo
tags:
- Investment Banking
- Trading
- Stocks
- Foreign Exchange
- Options
- Futures
- Market Data
- Portfolio Management
- Order
- Finance
website: https://www.home.saxo/
---
