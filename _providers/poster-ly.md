---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 66.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.poster.ly
  baseurl_source: declared
  description: Connected social accounts
  name: Posterly Accounts API
  slug: poster-ly-accounts-api
- baseURL: https://www.poster.ly
  baseurl_source: declared
  description: Operational activity and publish logs
  name: Posterly Activity API
  slug: poster-ly-activity-api
- baseURL: https://www.poster.ly
  baseurl_source: declared
  description: AI caption and media generation
  name: Posterly AI API
  slug: poster-ly-ai-api
- baseURL: https://www.poster.ly
  baseurl_source: declared
  description: Account and post analytics
  name: Posterly Analytics API
  slug: poster-ly-analytics-api
- baseURL: https://www.poster.ly
  baseurl_source: declared
  description: Create and revoke scoped API keys after explicit confirmation
  name: Posterly API Keys API
  slug: poster-ly-api-keys-api
- baseURL: https://www.poster.ly
  baseurl_source: declared
  description: Brands/clients and saved brand profiles
  name: Posterly Brands API
  slug: poster-ly-brands-api
- baseURL: https://www.poster.ly
  baseurl_source: declared
  description: Dashboard handoff links, connect sessions, and readiness for connecting accounts
  name: Posterly Connections API
  slug: poster-ly-connections-api
- baseURL: https://www.poster.ly
  baseurl_source: declared
  description: Google Business Profile reviews, reply workflows, review links, and local profile audits
  name: Posterly Google Business API
  slug: poster-ly-google-business-api
- baseURL: https://www.poster.ly
  baseurl_source: declared
  description: Authenticated user and workspace context
  name: Posterly Identity API
  slug: poster-ly-identity-api
- baseURL: https://www.poster.ly
  baseurl_source: declared
  description: Instagram and Facebook Page inbox DMs, and Instagram, Facebook Page, Threads and LinkedIn Page comments, replies, and sync. Requires a Pro plan or higher.
  name: Posterly Inbox API
  slug: poster-ly-inbox-api
- baseURL: https://www.poster.ly
  baseurl_source: declared
  description: Upload media and get signed upload URLs
  name: Posterly Media API
  slug: poster-ly-media-api
- baseURL: https://www.poster.ly
  baseurl_source: declared
  description: Self-serve OAuth developer apps for public PKCE clients
  name: Posterly OAuth API
  slug: poster-ly-oauth-api
- baseURL: https://www.poster.ly
  baseurl_source: declared
  description: The Operations API from Posterly — 2 operation(s) for operations.
  name: Posterly Operations API
  slug: poster-ly-operations-api
- baseURL: https://www.poster.ly
  baseurl_source: declared
  description: Platform schemas, capabilities, and account helper tools
  name: Posterly Platforms API
  slug: poster-ly-platforms-api
- baseURL: https://www.poster.ly
  baseurl_source: declared
  description: Create, list, update, and delete posts
  name: Posterly Posts API
  slug: poster-ly-posts-api
- baseURL: https://www.poster.ly
  baseurl_source: declared
  description: Pause and resume all publishing for a workspace or one brand, and publish posts that missed their time while paused
  name: Posterly Publishing Pause API
  slug: poster-ly-publishing-pause-api
- baseURL: https://www.poster.ly
  baseurl_source: declared
  description: Public signup (7-day card-backed free trial with API and MCP access) handoff for agents and AI tools
  name: Posterly Signup API
  slug: poster-ly-signup-api
- baseURL: https://www.poster.ly
  baseurl_source: declared
  description: Find available scheduling slots
  name: Posterly Slots API
  slug: poster-ly-slots-api
- baseURL: https://www.poster.ly
  baseurl_source: declared
  description: Read and self-manage the authenticated user posterly subscription (cancel, pause, resume, downgrade) and Agency extra accounts (quote, buy, remove)
  name: Posterly Subscription API
  slug: poster-ly-subscription-api
- baseURL: https://www.poster.ly
  baseurl_source: declared
  description: Authenticated docs-backed support with read-only account and post diagnostics
  name: Posterly Support API
  slug: poster-ly-support-api
- baseURL: https://www.poster.ly
  baseurl_source: declared
  description: 'Workspace colleagues: list, invite, change role or brand access, remove. Needs the dashboard-only "Manage team" permission (members:read, members:write). Every write is previewed first and confirmed w'
  name: Posterly Team API
  slug: poster-ly-team-api
- baseURL: https://www.poster.ly
  baseurl_source: declared
  description: posterly product updates and news feed
  name: Posterly Updates API
  slug: poster-ly-updates-api
- baseURL: https://www.poster.ly
  baseurl_source: declared
  description: Webhook subscriptions and delivery tests
  name: Posterly Webhooks API
  slug: poster-ly-webhooks-api
- baseURL: https://www.poster.ly
  baseurl_source: declared
  description: Managed X posting limits for the authenticated workspace
  name: Posterly X Posting API
  slug: poster-ly-x-posting-api
artifact_total: 28
common:
- group: other
  href: https://artifacts.apis.io/poster-ly/capabilities/poster-ly-capability-edges.yml
  title: Posterly Business Capability Map
  type: CapabilityMap
  url: capabilities/poster-ly-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/poster-ly/plans/poster-ly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/poster-ly-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/poster-ly/data-model/poster-ly-data-model.yml
  title: ''
  type: DataModel
  url: data-model/poster-ly-data-model.yml
- group: build
  href: https://artifacts.apis.io/poster-ly/cli/poster-ly-cli.yml
  title: ''
  type: CLI
  url: cli/poster-ly-cli.yml
- group: auth
  href: https://artifacts.apis.io/poster-ly/authentication/poster-ly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/poster-ly-authentication.yml
- group: design
  href: https://artifacts.apis.io/poster-ly/errors/poster-ly-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/poster-ly-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/poster-ly/llms/poster-ly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/poster-ly-llms.txt
- group: agent
  href: https://artifacts.apis.io/poster-ly/mcp/poster-ly-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/poster-ly-mcp.yml
- group: agent
  href: https://artifacts.apis.io/poster-ly/well-known/poster-ly-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/poster-ly-well-known.yml
- group: other
  href: https://artifacts.apis.io/poster-ly/hosts/poster-ly-hosts.yml
  title: ''
  type: Hosts
  url: hosts/poster-ly-hosts.yml
- group: other
  href: https://artifacts.apis.io/poster-ly/vendors/poster-ly-vendors.yml
  title: ''
  type: Vendors
  url: vendors/poster-ly-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.poster.ly/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://www.poster.ly/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.poster.ly/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.poster.ly/pricing
- group: start
  title: ''
  type: Login
  url: https://www.poster.ly/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/awpthorp
- group: docs
  title: ''
  type: Documentation
  url: https://www.poster.ly/guides
- group: company
  title: ''
  type: Blog
  url: https://www.poster.ly/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.poster.ly/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://www.poster.ly/reference
- group: auth
  href: https://artifacts.apis.io/poster-ly/security/poster-ly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/poster-ly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://poster.ly/
created: '2026-11-21'
description: Posterly is a SaaS platform that provides social media scheduling and publishing across 18 platforms. It offers AI‑assisted content creation, bulk upload, client approvals, and brand visual adapters. Designed for agencies, creators, and businesses, Posterly centralizes content planning, scheduling, and analytics, helping users save hours each month while maintaining brand consistency.
image: https://www.poster.ly/images/homepage/og-homepage-v2.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.poster.ly requiring an API key.
  name: Posterly MCP Server
  slug: poster-ly-mcp-yml
modified: '2026-11-21'
name: Posterly
nav: Providers
network: true
overview: 'Posterly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Accounts API, Activity API, AI API, and 21 more. Tagged areas include Social Media, Software-as-a-Service, Scheduling, Artificial Intelligence, and Marketing.


  Posterly''s developer surface includes CLI, authentication, pricing, documentation, engineering blog, getting-started guide, API reference, and 16 more developer resources.'
plans:
- name: Posterly Plans Pricing
  plan_count: 1
  slug: poster-ly-plans-pricing
random_paper: 23
score:
  band: developing
  composite: 50.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 46.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.86
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 58.8
    developer_ergonomics: 51.2
    discoverability: 85.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.9
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
security:
- kind: authentication
  name: Posterly Authentication
  slug: poster-ly-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Posterly Domain Security
  slug: poster-ly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: poster-ly
tags:
- Social Media
- Software-as-a-Service
- Scheduling
- Artificial Intelligence
- Marketing
website: https://poster.ly/
---
