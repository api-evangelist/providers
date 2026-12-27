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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 92
  human_in_the_loop: 7
  name: Aura Historia Agentic Access
  operation_count: 153
  slug: aura-historia-com-agentic-access
  summary_line: 153 operations · 92 acting · 7 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.stage.aura-historia.com
  baseurl_source: declared
  description: The Administration API from Aura Historia — 1 operation(s) for administration.
  name: Aura Historia Administration API
  slug: aura-historia-com-administration-api
- baseURL: https://api.stage.aura-historia.com
  baseurl_source: declared
  description: Public Auction discovery, catalogue reads, and administrator Auction management.
  name: Aura Historia Auctions API
  slug: aura-historia-com-auctions-api
- baseURL: https://api.stage.aura-historia.com
  baseurl_source: declared
  description: Stripe checkout, billing-portal, and subscription-management session creation for authenticated users.
  name: Aura Historia Billing API
  slug: aura-historia-com-billing-api
- baseURL: https://api.stage.aura-historia.com
  baseurl_source: declared
  description: ListingSource retrieval, authenticated creation and update, and caller-administered listing sources.
  name: Aura Historia Listing Sources API
  slug: aura-historia-com-listingsources-api
- baseURL: https://api.stage.aura-historia.com
  baseurl_source: declared
  description: Newsletter subscription upsert workflows for website or product-surface sign-up flows.
  name: Aura Historia Newsletter API
  slug: aura-historia-com-newsletter-api
- baseURL: https://api.stage.aura-historia.com
  baseurl_source: declared
  description: In-app notification retrieval, bulk updates, single-notification updates, and notification cleanup workflows.
  name: Aura Historia Notifications API
  slug: aura-historia-com-notifications-api
- baseURL: https://api.stage.aura-historia.com
  baseurl_source: declared
  description: OAuth 2.0 authorization, token, revocation, introspection, and OAuth client metadata management.
  name: Aura Historia OAuth API
  slug: aura-historia-com-oauth-api
- baseURL: https://api.stage.aura-historia.com
  baseurl_source: declared
  description: Public process liveness and service readiness probes.
  name: Aura Historia Operations API
  slug: aura-historia-com-operations-api
- baseURL: https://api.stage.aura-historia.com
  baseurl_source: declared
  description: Public aggregate catalogue statistics.
  name: Aura Historia Overview API
  slug: aura-historia-com-overview-api
- baseURL: https://api.stage.aura-historia.com
  baseurl_source: declared
  description: The Parties API from Aura Historia — 1 operation(s) for parties.
  name: Aura Historia Parties API
  slug: aura-historia-com-parties-api
- baseURL: https://api.stage.aura-historia.com
  baseurl_source: declared
  description: Partnership application submission, review tracking, administration, and decision workflows.
  name: Aura Historia Partnership Applications API
  slug: aura-historia-com-partnershipapplications-api
- baseURL: https://api.stage.aura-historia.com
  baseurl_source: declared
  description: Partnership administration, safe summary reads, and membership/ListingSource count workflows.
  name: Aura Historia Partnerships API
  slug: aura-historia-com-partnerships-api
- baseURL: https://api.stage.aura-historia.com
  baseurl_source: declared
  description: The Party API from Aura Historia — 7 operation(s) for party.
  name: Aura Historia Party API
  slug: aura-historia-com-party-api
- baseURL: https://api.stage.aura-historia.com
  baseurl_source: declared
  description: Product retrieval, product history, similar-product discovery, product search, and partner catalog ingestion workflows.
  name: Aura Historia Product Listings API
  slug: aura-historia-com-productlistings-api
- baseURL: https://api.stage.aura-historia.com
  baseurl_source: declared
  description: Saved search creation, maintenance, persisted matches, and match-feedback workflows.
  name: Aura Historia Search Filters API
  slug: aura-historia-com-search-filters-api
- baseURL: https://api.stage.aura-historia.com
  baseurl_source: declared
  description: Authenticated user profile management, admin user management, access-token lifecycle management, and partnership listing.
  name: Aura Historia User Account API
  slug: aura-historia-com-user-account-api
- baseURL: https://api.stage.aura-historia.com
  baseurl_source: declared
  description: The Users API from Aura Historia — 3 operation(s) for users.
  name: Aura Historia Users API
  slug: aura-historia-com-users-api
- baseURL: https://api.stage.aura-historia.com
  baseurl_source: declared
  description: Watchlist membership, notification preferences, and watchlist-specific product state for authenticated users.
  name: Aura Historia Watchlist API
  slug: aura-historia-com-watchlist-api
artifact_total: 89
common:
- group: other
  href: https://artifacts.apis.io/aura-historia-com/capabilities/aura-historia-com-capability-edges.yml
  title: Aura Historia Business Capability Map
  type: CapabilityMap
  url: capabilities/aura-historia-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/aura-historia-com/agentic-access/aura-historia-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aura-historia-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/aura-historia-com/rules/aura-historia-com-rules.yml
  title: ''
  type: Spectral
  url: rules/aura-historia-com-rules.yml
- group: design
  href: https://artifacts.apis.io/aura-historia-com/json-ld/aura-historia-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aura-historia-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/aura-historia-com/vocabulary/aura-historia-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aura-historia-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aura-historia-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aura-historia-com/data-model/aura-historia-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aura-historia-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/aura-historia-com/authentication/aura-historia-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aura-historia-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/aura-historia-com/errors/aura-historia-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aura-historia-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aura-historia-com/conformance/aura-historia-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aura-historia-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aura-historia-com/llms/aura-historia-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aura-historia-com-llms.txt
- group: build
  href: https://artifacts.apis.io/aura-historia-com/mcp/aura-historia-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/aura-historia-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/aura-historia-com/mcp/aura-historia-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aura-historia-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aura-historia-com/well-known/aura-historia-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aura-historia-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/aura-historia-com/hosts/aura-historia-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aura-historia-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/aura-historia-com/vendors/aura-historia-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aura-historia-com-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.api.aura-historia.com/
- group: auth
  href: https://artifacts.apis.io/aura-historia-com/security/aura-historia-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aura-historia-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aura-historia.com
- group: commercial
  title: ''
  type: Pricing
  url: https://aura-historia.com/en#pricing
- group: start
  title: ''
  type: SignUp
  url: https://aura-historia.com/en/login?redirect=%2Fen%2F&mode=sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aura-historia.com/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aura-historia.com/en/terms-and-conditions
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aura-historia
- group: commercial
  href: https://artifacts.apis.io/aura-historia-com/terms/aura-historia-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aura-historia-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aura-historia-com/privacy/aura-historia-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aura-historia-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aura-historia-com/eligibility/aura-historia-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aura-historia-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aura-historia-com/ai-preferences/aura-historia-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aura-historia-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aura-historia-com/data-license/aura-historia-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aura-historia-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://aura-historia.com/.well-known/agent-skills/index.json
created: '2026-10-29'
description: Aura Historia is a global platform for antiques, art, and distinctive objects. It indexes dealers, auction houses, and specialist sellers worldwide, providing a single searchable view for collectors, decorators, and trade professionals. The service aggregates scattered inventory, offers watchlists, alerts, and multilingual search, and connects users directly to original listings, ensuring clarity and accessibility across markets.
image: https://aura-historia.com/logo-banner.png
json_schemas:
- name: AdminAccessTokenCollectionData
  property_count: 3
  slug: aura-historia-com-admin-access-token-collection-data
- name: AdminOverviewData
  property_count: 7
  slug: aura-historia-com-admin-overview-data
- name: AdminPartnershipApplicationCollectionData
  property_count: 4
  slug: aura-historia-com-admin-partnership-application-collection-data
- name: AdminPartnershipApplicationData
  property_count: 6
  slug: aura-historia-com-admin-partnership-application-data
- name: AdminPartnershipCollectionData
  property_count: 3
  slug: aura-historia-com-admin-partnership-collection-data
- name: AdminPartnershipDetailsData
  property_count: 8
  slug: aura-historia-com-admin-partnership-details-data
- name: AsyncProductListingBatchReport
  property_count: 3
  slug: aura-historia-com-async-product-listing-batch-report
- name: AuctionAdminData
  property_count: 12
  slug: aura-historia-com-auction-admin-data
- name: BillingSessionUrlData
  property_count: 1
  slug: aura-historia-com-billing-session-url-data
- name: BrowsingDestinationView
  property_count: 2
  slug: aura-historia-com-browsing-destination-view
- name: ConfirmNewsletterSubscriptionData
  property_count: 1
  slug: aura-historia-com-confirm-newsletter-subscription-data
- name: CorrectPartyLocationData
  property_count: 7
  slug: aura-historia-com-correct-party-location-data
- name: CreateAuctionData
  property_count: 8
  slug: aura-historia-com-create-auction-data
- name: CreatePartyLocationData
  property_count: 6
  slug: aura-historia-com-create-party-location-data
- name: CreateProductListingData
  property_count: 10
  slug: aura-historia-com-create-product-listing-data
- name: CreateUserAddress
  property_count: 2
  slug: aura-historia-com-create-user-address
- name: DecidePartnershipApplicationData
  property_count: 1
  slug: aura-historia-com-decide-partnership-application-data
- name: LanguageData
  property_count: 0
  slug: aura-historia-com-language-data
- name: NotificationCollectionData
  property_count: 3
  slug: aura-historia-com-notification-collection-data
- name: OAuthClientConsentMetadataData
  property_count: 8
  slug: aura-historia-com-oauth-client-consent-metadata-data
- name: OAuthClientMetadataResponseData
  property_count: 10
  slug: aura-historia-com-oauth-client-metadata-response-data
- name: OAuthTokenResponseData
  property_count: 5
  slug: aura-historia-com-oauth-token-response-data
- name: OwnAccessTokenData
  property_count: 6
  slug: aura-historia-com-own-access-token-data
- name: OwnPartnershipApplicationData
  property_count: 3
  slug: aura-historia-com-own-partnership-application-data
- name: OwnUserAccountData
  property_count: 12
  slug: aura-historia-com-own-user-account-data
- name: PartyCollectionData
  property_count: 4
  slug: aura-historia-com-party-collection-data
- name: PartyData
  property_count: 6
  slug: aura-historia-com-party-data
- name: PartyLocationData
  property_count: 10
  slug: aura-historia-com-party-location-data
- name: PartyLocationDiscoveryCursorData
  property_count: 2
  slug: aura-historia-com-party-location-discovery-cursor-data
- name: PatchAccessTokenData
  property_count: 4
  slug: aura-historia-com-patch-access-token-data
- name: PatchAdminUserData
  property_count: 8
  slug: aura-historia-com-patch-admin-user-data
- name: PatchUserAccountData
  property_count: 6
  slug: aura-historia-com-patch-user-account-data
- name: PatchUserSearchFilterData
  property_count: 5
  slug: aura-historia-com-patch-user-search-filter-data
- name: PersonalizedProductListingCollectionDetailsData
  property_count: 2
  slug: aura-historia-com-personalized-product-listing-collection-details-data
- name: PersonalizedProductListingDetailsData
  property_count: 2
  slug: aura-historia-com-personalized-product-listing-details-data
- name: PostBillingCheckoutData
  property_count: 2
  slug: aura-historia-com-post-billing-checkout-data
- name: PostWatchlistData
  property_count: 2
  slug: aura-historia-com-post-watchlist-data
- name: PublicAuctionCatalogueData
  property_count: 3
  slug: aura-historia-com-public-auction-catalogue-data
- name: PublicAuctionData
  property_count: 10
  slug: aura-historia-com-public-auction-data
- name: PublicAuctionDirectoryData
  property_count: 3
  slug: aura-historia-com-public-auction-directory-data
- name: PublicOverviewData
  property_count: 6
  slug: aura-historia-com-public-overview-data
- name: PublicPartyLocationData
  property_count: 10
  slug: aura-historia-com-public-party-location-data
- name: PutNewsletterSubscriptionData
  property_count: 5
  slug: aura-historia-com-put-newsletter-subscription-data
- name: ReplaceShippingProfileData
  property_count: 4
  slug: aura-historia-com-replace-shipping-profile-data
- name: SearchFilterMatchProductCollectionData
  property_count: 4
  slug: aura-historia-com-search-filter-match-product-collection-data
- name: SearchFilterProductMatchData
  property_count: 9
  slug: aura-historia-com-search-filter-product-match-data
- name: SetBrowsingDestination
  property_count: 2
  slug: aura-historia-com-set-browsing-destination
- name: ShippingDefaultData
  property_count: 4
  slug: aura-historia-com-shipping-default-data
- name: ShippingProfileData
  property_count: 6
  slug: aura-historia-com-shipping-profile-data
- name: SubmitPartnershipApplicationData
  property_count: 1
  slug: aura-historia-com-submit-partnership-application-data
- name: UpdateAuctionData
  property_count: 7
  slug: aura-historia-com-update-auction-data
- name: UpdateNotificationSeenData
  property_count: 1
  slug: aura-historia-com-update-notification-seen-data
- name: UpdateNotificationsSeenData
  property_count: 2
  slug: aura-historia-com-update-notifications-seen-data
- name: UpdatePartyData
  property_count: 3
  slug: aura-historia-com-update-party-data
- name: UpdateProductListingData
  property_count: 10
  slug: aura-historia-com-update-product-listing-data
- name: UpdateUserAddress
  property_count: 3
  slug: aura-historia-com-update-user-address
- name: UpsertProductListingData
  property_count: 10
  slug: aura-historia-com-upsert-product-listing-data
- name: UserAddressPage
  property_count: 2
  slug: aura-historia-com-user-address-page
- name: UserAddress
  property_count: 7
  slug: aura-historia-com-user-address
- name: UserSearchFilterCollectionData
  property_count: 4
  slug: aura-historia-com-user-search-filter-collection-data
- name: UserSearchFilterData
  property_count: 8
  slug: aura-historia-com-user-search-filter-data
- name: WatchlistEntryData
  property_count: 6
  slug: aura-historia-com-watchlist-entry-data
- name: WatchlistProductPatch
  property_count: 2
  slug: aura-historia-com-watchlist-product-patch
- name: WoocommerceProductWebhookUpsertData
  property_count: 11
  slug: aura-historia-com-woocommerce-product-webhook-upsert-data
jsonld:
- class_count: 120
  name: Aura Historia Com Context
  property_count: 174
  slug: aura-historia-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.aura-historia.com.
  name: Aura Historia MCP Server
  slug: aura-historia-com-mcp-yml
modified: '2026-10-29'
name: Aura Historia
nav: Providers
network: true
overview: 'Aura Historia publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Administration API, Auctions API, Billing API, and 15 more. Tagged areas include Company, Antiques, Marketplace, Search, and Software-as-a-Service.


  The Aura Historia catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Aura Historia''s developer surface includes authentication, API reference, pricing, signup flow, and 26 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Aura Historia API Rules
  rule_count: 16
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 7
  slug: aura-historia-com-rules
score:
  band: developing
  composite: 48.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 45.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.75
  coverage:
    artifact_dirs: 37
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 76.5
    developer_ergonomics: 24.9
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/aura-historia-com/aura-historia-com-2026-11-03T121325.png
security:
- kind: authentication
  name: Aura Historia Authentication
  slug: aura-historia-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Aura Historia Domain Security
  slug: aura-historia-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: discover-party-locations
  slug: aura-historia-com-discover-party-locations
  url: https://artifacts.apis.io/aura-historia-com/skills/aura-historia-com-discover-party-locations.md
slug: aura-historia-com
tags:
- Company
- Antiques
- Marketplace
- Search
- Software-as-a-Service
website: https://aura-historia.com
---
