---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: propraven-com Agentic Access
  operation_count: 92
  slug: propraven-com-agentic-access
  summary_line: 92 operations · 7 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://propraven.com
  baseurl_source: declared
  description: Account-scoped usage, quota, and key-level reporting.
  name: propraven-com Account API
  phrasing_intents:
  - id: getAccountUsage
    intent: Check API usage and quota
    question: How many API calls and lookups have I used this period?
  phrasing_ops: 1
  slug: propraven-com-account-api
- baseURL: https://propraven.com
  baseurl_source: declared
  description: Data coverage statistics.
  name: propraven-com Coverage API
  phrasing_intents:
  - id: getCoverage
    intent: Get parcel coverage statistics
    question: What percentage of parcels are covered in a given state?
  - id: getFreshness
    intent: Check how fresh the parcel snapshot is
    question: When was the national parcel snapshot last updated?
  - id: getFreshnessDatasets
    intent: Check per-dataset parcel freshness
    question: How fresh is each dataset in the parcel snapshot?
  - id: getCoverageMap
    intent: Get the parcel coverage map
    question: Can I get a compact map of parcel coverage by county?
  phrasing_ops: 4
  slug: propraven-com-coverage-api
- baseURL: https://propraven.com
  baseurl_source: declared
  description: The Credits API from propraven-com — 2 operation(s) for credits.
  name: propraven-com Credits API
  phrasing_intents:
  - id: fundCredits
    intent: Fund a prepaid credit balance over x402
    question: How do I pay USDC into my prepaid credit balance?
  - id: creditBalance
    intent: Read a prepaid credit balance and ledger
    question: How many credits are left on my prepaid balance?
  phrasing_ops: 2
  slug: propraven-com-credits-api
- baseURL: https://propraven.com
  baseurl_source: declared
  description: 'Deal sourcing: absentee owners, property flips.'
  name: propraven-com Deals API
  phrasing_intents:
  - id: getAbsenteeOwners
    intent: Find absentee owners
    question: Who owns parcels in a given county but lives out of state?
  - id: getFlips
    intent: Find recently flipped properties
    question: Which homes sold recently in a county and flipped again?
  - id: searchContractors
    intent: Search contractors by permit activity
    question: Which contractors have the most building permits in a state?
  - id: searchEntityOwnedParcels
    intent: Find parcels owned by legal entities
    question: Which properties are owned by LLCs, corporations or trusts?
  - id: getHighLandRatioParcels
    intent: Find parcels with high land-to-improvement ratio
    question: Which properties have land value much higher than improvements?
  - id: searchLenders
    intent: Search lender profiles
    question: Which lenders have made the most mortgages in a state?
  - id: getLongHoldParcels
    intent: Find long-held parcels
    question: Which properties have been held for 10 years or more?
  - id: getDealMarketSummary
    intent: Get county-quarter transaction summaries
    question: How many homes sold in a county last quarter?
  phrasing_ops: 9
  slug: propraven-com-deals-api
- baseURL: https://propraven.com
  baseurl_source: declared
  description: Bulk delivery metadata (Cloudflare R2, Databricks Delta Sharing). Signed-in session only; an anonymous call gets 401.
  name: propraven-com Distribution API
  phrasing_intents:
  - id: getR2DeliveryInfo
    intent: Get R2 delivery credentials
    question: Where do I get the R2 bucket and prefixes for my data delivery?
  - id: getDatabricksShareInfo
    intent: Get Delta Sharing channel status
    question: Is my Delta Sharing channel configured and paused?
  phrasing_ops: 2
  slug: propraven-com-distribution-api
- baseURL: https://propraven.com
  baseurl_source: declared
  description: 'Lead feeds: buyable qualified target lists, priced per lead, with a free masked preview. Paid via x402 or a paid subscription.'
  name: propraven-com Leads API
  phrasing_intents:
  - id: findLeads
    intent: Buy leads for a SIGNAL in a state
    question: How do I buy leads for absentee owners in California?
  - id: exportListMailMerge
    intent: Export a cohort as a mail-merge CSV
    question: How do I export my saved parcel list as a CSV for mail merging?
  - id: listCohorts
    intent: List my saved parcel lists
    question: Which saved parcel lists have I built in the app?
  phrasing_ops: 3
  slug: propraven-com-leads-api
- baseURL: https://propraven.com
  baseurl_source: declared
  description: County-level market statistics and trends.
  name: propraven-com Market API
  phrasing_intents:
  - id: getCountyMarketStats
    intent: Get county real estate market stats
    question: How many sales happened in each county last quarter?
  - id: getMarketTrends
    intent: Get quarterly market trends for a county or state
    question: How have home prices trended quarter by quarter in a state?
  - id: getCountyDetail
    intent: Get a full profile for one county
    question: What are the quarterly sale counts, median prices and days on market for a county?
  - id: getMarketFlips
    intent: Summarize flip activity by county
    question: Which counties have the most house flips and highest average ROI?
  - id: getMarketSnapshot
    intent: Get a market snapshot for a geography
    question: What is the housing, lending and hazard context for a ZIP code?
  - id: getPropertyZillowContext
    intent: Get Zillow context for a property
    question: What does Zillow say about a property's value and market context?
  - id: getZillowTimeseries
    intent: Get a Zillow monthly time series for a region
    question: Can I pull a monthly house price series for a metro area?
  - id: compareZillowMarkets
    intent: Compare Zillow markets at one period
    question: How do two metro areas compare on a single Zillow metric for one month?
  phrasing_ops: 9
  slug: propraven-com-market-api
- baseURL: https://propraven.com
  baseurl_source: declared
  description: Owner search, profiles, and portfolios.
  name: propraven-com Owners API
  phrasing_intents:
  - id: searchOwners
    intent: Search property owners by name
    question: How do I find property owners whose name matches a search term?
  - id: getOwnerProfile
    intent: Get a property owner's profile
    question: What is the property count and total assessed value of a specific owner?
  - id: getOwnerProperties
    intent: List properties owned by a person or entity
    question: Which properties does a specific owner hold?
  - id: getOwnerPortfolio
    intent: Summarize an owner's property portfolio
    question: What does a property owner's portfolio look like in total?
  - id: buyOwnerReport
    intent: Buy a paid intelligence report for an owner
    question: How do I get a full intelligence report on a property owner?
  - id: getOwnerTransactions
    intent: List deed transactions for an owner
    question: What are the most recent deed transactions for a property owner?
  - id: getOwnerCard
    intent: Get the owner of record and mailing contact
    question: Who is the owner of record for a parcel and how do I mail them?
  - id: getOwnerPierce
    intent: Pierce an owning entity to find who controls it
    question: Who is behind a property-owning entity and what else do they control?
  phrasing_ops: 9
  slug: propraven-com-owners-api
- baseURL: https://propraven.com
  baseurl_source: declared
  description: Parcel lookup, owner details, permits, deeds, and risk data.
  name: propraven-com Parcels API
  phrasing_intents:
  - id: getParcelAssessmentHistory
    intent: Get a parcel's annual assessment history
    question: How has a property's assessed value changed year by year?
  - id: getParcel
    intent: Get a parcel by its composite ID
    question: How do I look up a property by its state:county:parcel ID?
  - id: getParcelOwner
    intent: Get a parcel's owner and portfolio
    question: Who owns a given property and what other properties do they hold?
  - id: getParcelPermits
    intent: Get a parcel's building permits
    question: What building and construction permits have been filed for a property?
  - id: getParcelDeeds
    intent: Get a parcel's deed and transfer history
    question: Who has owned a property over time and when were deeds transferred?
  - id: getParcelRisks
    intent: Get flood, wildfire and crime risk for a parcel
    question: What flood, wildfire and air quality risks does a property face?
  - id: getParcelTaxStatus
    intent: Check a parcel's property tax delinquency
    question: Is a property on the tax delinquency or lien-sale list?
  - id: getParcelGeoJSON
    intent: Get parcel polygons in a bounding box
    question: Can I get the parcel boundaries inside a map area as GeoJSON?
  phrasing_ops: 26
  slug: propraven-com-parcels-api
- baseURL: https://propraven.com
  baseurl_source: declared
  description: Default-off, account/creator-scoped descriptive signals, retained evidence and explicit scenarios. Source and use rights remain independent gates.
  name: propraven-com Property Intelligence API
  phrasing_intents:
  - id: getPropertySignals
    intent: Get evidence-backed signals for a parcel
    question: Can I get evidence-backed signals for a property parcel?
  - id: getIntelligenceRun
    intent: Read an owned intelligence run
    question: Can I read the results of an intelligence run I own?
  - id: createIntelligenceScenario
    intent: Save a named residual scenario
    question: How do I save a named residual scenario for a run?
  - id: getIntelligenceHandoff
    intent: Prepare a structured handoff from a run
    question: Can I prepare a structured handoff from an intelligence run?
  phrasing_ops: 4
  slug: propraven-com-property-intelligence-api
- baseURL: https://propraven.com
  baseurl_source: declared
  description: Geographic and filtered parcel search.
  name: propraven-com Search API
  phrasing_intents:
  - id: searchParcels
    intent: Search parcels by location and attributes
    question: How do I find properties within a bounding box?
  - id: searchAutocomplete
    intent: Autocomplete addresses and places
    question: Can I suggest addresses as a user types?
  - id: exportSearchResults
    intent: Export parcel search results as CSV
    question: Can I download search results as a CSV for Excel?
  - id: fullSearch
    intent: Full text search across the parcel index
    question: Can I search the parcel index by free text?
  - id: searchLicenseeFirms
    intent: Search licensed firms in a city or zip
    question: Which real estate firms are licensed in a city?
  - id: searchLicenseeIndividuals
    intent: Search licensed individuals by name or license number
    question: Can I look up a licensed broker by name?
  phrasing_ops: 6
  slug: propraven-com-search-api
- baseURL: https://propraven.com
  baseurl_source: declared
  description: 'Machine Storefront: the FREE data catalog + availability discovery surface (get the field dictionary and preview a jurisdiction or a per-parcel price), and the PAID, value-tiered parcel dossier bought'
  name: propraven-com Storefront API
  phrasing_intents:
  - id: getStorefrontCatalog
    intent: Browse the property data catalog
    question: Which fields are available for a given state and coverage tier?
  - id: getStorefrontAvailability
    intent: Preview a parcel dossier price
    question: How much would a dossier cost for a specific parcel?
  phrasing_ops: 2
  slug: propraven-com-storefront-api
- baseURL: https://propraven.com
  baseurl_source: declared
  description: The Verify API from propraven-com — 1 operation(s) for verify.
  name: propraven-com Verify API
  phrasing_intents:
  - id: verifyFactsBatch
    intent: Verify facts about parcels in bulk
    question: How do I check flood zone or NRI risk for many parcels at once?
  - id: verifyFactsSingle
    intent: Check facts for one parcel
    question: Is a particular parcel in a flood zone?
  phrasing_ops: 2
  slug: propraven-com-verify-api
- baseURL: https://propraven.com
  baseurl_source: declared
  description: The Watch API from propraven-com — 2 operation(s) for watch.
  name: propraven-com Watch API
  phrasing_intents:
  - id: listWatches
    intent: List my parcel watches
    question: Which parcel watches have I set up?
  - id: createWatch
    intent: Watch parcels for changes
    question: How do I get alerts when a property sells or its owner changes?
  - id: pollWatch
    intent: Poll a watch for new changes
    question: How do I fetch the new changes my watch caught?
  - id: deleteWatch
    intent: Delete a watch
    question: How do I stop a watch from reporting changes?
  phrasing_ops: 4
  slug: propraven-com-watch-api
- baseURL: https://propraven.com
  baseurl_source: declared
  description: Webhook subscriptions and delivery history. Manage which events PropRaven pushes to your endpoints.
  name: propraven-com Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List my webhook endpoints
    question: Which webhook endpoints have I subscribed to?
  - id: createWebhook
    intent: Subscribe to parcel events over HTTP
    question: How do I get PropRaven to send parcel events to my own server?
  - id: getWebhook
    intent: Get a webhook endpoint
    question: What events and filter does a particular webhook endpoint subscribe to?
  - id: deleteWebhook
    intent: Disable a webhook endpoint
    question: How do I stop a webhook endpoint from receiving events without deleting it?
  - id: listWebhookDeliveries
    intent: List delivery attempts for a webhook
    question: Did my webhook endpoint receive the last parcel event?
  - id: retryWebhookDelivery
    intent: Re-send a failed webhook delivery
    question: How do I resend a webhook delivery that failed?
  phrasing_ops: 6
  slug: propraven-com-webhooks-api
- baseURL: https://propraven.com
  baseurl_source: declared
  description: 'Zoning from the jurisdiction that issues it: the raw code as published, overlays, and ordinance-parsed attributes with a citation per value, plus honest per-jurisdiction coverage. Account required.'
  name: propraven-com Zoning API
  phrasing_intents:
  - id: getParcelZoning
    intent: Get a parcel's zoning code and overlays
    question: What zoning code does a parcel have, and which overlays apply?
  - id: searchZoning
    intent: Find parcels by zoning code or attributes
    question: Which parcels allow multifamily housing by right?
  - id: getZoningCoverage
    intent: See zoning coverage per jurisdiction
    question: Which jurisdictions cover the most parcels with zoning?
  phrasing_ops: 3
  slug: propraven-com-zoning-api
artifact_total: 54
asyncapis:
- description: ''
  name: Propraven Com Webhooks
  slug: propraven-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/propraven-com/capabilities/propraven-com-capability-edges.yml
  title: propraven-com Business Capability Map
  type: CapabilityMap
  url: capabilities/propraven-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/propraven-com/agentic-access/propraven-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/propraven-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/propraven-com/rate-limits/propraven-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/propraven-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/propraven-com/rules/propraven-com-rules.yml
  title: ''
  type: Spectral
  url: rules/propraven-com-rules.yml
- group: design
  href: https://artifacts.apis.io/propraven-com/json-ld/propraven-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/propraven-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/propraven-com/vocabulary/propraven-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/propraven-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/propraven-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/propraven-com/asyncapi/propraven-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/propraven-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/propraven-com/data-model/propraven-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/propraven-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/propraven-com/changelog/propraven-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/propraven-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/propraven-com/authentication/propraven-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/propraven-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/propraven-com/errors/propraven-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/propraven-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/propraven-com/conformance/propraven-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/propraven-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/propraven-com/llms/propraven-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/propraven-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/propraven-com/mcp/propraven-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/propraven-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/propraven-com/well-known/propraven-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/propraven-com-security.txt
- group: auth
  href: https://artifacts.apis.io/propraven-com/well-known/propraven-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/propraven-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/propraven-com/well-known/propraven-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/propraven-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/propraven-com/hosts/propraven-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/propraven-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/propraven-com/vendors/propraven-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/propraven-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/propraven-com/packages/propraven-com-packages.yml
  title: ''
  type: Packages
  url: packages/propraven-com-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://propraven.com/security
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@propraven/sdk
- group: start
  title: ''
  type: DeveloperPortal
  url: https://propraven.com/developers
- group: start
  title: ''
  type: Login
  url: https://propraven.com/sign-in
- group: start
  title: ''
  type: SignUp
  url: https://propraven.com/api/v1/agent/signup
- group: docs
  title: ''
  type: APIReference
  url: https://propraven.com/changelog
- group: auth
  href: https://artifacts.apis.io/propraven-com/security/propraven-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/propraven-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/propraven-com/security/propraven-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/propraven-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://propraven.com/
- group: docs
  title: ''
  type: Documentation
  url: https://propraven.com/docs/v1
- group: start
  title: ''
  type: GettingStarted
  url: https://propraven.com/docs/v1
- group: commercial
  title: ''
  type: Pricing
  url: https://propraven.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://propraven.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://propraven.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jdw2111
- group: commercial
  href: https://artifacts.apis.io/propraven-com/terms/propraven-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/propraven-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/propraven-com/privacy/propraven-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/propraven-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/propraven-com/eligibility/propraven-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/propraven-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/propraven-com/ai-preferences/propraven-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/propraven-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/propraven-com/data-license/propraven-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/propraven-com-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://propraven.com/openapi.json
  - status: null
    url: https://api.propraven.com/openapi.json
  - status: 401
    url: https://propraven.com/mcp
  - status: 401
    url: https://api.propraven.com/mcp
  - status: 200
    url: https://propraven.com/
  reason: partner-login
  state: gated
created: '2026-10-31'
description: PropRaven LLC, based in Charlotte, NC, provides U.S. parcel and property intelligence by aggregating county assessor, recorder, permit, and other public records. The platform offers datasets covering ownership, values, sales, permits, and risk signals, with coverage and update dates varying by dataset and delivery channel.
finops:
- has_sources: true
  method: derived
  name: propraven-com Finops
  primary_unit: ''
  service_category: ''
  slug: propraven-com-finops
  template: true
image: https://propraven.com/icon.png
json_schemas:
- name: AccountUsage
  property_count: 12
  slug: propraven-com-account-usage
- name: AffordabilityRow
  property_count: 11
  slug: propraven-com-affordability-row
- name: AutocompleteResult
  property_count: 6
  slug: propraven-com-autocomplete-result
- name: Contractor
  property_count: 22
  slug: propraven-com-contractor
- name: EntityOwnedParcel
  property_count: 19
  slug: propraven-com-entity-owned-parcel
- name: FullSearchResult
  property_count: 10
  slug: propraven-com-full-search-result
- name: HighLandRatioParcel
  property_count: 17
  slug: propraven-com-high-land-ratio-parcel
- name: IntelligenceHandoff
  property_count: 10
  slug: propraven-com-intelligence-handoff
- name: IntelligenceRun
  property_count: 7
  slug: propraven-com-intelligence-run
- name: LeadFeedPreview
  property_count: 10
  slug: propraven-com-lead-feed-preview
- name: LeadFeed
  property_count: 10
  slug: propraven-com-lead-feed
- name: LongHoldParcel
  property_count: 19
  slug: propraven-com-long-hold-parcel
- name: MarketSummary
  property_count: 19
  slug: propraven-com-market-summary
- name: Money
  property_count: 2
  slug: propraven-com-money
- name: OwnerCard
  property_count: 4
  slug: propraven-com-owner-card
- name: ParcelDossier
  property_count: 6
  slug: propraven-com-parcel-dossier
- name: Parcel
  property_count: 117
  slug: propraven-com-parcel
- name: ParcelZoning
  property_count: 17
  slug: propraven-com-parcel-zoning
- name: PeopleFieldsWithheld
  property_count: 4
  slug: propraven-com-people-fields-withheld
- name: WebhookCreate
  property_count: 5
  slug: propraven-com-webhook-create
- name: WebhookCreated
  property_count: 18
  slug: propraven-com-webhook-created
- name: WebhookDelivery
  property_count: 13
  slug: propraven-com-webhook-delivery
- name: WebhookQuota
  property_count: 2
  slug: propraven-com-webhook-quota
- name: Webhook
  property_count: 16
  slug: propraven-com-webhook
- name: ZillowContext
  property_count: 7
  slug: propraven-com-zillow-context
- name: ZoningCoverageRow
  property_count: 25
  slug: propraven-com-zoning-coverage-row
jsonld:
- class_count: 89
  name: Propraven Com Context
  property_count: 669
  slug: propraven-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at propraven.com.
  name: propraven-com MCP Server
  slug: propraven-com-mcp-yml
modified: '2026-10-31'
name: propraven-com
nav: Providers
network: true
overview: 'propraven-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Account API, Coverage API, Credits API, and 13 more. Tagged areas include Real Estate, Data, Property Intelligence, and US.


  The propraven-com catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  propraven-com''s developer surface includes changelog, authentication, signup flow, API reference, documentation, getting-started guide, pricing, and 34 more developer resources.'
plans:
- name: propraven-com Plans Pricing
  plan_count: 0
  slug: propraven-com-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 3
  name: propraven-com Rate Limits
  slug: propraven-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: propraven-com API Rules
  rule_count: 17
  severity_counts:
    error: 12
    hint: 0
    info: 2
    warn: 3
  slug: propraven-com-rules
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.15
  coverage:
    artifact_dirs: 45
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 33.0
    contract_governance: 22.0
    contract_quality: 74.8
    developer_ergonomics: 43.5
    discoverability: 76.7
    operational_transparency: 59.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 6.3
      total: 16
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/propraven-com/propraven-com-2026-11-03T141631.png
security:
- kind: authentication
  name: propraven-com Authentication
  slug: propraven-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: propraven-com Domain Security
  slug: propraven-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: propraven-com Vulnerability Disclosure
  slug: propraven-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: get-parcel
  slug: propraven-com-get-parcel
  url: https://artifacts.apis.io/propraven-com/skills/propraven-com-get-parcel.md
slug: propraven-com
tags:
- Real Estate
- Data
- Property Intelligence
- US
website: https://propraven.com/
---
