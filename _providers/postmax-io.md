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
    error_semantics: documented
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 61.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 1
  name: PostMax Agentic Access
  operation_count: 22
  slug: postmax-io-agentic-access
  summary_line: 22 operations · 11 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: 'Hosted remote Model Context Protocol server that lets ChatGPT, Claude, Gemini, Copilot, Cursor and other assistants find videos, make and edit clips, deliver preview and download links, prepare draft '
  name: PostMax MCP Server
  slug: postmax-mcp-server
- baseURL: https://postmax.io/api/v1
  baseurl_source: declared
  description: The Automations API from PostMax, for automations.
  name: PostMax Automations API
  slug: postmax-io-automations-api
- baseURL: https://postmax.io/api/v1
  baseurl_source: declared
  description: The Clipping jobs API from PostMax, for clipping jobs.
  name: PostMax Clipping jobs API
  slug: postmax-io-clipping-jobs-api
- baseURL: https://postmax.io/api/v1
  baseurl_source: declared
  description: The Clips and media API from PostMax, for clips and media.
  name: PostMax Clips and media API
  slug: postmax-io-clips-and-media-api
- baseURL: https://postmax.io/api/v1
  baseurl_source: declared
  description: The Posts API from PostMax, for posts.
  name: PostMax Posts API
  slug: postmax-io-posts-api
- baseURL: https://postmax.io/api/v1
  baseurl_source: declared
  description: The Webhooks API from PostMax, for webhooks.
  name: PostMax Webhooks API
  slug: postmax-io-webhooks-api
- baseURL: https://postmax.io/api/v1
  baseurl_source: declared
  description: The Workspace API from PostMax, for workspace.
  name: PostMax Workspace API
  slug: postmax-io-workspace-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/postmax-io/mcp/postmax-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/postmax-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/postmax-io/agentic-access/postmax-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/postmax-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/postmax-io/rate-limits/postmax-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/postmax-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/postmax-io/plans/postmax-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postmax-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/postmax-io/rules/postmax-io-rules.yml
  title: ''
  type: Spectral
  url: rules/postmax-io-rules.yml
- group: design
  href: https://artifacts.apis.io/postmax-io/json-ld/postmax-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/postmax-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/postmax-io/vocabulary/postmax-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/postmax-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/postmax-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/postmax-io/data-model/postmax-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/postmax-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/postmax-io/conventions/postmax-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/postmax-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/postmax-io/conventions/postmax-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/postmax-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/postmax-io/scopes/postmax-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/postmax-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/postmax-io/lifecycle/postmax-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/postmax-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/postmax-io/errors/postmax-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/postmax-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/postmax-io/errors/postmax-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/postmax-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/postmax-io/conformance/postmax-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postmax-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/postmax-io/llms/postmax-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postmax-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/postmax-io/well-known/postmax-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postmax-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/postmax-io/hosts/postmax-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/postmax-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/postmax-io/integrations/postmax-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/postmax-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/postmax-io/vendors/postmax-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/postmax-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/postmax-io/authentication/postmax-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/postmax-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/postmax-io/security/postmax-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/postmax-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/postmax-io/security/postmax-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postmax-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postmax.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://postmax.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://postmax.io/guides
- group: docs
  title: ''
  type: APIReference
  url: https://postmax.io/developers/api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://postmax.io/developers/api
- group: start
  title: ''
  type: SignUp
  url: https://postmax.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://postmax.io/sign-in
- group: commercial
  title: ''
  type: Pricing
  url: https://postmax.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postmax.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postmax.io/terms
- group: auth
  title: ''
  type: Security
  url: https://postmax.io/security
- group: operate
  title: ''
  type: Support
  url: https://postmax.io/contact
- group: company
  title: ''
  type: About
  url: https://postmax.io/about
- group: company
  title: ''
  type: BlogRSS
  url: https://postmax.io/guides/feed.xml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://postmax.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://postmax.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://postmax.io/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://postmax.io/pricing
created: '2026-12-25'
description: PostMax is an AI content agent that turns long videos into ranked, captioned short clips, drafts a version of each post for every platform, and schedules what a person approves on one calendar for YouTube, TikTok, Instagram, Facebook, LinkedIn, X and Threads. Developers drive it through the PostMax REST API (developer keys, bearer auth, Idempotency-Key on writes, signed webhooks) and AI assistants connect through a hosted remote MCP server with OAuth; every paid job and every post waits for human approval in PostMax.
image: https://postmax.io/favicon.ico
jsonld:
- class_count: 1
  name: Postmax Io Context
  property_count: 1
  slug: postmax-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at postmax.io over streamable HTTP requiring OAuth.
  name: PostMax
  slug: postmax
modified: '2026-12-25'
name: PostMax
nav: Providers
network: true
overview: 'PostMax publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Automations API, Clipping jobs API, Clips and media API, and 4 more. Tagged areas include Company, Video, Clipping, Social Media, and Scheduling.


  The PostMax catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PostMax''s developer surface includes authentication, documentation, API reference, getting-started guide, signup flow, pricing, support, and 35 more developer resources.'
plans:
- name: PostMax Plans Pricing
  plan_count: 3
  slug: postmax-io-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 8
  name: PostMax Rate Limits
  slug: postmax-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: PostMax API Rules
  rule_count: 55
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 3
  slug: postmax-io-rules
scopes:
- name: PostMax Scopes
  scope_count: 9
  slug: postmax-io-scopes
  summary_line: 9 scopes
score:
  band: strong
  composite: 58.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.42
      facet: regulatory
      mean: 15.1
      score: 51.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.61
  coverage:
    artifact_dirs: 25
    catalog_earned: 71.8
    catalog_earned_first_party: 24.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 61.7
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 38.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 51.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PostMax Authentication
  slug: postmax-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: PostMax Domain Security
  slug: postmax-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PostMax Vulnerability Disclosure
  slug: postmax-io-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: postmax-clip-a-video
  slug: postmax-io-clip-a-video
  url: https://artifacts.apis.io/postmax-io/skills/postmax-io-clip-a-video.md
- name: postmax-operation-webhooks
  slug: postmax-io-operation-webhooks
  url: https://artifacts.apis.io/postmax-io/skills/postmax-io-operation-webhooks.md
- name: postmax-prepare-draft-posts
  slug: postmax-io-prepare-draft-posts
  url: https://artifacts.apis.io/postmax-io/skills/postmax-io-prepare-draft-posts.md
slug: postmax-io
tags:
- Company
- Video
- Clipping
- Social Media
- Scheduling
- Content Repurposing
- Artificial Intelligence
- MCP
website: https://postmax.io/
---
