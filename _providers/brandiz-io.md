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
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 53.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 1
  name: Brandiz.io Agentic Access
  operation_count: 31
  slug: brandiz-io-agentic-access
  summary_line: 31 operations · 17 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Remote streamable-HTTP MCP server for Claude, ChatGPT, Cursor, Codex, Gemini CLI and other MCP apps. Signs in with Brandiz.io OAuth (scope studio) or an API key, and exposes tools to read the business
  name: Brandiz.io studio MCP connector
  slug: brandiz-io-mcp
- baseURL: https://www.brandiz.io/api/v1
  baseurl_source: declared
  description: The Business API from Brandiz.io, for business.
  name: Brandiz.io Business API
  slug: brandiz-io-business-api
- baseURL: https://www.brandiz.io/api/v1
  baseurl_source: declared
  description: The Calendar API from Brandiz.io, for calendar.
  name: Brandiz.io Calendar API
  slug: brandiz-io-calendar-api
- baseURL: https://www.brandiz.io/api/v1
  baseurl_source: declared
  description: The Channels API from Brandiz.io, for channels.
  name: Brandiz.io Channels API
  slug: brandiz-io-channels-api
- baseURL: https://www.brandiz.io/api/v1
  baseurl_source: declared
  description: The Ideas API from Brandiz.io, for ideas.
  name: Brandiz.io Ideas API
  slug: brandiz-io-ideas-api
- baseURL: https://www.brandiz.io/api/v1
  baseurl_source: declared
  description: The Me API from Brandiz.io, for me.
  name: Brandiz.io Me API
  slug: brandiz-io-me-api
- baseURL: https://www.brandiz.io/api/v1
  baseurl_source: declared
  description: The Media API from Brandiz.io, for media.
  name: Brandiz.io Media API
  slug: brandiz-io-media-api
- baseURL: https://www.brandiz.io/api/v1
  baseurl_source: declared
  description: The Openapi.json API from Brandiz.io, for openapi.json.
  name: Brandiz.io Openapi.json API
  slug: brandiz-io-openapi-json-api
- baseURL: https://www.brandiz.io/api/v1
  baseurl_source: declared
  description: The Package API from Brandiz.io, for package.
  name: Brandiz.io Package API
  slug: brandiz-io-package-api
- baseURL: https://www.brandiz.io/api/v1
  baseurl_source: declared
  description: The Posts API from Brandiz.io, for posts.
  name: Brandiz.io Posts API
  slug: brandiz-io-posts-api
- baseURL: https://www.brandiz.io/api/v1
  baseurl_source: declared
  description: The Results API from Brandiz.io, for results.
  name: Brandiz.io Results API
  slug: brandiz-io-results-api
- baseURL: https://www.brandiz.io/api/v1
  baseurl_source: declared
  description: The Settings API from Brandiz.io, for settings.
  name: Brandiz.io Settings API
  slug: brandiz-io-settings-api
- baseURL: https://www.brandiz.io/api/v1
  baseurl_source: declared
  description: The Working API from Brandiz.io, for working.
  name: Brandiz.io Working API
  slug: brandiz-io-working-api
artifact_total: 30
common:
- group: agent
  href: https://artifacts.apis.io/brandiz-io/agentic-access/brandiz-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/brandiz-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/brandiz-io/rate-limits/brandiz-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/brandiz-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/brandiz-io/plans/brandiz-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brandiz-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/brandiz-io/rules/brandiz-io-rules.yml
  title: ''
  type: Spectral
  url: rules/brandiz-io-rules.yml
- group: design
  href: https://artifacts.apis.io/brandiz-io/json-ld/brandiz-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/brandiz-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/brandiz-io/vocabulary/brandiz-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/brandiz-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/brandiz-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/brandiz-io/data-model/brandiz-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/brandiz-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/brandiz-io/cli/brandiz-io-cli.yml
  title: ''
  type: CLI
  url: cli/brandiz-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/brandiz-io/changelog/brandiz-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/brandiz-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/brandiz-io/conventions/brandiz-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/brandiz-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/brandiz-io/authentication/brandiz-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brandiz-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/brandiz-io/scopes/brandiz-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/brandiz-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/brandiz-io/lifecycle/brandiz-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/brandiz-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/brandiz-io/errors/brandiz-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/brandiz-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/brandiz-io/errors/brandiz-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/brandiz-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/brandiz-io/conformance/brandiz-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brandiz-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/brandiz-io/llms/brandiz-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brandiz-io-llms.txt
- group: build
  href: https://artifacts.apis.io/brandiz-io/mcp/brandiz-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/brandiz-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/brandiz-io/mcp/brandiz-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/brandiz-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/brandiz-io/well-known/brandiz-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brandiz-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/brandiz-io/hosts/brandiz-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/brandiz-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/brandiz-io/integrations/brandiz-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/brandiz-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/brandiz-io/vendors/brandiz-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/brandiz-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/brandiz-io/packages/brandiz-io-packages.yml
  title: ''
  type: SDKs
  url: packages/brandiz-io-packages.yml
- group: build
  href: https://artifacts.apis.io/brandiz-io/packages/brandiz-io-packages.yml
  title: ''
  type: Packages
  url: packages/brandiz-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/brandiz-io/security/brandiz-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brandiz-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.brandiz.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.brandiz.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.brandiz.io/agents
- group: docs
  title: ''
  type: APIReference
  url: https://www.brandiz.io/api/v1/openapi.json
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.brandiz.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.brandiz.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.brandiz.io/signup
- group: start
  title: ''
  type: Login
  url: https://www.brandiz.io/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brandiz.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.brandiz.io/terms
- group: company
  title: ''
  type: Newsroom
  url: https://www.brandiz.io/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/brandizio
- group: other
  title: ''
  type: Subprocessors
  url: https://www.brandiz.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.brandiz.io/privacy
created: '2026-12-24'
description: 'Brandiz.io is an AI content studio for businesses: paste a website and it reads the brand, then plans, writes, designs and films on-brand posts, posters and reels, checks every claim against confirmed facts, and schedules them on Instagram, Facebook, LinkedIn, TikTok, YouTube, X, Threads and Pinterest. Its REST API, CLI (npx brandiz), n8n node and remote MCP connector let agents and client portals read the business, have the studio design content, post the owner''s own media, schedule posts and take approvals. The MCP registry lists it as Brandiz.io studio.'
image: https://www.brandiz.io/og/home.jpg?v=1v2uqbn
json_schemas:
- name: Channel
  property_count: 5
  slug: brandiz-io-channel
- name: Media
  property_count: 4
  slug: brandiz-io-media
- name: Post
  property_count: 13
  slug: brandiz-io-post
- name: StudioPost
  property_count: 8
  slug: brandiz-io-studio-post
jsonld:
- class_count: 6
  name: Brandiz Io Context
  property_count: 24
  slug: brandiz-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.brandiz.io over streamable HTTP requiring OAuth; 19 tools listed.
  name: Brandiz.io studio MCP connector
  slug: brandiz-io-studio-mcp-connector
modified: '2026-12-24'
name: Brandiz.io
nav: Providers
network: true
overview: 'Brandiz.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Business API, Calendar API, Channels API, and 10 more. Tagged areas include Company, Social Media, Content Creation, Marketing, and Artificial Intelligence.


  The Brandiz.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Brandiz.io''s developer surface includes CLI, changelog, authentication, documentation, API reference, pricing, signup flow, and 34 more developer resources.'
plans:
- name: Brandiz.io Plans Pricing
  plan_count: 7
  slug: brandiz-io-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: Brandiz.io Rate Limits
  slug: brandiz-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Brandiz.io API Rules
  rule_count: 51
  severity_counts:
    error: 41
    hint: 0
    info: 5
    warn: 5
  slug: brandiz-io-rules
scopes:
- name: Brandiz.io Scopes
  scope_count: 1
  slug: brandiz-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 62.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.83
      facet: regulatory
      mean: 15.1
      score: 34.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.51
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 76.2
    developer_ergonomics: 60.5
    discoverability: 76.7
    operational_transparency: 38.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Brandiz.io Authentication
  slug: brandiz-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Brandiz.io Domain Security
  slug: brandiz-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 4
skills:
- name: ask-team-for-a-post
  slug: brandiz-io-ask-team-for-a-post
  url: https://artifacts.apis.io/brandiz-io/skills/brandiz-io-ask-team-for-a-post.md
- name: client-portal-approval
  slug: brandiz-io-client-portal-approval
  url: https://artifacts.apis.io/brandiz-io/skills/brandiz-io-client-portal-approval.md
- name: design-and-schedule-a-poster
  slug: brandiz-io-design-and-schedule-a-poster
  url: https://artifacts.apis.io/brandiz-io/skills/brandiz-io-design-and-schedule-a-poster.md
- name: post-own-media
  slug: brandiz-io-post-own-media
  url: https://artifacts.apis.io/brandiz-io/skills/brandiz-io-post-own-media.md
slug: brandiz-io
tags:
- Company
- Social Media
- Content Creation
- Marketing
- Artificial Intelligence
- Scheduling
- MCP
- Agents
website: https://www.brandiz.io/
---
