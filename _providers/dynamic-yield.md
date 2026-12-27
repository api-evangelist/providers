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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Dynamic Yield Agentic Access
  operation_count: 23
  slug: dynamic-yield-agentic-access
  summary_line: 23 operations · 19 acting
api_count: 3
apis:
- description: Server-side Experience APIs and related product APIs for personalization, recommendations, event collection, product catalog sync, search, and the Shopping Muse AI assistant. Authenticated with a DY-A
  name: Dynamic Yield Experience OS API
  slug: dynamic-yield-experience-os-api
- baseURL: https://dy-api.com
  baseurl_source: declared
  description: API-only mode endpoints, for users who want to use the Experience APIs without using the full Experience OS features. In API-only mode, you are responsible for generating user and session IDs, and for
  name: Dynamic Yield API only API
  phrasing_intents:
  - id: reporting-engagement-2
    intent: Report a click on a variation
    question: How do I record a user clicking on a variation in API-only mode?
  - id: reporting-events-api-only
    intent: Report a user event
    question: How do I report a custom event for a user in API-only mode?
  - id: reporting-pageviews-api-only
    intent: Report a pageview without choosing variations
    question: How do I report a pageview without picking variations for campaigns?
  - id: choosing-variations-api-only
    intent: Choose variations for campaigns
    question: How do I get the variation a user should see for a campaign?
  phrasing_ops: 4
  slug: dynamic-yield-api-only-api
- baseURL: https://dy-api.com
  baseurl_source: declared
  description: Serve user experience and track user interactions.
  name: Dynamic Yield Experience APIs API
  phrasing_intents:
  - id: trackEngagement
    intent: Report a user click on a variation
    question: How do I record that a shopper clicked on a variation?
  - id: trackEvents
    intent: Report a user event
    question: How do I send a custom event for a shopper?
  - id: trackPageviews
    intent: Report a pageview without choosing variations
    question: How do I send a pageview without picking any campaign variations?
  - id: shoppingMuse
    intent: Get Shopping Muse variations
    question: How do I get a contextual Shopping Muse response for a shopper?
  - id: browse
    intent: Get variations for category pages
    question: How do I get personalized variations for a category page?
  - id: chooseVariations
    intent: Get chosen variations for campaigns
    question: How do I get the variation a shopper actually saw for a campaign?
  - id: search
    intent: Get search variations for Semantic or Visual Search
    question: How do I get Semantic Search variations for a shopper's query?
  - id: suggest
    intent: Get autosuggest variations
    question: How do I get autosuggest results for a shopper's search term?
  phrasing_ops: 8
  slug: dynamic-yield-experience-apis-api
- baseURL: https://dy-api.com
  baseurl_source: declared
  description: Update and monitor product data.
  name: Dynamic Yield Product Data API
  phrasing_intents:
  - id: updateAddOnsFeed
    intent: Update product add-ons for a restaurant section
    question: How do I update the add-ons feed for my restaurant section?
  - id: reportOutages
    intent: Report product outages in restaurant stores
    question: How do I report that products are unavailable in some of my restaurant stores?
  - id: updateBranchFeed
    intent: Update a branch's product feed
    question: How do I push a branch-level inventory update?
  - id: updateProductFeed
    intent: Update a product feed with changes
    question: How do I sync only the changed items in a large product feed?
  - id: trackTransactionStatusWholeTransaction
    intent: Track a product feed transaction
    question: Has my product feed update transaction finished?
  - id: trackTransactionStatusSpecificItem
    intent: Track one item in a product feed transaction
    question: Did a specific product in my feed update succeed?
  phrasing_ops: 6
  slug: dynamic-yield-product-data-api
- baseURL: https://dy-api.com
  baseurl_source: declared
  description: Retrieve user affinity data.
  name: Dynamic Yield Profile Anywhere API
  phrasing_intents:
  - id: profileAnywhere
    intent: Get a user's affinity profile
    question: How do I get a user's affinity data for personalization across touchpoints?
  phrasing_ops: 1
  slug: dynamic-yield-profile-anywhere-api
- baseURL: https://dy-api.com
  baseurl_source: declared
  description: Update user data.
  name: Dynamic Yield User Data API
  phrasing_intents:
  - id: updateReconnectOptIn
    intent: Opt a user in to a channel
    question: How do I opt a user back in to a channel for push notifications?
  - id: updateReconnectOptOut
    intent: Opt a user out of a channel
    question: How do I stop a user from receiving push on a channel?
  - id: externalEvents
    intent: Track user events by user ID
    question: How do I track a user's offline activity when I don't have their dyid?
  - id: userDataApi
    intent: Update user data on demand
    question: Can I update user data on demand instead of waiting for a feed?
  phrasing_ops: 4
  slug: dynamic-yield-user-data-api-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/dynamic-yield/capabilities/dynamic-yield-capability-edges.yml
  title: Dynamic Yield Business Capability Map
  type: CapabilityMap
  url: capabilities/dynamic-yield-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dynamic-yield/agentic-access/dynamic-yield-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dynamic-yield-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/dynamic-yield/rules/dynamic-yield-rules.yml
  title: ''
  type: Spectral
  url: rules/dynamic-yield-rules.yml
- group: design
  href: https://artifacts.apis.io/dynamic-yield/json-ld/dynamic-yield-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dynamic-yield-context.jsonld
- group: design
  href: https://artifacts.apis.io/dynamic-yield/vocabulary/dynamic-yield-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dynamic-yield-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dynamic-yield/data-model/dynamic-yield-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dynamic-yield-data-model.yml
- group: design
  href: https://artifacts.apis.io/dynamic-yield/errors/dynamic-yield-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dynamic-yield-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/dynamic-yield/mcp/dynamic-yield-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dynamic-yield-mcp.yml
- group: other
  href: https://artifacts.apis.io/dynamic-yield/hosts/dynamic-yield-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dynamic-yield-hosts.yml
- group: other
  href: https://artifacts.apis.io/dynamic-yield/vendors/dynamic-yield-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dynamic-yield-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dynamic-yield/security/dynamic-yield-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dynamic-yield-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dynamicyield.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dy.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://dy.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://dy.dev/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://dy.dev/docs/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://dy.dev/changelog
- group: operate
  title: ''
  type: Support
  url: https://support.dynamicyield.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.dynamicyield.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DynamicYield
- group: start
  title: ''
  type: Login
  url: https://marketing.dynamicyield.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dynamicyield.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dynamicyield.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/dynamic-yield/authentication/dynamic-yield-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dynamic-yield-authentication.yml
- group: build
  href: https://artifacts.apis.io/dynamic-yield/packages/dynamic-yield-packages.yml
  title: ''
  type: Packages
  url: packages/dynamic-yield-packages.yml
- group: build
  href: https://artifacts.apis.io/dynamic-yield/packages/dynamic-yield-packages.yml
  title: ''
  type: SDKs
  url: packages/dynamic-yield-packages.yml
- group: design
  href: https://artifacts.apis.io/dynamic-yield/conventions/dynamic-yield-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dynamic-yield-conventions.yml
- group: design
  href: https://artifacts.apis.io/dynamic-yield/lifecycle/dynamic-yield-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dynamic-yield-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/dynamic-yield/changelog/dynamic-yield-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dynamic-yield-changelog.yml
- group: design
  href: https://artifacts.apis.io/dynamic-yield/conformance/dynamic-yield-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dynamic-yield-conformance.yml
created: '2026-07-17'
description: Dynamic Yield (a Mastercard company) is an experience optimization and personalization platform — branded "Experience OS" — used by retail, eCommerce, media, travel, and financial-services brands to individualize content, product recommendations, offers, search, and messaging across web, mobile app, email, and kiosk channels. The platform is MACH Alliance certified (microservices-based, API-first, cloud-native, headless) and exposes server-side Experience APIs (choose/collect for personalization and event tracking), a Product Feed / catalog API, a User Event API, Recommendation APIs, a Search API (query, pagination, filtering, sorting, autosuggest), and the Shopping Muse AI shopping-assistant API, alongside client-side script snippets and native mobile SDKs for iOS (Swift), Android (Kotlin), and React Native. Developer documentation, API reference, and a quarterly technical changelog are published at dy.dev. This profile was surfaced as a Bessemer Venture Partners portfolio
  company and enriched by the API Evangelist pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dynamic-yield.png
jsonld:
- class_count: 120
  name: Dynamic Yield Context
  property_count: 101
  slug: dynamic-yield-context
layout: provider
mcp_servers:
- description: Remote MCP server at dy.dev over HTTP.
  name: Dynamic Yield MCP Server
  slug: dynamic-yield
modified: '2026-07-18'
name: Dynamic Yield
nav: Providers
network: true
overview: 'Dynamic Yield publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including API only API, Experience APIs API, Product Data API, and 3 more. Tagged areas include Company, Cloud, Personalization, Experience Optimization, and Recommendations.


  The Dynamic Yield catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dynamic Yield''s developer surface includes documentation, API reference, getting-started guide, changelog, support, engineering blog, authentication, and 23 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Dynamic Yield API Rules
  rule_count: 16
  severity_counts:
    error: 12
    hint: 0
    info: 2
    warn: 2
  slug: dynamic-yield-rules
score:
  band: developing
  composite: 43.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.04
  coverage:
    artifact_dirs: 29
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 35.6
    contract_quality: 71.3
    developer_ergonomics: 60.5
    discoverability: 73.3
    operational_transparency: 4.8
  previous_composite: 43.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dynamic-yield/dynamic-yield-2026-07-25T212557.png
security:
- kind: authentication
  name: Dynamic Yield Authentication
  slug: dynamic-yield-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Dynamic Yield Domain Security
  slug: dynamic-yield-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dynamic-yield
tags:
- Company
- Cloud
- Personalization
- Experience Optimization
- Recommendations
- A/B Testing
- Search
- E-Commerce
- Retail
- Machine Learning
- MACH
- Mastercard
website: https://www.dynamicyield.com/
---
