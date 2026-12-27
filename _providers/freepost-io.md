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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 63.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Freepost Agentic Access
  operation_count: 37
  slug: freepost-io-agentic-access
  summary_line: 37 operations · 22 acting
api_count: 1
apis:
- description: 'Remote Streamable HTTP MCP server (OAuth 2.1 with PKCE and dynamic client registration) and local stdio MCP server (npx -y freepost mcp) exposing the same capability registry as the REST API as typed '
  name: Freepost MCP Server
  slug: freepost-mcp-server
- baseURL: https://freepost.io
  baseurl_source: declared
  description: The Accounts API from Freepost, for accounts.
  name: Freepost Accounts API
  slug: freepost-io-accounts-api
- baseURL: https://freepost.io
  baseurl_source: declared
  description: The Analytics API from Freepost, for analytics.
  name: Freepost Analytics API
  slug: freepost-io-analytics-api
- baseURL: https://freepost.io
  baseurl_source: declared
  description: The Comments API from Freepost, for comments.
  name: Freepost Comments API
  slug: freepost-io-comments-api
- baseURL: https://freepost.io
  baseurl_source: declared
  description: The Media API from Freepost, for media.
  name: Freepost Media API
  slug: freepost-io-media-api
- baseURL: https://freepost.io
  baseurl_source: declared
  description: The Platforms API from Freepost, for platforms.
  name: Freepost Platforms API
  slug: freepost-io-platforms-api
- baseURL: https://freepost.io
  baseurl_source: declared
  description: The Posts API from Freepost, for posts.
  name: Freepost Posts API
  slug: freepost-io-posts-api
- baseURL: https://freepost.io
  baseurl_source: declared
  description: The Profile Updates API from Freepost, for profile updates.
  name: Freepost Profile Updates API
  slug: freepost-io-profile-updates-api
- baseURL: https://freepost.io
  baseurl_source: declared
  description: The Publications API from Freepost, for publications.
  name: Freepost Publications API
  slug: freepost-io-publications-api
- baseURL: https://freepost.io
  baseurl_source: declared
  description: The Schedules API from Freepost, for schedules.
  name: Freepost Schedules API
  slug: freepost-io-schedules-api
- baseURL: https://freepost.io
  baseurl_source: declared
  description: The Usage API from Freepost, for usage.
  name: Freepost Usage API
  slug: freepost-io-usage-api
- baseURL: https://freepost.io
  baseurl_source: declared
  description: The Webhooks API from Freepost, for webhooks.
  name: Freepost Webhooks API
  slug: freepost-io-webhooks-api
artifact_total: 27
asyncapis:
- description: ''
  name: Freepost Io Webhooks
  slug: freepost-io-webhooks
common:
- group: auth
  title: ''
  type: Security
  url: https://freepost.io/security
- group: design
  href: https://artifacts.apis.io/freepost-io/asyncapi/freepost-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/freepost-io-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/freepost-io/agentic-access/freepost-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/freepost-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/freepost-io/rate-limits/freepost-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/freepost-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/freepost-io/plans/freepost-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/freepost-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/freepost-io/rules/freepost-io-rules.yml
  title: ''
  type: Spectral
  url: rules/freepost-io-rules.yml
- group: design
  href: https://artifacts.apis.io/freepost-io/json-ld/freepost-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/freepost-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/freepost-io/vocabulary/freepost-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/freepost-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/freepost-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/freepost-io/data-model/freepost-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/freepost-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/freepost-io/cli/freepost-io-cli.yml
  title: ''
  type: CLI
  url: cli/freepost-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/freepost-io/changelog/freepost-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/freepost-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/freepost-io/conventions/freepost-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/freepost-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/freepost-io/conventions/freepost-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/freepost-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/freepost-io/scopes/freepost-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/freepost-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/freepost-io/lifecycle/freepost-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/freepost-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/freepost-io/lifecycle/freepost-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/freepost-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/freepost-io/errors/freepost-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/freepost-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/freepost-io/conformance/freepost-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/freepost-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/freepost-io/llms/freepost-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freepost-io-llms.txt
- group: build
  href: https://artifacts.apis.io/freepost-io/mcp/freepost-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/freepost-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/freepost-io/mcp/freepost-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/freepost-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/freepost-io/well-known/freepost-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/freepost-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/freepost-io/hosts/freepost-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/freepost-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/freepost-io/integrations/freepost-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/freepost-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/freepost-io/vendors/freepost-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/freepost-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/freepost-io/packages/freepost-io-packages.yml
  title: ''
  type: SDKs
  url: packages/freepost-io-packages.yml
- group: build
  href: https://artifacts.apis.io/freepost-io/packages/freepost-io-packages.yml
  title: ''
  type: Packages
  url: packages/freepost-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/freepost-io/authentication/freepost-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/freepost-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/freepost-io/security/freepost-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freepost-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freepost.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://freepost.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://freepost.io/guides
- group: docs
  title: ''
  type: APIReference
  url: https://freepost.io/developers/api
- group: start
  title: ''
  type: GettingStarted
  url: https://freepost.io/guides/quickstart
- group: company
  title: ''
  type: Blog
  url: https://freepost.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://freepost.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://freepost.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://freepost.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://freepost.io/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://freepost.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://freepost.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Youhai020616
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://freepost.io/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://freepost.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://freepost.io/privacy
created: '2026-12-25'
description: Freepost is an AI account-matrix operations workbench for drafting, validating, scheduling and publishing social posts across Chinese and global platforms (Xiaohongshu/RedNote, Douyin, WeChat Channels, Kuaishou, Bilibili, Weibo, X, Reddit, Instagram, TikTok, Pinterest, YouTube, LinkedIn and more) with per-account browser isolation. It exposes one capability registry as a REST Agent Access API (OpenAPI 3.1), a remote OAuth 2.1 MCP server, a local stdio MCP server and the npx freepost CLI, plus HMAC-signed webhooks for delivery and account-health events.
image: https://freepost.io/brand/freepost-logo-indigo-transparent.png
json_schemas:
- name: WebhookDelivery
  property_count: 13
  slug: freepost-io-webhook-delivery
- name: WebhookEndpoint
  property_count: 11
  slug: freepost-io-webhook-endpoint
jsonld:
- class_count: 4
  name: Freepost Io Context
  property_count: 24
  slug: freepost-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at freepost.io requiring OAuth; 29 tools listed.
  name: Freepost MCP Server
  slug: freepost-mcp-server
modified: '2026-12-25'
name: Freepost
nav: Providers
network: true
overview: 'Freepost publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Accounts API, Analytics API, Comments API, and 9 more. Tagged areas include Company, Social Media, Social Media Management, Publishing, and Scheduling.


  The Freepost catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Freepost''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 39 more developer resources.'
plans:
- name: Freepost Plans Pricing
  plan_count: 4
  slug: freepost-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 3
  name: Freepost Rate Limits
  slug: freepost-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Freepost API Rules
  rule_count: 58
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 3
  slug: freepost-io-rules
scopes:
- name: Freepost Scopes
  scope_count: 12
  slug: freepost-io-scopes
  summary_line: 12 scopes
score:
  band: exemplar
  composite: 69.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.2
      facet: regulatory
      mean: 15.1
      score: 43.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.4
  coverage:
    artifact_dirs: 29
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 81.2
    developer_ergonomics: 69.2
    discoverability: 75.0
    operational_transparency: 71.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Freepost Authentication
  slug: freepost-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Freepost Domain Security
  slug: freepost-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: freepost-io-publish-post
  slug: freepost-io-publish-post
  url: https://artifacts.apis.io/freepost-io/skills/freepost-io-publish-post.md
- name: freepost-io-schedule-and-cancel
  slug: freepost-io-schedule-and-cancel
  url: https://artifacts.apis.io/freepost-io/skills/freepost-io-schedule-and-cancel.md
- name: freepost-io-triage-comments
  slug: freepost-io-triage-comments
  url: https://artifacts.apis.io/freepost-io/skills/freepost-io-triage-comments.md
slug: freepost-io
tags:
- Company
- Social Media
- Social Media Management
- Publishing
- Scheduling
- MCP
- AI Agents
- Webhook
- Analytics
- China
website: https://freepost.io/
---
