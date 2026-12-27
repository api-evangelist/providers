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
  - sandbox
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 60.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Sofia Agentic Access
  operation_count: 23
  slug: sofia-post-com-agentic-access
  summary_line: 23 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.sofia-post.com/api/v1
  baseurl_source: declared
  description: REST API to publish and schedule social posts across connected networks, manage establishments and connected accounts, import media, read insights and register signed webhooks.
  name: Sofia API
  slug: sofia-api
- description: Remote MCP server (OAuth sign-in) that lets Claude, ChatGPT, Cursor and other MCP clients draft, schedule and publish posts, use the media library, run campaigns and read statistics.
  name: Sofia MCP Server
  slug: sofia-mcp
artifact_total: 18
common:
- group: build
  href: https://artifacts.apis.io/sofia-post-com/integrations/sofia-post-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/sofia-post-com-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/sofia-post-com/agentic-access/sofia-post-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sofia-post-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sofia-post-com/rate-limits/sofia-post-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sofia-post-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sofia-post-com/plans/sofia-post-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sofia-post-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sofia-post-com/rules/sofia-post-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sofia-post-com-rules.yml
- group: design
  href: https://artifacts.apis.io/sofia-post-com/json-ld/sofia-post-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sofia-post-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/sofia-post-com/vocabulary/sofia-post-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sofia-post-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sofia-post-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sofia-post-com/data-model/sofia-post-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sofia-post-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/sofia-post-com/cli/sofia-post-com-cli.yml
  title: ''
  type: CLI
  url: cli/sofia-post-com-cli.yml
- group: design
  href: https://artifacts.apis.io/sofia-post-com/conventions/sofia-post-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sofia-post-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/sofia-post-com/conventions/sofia-post-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sofia-post-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/sofia-post-com/sandbox/sofia-post-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sofia-post-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/sofia-post-com/scopes/sofia-post-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sofia-post-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/sofia-post-com/errors/sofia-post-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sofia-post-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sofia-post-com/conformance/sofia-post-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sofia-post-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sofia-post-com/llms/sofia-post-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sofia-post-com-llms.txt
- group: build
  href: https://artifacts.apis.io/sofia-post-com/mcp/sofia-post-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/sofia-post-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sofia-post-com/mcp/sofia-post-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sofia-post-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sofia-post-com/well-known/sofia-post-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sofia-post-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sofia-post-com/hosts/sofia-post-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sofia-post-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sofia-post-com/vendors/sofia-post-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sofia-post-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/sofia-post-com/packages/sofia-post-com-packages.yml
  title: ''
  type: SDKs
  url: packages/sofia-post-com-packages.yml
- group: build
  href: https://artifacts.apis.io/sofia-post-com/packages/sofia-post-com-packages.yml
  title: ''
  type: Packages
  url: packages/sofia-post-com-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.sofia-post.com/fr-FR/features/media
- group: auth
  href: https://artifacts.apis.io/sofia-post-com/authentication/sofia-post-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sofia-post-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sofia-post-com/security/sofia-post-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sofia-post-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sofia-post.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sofia-post.com/guide/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sofia-post.com/en/api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://support.sofia-post.com/en/aide/get-started/quickstart
- group: operate
  title: ''
  type: Support
  url: https://support.sofia-post.com/
- group: company
  title: ''
  type: Blog
  url: https://www.sofia-post.com/fr-FR/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sofia-post.com/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.sofia-post.com/fr-FR/auth/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.sofia-post.com/fr-FR/auth/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sofia-post.com/fr-FR/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sofia-post.com/en/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.sofia-post.com/en/nouveautes
- group: build
  title: ''
  type: Integrations
  url: https://www.sofia-post.com/en/integrations/api
created: '2026-12-18'
description: Sofia (sofia-post.com) is an AI social media assistant for small businesses that writes, schedules and publishes posts to Instagram, Facebook, X and LinkedIn. Its public Sofia API v1 lets developers publish or schedule posts (POST /v1/posts, with dry run and Idempotency-Key), import media into an establishment library, read insights, and register HMAC-SHA256 signed webhooks, authenticated with personal keys or OAuth2 (PKCE). Sofia also ships a remote OAuth MCP server, a Node.js SDK, a CLI, and Zapier and n8n integrations.
image: https://www.sofia-post.com/og/sofia-fr.png?v=2026-12-16
json_schemas:
- name: EditPostRequestDto
  property_count: 3
  slug: sofia-post-com-edit-post-request-dto
- name: LivePostResponseDto
  property_count: 6
  slug: sofia-post-com-live-post-response-dto
- name: MeResponseDto
  property_count: 8
  slug: sofia-post-com-me-response-dto
- name: OAuthTokenRequestDto
  property_count: 9
  slug: sofia-post-com-oauth-token-request-dto
- name: OAuthTokenResponseDto
  property_count: 5
  slug: sofia-post-com-oauth-token-response-dto
- name: PublishPostRequestDto
  property_count: 4
  slug: sofia-post-com-publish-post-request-dto
jsonld:
- class_count: 54
  name: Sofia Post Com Context
  property_count: 121
  slug: sofia-post-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.sofia-post.com requiring OAuth; 58 tools listed.
  name: Sofia MCP server
  slug: sofia-mcp-server
modified: '2026-12-18'
name: Sofia
nav: Providers
network: true
overview: 'Sofia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Social Media, Publishing, Scheduling, Marketing, and Webhook.


  The Sofia catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sofia''s developer surface includes CLI, sandbox, authentication, documentation, API reference, getting-started guide, support, and 33 more developer resources.'
plans:
- name: Sofia Plans Pricing
  plan_count: 4
  slug: sofia-post-com-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 4
  name: Sofia Rate Limits
  slug: sofia-post-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Sofia API Rules
  rule_count: 55
  severity_counts:
    error: 42
    hint: 0
    info: 6
    warn: 7
  slug: sofia-post-com-rules
scopes:
- name: Sofia Scopes
  scope_count: 11
  slug: sofia-post-com-scopes
  summary_line: 11 scopes · authorization_code (PKCE)/client_credentials/refresh_token
score:
  band: strong
  composite: 61.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.39
      facet: regulatory
      mean: 15.1
      score: 31.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.86
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 70.6
    developer_ergonomics: 71.5
    discoverability: 76.7
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Sofia Authentication
  slug: sofia-post-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sofia Domain Security
  slug: sofia-post-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: sofia-schedule-post
  slug: sofia-post-com-schedule-post
  url: https://artifacts.apis.io/sofia-post-com/skills/sofia-post-com-schedule-post.md
slug: sofia-post-com
tags:
- Social Media
- Publishing
- Scheduling
- Marketing
- Webhook
- MCP
- Small Business
website: https://www.sofia-post.com
---
