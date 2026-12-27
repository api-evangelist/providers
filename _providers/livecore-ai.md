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
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 44.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Levea Agentic Access
  operation_count: 1
  slug: livecore-ai-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Hosted remote (Streamable HTTP) MCP server for the Levea video editor; agents sign in with OAuth 2.1 + PKCE (dynamic client registration) or send Authorization Bearer with a Levea API key, then cut, c
  name: Levea MCP Server
  slug: levea-mcp-server
- baseURL: https://api.livecore.ai
  baseurl_source: declared
  description: The Misc API from Levea, for misc.
  name: Levea Misc API
  slug: livecore-ai-misc-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/livecore-ai/agentic-access/livecore-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/livecore-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/livecore-ai/rate-limits/livecore-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/livecore-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/livecore-ai/plans/livecore-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/livecore-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/livecore-ai/rules/livecore-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/livecore-ai-rules.yml
- group: agent
  href: https://artifacts.apis.io/livecore-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/livecore-ai/changelog/livecore-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/livecore-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/livecore-ai/conventions/livecore-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/livecore-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/livecore-ai/conventions/livecore-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/livecore-ai-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/brajendrak00068/agentic-ai-video-production/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/livecore-ai/security/livecore-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/livecore-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/livecore-ai/authentication/livecore-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/livecore-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/livecore-ai/scopes/livecore-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/livecore-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/livecore-ai/lifecycle/livecore-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/livecore-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/livecore-ai/errors/livecore-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/livecore-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/livecore-ai/errors/livecore-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/livecore-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/livecore-ai/conformance/livecore-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/livecore-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/livecore-ai/overlays/livecore-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/livecore-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/livecore-ai/llms/livecore-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/livecore-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/livecore-ai/mcp/livecore-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/livecore-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/livecore-ai/mcp/livecore-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/livecore-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/livecore-ai/well-known/livecore-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/livecore-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/livecore-ai/hosts/livecore-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/livecore-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/livecore-ai/integrations/livecore-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/livecore-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/livecore-ai/vendors/livecore-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/livecore-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/livecore-ai/packages/livecore-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/livecore-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/livecore-ai/packages/livecore-ai-packages.yml
  title: ''
  type: Packages
  url: packages/livecore-ai-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://dev.livecore.ai/
- group: auth
  href: https://artifacts.apis.io/livecore-ai/security/livecore-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/livecore-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://livecore.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.livecore.ai/llms-full.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.livecore.ai/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://livecore.ai/#pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.livecore.ai/changelog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.livecore.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.livecore.ai/privacy
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/brajendrak00068/agentic-ai-video-production
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/leveahq/
- group: other
  title: ''
  type: X
  url: https://x.com/leveaAI
created: '2026-12-24'
description: Levea (livecore.ai) is a cloud video editor built for AI agents. Claude, ChatGPT, Perplexity, Cursor, Codex and other MCP clients connect to its hosted MCP server, signing in with OAuth 2.1 and PKCE, or use a Levea API key. Agents can then cut, caption, reframe to vertical, color grade, mix audio and export video, and check rendered preview frames of their own work. A browser-based web studio is where you watch, fine-tune and export what the agent made. Levea also ships a local npm MCP server (levea-mcp-server), an OpenClaw plugin and a REST execute endpoint described in a published OpenAPI document.
image: https://www.livecore.ai/levea_logo.png
layout: provider
mcp_servers:
- description: 'Levea''s official MCP server: a hosted remote Streamable HTTP endpoint (OAuth 2.1 + PKCE with dynamic client registration, or a Levea API key as Bearer) and a local stdio npm package (levea-mcp-server)'
  name: Levea MCP Server
  slug: levea-mcp-server
modified: '2026-12-24'
name: Levea
nav: Providers
network: true
overview: 'Levea publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Misc API, and 1 more. Tagged areas include Company, Video Editing, Artificial Intelligence, AI Agents, and MCP.


  The Levea catalog on APIs.io includes 1 Spectral governance ruleset.


  Levea''s developer surface includes changelog, authentication, API reference, documentation, pricing, and 33 more developer resources.'
plans:
- name: Levea Plans Pricing
  plan_count: 4
  slug: livecore-ai-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 4
  name: Levea Rate Limits
  slug: livecore-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Levea API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: livecore-ai-rules
scopes:
- name: Levea Scopes
  scope_count: 2
  slug: livecore-ai-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.19
      facet: regulatory
      mean: 15.1
      score: 36.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.92
  coverage:
    artifact_dirs: 24
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 52.6
    developer_ergonomics: 36.6
    discoverability: 75.0
    operational_transparency: 57.1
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
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Levea Authentication
  slug: livecore-ai-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Levea Domain Security
  slug: livecore-ai-domain-security
  summary_line: TLSv1.2 · DMARC
- kind: vulnerability-disclosure
  name: Levea Vulnerability Disclosure
  slug: livecore-ai-vulnerability-disclosure
  summary_line: contact published
skill_count: 1
skills:
- name: livecore-ai-autonomous-video-edit
  slug: livecore-ai-autonomous-video-edit
  url: https://artifacts.apis.io/livecore-ai/skills/livecore-ai-autonomous-video-edit.md
slug: livecore-ai
tags:
- Company
- Video Editing
- Artificial Intelligence
- AI Agents
- MCP
- Captions
- Media
- OAuth
website: https://livecore.ai/
---
