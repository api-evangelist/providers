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
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 68.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 230
  human_in_the_loop: 3
  name: Reacher Agentic Access
  operation_count: 473
  slug: reacher-agentic-access
  summary_line: 473 operations · 230 acting · 3 human-in-the-loop
api_count: 1
apis:
- description: Hosted remote MCP server that exposes the Reacher API as tools to MCP clients (Claude, ChatGPT, Claude Code, Codex). OAuth sign-in with per-shop grants and Read or Create-and-send access levels; whoam
  name: Reacher MCP Connector
  slug: reacher-mcp
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: The Account & Billing API from Reacher, for account & billing.
  name: Reacher Account & Billing API
  slug: reacher-account-billing-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: 'Affiliate Center -> Orders, over the API: one row per order x SKU with the creator, the content (video / LIVE / showcase) that drove the sale, the commission model and rates, and estimated vs actual c'
  name: Reacher Affiliate Orders API
  slug: reacher-affiliate-orders-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: 'Multi-modal creator search backed by the same retrieval pipeline as the portal: profile (natural-language), transcript (spoken-word), video (visual), and lookalike (creator->creator). GET /ai-search/c'
  name: Reacher AI Search API
  slug: reacher-ai-search-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: Affiliate funnel and creator level distributions.
  name: Reacher Analytics API
  slug: reacher-analytics-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: Automation performance and outreach metrics. Email automations are a separate kind with their own read + lifecycle routes under /automations/email (they are not returned by POST /automations/list).
  name: Reacher Automations API
  slug: reacher-automations-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: The Briefs API from Reacher, for briefs.
  name: Reacher Briefs API
  slug: reacher-briefs-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: The Buyer Messages API from Reacher, for buyer messages.
  name: Reacher Buyer Messages API
  slug: reacher-buyer-messages-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: The Campaign Content & Challenges API from Reacher, for campaign content & challenges.
  name: Reacher Campaign Content & Challenges API
  slug: reacher-campaign-content-challenges-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: 'Create and manage Creator Community Campaigns — Retainer, Challenge, Leaderboard, and Live GMV Challenge types. Full surface: CRUD, creator accept/reject/reactivate/remove, cross-shop add-to-campaign '
  name: Reacher Campaigns API
  slug: reacher-campaigns-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: The Changelog API from Reacher, for changelog.
  name: Reacher Changelog API
  slug: reacher-changelog-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: The Cohort Analysis API from Reacher, for cohort analysis.
  name: Reacher Cohort Analysis API
  slug: reacher-cohort-analysis-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: The Contracts API from Reacher, for contracts.
  name: Reacher Contracts API
  slug: reacher-contracts-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: Creators ranked by the brand's leaderboard scoring setup.
  name: Reacher Creator Leaderboard API
  slug: reacher-creator-leaderboard-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: Read the shop's creator DM inbox (conversation list + per-conversation message threads, both paginated), read inbox unread/unreplied stats, and reply to creators programmatically (e.g. from an AI agen
  name: Reacher Creator Messages API
  slug: reacher-creator-messages-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: 'Affiliates who have worked with your shop. **Creator levels.** Creator rows carry two levels. - `creator_level` is the level the dashboard shows: L0-L7, or L0-L10 for a shop on TikTok''s levels. For a '
  name: Reacher Creators API
  slug: reacher-creators-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: The CRM Groups API from Reacher, for crm groups.
  name: Reacher CRM Groups API
  slug: reacher-crm-groups-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: The CRM Roster API from Reacher, for crm roster.
  name: Reacher CRM Roster API
  slug: reacher-crm-roster-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: The CRM Tags API from Reacher, for crm tags.
  name: Reacher CRM Tags API
  slug: reacher-crm-tags-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: Post to your connected Discord server — list channels, post a message now, schedule one or a recurring (e.g. weekly) series, and read back scheduled / sent messages with their engagement. Requires a c
  name: Reacher Discord API
  slug: reacher-discord-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: The Discovery Agent API from Reacher, for discovery agent.
  name: Reacher Discovery Agent API
  slug: reacher-discovery-agent-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: Connected inboxes available to back email automations. Read-only; access tokens are never exposed.
  name: Reacher Email Accounts API
  slug: reacher-email-accounts-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: 'TikTok''s settlement side of the books, from the Finance API: daily settlement statements (what was settled, what fees and adjustments were taken, whether the payout is PAID, PROCESSING or FAILED), the'
  name: Reacher Finance API
  slug: reacher-finance-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: TikTok Smart+ (GMV Max) campaigns and daily performance metrics for your shop.
  name: Reacher GMV Max API
  slug: reacher-gmv-max-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: The Halo Effect Tracker API from Reacher, for halo effect tracker.
  name: Reacher Halo Effect Tracker API
  slug: reacher-halo-effect-tracker-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: The Integrations API from Reacher, for integrations.
  name: Reacher Integrations API
  slug: reacher-integrations-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: The Lists API from Reacher, for lists.
  name: Reacher Lists API
  slug: reacher-lists-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: 'Creator LIVE flash sales and creator exclusive prices made in Reacher''s LIVE Discounts: each discount''s setup (period, status, products and offer, creators, TikTok promotion ids, the automation that m'
  name: Reacher LIVE Discounts API
  slug: reacher-live-discounts-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: Creator LIVE-attributed GMV — window totals and per-session rows from TikTok's Affiliate Center LIVE data. Distinct from the ``gmv`` field (all affiliate revenue); the same number is on POST /metrics/
  name: Reacher Lives API
  slug: reacher-lives-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: 'Cross-channel Meta Ads rev-share campaigns: campaign settings + creator roster, the per-campaign leaderboard (attributed GMV, ad spend, impressions, commission from the attribution ledger), Stripe cre'
  name: Reacher Meta Ads API
  slug: reacher-meta-ads-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: Time-series metrics for dashboards and charts.
  name: Reacher Metrics API
  slug: reacher-metrics-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: One order's price breakdown live from TikTok, with the seller-funded promotions applied to each line. Single shop; needs the shop's grant to carry seller.order.info.
  name: Reacher Orders API
  slug: reacher-orders-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: 'Merchant profit & loss straight from your TikTok Seller Center finance export: window totals as an ordered waterfall, the running P&L bucketed by day / week / bi-weekly / month, and order x SKU detail'
  name: Reacher P&L API
  slug: reacher-p-l-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: 'AI-personalized outreach (CORE-4857): preview the message a creator would receive, resolve product blocks, retone copy, and read fallback stats + per-creator sent history. Configure it on a DM via the'
  name: Reacher Personalization API
  slug: reacher-personalization-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: Your products and their affiliate performance.
  name: Reacher Products API
  slug: reacher-products-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: Every Seller Center activity and voucher that is upcoming, live, or ended in the last 90 days, with products, SKU prices and an estimated live price, from snapshots a sync job takes every 6 hours. Wor
  name: Reacher Promotion Snapshots API
  slug: reacher-promotion-snapshots-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: 'Flash sales and discounts on the shop''s TikTok account, through TikTok''s Promotion API: create a FLASHSALE, FIXED_PRICE or DIRECT_DISCOUNT activity with its products, change its window, add or remove '
  name: Reacher Promotions API
  slug: reacher-promotions-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: 'Internal-only creator sample-review intelligence: a creator''s recent videos with AI creative analysis, per-video metrics, and the creator aggregate a reviewer weighs before approving a sample request.'
  name: Reacher Sample Review Intelligence (internal) API
  slug: reacher-sample-review-intelligence-internal-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: Sample request tracking and per-product breakdowns.
  name: Reacher Samples API
  slug: reacher-samples-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: The Seller Center API from Reacher, for seller center.
  name: Reacher Seller Center API
  slug: reacher-seller-center-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: The Shared Dashboards API from Reacher, for shared dashboards.
  name: Reacher Shared Dashboards API
  slug: reacher-shared-dashboards-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: 'The figures on your TikTok Shop''s Affiliate tab (Data Compass → Affiliate → Transaction analysis): affiliate GMV, refunds, customers and products in collaborations, per day and for a window as TikTok '
  name: Reacher Shop Affiliate API
  slug: reacher-shop-affiliate-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: Full TikTok Seller Center shop GMV (ads + organic + affiliate) — daily series and window totals with channel breakdown. Distinct from POST /metrics/timeseries metric=gmv, which is affiliate-attributed
  name: Reacher Shop GMV API
  slug: reacher-shop-gmv-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: Per-shop TikTok Shop Performance Score (SPS) and its health sub-metrics (on-time dispatch, negative-review rate, etc.) — daily trend and latest snapshot. Sourced from TikTok's official shop_performanc
  name: Reacher Shop Health API
  slug: reacher-shop-health-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: The Shop Performance API from Reacher, for shop performance.
  name: Reacher Shop Performance API
  slug: reacher-shop-performance-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: 'One-call client-report snapshot for a shop: Shop Performance Score, health metrics, add-to-cart and fulfillment risk, with an explicit reason for every field Reacher cannot fill.'
  name: Reacher Shop Report API
  slug: reacher-shop-report-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: Discover your shops and their regions.
  name: Reacher Shops API
  slug: reacher-shops-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: Market intelligence across the TikTok Shop ecosystem — sellers, products, creators, videos, benchmarks. These endpoints require Social Intelligence access to be enabled for your account — contact Reac
  name: Reacher Social Intelligence API
  slug: reacher-social-intelligence-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: The Spark Codes API from Reacher, for spark codes.
  name: Reacher Spark Codes API
  slug: reacher-spark-codes-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: Internal-only creator journeys across every Reacher brand, a brand's rising stars, creators who stopped posting, and first-sample cohorts. Access restricted to internal Reacher staff keys; not availab
  name: Reacher Strategy (internal) API
  slug: reacher-strategy-internal-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: Send a single TikTok Shop Target Collab invitation to one creator by handle — convenience surface over the two-step automation create + start. For >10 invites at a time, use POST /automations/target-c
  name: Reacher Target Collabs API
  slug: reacher-target-collabs-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: The Targets & Blacklist API from Reacher, for targets & blacklist.
  name: Reacher Targets & Blacklist API
  slug: reacher-targets-blacklist-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: The Usage Rights API from Reacher, for usage rights.
  name: Reacher Usage Rights API
  slug: reacher-usage-rights-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: 'Per-video transcripts and AI creative analysis: how a video opens, its structure, on-screen text, detected products, scored creative features, and its bottom-of-funnel verdict.'
  name: Reacher Video Intelligence API
  slug: reacher-video-intelligence-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: Affiliate videos and performance metrics.
  name: Reacher Videos API
  slug: reacher-videos-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: The Weekly Report API from Reacher, for weekly report.
  name: Reacher Weekly Report API
  slug: reacher-weekly-report-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: The Workflows API from Reacher, for workflows.
  name: Reacher Workflows API
  slug: reacher-workflows-api
- baseURL: https://api.reacherapp.com/public/v1
  baseurl_source: declared
  description: The YouTube Creator Search API from Reacher, for youtube creator search.
  name: Reacher YouTube Creator Search API
  slug: reacher-youtube-creator-search-api
artifact_total: 78
common:
- group: agent
  href: https://artifacts.apis.io/reacher/agentic-access/reacher-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reacher-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/reacher/rate-limits/reacher-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reacher-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/reacher/plans/reacher-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reacher-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/reacher/rules/reacher-rules.yml
  title: ''
  type: Spectral
  url: rules/reacher-rules.yml
- group: design
  href: https://artifacts.apis.io/reacher/json-ld/reacher-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/reacher-context.jsonld
- group: design
  href: https://artifacts.apis.io/reacher/vocabulary/reacher-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reacher-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/reacher/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/reacher/data-model/reacher-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reacher-data-model.yml
- group: operate
  href: https://artifacts.apis.io/reacher/changelog/reacher-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/reacher-changelog.yml
- group: design
  href: https://artifacts.apis.io/reacher/conventions/reacher-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/reacher-conventions.yml
- group: design
  href: https://artifacts.apis.io/reacher/conventions/reacher-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reacher-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://www.reacherapp.com/policy/privacy-policy
- group: auth
  href: https://artifacts.apis.io/reacher/scopes/reacher-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/reacher-scopes.yml
- group: operate
  href: https://artifacts.apis.io/reacher/lifecycle/reacher-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/reacher-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/reacher/lifecycle/reacher-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/reacher-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/reacher/errors/reacher-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/reacher-error-codes.yml
- group: design
  href: https://artifacts.apis.io/reacher/errors/reacher-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reacher-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reacher/conformance/reacher-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reacher-conformance.yml
- group: agent
  href: https://artifacts.apis.io/reacher/llms/reacher-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reacher-llms.txt
- group: other
  href: https://artifacts.apis.io/reacher/a2a/reacher-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/reacher-a2a.yml
- group: build
  href: https://artifacts.apis.io/reacher/mcp/reacher-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/reacher-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/reacher/mcp/reacher-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/reacher-mcp.yml
- group: auth
  href: https://artifacts.apis.io/reacher/well-known/reacher-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/reacher-security.txt
- group: auth
  href: https://artifacts.apis.io/reacher/well-known/reacher-reacherapp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/reacher-reacherapp-security.txt
- group: agent
  href: https://artifacts.apis.io/reacher/well-known/reacher-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reacher-well-known.yml
- group: other
  href: https://artifacts.apis.io/reacher/hosts/reacher-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/reacher-hosts.yml
- group: build
  href: https://artifacts.apis.io/reacher/integrations/reacher-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/reacher-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/reacher/vendors/reacher-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/reacher-vendors.yml
- group: auth
  href: https://artifacts.apis.io/reacher/authentication/reacher-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reacher-authentication.yml
- group: auth
  href: https://artifacts.apis.io/reacher/security/reacher-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/reacher-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/reacher/security/reacher-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reacher-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.reacherapp.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.reacherapp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.reacherapp.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.reacherapp.com/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.reacherapp.com/mcp/quickstart
- group: company
  title: ''
  type: Blog
  url: https://blog.reacherapp.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.reacherapp.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.reacherapp.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://portal.reacherapp.com/signup
- group: operate
  title: ''
  type: Support
  url: https://www.reacherapp.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reacherapp.com/policy/terms-of-service-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reacherapp.com/policy/privacy-policy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.reacherapp.com/llms.txt
- group: other
  title: ''
  type: APICatalog
  url: https://www.reacherapp.com/.well-known/api-catalog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.reacherapp.com/policy/privacy-policy
- group: other
  title: ''
  type: AITransparency
  url: https://www.reacherapp.com/changelog
created: '2026-12-23'
description: 'Reacher (Reacher Platforms, Inc.) is TikTok Shop affiliate and creator relationship management software for brands, sellers and agencies: AI creator discovery, automated Target Collab, DM and email outreach, creator CRM, sample management, campaigns, GMV Max and Meta ads, P&L and analytics. It publishes a Public API (REST, API-key auth, OpenAPI 3.1) over the same data and a hosted, OAuth-secured remote MCP connector for Claude, ChatGPT, Claude Code and Codex.'
image: https://www.reacherapp.com/opengraph-image.png?5ac50bc3f65ac4ab
json_schemas:
- name: AISearchLookalikeRequest
  property_count: 38
  slug: reacher-aisearch-lookalike-request
- name: MetricsSummaryResponse
  property_count: 39
  slug: reacher-metrics-summary-response
- name: WorkflowCreateBody
  property_count: 3
  slug: reacher-workflow-create-body
- name: WorkflowDryRunBody
  property_count: 5
  slug: reacher-workflow-dry-run-body
- name: WorkflowUpdateBody
  property_count: 4
  slug: reacher-workflow-update-body
- name: WorkflowValidateBody
  property_count: 3
  slug: reacher-workflow-validate-body
jsonld:
- class_count: 120
  name: Reacher Context
  property_count: 539
  slug: reacher-context
layout: provider
mcp_servers:
- description: Reacher's hosted remote MCP connector exposes the Reacher Public API (shops, creators, products, videos, samples, automations, campaigns, GMV Max, finance and analytics) as MCP tools to Claude, ChatGP
  name: Reacher MCP connector
  slug: reacher-mcp-connector
modified: '2026-12-23'
name: Reacher
nav: Providers
network: true
overview: 'Reacher publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 58 APIs, including Account & Billing API, Affiliate Orders API, AI Search API, and 55 more. Tagged areas include Creator Marketing, Affiliate Software, AI workflow, Social Commerce, and TikTok Shop.


  The Reacher catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Reacher''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 40 more developer resources.'
plans:
- name: Reacher Plans Pricing
  plan_count: 3
  slug: reacher-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 4
  name: Reacher Rate Limits
  slug: reacher-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Reacher API Rules
  rule_count: 58
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 16
  slug: reacher-rules
scopes:
- name: Reacher Scopes
  scope_count: 2
  slug: reacher-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 70.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.32
      facet: regulatory
      mean: 15.1
      score: 43.9
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 61.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.35
  coverage:
    artifact_dirs: 28
    catalog_earned: 83.2
    catalog_earned_first_party: 24.0
    catalog_gap: 31.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 76.0
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 59.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 57
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 50.0
security:
- kind: authentication
  name: Reacher Authentication
  slug: reacher-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Reacher Domain Security
  slug: reacher-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Reacher Vulnerability Disclosure
  slug: reacher-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: reacher-finance-settlement-report
  slug: reacher-finance-settlement-report
  url: https://artifacts.apis.io/reacher/skills/reacher-finance-settlement-report.md
- name: reacher-get-shop-gmv
  slug: reacher-get-shop-gmv
  url: https://artifacts.apis.io/reacher/skills/reacher-get-shop-gmv.md
- name: reacher-pnl-calculate-summary
  slug: reacher-pnl-calculate-summary
  url: https://artifacts.apis.io/reacher/skills/reacher-pnl-calculate-summary.md
- name: reacher-shop-performance-report
  slug: reacher-shop-performance-report
  url: https://artifacts.apis.io/reacher/skills/reacher-shop-performance-report.md
slug: reacher
tags:
- Creator Marketing
- Affiliate Software
- AI workflow
- Social Commerce
- TikTok Shop
- Creator CRM
- Meta Ads
- MCP
website: https://www.reacherapp.com/
---
