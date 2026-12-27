---
access_model:
  confidence: high
  label: Enterprise, partner-gated
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - https://platform.cardlytics.com/advertisers/docs/api-get-started
  - https://docs.cardlytics.com/ads/v2/integrations/sandbox-quickstart-guide.html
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 0
  name: Cardlytics Agentic Access
  operation_count: 86
  slug: cardlytics-agentic-access
  summary_line: 86 operations · 34 acting
api_count: 4
apis:
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The Ads API from Cardlytics — 10 operation(s) for ads.
  name: Cardlytics Ads API
  phrasing_intents:
  - id: getV7AccountsByAccountIdAdsByAdId
    intent: Get an ad for an account
    question: How do I fetch one ad from my account by its ad ID?
  - id: patchV7AccountsByAccountIdAdsByAdId
    intent: Partially update an ad
    question: Can I change just the name or creative of an ad?
  - id: deleteV7AccountsByAccountIdAdsByAdId
    intent: Delete an ad and its related entities
    question: How do I delete an ad along with its reward and pricing models?
  - id: getV7AdsByAdId
    intent: Get an ad by ad ID
    question: How do I fetch an ad from the ad repository by its ad ID?
  - id: getV7AdsByAdIdRedeemingMerchants
    intent: List merchants redeeming an ad
    question: Which merchants are redeeming a given ad?
  - id: postV7AccountsByAccountIdAdsByAdIdRedeemingMerchants
    intent: Add redeeming merchants to an ad
    question: How do I add new merchants to an ad's redeeming list?
  - id: putV7AccountsByAccountIdAdsByAdIdRedeemingMerchants
    intent: Replace an ad's redeeming merchant list
    question: How do I overwrite the list of merchants redeeming an ad?
  - id: getV7AccountsByAccountIdAds
    intent: List an account's ads
    question: What ads have I built on my account?
  phrasing_ops: 14
  slug: cardlytics-ads-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The ads-controller API from Cardlytics — 1 operation(s) for ads-controller.
  name: Cardlytics Ads Controller API
  phrasing_intents:
  - id: getAds
    intent: Get digital ads for a channel
    question: What digital ads are available on a given channel?
  phrasing_ops: 1
  slug: cardlytics-ads-controller-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The AudienceReach API from Cardlytics — 1 operation(s) for audiencereach.
  name: Cardlytics Audience Reach API
  phrasing_intents:
  - id: postV6AudienceReachCalculateAudienceReach
    intent: Estimate how many people an audience reaches
    question: How many people would my audience reach before I build it?
  phrasing_ops: 1
  slug: cardlytics-audiencereach-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The Audiences API from Cardlytics — 6 operation(s) for audiences.
  name: Cardlytics Audiences API
  phrasing_intents:
  - id: getV8AccountsByAccountIdAudiences
    intent: List an account's saved audiences
    question: Which saved audiences exist for my account?
  - id: postV8AccountsByAccountIdAudiences
    intent: Create a saved audience
    question: How do I save a new audience for my account?
  - id: getV8Audiences
    intent: List all audiences in the repository
    question: What audiences are available across all accounts?
  - id: getV8AccountsByAccountIdAudiencesByAudienceId
    intent: Get an audience for an account
    question: How do I view one audience I built for my account?
  - id: patchV8AccountsByAccountIdAudiencesByAudienceId
    intent: Update an audience on an account
    question: Can I rename an audience I already saved for my account?
  - id: getV8AudiencesByAudienceId
    intent: Get a global audience
    question: How do I look up an audience by ID without an account?
  - id: getV8AccountsByAccountIdAudiencesByAudienceIdValidation
    intent: Validate an account audience
    question: Is my audience valid before saving it?
  - id: getV8AudiencesValidationRuleSet
    intent: Get the audience validation rules
    question: What business rules apply when creating an audience?
  phrasing_ops: 8
  slug: cardlytics-audiences-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The Authentication API from Cardlytics — 1 operation(s) for authentication.
  name: Cardlytics Authentication API
  phrasing_intents:
  - id: postApiV1IdpOauth2Token
    intent: Get an access token with client credentials
    question: How do I get an access token for the partner API using my client ID and secret?
  phrasing_ops: 1
  slug: cardlytics-authentication-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The Campaigns API from Cardlytics — 14 operation(s) for campaigns.
  name: Cardlytics Campaigns API
  phrasing_intents:
  - id: getV7AccountsByAccountIdCampaigns
    intent: List campaigns for an account
    question: Which campaigns are set up under my account?
  - id: postV7AccountsByAccountIdCampaigns
    intent: Create a campaign
    question: How do I create a new campaign with a budget and schedule?
  - id: getV7Campaigns
    intent: List all campaigns across accounts
    question: What campaigns exist across all accounts?
  - id: getV7AccountsByAccountIdCampaignsByCampaignId
    intent: Get one campaign for an account
    question: How do I view a single campaign under my account?
  - id: patchV7AccountsByAccountIdCampaignsByCampaignId
    intent: Update a campaign partially
    question: Can I pause or resume a campaign without touching its other settings?
  - id: deleteV7AccountsByAccountIdCampaignsByCampaignId
    intent: Delete a campaign and its entities
    question: How do I delete a campaign along with its ad groups, ads and audience?
  - id: getV7CampaignsByCampaignId
    intent: Get a campaign by ID
    question: How do I fetch a campaign from the global repository by its ID?
  - id: getV7AccountsByAccountIdCampaignsByCampaignIdDiff
    intent: Compare two versions of a campaign
    question: How do I see what changed between two versions of a campaign?
  phrasing_ops: 17
  slug: cardlytics-campaigns-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The customer-controller API from Cardlytics — 3 operation(s) for customer-controller.
  name: Cardlytics Customer Controller API
  phrasing_intents:
  - id: getRewardsSummary
    intent: Get a customer's rewards summary
    question: How many rewards points does this customer have?
  - id: getCustomerProfile
    intent: Get a customer's profile
    question: What is this customer's profile information?
  - id: getCustomerAdRedemptions
    intent: Get a customer's ad redemptions
    question: Which ads has this customer redeemed?
  phrasing_ops: 3
  slug: cardlytics-customer-controller-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The Geo API from Cardlytics — 6 operation(s) for geo.
  name: Cardlytics Geo API
  phrasing_intents:
  - id: getV6Geo
    intent: Search all geographies
    question: How do I find a city or postal code anywhere in the world?
  - id: postV6Geo
    intent: Bulk search geographies
    question: Can I send many geography criteria in one request?
  - id: getV6GeoCountry
    intent: Search countries
    question: Which countries match a name or code?
  - id: getV6GeoDMA
    intent: Find DMA codes by name
    question: Which DMA codes match a city name?
  - id: getV6GeoLocality
    intent: Find localities by name
    question: Which towns or cities match a name?
  - id: getV6GeoPostalCode
    intent: Find postal codes
    question: What zip codes match a postal code search?
  - id: getV6GeoRegion
    intent: Find regions by name
    question: Which regions match a name?
  phrasing_ops: 7
  slug: cardlytics-geo-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The Merchants API from Cardlytics — 1 operation(s) for merchants.
  name: Cardlytics Merchants API
  phrasing_intents:
  - id: putApiV1PartnerMerchantsByExternalMerchantId
    intent: Create or update a merchant
    question: How do I add a new merchant to Cardlytics using my own merchant ID?
  - id: deleteApiV1PartnerMerchantsByExternalMerchantId
    intent: Delete a merchant
    question: How do I remove a merchant I added through my partner ID?
  phrasing_ops: 2
  slug: cardlytics-merchants-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The Offers API from Cardlytics — 1 operation(s) for offers.
  name: Cardlytics Offers API
  phrasing_intents:
  - id: putApiV1PartnerMerchantsByExternalMerchantIdOffersByExternalOfferId
    intent: Create or update an offer
    question: How do I create an offer at a partner merchant by my own offer ID?
  - id: deleteApiV1PartnerMerchantsByExternalMerchantIdOffersByExternalOfferId
    intent: Delete a merchant offer
    question: How do I remove an offer from a merchant?
  phrasing_ops: 2
  slug: cardlytics-offers-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The PricingModels API from Cardlytics — 3 operation(s) for pricingmodels.
  name: Cardlytics Pricing Models API
  phrasing_intents:
  - id: getV6AccountsByAccountIdPricingModelsByPricingModelId
    intent: Get a pricing model
    question: How do I look up a pricing model by its ID?
  - id: patchV6AccountsByAccountIdPricingModelsByPricingModelId
    intent: Update a pricing model
    question: How do I change the pricing model on a campaign?
  - id: putV6AccountsByAccountIdPricingModelsByPricingModelId
    intent: Replace a pricing model
    question: Can I overwrite a pricing model's fee and cap in one call?
  - id: getV6AccountsByAccountIdAdGroupsByAdGroupIdPricingModels
    intent: Get an ad group's pricing model
    question: Which pricing model is attached to an ad group?
  - id: postV6AccountsByAccountIdPricingModels
    intent: Add a pricing model
    question: How do I add a new pricing model to an account?
  phrasing_ops: 5
  slug: cardlytics-pricingmodels-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The Redemptions API from Cardlytics — 1 operation(s) for redemptions.
  name: Cardlytics Redemptions API
  phrasing_intents:
  - id: getApiV1PartnerRedemptions
    intent: Get the daily redemptions file URL
    question: Where do I download the redemption file for a past day?
  phrasing_ops: 1
  slug: cardlytics-redemptions-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The Reports API from Cardlytics — 1 operation(s) for reports.
  name: Cardlytics Reports API
  phrasing_intents:
  - id: postApiV1PartnerMerchantsByExternalMerchantIdReports
    intent: Get a merchant's performance over a date range
    question: How do I get a partner merchant's aggregated performance metrics over a date range?
  phrasing_ops: 1
  slug: cardlytics-reports-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The Rewards API from Cardlytics — 6 operation(s) for rewards.
  name: Cardlytics Rewards API
  phrasing_intents:
  - id: getV7AccountsByAccountIdRewardsByRewardId
    intent: Get a reward for an account
    question: How do I fetch a specific reward on an account by its ID?
  - id: patchV7AccountsByAccountIdRewardsByRewardId
    intent: Update a reward
    question: Can I change the details of a reward I already added?
  - id: putV7AccountsByAccountIdRewardsByRewardId
    intent: Replace a reward on an account
    question: How do I overwrite a reward on an account with a full reward model?
  - id: getV7RewardsRmsByRmsRewardId
    intent: Get a reward by its RMS ID
    question: How do I look up a reward using its RMS reward ID?
  - id: getV7AccountsByAccountIdAdsByAdIdRewards
    intent: List rewards for an ad on an account
    question: Which rewards are attached to a particular ad on an account?
  - id: getV7AccountsByAccountIdRewardsByRewardIdValidation
    intent: Validate a reward on an account
    question: Can I check a reward on an account against all business rules before saving it?
  - id: getV7RewardsValidationRuleSet
    intent: Get the reward validation rule set
    question: What business rules must a reward pass?
  - id: postV7AccountsByAccountIdRewards
    intent: Add a reward to an account
    question: How do I add a new reward to an account?
  phrasing_ops: 8
  slug: cardlytics-rewards-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The session-controller API from Cardlytics — 1 operation(s) for session-controller.
  name: Cardlytics Session Controller API
  phrasing_intents:
  - id: startSession
    intent: Start a session for a customer
    question: How do I start a session for a customer so they can access their data?
  phrasing_ops: 1
  slug: cardlytics-session-controller-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The Ad Groups API from Cardlytics — 8 operation(s) for ad groups.
  name: Cardlytics Ad Groups API
  phrasing_intents:
  - id: postV6AccountsByAccountIdAdGroupsByAdGroupIdClone
    intent: Clone an ad group and its ads and audiences
    question: How do I copy an ad group I already built with its ads and audience?
  - id: postV6AccountsByAccountIdAdGroupsByAdGroupIdDuplicate
    intent: Duplicate an ad group as a new ad group
    question: How do I make a duplicate ad group so I can change one aspect?
  - id: getV6AccountsByAccountIdAdGroupsByAdGroupId
    intent: Get an ad group
    question: What targeting and pricing does an ad group have?
  - id: patchV6AccountsByAccountIdAdGroupsByAdGroupId
    intent: Partial update to an ad group
    question: Can I change just the bid on an ad group without resending the others?
  - id: deleteV6AccountsByAccountIdAdGroupsByAdGroupId
    intent: Delete an ad group and its ads
    question: How do I remove an ad group and its ads?
  - id: getV6AdGroupsByAdGroupId
    intent: Get an ad group by ID
    question: Can I fetch an ad group by its ID without an account?
  - id: getV6AccountsByAccountIdAdGroups
    intent: List an account's ad groups
    question: Which ad groups belong to my account?
  - id: postV6AccountsByAccountIdAdGroups
    intent: Create an ad group
    question: How do I create a new ad group?
  phrasing_ops: 11
  slug: cardlytics-ad-groups-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The Audit Logs API from Cardlytics — 1 operation(s) for audit logs.
  name: Cardlytics Audit Logs API
  phrasing_intents:
  - id: getV5AccountsByAccountIdAuditLogs
    intent: List audit log entries for an account
    question: Who changed what in my account's campaigns recently?
  phrasing_ops: 1
  slug: cardlytics-audit-logs-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The Purchase Categories API from Cardlytics — 2 operation(s) for purchase categories.
  name: Cardlytics Purchase Categories API
  phrasing_intents:
  - id: getV6PurchaseCategoriesByPurchaseCategoryId
    intent: Look up a purchase category by ID
    question: What does a single purchase category cover?
  - id: getV6PurchaseCategories
    intent: List all purchase categories
    question: What purchase categories are available?
  phrasing_ops: 2
  slug: cardlytics-purchase-categories-api
artifact_total: 34
asyncapis:
- description: ''
  name: Cardlytics Publisher Webhooks
  slug: cardlytics-publisher-webhooks
collections:
- collection_type: open
  name: Campaign Build API
  slug: open-cardlytics-campaign-build-api
- collection_type: open
  name: partner-api
  slug: open-cardlytics-partner-api
- collection_type: open
  name: OpenAPI definition
  slug: open-cardlytics-publisher-api
common:
- group: other
  href: https://artifacts.apis.io/cardlytics/capabilities/cardlytics-capability-edges.yml
  title: Cardlytics Business Capability Map
  type: CapabilityMap
  url: capabilities/cardlytics-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/cardlytics/overlays/cardlytics-partner-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cardlytics-partner-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cardlytics/overlays/cardlytics-campaign-build-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cardlytics-campaign-build-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cardlytics/overlays/cardlytics-publisher-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cardlytics-publisher-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cardlytics/agentic-access/cardlytics-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cardlytics-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cardlytics/scopes/cardlytics-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cardlytics-scopes.yml
- group: auth
  href: https://artifacts.apis.io/cardlytics/authentication/cardlytics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cardlytics-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cardlytics/security/cardlytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cardlytics-domain-security.yml
- group: design
  href: https://artifacts.apis.io/cardlytics/conventions/cardlytics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cardlytics-conventions.yml
- group: design
  href: https://artifacts.apis.io/cardlytics/errors/cardlytics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cardlytics-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cardlytics/lifecycle/cardlytics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cardlytics-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.cardlytics.com/sdk/unified-sdk-releases.html
- group: operate
  href: https://artifacts.apis.io/cardlytics/changelog/cardlytics-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cardlytics-changelog.yml
- group: operate
  href: https://artifacts.apis.io/cardlytics/rate-limits/cardlytics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cardlytics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cardlytics/plans/cardlytics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cardlytics-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/cardlytics/sandbox/cardlytics-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cardlytics-sandbox.yml
- group: build
  href: https://artifacts.apis.io/cardlytics/packages/cardlytics-packages.yml
  title: ''
  type: Packages
  url: packages/cardlytics-packages.yml
- group: build
  href: https://artifacts.apis.io/cardlytics/packages/cardlytics-packages.yml
  title: ''
  type: SDKs
  url: packages/cardlytics-packages.yml
- group: design
  href: https://artifacts.apis.io/cardlytics/components/cardlytics-components.yml
  title: ''
  type: Components
  url: components/cardlytics-components.yml
- group: design
  href: https://artifacts.apis.io/cardlytics/data-model/cardlytics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cardlytics-data-model.yml
- group: design
  href: https://artifacts.apis.io/cardlytics/conformance/cardlytics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cardlytics-conformance.yml
- group: design
  href: https://artifacts.apis.io/cardlytics/asyncapi/cardlytics-publisher-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cardlytics-publisher-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/cardlytics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/cardlytics/llms/cardlytics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cardlytics-llms.txt
- group: agent
  href: https://artifacts.apis.io/cardlytics/well-known/cardlytics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cardlytics-well-known.yml
- group: other
  title: ''
  type: APICatalog
  url: https://platform.cardlytics.com/.well-known/api-catalog
- group: company
  title: ''
  type: Website
  url: https://www.cardlytics.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.cardlytics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://platform.cardlytics.com/
- group: docs
  title: ''
  type: APIReference
  url: https://platform.cardlytics.com/advertisers/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://platform.cardlytics.com/advertisers/docs/api-get-started
- group: start
  title: ''
  type: Login
  url: https://platform.cardlytics.com/
- group: company
  title: ''
  type: Blog
  url: https://www.cardlytics.com/research-and-insights/browse-all-articles
- group: operate
  title: ''
  type: Support
  url: https://www.cardlytics.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cardlytics.com/master-advertiser-terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cardlytics.com/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.cardlytics.com/trust-center
- group: auth
  title: ''
  type: Compliance
  url: https://www.cardlytics.com/trust-center
- group: other
  href: https://artifacts.apis.io/cardlytics/privacy/cardlytics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cardlytics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cardlytics/compliance/cardlytics-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cardlytics-compliance.yml
created: '2026-07-17'
description: 'Cardlytics is a commerce media platform that uses first-party purchase data from its financial-institution partners to help advertisers reach consumers inside banking apps with card-linked offers and measurable, closed-loop attribution. Advertisers plan, launch, and measure card-linked campaigns through Ads Manager and advertiser APIs, while banks and neobanks (publishers) embed Merchant Offers and the Cardlytics Rewards Platform into their digital channels via publisher APIs and SDKs. The company also operates the Dosh card-linked network and the Bridg offline purchase-intelligence business, giving advertisers person-level measurement across online and in-store spend. Cardlytics publishes three OpenAPI 3.0.1 definitions through its ReadMe developer hub — a Partner API for advertiser merchant and offer ingestion, reporting and a daily redemption feed; a Campaign Build API covering the Ads Manager campaign object model; and a Publisher API v2 for the bank-side rewards experience
  — alongside iOS, Android and web SDKs. Nothing is self-service: every credential is issued by an account manager under a partner agreement, and the API hosts answer 403 to anonymous callers. Cardlytics is a public company (NASDAQ: CDLX) and its platform is an enterprise, partnership-based product rather than a self-service developer API.'
finops:
- has_sources: true
  method: derived
  name: Cardlytics Finops
  primary_unit: ''
  service_category: ''
  slug: cardlytics-finops
  template: true
image: https://cdn.prod.website-files.com/647efc90c29ecb765fcd4f1a/6481aadd2b75cd4512df022a_cardlytics_open_graph_01.png
layout: provider
modified: '2026-08-12'
name: Cardlytics
nav: Providers
network: true
overview: 'Cardlytics publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Ads API, Ads Controller API, Audience Reach API, and 15 more. Tagged areas include Company, Advertising, Commerce Media, Card-Linked Offers, and Purchase Intelligence.


  The Cardlytics catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Cardlytics'' developer surface includes authentication, changelog, sandbox, documentation, API reference, getting-started guide, engineering blog, and 33 more developer resources.'
plans:
- name: Cardlytics Plans Pricing
  plan_count: 0
  slug: cardlytics-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 4
  name: Cardlytics Rate Limits
  slug: cardlytics-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Cardlytics API Rules
  rule_count: 49
  severity_counts:
    error: 37
    hint: 0
    info: 4
    warn: 8
  slug: cardlytics-rules
scopes:
- name: Cardlytics Scopes
  scope_count: 4
  slug: cardlytics-scopes
  summary_line: 4 scopes · clientCredentials/authorizationCode/custom
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.86
      facet: regulatory
      mean: 20.4
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 49.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.55
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 50.5
    developer_ergonomics: 56.4
    discoverability: 89.3
    operational_transparency: 50.0
  previous_composite: 52.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 44.4
      derived: 0
      marker_coverage: 0.0
      total: 18
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: sox
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/cardlytics/cardlytics-2026-07-25T204515.png
security:
- kind: authentication
  name: Cardlytics Authentication
  slug: cardlytics-authentication
  summary_line: oauth2/mutualTLS/http/custom-session-token · 6 schemes
- kind: domain-security
  name: Cardlytics Domain Security
  slug: cardlytics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Cardlytics Trust Center
  slug: cardlytics-trust-center
  summary_line: SOC 1, SOC 2, SOX
skill_count: 3
skills:
- name: Ingest merchants and offers into Cardlytics
  slug: cardlytics-ingest-merchants-and-offers
  url: https://artifacts.apis.io/cardlytics/skills/cardlytics-ingest-merchants-and-offers.md
- name: Pull Cardlytics performance reports and reconcile daily redemptions
  slug: cardlytics-report-and-reconcile-redemptions
  url: https://artifacts.apis.io/cardlytics/skills/cardlytics-report-and-reconcile-redemptions.md
- name: Serve Cardlytics offers to a bank customer
  slug: cardlytics-serve-offers-to-a-customer
  url: https://artifacts.apis.io/cardlytics/skills/cardlytics-serve-offers-to-a-customer.md
slug: cardlytics
tags:
- Company
- Advertising
- Commerce Media
- Card-Linked Offers
- Purchase Intelligence
- Financial Services
- Loyalty and Rewards
- Marketing
- Banking
- Retail Media
- Attribution
- Offers
website: https://www.cardlytics.com/
---
