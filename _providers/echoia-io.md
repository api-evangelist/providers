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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 51.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://app.echoia.io/api/v1
  baseurl_source: declared
  description: 'REST API over one Echoia workspace: list connected social accounts, list and create posts (draft, scheduled or immediate publish across connected platforms), read daily post stats per platform, and li'
  name: Echoia Public API
  slug: echoia-public-api
- description: 'Stateless remote Model Context Protocol server over Streamable HTTP that gives an AI client tools scoped to one Echoia workspace: list accounts, posts and comments, read post stats, create, edit and d'
  name: Echoia MCP Server
  slug: echoia-mcp-server
artifact_total: 21
common:
- group: operate
  href: https://artifacts.apis.io/echoia-io/rate-limits/echoia-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/echoia-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/echoia-io/plans/echoia-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/echoia-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/echoia-io/rules/echoia-io-rules.yml
  title: ''
  type: Spectral
  url: rules/echoia-io-rules.yml
- group: design
  href: https://artifacts.apis.io/echoia-io/json-ld/echoia-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/echoia-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/echoia-io/vocabulary/echoia-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/echoia-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/echoia-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/echoia-io/data-model/echoia-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/echoia-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/echoia-io/cli/echoia-io-cli.yml
  title: ''
  type: CLI
  url: cli/echoia-io-cli.yml
- group: design
  href: https://artifacts.apis.io/echoia-io/conventions/echoia-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/echoia-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/echoia-io/security/echoia-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/echoia-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/echoia-io/security/echoia-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/echoia-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/echoia-io/authentication/echoia-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/echoia-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/echoia-io/scopes/echoia-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/echoia-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/echoia-io/lifecycle/echoia-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/echoia-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/echoia-io/lifecycle/echoia-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/echoia-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/echoia-io/errors/echoia-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/echoia-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/echoia-io/conformance/echoia-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/echoia-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/echoia-io/overlays/echoia-io-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/echoia-io-public-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/echoia-io/llms/echoia-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/echoia-io-llms.txt
- group: build
  href: https://artifacts.apis.io/echoia-io/mcp/echoia-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/echoia-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/echoia-io/mcp/echoia-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/echoia-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/echoia-io/well-known/echoia-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/echoia-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/echoia-io/hosts/echoia-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/echoia-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/echoia-io/integrations/echoia-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/echoia-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/echoia-io/vendors/echoia-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/echoia-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/echoia-io/packages/echoia-io-packages.yml
  title: ''
  type: SDKs
  url: packages/echoia-io-packages.yml
- group: build
  href: https://artifacts.apis.io/echoia-io/packages/echoia-io-packages.yml
  title: ''
  type: Packages
  url: packages/echoia-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/echoia-io/security/echoia-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/echoia-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/echoia-io/security/echoia-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/echoia-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.echoia.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.echoia.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.echoia.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.echoia.io/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.echoia.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.echoia.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.echoia.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.echoia.io/terms
- group: operate
  title: ''
  type: Support
  url: https://www.echoia.io/help
- group: start
  title: ''
  type: SignUp
  url: https://app.echoia.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.echoia.io/login
- group: operate
  title: ''
  type: Contact
  url: https://www.echoia.io/contact
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/laapiece/echoia-cli
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.echoia.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.echoia.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://www.echoia.io/security
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.echoia.io/privacy
created: '2026-12-24'
description: Echoia is a social media management tool for small businesses, creators and agencies, made by Echoia Inc. It schedules and publishes posts to Instagram, Facebook, YouTube, TikTok, LinkedIn, X, Threads, Bluesky, Pinterest and Google Business Profile, gathers comments and direct messages in one inbox with AI sentiment and intent tags, and reports on post performance. Developers reach one workspace through a bearer-token REST API, a Node CLI and a remote OAuth-protected MCP server, all sharing the same read, write, publish and engage scopes.
image: https://www.echoia.io/opengraph-image.png
json_schemas:
- name: GetApiV1AccountsResponse
  property_count: 1
  slug: echoia-io-get-api-v1-accounts-response
- name: GetApiV1CommentsResponse
  property_count: 11
  slug: echoia-io-get-api-v1-comments-response
- name: GetApiV1PostsIdStatsResponse
  property_count: 8
  slug: echoia-io-get-api-v1-posts-id-stats-response
- name: GetApiV1PostsResponse
  property_count: 10
  slug: echoia-io-get-api-v1-posts-response
- name: PostApiV1CommentsReplyRequest
  property_count: 4
  slug: echoia-io-post-api-v1-comments-reply-request
- name: PostApiV1PostsResponse
  property_count: 1
  slug: echoia-io-post-api-v1-posts-response
jsonld:
- class_count: 19
  name: Echoia Io Context
  property_count: 37
  slug: echoia-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.echoia.io over streamable HTTP requiring OAuth; 10 tools listed.
  name: Echoia MCP server
  slug: echoia
modified: '2026-12-25'
name: Echoia
nav: Providers
network: true
overview: 'Echoia is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Public API, and 1 more. Tagged areas include Company, Social Media, Social Media Management, Scheduling, and Publishing.


  The Echoia catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Echoia''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 39 more developer resources.'
plans:
- name: Echoia Plans Pricing
  plan_count: 6
  slug: echoia-io-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 3
  name: Echoia Rate Limits
  slug: echoia-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Echoia API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: echoia-io-rules
scopes:
- name: Echoia Scopes
  scope_count: 4
  slug: echoia-io-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 58.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.68
      facet: regulatory
      mean: 15.1
      score: 59.6
      weight: 0.15
    base: 52.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.69
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 50.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 59.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Echoia Authentication
  slug: echoia-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Echoia Domain Security
  slug: echoia-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Echoia Vulnerability Disclosure
  slug: echoia-io-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Echoia Trust Center
  slug: echoia-io-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: echoia-io-post-performance
  slug: echoia-io-post-performance
  url: https://artifacts.apis.io/echoia-io/skills/echoia-io-post-performance.md
- name: echoia-io-schedule-a-post
  slug: echoia-io-schedule-a-post
  url: https://artifacts.apis.io/echoia-io/skills/echoia-io-schedule-a-post.md
- name: echoia-io-triage-comments
  slug: echoia-io-triage-comments
  url: https://artifacts.apis.io/echoia-io/skills/echoia-io-triage-comments.md
slug: echoia-io
tags:
- Company
- Social Media
- Social Media Management
- Scheduling
- Publishing
- Comments
- Analytics
- MCP
- Agents
website: https://www.echoia.io/
---
