---
access_model:
  confidence: high
  label: Partner-gated, commercial agreement required; public mock servers
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://developer.proptrack.com.au/docs/apis/api-trials
  - https://developer.proptrack.com.au/docs/apis/how-to-authenticate
  - plans/rea-group-plans.yml
  - sandbox/rea-group-sandbox.yml
  trial: true
  try_now: true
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
    dynamic_client_registration: true
    error_semantics: documented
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: REA Group Agentic Access
  operation_count: 32
  slug: rea-group-agentic-access
  summary_line: 32 operations · 5 acting
api_count: 9
apis:
- description: REA Group's REAXML listing feed - the long-standing industry-standard XML property schema used by Australian agency CRMs to publish residential and commercial for-sale and for-rent listings onto reale
  name: realestate.com.au Listing Feed (REAXML)
  slug: realestate-listing-feed-reaxml
- description: The realestate.com.au Partner Portal is REA Group's integration surface for agencies and their software / CRM providers - covering partner onboarding, API credential management (Client ID + API secret
  name: realestate.com.au Partner Portal
  slug: realestate-partner-portal
- baseURL: https://data.proptrack.com
  baseurl_source: declared
  description: Property Attributes
  name: REA Group Attributes API
  phrasing_intents:
  - id: properties-attributes
    intent: Get a property's attributes and features
    question: What are the features and attributes of a property?
  phrasing_ops: 1
  slug: rea-group-attributes-api
- baseURL: https://data.proptrack.com
  baseurl_source: declared
  description: The Auction Results API from REA Group — 1 operation(s) for auction results.
  name: REA Group Auction Results API
  phrasing_intents:
  - id: get-api-v2-market-auctions
    intent: Get auction results for a suburb or state
    question: What auction clearance rates and prices did a suburb achieve over the last quarter?
  phrasing_ops: 1
  slug: rea-group-auction-results-api
- baseURL: https://data.proptrack.com
  baseurl_source: declared
  description: AVM
  name: REA Group AVM API
  phrasing_intents:
  - id: v1-properties-valuation-sale
    intent: Estimate a property's sale price by address
    question: How do I get a PropTrack sale AVM estimate for a property from its address?
  - id: avm-propertyId
    intent: Estimate a property's sale price by propertyId
    question: Can I get a sale price estimate for a property I already have a propertyId for?
  - id: avm-propertyId-enquiry
    intent: Estimate a property's rental price by propertyId
    question: How do I get a rental price estimate for a property from its propertyId?
  - id: v1-properties-valuation-sale-plus
    intent: Estimate a property's sale price with rental insights
    question: Can I get a sale AVM that also includes rental insights from an address?
  - id: avm-propertyId-plus
    intent: Estimate a property's sale price with rental insights
    question: Can I get a sale AVM with rental insights for a property I already have a propertyId for?
  - id: v1-properties-valuation-sale-pro
    intent: Estimate a property's sale price with hazards insights
    question: Can I get a sale AVM that also includes environmental hazards insights from an address?
  - id: avm-propertyId-pro
    intent: Get an AVM Pro sale valuation by propertyId
    question: What goes into the AVM Pro price estimate for a property, such as attributes, rental yield and hazards?
  phrasing_ops: 7
  slug: rea-group-avm-api
- baseURL: https://data.proptrack.com
  baseurl_source: declared
  description: The AVM Report API from REA Group — 1 operation(s) for avm report.
  name: REA Group AVM Report API
  phrasing_intents:
  - id: reports-valuations-pdf
    intent: Download a valuation report PDF
    question: Can I download the valuation report for a sale or rent AVM request?
  phrasing_ops: 1
  slug: rea-group-avm-report-api
- baseURL: https://data.proptrack.com
  baseurl_source: declared
  description: The Demographics API from REA Group — 1 operation(s) for demographics.
  name: REA Group Demographics API
  phrasing_intents:
  - id: /api/v2/market/demographics
    intent: Get census demographics for a suburb or region
    question: What are the demographics of a suburb, like age and household makeup, from the latest census?
  phrasing_ops: 1
  slug: rea-group-demographics-api
- baseURL: https://data.proptrack.com
  baseurl_source: declared
  description: The Disclaimers API from REA Group — 1 operation(s) for disclaimers.
  name: REA Group Disclaimers API
  phrasing_intents:
  - id: get-api-v1-disclaimers
    intent: Get data source disclaimers
    question: Where do I get the disclaimer text for PropTrack data?
  phrasing_ops: 1
  slug: rea-group-disclaimers-api
- baseURL: https://data.proptrack.com
  baseurl_source: declared
  description: The Listing by listingId API from REA Group — 1 operation(s) for listing by listingid.
  name: REA Group Listing by listingId API
  phrasing_intents:
  - id: listings
    intent: Get a listing by ID
    question: How do I look up a property listing by its ID?
  phrasing_ops: 1
  slug: rea-group-listing-by-listingid-api
- baseURL: https://data.proptrack.com
  baseurl_source: declared
  description: Property Listings
  name: REA Group Listings API
  phrasing_intents:
  - id: listings
    intent: List a property's current and past listings
    question: What has a property been listed for over time?
  phrasing_ops: 1
  slug: rea-group-listings-api
- baseURL: https://data.proptrack.com
  baseurl_source: declared
  description: The Match API from REA Group — 1 operation(s) for match.
  name: REA Group Match API
  phrasing_intents:
  - id: address.match
    intent: Match an address to PropTrack's master file
    question: How do I find the master PropTrack record for an address?
  phrasing_ops: 1
  slug: rea-group-match-api
- baseURL: https://data.proptrack.com
  baseurl_source: declared
  description: Property Planning Overlays
  name: REA Group Planning API
  phrasing_intents:
  - id: get-api-v2-properties-planning
    intent: Get a property's zoning and permitted use
    question: What zoning is a property zoned for?
  phrasing_ops: 1
  slug: rea-group-planning-api
- baseURL: https://data.proptrack.com
  baseurl_source: declared
  description: The Point & Radius Search API from REA Group — 2 operation(s) for point & radius search.
  name: REA Group Point & Radius Search API
  phrasing_intents:
  - id: listings-point-and-radius-search
    intent: Find listings within a radius of a point
    question: Can I find current and sold listings within a radius of a property?
  - id: get-transactions-propertyId
    intent: Find sold transactions near a property
    question: Which sold transactions happened near a property?
  phrasing_ops: 2
  slug: rea-group-point-radius-search-api
- baseURL: https://data.proptrack.com
  baseurl_source: declared
  description: The Property Report API from REA Group — 1 operation(s) for property report.
  name: REA Group Property Report API
  phrasing_intents:
  - id: reports-property-report
    intent: Generate a property report for a property
    question: How do I generate a property report for a property?
  phrasing_ops: 1
  slug: rea-group-property-report-api
- baseURL: https://data.proptrack.com
  baseurl_source: declared
  description: The Rent History API from REA Group — 1 operation(s) for rent history.
  name: REA Group Rent History API
  phrasing_intents:
  - id: market.rent-history
    intent: Get historic rent transaction statistics for a suburb
    question: What was the median rent in a suburb over the last year?
  phrasing_ops: 1
  slug: rea-group-rent-history-api
- baseURL: https://data.proptrack.com
  baseurl_source: declared
  description: The Sale History API from REA Group — 1 operation(s) for sale history.
  name: REA Group Sale History API
  phrasing_intents:
  - id: market.sale-history
    intent: Get historic sale transaction statistics for a suburb
    question: What is the median sale price for houses in a suburb over the last year?
  phrasing_ops: 1
  slug: rea-group-sale-history-api
- baseURL: https://data.proptrack.com
  baseurl_source: declared
  description: The Schools API from REA Group — 1 operation(s) for schools.
  name: REA Group Schools API
  phrasing_intents:
  - id: get-api-v2-properties-propertyId-nearby-education-facilities
    intent: Find schools near a property
    question: Which schools are zoned for a property and which are nearby?
  phrasing_ops: 1
  slug: rea-group-schools-api
- baseURL: https://data.proptrack.com
  baseurl_source: declared
  description: Property Search
  name: REA Group Search API
  phrasing_intents:
  - id: get-api-v2-properties-summaries-search
    intent: Search residential properties by suburb or postcode
    question: How do I find houses for sale in a suburb by postcode?
  - id: get-api-v2-properties-geopoints-pins
    intent: Get property pin locations on a map
    question: How do I get the lat/long pins of houses for sale in a suburb?
  phrasing_ops: 2
  slug: rea-group-search-api
- baseURL: https://data.proptrack.com
  baseurl_source: declared
  description: The Suburb & Postcode Search API from REA Group — 2 operation(s) for suburb & postcode search.
  name: REA Group Suburb & Postcode Search API
  phrasing_intents:
  - id: get-api-v2-listings-search-suburb-and-postcode
    intent: Search current and historic listings in a suburb
    question: How many current and sold listings are there in a suburb?
  - id: get-transactions-propertyId-suburb
    intent: Search sold property transactions in a suburb
    question: What properties sold in a suburb last year?
  phrasing_ops: 2
  slug: rea-group-suburb-postcode-search-api
- baseURL: https://data.proptrack.com
  baseurl_source: declared
  description: The Suggest API from REA Group — 1 operation(s) for suggest.
  name: REA Group Suggest API
  phrasing_intents:
  - id: address.suggest
    intent: Suggest matching addresses for a search
    question: How do I get address suggestions for a partial street name?
  phrasing_ops: 1
  slug: rea-group-suggest-api
- baseURL: https://data.proptrack.com
  baseurl_source: declared
  description: Property Summary
  name: REA Group Summary API
  phrasing_intents:
  - id: get-v2-summary
    intent: Get a property summary
    question: What is the current market status of a property?
  phrasing_ops: 1
  slug: rea-group-summary-api
- baseURL: https://data.proptrack.com
  baseurl_source: declared
  description: The Supply & Demand API from REA Group — 1 operation(s) for supply & demand.
  name: REA Group Supply & Demand API
  phrasing_intents:
  - id: market.supply-and-demand
    intent: Get supply and demand for a suburb
    question: Is there a shortage of houses for sale in a suburb compared with demand?
  phrasing_ops: 1
  slug: rea-group-supply-demand-api
- baseURL: https://data.proptrack.com
  baseurl_source: declared
  description: Property Tenure Type History
  name: REA Group Tenure Type API
  phrasing_intents:
  - id: get-api-v2-properties-tenure
    intent: Get a property's tenure type history
    question: Has this property been owner-occupied or rented over time?
  phrasing_ops: 1
  slug: rea-group-tenure-type-api
- baseURL: https://data.proptrack.com
  baseurl_source: declared
  description: Property Transactions
  name: REA Group Transactions API
  phrasing_intents:
  - id: transactions
    intent: List sold transactions for a property
    question: What did a property sell for and when?
  phrasing_ops: 1
  slug: rea-group-transactions-api
- baseURL: https://reaxml.realestate.com.au
  baseurl_source: declared
  description: The Oauth2 API from REA Group — 1 operation(s) for oauth2.
  name: REA Group Oauth2 API
  phrasing_intents:
  - id: auth-token
    intent: Get an OAuth 2.0 access token
    question: How do I get an access token before calling the REA Group API?
  phrasing_ops: 1
  slug: rea-group-oauth2-api
artifact_total: 45
collections:
- collection_type: open
  name: Address API
  slug: open-rea-group-address
- collection_type: open
  name: Coming Soon
  slug: open-rea-group-coming-soon
- collection_type: open
  name: Disclaimers API
  slug: open-rea-group-disclaimers
- collection_type: open
  name: Listings API
  slug: open-rea-group-listings
- collection_type: open
  name: Market
  slug: open-rea-group-market
- collection_type: open
  name: OAuth 2.0
  slug: open-rea-group-oauth
- collection_type: open
  name: Properties API
  slug: open-rea-group-properties
- collection_type: open
  name: Reports
  slug: open-rea-group-reports
- collection_type: open
  name: Transactions
  slug: open-rea-group-transactions
common:
- group: commercial
  href: https://artifacts.apis.io/rea-group/finops/rea-group-finops.yml
  title: ''
  type: FinOps
  url: finops/rea-group-finops.yml
- group: design
  href: https://artifacts.apis.io/rea-group/rules/rea-group-rules.yml
  title: ''
  type: Spectral
  url: rules/rea-group-rules.yml
- group: design
  href: https://artifacts.apis.io/rea-group/vocabulary/rea-group-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rea-group-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rea-group/errors/rea-group-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rea-group-problem-types.yml
- group: other
  href: https://artifacts.apis.io/rea-group/hosts/rea-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rea-group-hosts.yml
- group: other
  href: https://artifacts.apis.io/rea-group/vendors/rea-group-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rea-group-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.rea-group.com/about-us/our-people-and-story/leadership/
- group: commercial
  title: ''
  type: Pricing
  url: https://developer.proptrack.com.au/docs/apis/api-trials
- group: other
  href: https://artifacts.apis.io/rea-group/capabilities/rea-group-capability-edges.yml
  title: REA Group Business Capability Map
  type: CapabilityMap
  url: capabilities/rea-group-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.rea-group.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.proptrack.com.au/docs/apis/home
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.proptrack.com.au/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.proptrack.com.au/docs/apis/guide
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.proptrack.com.au/docs/apis/how-to-authenticate
- group: start
  title: ''
  type: PartnerPortal
  url: https://partner.realestate.com.au/
- group: docs
  title: ''
  type: Schema
  url: https://reaxml.realestate.com.au/propertyList.dtd
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/realestate-com-au
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rea-group/
- group: other
  title: ''
  type: X
  url: https://twitter.com/REA_Group
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCfLcFXAN3pjad2aCzUNhUaA
- group: company
  title: ''
  type: Blog
  url: https://www.rea-group.com/about-us/news-and-insights/
- group: operate
  title: ''
  type: Support
  url: https://www.proptrack.com.au/support/contact-support/
- group: operate
  title: ''
  type: FAQ
  url: https://developer.proptrack.com.au/docs/apis/faqs
- group: start
  title: ''
  type: SignUp
  url: https://www.proptrack.com.au/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rea-group.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.proptrack.com.au/docs/apis/terms-of-use
- group: auth
  href: https://artifacts.apis.io/rea-group/authentication/rea-group-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rea-group-authentication.yml
- group: design
  href: https://artifacts.apis.io/rea-group/conventions/rea-group-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rea-group-conventions.yml
- group: design
  title: ''
  type: Pagination
  url: https://developer.proptrack.com.au/docs/apis/pagination
- group: operate
  href: https://artifacts.apis.io/rea-group/rate-limits/rea-group-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rea-group-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/rea-group/errors/rea-group-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/rea-group-error-codes.yml
- group: build
  href: https://artifacts.apis.io/rea-group/examples/rea-group-examples.yml
  title: ''
  type: Examples
  url: examples/rea-group-examples.yml
- group: design
  href: https://artifacts.apis.io/rea-group/data-model/rea-group-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rea-group-data-model.yml
- group: start
  href: https://artifacts.apis.io/rea-group/sandbox/rea-group-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/rea-group-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/rea-group/plans/rea-group-plans.yml
  title: ''
  type: Plans
  url: plans/rea-group-plans.yml
- group: agent
  href: https://artifacts.apis.io/rea-group/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/rea-group/agentic-access/rea-group-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rea-group-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/rea-group/overlays/rea-group-security-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rea-group-security-overlay.yaml
- group: design
  href: https://artifacts.apis.io/rea-group/conformance/rea-group-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rea-group-conformance.yml
- group: design
  href: https://artifacts.apis.io/rea-group/lifecycle/rea-group-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rea-group-lifecycle.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://developer.proptrack.com.au/docs/apis/coming-soon
- group: agent
  href: https://artifacts.apis.io/rea-group/well-known/rea-group-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rea-group-well-known.yml
- group: auth
  href: https://artifacts.apis.io/rea-group/security/rea-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rea-group-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rea-group/security/rea-group-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rea-group-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.rea-group.com/security
- group: commercial
  href: https://artifacts.apis.io/rea-group/terms/rea-group-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rea-group-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rea-group/eligibility/rea-group-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rea-group-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rea-group/ai-preferences/rea-group-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rea-group-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rea-group/data-license/rea-group-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rea-group-data-license.yml
created: '2026-07-20'
description: REA Group Limited is an ASX-listed (ASX:REA) digital real estate advertising business headquartered in Melbourne, Australia and majority-owned by News Corp. It operates realestate.com.au and realcommercial.com.au, the property data and analytics brand PropTrack, the Mortgage Choice broking network, and REA India (Housing.com, PropTiger, and Makaan). REA Group's public developer surface is delivered through PropTrack, whose developer portal publishes nine OpenAPI 3.1 documents covering 32 operations - OAuth token issuance, address matching and suggestion, property summary, attributes, planning, tenure, listings and transactions, automated valuations (AVM Sale, Rent, Plus and Pro), PDF valuation and property reports, suburb-level market history, supply and demand, auction results and demographics, plus a Disclaimers API that serves the attribution text PropTrack contractually requires alongside its data. Every service also publishes a live, unauthenticated Stoplight mock server,
  so the contract can be exercised before a commercial agreement is signed. The APIs are documented publicly but are partner-gated - access requires a commercial agreement arranged through an Account Manager, and calls are authenticated with OAuth 2.0 client credentials exchanged for a one-hour JWT bearer token at data.proptrack.com. Alongside PropTrack, REA Group runs the realestate.com.au Partner Portal (partner.realestate.com.au), the integration surface for real estate agencies and their CRM / software providers to publish for-sale and for-rent listings onto realestate.com.au and realcommercial.com.au and to receive buyer and renter enquiries. Listing distribution uses REAXML, REA's long-standing industry-standard XML property feed (schema published at reaxml.realestate.com.au), which the majority of Australian agency CRMs implement, with partner onboarding, API credentials (Client ID + secret) and enquiry delivery managed through the partner portal.
finops:
- has_sources: true
  method: derived
  name: REA Group Finops
  primary_unit: ''
  service_category: ''
  slug: rea-group-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rea-group.png
layout: provider
modified: '2026-07-27'
name: REA Group
nav: Providers
network: true
overview: 'REA Group publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Attributes API, Auction Results API, AVM API, and 22 more. Tagged areas include Real Estate, Property Data, Valuation, AVM, and Market Insights.


  The REA Group catalog on APIs.io includes 1 Spectral governance ruleset.


  REA Group''s developer surface includes pricing, documentation, API reference, getting-started guide, YouTube channel, engineering blog, support, and 42 more developer resources.'
plans:
- name: REA Group Plans
  plan_count: 0
  slug: rea-group-plans
random_paper: 34
rate_limits:
- limit_count: 16
  name: REA Group Rate Limits
  slug: rea-group-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: REA Group API Rules
  rule_count: 53
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 13
  slug: rea-group-rules
score:
  band: developing
  composite: 53.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.85
  coverage:
    artifact_dirs: 40
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 58.8
    developer_ergonomics: 61.0
    discoverability: 80.4
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 53.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rea-group/rea-group-2026-07-27T125400.png
security:
- kind: authentication
  name: REA Group Authentication
  slug: rea-group-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: REA Group Domain Security
  slug: rea-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: REA Group Vulnerability Disclosure
  slug: rea-group-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: Order a PropTrack AVM valuation and retrieve the report
  slug: rea-group-order-avm-valuation
  url: https://artifacts.apis.io/rea-group/skills/rea-group-order-avm-valuation.md
- name: Resolve an Australian address to a PropTrack property profile
  slug: rea-group-resolve-address-to-property
  url: https://artifacts.apis.io/rea-group/skills/rea-group-resolve-address-to-property.md
- name: Search PropTrack listings, sold transactions and suburb market trends
  slug: rea-group-search-listings-and-market
  url: https://artifacts.apis.io/rea-group/skills/rea-group-search-listings-and-market.md
slug: rea-group
tags:
- Real Estate
- Property Data
- Valuation
- AVM
- Market Insights
- Listings
- Transaction
- Address Matching
- REAXML
- Partner Portal
- PropTech
- Australia
website: https://www.rea-group.com/
---
