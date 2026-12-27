---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    idempotency: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP, JSON-RPC 2.0, stateless) that lets AI assistants use LFcarry game analytics and guides, Apex Legends player stats, team finding, pro player profi
  name: LFcarry MCP Server
  slug: lfcarry-mcp-server
artifact_total: 9
common:
- group: build
  href: https://artifacts.apis.io/lfcarry/integrations/lfcarry-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/lfcarry-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/lfcarry/rate-limits/lfcarry-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lfcarry-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/lfcarry/conventions/lfcarry-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lfcarry-conventions.yml
- group: auth
  href: https://artifacts.apis.io/lfcarry/authentication/lfcarry-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lfcarry-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lfcarry/scopes/lfcarry-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lfcarry-scopes.yml
- group: operate
  href: https://artifacts.apis.io/lfcarry/lifecycle/lfcarry-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/lfcarry-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lfcarry/lifecycle/lfcarry-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lfcarry-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lfcarry/errors/lfcarry-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/lfcarry-error-codes.yml
- group: design
  href: https://artifacts.apis.io/lfcarry/conformance/lfcarry-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lfcarry-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lfcarry/llms/lfcarry-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lfcarry-llms.txt
- group: build
  href: https://artifacts.apis.io/lfcarry/mcp/lfcarry-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/lfcarry-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/lfcarry/mcp/lfcarry-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lfcarry-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lfcarry/well-known/lfcarry-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lfcarry-well-known.yml
- group: other
  href: https://artifacts.apis.io/lfcarry/hosts/lfcarry-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lfcarry-hosts.yml
- group: other
  href: https://artifacts.apis.io/lfcarry/vendors/lfcarry-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lfcarry-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lfcarry.com/
- group: auth
  href: https://artifacts.apis.io/lfcarry/security/lfcarry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lfcarry-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lfcarry.com/
- group: company
  title: ''
  type: Blog
  url: https://lfcarry.com/guides
- group: operate
  title: ''
  type: Support
  url: https://lfcarry.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lfcarry.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lfcarry.com/privacy-policy
- group: agent
  title: ''
  type: LLMs
  url: https://lfcarry.com/llms.txt
created: '2026-12-23'
description: LFCarry is an online marketplace for video game boosting, carries and coaching, operated since 2016 by Legionfarm Inc. (Y Combinator W20), headquartered in Wilmington, Delaware. Vetted professional players complete raids, dungeons, ranked and PvP climbs, gear farming and power leveling for titles such as Destiny 2, World of Warcraft, Call of Duty and GTA, in self-play or piloted modes. The site also publishes game guides. No public developer API is advertised.
examples:
- key_count: 16
  name: LFCarry Mcp Server Descriptor
  slug: lfcarry-mcp-server-descriptor
- key_count: 3
  name: LFCarry Mcp Tools List
  slug: lfcarry-mcp-tools-list
image: https://lfcarry.com/Images/brand/lfcarry-og-1200x630.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at lfcarry.com requiring OAuth; 18 tools listed.
  name: LFcarry MCP Server
  slug: lfcarry-mcp-server
modified: '2026-12-23'
name: LFCarry
nav: Providers
network: true
overview: 'LFCarry is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Game Boosting, Coaching, and Marketplace.


  LFCarry''s developer surface includes authentication, documentation, engineering blog, support, and 19 more developer resources.'
plans:
- name: LFCarry Plans Pricing
  plan_count: 0
  slug: lfcarry-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 9
  name: LFCarry Rate Limits
  slug: lfcarry-rate-limits
scopes:
- name: LFCarry Scopes
  scope_count: 3
  slug: lfcarry-scopes
  summary_line: 3 scopes
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 23.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.41
  coverage:
    artifact_dirs: 19
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 35.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: LFCarry Authentication
  slug: lfcarry-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: LFCarry Domain Security
  slug: lfcarry-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lfcarry
tags:
- Company
- Gaming
- Game Boosting
- Coaching
- Marketplace
- Esports
- Y Combinator
website: https://lfcarry.com/
---
