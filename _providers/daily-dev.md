---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: platform
    auth_clarity: bearer
    cli: quarter
    consent_identity: signal
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 39.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 3
  name: daily-dev Agentic Access
  operation_count: 83
  slug: daily-dev-agentic-access
  summary_line: 83 operations · 48 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.daily.dev/public/v1
  baseurl_source: declared
  description: The bookmarks API from daily-dev — 5 operation(s) for bookmarks.
  name: daily-dev Bookmarks API
  phrasing_intents:
  - id: getBookmarks
    intent: List my saved bookmarks
    question: Which posts have I bookmarked?
  - id: postBookmarks
    intent: Save posts to bookmarks
    question: How do I save a post to my bookmarks?
  - id: getBookmarksSearch
    intent: Search my bookmarks
    question: Can I search the posts I've bookmarked?
  - id: getBookmarksLists
    intent: List my bookmark folders
    question: What bookmark folders do I have?
  - id: postBookmarksLists
    intent: Create a bookmark folder
    question: How do I create a folder for my bookmarks?
  - id: deleteBookmarksListsId
    intent: Delete a bookmark folder
    question: Can I delete a bookmark folder?
  - id: deleteBookmarksId
    intent: Remove a post from bookmarks
    question: How do I unbookmark a post?
  - id: patchBookmarksId
    intent: Move a bookmark to a folder
    question: Can I move a bookmark into a folder?
  phrasing_ops: 8
  slug: daily-dev-bookmarks-api
- baseURL: https://api.daily.dev/public/v1
  baseurl_source: declared
  description: The custom-feeds API from daily-dev — 5 operation(s) for custom-feeds.
  name: daily-dev Custom Feeds API
  phrasing_intents:
  - id: getFeedsCustomAdvancedSettings
    intent: List advanced settings for custom feeds
    question: What advanced settings can I configure on a custom feed?
  - id: postFeedsCustom
    intent: Create a custom feed
    question: How do I save a custom feed of posts?
  - id: getFeedsCustom
    intent: List my custom feeds
    question: Which custom feeds have I saved?
  - id: getFeedsCustomFeedId
    intent: Get posts in a custom feed
    question: What posts are in one of my custom feeds?
  - id: patchFeedsCustomFeedId
    intent: Update a custom feed
    question: Can I rename a custom feed or change its sort order?
  - id: deleteFeedsCustomFeedId
    intent: Delete a custom feed
    question: How do I delete a custom feed I no longer use?
  - id: getFeedsCustomFeedIdInfo
    intent: Get a custom feed's settings
    question: What settings does one of my custom feeds use?
  - id: patchFeedsCustomFeedIdAdvanced
    intent: Update advanced feed settings
    question: How do I change advanced settings on a custom feed?
  phrasing_ops: 8
  slug: daily-dev-custom-feeds-api
- baseURL: https://api.daily.dev/public/v1
  baseurl_source: declared
  description: The experiences API from daily-dev — 2 operation(s) for experiences.
  name: daily-dev Experiences API
  phrasing_intents:
  - id: getProfileExperiences
    intent: List my work and education experiences
    question: What jobs and schools have I listed on my profile?
  - id: postProfileExperiences
    intent: Add a work or education experience
    question: How do I add a job or school to my profile?
  - id: getProfileExperiencesId
    intent: Get one experience
    question: How do I view a single experience on my profile?
  - id: putProfileExperiencesId
    intent: Update an experience
    question: How do I edit an existing experience?
  - id: deleteProfileExperiencesId
    intent: Delete a profile experience
    question: How do I remove an experience from a user's profile?
  phrasing_ops: 5
  slug: daily-dev-experiences-api
- baseURL: https://api.daily.dev/public/v1
  baseurl_source: declared
  description: The feed-filters API from daily-dev — 18 operation(s) for feed-filters.
  name: daily-dev Feed Filters API
  phrasing_intents:
  - id: getFeedsFilters
    intent: Get the For You feed's global filters
    question: Which tags and sources are currently blocked in my For You feed?
  - id: postFeedsFiltersTagsFollow
    intent: Follow tags globally in the For You feed
    question: How do I start seeing posts from a tag in my For You feed?
  - id: postFeedsFiltersTagsUnfollow
    intent: Stop following tags in the For You feed
    question: Can I stop seeing posts from a tag I followed in For You?
  - id: postFeedsFiltersTagsBlock
    intent: Block tags globally in the For You feed
    question: How do I hide posts from a tag in my For You feed?
  - id: postFeedsFiltersTagsUnblock
    intent: Unblock tags globally in the For You feed
    question: Can I stop blocking a tag in my For You feed?
  - id: postFeedsFiltersSourcesFollow
    intent: Follow sources on the For You feed
    question: How do I follow a source on the For You feed?
  - id: postFeedsFiltersSourcesUnfollow
    intent: Unfollow sources on the For You feed
    question: How do I stop following sources on the For You feed?
  - id: postFeedsFiltersSourcesBlock
    intent: Block sources on the For You feed
    question: How do I block sources that appear in my For You feed?
  phrasing_ops: 18
  slug: daily-dev-feed-filters-api
- baseURL: https://api.daily.dev/public/v1
  baseurl_source: declared
  description: The feeds API from daily-dev — 5 operation(s) for feeds.
  name: daily-dev Feeds API
  phrasing_intents:
  - id: getFeedsForyou
    intent: Get my personalized For You feed
    question: What does the For You feed recommend for me?
  - id: getFeedsPopular
    intent: Get trending posts
    question: What posts are trending right now?
  - id: getFeedsDiscussed
    intent: Get posts with the most discussion
    question: Which posts are getting the most comments?
  - id: getFeedsTagTag
    intent: Get posts tagged with a keyword
    question: What posts are tagged with a given keyword?
  - id: getFeedsSourceSource
    intent: Get posts from a source
    question: What posts come from a particular source?
  phrasing_ops: 5
  slug: daily-dev-feeds-api
- baseURL: https://api.daily.dev/public/v1
  baseurl_source: declared
  description: The for-you API from daily-dev — 15 operation(s) for for-you.
  name: daily-dev For You API
  phrasing_intents:
  - id: getFeedsForyouProfile
    intent: Read the For You interest profile
    question: Which topics does For You rank for me and how much reading backs each?
  - id: getFeedsForyouControls
    intent: Read what I changed in For You
    question: What topics, sources and authors have I changed in For You?
  - id: getFeedsForyouLeftOut
    intent: See posts For You left out
    question: Which posts did For You leave out of my feed?
  - id: getFeedsForyouPostsIdExplanation
    intent: Explain why a post is in For You
    question: Why is a particular post in my For You feed?
  - id: postFeedsForyouTopicsMode
    intent: Show or hide a topic in For You
    question: How do I boost a topic so it shows up more in For You?
  - id: postFeedsForyouTopicsWeight
    intent: Set an exact topic weight in For You
    question: Can I set a topic's weight in For You to a specific number?
  - id: postFeedsForyouSourcesMode
    intent: Show or hide a source in For You
    question: How do I make a source's posts show up more in For You?
  - id: postFeedsForyouSourcesWeight
    intent: Set an exact source weight in For You
    question: Can I set a source's posts to a specific weight in For You?
  phrasing_ops: 16
  slug: daily-dev-for-you-api
- baseURL: https://api.daily.dev/public/v1
  baseurl_source: declared
  description: The notifications API from daily-dev — 3 operation(s) for notifications.
  name: daily-dev Notifications API
  phrasing_intents:
  - id: getNotifications
    intent: List my notifications
    question: What notifications have I received?
  - id: getNotificationsUnreadCount
    intent: Count unread notifications
    question: How many notifications do I have unread?
  - id: postNotificationsRead
    intent: Mark all notifications as read
    question: How do I mark every notification as read?
  phrasing_ops: 3
  slug: daily-dev-notifications-api
- baseURL: https://api.daily.dev/public/v1
  baseurl_source: declared
  description: The plugins API from daily-dev — 2 operation(s) for plugins.
  name: daily-dev Plugins API
  phrasing_intents:
  - id: getPlugins
    intent: Browse plugins in the marketplace
    question: What agent plugins are available in the daily.dev marketplace?
  - id: postPlugins
    intent: Submit a plugin to the marketplace
    question: How do I submit my plugin to the daily.dev marketplace?
  - id: getPluginsId
    intent: Get a marketplace plugin
    question: What does a specific marketplace plugin do and where is its agent instructions?
  - id: putPluginsId
    intent: Update an approved plugin
    question: How do I update my plugin once it's approved?
  phrasing_ops: 4
  slug: daily-dev-plugins-api
- baseURL: https://api.daily.dev/public/v1
  baseurl_source: declared
  description: The posts API from daily-dev — 2 operation(s) for posts.
  name: daily-dev Posts API
  phrasing_intents:
  - id: getPostsId
    intent: Get a post's details
    question: How do I read the full details of a Daily Dev post?
  - id: getPostsIdComments
    intent: List comments on a post
    question: Can I read the comments on a post?
  phrasing_ops: 2
  slug: daily-dev-posts-api
- baseURL: https://api.daily.dev/public/v1
  baseurl_source: declared
  description: The profile API from daily-dev — 1 operation(s) for profile.
  name: daily-dev Profile API
  phrasing_intents:
  - id: getProfile
    intent: Get my profile
    question: What is my profile name and bio?
  - id: patchProfile
    intent: Update my profile
    question: How do I change my profile name or bio?
  phrasing_ops: 2
  slug: daily-dev-profile-api
- baseURL: https://api.daily.dev/public/v1
  baseurl_source: declared
  description: The recommend API from daily-dev — 2 operation(s) for recommend.
  name: daily-dev Recommend API
  phrasing_intents:
  - id: getRecommendKeyword
    intent: Recommend posts by keyword
    question: Can I get recommended posts for a technical term like RAG?
  - id: getRecommendSemantic
    intent: Recommend posts by meaning
    question: Is the semantic post recommendation still supported?
  phrasing_ops: 2
  slug: daily-dev-recommend-api
- baseURL: https://api.daily.dev/public/v1
  baseurl_source: declared
  description: The search API from daily-dev — 3 operation(s) for search.
  name: daily-dev Search API
  phrasing_intents:
  - id: getSearchPosts
    intent: Search posts by keyword
    question: How do I find posts about a given keyword?
  - id: getSearchTags
    intent: Search tags
    question: How do I find tags by name?
  - id: getSearchSources
    intent: Search sources by name
    question: How do I find publishers or sources by name?
  phrasing_ops: 3
  slug: daily-dev-search-api
- baseURL: https://api.daily.dev/public/v1
  baseurl_source: declared
  description: The stack API from daily-dev — 4 operation(s) for stack.
  name: daily-dev Stack API
  phrasing_intents:
  - id: getProfileStackSearch
    intent: Search my tech stack tools
    question: How do I find a tool or technology by name on my stack?
  - id: getProfileStack
    intent: Get my tech stack
    question: What tools are on my profile stack right now?
  - id: postProfileStack
    intent: Add a tool to my stack
    question: How do I add a new tool to my tech stack?
  - id: patchProfileStackId
    intent: Update a tool on my stack
    question: Can I change the section or icon of a tool on my stack?
  - id: deleteProfileStackId
    intent: Remove a tool from my stack
    question: How do I remove a tool from my tech stack?
  - id: putProfileStackReorder
    intent: Reorder my tech stack
    question: How do I reorder the tools on my stack?
  phrasing_ops: 6
  slug: daily-dev-stack-api
- baseURL: https://api.daily.dev/public/v1
  baseurl_source: declared
  description: The tags API from daily-dev — 1 operation(s) for tags.
  name: daily-dev Tags API
  phrasing_intents:
  - id: getTags
    intent: List all tags
    question: What tags are available?
  phrasing_ops: 1
  slug: daily-dev-tags-api
artifact_total: 46
common:
- group: other
  href: https://artifacts.apis.io/daily-dev/capabilities/daily-dev-capability-edges.yml
  title: daily-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/daily-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/daily-dev/agentic-access/daily-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/daily-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/daily-dev/rate-limits/daily-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/daily-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/daily-dev/plans/daily-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/daily-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/daily-dev/rules/daily-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/daily-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/daily-dev/json-ld/daily-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/daily-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/daily-dev/vocabulary/daily-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/daily-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/daily-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/daily-dev/data-model/daily-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/daily-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/daily-dev/components/daily-dev-components.yml
  title: ''
  type: Components
  url: components/daily-dev-components.yml
- group: build
  href: https://artifacts.apis.io/daily-dev/cli/daily-dev-cli.yml
  title: ''
  type: CLI
  url: cli/daily-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/daily-dev/conventions/daily-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/daily-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/daily-dev/authentication/daily-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/daily-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/daily-dev/scopes/daily-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/daily-dev-scopes.yml
- group: design
  href: https://artifacts.apis.io/daily-dev/errors/daily-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/daily-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/daily-dev/conformance/daily-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/daily-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/daily-dev/llms/daily-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/daily-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/daily-dev/mcp/daily-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/daily-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/daily-dev/well-known/daily-dev-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/daily-dev-www-security.txt
- group: agent
  href: https://artifacts.apis.io/daily-dev/well-known/daily-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/daily-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/daily-dev/hosts/daily-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/daily-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/daily-dev/vendors/daily-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/daily-dev-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://daily.dev/categories/security/
- group: company
  title: ''
  type: Newsroom
  url: https://daily.dev/categories/news/
- group: auth
  href: https://artifacts.apis.io/daily-dev/security/daily-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/daily-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://daily.dev/
- group: company
  title: ''
  type: Blog
  url: https://daily.dev/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.daily.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.daily.dev/getting-started/
- group: commercial
  title: ''
  type: Pricing
  url: https://daily.dev/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://daily.dev/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://r.daily.dev/tos
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.daily.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://api.daily.dev/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dailydotdev
- group: commercial
  href: https://artifacts.apis.io/daily-dev/terms/daily-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/daily-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/daily-dev/privacy/daily-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/daily-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/daily-dev/eligibility/daily-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/daily-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/daily-dev/ai-preferences/daily-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/daily-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/daily-dev/data-license/daily-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/daily-dev-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dailydotdev/marketplace
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dailydotdev/daily
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://daily.dev/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.daily.dev/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.daily.dev/openapi.json
  - status: 401
    url: https://api.daily.dev/mcp
  - status: 200
    url: https://daily.dev/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: daily.dev is a free, personalized developer news aggregator that curates daily updates from trusted sources across software development, AI coding tools, and web development. It offers a community-driven platform where developers can discover articles, tutorials, and resources tailored to their interests, fostering continuous learning and staying up‑to‑date with industry trends.
finops:
- has_sources: true
  method: derived
  name: daily-dev Finops
  primary_unit: subscription
  service_category: ''
  slug: daily-dev-finops
  template: false
image: https://daily.dev/og-image.png?v=a830cdf1
json_schemas:
- name: ProfileUpdated
  property_count: 16
  slug: daily-dev-def-12
- name: Tool
  property_count: 3
  slug: daily-dev-def-14
- name: StackItem
  property_count: 8
  slug: daily-dev-def-15
- name: SuccessResponse
  property_count: 1
  slug: daily-dev-def-16
- name: FeedPost
  property_count: 15
  slug: daily-dev-def-18
- name: FeedPostExplain
  property_count: 11
  slug: daily-dev-def-19
- name: CustomFeed
  property_count: 5
  slug: daily-dev-def-2
- name: PostDetail
  property_count: 18
  slug: daily-dev-def-21
- name: Pagination
  property_count: 2
  slug: daily-dev-def-22
- name: PluginSummary
  property_count: 11
  slug: daily-dev-def-25
- name: PluginDetail
  property_count: 12
  slug: daily-dev-def-26
- name: Tag
  property_count: 1
  slug: daily-dev-def-28
- name: SourceSummary
  property_count: 5
  slug: daily-dev-def-29
- name: FeedAdvancedSettings
  property_count: 2
  slug: daily-dev-def-3
- name: BookmarkList
  property_count: 4
  slug: daily-dev-def-30
- name: BookmarkedPost
  property_count: 16
  slug: daily-dev-def-31
- name: FeedSettings
  property_count: 7
  slug: daily-dev-def-4
- name: UserExperience
  property_count: 21
  slug: daily-dev-def-40
- name: Notification
  property_count: 12
  slug: daily-dev-def-7
- name: UnreadCount
  property_count: 1
  slug: daily-dev-def-8
jsonld:
- class_count: 40
  name: Daily Dev Context
  property_count: 116
  slug: daily-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.daily.dev.
  name: daily-dev MCP Server
  slug: daily-dev-mcp-yml
modified: '2026-10-30'
name: daily-dev
nav: Providers
network: true
overview: 'daily-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Bookmarks API, Custom Feeds API, Experiences API, and 11 more. Tagged areas include Company, Developer Tools, News Aggregator, Artificial Intelligence, and Community.


  The daily-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  daily-dev''s developer surface includes CLI, authentication, engineering blog, documentation, getting-started guide, pricing, API reference, and 37 more developer resources.'
plans:
- name: daily-dev Plans Pricing
  plan_count: 1
  slug: daily-dev-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 1
  name: daily-dev Rate Limits
  slug: daily-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: daily-dev API Rules
  rule_count: 19
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 3
  slug: daily-dev-rules
scopes:
- name: daily-dev Scopes
  scope_count: 2
  slug: daily-dev-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 63.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.73
      facet: regulatory
      mean: 15.1
      score: 33.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.48
  coverage:
    artifact_dirs: 45
    catalog_earned: 81.8
    catalog_earned_first_party: 16.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 70.3
    developer_ergonomics: 66.7
    discoverability: 86.7
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/daily-dev/daily-dev-2026-11-03T130014.png
security:
- kind: authentication
  name: daily-dev Authentication
  slug: daily-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: daily-dev Domain Security
  slug: daily-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: daily-dev-ask
  slug: daily-dev-ask-skill
  url: https://artifacts.apis.io/daily-dev/skills/daily-dev-ask-skill.md
- name: daily-dev
  slug: daily-dev-skill
  url: https://artifacts.apis.io/daily-dev/skills/daily-dev-skill.md
slug: daily-dev
tags:
- Company
- Developer Tools
- News Aggregator
- Artificial Intelligence
- Community
website: https://daily.dev/
---
