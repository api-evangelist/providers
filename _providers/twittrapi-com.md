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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 59
  human_in_the_loop: 0
  name: twittrapi-com Agentic Access
  operation_count: 112
  slug: twittrapi-com-agentic-access
  summary_line: 112 operations · 59 acting
api_count: 1
apis:
- baseURL: https://api.twittrapi.com
  baseurl_source: declared
  description: POST endpoints that act on your own X account with your session cookie and your own proxy. Never retried by the gateway.
  name: twittrapi-com Account actions API
  phrasing_intents:
  - id: clientCreate
    intent: Post a tweet from my account
    question: How do I post a tweet from my own X account?
  - id: clientReply
    intent: Reply to a tweet from my account
    question: How do I reply to a tweet from my own X account?
  - id: clientLike
    intent: Like a tweet from my account
    question: How do I like a tweet from my own X account?
  - id: clientUnlike
    intent: Unlike a tweet from my account
    question: How do I remove a like from a tweet on my own account?
  - id: clientRetweet
    intent: Retweet a tweet from my account
    question: How do I retweet a tweet from my own X account?
  - id: clientUnretweet
    intent: Undo a retweet from my account
    question: How do I undo a retweet on my own account?
  - id: clientDeletetweet
    intent: Delete one of my own tweets
    question: How do I delete a tweet I posted from my own account?
  - id: clientPin
    intent: Pin one of my own tweets
    question: How do I pin a tweet to the top of my profile?
  phrasing_ops: 64
  slug: twittrapi-com-account-actions-api
- baseURL: https://api.twittrapi.com
  baseurl_source: declared
  description: Your TwittrAPI key and balance.
  name: twittrapi-com Account API
  phrasing_intents:
  - id: getBalance
    intent: Check my prepaid key balance
    question: How many requests are left on my prepaid key?
  phrasing_ops: 1
  slug: twittrapi-com-account-api
- baseURL: https://api.twittrapi.com
  baseurl_source: declared
  description: Communities endpoints (read-only GET).
  name: twittrapi-com Communities API
  phrasing_intents:
  - id: communitiesSearchSearchterm
    intent: Search X Communities by keyword
    question: Which X Communities exist about a given keyword?
  - id: communitiesCommunityid
    intent: Get a community's details
    question: What are the rules and member count of a community?
  - id: communitiesCommunityidAbout
    intent: Get a community's About page
    question: What does a community's About page say about its rules and creation date?
  - id: communitiesCommunityidTweets
    intent: List tweets posted in a community
    question: What tweets have been posted in a community?
  - id: communitiesCommunityidMembers
    intent: List a community's members
    question: Who are the members of a community?
  - id: communitiesCommunityidMembersSearch
    intent: Find a member by username in a community
    question: Can I find a member of a community by their username?
  - id: communitiesCommunityidModerators
    intent: List a community's moderators and admins
    question: Who are the moderators and admins of a community?
  phrasing_ops: 7
  slug: twittrapi-com-communities-api
- baseURL: https://api.twittrapi.com
  baseurl_source: declared
  description: Jobs endpoints (read-only GET).
  name: twittrapi-com Jobs API
  phrasing_intents:
  - id: jobsSearchSearchterm
    intent: Search jobs by keyword
    question: How do I find jobs posted on X by keyword?
  - id: jobsJobid
    intent: Get a job listing
    question: What does a single job listing include?
  - id: jobsFindLocationTerm
    intent: Find job location IDs
    question: What location IDs can I use to filter job searches?
  phrasing_ops: 3
  slug: twittrapi-com-jobs-api
- baseURL: https://api.twittrapi.com
  baseurl_source: declared
  description: Lists endpoints (read-only GET).
  name: twittrapi-com Lists API
  phrasing_intents:
  - id: listsDetails
    intent: Get a list's details
    question: Who owns a list and how many members and subscribers does it have?
  - id: listsTweets
    intent: Get the tweets from a list
    question: What are the latest tweets from the members of a list?
  - id: listsMembers
    intent: List the members of a list
    question: Which accounts are members of a list?
  - id: listsFollowers
    intent: List the followers of a list
    question: Which accounts follow a list?
  phrasing_ops: 4
  slug: twittrapi-com-lists-api
- baseURL: https://api.twittrapi.com
  baseurl_source: declared
  description: Misc endpoints (read-only GET).
  name: twittrapi-com Misc API
  phrasing_intents:
  - id: miscEmojis
    intent: List X's hashflags
    question: Which hashtags show a custom emoji on X?
  - id: spacesSpaceid
    intent: Get a Space's details
    question: Who hosts a Space and who is in it?
  phrasing_ops: 2
  slug: twittrapi-com-misc-api
- baseURL: https://api.twittrapi.com
  baseurl_source: declared
  description: Search endpoints (read-only GET).
  name: twittrapi-com Search API
  phrasing_intents:
  - id: search
    intent: Search tweets or people
    question: How do I search tweets with the same syntax as the X search box?
  phrasing_ops: 1
  slug: twittrapi-com-search-api
- baseURL: https://api.twittrapi.com
  baseurl_source: declared
  description: Trends endpoints (read-only GET).
  name: twittrapi-com Trends API
  phrasing_intents:
  - id: trendsLocationid
    intent: Get trending topics for a place
    question: What is trending on X right now in a given country?
  - id: miscLocations
    intent: List places with trends
    question: Which places have trending topics on X?
  phrasing_ops: 2
  slug: twittrapi-com-trends-api
- baseURL: https://api.twittrapi.com
  baseurl_source: declared
  description: Tweets endpoints (read-only GET).
  name: twittrapi-com Tweets API
  phrasing_intents:
  - id: tweetTweetid
    intent: Get a tweet with its replies
    question: How do I read a tweet along with the replies it got?
  - id: simpletweetTweetid
    intent: Get a single tweet without replies
    question: Can I fetch just one tweet without the replies?
  - id: tweetTweetsByIds
    intent: Fetch several tweets by ID
    question: Can I fetch up to 100 tweets in one call?
  - id: tweetTweetidArticle
    intent: Get a tweet with its attached article
    question: How do I read the full article behind a tweet?
  - id: tweetTweetidReplies
    intent: List only the replies to a tweet
    question: Can I see just the replies to a tweet, not the tweet itself?
  - id: tweetTweetidThread
    intent: Get the author's thread around a tweet
    question: Can I see the author's own thread around a tweet?
  - id: tweetTweetidFavorites
    intent: List who liked my own tweet
    question: Who liked one of my own tweets?
  - id: tweetTweetidRetweets
    intent: List who retweeted a tweet
    question: Can I see who retweeted a given tweet?
  phrasing_ops: 9
  slug: twittrapi-com-tweets-api
- baseURL: https://api.twittrapi.com
  baseurl_source: declared
  description: Users endpoints (read-only GET).
  name: twittrapi-com Users API
  phrasing_intents:
  - id: userByUsernameUsername
    intent: Look up a user profile by handle
    question: How do I get the profile of a Twitter account from its username?
  - id: userUserid
    intent: Look up a user profile by numeric ID
    question: How do I fetch a Twitter profile when I already have the user's numeric ID?
  - id: userUsersByIds
    intent: Look up several users by ID
    question: How do I fetch profiles for up to 500 users in one call?
  - id: userUsernamesToIds
    intent: Convert handles to numeric user IDs
    question: How do I turn a list of Twitter handles into their numeric user IDs?
  - id: usernameToIdUsername
    intent: Get one user ID from a handle
    question: What is the numeric user ID behind a Twitter handle?
  - id: userAboutUsername
    intent: Get the About this account panel data
    question: How do I see the location, join date and username changes for a Twitter account?
  - id: userAboutBatch
    intent: Get About this account data for many handles
    question: How do I get the About this account data for up to 20 Twitter accounts in one request?
  - id: userUseridTweets
    intent: Get a user's tweets (not replies)
    question: How do I pull a Twitter user's own tweets, newest first?
  phrasing_ops: 19
  slug: twittrapi-com-users-api
artifact_total: 37
common:
- group: other
  href: https://artifacts.apis.io/twittrapi-com/capabilities/twittrapi-com-capability-edges.yml
  title: twittrapi-com Business Capability Map
  type: CapabilityMap
  url: capabilities/twittrapi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/twittrapi-com/agentic-access/twittrapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/twittrapi-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/twittrapi-com/plans/twittrapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/twittrapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/twittrapi-com/rules/twittrapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/twittrapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/twittrapi-com/json-ld/twittrapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/twittrapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/twittrapi-com/vocabulary/twittrapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/twittrapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/twittrapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/twittrapi-com/data-model/twittrapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/twittrapi-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/twittrapi-com/security/twittrapi-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/twittrapi-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/twittrapi-com/authentication/twittrapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/twittrapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/twittrapi-com/errors/twittrapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/twittrapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/twittrapi-com/conformance/twittrapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/twittrapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/twittrapi-com/llms/twittrapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/twittrapi-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/twittrapi-com/well-known/twittrapi-com-twittrapi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/twittrapi-com-twittrapi-security.txt
- group: auth
  href: https://artifacts.apis.io/twittrapi-com/well-known/twittrapi-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/twittrapi-com-security.txt
- group: agent
  href: https://artifacts.apis.io/twittrapi-com/well-known/twittrapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/twittrapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/twittrapi-com/hosts/twittrapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/twittrapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/twittrapi-com/vendors/twittrapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/twittrapi-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/twittrapi-com/packages/twittrapi-com-packages.yml
  title: ''
  type: SDKs
  url: packages/twittrapi-com-packages.yml
- group: build
  href: https://artifacts.apis.io/twittrapi-com/packages/twittrapi-com-packages.yml
  title: ''
  type: Packages
  url: packages/twittrapi-com-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.twittrapi.com/register
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.twittrapi.com</code
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/twittrapi
- group: auth
  href: https://artifacts.apis.io/twittrapi-com/security/twittrapi-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/twittrapi-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/twittrapi-com/security/twittrapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/twittrapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://twittrapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.twittrapi.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.twittrapi.com/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.twittrapi.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.twittrapi.com/status
- group: company
  title: ''
  type: Blog
  url: https://www.twittrapi.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.twittrapi.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.twittrapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.twittrapi.com/privacy
- group: commercial
  href: https://artifacts.apis.io/twittrapi-com/terms/twittrapi-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/twittrapi-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/twittrapi-com/privacy/twittrapi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/twittrapi-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/twittrapi-com/eligibility/twittrapi-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/twittrapi-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/twittrapi-com/ai-preferences/twittrapi-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/twittrapi-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/twittrapi-com/data-license/twittrapi-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/twittrapi-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/twittrapi/twittrapi-skills
created: '2026-10-31'
description: TwittrAPI provides a REST and real‑time streaming API for Twitter/X data, delivering new tweets from watched accounts via webhook in seconds. Pricing starts at $0.0033 per 1,000 tweets, with prepaid plans and no need for an X developer account. The service supports AI agents, MCP servers, LangChain, LlamaIndex, crypto monitoring, social listening, and offers SDKs, no‑code integrations, and enterprise volume pricing.
finops:
- has_sources: true
  method: derived
  name: twittrapi-com Finops
  primary_unit: ''
  service_category: ''
  slug: twittrapi-com-finops
  template: true
image: https://www.twittrapi.com/opengraph-image
json_schemas:
- name: CommunityPage
  property_count: 4
  slug: twittrapi-com-community-page
- name: DataPassthrough
  property_count: 1
  slug: twittrapi-com-data-passthrough
- name: JobLocationPage
  property_count: 4
  slug: twittrapi-com-job-location-page
- name: RawPassthrough
  property_count: 0
  slug: twittrapi-com-raw-passthrough
- name: TrendLocationPage
  property_count: 4
  slug: twittrapi-com-trend-location-page
- name: TrendPage
  property_count: 4
  slug: twittrapi-com-trend-page
- name: TweetPage
  property_count: 4
  slug: twittrapi-com-tweet-page
- name: UserPage
  property_count: 4
  slug: twittrapi-com-user-page
jsonld:
- class_count: 28
  name: Twittrapi Com Context
  property_count: 74
  slug: twittrapi-com-context
layout: provider
modified: '2026-10-31'
name: twittrapi-com
nav: Providers
network: true
overview: 'twittrapi-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account actions API, Account API, Communities API, and 7 more. Tagged areas include Company, Twitter, X, Data API, and MCP.


  The twittrapi-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  twittrapi-com''s developer surface includes authentication, signup flow, documentation, API reference, getting-started guide, support, engineering blog, and 33 more developer resources.'
plans:
- name: twittrapi-com Plans Pricing
  plan_count: 1
  slug: twittrapi-com-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: twittrapi-com Rate Limits
  slug: twittrapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: twittrapi-com API Rules
  rule_count: 19
  severity_counts:
    error: 17
    hint: 0
    info: 1
    warn: 1
  slug: twittrapi-com-rules
score:
  band: strong
  composite: 59.5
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
    base: 58.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.51
  coverage:
    artifact_dirs: 45
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 74.5
    developer_ergonomics: 64.4
    discoverability: 83.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.5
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
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/twittrapi-com/twittrapi-com-2026-11-03T145322.png
security:
- kind: authentication
  name: twittrapi-com Authentication
  slug: twittrapi-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: twittrapi-com Domain Security
  slug: twittrapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: twittrapi-com Vulnerability Disclosure
  slug: twittrapi-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 10
skills:
- name: twittrapi-com-account-actions
  slug: twittrapi-com-account-actions
  url: https://artifacts.apis.io/twittrapi-com/skills/twittrapi-com-account-actions.md
- name: twittrapi-com-account
  slug: twittrapi-com-account
  url: https://artifacts.apis.io/twittrapi-com/skills/twittrapi-com-account.md
- name: twittrapi-com-communities
  slug: twittrapi-com-communities
  url: https://artifacts.apis.io/twittrapi-com/skills/twittrapi-com-communities.md
- name: twittrapi-com-jobs
  slug: twittrapi-com-jobs
  url: https://artifacts.apis.io/twittrapi-com/skills/twittrapi-com-jobs.md
- name: twittrapi-com-lists
  slug: twittrapi-com-lists
  url: https://artifacts.apis.io/twittrapi-com/skills/twittrapi-com-lists.md
- name: twittrapi-com-misc
  slug: twittrapi-com-misc
  url: https://artifacts.apis.io/twittrapi-com/skills/twittrapi-com-misc.md
- name: twittrapi-com-search
  slug: twittrapi-com-search
  url: https://artifacts.apis.io/twittrapi-com/skills/twittrapi-com-search.md
- name: twittrapi-com-trends
  slug: twittrapi-com-trends
  url: https://artifacts.apis.io/twittrapi-com/skills/twittrapi-com-trends.md
- name: twittrapi-com-tweets
  slug: twittrapi-com-tweets
  url: https://artifacts.apis.io/twittrapi-com/skills/twittrapi-com-tweets.md
- name: twittrapi-com-users
  slug: twittrapi-com-users
  url: https://artifacts.apis.io/twittrapi-com/skills/twittrapi-com-users.md
slug: twittrapi-com
tags:
- Company
- Twitter
- X
- Data API
- MCP
website: https://twittrapi.com/
---
