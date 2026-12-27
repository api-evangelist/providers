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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 70.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Publora Agentic Access
  operation_count: 36
  slug: publora-agentic-access
  summary_line: 36 operations · 22 acting
api_count: 1
apis:
- baseURL: https://api.publora.com/api/v1
  baseurl_source: declared
  description: Manage platform connections
  name: Publora Connections API
  phrasing_intents:
  - id: getPlatformConnections
    intent: List connected social accounts
    question: Which social media accounts are connected to my Publora account?
  - id: testConnection
    intent: Test a platform connection
    question: Is my connection to a social platform still working?
  phrasing_ops: 2
  slug: publora-connections-api
- baseURL: https://api.publora.com/api/v1
  baseurl_source: declared
  description: LinkedIn-specific analytics and interactions
  name: Publora LinkedIn Analytics API
  phrasing_intents:
  - id: getLinkedInPostStatistics
    intent: Get analytics for a LinkedIn post
    question: How many impressions and reach did one of my LinkedIn posts get?
  - id: getLinkedInAccountStatistics
    intent: Get total LinkedIn post metrics
    question: What are my total LinkedIn impressions and engagements across all posts?
  - id: getLinkedInProfileSummary
    intent: Get a LinkedIn profile summary
    question: What does my LinkedIn profile summary show, including follower counts and engagement?
  - id: getLinkedInFollowers
    intent: Get LinkedIn follower counts
    question: How many followers do I have on LinkedIn?
  - id: addLinkedInReaction
    intent: React to a LinkedIn post
    question: Can I like or praise a LinkedIn post from my account?
  - id: removeLinkedInReaction
    intent: Remove my reaction from a LinkedIn post
    question: How do I take back a like I gave on a LinkedIn post?
  - id: createLinkedInReshare
    intent: Reshare a LinkedIn post
    question: Can I repost an existing LinkedIn post to my feed?
  - id: createLinkedInComment
    intent: Comment on a LinkedIn post
    question: Can I comment on a LinkedIn post from my account?
  phrasing_ops: 9
  slug: publora-linkedin-analytics-api
- baseURL: https://api.publora.com/api/v1
  baseurl_source: declared
  description: Post logs and debugging
  name: Publora Logs API
  phrasing_intents:
  - id: getPostLogs
    intent: Get the publishing logs for a post group
    question: Did my scheduled posts go out as planned?
  phrasing_ops: 1
  slug: publora-logs-api
- baseURL: https://api.publora.com/api/v1
  baseurl_source: declared
  description: Upload media files
  name: Publora Media API
  phrasing_intents:
  - id: deleteMedia
    intent: Delete an uploaded media file
    question: How do I remove an image or video I uploaded to Publora?
  - id: getUploadUrl
    intent: Get a pre-signed URL to upload media
    question: How do I upload an image or video to Publora before scheduling a post?
  - id: completeMedia
    intent: Probe and finalize an uploaded media file
    question: Can I check an uploaded file's dimensions and duration before scheduling a post?
  - id: uploadInstagramCover
    intent: Upload a cover image for an Instagram Reel
    question: How do I set a custom cover image for an Instagram Reel?
  - id: uploadYouTubeThumbnail
    intent: Upload a custom thumbnail for a YouTube video
    question: How do I set a custom thumbnail on a YouTube video I'm scheduling?
  phrasing_ops: 5
  slug: publora-media-api
- baseURL: https://api.publora.com/api/v1
  baseurl_source: declared
  description: On-demand Mastodon and Bluesky post and profile statistics
  name: Publora Platform Analytics API
  phrasing_intents:
  - id: getPlatformPostStatistics
    intent: Get Mastodon and Bluesky post engagement
    question: How many likes and reposts did my Mastodon or Bluesky posts get?
  - id: getPlatformProfileStatistics
    intent: Get Mastodon or Bluesky profile stats
    question: How many followers and posts does my Mastodon or Bluesky account have?
  phrasing_ops: 2
  slug: publora-platform-analytics-api
- baseURL: https://api.publora.com/api/v1
  baseurl_source: declared
  description: Create, update, delete, and list posts
  name: Publora Posts API
  phrasing_intents:
  - id: getPlatformLimits
    intent: Get per-platform posting limits
    question: How many images and characters can I attach to a post on each social platform?
  - id: createPost
    intent: Create and schedule a social media post
    question: How do I schedule a post to go out on several platforms at once?
  - id: getPost
    intent: Get a post's status and posted IDs
    question: Has my scheduled post been published yet?
  - id: updatePost
    intent: Edit a draft or scheduled post
    question: Can I change the platforms a scheduled post goes out on?
  - id: deletePost
    intent: Delete a scheduled post
    question: How do I cancel a scheduled post?
  - id: listPosts
    intent: List scheduled, draft, published and failed posts
    question: Which of my posts have failed to publish?
  phrasing_ops: 6
  slug: publora-posts-api
- baseURL: https://api.publora.com/api/v1
  baseurl_source: declared
  description: Manage webhook endpoints for real-time notifications
  name: Publora Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List my account's webhooks
    question: Which webhook endpoints am I currently receiving events on?
  - id: createWebhook
    intent: Create a webhook endpoint
    question: How do I get Publora to send events to my own server?
  - id: updateWebhook
    intent: Update a webhook endpoint
    question: Can I change the URL a webhook posts to?
  - id: deleteWebhook
    intent: Delete a webhook endpoint
    question: How do I stop Publora from sending events to a URL I no longer use?
  - id: regenerateWebhookSecret
    intent: Regenerate a webhook's secret
    question: My webhook secret leaked; can I get a new one?
  phrasing_ops: 5
  slug: publora-webhooks-api
- baseURL: https://api.publora.com/api/v1
  baseurl_source: declared
  description: Manage multiple users (requires Workspace access - contact support)
  name: Publora Workspace API
  phrasing_intents:
  - id: getManagedUsers
    intent: List users managed under my workspace
    question: Which users are managed under my workspace?
  - id: createManagedUser
    intent: Create a managed user
    question: How do I add a new user to my workspace?
  - id: attachManagedUser
    intent: Attach an existing user to my workspace
    question: How do I attach a user who already has a standalone account?
  - id: detachManagedUser
    intent: Detach a managed user from my workspace
    question: How do I remove a user from my workspace?
  - id: generateManagedUserApiKey
    intent: Generate an API key for a managed user
    question: How do I get an API key for a managed user?
  - id: getConnectionUrl
    intent: Get a social connection URL for a managed user
    question: How does a managed user connect their social accounts?
  phrasing_ops: 6
  slug: publora-workspace-api
artifact_total: 21
asyncapis:
- description: ''
  name: Publora Webhooks
  slug: publora-webhooks
common:
- group: other
  href: https://artifacts.apis.io/publora/capabilities/publora-capability-edges.yml
  title: Publora Business Capability Map
  type: CapabilityMap
  url: capabilities/publora-capability-edges.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://mcp.publora.com/mcp
- group: agent
  href: https://artifacts.apis.io/publora/agentic-access/publora-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/publora-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/publora/security/publora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/publora-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/publora/authentication/publora-authentication.yml
  title: ''
  type: Authentication
  url: authentication/publora-authentication.yml
- group: build
  href: https://artifacts.apis.io/publora/packages/publora-packages.yml
  title: ''
  type: Packages
  url: packages/publora-packages.yml
- group: build
  href: https://artifacts.apis.io/publora/packages/publora-packages.yml
  title: ''
  type: SDKs
  url: packages/publora-packages.yml
- group: agent
  href: https://artifacts.apis.io/publora/well-known/publora-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/publora-well-known.yml
- group: design
  href: https://artifacts.apis.io/publora/conventions/publora-conventions.yml
  title: ''
  type: Conventions
  url: conventions/publora-conventions.yml
- group: design
  href: https://artifacts.apis.io/publora/conventions/publora-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/publora-conventions.yml
- group: design
  href: https://artifacts.apis.io/publora/errors/publora-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/publora-error-codes.yml
- group: design
  href: https://artifacts.apis.io/publora/lifecycle/publora-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/publora-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.publora.com/changelog
- group: operate
  href: https://artifacts.apis.io/publora/changelog/publora-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/publora-changelog.yml
- group: design
  href: https://artifacts.apis.io/publora/conformance/publora-conformance.yml
  title: ''
  type: Conformance
  url: conformance/publora-conformance.yml
- group: design
  href: https://artifacts.apis.io/publora/data-model/publora-data-model.yml
  title: ''
  type: DataModel
  url: data-model/publora-data-model.yml
- group: start
  href: https://artifacts.apis.io/publora/sandbox/publora-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/publora-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/publora/rate-limits/publora-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/publora-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/publora/plans/publora-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/publora-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/publora/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/publora/overlays/publora-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/publora-openapi-overlay.yaml
- group: commercial
  title: ''
  type: Pricing
  url: https://publora.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://publora.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://publora.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://publora.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://publora.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/publora
- group: company
  title: ''
  type: Website
  url: https://publora.com
- group: commercial
  href: https://artifacts.apis.io/publora/terms/publora-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/publora-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/publora/privacy/publora-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/publora-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/publora/deprecation/publora-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/publora-deprecation-policy.yml
- group: docs
  href: https://artifacts.apis.io/publora/ai-preferences/publora-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/publora-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/publora/data-license/publora-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/publora-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/publora/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/publora/mcp-server
created: '2026-09-11'
description: Publora is a social media scheduling and publishing platform with a REST API and a native remote MCP server. One integration publishes and schedules posts across LinkedIn, X (Twitter), Instagram, Threads, TikTok, YouTube, Facebook, Bluesky, Mastodon, and Telegram, with pre-signed media uploads, per-platform settings, HMAC-signed webhooks for post-lifecycle events, LinkedIn analytics and engagement actions, and a workspace/B2B layer for managed users. It uses long-lived API-key authentication, idempotent create/update operations, and exposes 18 MCP tools callable directly by AI agents (keyless tools/list).
finops:
- has_sources: true
  method: derived
  name: Publora Finops
  primary_unit: 5 accounts · $5.99 each
  service_category: ''
  slug: publora-finops
  template: false
image: https://publora.com/publora-preview.png
layout: provider
mcp_servers:
- description: ''
  name: Publora MCP Server
  slug: mcp
modified: '2026-09-11'
name: Publora
nav: Providers
network: true
overview: 'Publora publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Connections API, LinkedIn Analytics API, Logs API, and 5 more. Tagged areas include Social Media, Publishing, Scheduling, MCP, and Content.


  The Publora catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Publora''s developer surface includes authentication, changelog, sandbox, pricing, signup flow, engineering blog, and 29 more developer resources.'
plans:
- name: Publora Plans Pricing
  plan_count: 3
  slug: publora-plans-pricing
- name: Publora Price Estimates
  plan_count: 0
  slug: publora-price-estimates
random_paper: 37
rate_limits:
- limit_count: 4
  name: Publora Rate Limits
  slug: publora-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Publora API Rules
  rule_count: 67
  severity_counts:
    error: 59
    hint: 0
    info: 2
    warn: 6
  slug: publora-rules
score:
  band: strong
  composite: 63.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.02
  coverage:
    artifact_dirs: 40
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 66.7
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 66.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 63.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/publora/publora-2026-10-11T112934.png
security:
- kind: authentication
  name: Publora Authentication
  slug: publora-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Publora Domain Security
  slug: publora-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Subscribe to post-lifecycle webhooks
  slug: publora-manage-webhooks
  url: https://artifacts.apis.io/publora/skills/publora-manage-webhooks.md
- name: Schedule a post across multiple platforms
  slug: publora-schedule-cross-platform-post
  url: https://artifacts.apis.io/publora/skills/publora-schedule-cross-platform-post.md
- name: Upload media and publish a post
  slug: publora-upload-media-and-publish
  url: https://artifacts.apis.io/publora/skills/publora-upload-media-and-publish.md
slug: publora
tags:
- Social Media
- Publishing
- Scheduling
- MCP
- Content
- Social Media Management
- Webhook
- AI Agents
website: https://publora.com
---
