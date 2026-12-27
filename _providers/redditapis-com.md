---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: signal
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 0
  name: redditapis-com Agentic Access
  operation_count: 148
  slug: redditapis-com-agentic-access
  summary_line: 148 operations · 44 acting
api_count: 1
apis:
- description: Redditapis provides a hosted REST API for Reddit data, supporting read, search, posting, voting, direct messages and monitoring.
  name: Redditapis API
  slug: redditapis-api
- baseURL: https://api.redditapis.com
  baseurl_source: declared
  description: Read your account balance, usage, and payment history. Free.
  name: redditapis-com Account API
  phrasing_intents:
  - id: account-me
    intent: Get my account info and balance
    question: What is my current account balance and usage summary?
  - id: account-payments
    intent: List my top-up payment history
    question: How do I see the payments I've made to my account?
  phrasing_ops: 2
  slug: redditapis-com-account-api
- baseURL: https://api.redditapis.com
  baseurl_source: declared
  description: Log in with a username + password to obtain the session cookies used by write, vote, profile, and DM actions.
  name: redditapis-com Auth API
  phrasing_intents:
  - id: reddit-login
    intent: Log in to Reddit and get session cookies
    question: How do I log in to Reddit with a username and password and get the session cookies I need for writes?
  - id: reddit-session-connect
    intent: Store a Reddit session server-side
    question: How do I store my Reddit session cookies so an agent never carries them?
  - id: reddit-session-status
    intent: Check whether a Reddit session is stored
    question: Is a Reddit session stored for my account?
  - id: reddit-session-disconnect
    intent: Delete the stored Reddit session
    question: How do I delete the stored Reddit session for my account?
  phrasing_ops: 4
  slug: redditapis-com-auth-api
- baseURL: https://api.redditapis.com
  baseurl_source: declared
  description: Send DMs and read the logged-in account's DM threads and messages.
  name: redditapis-com Direct Messages API
  phrasing_intents:
  - id: reddit-dm-send
    intent: Send a direct message to a user
    question: How do I send a private message to a Reddit user?
  - id: reddit-dm-threads
    intent: List direct message threads
    question: Which direct message threads does my account have?
  - id: reddit-dm-messages
    intent: Fetch messages in one DM thread
    question: How do I read the messages in one direct message thread?
  phrasing_ops: 3
  slug: redditapis-com-direct-messages-api
- baseURL: https://api.redditapis.com
  baseurl_source: declared
  description: 'Send a bug, idea or missing-capability report to the RedditAPIs team and read its status later. Built for AI agents: the official MCP server drafts reports locally and sends them only after the user r'
  name: redditapis-com Feedback API
  phrasing_intents:
  - id: feedback-create
    intent: Report a bug, idea or missing capability
    question: How do I report a bug in an endpoint to RedditAPIs?
  - id: feedback-list
    intent: List my feedback reports
    question: Which bug reports and ideas have I sent to RedditAPIs?
  - id: feedback-get
    intent: Check a feedback report's status
    question: Has the team responded to a feedback report I sent?
  phrasing_ops: 3
  slug: redditapis-com-feedback-api
- baseURL: https://api.redditapis.com
  baseurl_source: declared
  description: Subreddit post listings and full-text search across posts, communities, comments, media, and users.
  name: redditapis-com Listings & Search API
  phrasing_intents:
  - id: reddit-posts
    intent: List posts from a subreddit
    question: How do I get the latest posts from a subreddit?
  - id: reddit-sub-top
    intent: Get a subreddit's top posts
    question: What are the most upvoted posts in a subreddit?
  - id: reddit-sub-comments
    intent: Stream a subreddit's newest comments
    question: How can I see every new comment across a subreddit?
  - id: reddit-sub-about
    intent: Get a subreddit's public metadata
    question: What is a subreddit's title, description and subscriber count?
  - id: reddit-sub-rules
    intent: Get a subreddit's posting rules
    question: What are the posting rules of a subreddit?
  - id: reddit-sub-can-post
    intent: Check whether I can post in a subreddit
    question: Will a post I submit to this subreddit go through?
  - id: reddit-sub-flairs
    intent: List a subreddit's post flairs
    question: What post flairs does a subreddit offer?
  - id: reddit-sub-moderators
    intent: List a subreddit's moderators
    question: Who are the moderators of a subreddit?
  phrasing_ops: 22
  slug: redditapis-com-listings-search-api
- baseURL: https://api.redditapis.com
  baseurl_source: declared
  description: Manage monitors that watch subreddits, or all of Reddit at once, for matching posts and push them to a webhook, plus register/test/delete webhooks and read delivery history. Billed as a flat monthly p
  name: redditapis-com Monitoring API
  phrasing_intents:
  - id: monitor-add
    intent: Create a monitor to watch Reddit
    question: How do I watch every post on Reddit for a given keyword?
  - id: monitor-list
    intent: List my monitors
    question: Which monitors do I have set up?
  - id: monitor-update
    intent: Update a monitor's filter or cadence
    question: Can I change the cadence of an existing monitor?
  - id: monitor-remove
    intent: Delete a monitor
    question: How do I stop a monitor from matching posts forever?
  - id: monitor-health
    intent: Check a monitor's delivery health
    question: Has my monitor hit its daily delivery cap?
  - id: monitor-deliveries
    intent: List a monitor's delivered posts
    question: What posts has a monitor actually delivered to my webhook?
  - id: monitor-webhook-create
    intent: Register a webhook for monitor deliveries
    question: How do I get monitor matches sent to my own server?
  - id: monitor-webhook-list
    intent: List my delivery webhooks
    question: Which webhooks have I registered for monitor deliveries?
  phrasing_ops: 11
  slug: redditapis-com-monitoring-api
- baseURL: https://api.redditapis.com
  baseurl_source: declared
  description: Single post details and full comment trees.
  name: redditapis-com Posts API
  phrasing_intents:
  - id: reddit-post-by-id
    intent: Get a single Reddit post by id
    question: Can I fetch one Reddit post's details when I only have its id?
  - id: reddit-comments
    intent: Get the full comment tree of a post
    question: How do I read every comment and reply on a Reddit post?
  - id: reddit-post-comments-by-id
    intent: Get a post's comment tree by id
    question: Can I get the full comment thread of a post when I have its id?
  - id: reddit-post-duplicates
    intent: Find other posts about the same link
    question: Which other Reddit posts discuss the same link as this one?
  - id: reddit-post-comments-expanded
    intent: Read a post's full comment thread
    question: How do I read a Reddit post's comment tree with collapsed replies expanded?
  - id: reddit-comments-by-post-id
    intent: Get a post's comment tree by id (alias)
    question: Is there an alias for fetching a post's comments by id?
  - id: reddit-comment-by-id
    intent: Get a single comment by id
    question: Can I fetch one comment's body and score by its id?
  - id: reddit-by-id
    intent: Fetch several posts by id in one call
    question: Can I fetch a batch of Reddit posts by their fullnames in a single call?
  phrasing_ops: 10
  slug: redditapis-com-posts-api
- baseURL: https://api.redditapis.com
  baseurl_source: declared
  description: Update the logged-in account's bio, display name, avatar, and banner.
  name: redditapis-com Profile API
  phrasing_intents:
  - id: reddit-profile-description
    intent: Update my profile bio
    question: How do I change the bio text on my Reddit profile?
  - id: reddit-profile-display-name
    intent: Set my profile display name
    question: How do I change the name people see next to my username?
  - id: reddit-profile-avatar
    intent: Upload an avatar or banner
    question: How do I upload a new profile picture?
  phrasing_ops: 3
  slug: redditapis-com-profile-api
- baseURL: https://api.redditapis.com
  baseurl_source: declared
  description: Public user profiles and recent comments.
  name: redditapis-com Users API
  phrasing_intents:
  - id: reddit-users-batch
    intent: Look up many Reddit accounts by fullname
    question: Can I fetch up to 100 Reddit users' karma and profile images in one call?
  - id: reddit-user
    intent: Get a Reddit user's public profile
    question: How old is a Reddit user and how much karma do they have?
  - id: reddit-user-comments
    intent: List a Reddit user's recent comments
    question: What has a Reddit user been commenting on recently?
  - id: reddit-user-submitted
    intent: List a Reddit user's submitted posts
    question: What posts has a Reddit user submitted?
  - id: reddit-user-upvoted
    intent: List what a user has upvoted
    question: What has a Reddit user upvoted?
  - id: reddit-user-saved
    intent: List a user's saved posts and comments
    question: What has a Reddit user saved to their library?
  - id: reddit-user-hidden
    intent: List a user's hidden posts and comments
    question: What has a Reddit user hidden from their feed?
  - id: reddit-user-gilded
    intent: List a user's gilded posts and comments
    question: What has a Reddit user gilded?
  phrasing_ops: 9
  slug: redditapis-com-users-api
- baseURL: https://api.redditapis.com
  baseurl_source: declared
  description: Post comments and cast votes on behalf of a logged-in account.
  name: redditapis-com Write API
  phrasing_intents:
  - id: reddit-schedule-create
    intent: Schedule a post or comment
    question: How do I schedule a comment to be posted later?
  - id: reddit-schedule-list
    intent: List scheduled posts and comments
    question: Which posts and comments have I scheduled to go out later?
  - id: reddit-schedule-cancel
    intent: Cancel a scheduled post or comment
    question: How do I cancel a scheduled post before it runs?
  - id: reddit-comment
    intent: Comment on a post via the legacy path
    question: Can I post a comment on a Reddit post through the older v1 write path?
  - id: reddit-submit
    intent: Create a post
    question: How do I create a self post, link post or poll on Reddit?
  - id: reddit-comment-v2
    intent: Comment on a post via the v2 path
    question: Is there a v2 write path for posting comments on Reddit?
  - id: reddit-vote
    intent: Vote on a post or comment
    question: How do I upvote or downvote a Reddit post or comment?
  phrasing_ops: 7
  slug: redditapis-com-write-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/redditapis-com/capabilities/redditapis-com-capability-edges.yml
  title: redditapis-com Business Capability Map
  type: CapabilityMap
  url: capabilities/redditapis-com-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/redditapis-com/rate-limits/redditapis-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/redditapis-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/redditapis-com/plans/redditapis-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/redditapis-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/redditapis-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/redditapis-com/changelog/redditapis-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/redditapis-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/redditapis-com/conventions/redditapis-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/redditapis-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/redditapis-com/authentication/redditapis-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/redditapis-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/redditapis-com/conformance/redditapis-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/redditapis-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/redditapis-com/llms/redditapis-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/redditapis-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/redditapis-com/well-known/redditapis-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/redditapis-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/redditapis-com/hosts/redditapis-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/redditapis-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/redditapis-com/vendors/redditapis-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/redditapis-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/redditapis-com/packages/redditapis-com-packages.yml
  title: ''
  type: Packages
  url: packages/redditapis-com-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.redditapis.com/signup
- group: build
  title: ''
  type: SDKs
  url: https://www.redditapis.com/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.redditapis.com/privacy-and-data-handling
- group: company
  title: ''
  type: Newsroom
  url: https://www.redditapis.com/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.redditapis.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.redditapis.com/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.redditapis.com\
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/redditapis
- group: auth
  href: https://artifacts.apis.io/redditapis-com/security/redditapis-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redditapis-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://redditapis.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.redditapis.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.redditapis.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.redditapis.com/blogs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.redditapis.com/terms-of-service
- group: other
  href: https://artifacts.apis.io/redditapis-com/privacy/redditapis-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/redditapis-com-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/redditapis/redditapis-skills
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.redditapis.com/openapi.json
  - status: 401
    url: https://api.redditapis.com/mcp
  - status: 401
    url: https://api.redditapis.com/api/graphql
  - status: 200
    url: https://redditapis.com/
  reason: partner-login
  state: gated
created: '2026-10-31'
description: Redditapis.com provides a hosted, pay‑per‑call REST API for Reddit data, enabling reading, posting, voting, and direct messaging without the need for Reddit’s OAuth app review or subscription. The service offers transparent pricing starting at $0.0015 per call, free starter credits, and a simple bearer‑token authentication model. It is operated by an independent developer team, not affiliated with Reddit Inc., and aims to give developers immediate access to Reddit’s functionality for AI agents, bots, and applications.
finops:
- has_sources: true
  method: derived
  name: redditapis-com Finops
  primary_unit: ''
  service_category: ''
  slug: redditapis-com-finops
  template: true
image: https://www.redditapis.com/og.png
jsonld:
- class_count: 1
  name: Redditapis Com Context
  property_count: 6
  slug: redditapis-com-context
layout: provider
modified: '2026-10-31'
name: redditapis-com
nav: Providers
network: true
overview: 'redditapis-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Account API, Auth API, Direct Messages API, and 8 more. Tagged areas include Company, Reddit, Pay-per-call, and Artificial Intelligence.


  The redditapis-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  redditapis-com''s developer surface includes changelog, authentication, signup flow, getting-started guide, documentation, pricing, engineering blog, and 22 more developer resources.'
plans:
- name: redditapis-com Plans Pricing
  plan_count: 16
  slug: redditapis-com-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 3
  name: redditapis-com Rate Limits
  slug: redditapis-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: redditapis-com API Rules
  rule_count: 19
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 3
  slug: redditapis-com-rules
score:
  band: strong
  composite: 56.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.82
  coverage:
    artifact_dirs: 40
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 31.8
    contract_quality: 61.7
    developer_ergonomics: 52.8
    discoverability: 76.8
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/redditapis-com/redditapis-com-2026-11-03T142101.png
security:
- kind: authentication
  name: redditapis-com Authentication
  slug: redditapis-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: redditapis-com Domain Security
  slug: redditapis-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: redditapis-com-search
  slug: redditapis-com-search
  url: https://artifacts.apis.io/redditapis-com/skills/redditapis-com-search.md
slug: redditapis-com
tags:
- Company
- Reddit
- Pay-per-call
- Artificial Intelligence
website: https://redditapis.com/
---
