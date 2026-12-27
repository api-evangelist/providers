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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 1
  name: SmartNews Agentic Access
  operation_count: 46
  slug: smartnews-agentic-access
  summary_line: 46 operations · 21 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://ads.smartnews.com
  baseurl_source: declared
  description: The ad API from SmartNews — 3 operation(s) for ad.
  name: SmartNews Ad API
  phrasing_intents:
  - id: getAdsByAdGroupPaginated
    intent: List the ads in an ad group
    question: Which ads are in a particular ad group?
  - id: postAd
    intent: Create an ad in an ad group
    question: How do I create a new ad inside an ad group?
  - id: getAdsPaginated
    intent: List all ads in an ad account
    question: What ads exist across my whole ad account?
  - id: getAdById
    intent: Get one ad
    question: How do I look up a single ad by id?
  - id: patchAdById
    intent: Update an ad
    question: How do I change an ad's headline or description after it's submitted?
  - id: deleteAdById
    intent: Delete an ad
    question: How do I delete an ad I no longer want?
  phrasing_ops: 6
  slug: smartnews-ad-api
- baseURL: https://ads.smartnews.com
  baseurl_source: declared
  description: The ad-group API from SmartNews — 4 operation(s) for ad-group.
  name: SmartNews Ad Group API
  phrasing_intents:
  - id: getAdGroupsByCampaignPaginated
    intent: List ad groups in a campaign
    question: Which ad groups belong to a particular campaign?
  - id: postAdGroup
    intent: Create an ad group
    question: How do I create a new ad group inside a campaign?
  - id: getAdGroupsPaginated
    intent: List ad groups across an account
    question: What ad groups exist across my whole ad account?
  - id: getAdGroupById
    intent: Get one ad group
    question: What are the settings of a single ad group?
  - id: patchAdGroupById
    intent: Update an ad group
    question: Can I rename an existing ad group?
  - id: deleteAdGroupById
    intent: Delete an ad group and its ads
    question: How do I delete an ad group along with its ads?
  - id: getAdGroupsByCustomAudience
    intent: List ad groups using a custom audience
    question: Which ad groups target a given custom audience?
  phrasing_ops: 7
  slug: smartnews-ad-group-api
- baseURL: https://ads.smartnews.com
  baseurl_source: declared
  description: The article category API from SmartNews — 1 operation(s) for article category.
  name: SmartNews article category API
  phrasing_intents:
  - id: getAllArticleCategories
    intent: List article categories for targeting
    question: What article categories can I target ads against?
  phrasing_ops: 1
  slug: smartnews-article-category-api
- baseURL: https://ads.smartnews.com
  baseurl_source: declared
  description: The campaign API from SmartNews — 2 operation(s) for campaign.
  name: SmartNews Campaign API
  phrasing_intents:
  - id: getCampaignsPaginated
    intent: List campaigns in an ad account
    question: Which campaigns are running in my ad account?
  - id: postCampaigns
    intent: Create a campaign
    question: How do I create a new campaign to drive traffic or sales?
  - id: getCampaignById
    intent: Get a campaign
    question: What are the settings of one campaign?
  - id: patchCampaignById
    intent: Update a campaign
    question: Can I change a campaign's daily budget or end date?
  - id: deleteCampaignById
    intent: Delete a campaign
    question: How do I delete a campaign and all its ad groups and ads?
  phrasing_ops: 5
  slug: smartnews-campaign-api
- baseURL: https://ads.smartnews.com
  baseurl_source: declared
  description: The catalog API from SmartNews — 4 operation(s) for catalog.
  name: SmartNews Catalog API
  phrasing_intents:
  - id: listBusinessCatalogs
    intent: List a business's product catalogs
    question: Which product catalogs does a business have?
  - id: createBusinessCatalog
    intent: Create a product catalog
    question: How do I create a catalog for a business?
  - id: getBusinessCatalog
    intent: Get a product catalog
    question: What are the details of one catalog?
  - id: updateBusinessCatalog
    intent: Update a product catalog
    question: Can I change the pixel tag on an existing catalog?
  - id: listCatalogProductSets
    intent: List a catalog's product sets
    question: What product sets are configured in a catalog?
  - id: createCatalogProductSet
    intent: Create a product set in a catalog
    question: How do I group products into a set in a catalog?
  - id: getCatalogProductSet
    intent: Get a product set in a catalog
    question: What rules does a product set use?
  - id: updateCatalogProductSet
    intent: Update a product set in a catalog
    question: Can I change the matching rule of an existing product set?
  phrasing_ops: 8
  slug: smartnews-catalog-api
- baseURL: https://ads.smartnews.com
  baseurl_source: declared
  description: The channel alias label API from SmartNews — 1 operation(s) for channel alias label.
  name: SmartNews channel alias label API
  phrasing_intents:
  - id: getAllChannelAliasLabels
    intent: List channel alias labels
    question: What channel alias labels are available for my SmartNews account?
  phrasing_ops: 1
  slug: smartnews-channel-alias-label-api
- baseURL: https://ads.smartnews.com
  baseurl_source: declared
  description: The custom-audience API from SmartNews — 4 operation(s) for custom-audience.
  name: SmartNews Custom Audience API
  phrasing_intents:
  - id: listCustomAudience
    intent: List custom audiences
    question: Which custom audiences exist in my ad account?
  - id: createCustomAudience
    intent: Create a custom audience
    question: How do I build a custom audience from web activity or ads engagement?
  - id: getCustomAudience
    intent: Get a custom audience
    question: What rules make up a specific custom audience?
  - id: updateCustomAudience
    intent: Update a custom audience
    question: Can I change the rules of an existing custom audience?
  - id: deleteCustomAudience
    intent: Delete a custom audience
    question: How do I delete a custom audience?
  - id: getAdGroupsByCustomAudience
    intent: Find ad groups using an audience
    question: Which ad groups are currently targeting a given custom audience?
  - id: postAudienceIdListFile
    intent: Upload an audience ID list file
    question: How do I upload a list of user IDs to use as an audience?
  phrasing_ops: 7
  slug: smartnews-custom-audience-api
- baseURL: https://ads.smartnews.com
  baseurl_source: declared
  description: The developer-app API from SmartNews — 1 operation(s) for developer-app.
  name: SmartNews Developer App API
  phrasing_intents:
  - id: getAdAccountsByDeveloperAppId
    intent: List ad accounts for my developer app
    question: Which ad accounts are linked to my developer app?
  phrasing_ops: 1
  slug: smartnews-developer-app-api
- baseURL: https://ads.smartnews.com
  baseurl_source: declared
  description: The insights API from SmartNews — 2 operation(s) for insights.
  name: SmartNews Insights API
  phrasing_intents:
  - id: getInsightsV3
    intent: Get metadata and metrics for campaigns, ad groups or ads
    question: How do I get daily spend and impressions for each ad in an ad account?
  - id: getAggregatedInsightsV3
    intent: Get aggregated totals for campaigns, ad groups or ads
    question: Can I get total conversions for an ad account across all its campaigns?
  phrasing_ops: 2
  slug: smartnews-insights-api
- baseURL: https://ads.smartnews.com
  baseurl_source: declared
  description: The interests API from SmartNews — 1 operation(s) for interests.
  name: SmartNews Interests API
  phrasing_intents:
  - id: getAllIABInterestCategories
    intent: List IAB interest categories for targeting
    question: Which IAB interest categories can I target ads at?
  phrasing_ops: 1
  slug: smartnews-interests-api
- baseURL: https://ads.smartnews.com
  baseurl_source: declared
  description: The locations API from SmartNews — 1 operation(s) for locations.
  name: SmartNews Locations API
  phrasing_intents:
  - id: getLocations
    intent: List locations for a region
    question: Which prefectures and cities are available for location targeting in Japan?
  phrasing_ops: 1
  slug: smartnews-locations-api
- baseURL: https://ads.smartnews.com
  baseurl_source: declared
  description: The media-file API from SmartNews — 1 operation(s) for media-file.
  name: SmartNews Media File API
  phrasing_intents:
  - id: getMediaFiles
    intent: List media files in an ad account
    question: What images and videos have I uploaded to my ad account?
  - id: postMedia
    intent: Upload a media file for ads
    question: How do I upload an image or video to use in my ad creatives?
  phrasing_ops: 2
  slug: smartnews-media-file-api
- baseURL: https://ads.smartnews.com
  baseurl_source: declared
  description: The pixel API from SmartNews — 2 operation(s) for pixel.
  name: SmartNews Pixel API
  phrasing_intents:
  - id: getPixelList
    intent: List pixels linked to an ad account
    question: Which conversion pixels are linked to my ad account?
  - id: getPixelDetail
    intent: Get a pixel tag's details
    question: What are the settings of one pixel tag in my ad account?
  phrasing_ops: 2
  slug: smartnews-pixel-api
- description: Server-to-server conversion event ingestion for SmartNews Ads. Advertisers POST self-attributed web and app conversions (35 event names including Purchase, AddToCart, Lead, Install and SignUp) to Smar
  name: SmartNews Ads Conversion API
  slug: smartnews-conversion-api
- baseURL: https://ads.smartnews.com
  baseurl_source: declared
  description: The smart view article keyword API from SmartNews — 1 operation(s) for smart view article keyword.
  name: SmartNews smart view article keyword API
  phrasing_intents:
  - id: postSearchSmartViewArticleKeywords
    intent: Suggest SmartView article keywords for autocomplete
    question: How do I get SmartView article keyword suggestions for a list of search terms?
  phrasing_ops: 1
  slug: smartnews-smart-view-article-keyword-api
- baseURL: https://ads.smartnews.com
  baseurl_source: declared
  description: The oauth API from SmartNews — 2 operation(s) for oauth.
  name: SmartNews OAUTH API
  phrasing_intents:
  - id: generateAccessToken
    intent: Generate an access token for a developer app
    question: How do I get an access token for my developer application?
  - id: revokeAccessToken
    intent: Revoke all access tokens for a developer app
    question: How do I invalidate every access token issued to my developer application?
  phrasing_ops: 2
  slug: smartnews-oauth-api
artifact_total: 42
collections:
- collection_type: open
  name: SmartNews Marketing ad API
  slug: open-smartnews-ad-api
- collection_type: open
  name: SmartNews Marketing ad ad-group API
  slug: open-smartnews-ad-group-api
- collection_type: open
  name: SmartNews Marketing ad article category API
  slug: open-smartnews-article-category-api
- collection_type: open
  name: SmartNews Marketing ad campaign API
  slug: open-smartnews-campaign-api
- collection_type: open
  name: SmartNews Marketing ad catalog API
  slug: open-smartnews-catalog-api
- collection_type: open
  name: SmartNews Marketing ad channel alias label API
  slug: open-smartnews-channel-alias-label-api
- collection_type: open
  name: SmartNews Marketing ad custom-audience API
  slug: open-smartnews-custom-audience-api
- collection_type: open
  name: SmartNews Marketing ad developer-app API
  slug: open-smartnews-developer-app-api
- collection_type: open
  name: SmartNews Marketing ad insights API
  slug: open-smartnews-insights-api
- collection_type: open
  name: SmartNews Marketing ad interests API
  slug: open-smartnews-interests-api
- collection_type: open
  name: SmartNews Marketing ad locations API
  slug: open-smartnews-locations-api
- collection_type: open
  name: SmartNews Marketing ad media-file API
  slug: open-smartnews-media-file-api
- collection_type: open
  name: SmartNews Marketing ad oauth API
  slug: open-smartnews-oauth-api
- collection_type: open
  name: SmartNews Marketing ad pixel API
  slug: open-smartnews-pixel-api
- collection_type: open
  name: SmartNews Marketing ad smart view article keyword API
  slug: open-smartnews-smart-view-article-keyword-api
common:
- group: other
  href: https://artifacts.apis.io/smartnews/capabilities/smartnews-capability-edges.yml
  title: SmartNews Business Capability Map
  type: CapabilityMap
  url: capabilities/smartnews-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/smartnews/overlays/smartnews-marketing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/smartnews-marketing-overlay.yaml
- group: operate
  href: https://artifacts.apis.io/smartnews/rate-limits/smartnews-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/smartnews-rate-limits.yml
- group: auth
  title: ''
  type: Security
  url: https://www.smartnews.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/smartnews/well-known/smartnews-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/smartnews-security.txt
- group: agent
  href: https://artifacts.apis.io/smartnews/well-known/smartnews-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smartnews-well-known.yml
- group: auth
  href: https://artifacts.apis.io/smartnews/security/smartnews-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/smartnews-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/smartnews/security/smartnews-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartnews-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/smartnews/agentic-access/smartnews-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smartnews-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/smartnews/authentication/smartnews-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smartnews-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.smartnews.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ads.smartnews.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://ads.smartnews.com/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://ads.smartnews.com/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://help-ads.smartnews.com/en/item-4207/
- group: operate
  title: ''
  type: Support
  url: https://help-ads.smartnews.com/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ads.smartnews.com/developers/tos-en.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/smartnews
- group: start
  title: ''
  type: SignUp
  url: https://ads.smartnews.com/
- group: docs
  href: https://artifacts.apis.io/smartnews/openapi/_original/smartnews-marketing-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/smartnews-marketing-openapi.json
- group: design
  href: https://artifacts.apis.io/smartnews/conventions/smartnews-conventions.yml
  title: ''
  type: Conventions
  url: conventions/smartnews-conventions.yml
- group: design
  href: https://artifacts.apis.io/smartnews/errors/smartnews-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/smartnews-problem-types.yml
- group: design
  href: https://artifacts.apis.io/smartnews/lifecycle/smartnews-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/smartnews-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/smartnews/changelog/smartnews-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/smartnews-changelog.yml
- group: design
  href: https://artifacts.apis.io/smartnews/conformance/smartnews-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smartnews-conformance.yml
- group: design
  href: https://artifacts.apis.io/smartnews/data-model/smartnews-data-model.yml
  title: ''
  type: DataModel
  url: data-model/smartnews-data-model.yml
- group: agent
  href: https://artifacts.apis.io/smartnews/mcp/smartnews-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/smartnews-mcp.yml
- group: build
  href: https://artifacts.apis.io/smartnews/packages/smartnews-packages.yml
  title: ''
  type: Packages
  url: packages/smartnews-packages.yml
- group: agent
  href: https://artifacts.apis.io/smartnews/llms/smartnews-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smartnews-llms.txt
- group: agent
  href: https://artifacts.apis.io/smartnews/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  href: https://artifacts.apis.io/smartnews/sandbox/smartnews-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/smartnews-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/smartnews/plans/smartnews-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smartnews-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/smartnews/vocabulary/smartnews-conversion-events.yml
  title: ''
  type: Vocabulary
  url: vocabulary/smartnews-conversion-events.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://ads.smartnews.com/developers/#section/How-to-Upgrade-From-Marketing-API-v2-to-v3
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smartnews.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://developer.smartnews.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://developer.smartnews.com/blog/feed
- group: commercial
  href: https://artifacts.apis.io/smartnews/terms/smartnews-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/smartnews-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/smartnews/privacy/smartnews-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/smartnews-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/smartnews/deprecation/smartnews-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/smartnews-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/smartnews/eligibility/smartnews-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/smartnews-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/smartnews/data-license/smartnews-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/smartnews-data-license.yml
created: '2026-07-17'
description: SmartNews is a news-discovery company whose consumer app ranks and delivers news to tens of millions of readers in Japan and the United States. For developers it operates the SmartNews Ads platform and publishes the SmartNews Marketing API (v3) — a REST API for programmatically managing advertising campaigns, ad groups, ads, media files, custom audiences, conversion pixels, and Business Manager product catalogs, plus an Insights API for performance reporting. The API uses OAuth 2.0 bearer (JWT) access tokens and is documented with a public OpenAPI 3.0 reference and an official API-spec repository.
finops:
- has_sources: true
  method: derived
  name: SmartNews Finops
  primary_unit: ''
  service_category: ''
  slug: smartnews-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/smartnews.png
layout: provider
modified: '2026-08-13'
name: SmartNews
nav: Providers
network: true
overview: 'SmartNews publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Ad API, Ad Group API, article category API, and 13 more. Tagged areas include Company, Consumer, News, Advertising, and AdTech.


  The SmartNews catalog on APIs.io includes 1 Spectral governance ruleset.


  SmartNews'' developer surface includes authentication, documentation, API reference, getting-started guide, support, signup flow, changelog, and 35 more developer resources.'
plans:
- name: SmartNews Plans Pricing
  plan_count: 0
  slug: smartnews-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: SmartNews Rate Limits
  slug: smartnews-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: SmartNews API Rules
  rule_count: 62
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 11
  slug: smartnews-rules
score:
  band: strong
  composite: 55.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.27
  coverage:
    artifact_dirs: 41
    catalog_earned: 54.5
    catalog_earned_first_party: 13.0
    catalog_gap: 60.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 33.3
    contract_quality: 58.6
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 54.8
  previous_composite: 55.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/smartnews/smartnews-2026-08-17T081937.png
security:
- kind: authentication
  name: SmartNews Authentication
  slug: smartnews-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SmartNews Domain Security
  slug: smartnews-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SmartNews Vulnerability Disclosure
  slug: smartnews-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: Build and target a SmartNews custom audience
  slug: smartnews-custom-audience
  url: https://artifacts.apis.io/smartnews/skills/smartnews-custom-audience.md
- name: Launch a SmartNews ad campaign
  slug: smartnews-launch-campaign
  url: https://artifacts.apis.io/smartnews/skills/smartnews-launch-campaign.md
- name: Report on SmartNews ad performance
  slug: smartnews-report-insights
  url: https://artifacts.apis.io/smartnews/skills/smartnews-report-insights.md
slug: smartnews
tags:
- Company
- Consumer
- News
- Advertising
- AdTech
- Marketing
- Media
- Campaign Management
website: https://www.smartnews.com
---
