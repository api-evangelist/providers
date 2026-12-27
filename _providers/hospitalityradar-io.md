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
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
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
  score: 32.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (streamable HTTP) that lets AI assistants such as Claude, ChatGPT and Grok search hotel projects and fresh signals without names, see the price of a project file and the account bala
  name: Hospitality Radar MCP Server
  slug: hospitality-radar-mcp-server
artifact_total: 7
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hospitalityradar.com/for/developers/
- group: agent
  href: https://artifacts.apis.io/hospitalityradar-io/mcp/hospitalityradar-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hospitalityradar-io-mcp.yml
- group: build
  href: https://artifacts.apis.io/hospitalityradar-io/integrations/hospitalityradar-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/hospitalityradar-io-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/hospitalityradar-io/rate-limits/hospitalityradar-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hospitalityradar-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hospitalityradar-io/plans/hospitalityradar-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hospitalityradar-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hospitalityradar-io/conventions/hospitalityradar-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hospitalityradar-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/hospitalityradar-io/conventions/hospitalityradar-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hospitalityradar-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/hospitalityradar-io/authentication/hospitalityradar-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hospitalityradar-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hospitalityradar-io/scopes/hospitalityradar-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hospitalityradar-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/hospitalityradar-io/llms/hospitalityradar-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hospitalityradar-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/hospitalityradar-io/well-known/hospitalityradar-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hospitalityradar-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/hospitalityradar-io/hosts/hospitalityradar-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hospitalityradar-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/hospitalityradar-io/vendors/hospitalityradar-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hospitalityradar-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hospitalityradar-io/security/hospitalityradar-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hospitalityradar-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hospitalityradar.io/
- group: docs
  title: ''
  type: Documentation
  url: https://hospitalityradar.com/ai-access
- group: commercial
  title: ''
  type: Pricing
  url: https://hospitalityradar.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://hospitalityradar.com/signin
- group: start
  title: ''
  type: Login
  url: https://hospitalityradar.com/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hospitalityradar.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hospitalityradar.com/legal/privacy
- group: company
  title: ''
  type: Blog
  url: https://hospitalityradar.com/signals/
- group: company
  title: ''
  type: BlogRSS
  url: https://hospitalityradar.com/signals/feed.xml
- group: operate
  title: ''
  type: Support
  url: https://hospitalityradar.com/demo
- group: other
  title: ''
  type: Subprocessors
  url: https://hospitalityradar.com/legal/privacy
created: '2026-12-25'
description: Hospitality Radar is a project-intelligence service from ligea GmbH (Karlsruhe, Germany) that tracks hotel projects in vision, planning and construction worldwide and shows who develops, operates, designs, builds and supplies each one, with every fact sourced and dated. It is built for hotel suppliers, interior design studios, architects, contractors, operators, developers and investors. Programmatic access is a remote MCP server at https://hospitalityradar.com/mcp (OAuth or a per-user Bearer API key, Pro and Team plans), listed in the official MCP Registry as io.hospitalityradar/radar; it lets AI assistants search projects and signals and open paid project files.
image: https://hospitalityradar.com/assets/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at hospitalityradar.com over streamable HTTP requiring OAuth.
  name: Hospitality Radar MCP Server
  slug: io-hospitalityradar-radar
modified: '2026-12-25'
name: Hospitality Radar
nav: Providers
network: true
overview: 'Hospitality Radar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hospitality, Hotels, Construction, and Market Intelligence.


  Hospitality Radar''s developer surface includes authentication, documentation, pricing, signup flow, engineering blog, support, and 19 more developer resources.'
plans:
- name: Hospitality Radar Plans Pricing
  plan_count: 5
  slug: hospitalityradar-io-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 1
  name: Hospitality Radar Rate Limits
  slug: hospitalityradar-io-rate-limits
scopes:
- name: Hospitality Radar Scopes
  scope_count: 1
  slug: hospitalityradar-io-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    base: 29.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.7
  coverage:
    artifact_dirs: 13
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 19.0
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
  name: Hospitality Radar Authentication
  slug: hospitalityradar-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Hospitality Radar Domain Security
  slug: hospitalityradar-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hospitalityradar-io
tags:
- Company
- Hospitality
- Hotels
- Construction
- Market Intelligence
- Sales Intelligence
- MCP
- AI Agents
website: https://hospitalityradar.io/
---
