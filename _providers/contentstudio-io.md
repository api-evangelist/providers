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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 71.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 132
  human_in_the_loop: 1
  name: ContentStudio Agentic Access
  operation_count: 397
  slug: contentstudio-io-agentic-access
  summary_line: 397 operations · 132 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Hosted remote (streamable HTTP) Model Context Protocol server that lets MCP clients such as Claude, ChatGPT, Claude Code, Cursor and LangChain fetch workspaces and connected accounts, create and sched
  name: ContentStudio MCP Server
  slug: contentstudio-mcp-server
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Initiate OAuth-based account connections, reconnect expired tokens, and add credential-based accounts (Bluesky, Facebook Group).
  name: ContentStudio 🔗 Account Connection API
  slug: contentstudio-io-account-connection-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: ⚙️ Account Preferences
  name: ContentStudio ⚙️ Account Preferences API
  slug: contentstudio-io-account-preferences-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Weekly posting queue of a social account
  name: ContentStudio ⏱️ Account Queue API
  slug: contentstudio-io-account-queue-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Generate an ordered, branded carousel (slides plus one caption), edit it, and schedule it with the posts API
  name: ContentStudio 🎠 AI Carousels API
  slug: contentstudio-io-ai-carousels-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Synchronous AI image generation and image tools
  name: ContentStudio 🎨 AI Images API
  slug: contentstudio-io-ai-images-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Async AI video generation, tools, and job status
  name: ContentStudio 🎬 AI Videos API
  slug: contentstudio-io-ai-videos-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Retrieve Bluesky account analytics — current follower totals, authored-post performance (likes, reposts, replies, quotes), publishing behaviour, top posts, single post detail, posting cadence and hash
  name: 'ContentStudio 📊 Analytics: Bluesky API'
  slug: contentstudio-io-analytics-bluesky-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: 📄 Analytics Reports
  name: ContentStudio 📄 Analytics Reports API
  slug: contentstudio-io-analytics-reports-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: 🔗 Analytics Share Links
  name: ContentStudio 🔗 Analytics Share Links API
  slug: contentstudio-io-analytics-share-links-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Retrieve Threads account analytics — follower totals and demographics, profile views and link clicks, post performance (likes, replies, reposts, quotes), publishing behaviour, top posts, single post d
  name: 'ContentStudio 📊 Analytics: Threads API'
  slug: contentstudio-io-analytics-threads-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: ⏳ Approval Cascade Jobs
  name: ContentStudio ⏳ Approval Cascade Jobs API
  slug: contentstudio-io-approval-cascade-jobs-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Multi-level approval workflow management for posts
  name: ContentStudio ✅ Approval Workflows API
  slug: contentstudio-io-approval-workflows-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: API key validation and user authentication endpoints. Use these to verify your API key and get user information.
  name: ContentStudio 👤 Authentication API
  slug: contentstudio-io-authentication-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Read and edit the workspace brand used by AI generation — the same brand the Brand Knowledge editor shows.
  name: ContentStudio 🧠 Brand Knowledge API
  slug: contentstudio-io-brand-knowledge-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Submit bulk post files and act on the rows they produce
  name: ContentStudio 📥 Bulk Automations API
  slug: contentstudio-io-bulk-automations-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Campaigns management
  name: ContentStudio 📂 Campaigns API
  slug: contentstudio-io-campaigns-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Cross-network performance for posts grouped by campaign or label — summary KPIs, a per-post table, and top posts per network.
  name: ContentStudio 🗂️ Campaigns & Labels API
  slug: contentstudio-io-campaigns-labels-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Post comments management
  name: ContentStudio 💬 Comments API
  slug: contentstudio-io-comments-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: 📊 Competitor Reports
  name: ContentStudio 📊 Competitor Reports API
  slug: contentstudio-io-competitor-reports-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Content categories management
  name: ContentStudio 📁 Content Categories API
  slug: contentstudio-io-content-categories-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Weekly posting schedule for a content category
  name: ContentStudio 🗓️ Content Category Slots API
  slug: contentstudio-io-content-category-slots-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Content library management
  name: ContentStudio 📁 Content Library API
  slug: contentstudio-io-content-library-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Create and manage evergreen recycling automations
  name: ContentStudio ♻️ Evergreen Automations API
  slug: contentstudio-io-evergreen-automations-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Retrieve Facebook page analytics — summary KPIs, audience growth, top posts, demographics, video and Reels insights, and AI-generated highlights.
  name: ContentStudio 📘 Facebook API
  slug: contentstudio-io-facebook-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: 📘 Facebook Competitors
  name: ContentStudio 📘 Facebook Competitors API
  slug: contentstudio-io-facebook-competitors-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Retrieve Google Ads performance — spend, conversions, campaign / ad group / ad tables, keywords, search terms, Shopping, conversion reporting, demographics, and AI-generated highlights.
  name: ContentStudio 🔍 Google Ads API
  slug: contentstudio-io-google-ads-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Retrieve Google My Business location analytics — summary KPIs, impressions, actions, search keywords, top posts, publishing behaviour, reviews, media activity, and AI-generated highlights.
  name: ContentStudio 📍 Google My Business API
  slug: contentstudio-io-google-my-business-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: 'Comments on posts: read the thread, reply publicly or privately, hide, like, and delete.'
  name: 'ContentStudio 📥 Inbox: Comments API'
  slug: contentstudio-io-inbox-comments-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Search and triage inbox items — the conversations, posts and reviews that appear in the inbox list. Also the contact profile behind an item.
  name: 'ContentStudio 📥 Inbox: Items API'
  slug: contentstudio-io-inbox-items-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: 'Direct messages in a conversation: read the thread, send a reply, add internal notes, and star messages.'
  name: 'ContentStudio 📥 Inbox: Messages API'
  slug: contentstudio-io-inbox-messages-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: 'Google Business Profile reviews: add, replace or remove your reply.'
  name: 'ContentStudio 📥 Inbox: Reviews API'
  slug: contentstudio-io-inbox-reviews-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: 'Workspace inbox tags: list, create, rename, merge and delete.'
  name: 'ContentStudio 📥 Inbox: Tags API'
  slug: contentstudio-io-inbox-tags-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Retrieve Instagram account analytics — summary KPIs, audience growth, top posts, hashtags, stories and Reels performance, demographics, and AI-generated highlights.
  name: ContentStudio 📸 Instagram API
  slug: contentstudio-io-instagram-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: 📸 Instagram Competitors
  name: ContentStudio 📸 Instagram Competitors API
  slug: contentstudio-io-instagram-competitors-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Labels management
  name: ContentStudio 🏷️ Labels API
  slug: contentstudio-io-labels-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Plan entitlements and current consumption
  name: ContentStudio 📊 Limits & Usage API
  slug: contentstudio-io-limits-usage-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Retrieve LinkedIn page analytics — summary KPIs, audience growth, page views, publishing behaviour, top posts, hashtags, follower demographics, and AI-generated highlights.
  name: ContentStudio 💼 LinkedIn API
  slug: contentstudio-io-linkedin-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Retrieve Meta (Facebook & Instagram) ads performance — spend, results by objective, campaign / ad set / ad tables, placement and demographic breakdowns, and AI-generated highlights.
  name: ContentStudio ♾️ Meta Ads API
  slug: contentstudio-io-meta-ads-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Retrieve Pinterest account analytics — summary KPIs, follower and impression trends, engagement, pin posting activity, top and single pin detail, pin performance over time, and AI-generated highlights
  name: ContentStudio 📌 Pinterest API
  slug: contentstudio-io-pinterest-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Create, schedule, and manage social media posts. This is the core functionality for content publishing.
  name: ContentStudio 📝 Posts API
  slug: contentstudio-io-posts-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: 🗓 Report Schedules
  name: ContentStudio 🗓 Report Schedules API
  slug: contentstudio-io-report-schedules-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Create and manage RSS feed automations
  name: ContentStudio 🔁 RSS Automations API
  slug: contentstudio-io-rss-automations-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: 🕒 Scheduling
  name: ContentStudio 🕒 Scheduling API
  slug: contentstudio-io-scheduling-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Public, tokenized links to a planner calendar or post list
  name: ContentStudio 🔗 Share Links API
  slug: contentstudio-io-share-links-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Connect and manage social media accounts across platforms like Facebook, Instagram, Twitter, LinkedIn, and more.
  name: ContentStudio 📱 Social Accounts API
  slug: contentstudio-io-social-accounts-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Workspace team members management
  name: ContentStudio 👥 Team Members API
  slug: contentstudio-io-team-members-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Retrieve TikTok account analytics — summary KPIs, follower trend, publishing behaviour, engagement trend, top posts, single post lookup, sorted post tables, and AI-generated highlights.
  name: ContentStudio 🎵 TikTok API
  slug: contentstudio-io-tiktok-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Outbound webhook endpoints owned by the API key's user. A webhook receives events from every workspace its owner is an owner or admin of; it is not bound to one workspace. The `{workspace_id}` in each
  name: ContentStudio 🪝 Webhooks API
  slug: contentstudio-io-webhooks-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: 🏢 Workspace Reports
  name: ContentStudio 🏢 Workspace Reports API
  slug: contentstudio-io-workspace-reports-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Workspace management and permissions. Workspaces help organize your content and team members.
  name: ContentStudio 🏢 Workspaces API
  slug: contentstudio-io-workspaces-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Retrieve Twitter/X account analytics — summary KPIs, engagement & impression trends, follower growth, top tweets, least-performing tweets, single tweet details, and API credits usage.
  name: ContentStudio ✖️ X/Twitter API
  slug: contentstudio-io-x-twitter-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: Retrieve YouTube channel analytics — summary KPIs, subscriber / engagement / views / watch-time trends, traffic sources, sharing, top and least videos, performance schedule, and AI-generated highlight
  name: ContentStudio ▶️ YouTube API
  slug: contentstudio-io-youtube-api
- baseURL: https://api.contentstudio.io
  baseurl_source: declared
  description: ▶️ YouTube Competitors
  name: ContentStudio ▶️ YouTube Competitors API
  slug: contentstudio-io-youtube-competitors-api
artifact_total: 74
asyncapis:
- description: ''
  name: Contentstudio Io Webhooks
  slug: contentstudio-io-webhooks
common:
- group: design
  href: https://artifacts.apis.io/contentstudio-io/asyncapi/contentstudio-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/contentstudio-io-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/contentstudio-io/agentic-access/contentstudio-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/contentstudio-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/contentstudio-io/rate-limits/contentstudio-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/contentstudio-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/contentstudio-io/plans/contentstudio-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/contentstudio-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/contentstudio-io/rules/contentstudio-io-rules.yml
  title: ''
  type: Spectral
  url: rules/contentstudio-io-rules.yml
- group: design
  href: https://artifacts.apis.io/contentstudio-io/json-ld/contentstudio-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/contentstudio-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/contentstudio-io/vocabulary/contentstudio-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/contentstudio-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/contentstudio-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/contentstudio-io/data-model/contentstudio-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/contentstudio-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/contentstudio-io/cli/contentstudio-io-cli.yml
  title: ''
  type: CLI
  url: cli/contentstudio-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/contentstudio-io/changelog/contentstudio-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/contentstudio-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/contentstudio-io/conventions/contentstudio-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/contentstudio-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/contentstudio-io/conventions/contentstudio-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/contentstudio-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://contentstudio.io/security
- group: auth
  href: https://artifacts.apis.io/contentstudio-io/scopes/contentstudio-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/contentstudio-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/contentstudio-io/lifecycle/contentstudio-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/contentstudio-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/contentstudio-io/errors/contentstudio-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/contentstudio-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/contentstudio-io/conformance/contentstudio-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/contentstudio-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/contentstudio-io/llms/contentstudio-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/contentstudio-io-llms.txt
- group: build
  href: https://artifacts.apis.io/contentstudio-io/mcp/contentstudio-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/contentstudio-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/contentstudio-io/mcp/contentstudio-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/contentstudio-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/contentstudio-io/well-known/contentstudio-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/contentstudio-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/contentstudio-io/hosts/contentstudio-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/contentstudio-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/contentstudio-io/integrations/contentstudio-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/contentstudio-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/contentstudio-io/vendors/contentstudio-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/contentstudio-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/contentstudio-io/packages/contentstudio-io-packages.yml
  title: ''
  type: SDKs
  url: packages/contentstudio-io-packages.yml
- group: build
  href: https://artifacts.apis.io/contentstudio-io/packages/contentstudio-io-packages.yml
  title: ''
  type: Packages
  url: packages/contentstudio-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.contentstudio.io
- group: auth
  title: ''
  type: Security
  url: https://contentstudio.io/security
- group: auth
  href: https://artifacts.apis.io/contentstudio-io/authentication/contentstudio-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/contentstudio-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://contentstudio.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.contentstudio.io/
- group: docs
  title: ''
  type: APIReference
  url: https://api.contentstudio.io/guide
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.contentstudio.io/articles/rest-api-quickstart-9f98ef99
- group: operate
  title: ''
  type: Support
  url: https://contentstudio.io/contact
- group: company
  title: ''
  type: Blog
  url: https://contentstudio.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/contentstudioio
- group: commercial
  title: ''
  type: Pricing
  url: https://contentstudio.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.contentstudio.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.contentstudio.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://contentstudio.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://contentstudio.io/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://contentstudio.io/integrations
- group: auth
  href: https://artifacts.apis.io/contentstudio-io/security/contentstudio-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/contentstudio-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/contentstudio-io/security/contentstudio-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contentstudio-io-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://contentstudio.io/privacy-policy
created: '2026-12-24'
description: ContentStudio is a social media management platform for planning, creating, scheduling and publishing content across Facebook, Instagram, X (Twitter), LinkedIn, TikTok, YouTube, Pinterest, Bluesky, Threads, Google Business Profile, Telegram and Tumblr, with an AI studio for captions, images and video, a unified social inbox, approval workflows, competitor and ads analytics, and white-label reselling. Developers reach it through a REST API (api.contentstudio.io, X-API-Key authentication), a hosted remote MCP server (mcp.contentstudio.io, OAuth or API key), the contentstudio-cli npm package with agent skills, and signed outbound webhooks.
image: https://contentstudio.io/api/og?title=Christmas+is+here&highlight=Up+to+50%25+off+every+plan&theme=xmas
json_schemas:
- name: AdsAiInsightsResult
  property_count: 21
  slug: contentstudio-io-ads-ai-insights-result
- name: AdsTableRow
  property_count: 19
  slug: contentstudio-io-ads-table-row
- name: BrandPostSettings
  property_count: 9
  slug: contentstudio-io-brand-post-settings
- name: CampaignLabelPostsBody
  property_count: 17
  slug: contentstudio-io-campaign-label-posts-body
- name: CarouselOptions
  property_count: 6
  slug: contentstudio-io-carousel-options
- name: PostObject
  property_count: 31
  slug: contentstudio-io-post-object
jsonld:
- class_count: 120
  name: Contentstudio Io Context
  property_count: 236
  slug: contentstudio-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.contentstudio.io over streamable HTTP requiring OAuth; 22 tools listed.
  name: ContentStudio MCP Server
  slug: contentstudio-mcp-http-server
modified: '2026-12-24'
name: ContentStudio
nav: Providers
network: true
overview: 'ContentStudio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 54 APIs, including 🔗 Account Connection API, ⚙️ Account Preferences API, ⏱️ Account Queue API, and 51 more. Tagged areas include Company, Social Media Management, Social Media Scheduling, Content Marketing, and Publishing.


  The ContentStudio catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ContentStudio''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 39 more developer resources.'
plans:
- name: ContentStudio Plans Pricing
  plan_count: 4
  slug: contentstudio-io-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 3
  name: ContentStudio Rate Limits
  slug: contentstudio-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: ContentStudio API Rules
  rule_count: 71
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 20
  slug: contentstudio-io-rules
scopes:
- name: ContentStudio Scopes
  scope_count: 2
  slug: contentstudio-io-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 73.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.32
      facet: regulatory
      mean: 17.9
      score: 40.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 69.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.9
  coverage:
    artifact_dirs: 29
    catalog_earned: 83.2
    catalog_earned_first_party: 24.0
    catalog_gap: 31.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 79.4
    developer_ergonomics: 69.8
    discoverability: 75.0
    operational_transparency: 78.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 53
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 40.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: ContentStudio Authentication
  slug: contentstudio-io-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: ContentStudio Domain Security
  slug: contentstudio-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: ContentStudio Trust Center
  slug: contentstudio-io-trust-center
  summary_line: SOC 2, ISO 27017, ISO 27018, PCI DSS, GDPR
skill_count: 3
skills:
- name: contentstudio-analytics-inbox
  slug: contentstudio-io-analytics-inbox-skill
  url: https://artifacts.apis.io/contentstudio-io/skills/contentstudio-io-analytics-inbox-skill.md
- name: contentstudio
  slug: contentstudio-io-contentstudio-skill
  url: https://artifacts.apis.io/contentstudio-io/skills/contentstudio-io-contentstudio-skill.md
- name: contentstudio-posting
  slug: contentstudio-io-posting-skill
  url: https://artifacts.apis.io/contentstudio-io/skills/contentstudio-io-posting-skill.md
slug: contentstudio-io
tags:
- Company
- Social Media Management
- Social Media Scheduling
- Content Marketing
- Publishing
- Analytics
- Social Inbox
- Generative AI
- MCP
- Marketing Automation
website: https://contentstudio.io/
---
