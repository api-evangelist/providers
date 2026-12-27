---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: AppstoreSpy Agentic Access
  operation_count: 41
  slug: appstorespy-agentic-access
  summary_line: 41 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.appstorespy.com/v1
  baseurl_source: declared
  description: The App Store API from AppstoreSpy — 14 operation(s) for app store.
  name: AppstoreSpy App Store API
  phrasing_intents:
  - id: get_app_details_ios_apps__id__get
    intent: Get an App Store app listing by ID
    question: How do I get the full App Store listing for one app by its numeric ID?
  - id: get_app_search_ios_apps_get
    intent: Search App Store apps by keyword
    question: How do I find App Store apps by a keyword like 'productivity'?
  - id: get_reviews_ios_apps__id__reviews_get
    intent: Get user reviews for an App Store app
    question: How do I read user reviews for an app on the App Store?
  - id: get_filter_search_ios_apps_query_post
    intent: Search App Store apps with structured filters
    question: How do I find App Store apps that make over a million downloads a month?
  - id: get_similar_ios_apps_similar_post
    intent: Find apps similar to a given app
    question: Which apps does the App Store list as similar to a given app?
  - id: get_summary_ios_apps_summary_post
    intent: Summarize App Store apps matching a filter
    question: How can I get total downloads and revenue for App Store apps that match my filter?
  - id: get_recrawl_ios_apps__id__recrawl_get
    intent: Queue a fresh crawl of an App Store app
    question: How do I force a fresh crawl of an App Store app listing?
  - id: get_apps_estimates_ios_estimates_get
    intent: Get App Store revenue and download estimates
    question: How much revenue and downloads have App Store apps made over a date range?
  phrasing_ops: 16
  slug: appstorespy-app-store-api
- baseURL: https://api.appstorespy.com/v1
  baseurl_source: declared
  description: The Events API from AppstoreSpy — 1 operation(s) for events.
  name: AppstoreSpy Events API
  phrasing_intents:
  - id: get_events_play_liveops_get
    intent: Get Google Play LiveOps events for an app
    question: What sales and tournaments does Google Play show for my app in a country?
  phrasing_ops: 1
  slug: appstorespy-events-api
- baseURL: https://api.appstorespy.com/v1
  baseurl_source: declared
  description: The Google Play API from AppstoreSpy — 17 operation(s) for google play.
  name: AppstoreSpy Google Play API
  phrasing_intents:
  - id: get_app_search_play_apps_get
    intent: Search Google Play apps by keyword
    question: How do I find Google Play apps by keyword?
  - id: get_reviews_play_apps__id__reviews_get
    intent: Get user reviews for a Play app
    question: What do users say about a Google Play app?
  - id: get_recrawl_play_apps__id__recrawl_get
    intent: Queue a fresh crawl of a Play app
    question: How do I force a fresh crawl of a Google Play app listing?
  - id: get_listing_play_apps__id__listing_get
    intent: Get a Play app's store listing
    question: What does a Google Play app's store listing look like?
  - id: get_filter_search_play_apps_query_post
    intent: Filter and sort Google Play apps
    question: How do I find apps with revenue over a certain amount?
  - id: get_similar_play_apps_similar_post
    intent: Find apps Google Play lists as similar
    question: Which apps does Google Play suggest as similar to a given app?
  - id: get_summary_play_apps_summary_post
    intent: Summarize Google Play apps matching a filter
    question: How many Google Play apps match a revenue filter?
  - id: get_app_details_play_apps__id__get
    intent: Get the Google Play listing for an app
    question: What does the Google Play listing for my app look like?
  phrasing_ops: 20
  slug: appstorespy-google-play-api
- baseURL: https://api.appstorespy.com/v1
  baseurl_source: declared
  description: The Jobs API from AppstoreSpy — 1 operation(s) for jobs.
  name: AppstoreSpy Jobs API
  phrasing_intents:
  - id: get_search_jobs_search_get
    intent: List keyword crawl jobs
    question: Which keyword crawl jobs have I submitted?
  - id: create_search_jobs_search_post
    intent: Submit a keyword crawl job
    question: How do I crawl the App Store for a keyword?
  phrasing_ops: 2
  slug: appstorespy-jobs-api
- baseURL: https://api.appstorespy.com/v1
  baseurl_source: declared
  description: The Search Filter v.2 API from AppstoreSpy — 1 operation(s) for search filter v.2.
  name: AppstoreSpy Search Filter v.2 API
  phrasing_intents:
  - id: get_filter_search_ios_apps_query_post
    intent: Search iOS apps with filters
    question: How do I find iOS apps matching a bundle name or description?
  phrasing_ops: 1
  slug: appstorespy-search-filter-v-2-api
- baseURL: https://api.appstorespy.com/v1
  baseurl_source: declared
  description: The Suggestions API from AppstoreSpy — 1 operation(s) for suggestions.
  name: AppstoreSpy Suggestions API
  phrasing_intents:
  - id: get_suggests_play_suggestions_get
    intent: Get Google Play autocomplete suggestions
    question: What does a user type into the Google Play search bar after typing a keyword?
  phrasing_ops: 1
  slug: appstorespy-suggestions-api
artifact_total: 38
common:
- group: commercial
  href: https://artifacts.apis.io/appstorespy/finops/appstorespy-finops.yml
  title: ''
  type: FinOps
  url: finops/appstorespy-finops.yml
- group: design
  href: https://artifacts.apis.io/appstorespy/rules/appstorespy-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/appstorespy-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/appstorespy/rules/appstorespy-rules.yml
  title: ''
  type: Spectral
  url: rules/appstorespy-rules.yml
- group: design
  href: https://artifacts.apis.io/appstorespy/json-ld/appstorespy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/appstorespy-context.jsonld
- group: design
  href: https://artifacts.apis.io/appstorespy/vocabulary/appstorespy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/appstorespy-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/appstorespy/changelog/appstorespy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/appstorespy-changelog.yml
- group: auth
  href: https://artifacts.apis.io/appstorespy/security/appstorespy-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/appstorespy-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/appstorespy/a2a/appstorespy-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/appstorespy-a2a.yml
- group: build
  href: https://artifacts.apis.io/appstorespy/mcp/appstorespy-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/appstorespy-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/appstorespy/well-known/appstorespy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/appstorespy-security.txt
- group: other
  href: https://artifacts.apis.io/appstorespy/hosts/appstorespy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/appstorespy-hosts.yml
- group: other
  href: https://artifacts.apis.io/appstorespy/vendors/appstorespy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/appstorespy-vendors.yml
- group: build
  title: ''
  type: SDKs
  url: https://appstorespy.com/sdk
- group: start
  title: ''
  type: GettingStarted
  url: https://api.appstorespy.com/getting-started
- group: auth
  href: https://artifacts.apis.io/appstorespy/security/appstorespy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/appstorespy-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/appstorespy/capabilities/appstorespy-capability-edges.yml
  title: AppstoreSpy Business Capability Map
  type: CapabilityMap
  url: capabilities/appstorespy-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.appstorespy.com/
- group: agent
  href: https://artifacts.apis.io/appstorespy/agentic-access/appstorespy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/appstorespy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/appstorespy/security/appstorespy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appstorespy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/appstorespy/authentication/appstorespy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/appstorespy-authentication.yml
- group: agent
  href: https://artifacts.apis.io/appstorespy/llms/appstorespy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/appstorespy-llms.txt
- group: other
  href: https://artifacts.apis.io/appstorespy/overlays/appstorespy-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/appstorespy-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/appstorespy/conformance/appstorespy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/appstorespy-conformance.yml
- group: design
  href: https://artifacts.apis.io/appstorespy/errors/appstorespy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/appstorespy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/appstorespy/lifecycle/appstorespy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/appstorespy-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/appstorespy/conventions/appstorespy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/appstorespy-conventions.yml
- group: design
  href: https://artifacts.apis.io/appstorespy/data-model/appstorespy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/appstorespy-data-model.yml
- group: agent
  href: https://artifacts.apis.io/appstorespy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/appstorespy/plans/appstorespy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/appstorespy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/appstorespy/rate-limits/appstorespy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/appstorespy-rate-limits.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://appstorespy.com/app-store-api
- group: docs
  title: ''
  type: APIReference
  url: https://api.appstorespy.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://appstorespy.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://appstorespy.com/sign_up
- group: start
  title: ''
  type: Login
  url: https://appstorespy.com/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://appstorespy.com/agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://appstorespy.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://appstorespy.com/support
- group: company
  title: ''
  type: Blog
  url: https://appstorespy.com/blog
- group: agent
  title: ''
  type: MCPServer
  url: https://api.appstorespy.com/mcp
- group: other
  title: ''
  type: APICatalog
  url: https://api.appstorespy.com/.well-known/api-catalog
- group: auth
  title: ''
  type: SecurityTxt
  url: https://api.appstorespy.com/.well-known/security.txt
- group: agent
  href: https://artifacts.apis.io/appstorespy/well-known/appstorespy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/appstorespy-well-known.yml
- group: other
  title: ''
  type: APIsJSON
  url: https://api.appstorespy.com/apis.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://api.appstorespy.com/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://api.appstorespy.com/status
- group: operate
  title: ''
  type: Deprecation
  url: https://api.appstorespy.com/deprecation-policy
- group: operate
  title: ''
  type: Roadmap
  url: https://api.appstorespy.com/roadmap
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/romamo/appstorespy-api-docs
- group: build
  title: ''
  type: PostmanCollection
  url: https://raw.githubusercontent.com/romamo/appstorespy-api-docs/main/postman/appstorespy.postman_collection.json
- group: build
  title: ''
  type: Examples
  url: https://github.com/romamo/appstorespy-api-docs/tree/main/examples
- group: design
  href: https://artifacts.apis.io/appstorespy/rules/appstorespy-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/appstorespy-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/appstorespy/vocabulary/appstorespy-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/appstorespy-vocabulary.yaml
- group: commercial
  title: AppstoreSpy machine-readable pricing
  type: Pricing
  url: https://api.appstorespy.com/pricing.json
- group: other
  title: ''
  type: AgentCard
  url: https://api.appstorespy.com/.well-known/agent-card.json
- group: commercial
  href: https://artifacts.apis.io/appstorespy/terms/appstorespy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/appstorespy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/appstorespy/privacy/appstorespy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/appstorespy-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/appstorespy/deprecation/appstorespy-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/appstorespy-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/appstorespy/eligibility/appstorespy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/appstorespy-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/appstorespy/data-license/appstorespy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/appstorespy-data-license.yml
created: '2026-08-21'
description: Mobile-app market-intelligence provider exposing a public REST API for App Store (iOS) and Google Play data, including app metadata, reviews, rankings, download/revenue estimates, developer lookup, keyword suggestions, and LiveOps events. Covers 13 million apps across 100 countries.
finops:
- has_sources: true
  method: derived
  name: AppstoreSpy Finops
  primary_unit: 1 user
  service_category: ''
  slug: appstorespy-finops
  template: false
image: https://appstorespy.com/s/icons/android-icon-192x192.png
json_schemas:
- name: Event
  property_count: 13
  slug: appstorespy-event
- name: IosAppListResponse
  property_count: 3
  slug: appstorespy-ios-app-list-response
- name: IosApp
  property_count: 50
  slug: appstorespy-ios-app
- name: IosAppSearchBody
  property_count: 7
  slug: appstorespy-ios-app-search-body
- name: IosDev
  property_count: 15
  slug: appstorespy-ios-dev
- name: IosDevSearchBody
  property_count: 5
  slug: appstorespy-ios-dev-search-body
- name: IosReview
  property_count: 8
  slug: appstorespy-ios-review
- name: IosSimilarSearchBody
  property_count: 9
  slug: appstorespy-ios-similar-search-body
- name: PlayApp
  property_count: 57
  slug: appstorespy-play-app
- name: PlayAppSearchBody
  property_count: 7
  slug: appstorespy-play-app-search-body
- name: PlayDev
  property_count: 22
  slug: appstorespy-play-dev
- name: PlayListing
  property_count: 15
  slug: appstorespy-play-listing
- name: PlayReview
  property_count: 12
  slug: appstorespy-play-review
- name: SearchCreate
  property_count: 8
  slug: appstorespy-search-create
- name: SearchResult
  property_count: 11
  slug: appstorespy-search-result
- name: SimilarSearchBody
  property_count: 9
  slug: appstorespy-similar-search-body
- name: SuggestLite
  property_count: 6
  slug: appstorespy-suggest-lite
- name: Suggest
  property_count: 9
  slug: appstorespy-suggest
- name: SummaryResponse
  property_count: 6
  slug: appstorespy-summary-response
jsonld:
- class_count: 59
  name: Appstorespy Context
  property_count: 158
  slug: appstorespy-context
layout: provider
mcp_servers:
- description: ''
  name: AppstoreSpy MCP Server
  slug: mcp
modified: '2026-08-22'
name: AppstoreSpy
nav: Providers
network: true
overview: 'AppstoreSpy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including App Store API, Events API, Google Play API, and 3 more. Tagged areas include Mobile App, App Store Optimization, Market Intelligence, App Analytics, and Google Play.


  The AppstoreSpy catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  AppstoreSpy''s developer surface includes changelog, getting-started guide, authentication, API reference, pricing, signup flow, support, and 53 more developer resources.'
plans:
- name: AppstoreSpy Plans Pricing
  plan_count: 4
  slug: appstorespy-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 4
  name: AppstoreSpy Rate Limits
  slug: appstorespy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: AppstoreSpy API Rules
  rule_count: 70
  severity_counts:
    error: 64
    hint: 0
    info: 2
    warn: 4
  slug: appstorespy-rules
- authorship: provider
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: AppstoreSpy API Rules
  rule_count: 12
  severity_counts:
    error: 3
    hint: 0
    info: 4
    warn: 5
  slug: appstorespy-spectral-rules
score:
  band: exemplar
  composite: 73.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 71.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.36
  coverage:
    artifact_dirs: 45
    catalog_earned: 93.0
    catalog_earned_first_party: 24.0
    catalog_gap: 22.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 72.3
    developer_ergonomics: 69.2
    discoverability: 85.0
    operational_transparency: 88.1
  previous_composite: 73.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/appstorespy/appstorespy-2026-09-02T144124.png
security:
- kind: authentication
  name: AppstoreSpy Authentication
  slug: appstorespy-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: AppstoreSpy Domain Security
  slug: appstorespy-domain-security
  summary_line: TLSv1.2 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: AppstoreSpy Vulnerability Disclosure
  slug: appstorespy-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: appstorespy-app-intelligence-lookup
  slug: appstorespy-app-intelligence-lookup
  url: https://artifacts.apis.io/appstorespy/skills/appstorespy-app-intelligence-lookup.md
- name: appstorespy-market-discovery
  slug: appstorespy-market-discovery
  url: https://artifacts.apis.io/appstorespy/skills/appstorespy-market-discovery.md
slug: appstorespy
tags:
- Mobile App
- App Store Optimization
- Market Intelligence
- App Analytics
- Google Play
- Apple App Store
- Reviews and Ratings
- Download Revenue Estimates
- Marketing
website: https://www.appstorespy.com/
---
