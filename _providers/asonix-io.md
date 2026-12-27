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
  - security
  trial: false
  try_now: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server (streamable HTTP) that gives AI agents Asonix''s App Store data and workspace actions: keyword research and evaluation, rank, rating, chart and visibility history, '
  name: Asonix MCP Server
  slug: asonix-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/asonix-io/plans/asonix-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/asonix-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/asonix-io/changelog/asonix-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/asonix-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/asonix-io/conventions/asonix-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/asonix-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/asonix-io/authentication/asonix-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/asonix-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/asonix-io/scopes/asonix-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/asonix-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/asonix-io/conformance/asonix-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/asonix-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/asonix-io/llms/asonix-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/asonix-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/asonix-io/well-known/asonix-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/asonix-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/asonix-io/hosts/asonix-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/asonix-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/asonix-io/integrations/asonix-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/asonix-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/asonix-io/vendors/asonix-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/asonix-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/asonix-io/security/asonix-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asonix-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://asonix.io/
- group: docs
  title: ''
  type: Documentation
  url: https://asonix.io/mcp/tools
- group: start
  title: ''
  type: GettingStarted
  url: https://asonix.io/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://asonix.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://asonix.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://asonix.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://asonix.io/terms
- group: company
  title: ''
  type: About
  url: https://asonix.io/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://asonix.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://asonix.io/api/mcp
  - status: 401
    url: https://api.asonix.io/mcp
  - status: 200
    url: https://asonix.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Asonix is a web-based App Store Optimization (ASO) tool for iOS developers and app teams, run by Optimistic Invent, LLC. It researches App Store keywords (popularity, difficulty, relevancy), tracks keyword rankings and charts, estimates downloads and revenue, shows competitors' Apple Search Ads and Meta ads, and checks whether ChatGPT recommends an app. Its programmatic surface is a remote, OAuth-protected MCP server at api.asonix.io/mcp that gives Claude, ChatGPT, Codex, Cursor and other MCP clients this data; there is no separate REST API. It covers the Apple App Store only, not Google Play.
image: https://asonix.io/opengraph-image.png?34e1a9ea857c6b8a
layout: provider
mcp_servers:
- description: Remote MCP server at api.asonix.io over streamable HTTP requiring OAuth; 33 tools listed.
  name: Asonix MCP server
  slug: io-asonix-asonix
modified: '2026-12-24'
name: Asonix
nav: Providers
network: true
overview: 'Asonix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, App Store Optimization, ASO, Keyword Research, and Mobile App.


  Asonix''s developer surface includes changelog, authentication, documentation, getting-started guide, pricing, engineering blog, and 15 more developer resources.'
plans:
- name: Asonix Plans Pricing
  plan_count: 2
  slug: asonix-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Asonix Rate Limits
  slug: asonix-io-rate-limits
scopes:
- name: Asonix Scopes
  scope_count: 1
  slug: asonix-io-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    base: 27.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.7
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 14.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Asonix Authentication
  slug: asonix-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Asonix Domain Security
  slug: asonix-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: asonix-io
tags:
- Company
- App Store Optimization
- ASO
- Keyword Research
- Mobile App
- Apple App Store
- MCP
- Marketing
- Advertising Intelligence
website: https://asonix.io/
---
