---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: partial
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 0
  name: Domain Group Agentic Access
  operation_count: 121
  slug: domain-group-agentic-access
  summary_line: 121 operations · 41 acting
api_count: 3
apis:
- baseURL: https://api.domain.com.au
  baseurl_source: declared
  description: The AddressLocators API from Domain Group — 1 operation(s) for addresslocators.
  name: Domain Group Address Locators API
  phrasing_intents:
  - id: AddressLocators_Get
    intent: Find address matching IDs for other services
    question: How do I get the matching address IDs for a property I'm about to send to another service?
  phrasing_ops: 1
  slug: domain-group-addresslocators-api
- baseURL: https://api.domain.com.au
  baseurl_source: declared
  description: The Agencies API from Domain Group — 6 operation(s) for agencies.
  name: Domain Group Agencies API
  phrasing_intents:
  - id: Agencies_Search
    intent: Search agencies by criteria
    question: How do I find agencies whose name contains a string?
  - id: Agencies_Head
    intent: Count agencies matching criteria
    question: How many agencies match a search without fetching them?
  - id: Agencies_CreateTestAgency
    intent: Create a test agency for sandbox
    question: How do I create a test agency for sandbox testing?
  - id: Agencies_Get_v2
    intent: List an agency's listings (v2)
    question: How do I list all listings for an agency?
  - id: Agencies_Get
    intent: Get an agency's details
    question: How do I look up one agency's details?
  - id: Agencies_GetListings
    intent: List an agency's listings across channels
    question: Which properties is a particular agency currently advertising across all channels?
  - id: Agencies_GetStatistics
    intent: Get statistics for an agency
    question: How do I get statistics for an agency over a time period?
  phrasing_ops: 7
  slug: domain-group-agencies-api
- baseURL: https://api.domain.com.au
  baseurl_source: declared
  description: The Agents API from Domain Group — 5 operation(s) for agents.
  name: Domain Group Agents API
  phrasing_intents:
  - id: Agents_Get
    intent: Get an agent's details and contact
    question: How do I look up one real estate agent's contact details by ID?
  - id: Agents_GetListings
    intent: List an agent's property listings
    question: Which properties is a particular agent currently marketing?
  - id: Agents_GetStatistics
    intent: Get an agent's listing statistics
    question: How many listings does an agent have, and how many are sold?
  - id: Agents_GetReviewsByIds
    intent: Get star ratings for several agents
    question: What are the overall star ratings for a batch of agents?
  - id: Agents_Search
    intent: Search agents by name
    question: How do I find an agent by name?
  phrasing_ops: 5
  slug: domain-group-agents-api
- baseURL: https://api.domain.com.au
  baseurl_source: declared
  description: The Authorities API from Domain Group — 6 operation(s) for authorities.
  name: Domain Group Authorities API
  phrasing_intents:
  - id: Authorities_Create
    intent: Create an authority
    question: How do I create a new authority with its address, bedrooms and parking?
  - id: Authorities_GetById
    intent: Get an authority
    question: How do I look up an authority by its ID?
  - id: Authorities_UpdateById
    intent: Replace an authority's details
    question: How do I replace all the details of an authority at once?
  - id: Authorities_DownloadAttachments
    intent: Download an authority's attachments as a zip
    question: How do I download all files attached to an authority as a zip?
  - id: Authorities_UploadAttachment
    intent: Upload files to an authority
    question: How do I attach documents to an authority?
  - id: Authorities_UploadVendorAttachment
    intent: Upload files to a vendor in an authority
    question: How do I attach files to a specific vendor within an authority?
  - id: Authorities_Subscribe
    intent: Subscribe to an agency's authorities
    question: How do I subscribe to an agency so I get notified of its authorities?
  - id: Authorities_Unsubscribe
    intent: Unsubscribe from an agency's authorities
    question: How do I stop receiving notifications about an agency's authorities?
  phrasing_ops: 8
  slug: domain-group-authorities-api
- baseURL: https://api.domain.com.au
  baseurl_source: declared
  description: The CampaignReporting API from Domain Group — 3 operation(s) for campaignreporting.
  name: Domain Group Campaign Reporting API
  phrasing_intents:
  - id: Campaign_GetListingPerformance_Report
    intent: Get listing performance for a project
    question: How many views and inquiries did a new developer listing get?
  - id: Campaign_GetProjectPerformance_Report
    intent: Get project performance metrics
    question: What are the performance metrics for a new developer project?
  - id: Campaign_GetSocialPerformance_Report
    intent: Get social campaign performance
    question: How are my social media campaigns performing?
  phrasing_ops: 3
  slug: domain-group-campaignreporting-api
- baseURL: https://api.domain.com.au
  baseurl_source: declared
  description: The Dataset API from Domain Group — 1 operation(s) for dataset.
  name: Domain Group Dataset API
  phrasing_intents:
  - id: dataset_get
    intent: Get a value from a dataset
    question: How do I read a single value from a dataset by key?
  phrasing_ops: 1
  slug: domain-group-dataset-api
- baseURL: https://api.domain.com.au
  baseurl_source: declared
  description: The Demographics API from Domain Group — 1 operation(s) for demographics.
  name: Domain Group Demographics API
  phrasing_intents:
  - id: Demographics_Get_ByNamedSuburb
    intent: Get demographics for a suburb
    question: What is the median age and household income for a suburb?
  phrasing_ops: 1
  slug: domain-group-demographics-api
- baseURL: https://api.domain.com.au
  baseurl_source: declared
  description: The Disclaimers API from Domain Group — 2 operation(s) for disclaimers.
  name: Domain Group Disclaimers API
  phrasing_intents:
  - id: Disclaimers_Get
    intent: Get disclaimers by ID
    question: Can I fetch the text of several disclaimers at once by their IDs?
  - id: Disclaimers_GetByProduct
    intent: Get disclaimers for a product
    question: What disclaimers apply to a specific product like PropertyData or HomePriceGuide?
  phrasing_ops: 2
  slug: domain-group-disclaimers-api
- baseURL: https://api.domain.com.au
  baseurl_source: declared
  description: The Enquiries API from Domain Group — 2 operation(s) for enquiries.
  name: Domain Group Enquiries API
  phrasing_intents:
  - id: Enquiries_Search
    intent: Search enquiries sent to an agent or agency
    question: How do I find enquiries sent to a particular agent?
  - id: Enquiries_Post
    intent: Send an enquiry about a listing
    question: How do I send an enquiry about a property listing?
  - id: Enquiries_Get
    intent: Get a single enquiry
    question: What are the details of one enquiry?
  phrasing_ops: 3
  slug: domain-group-enquiries-api
- baseURL: https://api.domain.com.au
  baseurl_source: declared
  description: The Leadscope API from Domain Group — 2 operation(s) for leadscope.
  name: Domain Group Leadscope API
  phrasing_intents:
  - id: LeadScope_GetById
    intent: Download a participant's predictions
    question: Where can I download the predictions for a participant?
  - id: LeadMiner_GetById
    intent: Download a participant's LeadMiner predictions
    question: Can I download LeadMiner predictions for a participant?
  phrasing_ops: 2
  slug: domain-group-leadscope-api
- baseURL: https://api.domain.com.au
  baseurl_source: declared
  description: The Listings API from Domain Group — 19 operation(s) for listings.
  name: Domain Group Listings API
  phrasing_intents:
  - id: Listings_Get_v2
    intent: Look up several business listings by id
    question: Can I fetch a batch of business listings by their unique ids?
  - id: Listings_Get
    intent: Get a residential listing
    question: How do I see the details of one residential listing?
  - id: Listings_GetEnquiries
    intent: List enquiries received for a listing
    question: Which enquiries has a particular listing received?
  - id: Listings_GetListingStatistics
    intent: Get performance statistics for a listing
    question: How has a listing performed over a period?
  - id: Listings_UpsertBusinessListing
    intent: Create or update a business listing
    question: How do I list a commercial business for sale or rent?
  - id: Listings_DetailedBusinessSearch
    intent: Search business listings
    question: How do I find commercial businesses matching a keyword?
  - id: listings_upsertbusinessoffmarket
    intent: List a business as sold off-market
    question: How do I list a business that sold off-market?
  - id: listings_upsertcommerciallisting
    intent: Create a commercial listing
    question: How do I list a commercial property for sale or lease?
  phrasing_ops: 19
  slug: domain-group-listings-api
- baseURL: https://api.domain.com.au
  baseurl_source: declared
  description: The ListingSearch API from Domain Group — 2 operation(s) for listingsearch.
  name: Domain Group Listing Search API
  phrasing_intents:
  - id: Listings_ResidentialSearch
    intent: Search residential listings
    question: Which houses sold in a suburb last year?
  - id: Listings_DetailedSoldResidentialSearch
    intent: Search sold residential listings
    question: What did houses in a suburb actually sell for?
  phrasing_ops: 2
  slug: domain-group-listingsearch-api
- baseURL: https://api.domain.com.au
  baseurl_source: declared
  description: The Locations API from Domain Group — 1 operation(s) for locations.
  name: Domain Group Locations API
  phrasing_intents:
  - id: LocationProfiles_Get
    intent: Get a location profile
    question: How do I look up a property location by its domain location ID?
  phrasing_ops: 1
  slug: domain-group-locations-api
- baseURL: https://api.domain.com.au
  baseurl_source: declared
  description: The Me API from Domain Group — 3 operation(s) for me.
  name: Domain Group Me API
  phrasing_intents:
  - id: Me_Profile
    intent: Get my own profile
    question: What profile details are available for the user I'm authenticated as?
  - id: Me_GetMyAgencies
    intent: List agencies I'm associated with
    question: Which agencies is the current user associated with?
  - id: Me_GetMyProviders
    intent: List provider IDs I'm associated with
    question: Which provider IDs is the current user linked to?
  phrasing_ops: 3
  slug: domain-group-me-api
- baseURL: https://api.domain.com.au
  baseurl_source: declared
  description: The PreMarket API from Domain Group — 2 operation(s) for premarket.
  name: Domain Group Pre Market API
  phrasing_intents:
  - id: PreMarket_Post
    intent: Create or update a pre-portal listing
    question: How do I list a property for pre-portal sale?
  - id: PreMarket_Get
    intent: Get a pre-portal listing
    question: What are the details of a pre-portal listing?
  - id: PreMarket_Patch
    intent: Update a pre-portal listing
    question: Can I change the details of a pre-portal listing?
  phrasing_ops: 3
  slug: domain-group-premarket-api
- baseURL: https://api.domain.com.au
  baseurl_source: declared
  description: The Products API from Domain Group — 8 operation(s) for products.
  name: Domain Group Products API
  phrasing_intents:
  - id: LimitedInventory_Unreserve
    intent: Cancel a single limited inventory reservation
    question: How do I cancel one limited inventory reservation?
  - id: LimitedInventory_GetBatchAvailability
    intent: Check limited inventory availability for several products
    question: Is a batch of limited inventory products still available?
  - id: LimitedInventory_ReserveByBatch
    intent: Reserve limited inventory for several products
    question: Can I reserve limited inventory for a batch of products at once?
  - id: LimitedInventory_UnreserveByBatch
    intent: Cancel several limited inventory reservations
    question: How do I unreserve a batch of limited inventory items?
  - id: ListingPrice_QuoteByAgency
    intent: Get a listing price quote for an agency
    question: What is the listing price for a property in a suburb?
  - id: ListingPrice_QuoteBySuburbs
    intent: Get listing price quotes for several suburbs
    question: What would a listing price be in several suburbs at once?
  - id: Products_RateForNewListing
    intent: Get pricing for a hypothetical new listing
    question: What would a new listing cost before I publish it?
  - id: SocialBoost_RateForNewSocialBoost
    intent: Get pricing for a hypothetical new social boost
    question: What would a new social boost listing cost before I publish it?
  phrasing_ops: 8
  slug: domain-group-products-api
- baseURL: https://api.domain.com.au
  baseurl_source: declared
  description: The Projects API from Domain Group — 6 operation(s) for projects.
  name: Domain Group Projects API
  phrasing_intents:
  - id: Projects_Search
    intent: Search new development projects
    question: Which new development projects are available for a particular agency?
  - id: Projects_Get
    intent: Get details of a new development project
    question: What are the details of a specific new development project?
  - id: Projects_GetEnquiries
    intent: List enquiries received for a project
    question: Which enquiries have been received for a new development project?
  - id: Projects_GetChildListings
    intent: List listings for a project
    question: What listings are available for a new development project?
  - id: Projects_GetChildListingsStatistics
    intent: Get listing statistics for a project
    question: How are the listings for a project performing over time?
  - id: Projects_GetStatistics
    intent: Get project performance statistics
    question: What are the overall statistics for a new development project?
  phrasing_ops: 6
  slug: domain-group-projects-api
- baseURL: https://api.domain.com.au
  baseurl_source: declared
  description: The Properties API from Domain Group — 10 operation(s) for properties.
  name: Domain Group Properties API
  phrasing_intents:
  - id: Properties_Suggest
    intent: Suggest addresses from partial text
    question: Which addresses match what I've typed so far?
  - id: Properties_Get
    intent: Get a property by ID
    question: What details are stored for a property with a given ID?
  - id: listings_bypropertyid
    intent: List listings for a property
    question: What listings are currently on a property?
  - id: Properties_GetPriceEstimate
    intent: Estimate a property's sale price
    question: What is a property likely to sell for?
  - id: Properties_GetRentalEstimate
    intent: Estimate a property's rental price
    question: How much rent could a property command?
  - id: property_images_get
    intent: Get images for a property
    question: How do I see photos of a specific rental or sale property?
  - id: property_listing_history_get
    intent: List sale and rental listing history
    question: How has a property been listed for sale and rent over time?
  - id: property_sales_history_get
    intent: Get sale and rental activity history
    question: What sale and rental activity has a property had?
  phrasing_ops: 10
  slug: domain-group-properties-api
- baseURL: https://api.domain.com.au
  baseurl_source: declared
  description: The PropertyAvm API from Domain Group — 2 operation(s) for propertyavm.
  name: Domain Group Property Avm API
  phrasing_intents:
  - id: PropertyAvm_Get
    intent: Get an automated valuation for a property
    question: How do I get an automated valuation for a property?
  - id: PropertyAvm_ReportGet
    intent: Create a valuation PDF report
    question: Can I download a valuation report as a PDF?
  phrasing_ops: 2
  slug: domain-group-propertyavm-api
- baseURL: https://api.domain.com.au
  baseurl_source: declared
  description: The PropertyFeatures API from Domain Group — 1 operation(s) for propertyfeatures.
  name: Domain Group Property Features API
  phrasing_intents:
  - id: Property_Features
    intent: Get a property's features
    question: What features does a property have, like bedrooms and bathrooms?
  phrasing_ops: 1
  slug: domain-group-propertyfeatures-api
- baseURL: https://api.domain.com.au
  baseurl_source: declared
  description: The PropertyLike API from Domain Group — 1 operation(s) for propertylike.
  name: Domain Group Property Like API
  phrasing_intents:
  - id: PropertyLike_Comparables
    intent: Find comparable properties near a property
    question: How do I find similar sold properties near a given property?
  phrasing_ops: 1
  slug: domain-group-propertylike-api
- baseURL: https://api.domain.com.au
  baseurl_source: declared
  description: The PropertyRadar API from Domain Group — 7 operation(s) for propertyradar.
  name: Domain Group Property Radar API
  phrasing_intents:
  - id: PropertyRadar_CreatePortfolio
    intent: Create a Property Radar portfolio
    question: How do I create a Property Radar portfolio to group properties?
  - id: PropertyRadar_ViewPortfolio
    intent: List property and GNAF IDs in a portfolio
    question: Which property and GNAF IDs are in a Property Radar portfolio?
  - id: PropertyRadar_AddToPortfolio
    intent: Add properties to a Property Radar portfolio
    question: How do I add properties to a Property Radar portfolio by property ID?
  - id: PropertyRadar_DeletePortfolio
    intent: Delete a Property Radar portfolio
    question: How do I delete a Property Radar portfolio and all its properties?
  - id: PropertyRadar_ViewPortfolioFull
    intent: List portfolio properties with market status
    question: What is the market status and last listed price of each property in a portfolio?
  - id: PropertyRadar_viewPortfolioFullSingle
    intent: Get a property's market status in a portfolio
    question: Is this property in a portfolio still under offer?
  - id: PropertyRadar_viewPortfolioFullSingleByGnafId
    intent: Get one property's market status by GNAF ID
    question: Can I look up a property in a portfolio by its GNAF ID?
  - id: PropertyRadar_RemoveFromPortfolio
    intent: Remove properties from a Property Radar portfolio
    question: How do I remove properties from a Property Radar portfolio by property ID?
  phrasing_ops: 9
  slug: domain-group-propertyradar-api
- baseURL: https://api.domain.com.au
  baseurl_source: declared
  description: The PropertyZoningPerils API from Domain Group — 1 operation(s) for propertyzoningperils.
  name: Domain Group Property Zoning Perils API
  phrasing_intents:
  - id: Property_Zoning_Perils
    intent: Find perils for a property
    question: What perils apply to a property in a flood-prone area?
  phrasing_ops: 1
  slug: domain-group-propertyzoningperils-api
- baseURL: https://api.domain.com.au
  baseurl_source: declared
  description: The SalesResults API from Domain Group — 5 operation(s) for salesresults.
  name: Domain Group Sales Results API
  phrasing_intents:
  - id: SalesResults_Head
    intent: Get weekly sales results info
    question: What does the weekly sales results summary contain?
  - id: SalesResults_Get
    intent: Get the weekly sales results summary for a city
    question: What were the weekly sales results for a particular city?
  - id: SalesResults_Listings
    intent: Get the weekly sales results details for a city
    question: Which individual listings sold in a city this week?
  - id: SalesResults_SaturdayReport
    intent: Get the Saturday sales results report
    question: What does the Saturday sales results report cover?
  - id: SalesResults_WeeklyMediaReport
    intent: Get the weekly media sales results report
    question: What is in the weekly media sales results report?
  phrasing_ops: 5
  slug: domain-group-salesresults-api
- baseURL: https://api.domain.com.au
  baseurl_source: declared
  description: The Schools API from Domain Group — 2 operation(s) for schools.
  name: Domain Group Schools API
  phrasing_intents:
  - id: Schools_Get_ById
    intent: Get a school by its ID
    question: How do I look up the details of a school when I have its ID?
  - id: Schools_Search_ByLocation
    intent: Find schools near a location
    question: Which schools are near a given latitude and longitude?
  phrasing_ops: 2
  slug: domain-group-schools-api
- baseURL: https://api.domain.com.au
  baseurl_source: declared
  description: The Statistics API from Domain Group — 6 operation(s) for statistics.
  name: Domain Group Statistics API
  phrasing_intents:
  - id: Statistics_Post
    intent: Record a custom statistic event
    question: How do I log a custom statistic event with metadata?
  - id: SuburbHistorical_Get
    intent: Get historical suburb data
    question: What has happened in a suburb over the last five years?
  - id: SuburbPerformance_Get_ByNamedSuburb_WithoutPostcode
    intent: Get suburb performance by suburb name
    question: How is a suburb performing without a postcode?
  - id: SuburbPerformance_Get_ByNamedSuburb
    intent: Get suburb performance by suburb, postcode
    question: How has a suburb performed in a given postcode?
  - id: SuburbSummary_Get
    intent: Get a suburb summary
    question: What is the latest summary for a suburb?
  - id: SuburbPerformanceStatistics_Get
    intent: Get suburb performance by suburb ID
    question: How has a suburb performed over time by its suburb ID?
  phrasing_ops: 6
  slug: domain-group-statistics-api
- baseURL: https://api.domain.com.au
  baseurl_source: declared
  description: The Webhooks API from Domain Group — 2 operation(s) for webhooks.
  name: Domain Group Webhooks API
  phrasing_intents:
  - id: Webhooks_GetSubscription
    intent: Get a webhook subscription
    question: How do I see the details of a webhook subscription?
  - id: Webhooks_DeleteSubscription
    intent: Delete a webhook subscription
    question: How do I stop a webhook subscription?
  - id: Webhooks_ListSubscriptions
    intent: List subscriptions to a webhook
    question: Which subscriptions exist for a webhook?
  - id: Webhooks_CreateSubscription
    intent: Subscribe to webhook notifications
    question: How do I subscribe to notifications for a resource type?
  phrasing_ops: 4
  slug: domain-group-webhooks-api
- baseURL: https://api.domain.com.au
  baseurl_source: declared
  description: The Avm History API from Domain Group — 1 operation(s) for property valuation history (GET /v1/avmHistory/{propertyId}, "Retrieves valuation history for the property"). Present in the provider's publi
  name: Domain Group Avm History API
  phrasing_intents:
  - id: AvmHistory_Get
    intent: Get a property's valuation history
    question: How has a property's estimated value changed over time?
  phrasing_ops: 1
  slug: domain-group-avmhistory-api
- baseURL: https://api.domain.com.au
  baseurl_source: declared
  description: 'The Auction Collection API from Domain Group — 2 operation(s) for auction collection: the auction calling sheet of auctions without results yet (GET /v2/auctions/calling-sheet/{state}) and auction upd'
  name: Domain Group Auction Collection API
  phrasing_intents:
  - id: AuctionCollection_CallingSheet
    intent: Get the auction calling sheet for a state
    question: What auction results are still outstanding in a given state?
  - id: AuctionCollection_AuctionUpdate
    intent: Record an auction result
    question: How do I record that an auction was won or withdrawn?
  phrasing_ops: 2
  slug: domain-group-auctioncollection-api
- baseURL: https://api.domain.com.au
  baseurl_source: declared
  description: The Agent Search API from Domain Group — 1 operation(s) for agent search by location (POST /v2/agentsearch/agents/location, "Retrieves agents matching the specified location criteria"). Present in the
  name: Domain Group Agent Search API
  phrasing_intents:
  - id: agent_location_search
    intent: Find agents in a location
    question: Which real estate agents work in a particular suburb?
  phrasing_ops: 1
  slug: domain-group-agentsearch-api
- baseURL: https://api.domain.com.au
  baseurl_source: declared
  description: The Property Search API from Domain Group — 1 operation(s) for property search.
  name: Domain Group Property Search API
  phrasing_intents:
  - id: PropertySearch_ByRadius
    intent: Find properties within a radius of a location
    question: How do I find sold properties within a radius of a given address?
  phrasing_ops: 1
  slug: domain-group-property-search-api
artifact_total: 125
asyncapis:
- description: Event surface for the Domain Public API. Domain does not publish an AsyncAPI document; this one is generated by API Evangelist strictly from Domain's published webhook documentation at https://develop
  name: Domain Group Webhooks
  slug: domain-group-webhooks-asyncapi
- description: ''
  name: Domain Group Webhooks
  slug: domain-group-webhooks
collections:
- collection_type: open
  name: Domain Public API
  slug: open-domain-group-openapi-latest
- collection_type: open
  name: Domain Public API
  slug: open-domain-group-openapi-v1
- collection_type: open
  name: Domain Public API
  slug: open-domain-group-openapi-v2
common:
- group: operate
  href: https://artifacts.apis.io/domain-group/rate-limits/domain-group-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/domain-group-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/domain-group/rules/domain-group-rules.yml
  title: ''
  type: Spectral
  url: rules/domain-group-rules.yml
- group: design
  href: https://artifacts.apis.io/domain-group/json-ld/domain-group-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/domain-group-context.jsonld
- group: design
  href: https://artifacts.apis.io/domain-group/vocabulary/domain-group-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/domain-group-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/domain-group/asyncapi/domain-group-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/domain-group-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/domain-group/errors/domain-group-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/domain-group-error-codes.yml
- group: other
  href: https://artifacts.apis.io/domain-group/overlays/domain-group-addresslocators-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/domain-group-addresslocators-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/domain-group/hosts/domain-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/domain-group-hosts.yml
- group: other
  href: https://artifacts.apis.io/domain-group/vendors/domain-group-vendors.yml
  title: ''
  type: Vendors
  url: vendors/domain-group-vendors.yml
- group: other
  href: https://artifacts.apis.io/domain-group/capabilities/domain-group-capability-edges.yml
  title: Domain Group Business Capability Map
  type: CapabilityMap
  url: capabilities/domain-group-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/domain-group/agentic-access/domain-group-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/domain-group-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/domain-group/security/domain-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/domain-group-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/domain-group/scopes/domain-group-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/domain-group-scopes.yml
- group: auth
  href: https://artifacts.apis.io/domain-group/authentication/domain-group-authentication.yml
  title: ''
  type: Authentication
  url: authentication/domain-group-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.domain.com.au/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.domain.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.domain.com.au/docs/latest
- group: docs
  title: ''
  type: APIReference
  url: https://developer.domain.com.au/docs/latest/apis
- group: start
  title: ''
  type: SignUp
  url: https://developer.domain.com.au/docs/latest/getting-started/creating-first-project
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.domain.com.au/docs/latest/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://developer.domain.com.au/docs/latest/authentication
- group: docs
  title: ''
  type: OpenAPI
  url: https://developer.domain.com.au/static/latest/media/latest/openapi.json
- group: agent
  href: https://artifacts.apis.io/domain-group/well-known/domain-group-openid-configuration.json
  title: ''
  type: WellKnown
  url: well-known/domain-group-openid-configuration.json
- group: other
  title: ''
  type: OpenIDConnect
  url: https://auth.domain.com.au/v1/.well-known/openid-configuration
- group: operate
  title: ''
  type: RateLimits
  url: https://developer.domain.com.au/docs/latest/conventions/rate-limiting
- group: start
  title: ''
  type: Sandbox
  url: https://developer.domain.com.au/docs/latest/conventions/sandbox
- group: design
  title: ''
  type: Conventions
  url: https://developer.domain.com.au/docs/latest/conventions
- group: design
  title: ''
  type: Versioning
  url: https://developer.domain.com.au/docs/latest/conventions/versioning
- group: build
  title: ''
  type: Libraries
  url: https://developer.domain.com.au/docs/latest/libraries
- group: operate
  title: ''
  type: Support
  url: https://developer.domain.com.au/docs/latest/support
- group: operate
  title: ''
  type: SLA
  url: https://developer.domain.com.au/docs/latest/support/sla
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.domain.com.au/group/api-terms-and-conditions/
- group: other
  title: ''
  type: Policies
  url: https://developer.domain.com.au/docs/latest/support/policies
- group: other
  title: ''
  type: Troubleshooting
  url: https://developer.domain.com.au/docs/latest/troubleshooting
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/domain-group
- group: agent
  href: https://artifacts.apis.io/domain-group/well-known/domain-group-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/domain-group-well-known.yml
- group: agent
  href: https://artifacts.apis.io/domain-group/mcp/domain-group-mcp.yml
  title: API Evangelist enhancements for Domain Public API v2
  type: X-MCPServerCandidate
  url: mcp/domain-group-mcp.yml
- group: design
  href: https://artifacts.apis.io/domain-group/conformance/domain-group-conformance.yml
  title: ''
  type: Conformance
  url: conformance/domain-group-conformance.yml
- group: design
  href: https://artifacts.apis.io/domain-group/errors/domain-group-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/domain-group-problem-types.yml
- group: design
  href: https://artifacts.apis.io/domain-group/lifecycle/domain-group-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/domain-group-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.domain.com.au/docs/latest/conventions/versioning
- group: design
  href: https://artifacts.apis.io/domain-group/conventions/domain-group-conventions.yml
  title: ''
  type: Conventions
  url: conventions/domain-group-conventions.yml
- group: start
  href: https://artifacts.apis.io/domain-group/sandbox/domain-group-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/domain-group-sandbox.yml
- group: design
  href: https://artifacts.apis.io/domain-group/data-model/domain-group-data-model.yml
  title: ''
  type: DataModel
  url: data-model/domain-group-data-model.yml
- group: design
  href: https://artifacts.apis.io/domain-group/asyncapi/domain-group-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/domain-group-webhooks.yml
- group: docs
  href: https://artifacts.apis.io/domain-group/asyncapi/domain-group-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/domain-group-webhooks-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/domain-group/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  href: https://artifacts.apis.io/domain-group/openapi/_original/domain-group-openapi-latest.json
  title: ''
  type: OpenAPI
  url: openapi/_original/domain-group-openapi-latest.json
- group: docs
  href: https://artifacts.apis.io/domain-group/openapi/_original/domain-group-openapi-v1.json
  title: ''
  type: OpenAPI
  url: openapi/_original/domain-group-openapi-v1.json
- group: docs
  href: https://artifacts.apis.io/domain-group/openapi/_original/domain-group-openapi-v2.json
  title: ''
  type: OpenAPI
  url: openapi/_original/domain-group-openapi-v2.json
- group: agent
  href: https://artifacts.apis.io/domain-group/skills/domain-group-property-valuation.md
  title: Value an Australian property with Domain
  type: AgentSkill
  url: skills/domain-group-property-valuation.md
- group: agent
  href: https://artifacts.apis.io/domain-group/skills/domain-group-listing-search.md
  title: Search Domain listings and enquire on one
  type: AgentSkill
  url: skills/domain-group-listing-search.md
- group: agent
  href: https://artifacts.apis.io/domain-group/skills/domain-group-suburb-market-data.md
  title: Pull Australian suburb market data from Domain
  type: AgentSkill
  url: skills/domain-group-suburb-market-data.md
- group: agent
  href: https://artifacts.apis.io/domain-group/skills/domain-group-listing-management.md
  title: Upload and manage listings on Domain from a CRM
  type: AgentSkill
  url: skills/domain-group-listing-management.md
- group: agent
  href: https://artifacts.apis.io/domain-group/skills/domain-group-webhook-subscriptions.md
  title: Subscribe to Domain webhooks and process notifications
  type: AgentSkill
  url: skills/domain-group-webhook-subscriptions.md
- group: agent
  href: https://artifacts.apis.io/domain-group/well-known/domain-group-jwks.json
  title: JWKS
  type: WellKnown
  url: well-known/domain-group-jwks.json
- group: operate
  title: ''
  type: FAQ
  url: https://developer.domain.com.au/docs/latest/support/faq/
- group: operate
  title: ''
  type: Contact
  url: https://developer.domain.com.au/contact/
- group: start
  title: ''
  type: PortalOverview
  url: https://developer.domain.com.au/docs/latest/portal-overview/
- group: other
  title: Live API Browser
  type: APIExplorer
  url: https://developer.domain.com.au/docs/latest/live/
- group: commercial
  title: ''
  type: DeveloperTermsOfService
  url: https://developer.domain.com.au/docs/latest/support/terms/
- group: operate
  href: https://artifacts.apis.io/domain-group/deprecation/domain-group-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/domain-group-deprecation-policy.yml
created: '2026-07-26'
description: 'Domain Group (Domain Holdings Australia Ltd, trading as domain.com.au) is the second of Australia''s two national residential property portals, alongside REA Group''s realestate.com.au, and since 27 August 2025 has been a wholly owned subsidiary of CoStar Group. Headquartered in Sydney, Domain operates the domain.com.au consumer marketplace plus commercial, agent, and developer-project brands, and sits in the middle of the Australian value chain between selling and leasing agencies on one side and buyers, renters, banks, and PropTech builders on the other. Unlike most of the real estate sector, Domain runs a genuine, self-serve public developer portal at developer.domain.com.au: a developer signs up with GitHub, Google, or email, creates a project, and is immediately granted the "Agents & Listings" and "Properties & Locations" packages, with the remaining eleven packages - Address Suggestions, Campaign reporting, Listings Management, Price Estimation, Property Enrichment, Property
  Package, PropertyRadar, Rental AVM, Schools Data, and Webhooks - added per project and negotiated with an account manager. Domain publishes three machine-readable OpenAPI 3.0.4 documents (latest, v1, v2) directly from its Libraries page, backs them with an OpenID Connect discovery document at auth.domain.com.au, and serves everything from api.domain.com.au behind API-key or OAuth 2.0 (client credentials, authorization code, implicit) credentials. Write access is a different gate entirely: uploading or updating listings requires sandbox sign-off by email to api@domain.com.au and written permission from the principal agent of each agency, making listing management broker-authorised even though the read surface is self-serve. Domain carries no RESO Web API or RESO Data Dictionary certification, exposes no OData $metadata document and no Universal Property Identifier - RESO is a North American NAR-driven standard with no presence in the Australian portal duopoly - and it publishes no open,
  unlicensed dataset; all data is licensed under the Domain Group API Terms and Conditions.'
image: https://s.domainstatic.com.au/domain/144.png
json_schemas:
- name: Agencies.V1.Agent
  property_count: 30
  slug: domain-group-agencies-v1-agent
- name: Agencies.V2.Agency
  property_count: 16
  slug: domain-group-agencies-v2-agency
- name: Agencies.V2.AgencySummary
  property_count: 24
  slug: domain-group-agencies-v2-agency-summary
- name: Agencies.V2.AgentReviewLiteResponse
  property_count: 5
  slug: domain-group-agencies-v2-agent-review-lite-response
- name: Agencies.V2.AgentSearchPageResultContactStatsDto
  property_count: 4
  slug: domain-group-agencies-v2-agent-search-page-result-contact-stats-dto
- name: Agencies.V2.GetAgentsByLocationRequest
  property_count: 9
  slug: domain-group-agencies-v2-get-agents-by-location-request
- name: AuctionCollection.v1.CallingSheetResponse
  property_count: 13
  slug: domain-group-auction-collection-v1-calling-sheet-response
- name: AuctionCollection.v1.PutAuctionUpdateRequest
  property_count: 14
  slug: domain-group-auction-collection-v1-put-auction-update-request
- name: AuctionResults.v1.listingEventItem
  property_count: 20
  slug: domain-group-auction-results-v1-listing-event-item
- name: AuctionResults.v1.summaryResponse
  property_count: 9
  slug: domain-group-auction-results-v1-summary-response
- name: Authorities.v1.Attachments
  property_count: 3
  slug: domain-group-authorities-v1-attachments
- name: Authorities.v1.AuthorityRequest
  property_count: 50
  slug: domain-group-authorities-v1-authority-request
- name: Authorities.v1.AuthorityResponse
  property_count: 50
  slug: domain-group-authorities-v1-authority-response
- name: Authorities.v1.SubscriptionRequest
  property_count: 1
  slug: domain-group-authorities-v1-subscription-request
- name: Authorities.v1.SubscriptionResponse
  property_count: 1
  slug: domain-group-authorities-v1-subscription-response
- name: Authorities.v1.VendorAttachments
  property_count: 2
  slug: domain-group-authorities-v1-vendor-attachments
- name: AvmHistory.v1.Response
  property_count: 1
  slug: domain-group-avm-history-v1-response
- name: BookingV2Api.v1.GetListingPriceQuoteByAgencyResponse
  property_count: 7
  slug: domain-group-booking-v2-api-v1-get-listing-price-quote-by-agency-response
- name: BookingV2Api.v1.GetQuoteListingPriceBySuburbsRequest
  property_count: 9
  slug: domain-group-booking-v2-api-v1-get-quote-listing-price-by-suburbs-request
- name: BookingV2Api.v1.GetQuoteListingPriceBySuburbsResponse
  property_count: 5
  slug: domain-group-booking-v2-api-v1-get-quote-listing-price-by-suburbs-response
- name: Bookings.V2.RateForNewListingRequest
  property_count: 13
  slug: domain-group-bookings-v2-rate-for-new-listing-request
- name: Bookings.V2.RateForNewListing
  property_count: 6
  slug: domain-group-bookings-v2-rate-for-new-listing
- name: CampaignAPI.v1.ListingPerformanceDataResponse
  property_count: 1
  slug: domain-group-campaign-api-v1-listing-performance-data-response
- name: CampaignAPI.v1.ProjectPerformanceDataResponse
  property_count: 1
  slug: domain-group-campaign-api-v1-project-performance-data-response
- name: CampaignAPI.v1.SocialPerformanceDataResponse
  property_count: 5
  slug: domain-group-campaign-api-v1-social-performance-data-response
- name: DemographicsResponse
  property_count: 1
  slug: domain-group-demographics-response
- name: Domain.AgentSearch.v1.Model.AutoSuggestAgentResultDto
  property_count: 7
  slug: domain-group-domain-agent-search-v1-model-auto-suggest-agent-result-dto
- name: DomainAvm.PI.v1.PropertyPriceEstimate
  property_count: 7
  slug: domain-group-domain-avm-pi-v1-property-price-estimate
- name: DomainAvm.v1.AvmReportResponse
  property_count: 3
  slug: domain-group-domain-avm-v1-avm-report-response
- name: DomainAvm.v1.AvmResponse
  property_count: 19
  slug: domain-group-domain-avm-v1-avm-response
- name: Domain.EnquiryService.v1.Model.GroupEnquiryServiceModelsEnquiryResponse
  property_count: 4
  slug: domain-group-domain-enquiry-service-v1-model-group-enquiry-service-models-enquiry-response
- name: Domain.ListingAdminService.v1.Model.BusinessListing
  property_count: 22
  slug: domain-group-domain-listing-admin-service-v1-model-business-listing
- name: Domain.ListingAdminService.v1.Model.CommercialListing
  property_count: 31
  slug: domain-group-domain-listing-admin-service-v1-model-commercial-listing
- name: Domain.ListingAdminService.v1.Model.ResidentialListing
  property_count: 25
  slug: domain-group-domain-listing-admin-service-v1-model-residential-listing
- name: Domain.LocationProfilesService.v1.Model.Location
  property_count: 12
  slug: domain-group-domain-location-profiles-service-v1-model-location
- name: Domain.Public.Adapter.Web.Api.Models.v1.Enquiries.Enquiry
  property_count: 8
  slug: domain-group-domain-public-adapter-web-api-models-v1-enquiries-enquiry
- name: Enquiries.V1.EnquiryReport
  property_count: 10
  slug: domain-group-enquiries-v1-enquiry-report
- name: ListingAdmin.v2.CommercialListingV2
  property_count: 33
  slug: domain-group-listing-admin-v2-commercial-listing-v2
- name: ListingPerformance.v1.ProjectListingStatisticsReport
  property_count: 3
  slug: domain-group-listing-performance-v1-project-listing-statistics-report
- name: ListingPerformance.v1.ProjectStatisticsReport
  property_count: 2
  slug: domain-group-listing-performance-v1-project-statistics-report
- name: ListingPerformance.v1.Statistics
  property_count: 21
  slug: domain-group-listing-performance-v1-statistics
- name: Listings.V1.Listing
  property_count: 43
  slug: domain-group-listings-v1-listing
- name: Listings.V2.Listing
  property_count: 43
  slug: domain-group-listings-v2-listing
- name: Listings.V2.Project
  property_count: 45
  slug: domain-group-listings-v2-project
- name: Me.V1.AgencySummary
  property_count: 3
  slug: domain-group-me-v1-agency-summary
- name: Me.V1.MyDetails
  property_count: 4
  slug: domain-group-me-v1-my-details
- name: Me.V1.ProviderSummary
  property_count: 8
  slug: domain-group-me-v1-provider-summary
- name: PreMarket.v1.CreateOrUpdateListingResponse
  property_count: 1
  slug: domain-group-pre-market-v1-create-or-update-listing-response
- name: PreMarket.v1.ListingRequestJsonPatchDocument
  property_count: 2
  slug: domain-group-pre-market-v1-listing-request-json-patch-document
- name: PreMarket.v1.ListingRequest
  property_count: 24
  slug: domain-group-pre-market-v1-listing-request
- name: PreMarket.v1.ListingResponse
  property_count: 34
  slug: domain-group-pre-market-v1-listing-response
- name: PropertyActivityAPI.v1.PortfolioCreated
  property_count: 1
  slug: domain-group-property-activity-api-v1-portfolio-created
- name: PropertyActivityAPI.v1.PortfolioDetails
  property_count: 2
  slug: domain-group-property-activity-api-v1-portfolio-details
- name: PropertyActivityAPI.v1.PortfolioList
  property_count: 1
  slug: domain-group-property-activity-api-v1-portfolio-list
- name: Property.Enrichment.v2.PointRadiusGnafId
  property_count: 1
  slug: domain-group-property-enrichment-v2-point-radius-gnaf-id
- name: Property.Enrichment.v2.PointRadiusLatLon
  property_count: 2
  slug: domain-group-property-enrichment-v2-point-radius-lat-lon
- name: Property.Enrichment.v2.PointRadiusParams
  property_count: 14
  slug: domain-group-property-enrichment-v2-point-radius-params
- name: Property.Enrichment.v2.PointRadiusPropertyId
  property_count: 1
  slug: domain-group-property-enrichment-v2-point-radius-property-id
- name: Property.Enrichment.v2.PropertyAddress-v2
  property_count: 8
  slug: domain-group-property-enrichment-v2-property-address-v2
- name: Property.Enrichment.v2.PropertyFeatures
  property_count: 3
  slug: domain-group-property-enrichment-v2-property-features
- name: Property.Enrichment.v2.PropertyPerils
  property_count: 7
  slug: domain-group-property-enrichment-v2-property-perils
- name: Property.Enrichment.v2.PropertyResults
  property_count: 4
  slug: domain-group-property-enrichment-v2-property-results
- name: Property.Enrichment.v2.Property
  property_count: 46
  slug: domain-group-property-enrichment-v2-property
- name: Property.Enrichment.v2.SaleHistory
  property_count: 4
  slug: domain-group-property-enrichment-v2-sale-history
- name: Property.Enrichment.v2.SearchItemOutput
  property_count: 11
  slug: domain-group-property-enrichment-v2-search-item-output
- name: Schools.V2.School
  property_count: 11
  slug: domain-group-schools-v2-school
- name: Schools.V2.SchoolWithDistance
  property_count: 2
  slug: domain-group-schools-v2-school-with-distance
- name: SearchService.v2.DomainSearchContractsV2SearchResults
  property_count: 7
  slug: domain-group-search-service-v2-domain-search-contracts-v2-search-results
- name: SearchService.v2.DomainSearchWebApiV2ModelsSearchParameters
  property_count: 44
  slug: domain-group-search-service-v2-domain-search-web-api-v2-models-search-parameters
- name: SearchService.v2.DomainSearchWebApiV2ModelsSoldSearchParameters
  property_count: 46
  slug: domain-group-search-service-v2-domain-search-web-api-v2-models-sold-search-parameters
- name: SocialBoost.v1.RateForNewSocialBoostRequestModel
  property_count: 13
  slug: domain-group-social-boost-v1-rate-for-new-social-boost-request-model
- name: SuburbPerformance
  property_count: 2
  slug: domain-group-suburb-performance
- name: SuburbSummaryAndHistorical
  property_count: 2
  slug: domain-group-suburb-summary-and-historical
- name: TypeAhead.v2.PropertiesSuggest
  property_count: 0
  slug: domain-group-type-ahead-v2-properties-suggest
- name: Webhooks.v1.AddSubscriptionRequest
  property_count: 3
  slug: domain-group-webhooks-v1-add-subscription-request
- name: Webhooks.v1.WebhookSubscription
  property_count: 12
  slug: domain-group-webhooks-v1-webhook-subscription
jsonld:
- class_count: 120
  name: Domain Group Context
  property_count: 494
  slug: domain-group-context
layout: provider
modified: '2026-10-21'
name: Domain Group
nav: Providers
network: true
overview: 'Domain Group publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Address Locators API, Agencies API, Agents API, and 28 more. Tagged areas include Real Estate, Australia, Property Listings, Property Data, and Valuation.


  The Domain Group catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Domain Group''s developer surface includes authentication, documentation, API reference, signup flow, getting-started guide, sandbox, support, and 55 more developer resources.'
plans:
- name: Domain Group Plans Pricing
  plan_count: 0
  slug: domain-group-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 3
  name: Domain Group Rate Limits
  slug: domain-group-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Domain Group API Rules
  rule_count: 14
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 3
  slug: domain-group-rules
scopes:
- name: Domain Group Scopes
  scope_count: 25
  slug: domain-group-scopes
  summary_line: 25 scopes · clientCredentials/authorizationCode
score:
  band: strong
  composite: 58.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 54.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.75
  coverage:
    artifact_dirs: 39
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 74.8
    developer_ergonomics: 62.2
    discoverability: 71.4
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 58.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 90.3
      total: 31
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/domain-group/domain-group-2026-07-27T125337.png
security:
- kind: authentication
  name: Domain Group Authentication
  slug: domain-group-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Domain Group Domain Security
  slug: domain-group-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: domain-group-listing-management
  slug: domain-group-listing-management
  url: https://artifacts.apis.io/domain-group/skills/domain-group-listing-management.md
- name: domain-group-listing-search
  slug: domain-group-listing-search
  url: https://artifacts.apis.io/domain-group/skills/domain-group-listing-search.md
- name: domain-group-property-valuation
  slug: domain-group-property-valuation
  url: https://artifacts.apis.io/domain-group/skills/domain-group-property-valuation.md
- name: domain-group-suburb-market-data
  slug: domain-group-suburb-market-data
  url: https://artifacts.apis.io/domain-group/skills/domain-group-suburb-market-data.md
- name: domain-group-webhook-subscriptions
  slug: domain-group-webhook-subscriptions
  url: https://artifacts.apis.io/domain-group/skills/domain-group-webhook-subscriptions.md
slug: domain-group
tags:
- Real Estate
- Australia
- Property Listings
- Property Data
- Valuation
- AVM
- Rentals
- Listing Management
- PropTech
- Portal Marketplace
website: https://www.domain.com.au/
---
