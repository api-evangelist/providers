---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.9
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Country facts, World Bank indicators and live European Central Bank exchange rates (via Frankfurter) as read-only MCP tools. Keyless demo connector by Sidetrip Connect.
  name: Sidetrip Countries MCP
  slug: sidetrip-countries-mcp
- description: Live forecasts, geocoding and air quality from Open-Meteo for any place on earth as read-only MCP tools. Keyless demo connector by Sidetrip Connect.
  name: Sidetrip Weather MCP
  slug: sidetrip-weather-mcp
- description: Hacker News front page, Show/Ask HN, items with comments, users and Algolia search as read-only MCP tools. Keyless demo connector by Sidetrip Connect.
  name: Sidetrip Hacker News MCP
  slug: sidetrip-hackernews-mcp
- description: Read-only explorer for public GitHub repositories, releases, open issues, READMEs and profiles as MCP tools. Keyless demo connector by Sidetrip Connect.
  name: Sidetrip GitHub MCP
  slug: sidetrip-github-mcp
- description: 'Unofficial read-only Less Annoying CRM demo on a seeded sample account: search contacts and read contact history as MCP tools. Built by Sidetrip Connect.'
  name: Sidetrip Less Annoying CRM MCP (demo)
  slug: sidetrip-lacrm-mcp
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/sidetrip-ai/plans/sidetrip-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sidetrip-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sidetrip-ai/conventions/sidetrip-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sidetrip-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sidetrip-ai/authentication/sidetrip-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sidetrip-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sidetrip-ai/scopes/sidetrip-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sidetrip-ai-scopes.yml
- group: agent
  href: https://artifacts.apis.io/sidetrip-ai/llms/sidetrip-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sidetrip-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/sidetrip-ai/well-known/sidetrip-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sidetrip-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/sidetrip-ai/hosts/sidetrip-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sidetrip-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/sidetrip-ai/integrations/sidetrip-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sidetrip-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sidetrip-ai/vendors/sidetrip-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sidetrip-ai-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://sidetrip.ai/
- group: auth
  href: https://artifacts.apis.io/sidetrip-ai/security/sidetrip-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sidetrip-ai-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://connect.sidetrip.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://connect.sidetrip.ai/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://connect.sidetrip.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://connect.sidetrip.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://connect.sidetrip.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sidetrip-ai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://connect.sidetrip.ai/privacy
created: '2026-12-24'
description: Sidetrip (Sidetrip, LLC, Delaware; Sidetrip LLC in the SHAMS Free Zone, Sharjah, UAE) runs Sidetrip Connect, a fixed-price service that builds remote MCP (Model Context Protocol) connectors putting a SaaS or developer tool with a public API inside Claude, ChatGPT and Cursor, with ChatGPT-compatible OAuth sign-in and optional hosted upkeep. It publishes five keyless, read-only demo MCP servers in the official MCP Registry under ai.sidetrip.connect (Countries, Weather, Hacker News, GitHub and Less Annoying CRM) that wrap public third-party APIs. The sidetrip.ai site also presents Individual Consciousness Infrastructures (ICIs), an open-source framework (ici-core) for building a personal AI from your own chat history.
image: https://connect.sidetrip.ai/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at demo-countries.sidetrip.ai over streamable HTTP; 6 tools listed.
  name: Sidetrip Countries
  slug: countries
- description: Remote MCP server at demo-weather.sidetrip.ai over streamable HTTP; 5 tools listed.
  name: Sidetrip Weather
  slug: weather
- description: Remote MCP server at demo-hackernews.sidetrip.ai over streamable HTTP; 5 tools listed.
  name: Sidetrip Hacker News
  slug: hackernews
- description: Remote MCP server at demo-github.sidetrip.ai over streamable HTTP; 6 tools listed.
  name: Sidetrip GitHub
  slug: github
- description: Remote MCP server at demo-lacrm.sidetrip.ai over streamable HTTP; 2 tools listed.
  name: 'Sidetrip demo: Less Annoying CRM'
  slug: lessannoyingcrm
modified: '2026-12-24'
name: Sidetrip
nav: Providers
network: true
overview: 'Sidetrip is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, Connectors, and Integration.


  Sidetrip''s developer surface includes authentication, developer portal, documentation, pricing, and 14 more developer resources.'
plans:
- name: Sidetrip Plans Pricing
  plan_count: 3
  slug: sidetrip-ai-plans-pricing
random_paper: 35
scopes:
- name: Sidetrip Scopes
  scope_count: 1
  slug: sidetrip-ai-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    base: 24.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.83
  coverage:
    artifact_dirs: 12
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 80.0
    operational_transparency: 4.8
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
  name: Sidetrip Authentication
  slug: sidetrip-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Sidetrip Domain Security
  slug: sidetrip-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sidetrip-ai
tags:
- Company
- MCP
- AI Agents
- Connectors
- Integration
website: https://sidetrip.ai/
---
