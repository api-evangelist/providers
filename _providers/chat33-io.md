---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 60.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 1
  name: Chat33 Agentic Access
  operation_count: 60
  slug: chat33-io-agentic-access
  summary_line: 60 operations · 32 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Hosted remote MCP server that lets AI agents (Claude, ChatGPT, Cursor, Codex, Grok) publish, schedule and analyze posts, manage DM-automation flows, and read and reply to DMs and comments on connected
  name: Chat33 MCP Server
  slug: chat33-mcp-server
- baseURL: https://chat33.io/api/v1
  baseurl_source: declared
  description: Identify the workspace, plan, and scopes behind this credential
  name: Chat33 Account API
  slug: chat33-io-account-api
- baseURL: https://chat33.io/api/v1
  baseurl_source: declared
  description: Connected social media channels
  name: Chat33 Accounts API
  slug: chat33-io-accounts-api
- baseURL: https://chat33.io/api/v1
  baseurl_source: declared
  description: Aggregate engagement stats across published posts
  name: Chat33 Analytics API
  slug: chat33-io-analytics-api
- baseURL: https://chat33.io/api/v1
  baseurl_source: declared
  description: Manage API keys (session auth only)
  name: Chat33 API Keys API
  slug: chat33-io-api-keys-api
- baseURL: https://chat33.io/api/v1
  baseurl_source: declared
  description: 'Client approvals (workspaces with approvals turned on): send posts to the workspace''s approvers, read approval states and keep notes on a post. Only people approve; the API never decides.'
  name: Chat33 Approvals API
  slug: chat33-io-approvals-api
- baseURL: https://chat33.io/api/v1
  baseurl_source: declared
  description: Read and reply to comments on published Instagram, Facebook and Threads posts, live from the platform; hide Threads replies
  name: Chat33 Comments API
  slug: chat33-io-comments-api
- baseURL: https://chat33.io/api/v1
  baseurl_source: declared
  description: 'Connect your users'' own social accounts through Chat33 (developer connect API): profiles, connect links, and connection-slot billing'
  name: Chat33 Connect API
  slug: chat33-io-connect-api
- baseURL: https://chat33.io/api/v1
  baseurl_source: declared
  description: DM-automation flows (trigger → action graphs)
  name: Chat33 Flows API
  slug: chat33-io-flows-api
- baseURL: https://chat33.io/api/v1
  baseurl_source: declared
  description: Read and reply to Instagram, Facebook Messenger and WhatsApp DM conversations on dashboard-connected accounts
  name: Chat33 Inbox API
  slug: chat33-io-inbox-api
- baseURL: https://chat33.io/api/v1
  baseurl_source: declared
  description: Upload media files for posts
  name: Chat33 Media API
  slug: chat33-io-media-api
- baseURL: https://chat33.io/api/v1
  baseurl_source: declared
  description: Create, schedule, and manage social media posts
  name: Chat33 Posts API
  slug: chat33-io-posts-api
- baseURL: https://chat33.io/api/v1
  baseurl_source: declared
  description: Get every DM pushed to your server as it arrives (all channels in the workspace, or only the ones you pick with channelIds), and, when you add `lead.captured` to `events`, every new email a Collect em
  name: Chat33 Webhooks API
  slug: chat33-io-webhooks-api
artifact_total: 32
asyncapis:
- description: ''
  name: Chat33 Io Webhooks
  slug: chat33-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/chat33-io/agentic-access/chat33-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chat33-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/chat33-io/rate-limits/chat33-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chat33-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chat33-io/plans/chat33-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chat33-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/chat33-io/rules/chat33-io-rules.yml
  title: ''
  type: Spectral
  url: rules/chat33-io-rules.yml
- group: design
  href: https://artifacts.apis.io/chat33-io/json-ld/chat33-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chat33-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/chat33-io/vocabulary/chat33-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chat33-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/chat33-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/chat33-io/asyncapi/chat33-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/chat33-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/chat33-io/data-model/chat33-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chat33-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/chat33-io/conventions/chat33-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/chat33-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/chat33-io/conventions/chat33-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chat33-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/chat33-io/scopes/chat33-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/chat33-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/chat33-io/errors/chat33-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/chat33-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/chat33-io/errors/chat33-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chat33-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chat33-io/conformance/chat33-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chat33-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chat33-io/llms/chat33-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chat33-io-llms.txt
- group: build
  href: https://artifacts.apis.io/chat33-io/mcp/chat33-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/chat33-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/chat33-io/mcp/chat33-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chat33-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/chat33-io/well-known/chat33-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chat33-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/chat33-io/hosts/chat33-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/chat33-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/chat33-io/integrations/chat33-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/chat33-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/chat33-io/vendors/chat33-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/chat33-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/chat33-io/packages/chat33-io-packages.yml
  title: ''
  type: SDKs
  url: packages/chat33-io-packages.yml
- group: build
  href: https://artifacts.apis.io/chat33-io/packages/chat33-io-packages.yml
  title: ''
  type: Packages
  url: packages/chat33-io-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://chat33.io/integrations/webhooks
- group: auth
  href: https://artifacts.apis.io/chat33-io/authentication/chat33-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chat33-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://chat33.io/
- group: auth
  href: https://artifacts.apis.io/chat33-io/security/chat33-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chat33-io-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://chat33.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://chat33.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://chat33.io/developers/openapi
- group: start
  title: ''
  type: GettingStarted
  url: https://chat33.io/register
- group: start
  title: ''
  type: SignUp
  url: https://chat33.io/register
- group: start
  title: ''
  type: Login
  url: https://chat33.io/login
- group: company
  title: ''
  type: Blog
  url: https://chat33.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://chat33.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://chat33.io/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chat33-io
- group: build
  title: ''
  type: Integrations
  url: https://chat33.io/integrations
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chat33.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chat33.io/privacy
- group: company
  title: ''
  type: About
  url: https://chat33.io/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://chat33.io/privacy
created: '2026-12-24'
description: Chat33 is a comment-to-DM and DM automation tool for Instagram and Facebook, built on Meta's official API, with one calendar that publishes to Instagram, Facebook, Threads, TikTok, YouTube, X, LinkedIn and Bluesky. It is made by Nitrotech Inc. and exposes a public REST API (OpenAPI 3.1 at chat33.io/api/v1) for posts, media, DM-automation flows, inbox, comments, approvals and white-label account connection, plus a hosted remote MCP server for AI agents, signed message and lead webhooks, and an official n8n community node.
image: https://chat33.io/favicon.ico
json_schemas:
- name: Account
  property_count: 11
  slug: chat33-io-account
- name: ApprovalCard
  property_count: 15
  slug: chat33-io-approval-card
- name: CreatePostRequest
  property_count: 13
  slug: chat33-io-create-post-request
- name: FlowCheck
  property_count: 6
  slug: chat33-io-flow-check
- name: FlowNode
  property_count: 4
  slug: chat33-io-flow-node
- name: ThreadItem
  property_count: 15
  slug: chat33-io-thread-item
jsonld:
- class_count: 34
  name: Chat33 Io Context
  property_count: 138
  slug: chat33-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at chat33.io over streamable HTTP requiring OAuth; 23 tools listed.
  name: Chat33 MCP Server
  slug: chat33-mcp-server
modified: '2026-12-24'
name: Chat33
nav: Providers
network: true
overview: 'Chat33 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Accounts API, Analytics API, and 10 more. Tagged areas include Company, Social Media, Instagram, DM Automation, and Social Media Scheduling.


  The Chat33 catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Chat33''s developer surface includes authentication, documentation, API reference, getting-started guide, signup flow, engineering blog, pricing, and 36 more developer resources.'
plans:
- name: Chat33 Plans Pricing
  plan_count: 5
  slug: chat33-io-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 8
  name: Chat33 Rate Limits
  slug: chat33-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Chat33 API Rules
  rule_count: 65
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 15
  slug: chat33-io-rules
scopes:
- name: Chat33 Scopes
  scope_count: 12
  slug: chat33-io-scopes
  summary_line: 12 scopes
score:
  band: strong
  composite: 65.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 17.9
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 61.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.88
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 83.7
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 40.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 27.8
security:
- kind: authentication
  name: Chat33 Authentication
  slug: chat33-io-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Chat33 Domain Security
  slug: chat33-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: answer-dm-inbox
  slug: chat33-io-answer-dm-inbox
  url: https://artifacts.apis.io/chat33-io/skills/chat33-io-answer-dm-inbox.md
- name: build-comment-to-dm-flow
  slug: chat33-io-build-comment-to-dm-flow
  url: https://artifacts.apis.io/chat33-io/skills/chat33-io-build-comment-to-dm-flow.md
- name: schedule-social-post
  slug: chat33-io-schedule-social-post
  url: https://artifacts.apis.io/chat33-io/skills/chat33-io-schedule-social-post.md
slug: chat33-io
tags:
- Company
- Social Media
- Instagram
- DM Automation
- Social Media Scheduling
- Chatbots
- MCP
- Marketing Automation
website: https://chat33.io/
---
