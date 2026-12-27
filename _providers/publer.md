---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 29.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Publer Agentic Access
  operation_count: 21
  slug: publer-agentic-access
  summary_line: 21 operations · 6 acting
api_count: 1
apis:
- baseURL: https://app.publer.com/api/v1
  baseurl_source: declared
  description: The Accounts API from Publer — 1 operation for listing the social media accounts (Facebook, Instagram, X/Twitter, LinkedIn, TikTok, YouTube, Pinterest, Threads, Bluesky, Mastodon, Google Business, Wor
  name: Publer Accounts API
  phrasing_intents:
  - id: getAccounts
    intent: List social media accounts in a workspace
    question: Which social media accounts are connected to my workspace?
  phrasing_ops: 1
  slug: publer-accounts-api
- baseURL: https://app.publer.com/api/v1
  baseurl_source: declared
  description: 'The Analytics API from Publer — 7 operations for social analytics: available charts and chart data, per-post insights, hashtag insights and top hashtag posts, best times to post as a day/hour heatmap,'
  name: Publer Analytics API
  phrasing_intents:
  - id: getAnalyticsByAccountIdBestTimes
    intent: Get the best posting times for an account
    question: When is the best time to post for my account based on past performance?
  - id: getAnalyticsCharts
    intent: List available analytics charts
    question: Which analytics charts are available for my workspace?
  - id: getAnalyticsChartData
    intent: Get data for specific analytics charts
    question: How do I pull the current and previous period data for my analytics charts?
  - id: getAnalyticsByAccountIdHashtagInsights
    intent: Get hashtag performance insights
    question: Which hashtags are performing best on my account?
  - id: getAnalyticsByAccountIdHashtagPerformingPosts
    intent: Get top-performing posts using a hashtag
    question: Which of my posts using a hashtag got the most engagement?
  - id: getAnalyticsMembers
    intent: Get posting activity for workspace members
    question: How much has each team member posted and engaged?
  - id: getAnalyticsByAccountIdPostInsights
    intent: Get analytics for published posts
    question: What are the engagement numbers for my published posts?
  phrasing_ops: 7
  slug: publer-analytics-api
- baseURL: https://app.publer.com/api/v1
  baseurl_source: declared
  description: The Competitors API from Publer — 2 operations for listing the competitor accounts tracked against one of your social accounts and comparing followers, engagement, reach and posting mix against them.
  name: Publer Competitors API
  phrasing_intents:
  - id: getCompetitorsByAccountId
    intent: List a social account's competitors
    question: Which competitor accounts does a social media account have?
  - id: getCompetitorsByAccountIdAnalytics
    intent: Get competitor analytics for a social account
    question: How are my competitors performing on a given social account?
  phrasing_ops: 2
  slug: publer-competitors-api
- baseURL: https://app.publer.com/api/v1
  baseurl_source: declared
  description: The Jobs API from Publer — 1 operation for resolving the asynchronous job returned by every write on the Publer API. Scheduling, publishing and media-from-URL uploads all return 202 with a job_id; thi
  name: Publer Jobs API
  phrasing_intents:
  - id: getJobStatusByJobId
    intent: Check the status of an asynchronous job
    question: Has my scheduled post finished processing?
  phrasing_ops: 1
  slug: publer-jobs-api
- baseURL: https://app.publer.com/api/v1
  baseurl_source: declared
  description: 'The Media API from Publer — 3 operations for the workspace media library: list and filter photos, videos and GIFs by type, usage, source and search term, upload a file directly as multipart, or upload'
  name: Publer Media API
  phrasing_intents:
  - id: getMedia
    intent: List media items in the library
    question: Which images and videos are in my media library?
  - id: postMedia
    intent: Upload a media file to the library
    question: How do I upload an image or video to use in social posts?
  - id: postMediaFromUrl
    intent: Import media from a URL
    question: Can I import a video into the library from a URL?
  phrasing_ops: 3
  slug: publer-media-api
- baseURL: https://app.publer.com/api/v1
  baseurl_source: declared
  description: 'The Posts API from Publer — 5 operations covering the content lifecycle: list posts with state, date, account, member and full-text filters, schedule a bulk payload of per-network content, publish imm'
  name: Publer Posts API
  phrasing_intents:
  - id: getPosts
    intent: List scheduled and published posts
    question: Which posts are scheduled or published in my workspace?
  - id: deletePosts
    intent: Delete posts by ID
    question: How do I delete posts I scheduled by mistake?
  - id: schedulePosts
    intent: Schedule posts for publishing
    question: How do I schedule a batch of posts to publish later?
  - id: createPost
    intent: Create a draft or scheduled post
    question: How do I create a new social media post and save it as a draft?
  - id: putPostsById
    intent: Update an existing post
    question: How do I edit a post that hasn't been published yet?
  phrasing_ops: 5
  slug: publer-posts-api
- baseURL: https://app.publer.com/api/v1
  baseurl_source: declared
  description: The Users API from Publer — 1 operation returning the profile of the currently authenticated user (id, email, name and picture), used to adapt an integration to the user identity behind an API key.
  name: Publer Users API
  phrasing_intents:
  - id: getUsersMe
    intent: Get the current user
    question: Which user is my API key authenticated as?
  phrasing_ops: 1
  slug: publer-users-api
- baseURL: https://app.publer.com/api/v1
  baseurl_source: declared
  description: The Workspaces API from Publer — 1 operation listing every workspace the authenticated user can reach, with owner, members, plan and picture. The workspace id it returns is required as the Publer-Work
  name: Publer Workspaces API
  phrasing_intents:
  - id: getWorkspaces
    intent: List workspaces I have access to
    question: Which workspaces can I access with my API key?
  phrasing_ops: 1
  slug: publer-workspaces-api
artifact_total: 29
collections:
- collection_type: open
  name: Publer Accounts API
  slug: open-publer-accounts-api
- collection_type: open
  name: Publer Analytics API
  slug: open-publer-analytics-api
- collection_type: open
  name: Publer Competitors API
  slug: open-publer-competitors-api
- collection_type: open
  name: Publer Jobs API
  slug: open-publer-jobs-api
- collection_type: open
  name: Publer Media API
  slug: open-publer-media-api
- collection_type: open
  name: Publer Posts API
  slug: open-publer-posts-api
- collection_type: open
  name: Publer Users API
  slug: open-publer-users-api
- collection_type: open
  name: Publer Workspaces API
  slug: open-publer-workspaces-api
- collection_type: open
  name: Publer API
  slug: open-publer
common:
- group: other
  href: https://artifacts.apis.io/publer/capabilities/publer-capability-edges.yml
  title: Publer Business Capability Map
  type: CapabilityMap
  url: capabilities/publer-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/publer/agentic-access/publer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/publer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/publer/security/publer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/publer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/publer/authentication/publer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/publer-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Publer
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/publer
- group: company
  title: ''
  type: Website
  url: https://publer.com/
- group: docs
  title: ''
  type: Documentation
  url: https://publer.com/docs
- group: commercial
  href: https://artifacts.apis.io/publer/plans/publer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/publer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/publer/rate-limits/publer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/publer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/publer/finops/publer-finops.yml
  title: ''
  type: FinOps
  url: finops/publer-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://publer.com/blog/feed/
- group: agent
  href: https://artifacts.apis.io/publer/mcp/publer-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/publer-mcp.yml
- group: build
  href: https://artifacts.apis.io/publer/mcp/publer-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/publer-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/publer/llms/publer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/publer-llms.txt
- group: build
  href: https://artifacts.apis.io/publer/packages/publer-packages.yml
  title: ''
  type: Packages
  url: packages/publer-packages.yml
- group: design
  href: https://artifacts.apis.io/publer/conventions/publer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/publer-conventions.yml
- group: design
  href: https://artifacts.apis.io/publer/errors/publer-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/publer-problem-types.yml
- group: design
  href: https://artifacts.apis.io/publer/lifecycle/publer-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/publer-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.publer.com
- group: auth
  href: https://artifacts.apis.io/publer/scopes/publer-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/publer-scopes.yml
- group: design
  href: https://artifacts.apis.io/publer/conformance/publer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/publer-conformance.yml
- group: design
  href: https://artifacts.apis.io/publer/data-model/publer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/publer-data-model.yml
- group: agent
  href: https://artifacts.apis.io/publer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://publer.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://publer.com/docs/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://publer.com/docs/getting-started/quickstart
- group: operate
  title: ''
  type: Support
  url: https://publer.com/help
- group: operate
  title: ''
  type: HelpCenter
  url: https://publer.com/help
- group: operate
  title: ''
  type: Roadmap
  url: https://publer.com/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://publer.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://publer.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://publer.com/privacy
- group: commercial
  href: https://artifacts.apis.io/publer/terms/publer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/publer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/publer/privacy/publer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/publer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/publer/eligibility/publer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/publer-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/publer/ai-preferences/publer-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/publer-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/publer/data-license/publer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/publer-data-license.yml
created: '2026-06-25'
description: 'Publer is a social-media scheduling and management platform for planning, creating, publishing and analyzing content across Facebook, Instagram, X/Twitter, LinkedIn, TikTok, YouTube, Pinterest, Threads, Bluesky, Mastodon, Google Business Profiles, WordPress and Telegram. The Publer API (v1) is a RESTful JSON interface at https://app.publer.com/api/v1 covering 21 operations: schedule and publish posts, update and delete them, manage connected social accounts and workspaces, upload and list media, resolve asynchronous jobs, and read analytics including post insights, hashtag performance, best times to post and competitor comparison. Authentication is an API key sent as Authorization: Bearer-API with a Publer-Workspace-Id header, scoped per key. Publer also ships a first-party hosted MCP server in beta. API access is limited to Enterprise plan users, Business plan users in good standing, and Top Ambassadors.'
finops:
- has_sources: true
  method: derived
  name: Publer Finops
  primary_unit: ''
  service_category: ''
  slug: publer-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/publer.png
layout: provider
modified: '2026-08-13'
name: Publer
nav: Providers
network: true
overview: 'Publer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Accounts API, Analytics API, Competitors API, and 5 more. Tagged areas include Social Media, Scheduling, Publishing, Content Management, and Marketing.


  The Publer catalog on APIs.io includes 1 Spectral governance ruleset.


  Publer''s developer surface includes authentication, documentation, engineering blog, API reference, getting-started guide, support, pricing, and 31 more developer resources.'
plans:
- name: Publer Plans Pricing
  plan_count: 4
  slug: publer-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 18
  name: Publer Rate Limits
  slug: publer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Publer API Rules
  rule_count: 71
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 5
  slug: publer-rules
scopes:
- name: Publer Scopes
  scope_count: 5
  slug: publer-scopes
  summary_line: 5 scopes
score:
  band: developing
  composite: 48.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.58
  coverage:
    artifact_dirs: 38
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 58.5
    developer_ergonomics: 49.4
    discoverability: 71.7
    operational_transparency: 47.6
  previous_composite: 48.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/publer/publer-2026-08-17T081403.png
security:
- kind: authentication
  name: Publer Authentication
  slug: publer-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Publer Domain Security
  slug: publer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: publer-manage-scheduled-content
  slug: publer-manage-scheduled-content
  url: https://artifacts.apis.io/publer/skills/publer-manage-scheduled-content.md
- name: publer-pull-social-analytics
  slug: publer-pull-social-analytics
  url: https://artifacts.apis.io/publer/skills/publer-pull-social-analytics.md
- name: publer-schedule-a-post
  slug: publer-schedule-a-post
  url: https://artifacts.apis.io/publer/skills/publer-schedule-a-post.md
- name: publer-upload-media-and-publish
  slug: publer-upload-media-and-publish
  url: https://artifacts.apis.io/publer/skills/publer-upload-media-and-publish.md
slug: publer
tags:
- Social Media
- Scheduling
- Publishing
- Content Management
- Marketing
- Social Media Management
- Analytics
- Agents
- MCP
- Automation
website: https://publer.com/
---
