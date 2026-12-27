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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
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
  score: 50.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 3
  name: Planable Agentic Access
  operation_count: 51
  slug: planable-agentic-access
  summary_line: 51 operations · 25 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.planable.io/api/v1
  baseurl_source: declared
  description: The Campaigns API from Planable — 5 operation(s). Create, read, update and delete campaigns — named groupings of posts inside a workspace.
  name: Planable Campaigns API
  phrasing_intents:
  - id: getCampaigns
    intent: List campaigns in a workspace
    question: Which campaigns exist in my workspace?
  - id: postCampaigns
    intent: Create a campaign
    question: How do I create a new campaign for a workspace?
  - id: getCampaignsById
    intent: Get a campaign
    question: What are the details of one campaign?
  - id: patchCampaignsById
    intent: Update a campaign
    question: Can I rename an existing campaign?
  - id: deleteCampaignsById
    intent: Delete a campaign
    question: How do I delete a campaign?
  phrasing_ops: 5
  slug: planable-campaigns-api
- baseURL: https://api.planable.io/api/v1
  baseurl_source: declared
  description: The Competitors API from Planable — 6 operation(s). Track up to five competitor social pages per page and pull comparison tables, follower/engagement trends and competitor top posts. Requires the Anal
  name: Planable Competitors API
  phrasing_intents:
  - id: getPagesByIdCompetitors
    intent: List competitors tracked for a page
    question: Which competitors is a social media page tracking?
  - id: postPagesByIdCompetitors
    intent: Track a competitor for a page
    question: How do I start tracking a competitor on a social media page?
  - id: getPagesByIdCompetitorsComparison
    intent: Compare a page against its competitors
    question: How does my page compare to its competitors over a date range?
  - id: getPagesByIdCompetitorsMetrics
    intent: Get follower and engagement trends against competitors
    question: How have my followers and engagement trended against competitors?
  - id: getPagesByIdCompetitorsTopPosts
    intent: Find top posts across competitors
    question: What are the top posts across my competitors?
  - id: deletePagesByIdCompetitorsByScrapedPageId
    intent: Stop tracking a competitor
    question: How do I stop tracking a competitor on a page?
  phrasing_ops: 6
  slug: planable-competitors-api
- baseURL: https://api.planable.io/api/v1
  baseurl_source: declared
  description: The Labels API from Planable — 2 operation(s). List and create the color-coded labels used to organize posts by topic, format or event within a workspace.
  name: Planable Labels API
  phrasing_intents:
  - id: getLabels
    intent: List labels in a workspace
    question: What labels exist in my workspace?
  - id: postLabels
    intent: Create a label
    question: How do I create a new label in a workspace?
  phrasing_ops: 2
  slug: planable-labels-api
- baseURL: https://api.planable.io/api/v1
  baseurl_source: declared
  description: The Media API from Planable — 3 operation(s). List the workspace media library, upload assets from a public URL (up to 100MB per file) and read an asset’s type, dimensions and processing status.
  name: Planable Media API
  phrasing_intents:
  - id: getMedia
    intent: List media uploads in a workspace
    question: Which images and videos have I uploaded to a workspace?
  - id: postMedia
    intent: Upload images or videos from URLs
    question: How do I bulk import images and videos into a workspace?
  - id: getMediaById
    intent: Get a media upload
    question: How do I look up one uploaded image or video?
  phrasing_ops: 3
  slug: planable-media-api
- baseURL: https://api.planable.io/api/v1
  baseurl_source: declared
  description: The Members API from Planable — 1 operation(s). List workspace members with their roles and approval-level assignments.
  name: Planable Members API
  phrasing_intents:
  - id: getMembers
    intent: List workspace members and their permissions
    question: Who are the members of my workspace and what permissions do they have?
  phrasing_ops: 1
  slug: planable-members-api
- baseURL: https://api.planable.io/api/v1
  baseurl_source: declared
  description: The Pages API from Planable — 4 operation(s). List the social channels connected to a workspace, pull per-page analytics, and trigger and poll a metrics sync from the source platforms.
  name: Planable Pages API
  phrasing_intents:
  - id: postPagesByIdSync
    intent: Trigger a page metrics sync
    question: How do I force a fresh analytics sync for a social channel?
  - id: getPagesByIdSyncStatus
    intent: Check a page metrics sync status
    question: Is the metrics sync for a page still in progress?
  - id: getPages
    intent: List pages (social channels)
    question: Which social channels can my token access?
  - id: getPagesByIdMetrics
    intent: Get a page's metrics for a date range
    question: What were a social channel's metrics for last month?
  phrasing_ops: 4
  slug: planable-pages-api
- baseURL: https://api.planable.io/api/v1
  baseurl_source: declared
  description: 'The Posts API from Planable — 18 operation(s). The core content surface — list, create, read, update and delete posts, create synced cross-platform group posts, manage comments and reactions, request '
  name: Planable Posts API
  phrasing_intents:
  - id: getPosts
    intent: List posts in a workspace
    question: Which posts have been scheduled or published in my workspace?
  - id: postPosts
    intent: Create a post on a page
    question: How do I schedule a post on a Facebook page through Planable?
  - id: getPostsById
    intent: Get a post's details
    question: What media and scheduled time does a particular post have?
  - id: deletePostsById
    intent: Delete a post
    question: How do I delete a post from a workspace?
  - id: patchPostsById
    intent: Update a post
    question: Can I change the text or schedule of a post after it's created?
  - id: getPostsByIdMetrics
    intent: Get a post's latest metrics
    question: How many likes and shares has my published post gotten?
  - id: postPostsByIdSync
    intent: Trigger a fresh metrics sync for a post
    question: Can I force Planable to refresh a post's metrics from the social platform?
  - id: getPostsByIdSyncStatus
    intent: Check a post's metrics sync status
    question: Is the metrics sync for my post still in progress?
  phrasing_ops: 18
  slug: planable-posts-api
- baseURL: https://api.planable.io/api/v1
  baseurl_source: declared
  description: The Social Listening API from Planable — 7 operation(s). Track brand and topic keywords for a workspace, then read matched mentions, daily metrics, aggregated summaries and sync status.
  name: Planable Social Listening API
  phrasing_intents:
  - id: getKeywords
    intent: List tracked keywords
    question: Which keywords is my brand listening for?
  - id: postKeywords
    intent: Start tracking a keyword
    question: How do I start listening for a new keyword?
  - id: deleteKeywordsByKeywordId
    intent: Stop tracking a keyword
    question: How do I stop listening for a keyword?
  - id: getKeywordsByKeywordIdMentions
    intent: List mentions of a keyword
    question: What mentions have been made of a keyword?
  - id: getKeywordsByKeywordIdMetricsSummary
    intent: Get aggregated metrics for a keyword
    question: What are the total mentions and engagement for a keyword?
  - id: getKeywordsByKeywordIdMetrics
    intent: Get daily metrics for a keyword
    question: How have mentions of a keyword changed day by day?
  - id: getKeywordsByKeywordIdSyncStatus
    intent: Check a keyword's sync status
    question: Has the keyword listener finished syncing?
  phrasing_ops: 7
  slug: planable-social-listening-api
- baseURL: https://api.planable.io/api/v1
  baseurl_source: declared
  description: The Stories API from Planable — 1 operation(s). Create single-frame or multi-frame Instagram and Facebook stories.
  name: Planable Stories API
  phrasing_intents:
  - id: postStories
    intent: Post a story to a social page
    question: How do I post a single-frame story to an Instagram or Facebook page?
  phrasing_ops: 1
  slug: planable-stories-api
- baseURL: https://api.planable.io/api/v1
  baseurl_source: declared
  description: The System API from Planable — 1 operation(s). Health check for the Planable Public API.
  name: Planable System API
  phrasing_intents:
  - id: getPing
    intent: Check the API token
    question: Is my API token valid and scoped to read?
  phrasing_ops: 1
  slug: planable-system-api
- baseURL: https://api.planable.io/api/v1
  baseurl_source: declared
  description: The Workspaces API from Planable — 3 operation(s). List, create and delete the workspaces that scope every other resource in the API.
  name: Planable Workspaces API
  phrasing_intents:
  - id: getWorkspaces
    intent: List workspaces
    question: Which workspaces does my API token have access to?
  - id: postWorkspaces
    intent: Create a workspace
    question: How do I create a new workspace for my company?
  - id: deleteWorkspacesById
    intent: Delete a workspace
    question: How do I delete a workspace from my company?
  phrasing_ops: 3
  slug: planable-workspaces-api
- description: Planable’s official remote Model Context Protocol server at https://mcp.planable.io/mcp. An OAuth 2.0 protected resource (authorization code + PKCE, dynamic client registration, six scopes) that gives
  name: Planable MCP Server
  slug: planable-mcp
artifact_total: 191
collections:
- collection_type: open
  name: Planable Public Campaigns API
  slug: open-planable-campaigns-api
- collection_type: open
  name: Planable Public Campaigns Labels API
  slug: open-planable-labels-api
- collection_type: open
  name: Planable Public Campaigns Media API
  slug: open-planable-media-api
- collection_type: open
  name: Planable Public Campaigns Pages API
  slug: open-planable-pages-api
- collection_type: open
  name: Planable Public Campaigns Posts API
  slug: open-planable-posts-api
- collection_type: open
  name: Planable Public Campaigns Stories API
  slug: open-planable-stories-api
- collection_type: open
  name: Planable Public Campaigns System API
  slug: open-planable-system-api
- collection_type: open
  name: Planable Public Campaigns Workspaces API
  slug: open-planable-workspaces-api
common:
- group: commercial
  title: MIT
  type: License
  url: https://github.com/Planable/smm-skills/blob/main/LICENSE
- group: other
  href: https://artifacts.apis.io/planable/capabilities/planable-capability-edges.yml
  title: Planable Business Capability Map
  type: CapabilityMap
  url: capabilities/planable-capability-edges.yml
- group: docs
  href: https://artifacts.apis.io/planable/openapi/_original/planable-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/planable-openapi.json
- group: agent
  href: https://artifacts.apis.io/planable/mcp/planable-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/planable-mcp.yml
- group: build
  href: https://artifacts.apis.io/planable/mcp/planable-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/planable-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/planable/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/planable/authentication/planable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/planable-authentication.yml
- group: auth
  href: https://artifacts.apis.io/planable/scopes/planable-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/planable-scopes.yml
- group: design
  href: https://artifacts.apis.io/planable/conventions/planable-conventions.yml
  title: ''
  type: Conventions
  url: conventions/planable-conventions.yml
- group: design
  href: https://artifacts.apis.io/planable/conventions/planable-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/planable-conventions.yml
- group: design
  href: https://artifacts.apis.io/planable/errors/planable-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/planable-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/planable/rate-limits/planable-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/planable-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/planable/data-model/planable-data-model.yml
  title: ''
  type: DataModel
  url: data-model/planable-data-model.yml
- group: design
  href: https://artifacts.apis.io/planable/conformance/planable-conformance.yml
  title: ''
  type: Conformance
  url: conformance/planable-conformance.yml
- group: design
  href: https://artifacts.apis.io/planable/lifecycle/planable-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/planable-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/planable/packages/planable-packages.yml
  title: ''
  type: Packages
  url: packages/planable-packages.yml
- group: agent
  href: https://artifacts.apis.io/planable/well-known/planable-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/planable-well-known.yml
- group: agent
  href: https://artifacts.apis.io/planable/llms/planable-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/planable-llms.txt
- group: operate
  href: https://artifacts.apis.io/planable/changelog/planable-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/planable-changelog.yml
- group: agent
  href: https://artifacts.apis.io/planable/agentic-access/planable-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/planable-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/planable/security/planable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/planable-domain-security.yml
- group: design
  href: https://artifacts.apis.io/planable/vocabulary/planable-vocabulary.json
  title: ''
  type: Vocabulary
  url: vocabulary/planable-vocabulary.json
- group: design
  href: https://artifacts.apis.io/planable/rules/planable-jsonschema-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/planable-jsonschema-spectral-rules.yml
- group: docs
  href: https://artifacts.apis.io/planable/json-schema/
  title: ''
  type: JSONSchema
  url: json-schema/
- group: design
  href: https://artifacts.apis.io/planable/json-ld/planable-jsonld.json
  title: ''
  type: JSONLD
  url: json-ld/planable-jsonld.json
- group: commercial
  href: https://artifacts.apis.io/planable/plans/planable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/planable-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/planable/finops/planable-finops.yml
  title: ''
  type: FinOps
  url: finops/planable-finops.yml
- group: company
  title: ''
  type: Website
  url: https://planable.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://planable.io/guides/planable-public-api/
- group: docs
  title: ''
  type: Documentation
  url: https://help.planable.io/hc/en-us/
- group: docs
  title: ''
  type: APIReference
  url: https://api.planable.io/api/v1/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://planable.io/guides/planable-public-api/
- group: operate
  title: ''
  type: Support
  url: https://help.planable.io/hc/en-us/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Planable
- group: company
  title: ''
  type: Blog
  url: https://planable.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://planable.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.planable.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.planable.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://planable.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://planable.io/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.planable.io/
- group: other
  title: ''
  type: AIInstructions
  url: https://planable.io/ai-instructions/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/planableapp/about/
- group: other
  title: ''
  type: X
  url: https://x.com/planableapp
- group: commercial
  href: https://artifacts.apis.io/planable/terms/planable-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/planable-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/planable/privacy/planable-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/planable-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/planable/eligibility/planable-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/planable-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/planable/ai-preferences/planable-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/planable-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/planable/data-license/planable-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/planable-data-license.yml
created: '2026-06-13'
description: 'Planable is a collaboration-first social media management platform used by agencies, multi-location brands, multi-brand companies and in-house marketing teams to create, plan, collaborate on, approve, schedule, publish and analyze content across Facebook, Instagram, X (Twitter), LinkedIn, TikTok, YouTube, Pinterest, Threads and Google Business Profile. It exposes three programmable surfaces: a REST Public API v1 at https://api.planable.io/api/v1 with 51 operations over workspaces, pages, posts, comments, campaigns, labels, media, members, stories, competitor analytics and social listening; a remote OAuth-protected MCP server at https://mcp.planable.io/mcp for Claude, ChatGPT and Gemini; and twelve MIT-licensed Agent Skills published as a Claude Code plugin. Agent- and API-created content always lands as a draft and passes through Planable''s normal approval workflow.'
finops:
- has_sources: true
  method: derived
  name: Planable Finops
  primary_unit: workspace
  service_category: ''
  slug: planable-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/planable.png
json_schemas:
- name: Delete_Campaigns_{Id} Response 401
  property_count: 0
  slug: delete_campaigns_{id}-response-401
- name: Delete_Campaigns_{Id} Response 429
  property_count: 0
  slug: delete_campaigns_{id}-response-429
- name: Delete_Campaigns_{Id} Response 500
  property_count: 0
  slug: delete_campaigns_{id}-response-500
- name: Delete_Posts_{Id} Response 401
  property_count: 0
  slug: delete_posts_{id}-response-401
- name: Delete_Posts_{Id} Response 429
  property_count: 0
  slug: delete_posts_{id}-response-429
- name: Delete_Posts_{Id} Response 500
  property_count: 0
  slug: delete_posts_{id}-response-500
- name: Delete_Workspaces_{Id} Response 401
  property_count: 0
  slug: delete_workspaces_{id}-response-401
- name: Delete_Workspaces_{Id} Response 429
  property_count: 0
  slug: delete_workspaces_{id}-response-429
- name: Delete_Workspaces_{Id} Response 500
  property_count: 0
  slug: delete_workspaces_{id}-response-500
- name: Get_Campaigns Response 200
  property_count: 2
  slug: get_campaigns-response-200
- name: Get_Campaigns Response 401
  property_count: 0
  slug: get_campaigns-response-401
- name: Get_Campaigns Response 403
  property_count: 0
  slug: get_campaigns-response-403
- name: Get_Campaigns Response 429
  property_count: 0
  slug: get_campaigns-response-429
- name: Get_Campaigns Response 500
  property_count: 0
  slug: get_campaigns-response-500
- name: Get_Campaigns_{Id} Response 200
  property_count: 1
  slug: get_campaigns_{id}-response-200
- name: Get_Campaigns_{Id} Response 401
  property_count: 0
  slug: get_campaigns_{id}-response-401
- name: Get_Campaigns_{Id} Response 403
  property_count: 0
  slug: get_campaigns_{id}-response-403
- name: Get_Campaigns_{Id} Response 429
  property_count: 0
  slug: get_campaigns_{id}-response-429
- name: Get_Campaigns_{Id} Response 500
  property_count: 0
  slug: get_campaigns_{id}-response-500
- name: Get_Labels Response 200
  property_count: 1
  slug: get_labels-response-200
- name: Get_Labels Response 401
  property_count: 0
  slug: get_labels-response-401
- name: Get_Labels Response 403
  property_count: 0
  slug: get_labels-response-403
- name: Get_Labels Response 429
  property_count: 0
  slug: get_labels-response-429
- name: Get_Labels Response 500
  property_count: 0
  slug: get_labels-response-500
- name: Get_Media Response 200
  property_count: 2
  slug: get_media-response-200
- name: Get_Media Response 401
  property_count: 0
  slug: get_media-response-401
- name: Get_Media Response 403
  property_count: 0
  slug: get_media-response-403
- name: Get_Media Response 429
  property_count: 0
  slug: get_media-response-429
- name: Get_Media Response 500
  property_count: 0
  slug: get_media-response-500
- name: Get_Media_{Id} Response 200
  property_count: 1
  slug: get_media_{id}-response-200
- name: Get_Media_{Id} Response 401
  property_count: 0
  slug: get_media_{id}-response-401
- name: Get_Media_{Id} Response 403
  property_count: 0
  slug: get_media_{id}-response-403
- name: Get_Media_{Id} Response 429
  property_count: 0
  slug: get_media_{id}-response-429
- name: Get_Media_{Id} Response 500
  property_count: 0
  slug: get_media_{id}-response-500
- name: Get_Pages Response 200
  property_count: 2
  slug: get_pages-response-200
- name: Get_Pages Response 401
  property_count: 0
  slug: get_pages-response-401
- name: Get_Pages Response 403
  property_count: 0
  slug: get_pages-response-403
- name: Get_Pages Response 429
  property_count: 0
  slug: get_pages-response-429
- name: Get_Pages Response 500
  property_count: 0
  slug: get_pages-response-500
- name: Get_Pages_{Id}_Metrics Response 200
  property_count: 2
  slug: get_pages_{id}_metrics-response-200
- name: Get_Pages_{Id}_Metrics Response 401
  property_count: 0
  slug: get_pages_{id}_metrics-response-401
- name: Get_Pages_{Id}_Metrics Response 429
  property_count: 0
  slug: get_pages_{id}_metrics-response-429
- name: Get_Pages_{Id}_Metrics Response 500
  property_count: 0
  slug: get_pages_{id}_metrics-response-500
- name: Get_Pages_{Id}_Sync Status Response 200
  property_count: 1
  slug: get_pages_{id}_sync-status-response-200
- name: Get_Pages_{Id}_Sync Status Response 401
  property_count: 0
  slug: get_pages_{id}_sync-status-response-401
- name: Get_Pages_{Id}_Sync Status Response 429
  property_count: 0
  slug: get_pages_{id}_sync-status-response-429
- name: Get_Pages_{Id}_Sync Status Response 500
  property_count: 0
  slug: get_pages_{id}_sync-status-response-500
- name: Get_Ping Response 200
  property_count: 3
  slug: get_ping-response-200
- name: Get_Ping Response 401
  property_count: 0
  slug: get_ping-response-401
- name: Get_Ping Response 403
  property_count: 0
  slug: get_ping-response-403
- name: Get_Ping Response 429
  property_count: 0
  slug: get_ping-response-429
- name: Get_Ping Response 500
  property_count: 0
  slug: get_ping-response-500
- name: Get_Posts Response 200
  property_count: 2
  slug: get_posts-response-200
- name: Get_Posts Response 401
  property_count: 0
  slug: get_posts-response-401
- name: Get_Posts Response 403
  property_count: 0
  slug: get_posts-response-403
- name: Get_Posts Response 429
  property_count: 0
  slug: get_posts-response-429
- name: Get_Posts Response 500
  property_count: 0
  slug: get_posts-response-500
- name: Get_Posts_Count Response 200
  property_count: 1
  slug: get_posts_count-response-200
- name: Get_Posts_Count Response 401
  property_count: 0
  slug: get_posts_count-response-401
- name: Get_Posts_Count Response 403
  property_count: 0
  slug: get_posts_count-response-403
- name: Get_Posts_Count Response 429
  property_count: 0
  slug: get_posts_count-response-429
- name: Get_Posts_Count Response 500
  property_count: 0
  slug: get_posts_count-response-500
- name: Get_Posts_{Id} Response 200
  property_count: 1
  slug: get_posts_{id}-response-200
- name: Get_Posts_{Id} Response 401
  property_count: 0
  slug: get_posts_{id}-response-401
- name: Get_Posts_{Id} Response 403
  property_count: 0
  slug: get_posts_{id}-response-403
- name: Get_Posts_{Id} Response 429
  property_count: 0
  slug: get_posts_{id}-response-429
- name: Get_Posts_{Id} Response 500
  property_count: 0
  slug: get_posts_{id}-response-500
- name: Get_Posts_{Id}_Comments Response 200
  property_count: 2
  slug: get_posts_{id}_comments-response-200
- name: Get_Posts_{Id}_Comments Response 401
  property_count: 0
  slug: get_posts_{id}_comments-response-401
- name: Get_Posts_{Id}_Comments Response 403
  property_count: 0
  slug: get_posts_{id}_comments-response-403
- name: Get_Posts_{Id}_Comments Response 429
  property_count: 0
  slug: get_posts_{id}_comments-response-429
- name: Get_Posts_{Id}_Comments Response 500
  property_count: 0
  slug: get_posts_{id}_comments-response-500
- name: Get_Posts_{Id}_Metrics Response 200
  property_count: 1
  slug: get_posts_{id}_metrics-response-200
- name: Get_Posts_{Id}_Metrics Response 401
  property_count: 0
  slug: get_posts_{id}_metrics-response-401
- name: Get_Posts_{Id}_Metrics Response 403
  property_count: 0
  slug: get_posts_{id}_metrics-response-403
- name: Get_Posts_{Id}_Metrics Response 429
  property_count: 0
  slug: get_posts_{id}_metrics-response-429
- name: Get_Posts_{Id}_Metrics Response 500
  property_count: 0
  slug: get_posts_{id}_metrics-response-500
- name: Get_Posts_{Id}_Sync Status Response 200
  property_count: 1
  slug: get_posts_{id}_sync-status-response-200
- name: Get_Posts_{Id}_Sync Status Response 401
  property_count: 0
  slug: get_posts_{id}_sync-status-response-401
- name: Get_Posts_{Id}_Sync Status Response 429
  property_count: 0
  slug: get_posts_{id}_sync-status-response-429
- name: Get_Posts_{Id}_Sync Status Response 500
  property_count: 0
  slug: get_posts_{id}_sync-status-response-500
- name: Get_Workspaces Response 200
  property_count: 1
  slug: get_workspaces-response-200
- name: Get_Workspaces Response 401
  property_count: 0
  slug: get_workspaces-response-401
- name: Get_Workspaces Response 403
  property_count: 0
  slug: get_workspaces-response-403
- name: Get_Workspaces Response 429
  property_count: 0
  slug: get_workspaces-response-429
- name: Get_Workspaces Response 500
  property_count: 0
  slug: get_workspaces-response-500
- name: Patch_Campaigns_{Id} Request
  property_count: 8
  slug: patch_campaigns_{id}-request
- name: Patch_Campaigns_{Id} Response 200
  property_count: 1
  slug: patch_campaigns_{id}-response-200
- name: Patch_Campaigns_{Id} Response 401
  property_count: 0
  slug: patch_campaigns_{id}-response-401
- name: Patch_Campaigns_{Id} Response 429
  property_count: 0
  slug: patch_campaigns_{id}-response-429
- name: Patch_Campaigns_{Id} Response 500
  property_count: 0
  slug: patch_campaigns_{id}-response-500
- name: Patch_Posts_Reorder Request
  property_count: 2
  slug: patch_posts_reorder-request
- name: Patch_Posts_Reorder Response 200
  property_count: 1
  slug: patch_posts_reorder-response-200
- name: Patch_Posts_Reorder Response 401
  property_count: 0
  slug: patch_posts_reorder-response-401
- name: Patch_Posts_Reorder Response 403
  property_count: 0
  slug: patch_posts_reorder-response-403
- name: Patch_Posts_Reorder Response 429
  property_count: 0
  slug: patch_posts_reorder-response-429
- name: Patch_Posts_Reorder Response 500
  property_count: 0
  slug: patch_posts_reorder-response-500
- name: Patch_Posts_{Id} Request
  property_count: 13
  slug: patch_posts_{id}-request
- name: Patch_Posts_{Id} Response 200
  property_count: 1
  slug: patch_posts_{id}-response-200
- name: Patch_Posts_{Id} Response 401
  property_count: 0
  slug: patch_posts_{id}-response-401
- name: Patch_Posts_{Id} Response 403
  property_count: 0
  slug: patch_posts_{id}-response-403
- name: Patch_Posts_{Id} Response 429
  property_count: 0
  slug: patch_posts_{id}-response-429
- name: Patch_Posts_{Id} Response 500
  property_count: 0
  slug: patch_posts_{id}-response-500
- name: Post_Campaigns Request
  property_count: 9
  slug: post_campaigns-request
- name: Post_Campaigns Response 201
  property_count: 1
  slug: post_campaigns-response-201
- name: Post_Campaigns Response 401
  property_count: 0
  slug: post_campaigns-response-401
- name: Post_Campaigns Response 429
  property_count: 0
  slug: post_campaigns-response-429
- name: Post_Campaigns Response 500
  property_count: 0
  slug: post_campaigns-response-500
- name: Post_Labels Request
  property_count: 3
  slug: post_labels-request
- name: Post_Labels Response 201
  property_count: 1
  slug: post_labels-response-201
- name: Post_Labels Response 401
  property_count: 0
  slug: post_labels-response-401
- name: Post_Labels Response 403
  property_count: 0
  slug: post_labels-response-403
- name: Post_Labels Response 429
  property_count: 0
  slug: post_labels-response-429
- name: Post_Labels Response 500
  property_count: 0
  slug: post_labels-response-500
- name: Post_Media Request
  property_count: 2
  slug: post_media-request
- name: Post_Media Response 202
  property_count: 1
  slug: post_media-response-202
- name: Post_Media Response 401
  property_count: 0
  slug: post_media-response-401
- name: Post_Media Response 403
  property_count: 0
  slug: post_media-response-403
- name: Post_Media Response 429
  property_count: 0
  slug: post_media-response-429
- name: Post_Media Response 500
  property_count: 0
  slug: post_media-response-500
- name: Post_Pages_{Id}_Sync Response 200
  property_count: 1
  slug: post_pages_{id}_sync-response-200
- name: Post_Pages_{Id}_Sync Response 401
  property_count: 0
  slug: post_pages_{id}_sync-response-401
- name: Post_Pages_{Id}_Sync Response 429
  property_count: 0
  slug: post_pages_{id}_sync-response-429
- name: Post_Pages_{Id}_Sync Response 500
  property_count: 0
  slug: post_pages_{id}_sync-response-500
- name: Post_Posts Request
  property_count: 20
  slug: post_posts-request
- name: Post_Posts Response 201
  property_count: 1
  slug: post_posts-response-201
- name: Post_Posts Response 401
  property_count: 0
  slug: post_posts-response-401
- name: Post_Posts Response 403
  property_count: 0
  slug: post_posts-response-403
- name: Post_Posts Response 429
  property_count: 0
  slug: post_posts-response-429
- name: Post_Posts Response 500
  property_count: 0
  slug: post_posts-response-500
- name: Post_Posts_{Id}_Comments Request
  property_count: 2
  slug: post_posts_{id}_comments-request
- name: Post_Posts_{Id}_Comments Response 201
  property_count: 1
  slug: post_posts_{id}_comments-response-201
- name: Post_Posts_{Id}_Comments Response 401
  property_count: 0
  slug: post_posts_{id}_comments-response-401
- name: Post_Posts_{Id}_Comments Response 403
  property_count: 0
  slug: post_posts_{id}_comments-response-403
- name: Post_Posts_{Id}_Comments Response 429
  property_count: 0
  slug: post_posts_{id}_comments-response-429
- name: Post_Posts_{Id}_Comments Response 500
  property_count: 0
  slug: post_posts_{id}_comments-response-500
- name: Post_Posts_{Id}_Sync Response 200
  property_count: 1
  slug: post_posts_{id}_sync-response-200
- name: Post_Posts_{Id}_Sync Response 401
  property_count: 0
  slug: post_posts_{id}_sync-response-401
- name: Post_Posts_{Id}_Sync Response 429
  property_count: 0
  slug: post_posts_{id}_sync-response-429
- name: Post_Posts_{Id}_Sync Response 500
  property_count: 0
  slug: post_posts_{id}_sync-response-500
- name: Post_Stories Request
  property_count: 12
  slug: post_stories-request
- name: Post_Stories Response 201
  property_count: 1
  slug: post_stories-response-201
- name: Post_Stories Response 401
  property_count: 0
  slug: post_stories-response-401
- name: Post_Stories Response 403
  property_count: 0
  slug: post_stories-response-403
- name: Post_Stories Response 429
  property_count: 0
  slug: post_stories-response-429
- name: Post_Stories Response 500
  property_count: 0
  slug: post_stories-response-500
- name: Post_Workspaces Request
  property_count: 4
  slug: post_workspaces-request
- name: Post_Workspaces Response 201
  property_count: 1
  slug: post_workspaces-response-201
- name: Post_Workspaces Response 401
  property_count: 0
  slug: post_workspaces-response-401
- name: Post_Workspaces Response 429
  property_count: 0
  slug: post_workspaces-response-429
- name: Post_Workspaces Response 500
  property_count: 0
  slug: post_workspaces-response-500
layout: provider
mcp_servers:
- description: Planable's official remote MCP server. It gives any MCP-capable AI client (Claude, ChatGPT, Gemini) read and write access to the signed-in user's Planable account — companies, workspaces, connected so
  name: Planable MCP
  slug: planable-mcp
modified: '2026-08-13'
name: Planable
nav: Providers
network: true
overview: 'Planable publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Campaigns API, Competitors API, Labels API, and 9 more. Tagged areas include Social Media, Content Collaboration, Approval Workflows, Social Media Management, and Content Publishing.


  The Planable catalog on APIs.io includes 1 Spectral governance ruleset.


  Planable''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, support, engineering blog, and 42 more developer resources.'
plans:
- name: Planable Plans Pricing
  plan_count: 6
  slug: planable-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: Planable Rate Limits
  slug: planable-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Planable — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: planable-jsonschema-spectral-rules
score:
  band: strong
  composite: 60.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.16
  coverage:
    artifact_dirs: 42
    catalog_earned: 67.8
    catalog_earned_first_party: 20.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 28.0
    contract_quality: 58.5
    developer_ergonomics: 61.6
    discoverability: 75.0
    operational_transparency: 50.0
  previous_composite: 60.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/planable/planable-2026-06-20T191751.png
security:
- kind: authentication
  name: Planable Authentication
  slug: planable-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Planable Domain Security
  slug: planable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 12
skills:
- name: ai-search-gaps-to-social-campaign
  slug: planable-ai-search-gaps-to-social-campaign
  url: https://artifacts.apis.io/planable/skills/planable-ai-search-gaps-to-social-campaign.md
- name: client-onboarding-proposal
  slug: planable-client-onboarding-proposal
  url: https://artifacts.apis.io/planable/skills/planable-client-onboarding-proposal.md
- name: content-calendar-audit
  slug: planable-content-calendar-audit
  url: https://artifacts.apis.io/planable/skills/planable-content-calendar-audit.md
- name: content-pattern-intelligence
  slug: planable-content-pattern-intelligence
  url: https://artifacts.apis.io/planable/skills/planable-content-pattern-intelligence.md
- name: cross-client-metrics-overview
  slug: planable-cross-client-metrics-overview
  url: https://artifacts.apis.io/planable/skills/planable-cross-client-metrics-overview.md
- name: draft-post-batch
  slug: planable-draft-post-batch
  url: https://artifacts.apis.io/planable/skills/planable-draft-post-batch.md
- name: local-gmb-visibility
  slug: planable-local-gmb-visibility
  url: https://artifacts.apis.io/planable/skills/planable-local-gmb-visibility.md
- name: monthly-performance-summary
  slug: planable-monthly-performance-summary
  url: https://artifacts.apis.io/planable/skills/planable-monthly-performance-summary.md
- name: pending-approvals-roundup
  slug: planable-pending-approvals-roundup
  url: https://artifacts.apis.io/planable/skills/planable-pending-approvals-roundup.md
- name: seo-ai-social-report
  slug: planable-seo-ai-social-report
  url: https://artifacts.apis.io/planable/skills/planable-seo-ai-social-report.md
- name: seo-gaps-to-social-campaign
  slug: planable-seo-gaps-to-social-campaign
  url: https://artifacts.apis.io/planable/skills/planable-seo-gaps-to-social-campaign.md
- name: site-audit-to-social-distribution
  slug: planable-site-audit-to-social-distribution
  url: https://artifacts.apis.io/planable/skills/planable-site-audit-to-social-distribution.md
slug: planable
tags:
- Social Media
- Content Collaboration
- Approval Workflows
- Social Media Management
- Content Publishing
- Marketing
- Social Media Analytics
- Social Listening
- MCP
- AI Agents
- Agent Skills
website: https://planable.io/
---
