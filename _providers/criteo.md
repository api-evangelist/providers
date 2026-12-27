---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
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
  score: 38.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 112
  human_in_the_loop: 4
  name: Criteo Agentic Access
  operation_count: 219
  slug: criteo-agentic-access
  summary_line: 219 operations · 112 acting · 4 human-in-the-loop
api_count: 3
apis:
- description: 'Criteo operates two remote Model Context Protocol servers. The documentation server at developers.criteo.com/mcp is anonymous and was introspected live: three tools (search_criteo_docs, query_docs_fil'
  name: Criteo MCP Servers
  slug: criteo-mcp
- baseURL: https://api.criteo.com/2026-07/retail-media
  baseurl_source: declared
  description: The Accounts API from Criteo — 12 operation(s) for accounts.
  name: Criteo Accounts API
  phrasing_intents:
  - id: AddBrands
    intent: Add brands to an account
    question: How do I add brands to a Private Market demand account?
  - id: RemoveBrands
    intent: Remove brands from an account
    question: How do I remove brands from a Private Market demand account?
  - id: CreatePrivateMarketDemandBrandAccount
    intent: Create a child brand account under a demand account
    question: How do I create a child brand account under a Private Market demand account?
  - id: CreatePrivateMarketDemandSellerAccount
    intent: Create a child seller account under a demand account
    question: How do I create a child seller account under a Private Market demand account?
  - id: GetPrivateMarketChildAccountsByAccountId
    intent: List child accounts of a demand account
    question: Which child accounts belong to a Private Market demand account?
  - id: UpdateSellers
    intent: Replace the sellers on an account
    question: How do I replace the sellers mapped to an account?
  - id: GetAccounts
    intent: List accounts I can access
    question: Which Retail Media accounts can I access?
  - id: GrantConsent
    intent: Grant consent to a business app on a demand account
    question: How do I grant consent to a business application on a demand account?
  phrasing_ops: 12
  slug: criteo-accounts-api
- baseURL: https://api.criteo.com/2026-07/retail-media
  baseurl_source: declared
  description: The Advertiser API from Criteo — 1 operation(s) for advertiser.
  name: Criteo Advertiser API
  phrasing_intents:
  - id: ListAdvertisers
    intent: List my advertisers
    question: Which advertisers are linked to my account?
  phrasing_ops: 1
  slug: criteo-advertiser-api
- baseURL: https://api.criteo.com/2026-07/retail-media
  baseurl_source: declared
  description: The Analytics API from Criteo — 16 operation(s) for analytics.
  name: Criteo Analytics API
  phrasing_intents:
  - id: GetTransparencyReport
    intent: Get transparency data for an advertiser
    question: How do I get transparency data for an advertiser?
  - id: GetPlacementsReport
    intent: Get placements performance report
    question: Which publishers are my ads placed on, and how are they performing?
  - id: GetAdsetReport
    intent: Get ad set performance statistics
    question: How are my ad sets performing in terms of spend, clicks and conversions?
  - id: GetTransactionsReport
    intent: Get transaction ID data
    question: How do I get transaction ID data for a report?
  - id: GetAsyncExportOutput
    intent: Get the output of an async report
    question: How do I download the file from an async report I requested?
  - id: GetAsyncExportStatus
    intent: Check the status of an async report
    question: Has my async report finished processing?
  - id: GenerateAsyncAttributedTransactionsReport
    intent: Request an attributed transactions report
    question: How do I request an attributed transactions report for a date range?
  - id: GenerateAsyncFillRateReport
    intent: Request a fill rate report
    question: How do I request a fill rate report for my campaigns?
  phrasing_ops: 16
  slug: criteo-analytics-api
- baseURL: https://api.criteo.com/2026-07/retail-media
  baseurl_source: declared
  description: The Audience API from Criteo — 24 operation(s) for audience.
  name: Criteo Audience API
  phrasing_intents:
  - id: UpdateAudienceSegments
    intent: Update properties of existing audience segments
    question: How do I change the properties of audience segments I already created?
  - id: DeleteContactListByAudienceSegment
    intent: Remove identifiers from a contact list audience segment
    question: How do I clear the identifiers out of a contact list audience segment?
  - id: UpdateContactListByAudienceSegment
    intent: Add or remove identifiers in a contact list audience segment
    question: How do I add or remove identifiers into a contact list audience segment?
  - id: GetAudienceSegmentContactListStatistics
    intent: Get statistics of a contact list audience segment
    question: How many identifiers are in a contact list audience segment?
  - id: ComputeAudienceSegmentsSizes
    intent: Compute the sizes of audience segments
    question: How big are my audience segments right now?
  - id: CreateAudienceSegments
    intent: Create audience segments
    question: How do I create new audience segments?
  - id: DeleteAudienceSegments
    intent: Delete audience segments
    question: How do I delete audience segments?
  - id: EstimateAudienceSegmentsSizes
    intent: Estimate the size of a new audience segment
    question: How big would a new audience segment be before I create it?
  phrasing_ops: 25
  slug: criteo-audience-api
- baseURL: https://api.criteo.com/2026-07/retail-media
  baseurl_source: declared
  description: The Balance API from Criteo — 8 operation(s) for balance.
  name: Criteo Balance API
  phrasing_intents:
  - id: CreateBalanceByAccountId
    intent: Create a balance for a Retail Media account
    question: How do I create a new balance for a Retail Media account?
  - id: UpdateBalanceV1
    intent: Modify a Retail Media balance
    question: Can I change the dates on a Retail Media balance?
  - id: GetBalanceByAccountAndBalanceId
    intent: Get a Retail Media balance
    question: What are the details of a Retail Media balance?
  - id: AddFundsByAccountAndBalanceId
    intent: Add funds to a Retail Media balance
    question: How do I top up a Retail Media balance?
  - id: ChangeDatesByAccountAndBalanceId
    intent: Change the dates on a Retail Media balance
    question: Can I change the start and end dates of a Retail Media balance?
  - id: GetPageOfBalancesV1
    intent: List balances for a Retail Media account
    question: Which balances exist for my Retail Media account?
  - id: GetCampaignsByBalanceId
    intent: List campaigns using a Retail Media balance
    question: Which campaigns are using a particular Retail Media balance?
  - id: GetBalanceV1
    intent: Get a Retail Media balance
    question: What is the balance amount for a Retail Media account?
  phrasing_ops: 9
  slug: criteo-balance-api
- baseURL: https://api.criteo.com/2026-07/retail-media
  baseurl_source: declared
  description: The Billing API from Criteo — 3 operation(s) for billing.
  name: Criteo Billing API
  phrasing_intents:
  - id: CreatePartnerBillingReportRequestV1
    intent: Request a partner billing report
    question: How do I request a partner billing report for my account?
  - id: GetPartnerBillingReportOutputV1
    intent: Get a partner billing report
    question: Where do I download the partner billing report after it's ready?
  - id: GetPartnerBillingReportStatusV1
    intent: Check a partner billing report request
    question: Is my partner billing report request finished?
  phrasing_ops: 3
  slug: criteo-billing-api
- baseURL: https://api.criteo.com/2026-07/retail-media
  baseurl_source: declared
  description: The Campaign API from Criteo — 86 operation(s) for campaign.
  name: Criteo Campaign API
  slug: criteo-campaign-api
- baseURL: https://api.criteo.com/2026-07/retail-media
  baseurl_source: declared
  description: The Catalog API from Criteo — 2 operation(s) for catalog.
  name: Criteo Catalog API
  phrasing_intents:
  - id: DeleteStoreInventoryPerMerchantId
    intent: Delete a merchant's store inventory
    question: How do I remove a merchant's store inventory from the catalog?
  - id: UpsertStoreInventoryPerMerchantId
    intent: Upsert a merchant's store inventory
    question: How do I add or update store inventory for a merchant?
  phrasing_ops: 2
  slug: criteo-catalog-api
- baseURL: https://api.criteo.com/2026-07/retail-media
  baseurl_source: declared
  description: The Creative API from Criteo — 9 operation(s) for creative.
  name: Criteo Creative API
  phrasing_intents:
  - id: DeleteAd
    intent: Delete an ad
    question: How do I remove an ad?
  - id: GetAd
    intent: Get an ad
    question: How do I fetch a single ad by its ID?
  - id: GetAdvertiserAds
    intent: List an advertiser's ads
    question: Which ads has my advertiser created?
  - id: CreateAdvertiserAd
    intent: Create an ad
    question: How do I create a new ad for my advertiser?
  - id: GetAdvertiserCoupons
    intent: List an advertiser's coupons
    question: What coupons has my advertiser created?
  - id: CreateAdvertiserCoupon
    intent: Create a coupon
    question: How do I create a new coupon for my advertiser?
  - id: GetAdvertiserCouponSupportedSizes
    intent: List coupon sizes supported by an ad set
    question: Which coupon sizes can I use for a given ad set?
  - id: DeleteAdvertiserCoupon
    intent: Delete a coupon
    question: How do I remove a coupon?
  phrasing_ops: 17
  slug: criteo-creative-api
- baseURL: https://api.criteo.com/2026-07/retail-media
  baseurl_source: declared
  description: The Gateway API from Criteo — 3 operation(s) for gateway.
  name: Criteo Gateway API
  phrasing_intents:
  - id: GetCurrentApplication
    intent: Get the logged-in commerce grid app
    question: Which commerce grid application is my access token authenticated as?
  - id: get202607MarketingSolutionsMe
    intent: Get the logged-in marketing solutions app
    question: Which marketing solutions application is my access token authenticated as?
  - id: get202607RetailMediaMe
    intent: Get the logged-in retail media app
    question: Which retail media application is my access token authenticated as?
  phrasing_ops: 3
  slug: criteo-gateway-api
- baseURL: https://api.criteo.com/2026-07/retail-media
  baseurl_source: declared
  description: The Reco API from Criteo — 8 operation(s) for reco.
  name: Criteo Reco API
  phrasing_intents:
  - id: FetchBoostedAdAssociations
    intent: List product sets boosting an ad
    question: Which product sets are boosting a given ad?
  - id: DeleteBoostedAdAssociation
    intent: Remove a product set from boosting an ad
    question: How do I stop an ad from being boosted by a product set?
  - id: FetchBoostedAdAssociation
    intent: Get one product set boosting an ad
    question: What are the settings of a single product set boosting an ad?
  - id: CreateBoostedAdAssociation
    intent: Boost an ad with a product set
    question: How do I boost an ad with a product set?
  - id: DisableProductFiltering
    intent: Turn off product filtering for an ad
    question: How do I stop filtering products out of an ad?
  - id: FetchProductFilteringConfig
    intent: Get an ad's product filtering settings
    question: Which products are filtered out of an ad?
  - id: EnableProductFiltering
    intent: Turn on product filtering for an ad
    question: How do I filter products out of an ad?
  - id: FetchBoostedAdAssociationByPartnerId
    intent: List boosting associations for a partner
    question: Which product sets boost ads for a given partner?
  phrasing_ops: 14
  slug: criteo-reco-api
- baseURL: https://api.criteo.com/2026-07/retail-media
  baseurl_source: declared
  description: The Segment API from Criteo — 7 operation(s) for segment.
  name: Criteo Segment API
  phrasing_intents:
  - id: bulkUpdateAudienceSegments
    intent: Update many audience segments at once
    question: How do I update several audience segments in one request?
  - id: AddRemoveContactListByAudienceSegment
    intent: Add or remove identifiers from a contact list segment
    question: How do I add or remove email addresses from a contact list audience segment?
  - id: ClearContactListByAudienceSegment
    intent: Clear all identifiers from a contact list segment
    question: How do I empty a contact list audience segment of all its identifiers?
  - id: getAudienceSegmentContactListStatistics
    intent: Get statistics for a contact list segment
    question: How many identifiers are in a contact list segment?
  - id: bulkCreateAudienceSegments
    intent: Create many audience segments at once
    question: How do I create several audience segments in one request?
  - id: bulkDeleteAudienceSegments
    intent: Delete several audience segments
    question: How do I delete multiple audience segments by ID?
  - id: searchAudienceSegments
    intent: Search audience segments
    question: Which audience segments match my filters?
  phrasing_ops: 7
  slug: criteo-segment-api
artifact_total: 32
collections:
- collection_type: open
  name: Criteo API
  slug: open-criteo-commerce-grid-api
- collection_type: open
  name: Criteo API
  slug: open-criteo-marketing-solutions-api
- collection_type: open
  name: Criteo API
  slug: open-criteo-retail-media-api
- collection_type: open
  name: Criteo Retail Media API
  slug: open-criteo
common:
- group: other
  href: https://artifacts.apis.io/criteo/capabilities/criteo-capability-edges.yml
  title: Criteo Business Capability Map
  type: CapabilityMap
  url: capabilities/criteo-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/criteo/overlays/criteo-marketing-solutions-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/criteo-marketing-solutions-overlay.yaml
- group: other
  href: https://artifacts.apis.io/criteo/overlays/criteo-commerce-grid-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/criteo-commerce-grid-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/criteo/agentic-access/criteo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/criteo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/criteo/security/criteo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/criteo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/criteo/security/criteo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/criteo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/criteo/security/criteo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/criteo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/criteo/authentication/criteo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/criteo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/criteo/scopes/criteo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/criteo-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/criteo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/criteo
- group: company
  title: ''
  type: Website
  url: https://www.criteo.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.criteo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.criteo.com/retail-media/docs/welcome-to-criteo
- group: company
  title: ''
  type: Blog
  url: https://www.criteo.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.criteo.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.criteo.com/legal/
- group: build
  title: ''
  type: Integrations
  url: https://www.criteo.com/partners/
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.criteo.com/llms.txt
- group: build
  href: https://artifacts.apis.io/criteo/packages/criteo-packages.yml
  title: ''
  type: Packages
  url: packages/criteo-packages.yml
- group: build
  href: https://artifacts.apis.io/criteo/packages/criteo-packages.yml
  title: ''
  type: SDKs
  url: packages/criteo-packages.yml
- group: agent
  href: https://artifacts.apis.io/criteo/well-known/criteo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/criteo-well-known.yml
- group: auth
  href: https://artifacts.apis.io/criteo/well-known/criteo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/criteo-security.txt
- group: other
  href: https://artifacts.apis.io/criteo/a2a/criteo-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/criteo-a2a.yml
- group: agent
  href: https://artifacts.apis.io/criteo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/criteo/llms/criteo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/criteo-llms.txt
- group: design
  href: https://artifacts.apis.io/criteo/conformance/criteo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/criteo-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.criteo.com/
- group: design
  href: https://artifacts.apis.io/criteo/errors/criteo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/criteo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/criteo/lifecycle/criteo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/criteo-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.criteo.com
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.criteo.com/criteo-apis/docs/versioning-policy
- group: design
  href: https://artifacts.apis.io/criteo/conventions/criteo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/criteo-conventions.yml
- group: operate
  href: https://artifacts.apis.io/criteo/changelog/criteo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/criteo-changelog.yml
- group: design
  href: https://artifacts.apis.io/criteo/components/criteo-components.yml
  title: ''
  type: Components
  url: components/criteo-components.yml
- group: design
  href: https://artifacts.apis.io/criteo/data-model/criteo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/criteo-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/criteo/plans/criteo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/criteo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/criteo/rate-limits/criteo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/criteo-rate-limits.yml
- group: auth
  title: ''
  type: Security
  url: https://www.criteo.com/.well-known/security.txt
- group: commercial
  href: https://artifacts.apis.io/criteo/finops/criteo-finops.yml
  title: ''
  type: FinOps
  url: finops/criteo-finops.yml
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/realcriteo/workspace/criteo/overview
- group: docs
  title: ''
  type: APIReference
  url: https://developers.criteo.com/criteo-apis/docs/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.criteo.com/criteo-apis/docs/connect-to-the-api
- group: operate
  title: ''
  type: Support
  url: https://help.criteo.com/
- group: start
  title: ''
  type: Login
  url: https://partners.criteo.com/
- group: other
  href: https://artifacts.apis.io/criteo/overlays/criteo-retail-media-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/criteo-retail-media-overlay.yaml
- group: other
  href: https://artifacts.apis.io/criteo/privacy/criteo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/criteo-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/criteo/deprecation/criteo-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/criteo-deprecation-policy.yml
- group: commercial
  href: https://artifacts.apis.io/criteo/data-license/criteo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/criteo-data-license.yml
created: '2025-03-01'
description: 'Criteo is a global commerce media company whose Retail Media, Marketing Solutions and Commerce Grid platforms let retailers, brands, agencies and partners create, launch and measure onsite and offsite commerce advertising. Criteo publishes three live OpenAPI 3.0.1 documents at api.criteo.com covering 219 operations: campaign and line-item management, keyword and promoted-product targeting, audience segments and contact lists, retailer catalogs, account and brand hierarchies, balances and billing, creative and product-boost management, and demand-side and supply-side analytics. Authentication is OAuth 2.0 with client-credentials and authorization-code grants and 22 scopes of the form <Service>_<Domain>_<Level>. Criteo ships officially supported Python, PHP and Java SDKs, a public Postman workspace, an llms.txt docs index, an A2A agent card, a published Agent Skill, and two remote MCP servers — an anonymous documentation server and an OAuth-protected API server at mcp.criteo.com.'
finops:
- has_sources: true
  method: derived
  name: Criteo Finops
  primary_unit: ''
  service_category: ''
  slug: criteo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/criteo.png
layout: provider
mcp_servers:
- description: Remote MCP server at developers.criteo.com; 3 tools listed.
  name: Criteo MCP Server
  slug: criteo-mcp-yml
modified: '2026-08-13'
name: Criteo
nav: Providers
network: true
overview: 'Criteo publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Accounts API, Advertiser API, Analytics API, and 10 more. Tagged areas include Advertising, Agent Skills, Analytics, Audiences, and Campaigns.


  The Criteo catalog on APIs.io includes 1 Spectral governance ruleset.


  Criteo''s developer surface includes authentication, documentation, engineering blog, changelog, API reference, getting-started guide, support, and 42 more developer resources.'
plans:
- name: Criteo Plans Pricing
  plan_count: 0
  slug: criteo-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 3
  name: Criteo Rate Limits
  slug: criteo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Criteo API Rules
  rule_count: 59
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 12
  slug: criteo-rules
scopes:
- name: Criteo Scopes
  scope_count: 22
  slug: criteo-scopes
  summary_line: 22 scopes · clientCredentials/authorizationCode
score:
  band: strong
  composite: 63.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.78
      facet: regulatory
      mean: 15.1
      score: 47.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 56.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.28
  coverage:
    artifact_dirs: 41
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 31.8
    contract_quality: 52.6
    developer_ergonomics: 62.2
    discoverability: 80.0
    operational_transparency: 78.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 63.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 58.3
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/criteo/criteo-2026-06-20T175235.png
security:
- kind: authentication
  name: Criteo Authentication
  slug: criteo-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Criteo Domain Security
  slug: criteo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Criteo Vulnerability Disclosure
  slug: criteo-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Criteo Trust Center
  slug: criteo-trust-center
  summary_line: SOC 2, SOC 2 Type 1, SOC 2 Type 2, ISO/IEC 27001
skill_count: 4
skills:
- name: Build an audience segment and target a line item or ad set with it
  slug: criteo-build-and-target-an-audience
  url: https://artifacts.apis.io/criteo/skills/criteo-build-and-target-an-audience.md
- name: Fund a balance and launch a Retail Media campaign
  slug: criteo-fund-a-balance-and-launch-a-campaign
  url: https://artifacts.apis.io/criteo/skills/criteo-fund-a-balance-and-launch-a-campaign.md
- name: Criteo
  slug: criteo-published-skill
  url: https://artifacts.apis.io/criteo/skills/criteo-published-skill.md
- name: Run an async Retail Media report and collect the output
  slug: criteo-run-an-async-report
  url: https://artifacts.apis.io/criteo/skills/criteo-run-an-async-report.md
slug: criteo
tags:
- Advertising
- Agent Skills
- Analytics
- Audiences
- Campaigns
- Catalog
- Commerce
- Commerce Media
- Display Advertising
- Marketing
- MCP
- Media
- OAuth
- OpenAPI
- Reporting
- Retail
- Retail Media
- Sponsored Products
- A2A
- AdTech
- Authentication
website: https://www.criteo.com/
---
