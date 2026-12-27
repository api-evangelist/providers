---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: bearer
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: desearch-ai Agentic Access
  operation_count: 60
  slug: desearch-ai-agentic-access
  summary_line: 60 operations · 16 acting
api_count: 1
apis:
- baseURL: https://api.desearch.ai
  baseurl_source: declared
  description: The AI Search API from desearch-ai — 3 operation(s) for ai search.
  name: desearch-ai AI Search API
  phrasing_intents:
  - id: desearch_desearch_ai_search_post
    intent: Search the web and X for a prompt
    question: How do I find recent news and X posts about a topic?
  - id: search_links_web_desearch_ai_search_links_web_post
    intent: Get links from web search results
    question: How do I get only the links from a web search?
  - id: search_links_twitter_desearch_ai_search_links_twitter_post
    intent: Search links from X posts
    question: How do I find links from X posts about a topic?
  phrasing_ops: 3
  slug: desearch-ai-ai-search-api
- baseURL: https://api.desearch.ai
  baseurl_source: declared
  description: The Company Search API from desearch-ai — 9 operation(s) for company search.
  name: desearch-ai Company Search API
  phrasing_intents:
  - id: company_search_desearch_companies_search_post
    intent: Find companies by description
    question: How do I find companies that match a plain-language description?
  - id: company_enrich_desearch_companies_enrich_post
    intent: Enrich known company domains
    question: How do I collect contact data for companies I already know?
  - id: list_company_tasks_desearch_companies_tasks_get
    intent: List company search and enrich tasks
    question: Which company search and enrich tasks have I run?
  - id: get_company_task_desearch_companies_tasks__task_id__get
    intent: Check a company task's status
    question: Has my company search task finished yet?
  - id: get_company_results_desearch_companies_tasks__task_id__results_get
    intent: Read companies found so far
    question: What companies has my task found so far?
  - id: export_company_results_desearch_companies_tasks__task_id__export_get
    intent: Download company results as CSV or JSON
    question: How do I download all the companies my task found?
  - id: pause_company_task_desearch_companies_tasks__task_id__pause_post
    intent: Pause a company task
    question: How do I pause a company search task?
  - id: resume_company_task_desearch_companies_tasks__task_id__resume_post
    intent: Resume a paused company task
    question: How do I continue a company task I paused?
  phrasing_ops: 9
  slug: desearch-ai-company-search-api
- baseURL: https://api.desearch.ai
  baseurl_source: declared
  description: The Facebook Search API from desearch-ai — 6 operation(s) for facebook search.
  name: desearch-ai Facebook Search API
  phrasing_intents:
  - id: facebook_search_desearch_facebook_search_post
    intent: Search Meta Ad Library by keyword
    question: How do I find Meta Ad Library records about a product or campaign?
  - id: facebook_post_by_id_desearch_facebook_post__id__get
    intent: Get normalized metadata for a Facebook post
    question: What does Desearch return for a public Facebook post?
  - id: facebook_profile_desearch_facebook_profile__profile_id__get
    intent: Get normalized metadata for a Facebook profile or page
    question: How do I get the public metadata of a Facebook page?
  - id: facebook_profile_posts_desearch_facebook_profile__profile_id__posts_get
    intent: Get normalized public posts from a Facebook profile
    question: How do I get all public posts from a Facebook page?
  - id: facebook_comments_desearch_facebook_comments__post_id__get
    intent: Get normalized public comments on a Facebook post
    question: How do I get public comments on a Facebook post?
  - id: facebook_hashtag_desearch_facebook_hashtag__tag__get
    intent: Search Facebook hashtag results
    question: How do I see Meta Ad Library results for a hashtag?
  phrasing_ops: 6
  slug: desearch-ai-facebook-search-api
- baseURL: https://api.desearch.ai
  baseurl_source: declared
  description: The Instagram Search API from desearch-ai — 6 operation(s) for instagram search.
  name: desearch-ai Instagram Search API
  phrasing_intents:
  - id: instagram_search_desearch_instagram_search_post
    intent: Search public Instagram profiles by keyword
    question: How do I find public Instagram profiles by keyword or username?
  - id: instagram_media_desearch_instagram_media__id__get
    intent: Get normalized metadata for an Instagram post
    question: How do I retrieve the normalized metadata for a public Instagram post by its shortcode?
  - id: instagram_profile_desearch_instagram_profile__username__get
    intent: Get normalized public Instagram profile metadata
    question: How do I get normalized public profile metadata for an Instagram username?
  - id: instagram_profile_posts_desearch_instagram_profile__username__posts_get
    intent: Get normalized posts from an Instagram profile
    question: How do I get normalized posts from a public Instagram profile?
  - id: instagram_comments_desearch_instagram_comments__shortcode__get
    intent: Get normalized public comments on an Instagram post
    question: How do I get normalized public comments for an Instagram post by its shortcode?
  - id: instagram_hashtag_desearch_instagram_hashtag__tag__get
    intent: Get normalized media for an Instagram hashtag
    question: How do I get normalized public media for an Instagram hashtag?
  phrasing_ops: 6
  slug: desearch-ai-instagram-search-api
- baseURL: https://api.desearch.ai
  baseurl_source: declared
  conformant_ops: 2
  description: The Network Stats API from desearch-ai — 3 operation(s) for network stats.
  name: desearch-ai Network Stats API
  phrasing_intents:
  - id: get_network_stats_network_stats_get
    intent: Get public Desearch network stats
    question: How many requests is the Desearch network handling right now?
  - id: get_network_stats_history_network_stats_history_get
    intent: Get the last 20 minutes of network stats
    question: Can I see a one-second timeline of Desearch network activity from the last 20 minutes?
  - id: get_network_stats_stream_network_stats_stream_get
    intent: Stream live network stats
    question: How do I get a live stream of Desearch network stats?
  phrasing_ops: 3
  slug: desearch-ai-network-stats-api
- baseURL: https://api.desearch.ai
  baseurl_source: declared
  description: The People Search API from desearch-ai — 13 operation(s) for people search.
  name: desearch-ai People Search API
  phrasing_intents:
  - id: x_profile_search_desearch_people_search_x_post
    intent: Find X accounts by what they post
    question: How do I find X accounts that are talking about a given topic?
  - id: youtube_creator_search_desearch_people_search_youtube_post
    intent: Find YouTube creators by video topic
    question: How do I find YouTube creators whose videos are about a certain topic?
  - id: linkedin_profile_search_desearch_people_search_linkedin_post
    intent: Find LinkedIn members by role and posts
    question: How do I find LinkedIn members whose headline matches a role?
  - id: tiktok_creator_search_desearch_people_search_tiktok_post
    intent: Find TikTok creators by video topic
    question: How do I find TikTok creators whose videos are about a given topic?
  - id: list_people_profiles_desearch_people_profiles_get
    intent: List people your searches found
    question: Who did my searches on one platform find?
  - id: export_people_profiles_desearch_people_profiles_export_get
    intent: Download people your searches found
    question: Can I export everyone my searches found as CSV or JSON Lines?
  - id: list_people_tasks_desearch_people_tasks_get
    intent: List your People Search tasks
    question: Which People Search tasks have I run?
  - id: get_people_task_desearch_people_tasks__task_id__get
    intent: Check a People Search task
    question: How far along is a People Search task and how much has it cost?
  phrasing_ops: 13
  slug: desearch-ai-people-search-api
- baseURL: https://api.desearch.ai
  baseurl_source: declared
  description: The Search API from desearch-ai — 1 operation(s) for search.
  name: desearch-ai Search API
  phrasing_intents:
  - id: search_api_search_post
    intent: Search the web for passages
    question: Can I get the passages that best match a search query?
  phrasing_ops: 1
  slug: desearch-ai-search-api
- baseURL: https://api.desearch.ai
  baseurl_source: declared
  description: The TikTok Search API from desearch-ai — 7 operation(s) for tiktok search.
  name: desearch-ai TikTok Search API
  phrasing_intents:
  - id: tiktok_search_desearch_tiktok_search_post
    intent: Search public TikTok posts by keyword
    question: How do I find public TikTok videos about a given keyword?
  - id: tiktok_post_by_id_desearch_tiktok_post__id__get
    intent: Get normalized metadata for a TikTok post
    question: How do I get the normalized metadata for one public TikTok video?
  - id: tiktok_profile_desearch_tiktok_profile__username__get
    intent: Get normalized metadata for a TikTok profile
    question: How do I get the normalized profile metadata for a TikTok creator?
  - id: tiktok_profile_posts_desearch_tiktok_profile__username__posts_get
    intent: List normalized posts from a TikTok profile
    question: How do I get the normalized public posts from a TikTok creator?
  - id: tiktok_comments_desearch_tiktok_comments__video_id__get
    intent: List normalized comments on a TikTok video
    question: How do I get the normalized public comments on a TikTok video?
  - id: tiktok_hashtag_desearch_tiktok_hashtag__tag__get
    intent: List normalized posts for a TikTok hashtag
    question: How do I get the normalized public posts for a hashtag?
  - id: tiktok_trending_desearch_tiktok_trending_get
    intent: List normalized trending TikTok posts
    question: What are the trending TikTok videos in a region?
  phrasing_ops: 7
  slug: desearch-ai-tiktok-search-api
- baseURL: https://api.desearch.ai
  baseurl_source: declared
  description: The Web Search API from desearch-ai — 3 operation(s) for web search.
  name: desearch-ai Web Search API
  phrasing_intents:
  - id: web_search_web_get
    intent: Search the web for any topic
    question: How do I search the web for news or information with Desearch?
  - id: desearch_crawl_web_extract_get
    intent: Extract text or HTML from a web page
    question: How do I fetch the main content of a web page as plain text?
  - id: desearch_crawl_web_crawl_get
    intent: Extract a web page (legacy endpoint)
    question: Is there an older endpoint that still extracts a page's content as text or HTML?
  phrasing_ops: 3
  slug: desearch-ai-web-search-api
- baseURL: https://api.desearch.ai
  baseurl_source: declared
  description: The X Search API from desearch-ai — 9 operation(s) for x search.
  name: desearch-ai X Search API
  phrasing_intents:
  - id: twitter_search_twitter_get
    intent: Search X posts by keyword
    question: How do I find tweets about a keyword from a certain date range?
  - id: twitter_by_urls_twitter_urls_get
    intent: Fetch posts from URLs
    question: How do I get the full details of a tweet from its URL?
  - id: twitter_by_id_twitter_post_get
    intent: Get a single post by ID
    question: How do I look up one X post when I know its ID?
  - id: tweets_by_user_twitter_post_user_get
    intent: Search a user's X posts
    question: How do I search a user's timeline for a keyword?
  - id: get_retweeters_twitter_post_retweeters_get
    intent: List who retweeted a post
    question: Who retweeted a particular X post?
  - id: tweets_by_username_twitter_user_posts_get
    intent: Get a user's timeline posts
    question: How do I get the latest tweets from a username?
  - id: tweets_replies_by_user_twitter_replies_get
    intent: Get a user's tweets and replies
    question: How do I see both a user's own tweets and their replies?
  - id: tweets_replies_by_post_twitter_replies_post_get
    intent: Get replies to a post
    question: How do I see the replies to a specific X post?
  phrasing_ops: 9
  slug: desearch-ai-x-search-api
artifact_total: 44
common:
- group: other
  href: https://artifacts.apis.io/desearch-ai/capabilities/desearch-ai-capability-edges.yml
  title: desearch-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/desearch-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/desearch-ai/agentic-access/desearch-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/desearch-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/desearch-ai/plans/desearch-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/desearch-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/desearch-ai/rules/desearch-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/desearch-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/desearch-ai/json-ld/desearch-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/desearch-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/desearch-ai/vocabulary/desearch-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/desearch-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/desearch-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/desearch-ai/data-model/desearch-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/desearch-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/desearch-ai/conventions/desearch-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/desearch-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/desearch-ai/conventions/desearch-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/desearch-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.desearch.ai/security
- group: auth
  href: https://artifacts.apis.io/desearch-ai/authentication/desearch-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/desearch-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/desearch-ai/errors/desearch-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/desearch-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/desearch-ai/conformance/desearch-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/desearch-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/desearch-ai/llms/desearch-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/desearch-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/desearch-ai/hosts/desearch-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/desearch-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/desearch-ai/vendors/desearch-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/desearch-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/desearch-ai/packages/desearch-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/desearch-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/desearch-ai/packages/desearch-ai-packages.yml
  title: ''
  type: Packages
  url: packages/desearch-ai-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.desearch.ai/security
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.desearch.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://www.desearch.ai/docs/api-reference
- group: auth
  href: https://artifacts.apis.io/desearch-ai/security/desearch-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/desearch-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/desearch-ai/security/desearch-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/desearch-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/desearch-ai/security/desearch-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/desearch-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://desearch.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.desearch.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.desearch.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.desearch.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.desearch.ai/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Desearch-ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.desearch.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.desearch.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/desearch-ai/terms/desearch-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/desearch-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/desearch-ai/privacy/desearch-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/desearch-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/desearch-ai/compliance/desearch-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/desearch-ai-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/desearch-ai/data-license/desearch-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/desearch-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/desearch-ai/desearch-openclaw-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/desearch-ai/mcp-desearch
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/desearch-ai/desearch-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/desearch-ai/desearch-wox
created: '2026-10-30'
description: Desearch is a search API for AI agents on Bittensor. Subnet 22 builds Desearch's web index, and Desearch runs the search API on top of it. It returns current, source-linked context from the web and X (Twitter). One API key covers AI Search, Web Search, Extract, and X Search, so an agent can search, read pages, pull X data, or get an answer grounded in the returned sources.
finops:
- has_sources: true
  method: derived
  name: desearch-ai Finops
  primary_unit: ''
  service_category: ''
  slug: desearch-ai-finops
  template: true
image: https://www.desearch.ai/logo.png
json_schemas:
- name: CompanySearchRequest
  property_count: 9
  slug: desearch-ai-company-search-request
- name: CompanyTask
  property_count: 26
  slug: desearch-ai-company-task
- name: FacebookComment
  property_count: 7
  slug: desearch-ai-facebook-comment
- name: FacebookPost
  property_count: 15
  slug: desearch-ai-facebook-post
- name: FacebookProfile
  property_count: 10
  slug: desearch-ai-facebook-profile
- name: FacebookSearchRequest
  property_count: 3
  slug: desearch-ai-facebook-search-request
- name: InstagramComment
  property_count: 7
  slug: desearch-ai-instagram-comment
- name: InstagramMedia
  property_count: 13
  slug: desearch-ai-instagram-media
- name: InstagramProfile
  property_count: 12
  slug: desearch-ai-instagram-profile
- name: InstagramSearchRequest
  property_count: 3
  slug: desearch-ai-instagram-search-request
- name: InstagramSearchResult
  property_count: 8
  slug: desearch-ai-instagram-search-result
- name: NetworkStatsHistoryResponse
  property_count: 5
  slug: desearch-ai-network-stats-history-response
- name: NetworkStatsResponse
  property_count: 8
  slug: desearch-ai-network-stats-response
- name: PeopleTask
  property_count: 25
  slug: desearch-ai-people-task
- name: ResponseData
  property_count: 8
  slug: desearch-ai-response-data
- name: ScraperStreamingSynapseRequest
  property_count: 15
  slug: desearch-ai-scraper-streaming-synapse-request
- name: SearchRequest
  property_count: 7
  slug: desearch-ai-search-request
- name: SearchResponse
  property_count: 5
  slug: desearch-ai-search-response
- name: TikTokComment
  property_count: 7
  slug: desearch-ai-tik-tok-comment
- name: TikTokPost
  property_count: 15
  slug: desearch-ai-tik-tok-post
- name: TikTokProfile
  property_count: 11
  slug: desearch-ai-tik-tok-profile
- name: TikTokSearchRequest
  property_count: 4
  slug: desearch-ai-tik-tok-search-request
- name: TwitterScraperTweet
  property_count: 31
  slug: desearch-ai-twitter-scraper-tweet
- name: WebSearchResultsResponse
  property_count: 1
  slug: desearch-ai-web-search-results-response
jsonld:
- class_count: 120
  name: Desearch Ai Context
  property_count: 313
  slug: desearch-ai-context
layout: provider
modified: '2026-10-30'
name: desearch-ai
nav: Providers
network: true
overview: 'desearch-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including AI Search API, Company Search API, Facebook Search API, and 7 more. Tagged areas include Artificial Intelligence, Search, Web, Bittensor, and Company.


  The desearch-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  desearch-ai''s developer surface includes authentication, API reference, documentation, pricing, engineering blog, support, and 35 more developer resources.'
plans:
- name: desearch-ai Plans Pricing
  plan_count: 10
  slug: desearch-ai-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: desearch-ai API Rules
  rule_count: 15
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 2
  slug: desearch-ai-rules
score:
  band: strong
  composite: 59.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.56
  coverage:
    artifact_dirs: 37
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 74.1
    developer_ergonomics: 57.4
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/desearch-ai/desearch-ai-2026-11-03T130541.png
security:
- kind: authentication
  name: desearch-ai Authentication
  slug: desearch-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: desearch-ai Domain Security
  slug: desearch-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: desearch-ai Vulnerability Disclosure
  slug: desearch-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: desearch-ai Trust Center
  slug: desearch-ai-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 1
skills:
- name: search
  slug: desearch-ai-search
  url: https://artifacts.apis.io/desearch-ai/skills/desearch-ai-search.md
slug: desearch-ai
tags:
- Artificial Intelligence
- Search
- Web
- Bittensor
- Company
website: https://desearch.ai/
---
