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
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 78
  human_in_the_loop: 14
  name: Percia Agentic Access
  operation_count: 145
  slug: percia-ai-agentic-access
  summary_line: 145 operations · 78 acting · 14 human-in-the-loop
api_count: 1
apis:
- baseURL: https://playground.percia.ai/api
  baseurl_source: declared
  description: JSON HTTP API to create and manage camera watches, agents, sites, cameras, alert destinations, REST hooks, events with keyframe evidence, usage and billing. Auth by Bearer API key (pk_live_) with scop
  name: Percia API
  slug: percia-api
- description: 'Remote MCP servers for agents: /mcp (code-mode search and execute over the whole API), /mcp/directory, /mcp/chatgpt and an unauthenticated docs server at /mcp/docs.'
  name: Percia MCP Server
  slug: percia-mcp
artifact_total: 25
common:
- group: design
  href: https://artifacts.apis.io/percia-ai/conventions/percia-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/percia-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/percia-ai/conventions/percia-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/percia-ai-conventions.yml
- group: agent
  href: https://artifacts.apis.io/percia-ai/agentic-access/percia-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/percia-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/percia-ai/rate-limits/percia-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/percia-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/percia-ai/plans/percia-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/percia-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/percia-ai/rules/percia-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/percia-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/percia-ai/json-ld/percia-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/percia-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/percia-ai/vocabulary/percia-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/percia-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/percia-ai/data-model/percia-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/percia-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/percia-ai/cli/percia-ai-cli.yml
  title: ''
  type: CLI
  url: cli/percia-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/percia-ai/changelog/percia-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/percia-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/percia-ai/errors/percia-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/percia-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/percia-ai/conformance/percia-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/percia-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/percia-ai/llms/percia-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/percia-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/percia-ai/mcp/percia-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/percia-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/percia-ai/mcp/percia-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/percia-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/percia-ai/well-known/percia-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/percia-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/percia-ai/hosts/percia-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/percia-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/percia-ai/vendors/percia-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/percia-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/percia-ai/packages/percia-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/percia-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/percia-ai/packages/percia-ai-packages.yml
  title: ''
  type: Packages
  url: packages/percia-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.percia.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://www.percia.ai/support
- group: auth
  href: https://artifacts.apis.io/percia-ai/scopes/percia-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/percia-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/percia-ai/authentication/percia-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/percia-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/percia-ai/security/percia-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/percia-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.percia.ai
- group: docs
  title: ''
  type: Documentation
  url: https://playground.percia.ai/coding-agents
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.percia.ai/developers/agent-eyes
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/velvee-ai/percia-sdks
- group: start
  title: ''
  type: Login
  url: https://playground.percia.ai/signin
- group: commercial
  title: ''
  type: Pricing
  url: https://playground.percia.ai/docs/pricing.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.percia.ai/privacy/
- group: build
  title: ''
  type: Postman
  url: https://github.com/velvee-ai/percia-sdks/tree/main/postman
created: '2026-11-27'
description: Percia watches a camera or video URL for a plain-language goal and notifies you by signed webhook, email, Slack, Discord, Telegram, Home Assistant, IFTTT, Microsoft Teams, PagerDuty, SMS or WhatsApp each time the goal becomes true. Developers create watches, deploy versioned vision agents, share site memory and read decisions and evidence over a JSON HTTP API, MCP servers and TypeScript/Python SDKs.
image: https://www.percia.ai/og-image.png
json_schemas:
- name: AgentConfig
  property_count: 4
  slug: percia-ai-agent-config
- name: Agent
  property_count: 9
  slug: percia-ai-agent
- name: Camera
  property_count: 9
  slug: percia-ai-camera
- name: Connection
  property_count: 10
  slug: percia-ai-connection
- name: HookCreated
  property_count: 9
  slug: percia-ai-hook-created
- name: Watch
  property_count: 27
  slug: percia-ai-watch
jsonld:
- class_count: 20
  name: Percia Ai Context
  property_count: 114
  slug: percia-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at playground.percia.ai requiring OAuth; 8 tools listed.
  name: Percia MCP servers
  slug: percia-mcp-servers
modified: '2026-11-27'
name: Percia
nav: Providers
network: true
overview: 'Percia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Company, Computer Vision, Camera, Video Monitoring, and AI Agents.


  The Percia catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Percia''s developer surface includes CLI, changelog, support, authentication, documentation, pricing, and 28 more developer resources.'
plans:
- name: Percia Plans Pricing
  plan_count: 2
  slug: percia-ai-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 2
  name: Percia Rate Limits
  slug: percia-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Percia API Rules
  rule_count: 58
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 7
  slug: percia-ai-rules
scopes:
- name: Percia Scopes
  scope_count: 12
  slug: percia-ai-scopes
  summary_line: 12 scopes · authorizationCode
score:
  band: strong
  composite: 64.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 57.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.27
  coverage:
    artifact_dirs: 27
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 71.4
    developer_ergonomics: 67.4
    discoverability: 75.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
security:
- kind: authentication
  name: Percia Authentication
  slug: percia-ai-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Percia Domain Security
  slug: percia-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 8
skills:
- name: percia-ai-percia-build-agent
  slug: percia-ai-percia-build-agent
  url: https://artifacts.apis.io/percia-ai/skills/percia-ai-percia-build-agent.md
- name: percia-ai-percia-connect-camera
  slug: percia-ai-percia-connect-camera
  url: https://artifacts.apis.io/percia-ai/skills/percia-ai-percia-connect-camera.md
- name: percia-ai-percia-connect-tool
  slug: percia-ai-percia-connect-tool
  url: https://artifacts.apis.io/percia-ai/skills/percia-ai-percia-connect-tool.md
- name: percia-ai-percia-create-watch
  slug: percia-ai-percia-create-watch
  url: https://artifacts.apis.io/percia-ai/skills/percia-ai-percia-create-watch.md
- name: percia-debug-delivery
  slug: percia-ai-percia-debug-delivery
  url: https://artifacts.apis.io/percia-ai/skills/percia-ai-percia-debug-delivery.md
- name: percia-review-events
  slug: percia-ai-percia-review-events
  url: https://artifacts.apis.io/percia-ai/skills/percia-ai-percia-review-events.md
- name: percia-ai-percia-setup-webhook
  slug: percia-ai-percia-setup-webhook
  url: https://artifacts.apis.io/percia-ai/skills/percia-ai-percia-setup-webhook.md
- name: percia
  slug: percia-ai-percia
  url: https://artifacts.apis.io/percia-ai/skills/percia-ai-percia.md
slug: percia-ai
tags:
- Company
- Computer Vision
- Camera
- Video Monitoring
- AI Agents
- Webhook
- MCP
website: https://www.percia.ai
---
