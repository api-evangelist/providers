---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    dynamic_client_registration: false
    error_semantics: false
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
  score: 19.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP (Streamable HTTP, JSON-RPC 2.0) gateway that lets external agents and automations preview targeting and leads, create and launch campaigns and drafts, manage products, personas, lists and A
  name: RocketSDR MCP Server
  slug: rocketsdr-mcp
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/rocketsdr/rate-limits/rocketsdr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rocketsdr-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/rocketsdr/conventions/rocketsdr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rocketsdr-conventions.yml
- group: auth
  href: https://artifacts.apis.io/rocketsdr/authentication/rocketsdr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rocketsdr-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rocketsdr/scopes/rocketsdr-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/rocketsdr-scopes.yml
- group: agent
  href: https://artifacts.apis.io/rocketsdr/well-known/rocketsdr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rocketsdr-well-known.yml
- group: other
  href: https://artifacts.apis.io/rocketsdr/hosts/rocketsdr-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rocketsdr-hosts.yml
- group: build
  href: https://artifacts.apis.io/rocketsdr/integrations/rocketsdr-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/rocketsdr-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rocketsdr/vendors/rocketsdr-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rocketsdr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rocketsdr/security/rocketsdr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rocketsdr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rocketsdr.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.rocketsdr.ai/docs/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://www.rocketsdr.ai/docs/mcp/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.rocketsdr.ai/docs/mcp
- group: company
  title: ''
  type: Blog
  url: https://www.rocketsdr.ai/blog
- group: start
  title: ''
  type: Login
  url: https://www.rocketsdr.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rocketsdr.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rocketsdr.ai/privacy
- group: build
  title: ''
  type: Integrations
  url: https://www.rocketsdr.ai/platform/integrations
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.rocketsdr.ai/privacy
created: '2026-12-23'
description: RocketSDR (operated by Snazzy, Inc., doing business as RocketSDR; backed by Y Combinator) is an AI sales-development platform that deploys AI SDR agents to find B2B prospects from signals, run multichannel outbound campaigns over email and social, handle replies and book meetings. Developers and AI agents reach it through a remote Model Context Protocol (MCP) gateway that exposes targeting, campaign, list, inbox, ABM and analytics tools, authenticated with OAuth or an API key.
image: https://www.rocketsdr.ai/opengraph-image?ea8d162e3a0fc896
layout: provider
mcp_servers:
- description: Remote MCP server at api.rocketsdr.ai over streamable HTTP requiring OAuth; 63 tools listed.
  name: RocketSDR MCP server
  slug: rocketsdr-campaign-mcp
modified: '2026-12-23'
name: RocketSDR
nav: Providers
network: true
overview: 'RocketSDR is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales, Sales Development, Outbound, and Lead Generation.


  RocketSDR''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, and 14 more developer resources.'
plans:
- name: RocketSDR Plans Pricing
  plan_count: 0
  slug: rocketsdr-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 3
  name: RocketSDR Rate Limits
  slug: rocketsdr-rate-limits
scopes:
- name: RocketSDR Scopes
  scope_count: 1
  slug: rocketsdr-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    base: 24.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.42
  coverage:
    artifact_dirs: 13
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 68.3
    operational_transparency: 28.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: RocketSDR Authentication
  slug: rocketsdr-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: RocketSDR Domain Security
  slug: rocketsdr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rocketsdr
tags:
- Company
- Sales
- Sales Development
- Outbound
- Lead Generation
- AI Agents
- MCP
- Email Outreach
website: https://www.rocketsdr.ai/
---
