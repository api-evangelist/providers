---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    openapi_examples: partial
    operation_distinctiveness: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 3
  name: reqistry-dev Agentic Access
  operation_count: 66
  slug: reqistry-dev-agentic-access
  summary_line: 66 operations · 31 acting · 3 human-in-the-loop
api_count: 1
apis:
- description: Reqistry provides a public JSON API for catalog search, categories, and API details, offering endpoints for searching APIs, retrieving categories, and accessing API metadata without authentication.
  name: Reqistry API
  slug: reqistry-api
- baseURL: https://api.reqistry.dev
  baseurl_source: declared
  description: The AgentKeys API from reqistry-dev — 3 operation(s) for agentkeys.
  name: reqistry-dev Agent Keys API
  phrasing_intents:
  - id: getAgentClientConfig
    intent: Get agent client connection metadata
    question: What connection metadata do I need to configure an MCP client?
  - id: listAgentKeys
    intent: List my personal agent keys
    question: Which agent keys do I have active?
  - id: createAgentKey
    intent: Create a personal agent key
    question: How do I mint a new personal agent key?
  - id: revokeAgentKey
    intent: Revoke an agent key
    question: How do I deactivate an agent key?
  phrasing_ops: 4
  slug: reqistry-dev-agentkeys-api
- baseURL: https://api.reqistry.dev
  baseurl_source: declared
  description: The API Detail API from reqistry-dev — 4 operation(s) for api detail.
  name: reqistry-dev API Detail API
  phrasing_intents:
  - id: getApiDetail
    intent: Get an API's detail page
    question: How do I see the full detail page for an API in the catalog?
  - id: getApiAlternatives
    intent: Find similar APIs to one
    question: Which other APIs in the catalog are similar to a given API?
  - id: refreshApiHealth
    intent: Refresh an API's stored health check
    question: How do I trigger a fresh health check on an API?
  - id: pollApiHealth
    intent: Check the result of an API health check
    question: Has a health check on an API finished yet?
  phrasing_ops: 4
  slug: reqistry-dev-api-detail-api
- baseURL: https://api.reqistry.dev
  baseurl_source: declared
  description: Anonymous device authentication (v1)
  name: reqistry-dev Auth API
  phrasing_intents:
  - id: anonymousAuth
    intent: Get an anonymous device token
    question: How does the mobile app start without an account?
  - id: refreshToken
    intent: Rotate an anonymous refresh token
    question: How do I get a new access token from an anonymous refresh token?
  - id: revokeSession
    intent: Revoke an anonymous device session
    question: How do I sign out my anonymous device?
  - id: linkEmail
    intent: Link my email and password to an anonymous device
    question: How do I turn an anonymous device into a logged-in account with my email?
  - id: loginEmail
    intent: Login to an email/password account
    question: How do I log in to my linked account from another device?
  - id: getMe
    intent: Get my profile and stats
    question: What profile details are stored for my account?
  - id: updateMe
    intent: Update my profile name
    question: Can I change the display name on my account?
  - id: deleteMe
    intent: Delete my account and all data
    question: How do I permanently delete my account and data?
  phrasing_ops: 8
  slug: reqistry-dev-auth-api
- baseURL: https://api.reqistry.dev
  baseurl_source: declared
  description: User API bookmarks (v1)
  name: reqistry-dev Bookmarks API
  phrasing_intents:
  - id: listBookmarks
    intent: List my saved API bookmarks
    question: Which APIs have I bookmarked on this device?
  - id: addBookmark
    intent: Bookmark an API
    question: How do I save an API to my bookmarks?
  - id: removeBookmark
    intent: Remove a bookmark
    question: How do I unbookmark an API?
  phrasing_ops: 3
  slug: reqistry-dev-bookmarks-api
- baseURL: https://api.reqistry.dev
  baseurl_source: declared
  description: Browse and list API categories
  name: reqistry-dev Categories API
  phrasing_intents:
  - id: getCategories
    intent: List all categories
    question: What categories of APIs are available?
  - id: getCategory
    intent: Get a category's details
    question: What is the description and image of a category?
  - id: getCategoryImage
    intent: Get a category's banner image URL
    question: Where do I get the banner image for a category?
  - id: getCategoryApis
    intent: List APIs in a category
    question: Which APIs are in a particular category?
  - id: getTrendyCategories
    intent: List trending categories
    question: Which categories are trending right now?
  - id: getV1Categories
    intent: List categories (v1)
    question: What categories are available through the v1 endpoint?
  - id: getV1Category
    intent: Get a v1 category
    question: What does the v1 endpoint return for a single category?
  - id: getV1CategoryApis
    intent: List published APIs in a category by slug
    question: What published APIs does the mobile app show under a given category slug?
  phrasing_ops: 9
  slug: reqistry-dev-categories-api
- baseURL: https://api.reqistry.dev
  baseurl_source: declared
  description: The Contact API from reqistry-dev — 1 operation(s) for contact.
  name: reqistry-dev Contact API
  phrasing_intents:
  - id: sendContactMessage
    intent: Send a contact form message
    question: How do I send a message to the team through the contact form?
  phrasing_ops: 1
  slug: reqistry-dev-contact-api
- baseURL: https://api.reqistry.dev
  baseurl_source: declared
  description: API discovery — recently added, recommendations
  name: reqistry-dev Discover API
  phrasing_intents:
  - id: getRecentlyAdded
    intent: List recently added APIs
    question: Which APIs were published most recently?
  - id: getPersonalizedRecommend
    intent: Get personalized API recommendations
    question: Can I get API recommendations tailored to my bookmarks?
  phrasing_ops: 2
  slug: reqistry-dev-discover-api
- baseURL: https://api.reqistry.dev
  baseurl_source: declared
  description: User API folders (v1)
  name: reqistry-dev Folders API
  phrasing_intents:
  - id: listFolders
    intent: List folders on the device
    question: What folders have I saved on this device?
  - id: createFolder
    intent: Create a folder for APIs
    question: How do I group APIs into a folder?
  - id: getFolder
    intent: Get a folder's API links
    question: Which APIs are in a particular folder?
  - id: updateFolder
    intent: Rename or re-icon a folder
    question: Can I rename an existing folder?
  - id: deleteFolder
    intent: Delete a folder and its APIs
    question: Does deleting a folder also remove its API references?
  - id: addApiToFolder
    intent: Add an API to a folder
    question: How do I add an API to a folder?
  - id: removeApiFromFolder
    intent: Remove an API from a folder
    question: How do I take an API out of a folder?
  - id: getFolderMetadata
    intent: Preview a folder's contents
    question: How many APIs are in a folder?
  phrasing_ops: 8
  slug: reqistry-dev-folders-api
- baseURL: https://api.reqistry.dev
  baseurl_source: declared
  description: Trust scores, stack, comparison, change feed, and curated collections
  name: reqistry-dev Growth API
  phrasing_intents:
  - id: getTrustScore
    intent: Get an API's trust score
    question: What is the trust score of a given API?
  - id: compareApis
    intent: Compare several APIs side by side
    question: How do I compare two or more APIs side by side?
  - id: getChangeFeed
    intent: List recent API changes
    question: What changes have happened to APIs recently?
  - id: getUseCaseCollections
    intent: List curated API use-case collections
    question: What curated collections of APIs exist for common use cases?
  - id: getStack
    intent: Show my current API stack
    question: What APIs am I currently using in my stack?
  - id: shipCheck
    intent: Get a production safety verdict for an API
    question: Is a given API production-safe to ship?
  - id: getStackHistory
    intent: List daily API stack snapshots
    question: How has my API stack changed over time?
  phrasing_ops: 7
  slug: reqistry-dev-growth-api
- baseURL: https://api.reqistry.dev
  baseurl_source: declared
  description: Server health and status
  name: reqistry-dev Health API
  phrasing_intents:
  - id: healthCheck
    intent: Check server health
    question: Is the server up and responding?
  phrasing_ops: 1
  slug: reqistry-dev-health-api
- baseURL: https://api.reqistry.dev
  baseurl_source: declared
  description: URL metadata extraction
  name: reqistry-dev Metadata API
  phrasing_intents:
  - id: getMetadata
    intent: Extract title and Open Graph image from a URL
    question: How do I get a page's title and image from its URL?
  phrasing_ops: 1
  slug: reqistry-dev-metadata-api
- baseURL: https://api.reqistry.dev
  baseurl_source: declared
  description: FCM token management, preferences, and notification event tracking
  name: reqistry-dev Notifications API
  phrasing_intents:
  - id: getNotificationPreferences
    intent: Get my notification preferences
    question: Which API notifications am I currently subscribed to?
  - id: updateNotificationPreferences
    intent: Update notification preferences
    question: How do I stop getting notifications about pricing changes?
  - id: trackNotificationEvent
    intent: Track a notification delivery event
    question: How do I record that a notification was delivered to a user?
  phrasing_ops: 3
  slug: reqistry-dev-notifications-api
- baseURL: https://api.reqistry.dev
  baseurl_source: declared
  description: The Projects API from reqistry-dev — 2 operation(s) for projects.
  name: reqistry-dev Projects API
  phrasing_intents:
  - id: addApiToProjectById
    intent: Add an API to a project
    question: How do I save an API into a project by its stable ID?
  - id: removeApiFromProjectById
    intent: Remove an API from a project
    question: How do I take an API out of a project?
  phrasing_ops: 2
  slug: reqistry-dev-projects-api
- baseURL: https://api.reqistry.dev
  baseurl_source: declared
  description: The Public APIs — Mobile Client API API from reqistry-dev — 1 operation(s) for public apis — mobile client api.
  name: reqistry-dev Public APIs — Mobile Client API
  phrasing_intents:
  - id: root
    intent: Get API metadata and version
    question: Which version of the API is this?
  phrasing_ops: 1
  slug: reqistry-dev-public-apis-mobile-client-api-api
- baseURL: https://api.reqistry.dev
  baseurl_source: declared
  description: FCM token management for push notifications
  name: reqistry-dev Push Notifications API
  phrasing_intents:
  - id: listFcmTokens
    intent: List my push notification tokens
    question: Which FCM tokens are registered on this device?
  - id: registerFcmToken
    intent: Register or update a push token
    question: How do I register a device token so I start getting push notifications?
  - id: revokeFcmToken
    intent: Revoke a push notification token
    question: How do I stop push notifications going to a device?
  phrasing_ops: 3
  slug: reqistry-dev-push-notifications-api
- baseURL: https://api.reqistry.dev
  baseurl_source: declared
  description: The Reports API from reqistry-dev — 1 operation(s) for reports.
  name: reqistry-dev Reports API
  phrasing_intents:
  - id: reportApiInformation
    intent: Report incorrect API information
    question: How do I flag a wrong API description or endpoint?
  phrasing_ops: 1
  slug: reqistry-dev-reports-api
- baseURL: https://api.reqistry.dev
  baseurl_source: declared
  description: Full-text search across the API catalog
  name: reqistry-dev Search API
  phrasing_intents:
  - id: searchApis
    intent: Search the directory of APIs
    question: How do I find an API by name or description?
  phrasing_ops: 1
  slug: reqistry-dev-search-api
- baseURL: https://api.reqistry.dev
  baseurl_source: declared
  description: Submit an API for review
  name: reqistry-dev Submit API
  phrasing_intents:
  - id: submitApi
    intent: Submit an API for review
    question: How do I submit a new API to be reviewed?
  - id: submitAttributedApi
    intent: Submit an API attributed to my device
    question: Can my submitted API be attributed to the device that submitted it?
  - id: listMySubmissions
    intent: List my API submissions
    question: Which APIs have I submitted?
  phrasing_ops: 3
  slug: reqistry-dev-submit-api
- baseURL: https://api.reqistry.dev
  baseurl_source: declared
  description: Page event tracking
  name: reqistry-dev Tracking API
  phrasing_intents:
  - id: trackEvents
    intent: Track page views and interactions
    question: How do I send page view events from my mobile app?
  phrasing_ops: 1
  slug: reqistry-dev-tracking-api
- baseURL: https://api.reqistry.dev
  baseurl_source: declared
  description: The Watchlists API from reqistry-dev — 2 operation(s) for watchlists.
  name: reqistry-dev Watchlists API
  phrasing_intents:
  - id: listWatchlists
    intent: List keyword and category watches
    question: Which keywords and categories am I watching for change alerts?
  - id: addWatch
    intent: Add a keyword or category watch
    question: How do I watch a keyword for changes?
  - id: removeWatch
    intent: Remove a watch from my watchlist
    question: How do I take a URL off my watchlist?
  phrasing_ops: 3
  slug: reqistry-dev-watchlists-api
artifact_total: 30
common:
- group: other
  href: https://artifacts.apis.io/reqistry-dev/capabilities/reqistry-dev-capability-edges.yml
  title: reqistry-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/reqistry-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/reqistry-dev/agentic-access/reqistry-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reqistry-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/reqistry-dev/rate-limits/reqistry-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reqistry-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/reqistry-dev/plans/reqistry-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reqistry-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/reqistry-dev/rules/reqistry-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/reqistry-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/reqistry-dev/json-ld/reqistry-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/reqistry-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/reqistry-dev/vocabulary/reqistry-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reqistry-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/reqistry-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/reqistry-dev/data-model/reqistry-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reqistry-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/reqistry-dev/changelog/reqistry-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/reqistry-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/reqistry-dev/conventions/reqistry-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reqistry-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/reqistry-dev/authentication/reqistry-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reqistry-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/reqistry-dev/errors/reqistry-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reqistry-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reqistry-dev/conformance/reqistry-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reqistry-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/reqistry-dev/llms/reqistry-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reqistry-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/reqistry-dev/hosts/reqistry-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reqistry-dev-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://reqistry.dev/categories/security
- group: company
  title: ''
  type: Newsroom
  url: https://reqistry.dev/apis/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://reqistry.dev/changelog
- group: auth
  href: https://artifacts.apis.io/reqistry-dev/security/reqistry-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reqistry-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reqistry.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.reqistry.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://api.reqistry.dev/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.reqistry.dev/quickstart
- group: operate
  title: ''
  type: Support
  url: https://reqistry.dev/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reqistry.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reqistry.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.reqistry.dev/pricing
- group: commercial
  href: https://artifacts.apis.io/reqistry-dev/terms/reqistry-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/reqistry-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/reqistry-dev/privacy/reqistry-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/reqistry-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/reqistry-dev/eligibility/reqistry-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/reqistry-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/reqistry-dev/ai-preferences/reqistry-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/reqistry-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/reqistry-dev/data-license/reqistry-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/reqistry-dev-data-license.yml
coverage:
  checked: '2026-10-31'
  detail: The OpenAPI spec at https://api.reqistry.dev/openapi.json is a placeholder with localhost servers and does not belong to Reqistry.
  evidence:
  - status: 200
    url: https://api.reqistry.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: Reqistry is an API intelligence platform for builders and agents, offering a searchable catalog of over 3,000 public APIs across dozens of categories. It provides a free public JSON API for searching, comparing, and retrieving detailed metadata about APIs, including health scores, authentication methods, pricing, and rate limits. The service includes a developer portal with documentation, quickstart guides, and an MCP server for agent integration. Users can monitor API changes, receive alerts, and explore pricing plans. The platform aims to help developers choose reliable APIs and stay informed about updates.
finops:
- has_sources: true
  method: derived
  name: reqistry-dev Finops
  primary_unit: ''
  service_category: ''
  slug: reqistry-dev-finops
  template: true
image: https://reqistry.dev/reqistry.svg
jsonld:
- class_count: 76
  name: Reqistry Dev Context
  property_count: 146
  slug: reqistry-dev-context
layout: provider
modified: '2026-10-31'
name: reqistry-dev
nav: Providers
network: true
overview: 'reqistry-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Agent Keys API, API Detail API, Auth API, and 18 more. Tagged areas include Company, Catalog, Intelligence, Builder, and Agents.


  The reqistry-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  reqistry-dev''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, pricing, and 26 more developer resources.'
plans:
- name: reqistry-dev Plans Pricing
  plan_count: 1
  slug: reqistry-dev-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 3
  name: reqistry-dev Rate Limits
  slug: reqistry-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: reqistry-dev API Rules
  rule_count: 13
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 3
  slug: reqistry-dev-rules
score:
  band: strong
  composite: 55.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 53.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.37
  coverage:
    artifact_dirs: 40
    catalog_earned: 73.8
    catalog_earned_first_party: 20.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 60.2
    developer_ergonomics: 50.5
    discoverability: 75.0
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/reqistry-dev/reqistry-dev-2026-11-03T142202.png
security:
- kind: authentication
  name: reqistry-dev Authentication
  slug: reqistry-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: reqistry-dev Domain Security
  slug: reqistry-dev-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: search-apis
  slug: search-apis
  url: https://artifacts.apis.io/reqistry-dev/skills/search-apis.md
slug: reqistry-dev
tags:
- Company
- Catalog
- Intelligence
- Builder
- Agents
website: https://reqistry.dev/
---
