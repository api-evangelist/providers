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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 40.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 2
  name: Gildara Agentic Access
  operation_count: 9
  slug: gildara-io-agentic-access
  summary_line: 9 operations · 5 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP) exposing the Gildara prompt vault to MCP clients such as Claude, with OAuth 2.0 dynamic client registration or an API key passed per tool call; a
  name: Gildara MCP Server
  slug: gildara-mcp-server
- baseURL: https://gildara.io/api/v1
  baseurl_source: declared
  description: The Briefs API from Gildara, for briefs.
  name: Gildara Briefs API
  slug: gildara-io-briefs-api
- baseURL: https://gildara.io/api/v1
  baseurl_source: declared
  description: The Prompts API from Gildara, for prompts.
  name: Gildara Prompts API
  slug: gildara-io-prompts-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/gildara-io/agentic-access/gildara-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gildara-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/gildara-io/rate-limits/gildara-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gildara-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gildara-io/plans/gildara-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gildara-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gildara-io/rules/gildara-io-rules.yml
  title: ''
  type: Spectral
  url: rules/gildara-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/gildara-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gildara-io/conventions/gildara-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gildara-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/gildara-io/authentication/gildara-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gildara-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gildara-io/scopes/gildara-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gildara-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/gildara-io/lifecycle/gildara-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gildara-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gildara-io/conformance/gildara-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gildara-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/gildara-io/overlays/gildara-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gildara-io-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/gildara-io/mcp/gildara-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/gildara-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/gildara-io/mcp/gildara-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gildara-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/gildara-io/well-known/gildara-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gildara-io-security.txt
- group: agent
  href: https://artifacts.apis.io/gildara-io/well-known/gildara-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gildara-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/gildara-io/hosts/gildara-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gildara-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/gildara-io/integrations/gildara-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/gildara-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gildara-io/vendors/gildara-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/gildara-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/gildara-io/packages/gildara-io-packages.yml
  title: ''
  type: SDKs
  url: packages/gildara-io-packages.yml
- group: build
  href: https://artifacts.apis.io/gildara-io/packages/gildara-io-packages.yml
  title: ''
  type: Packages
  url: packages/gildara-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://gildara.io/security
- group: auth
  href: https://artifacts.apis.io/gildara-io/security/gildara-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gildara-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gildara-io/security/gildara-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gildara-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gildara-io/security/gildara-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gildara-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gildara.io/
- group: docs
  title: ''
  type: Documentation
  url: https://gildara.io/api/v1/discover
- group: commercial
  title: ''
  type: Pricing
  url: https://gildara.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://gildara.io/blog
- group: start
  title: ''
  type: Login
  url: https://gildara.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gildara.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gildara.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://gildara.io/contact
- group: company
  title: ''
  type: About
  url: https://gildara.io/about
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gildara-io
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/gildara_io
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Gildara_io
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://gildara.io/data-delete
- group: other
  title: ''
  type: DataResidency
  url: https://gildara.io/privacy
created: '2026-12-25'
description: Gildara is a prompt vault and operating contract platform for people who run AI agents in production. Agents can self-provision an account and API key with a single call, then store, version and resolve structured prompts (role, tools, stop conditions, output schemas), run them through AI with JSON-schema output auto-repair, and dispatch frozen instruction packets (briefs) to named agents. It is reachable through a REST API, a remote MCP server with OAuth, a local stdio MCP package on npm, a Telegram bot and a Chrome extension.
image: https://gildara.io/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at gildara.io over streamable HTTP requiring OAuth; 11 tools listed.
  name: Gildara
  slug: gildara
modified: '2026-12-25'
name: Gildara
nav: Providers
network: true
overview: 'Gildara publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Briefs API, Prompts API, and 1 more. Tagged areas include Company, Prompt Management, AI Agents, MCP, and Prompt Engineering.


  The Gildara catalog on APIs.io includes 1 Spectral governance ruleset.


  Gildara''s developer surface includes authentication, documentation, pricing, engineering blog, support, YouTube channel, and 32 more developer resources.'
plans:
- name: Gildara Plans Pricing
  plan_count: 4
  slug: gildara-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 8
  name: Gildara Rate Limits
  slug: gildara-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Gildara API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: gildara-io-rules
scopes:
- name: Gildara Scopes
  scope_count: 13
  slug: gildara-io-scopes
  summary_line: 13 scopes
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.57
      facet: regulatory
      mean: 15.1
      score: 52.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.69
  coverage:
    artifact_dirs: 21
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 45.2
    developer_ergonomics: 36.6
    discoverability: 78.3
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 52.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Gildara Authentication
  slug: gildara-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Gildara Domain Security
  slug: gildara-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Gildara Vulnerability Disclosure
  slug: gildara-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Gildara Trust Center
  slug: gildara-io-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: dispatch-a-brief
  slug: gildara-io-dispatch-a-brief
  url: https://artifacts.apis.io/gildara-io/skills/gildara-io-dispatch-a-brief.md
- name: store-and-retrieve-prompts
  slug: gildara-io-store-and-retrieve-prompts
  url: https://artifacts.apis.io/gildara-io/skills/gildara-io-store-and-retrieve-prompts.md
slug: gildara-io
tags:
- Company
- Prompt Management
- AI Agents
- MCP
- Prompt Engineering
- Agent Infrastructure
- LLM Operations
website: https://gildara.io/
---
