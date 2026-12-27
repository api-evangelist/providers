---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: PulsePost Agentic Access
  operation_count: 6
  slug: nindzia-com-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- baseURL: https://nindzia.com/api/public/v1
  baseurl_source: declared
  description: Connection check.
  name: PulsePost Account API
  slug: nindzia-com-account-api
- baseURL: https://nindzia.com/api/public/v1
  baseurl_source: declared
  description: Connected social accounts.
  name: PulsePost Channels API
  slug: nindzia-com-channels-api
- baseURL: https://nindzia.com/api/public/v1
  baseurl_source: declared
  description: Create, list and delete posts.
  name: PulsePost Posts API
  slug: nindzia-com-posts-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/nindzia-com/agentic-access/nindzia-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nindzia-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/nindzia-com/rate-limits/nindzia-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nindzia-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nindzia-com/plans/nindzia-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nindzia-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nindzia-com/rules/nindzia-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nindzia-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nindzia-com/json-ld/nindzia-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nindzia-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/nindzia-com/vocabulary/nindzia-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nindzia-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nindzia-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nindzia-com/data-model/nindzia-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nindzia-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/nindzia-com/conventions/nindzia-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nindzia-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nindzia-com/security/nindzia-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/nindzia-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nindzia-com/authentication/nindzia-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nindzia-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/nindzia-com/lifecycle/nindzia-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nindzia-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nindzia-com/errors/nindzia-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/nindzia-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/nindzia-com/errors/nindzia-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nindzia-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nindzia-com/conformance/nindzia-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nindzia-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/nindzia-com/overlays/nindzia-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nindzia-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nindzia-com/llms/nindzia-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nindzia-com-llms.txt
- group: build
  href: https://artifacts.apis.io/nindzia-com/mcp/nindzia-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/nindzia-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nindzia-com/mcp/nindzia-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nindzia-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/nindzia-com/well-known/nindzia-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nindzia-com-security.txt
- group: agent
  href: https://artifacts.apis.io/nindzia-com/well-known/nindzia-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nindzia-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nindzia-com/hosts/nindzia-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nindzia-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/nindzia-com/integrations/nindzia-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nindzia-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nindzia-com/vendors/nindzia-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nindzia-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/nindzia-com/packages/nindzia-com-packages.yml
  title: ''
  type: SDKs
  url: packages/nindzia-com-packages.yml
- group: build
  href: https://artifacts.apis.io/nindzia-com/packages/nindzia-com-packages.yml
  title: ''
  type: Packages
  url: packages/nindzia-com-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://nindzia.com/connect/claude
- group: auth
  href: https://artifacts.apis.io/nindzia-com/security/nindzia-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nindzia-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nindzia-com/security/nindzia-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nindzia-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nindzia.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://nindzia.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://nindzia.com/guides/
- group: docs
  title: ''
  type: APIReference
  url: https://nindzia.com/docs/api
- group: operate
  title: ''
  type: Support
  url: https://nindzia.com/help
- group: commercial
  title: ''
  type: Pricing
  url: https://nindzia.com/pricing
- group: start
  title: ''
  type: Login
  url: https://nindzia.com/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nindzia.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nindzia.com/privacy
created: '2026-12-24'
description: PulsePost ("PulsePost by Nindzia", nindzia.com) is a social media scheduling and publishing service for creators, small businesses and agencies, operated by Mark Koviazin trading as Lil' Surprise in Winnipeg, Manitoba, Canada. Users write a post once, tailor a version per network and publish on schedule from one calendar to channels such as X, YouTube, Bluesky, Mastodon, Telegram, Discord, Threads, Reddit and Pinterest. For developers it publishes a REST API with webhooks, an OpenAPI 3.1 description, an OAuth-protected MCP server for AI agents and an llms.txt index.
image: https://nindzia.com/og-pulsepost-v4.png
json_schemas:
- name: Channel
  property_count: 6
  slug: nindzia-com-channel
- name: CreatePost
  property_count: 5
  slug: nindzia-com-create-post
- name: CreatedPost
  property_count: 2
  slug: nindzia-com-created-post
- name: Media
  property_count: 2
  slug: nindzia-com-media
- name: Post
  property_count: 13
  slug: nindzia-com-post
jsonld:
- class_count: 7
  name: Nindzia Com Context
  property_count: 27
  slug: nindzia-com-context
layout: provider
mcp_servers:
- description: 'Hosted remote MCP server for PulsePost (operated by Lil'' Surprise). It lists connected channels and groups, reads per-platform publishing rules, creates draft, scheduled or immediate posts, lists and '
  name: PulsePost MCP Server
  slug: pulsepost-mcp-server
modified: '2026-12-24'
name: PulsePost
nav: Providers
network: true
overview: 'PulsePost publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account API, Channels API, and Posts API. Tagged areas include Company, Social Media, Scheduling, Publishing, and Content Management.


  The PulsePost catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PulsePost''s developer surface includes authentication, getting-started guide, documentation, API reference, support, pricing, and 32 more developer resources.'
plans:
- name: PulsePost Plans Pricing
  plan_count: 4
  slug: nindzia-com-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 2
  name: PulsePost Rate Limits
  slug: nindzia-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: PulsePost API Rules
  rule_count: 67
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 1
  slug: nindzia-com-rules
score:
  band: strong
  composite: 62.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.34
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 76.3
    developer_ergonomics: 62.2
    discoverability: 85.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PulsePost Authentication
  slug: nindzia-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: PulsePost Domain Security
  slug: nindzia-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PulsePost Vulnerability Disclosure
  slug: nindzia-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: manage-post-queue
  slug: nindzia-com-manage-queue
  url: https://artifacts.apis.io/nindzia-com/skills/nindzia-com-manage-queue.md
- name: schedule-social-post
  slug: nindzia-com-schedule-post
  url: https://artifacts.apis.io/nindzia-com/skills/nindzia-com-schedule-post.md
slug: nindzia-com
tags:
- Company
- Social Media
- Scheduling
- Publishing
- Content Management
- Marketing
- MCP
- Webhook
website: https://nindzia.com
---
