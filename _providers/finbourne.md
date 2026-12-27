---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 47.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 514
  human_in_the_loop: 4
  name: Finbourne Agentic Access
  operation_count: 985
  slug: finbourne-agentic-access
  summary_line: 985 operations · 514 acting · 4 human-in-the-loop
api_count: 2
apis:
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods to create and manage Abor entities.
  name: Finbourne Abor API
  slug: finbourne-abor-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods to create and manage Abor Configuration entities.
  name: Finbourne Abor Configuration API
  slug: finbourne-aborconfiguration-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for the storage and retrieval of Address Key Alias definitions.
  name: Finbourne Address Key Alias API
  slug: finbourne-address-key-alias-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: An address key definition contains an address key and a type. Globally defined address key definitions can be used to enhance the functionality of documents in the structured results store.
  name: Finbourne Address Key Definition API
  slug: finbourne-addresskeydefinition-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for interacting with aggregated return entities.
  name: Finbourne Aggregated returns API
  slug: finbourne-aggregated-returns-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for accessing aggregated data
  name: Finbourne Aggregation API
  slug: finbourne-aggregation-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: 'Methods to raise, compute, book and manage Allocation Event entities: one economic event shared across the participants of an Allocation Map.'
  name: Finbourne Allocation Events API
  slug: finbourne-allocation-events-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: 'Methods to create and manage Allocation Map entities: the rules that say which investor records share in the economics of a member of a Fund Structure, and on what basis.'
  name: Finbourne Allocation Maps API
  slug: finbourne-allocation-maps-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for interacting with Allocations. An Allocation represents the redistribution of market Executions against an originating Order. Allocations are treated monotemporally; any updates are effecti
  name: Finbourne Allocations API
  slug: finbourne-allocations-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods to create and manage Amortisation Rule Sets.
  name: Finbourne Amortisation Rule Sets API
  slug: finbourne-amortisation-rule-sets-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for querying application metadata
  name: Finbourne Application Metadata API
  slug: finbourne-application-metadata-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: A Block represents a set of orders for the same instrument, intended to record for example a trader'saggregation of outstanding orders at a given time. Blocks are treated monotemporally; any updates a
  name: Finbourne Blocks API
  slug: finbourne-blocks-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: The Calendars API from Finbourne, for calendars.
  name: Finbourne Calendars API
  slug: finbourne-calendars-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods to create and manage Chart of Accounts entities.
  name: Finbourne Chart Of Accounts API
  slug: finbourne-chart-of-accounts-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Endpoints for Creating/Reading/Updating/Deleting Check Definitions
  name: Finbourne Check Definitions API
  slug: finbourne-checkdefinitions-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods to create and manage Collateral Agreement entities.
  name: Finbourne Collateral Agreements API
  slug: finbourne-collateral-agreements-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods to run the daily margin calculation and work the margin calls it produces.
  name: Finbourne Collateral API
  slug: finbourne-collateral-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for the storage and retrieval of complex market data documents.
  name: Finbourne Complex Market Data API
  slug: finbourne-complex-market-data-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for storage and retrieval of generic compliance data
  name: Finbourne Compliance API
  slug: finbourne-compliance-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: A composite portfolio composes several constituent portfolios, merging their positions into one consolidated holding while holding its own transactions and configuration. Note that a composite portfol
  name: Finbourne Composite Portfolios API
  slug: finbourne-composite-portfolios-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for the storage and retrieval of Configuration Recipe and Composer documents. Read more about these in the LUSID Knowledge Base here https://support.lusid.com/what-is-a-lusid-recipe-and-how-is
  name: Finbourne Configuration Recipe API
  slug: finbourne-configuration-recipe-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for the storage and retrieval of flow conventions.
  name: Finbourne Conventions API
  slug: finbourne-conventions-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for storage and retrieval of Corporate Action Sources
  name: Finbourne Corporate Action Sources API
  slug: finbourne-corporate-action-sources-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for the storage and retrieval of counterparty related information such as Counterparty Agreements, Credit Support Annexes and Netting Set data.
  name: Finbourne Counterparties API
  slug: finbourne-counterparties-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Endpoints for managing currency groups in LUSID.
  name: Finbourne Currency Groups API
  slug: finbourne-currencygroups-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Endpoints for Creating/Reading/Updating/Deleting Custom Data Models
  name: Finbourne Custom Data Models API
  slug: finbourne-custom-data-models-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: The Custom Entity Types API from Finbourne, for custom entity types.
  name: Finbourne Custom Entity Types API
  slug: finbourne-custom-entity-types-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: The CustomEntityDefinitions API from Finbourne, for customentitydefinitions.
  name: Finbourne Custom Entity Definitions API
  slug: finbourne-customentitydefinitions-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for interacting with Cut Label Definitions
  name: Finbourne Cut Label Definitions API
  slug: finbourne-cut-label-definitions-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for administering data types
  name: Finbourne Data Types API
  slug: finbourne-data-types-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods to create and manage Deemed Disposal Definitions.
  name: Finbourne Deemed Disposal Definitions API
  slug: finbourne-deemed-disposal-definitions-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: A derived transaction portfolio inherits all the transactions from a parent transaction portfolio (though it can also contain its own transactions), enabling different modelling strategies to be devis
  name: Finbourne Derived Transaction Portfolios API
  slug: finbourne-derived-transaction-portfolios-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods to create and manage Eligible Collateral Schedule entities.
  name: Finbourne Eligible Collateral Schedules API
  slug: finbourne-eligible-collateral-schedules-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for querying data about entities
  name: Finbourne Entities API
  slug: finbourne-entities-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Endpoints for managing the order in which identifiers are matched when resolving an entity
  name: Finbourne Entity Resolvers API
  slug: finbourne-entity-resolvers-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for interacting with Executions. An Execution represents a market's fill of a street order. Executions are treated monotemporally; any updates are effective at the as-at time of update, and it
  name: Finbourne Executions API
  slug: finbourne-executions-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods to create and manage Fee Types.
  name: Finbourne Fee Types API
  slug: finbourne-fee-types-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods to create and manage FundConfiguration entities.
  name: Finbourne Fund Configuration API
  slug: finbourne-fund-configuration-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods to create and manage Fund Structure entities.
  name: Finbourne Fund Structures API
  slug: finbourne-fund-structures-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods to create and manage the Valuation Templates that Funds and NAV Types use.
  name: Finbourne Fund Valuation Templates API
  slug: finbourne-fund-valuation-templates-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods to create and manage Fund entities.
  name: Finbourne Funds API
  slug: finbourne-funds-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Endpoints for defining, performing and annotating reconciliations
  name: Finbourne Group Reconciliations API
  slug: finbourne-group-reconciliations-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Endpoints for interacting with Identifier Definitions
  name: Finbourne Identifier Definitions API
  slug: finbourne-identifier-definitions-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for interacting with instrument event types.
  name: Finbourne Instrument Event Types API
  slug: finbourne-instrument-event-types-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for querying for instrument events.
  name: Finbourne Instrument Events API
  slug: finbourne-instrument-events-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: An instrument represents a financial asset that an investor owns or has exposure to. Each transaction should be booked against an instrument stored in the LUSID instrument master. For more information
  name: Finbourne Instruments API
  slug: finbourne-instruments-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Endpoints for interacting with Investment Accounts.
  name: Finbourne Investment Accounts API
  slug: finbourne-investment-accounts-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Endpoints for interacting with Investor Records.
  name: Finbourne Investor Records API
  slug: finbourne-investor-records-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: 'Methods for storage and retrieval of legacy compliance data: legacy rules and legacy results.'
  name: Finbourne Legacy Compliance API
  slug: finbourne-legacy-compliance-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Endpoints for interacting with Legal Entities.
  name: Finbourne Legal Entities API
  slug: finbourne-legal-entities-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for interacting with Market Data Field Configurations.
  name: Finbourne Market Data Field Configuration API
  slug: finbourne-market-data-field-configuration-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for interacting with the order management lifecycle.
  name: Finbourne Order Management API
  slug: finbourne-order-management-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: 'The order graph is a way of looking at orders with the various entities relating to the order, such as blocks, orders, placements, allocations and executions in one place. It also contains some state '
  name: Finbourne Order Graph API
  slug: finbourne-ordergraph-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for handling order instructions.
  name: Finbourne Order Instructions API
  slug: finbourne-orderinstructions-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for interacting with Orders. An Order represents an investor's instruction to a broker or similar agent to buy or sell a single security. Orders are treated monotemporally; any updates are eff
  name: Finbourne Orders API
  slug: finbourne-orders-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: A structure used to describe the structure of an order or orders that make up a non-trivial trade.
  name: Finbourne Packages API
  slug: finbourne-packages-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: 'A Participation records an order''s participation in a specific placement. Participations are treatedmonotemporally; any updates are effective at the as-at time of update, and its not possible to make '
  name: Finbourne Participations API
  slug: finbourne-participations-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for interacting with Payment Instructions.
  name: Finbourne Payment Instructions API
  slug: finbourne-payment-instructions-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Endpoints for interacting with Persons entities.
  name: Finbourne Persons API
  slug: finbourne-persons-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: 'Methods for interacting with Placements. This is experimental functionality, with limited documentation presently. A Placement represents a trader''s placement of a street order with a specific entity '
  name: Finbourne Placements API
  slug: finbourne-placements-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for interacting with Portfolios Groups. Read more about Portfolio Groups in the LUSID Knowledge Base here https://support.lusid.com/how-do-you-group-and-aggregate-portfolios.
  name: Finbourne Portfolio Groups API
  slug: finbourne-portfolio-groups-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: 'A portfolio is a store of economic information. There are three types: transaction, reference and derived transaction. Note that these endpoints can also be called when interacting with the respective'
  name: Finbourne Portfolios API
  slug: finbourne-portfolios-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Endpoints for interacting with Processing Groups.
  name: Finbourne Processing Group API
  slug: finbourne-processing-group-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for interacting with Properties. Read more about Properties in the LUSID Knowledge Base here https://support.lusid.com/what-is-a-property.
  name: Finbourne Property Definitions API
  slug: finbourne-property-definitions-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for accessing queryable keys
  name: Finbourne Queryable Keys API
  slug: finbourne-queryablekeys-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for the storage and retrieval of Quotes. Read more about Quotes in the LUSID Knowledge Base here https://support.lusid.com/what-is-a-quote.
  name: Finbourne Quotes API
  slug: finbourne-quotes-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Endpoints for performing reconciliations
  name: Finbourne Reconciliations API
  slug: finbourne-reconciliations-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Endpoints for advanced reconciliation instances and result sets.
  name: Finbourne Recs API
  slug: finbourne-recs-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: A reference portfolio stores a weighted set of instruments rather than transactions, enabling entities such as indices to be represented. Note that a reference portfolio is a type of portfolio, so end
  name: Finbourne Reference Portfolio API
  slug: finbourne-reference-portfolio-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for interacting with Reference Lists.
  name: Finbourne Reference Lists API
  slug: finbourne-referencelists-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for interacting with Relations Definitions.
  name: Finbourne Relation Definitions API
  slug: finbourne-relation-definitions-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for interacting with Relational Dataset Definitions.
  name: Finbourne Relational Dataset Definition API
  slug: finbourne-relational-dataset-definition-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods For Loading and Retrieving Relational Data
  name: Finbourne Relational Datasets API
  slug: finbourne-relational-datasets-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for interacting with Relations.
  name: Finbourne Relations API
  slug: finbourne-relations-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for interacting with Relationship Definitions. Read more about Relationships in the LUSID Knowledge Base at https://support.lusid.com/docs/creating-relationships-between-certain-types-of-entit
  name: Finbourne Relationship Definitions API
  slug: finbourne-relationship-definitions-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for interacting with Relationships. Read more about Relationships in the LUSID Knowledge Base here https://support.lusid.com/docs/creating-relationships-between-certain-types-of-entity.
  name: Finbourne Relationships API
  slug: finbourne-relationships-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for interacting with Resource Records.
  name: Finbourne Resource Record API
  slug: finbourne-resource-record-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for the storage and retrieval of Scenario definitions.
  name: Finbourne Scenarios API
  slug: finbourne-scenarios-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for retrieval of Schemas
  name: Finbourne Schemas API
  slug: finbourne-schemas-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for interacting with Scopes. Read more about Scopes in the LUSID Knowledge Base here https://support.lusid.com/what-is-a-scope-in-lusid-and-how-is-it-used.
  name: Finbourne Scopes API
  slug: finbourne-scopes-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for interacting with LUSID's scripted translation engine.
  name: Finbourne Scripted Translation API
  slug: finbourne-scriptedtranslation-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods providing Search capability.
  name: Finbourne Search API
  slug: finbourne-search-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for generating and using sequences.
  name: Finbourne Sequences API
  slug: finbourne-sequences-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Endpoints for querying settlement activity.
  name: Finbourne Settlement Activity API
  slug: finbourne-settlement-activity-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: A simple position portfolio is a restricted portfolio for which positions and their properties can only be created through the SetHoldings endpoint.
  name: Finbourne Simple Position Portfolios API
  slug: finbourne-simple-position-portfolios-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for interacting with Staged Modifications.
  name: Finbourne Staged Modifications API
  slug: finbourne-stagedmodifications-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for interacting with staging rule set
  name: Finbourne Staging Rule Set API
  slug: finbourne-staging-rule-set-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: The structured result store persists information that might be useful to help value a portfolio or analyse performance or risk, but that is not traded like quote data (which can be stored in the quote
  name: Finbourne Structured Result Data API
  slug: finbourne-structured-result-data-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for the storage and retrieval of Subscription definitions.
  name: Finbourne Subscriptions API
  slug: finbourne-subscriptions-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: LUSID is a transaction-based system. Every transaction in a particular instrument should belong to a transaction type in order that it might contribute to measuring your holding (position) in that ins
  name: Finbourne System Configuration API
  slug: finbourne-system-configuration-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for reading and overriding the UK life-company tax treatment classification of instruments.
  name: Finbourne Tax Classifications API
  slug: finbourne-tax-classifications-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods to manage rule sets defining tax rates for transactions
  name: Finbourne Tax Rule Sets API
  slug: finbourne-tax-rule-sets-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Endpoints for Creating/Reading/Updating/Deleting Timelines
  name: Finbourne Timelines API
  slug: finbourne-timelines-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: LUSID is a transaction-based system. Every transaction in a particular instrument should belong to a transaction type in order that it might contribute to measuring your holding (position) in that ins
  name: Finbourne Transaction Configuration API
  slug: finbourne-transaction-configuration-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods to retrieve and manage transaction fee types.
  name: Finbourne Transaction Fee Types API
  slug: finbourne-transaction-fee-types-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods to retrieve applicable fees for a transaction, and manage the rules that defined them
  name: Finbourne Transaction Fees API
  slug: finbourne-transaction-fees-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: A transaction portfolio stores transactions and calculates instrument holdings and cash balances, enabling valuation, analytic, profit & loss, risk assessment and other operations to be performed. Not
  name: Finbourne Transaction Portfolios API
  slug: finbourne-transaction-portfolios-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: .
  name: Finbourne Transfer Agency API
  slug: finbourne-transferagency-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: 'Methods for managing transfers: paired transaction legs that move a position between portfolios, exchange one instrument for another within a portfolio, or do both at once.'
  name: Finbourne Transfers API
  slug: finbourne-transfers-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for translating between dialects.
  name: Finbourne Translation API
  slug: finbourne-translation-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for interacting with the configuration that withholding tax resolution reads, and for listing withholding tax reclaim claims.
  name: Finbourne Withholding Tax API
  slug: finbourne-withholding-tax-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: Methods for interacting with workspaces in LUSID.
  name: Finbourne Workspace API
  slug: finbourne-workspace-api
- baseURL: https://fbn-prd.lusid.com/api
  baseurl_source: declared
  description: The Custom Entities API from Finbourne, for custom entities.
  name: Finbourne Custom Entities API
  slug: finbourne-custom-entities-api
artifact_total: 125
common:
- group: other
  href: https://artifacts.apis.io/finbourne/capabilities/finbourne-capability-edges.yml
  title: Finbourne Business Capability Map
  type: CapabilityMap
  url: capabilities/finbourne-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/finbourne/agentic-access/finbourne-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/finbourne-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/finbourne/rules/finbourne-rules.yml
  title: ''
  type: Spectral
  url: rules/finbourne-rules.yml
- group: design
  href: https://artifacts.apis.io/finbourne/json-ld/finbourne-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/finbourne-context.jsonld
- group: design
  href: https://artifacts.apis.io/finbourne/vocabulary/finbourne-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/finbourne-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/finbourne/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/finbourne/data-model/finbourne-data-model.yml
  title: ''
  type: DataModel
  url: data-model/finbourne-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.finbourne.com/
- group: design
  href: https://artifacts.apis.io/finbourne/errors/finbourne-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/finbourne-problem-types.yml
- group: design
  href: https://artifacts.apis.io/finbourne/conformance/finbourne-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finbourne-conformance.yml
- group: auth
  href: https://artifacts.apis.io/finbourne/well-known/finbourne-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/finbourne-www-security.txt
- group: auth
  href: https://artifacts.apis.io/finbourne/well-known/finbourne-fbn-prd-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/finbourne-fbn-prd-security.txt
- group: agent
  href: https://artifacts.apis.io/finbourne/well-known/finbourne-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/finbourne-well-known.yml
- group: other
  href: https://artifacts.apis.io/finbourne/hosts/finbourne-hosts.yml
  title: ''
  type: Hosts
  url: hosts/finbourne-hosts.yml
- group: other
  href: https://artifacts.apis.io/finbourne/vendors/finbourne-vendors.yml
  title: ''
  type: Vendors
  url: vendors/finbourne-vendors.yml
- group: build
  href: https://artifacts.apis.io/finbourne/packages/finbourne-packages.yml
  title: ''
  type: SDKs
  url: packages/finbourne-packages.yml
- group: build
  href: https://artifacts.apis.io/finbourne/packages/finbourne-packages.yml
  title: ''
  type: Packages
  url: packages/finbourne-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.finbourne.com/terms-conditions/
- group: auth
  title: ''
  type: Security
  url: https://www.finbourne.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.finbourne.com/terms-conditions/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.finbourne.com/company/news/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.finbourne.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/finbourne
- group: auth
  href: https://artifacts.apis.io/finbourne/authentication/finbourne-authentication.yml
  title: ''
  type: Authentication
  url: authentication/finbourne-authentication.yml
- group: auth
  href: https://artifacts.apis.io/finbourne/security/finbourne-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/finbourne-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/finbourne/security/finbourne-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finbourne-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.finbourne.com
created: '2026-12-01'
description: Finbourne provides an investment data management platform that offers enterprise data automation, fund servicing, and compliance solutions for asset managers, owners, and servicers. Their technology consolidates disparate investment data into a single governed record, reducing operational costs and enabling real‑time insights across public and private markets. Finbourne serves clients managing trillions of dollars in assets, delivering APIs for data ingestion, analytics, and AI‑enhanced workflows.
image: https://www.finbourne.com/wp-content/uploads/2024/10/fallback.jpg
json_schemas:
- name: AllocationEvent
  property_count: 38
  slug: finbourne-allocation-event
- name: CreateTransferRequest
  property_count: 33
  slug: finbourne-create-transfer-request
- name: EditTransferRequest
  property_count: 33
  slug: finbourne-edit-transfer-request
- name: FeeRequest
  property_count: 25
  slug: finbourne-fee-request
- name: Fee
  property_count: 29
  slug: finbourne-fee
- name: PagedResourceListOfFundStructure
  property_count: 5
  slug: finbourne-paged-resource-list-of-fund-structure
- name: QueryBucketedCashFlowsRequest
  property_count: 21
  slug: finbourne-query-bucketed-cash-flows-request
- name: ResourceListOfInvestmentAccount
  property_count: 5
  slug: finbourne-resource-list-of-investment-account
- name: ResourceListWithPostBodiesOfSettlementActivityToSettlementActivityQuery
  property_count: 6
  slug: finbourne-resource-list-with-post-bodies-of-settlement-activity-to-settlement-activity-query
- name: ValuationPointResourceListOfAccountedTransaction
  property_count: 8
  slug: finbourne-valuation-point-resource-list-of-accounted-transaction
- name: ValuationPointResourceListOfUnsettledTransaction
  property_count: 8
  slug: finbourne-valuation-point-resource-list-of-unsettled-transaction
- name: VersionedResourceListWithPostBodiesOfSettlementInstructionWithTransactionToSettlementInstructionQuery
  property_count: 7
  slug: finbourne-versioned-resource-list-with-post-bodies-of-settlement-instruction-with-transaction-to-settlement-instruction-query
jsonld:
- class_count: 120
  name: Finbourne Context
  property_count: 353
  slug: finbourne-context
layout: provider
modified: '2026-12-01'
name: Finbourne
nav: Providers
network: true
overview: 'Finbourne publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 103 APIs, including Abor API, Abor Configuration API, Address Key Alias API, and 100 more. Tagged areas include Company, Finance, Data Management, and Investment.


  The Finbourne catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Finbourne''s developer surface includes documentation, authentication, and 25 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 119
  extends:
  - spectral:oas
  name: Finbourne API Rules
  rule_count: 78
  severity_counts:
    error: 62
    hint: 0
    info: 4
    warn: 12
  slug: finbourne-rules
scopes:
- name: Finbourne Scopes
  scope_count: 0
  slug: finbourne-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.79
      facet: regulatory
      mean: 15.1
      score: 40.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 37.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.3
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 69.9
    developer_ergonomics: 20.3
    discoverability: 58.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 103
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Finbourne Authentication
  slug: finbourne-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Finbourne Domain Security
  slug: finbourne-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Finbourne Trust Center
  slug: finbourne-trust-center
  summary_line: SOC 2, GDPR
skill_count: 3
skills:
- name: finbourne-investment-accounts-upsert-and-retrieve
  slug: finbourne-investment-accounts-upsert-and-retrieve
  url: https://artifacts.apis.io/finbourne/skills/finbourne-investment-accounts-upsert-and-retrieve.md
- name: finbourne-upsert-and-get-person
  slug: finbourne-upsert-and-get-person
  url: https://artifacts.apis.io/finbourne/skills/finbourne-upsert-and-get-person.md
- name: finbourne-upsert-counterparty-agreement
  slug: finbourne-upsert-counterparty-agreement
  url: https://artifacts.apis.io/finbourne/skills/finbourne-upsert-counterparty-agreement.md
slug: finbourne
tags:
- Company
- Finance
- Data Management
- Investment
website: https://www.finbourne.com
---
