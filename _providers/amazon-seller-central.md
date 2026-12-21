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
  - sandbox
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 65.8
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 64
  human_in_the_loop: 0
  name: Amazon Selling Partner API Agentic Access
  operation_count: 152
  slug: amazon-seller-central-agentic-access
  summary_line: 152 operations · 64 acting
api_count: 21
apis:
- description: REST API that lets approved developers and sellers manage Amazon Selling Partner accounts including catalog items, listings, orders, shipments, inventory, pricing, fees, reports, feeds, finances, noti
  name: Amazon Selling Partner API (SP-API)
  slug: sp-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The Catalog API from Amazon Selling Partner API — 2 operation(s) for catalog.
  name: Amazon Selling Partner API Catalog API
  slug: amazon-seller-central-catalog-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The Feeds API from Amazon Selling Partner API — 1 operation(s) for feeds.
  name: Amazon Selling Partner API Feeds API
  slug: amazon-seller-central-feeds-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The Finances API from Amazon Selling Partner API — 1 operation(s) for finances.
  name: Amazon Selling Partner API Finances API
  slug: amazon-seller-central-finances-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The Listings API from Amazon Selling Partner API — 1 operation(s) for listings.
  name: Amazon Selling Partner API Listings API
  slug: amazon-seller-central-listings-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The Notifications API from Amazon Selling Partner API — 1 operation(s) for notifications.
  name: Amazon Selling Partner API Notifications API
  slug: amazon-seller-central-notifications-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The Reports API from Amazon Selling Partner API — 2 operation(s) for reports.
  name: Amazon Selling Partner API Reports API
  slug: amazon-seller-central-reports-api
- baseURL: https://sellingpartnerapi-eu.amazon.com
  baseurl_source: contract
  description: The Shipping API from Amazon Selling Partner API — 1 operation(s) for shipping.
  name: Amazon Selling Partner API Shipping API
  slug: amazon-seller-central-shipping-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The Tokens API from Amazon Selling Partner API — 1 operation(s) for tokens.
  name: Amazon Selling Partner API Tokens API
  slug: amazon-seller-central-tokens-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The definitions API from Amazon Selling Partner API — 2 operation(s) for definitions.
  name: Amazon Selling Partner API Definitions API
  slug: amazon-seller-central-definitions-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The fbaInbound API from Amazon Selling Partner API — 36 operation(s) for fbainbound.
  name: Amazon Selling Partner API Fba Inbound API
  slug: amazon-seller-central-fbainbound-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The fbaInventory API from Amazon Selling Partner API — 4 operation(s) for fbainventory.
  name: Amazon Selling Partner API Fba Inventory API
  slug: amazon-seller-central-fbainventory-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The fbaOutbound API from Amazon Selling Partner API — 12 operation(s) for fbaoutbound.
  name: Amazon Selling Partner API Fba Outbound API
  slug: amazon-seller-central-fbaoutbound-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The fees API from Amazon Selling Partner API — 3 operation(s) for fees.
  name: Amazon Selling Partner API Fees API
  slug: amazon-seller-central-fees-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The getOrder API from Amazon Selling Partner API — 1 operation(s) for getorder.
  name: Amazon Selling Partner API Get Order API
  slug: amazon-seller-central-getorder-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The ordersV0 API from Amazon Selling Partner API — 8 operation(s) for ordersv0.
  name: Amazon Selling Partner API Orders V0 API
  slug: amazon-seller-central-ordersv0-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The productPricing API from Amazon Selling Partner API — 8 operation(s) for productpricing.
  name: Amazon Selling Partner API Product Pricing API
  slug: amazon-seller-central-productpricing-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The sales API from Amazon Selling Partner API — 1 operation(s) for sales.
  name: Amazon Selling Partner API Sales API
  slug: amazon-seller-central-sales-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The searchOrders API from Amazon Selling Partner API — 1 operation(s) for searchorders.
  name: Amazon Selling Partner API Search Orders API
  slug: amazon-seller-central-searchorders-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The sellers API from Amazon Selling Partner API — 2 operation(s) for sellers.
  name: Amazon Selling Partner API Sellers API
  slug: amazon-seller-central-sellers-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The shipment API from Amazon Selling Partner API — 1 operation(s) for shipment.
  name: Amazon Selling Partner API Shipment API
  slug: amazon-seller-central-shipment-api
- description: Amazon's first-party remote MCP server for Seller Central (streamable HTTP), announced at Amazon Accelerate on 2026-09-23 and in beta for US stores. Sellers authorize access through the Seller Central
  name: Amazon Selling Partner Connector (MCP)
  slug: selling-partner-connector-mcp
artifact_total: 141
collections:
- collection_type: open
  name: Selling Partner API for Items Catalog API
  slug: open-amazon-seller-central-catalog-api
- collection_type: open
  name: Selling Partner API for Product Type Definitions API
  slug: open-amazon-seller-central-definitions-api
- collection_type: open
  name: Selling Partner API for operations. Fba Inbound API
  slug: open-amazon-seller-central-fbainbound-api
- collection_type: open
  name: Selling Partner Fba Inventory API
  slug: open-amazon-seller-central-fbainventory-api
- collection_type: open
  name: Selling Partner APIs for Fulfillment Outbound Fba Outbound API
  slug: open-amazon-seller-central-fbaoutbound-api
- collection_type: open
  name: Selling Partner Feeds API
  slug: open-amazon-seller-central-feeds-api
- collection_type: open
  name: Selling Partner API for Product Fees API
  slug: open-amazon-seller-central-fees-api
- collection_type: open
  name: Amazon Seller Central Finances API
  slug: open-amazon-seller-central-finances-api
- collection_type: open
  name: Selling Partner API for Orders Get Order API
  slug: open-amazon-seller-central-getorder-api
- collection_type: open
  name: Amazon Seller Central Listings API
  slug: open-amazon-seller-central-listings-api
- collection_type: open
  name: Selling Partner Notifications API
  slug: open-amazon-seller-central-notifications-api
- collection_type: open
  name: Selling Partner API for Orders Orders V0 API
  slug: open-amazon-seller-central-ordersv0-api
- collection_type: open
  name: Amazon Seller Central Product Pricing API
  slug: open-amazon-seller-central-productpricing-api
- collection_type: open
  name: Selling Partner Reports API
  slug: open-amazon-seller-central-reports-api
- collection_type: open
  name: Selling Partner Sales API
  slug: open-amazon-seller-central-sales-api
- collection_type: open
  name: Selling Partner API for Orders Search Orders API
  slug: open-amazon-seller-central-searchorders-api
- collection_type: open
  name: Selling Partner Sellers API
  slug: open-amazon-seller-central-sellers-api
- collection_type: open
  name: Selling Partner API for Orders Shipment API
  slug: open-amazon-seller-central-shipment-api
- collection_type: open
  name: Amazon Shipping API
  slug: open-amazon-seller-central-shipping-api
- collection_type: open
  name: Selling Partner Tokens API
  slug: open-amazon-seller-central-tokens-api
common:
- group: operate
  href: https://artifacts.apis.io/amazon-seller-central/rate-limits/amazon-seller-central-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-seller-central-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/amazon-seller-central/sandbox/amazon-seller-central-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/amazon-seller-central-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-seller-central/finops/amazon-seller-central-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-seller-central-finops.yml
- group: build
  href: https://artifacts.apis.io/amazon-seller-central/integrations/amazon-seller-central-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amazon-seller-central-integration-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer-docs.amazon/sp-api/docs/selling-partner-api-onboarding-overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.amazon.com/en-US/home
- group: commercial
  href: https://artifacts.apis.io/amazon-seller-central/plans/amazon-seller-central-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-seller-central-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/amazon-seller-central/llms/amazon-seller-central-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-seller-central-llms.txt
- group: build
  href: https://artifacts.apis.io/amazon-seller-central/mcp/amazon-seller-central-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/amazon-seller-central-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/amazon-seller-central/rules/amazon-seller-central-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-seller-central-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-seller-central/json-ld/amazon-seller-central-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-seller-central-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-seller-central/vocabulary/amazon-seller-central-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-seller-central-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-seller-central/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-seller-central/data-model/amazon-seller-central-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-seller-central-data-model.yml
- group: design
  href: https://artifacts.apis.io/amazon-seller-central/conventions/amazon-seller-central-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-seller-central-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-seller-central/conventions/amazon-seller-central-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-seller-central-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-seller-central/errors/amazon-seller-central-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-seller-central-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-seller-central/conformance/amazon-seller-central-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-seller-central-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-seller-central/mcp/amazon-seller-central-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-seller-central-mcp.yml
- group: agent
  href: https://artifacts.apis.io/amazon-seller-central/well-known/amazon-seller-central-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-seller-central-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-seller-central/hosts/amazon-seller-central-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-seller-central-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-seller-central/vendors/amazon-seller-central-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-seller-central-vendors.yml
- group: other
  href: https://artifacts.apis.io/amazon-seller-central/capabilities/amazon-seller-central-capability-edges.yml
  title: Amazon Selling Partner API Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-seller-central-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/amazon-seller-central/agentic-access/amazon-seller-central-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-seller-central-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-seller-central/security/amazon-seller-central-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-seller-central-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-seller-central/authentication/amazon-seller-central-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-seller-central-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://developer.amazonservices.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer-docs.amazon.com/sp-api
- group: commercial
  title: ''
  type: Pricing
  url: https://sell.amazon.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://sellercentral.amazon.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://developer-docs.amazon.com/llms.txt
- group: design
  href: https://artifacts.apis.io/amazon-seller-central/webhooks/amazon-seller-central-notifications.yml
  title: SP-API Notifications (SQS / EventBridge) event catalog
  type: Webhooks
  url: webhooks/amazon-seller-central-notifications.yml
- group: docs
  title: ''
  type: APIReference
  url: https://developer-docs.amazon.com/sp-api/reference
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer-docs.amazon.com/sp-api/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/amzn
- group: build
  title: 'Selling Partner Agentic Toolkit (Claude plugin: MCP config + 11 Agent Skills)'
  type: GitHubRepository
  url: https://github.com/amzn/selling-partner-agentic-toolkit
- group: build
  title: Official SP-API OpenAPI models
  type: GitHubRepository
  url: https://github.com/amzn/selling-partner-api-models
created: '2026-05-11'
description: 'The Amazon Selling Partner API (SP-API) is the modern REST-based API that enables Amazon sellers, vendors, and third-party developers to programmatically access Seller Central data and operations including catalog management, orders, inventory, pricing, fulfillment, reports, finances, notifications, and advertising. SP-API uses Login with Amazon (LWA) OAuth 2.0 access tokens for authentication and replaces the legacy Amazon Marketplace Web Service (MWS). Since September 2026 Amazon also offers an agent surface: the Amazon Selling Partner Connector, a first-party remote MCP server at https://sellingpartner-ai.amazon.com/mcp (beta, US stores, Seller Central OAuth, write actions drafted for seller approval), and the Selling Partner Agentic Toolkit of provider-published Agent Skills.'
finops:
- has_sources: true
  method: derived
  name: Amazon Selling Partner API Finops
  primary_unit: item sold
  service_category: ''
  slug: amazon-seller-central-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-seller-central.png
json_schemas:
- name: AddInventoryRequest
  property_count: 1
  slug: amazon-seller-central-add-inventory-request
- name: AddInventoryResponse
  property_count: 1
  slug: amazon-seller-central-add-inventory-response
- name: CompetitiveSummaryBatchRequest
  property_count: 1
  slug: amazon-seller-central-competitive-summary-batch-request
- name: CompetitiveSummaryBatchResponse
  property_count: 1
  slug: amazon-seller-central-competitive-summary-batch-response
- name: ConfirmShipmentRequest
  property_count: 3
  slug: amazon-seller-central-confirm-shipment-request
- name: CreateClaimRequest
  property_count: 6
  slug: amazon-seller-central-create-claim-request
- name: CreateDestinationRequest
  property_count: 2
  slug: amazon-seller-central-create-destination-request
- name: CreateDestinationResponse
  property_count: 2
  slug: amazon-seller-central-create-destination-response
- name: CreateFeedDocumentResponse
  property_count: 2
  slug: amazon-seller-central-create-feed-document-response
- name: CreateFeedResponse
  property_count: 1
  slug: amazon-seller-central-create-feed-response
- name: CreateFeedSpecification
  property_count: 4
  slug: amazon-seller-central-create-feed-specification
- name: CreateFulfillmentOrderRequest
  property_count: 17
  slug: amazon-seller-central-create-fulfillment-order-request
- name: CreateFulfillmentReturnRequest
  property_count: 1
  slug: amazon-seller-central-create-fulfillment-return-request
- name: CreateInboundPlanRequest
  property_count: 4
  slug: amazon-seller-central-create-inbound-plan-request
- name: CreateInventoryItemRequest
  property_count: 3
  slug: amazon-seller-central-create-inventory-item-request
- name: CreateInventoryItemResponse
  property_count: 1
  slug: amazon-seller-central-create-inventory-item-response
- name: CreateMarketplaceItemLabelsRequest
  property_count: 7
  slug: amazon-seller-central-create-marketplace-item-labels-request
- name: CreateReportScheduleSpecification
  property_count: 5
  slug: amazon-seller-central-create-report-schedule-specification
- name: CreateReportSpecification
  property_count: 5
  slug: amazon-seller-central-create-report-specification
- name: CreateRestrictedDataTokenRequest
  property_count: 2
  slug: amazon-seller-central-create-restricted-data-token-request
- name: CreateRestrictedDataTokenResponse
  property_count: 2
  slug: amazon-seller-central-create-restricted-data-token-response
- name: CreateSubscriptionRequest
  property_count: 3
  slug: amazon-seller-central-create-subscription-request
- name: CreateSubscriptionResponse
  property_count: 2
  slug: amazon-seller-central-create-subscription-response
- name: DeleteInventoryItemResponse
  property_count: 1
  slug: amazon-seller-central-delete-inventory-item-response
- name: DirectPurchaseRequest
  property_count: 6
  slug: amazon-seller-central-direct-purchase-request
- name: FeedDocument
  property_count: 3
  slug: amazon-seller-central-feed-document
- name: Feed
  property_count: 8
  slug: amazon-seller-central-feed
- name: GenerateShipmentContentUpdatePreviewsRequest
  property_count: 2
  slug: amazon-seller-central-generate-shipment-content-update-previews-request
- name: GenerateTransportationOptionsRequest
  property_count: 2
  slug: amazon-seller-central-generate-transportation-options-request
- name: GetAccountResponse
  property_count: 2
  slug: amazon-seller-central-get-account-response
- name: GetFeaturedOfferExpectedPriceBatchRequest
  property_count: 1
  slug: amazon-seller-central-get-featured-offer-expected-price-batch-request
- name: GetFeaturedOfferExpectedPriceBatchResponse
  property_count: 1
  slug: amazon-seller-central-get-featured-offer-expected-price-batch-response
- name: GetFeedsResponse
  property_count: 2
  slug: amazon-seller-central-get-feeds-response
- name: GetFulfillmentPreviewRequest
  property_count: 7
  slug: amazon-seller-central-get-fulfillment-preview-request
- name: GetFulfillmentPreviewResponse
  property_count: 2
  slug: amazon-seller-central-get-fulfillment-preview-response
- name: GetInventorySummariesResponse
  property_count: 3
  slug: amazon-seller-central-get-inventory-summaries-response
- name: GetMarketplaceParticipationsResponse
  property_count: 2
  slug: amazon-seller-central-get-marketplace-participations-response
- name: GetMyFeesEstimateRequest
  property_count: 1
  slug: amazon-seller-central-get-my-fees-estimate-request
- name: GetMyFeesEstimateResponse
  property_count: 2
  slug: amazon-seller-central-get-my-fees-estimate-response
- name: GetMyFeesEstimatesRequest
  property_count: 0
  slug: amazon-seller-central-get-my-fees-estimates-request
- name: GetOffersResponse
  property_count: 2
  slug: amazon-seller-central-get-offers-response
- name: GetOrderAddressResponse
  property_count: 2
  slug: amazon-seller-central-get-order-address-response
- name: GetOrderBuyerInfoResponse
  property_count: 2
  slug: amazon-seller-central-get-order-buyer-info-response
- name: GetOrderItemsBuyerInfoResponse
  property_count: 2
  slug: amazon-seller-central-get-order-items-buyer-info-response
- name: GetOrderItemsResponse
  property_count: 2
  slug: amazon-seller-central-get-order-items-response
- name: GetOrderMetricsResponse
  property_count: 2
  slug: amazon-seller-central-get-order-metrics-response
- name: GetOrderRegulatedInfoResponse
  property_count: 2
  slug: amazon-seller-central-get-order-regulated-info-response
- name: GetOrderResponse
  property_count: 1
  slug: amazon-seller-central-get-order-response
- name: GetPricingResponse
  property_count: 2
  slug: amazon-seller-central-get-pricing-response
- name: GetRatesRequest
  property_count: 13
  slug: amazon-seller-central-get-rates-request
- name: GetReportsResponse
  property_count: 2
  slug: amazon-seller-central-get-reports-response
- name: GetSubscriptionByIdResponse
  property_count: 2
  slug: amazon-seller-central-get-subscription-by-id-response
- name: GetSubscriptionsResponse
  property_count: 2
  slug: amazon-seller-central-get-subscriptions-response
- name: InboundPlan
  property_count: 10
  slug: amazon-seller-central-inbound-plan
- name: Item
  property_count: 11
  slug: amazon-seller-central-item
- name: ItemSearchResults
  property_count: 4
  slug: amazon-seller-central-item-search-results
- name: LinkCarrierAccountRequest
  property_count: 4
  slug: amazon-seller-central-link-carrier-account-request
- name: ListAllFulfillmentOrdersResponse
  property_count: 2
  slug: amazon-seller-central-list-all-fulfillment-orders-response
- name: ListBalancesResponse
  property_count: 2
  slug: amazon-seller-central-list-balances-response
- name: ListFinancialEventGroupsResponse
  property_count: 2
  slug: amazon-seller-central-list-financial-event-groups-response
- name: ListFinancialEventsResponse
  property_count: 2
  slug: amazon-seller-central-list-financial-events-response
- name: ListTransactionsResponse
  property_count: 1
  slug: amazon-seller-central-list-transactions-response
- name: ListingsItemPatchRequest
  property_count: 2
  slug: amazon-seller-central-listings-item-patch-request
- name: ListingsItemPutRequest
  property_count: 3
  slug: amazon-seller-central-listings-item-put-request
- name: ListingsItemSubmissionResponse
  property_count: 5
  slug: amazon-seller-central-listings-item-submission-response
- name: OneClickShipmentRequest
  property_count: 13
  slug: amazon-seller-central-one-click-shipment-request
- name: ProductTypeDefinition
  property_count: 10
  slug: amazon-seller-central-product-type-definition
- name: ProductTypeList
  property_count: 2
  slug: amazon-seller-central-product-type-list
- name: PurchaseShipmentRequest
  property_count: 5
  slug: amazon-seller-central-purchase-shipment-request
- name: ReportDocument
  property_count: 3
  slug: amazon-seller-central-report-document
- name: ReportSchedule
  property_count: 6
  slug: amazon-seller-central-report-schedule
- name: Report
  property_count: 11
  slug: amazon-seller-central-report
- name: RestrictionList
  property_count: 1
  slug: amazon-seller-central-restriction-list
- name: SearchOrdersResponse
  property_count: 4
  slug: amazon-seller-central-search-orders-response
- name: Shipment
  property_count: 15
  slug: amazon-seller-central-shipment
- name: SummaryResponse
  property_count: 2
  slug: amazon-seller-central-summary-response
- name: UpdateFulfillmentOrderRequest
  property_count: 12
  slug: amazon-seller-central-update-fulfillment-order-request
- name: UpdateShipmentStatusRequest
  property_count: 3
  slug: amazon-seller-central-update-shipment-status-request
jsonld:
- class_count: 120
  name: Amazon Seller Central Context
  property_count: 200
  slug: amazon-seller-central-context
layout: provider
mcp_servers:
- description: 'Amazon''s first-party remote MCP server, the Amazon Selling Partner Connector, at https://sellingpartner-ai.amazon.com/mcp (streamable HTTP). Announced at Amazon Accelerate on 2026-09-23 alongside the '
  name: Amazon Selling Partner API MCP Server
  slug: amazon-selling-partner
modified: '2026-09-24'
name: Amazon Selling Partner API
nav: Providers
network: true
overview: 'Amazon Selling Partner API publishes 21 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Catalog API, Feeds API, Finances API, and 19 more. Tagged areas include E-Commerce, Marketplace, Selling Partner, Amazon, and Seller Central.


  The Amazon Selling Partner API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Amazon Selling Partner API''s developer surface includes sandbox, getting-started guide, authentication, documentation, pricing, signup flow, API reference, and 30 more developer resources.'
plans:
- name: Amazon Selling Partner API Plans Pricing
  plan_count: 3
  slug: amazon-seller-central-plans-pricing
- name: Amazon Selling Partner API Price Estimates
  plan_count: 0
  slug: amazon-seller-central-price-estimates
random_paper: 8
rate_limits:
- limit_count: 1
  name: Amazon Selling Partner API Rate Limits
  slug: amazon-seller-central-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Amazon Selling Partner API API Rules
  rule_count: 66
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 13
  slug: amazon-seller-central-rules
score:
  band: developing
  composite: 46.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 44.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.49
  coverage:
    artifact_dirs: 35
    catalog_earned: 88.8
    catalog_earned_first_party: 20.0
    catalog_gap: 26.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 61.1
    developer_ergonomics: 23.3
    discoverability: 80.0
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 25.0
      total: 20
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/amazon-seller-central/amazon-seller-central-2026-06-20T171817.png
security:
- kind: authentication
  name: Amazon Selling Partner API Authentication
  slug: amazon-seller-central-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Selling Partner API Domain Security
  slug: amazon-seller-central-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 11
skills:
- name: fba-inbound-management
  slug: amazon-seller-central-fba-inbound-management
- name: invite-secondary-users
  slug: amazon-seller-central-invite-secondary-users
- name: listing-buyability
  slug: amazon-seller-central-listing-buyability
- name: listing-compliance
  slug: amazon-seller-central-listing-compliance
- name: listing-issues
  slug: amazon-seller-central-listing-issues
- name: listing-searchability
  slug: amazon-seller-central-listing-searchability
- name: listing-troubleshooter
  slug: amazon-seller-central-listing-troubleshooter
- name: seller-analytics
  slug: amazon-seller-central-seller-analytics
- name: sp-api-knowledge
  slug: amazon-seller-central-sp-api-knowledge
- name: stockout-prevention
  slug: amazon-seller-central-stockout-prevention
- name: support-case-helper
  slug: amazon-seller-central-support-case-helper
slug: amazon-seller-central
tags:
- E-Commerce
- Marketplace
- Selling Partner
- Amazon
- Seller Central
- Catalog
- Order
- Inventory
- Fulfillment
- MCP
- Agent Skills
website: https://developer.amazonservices.com/
---
