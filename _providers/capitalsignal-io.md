---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
- description: Remote MCP server (Streamable HTTP) exposing the Capital Signal database of structured, filing-linked ASX company announcement data. llms.txt documents 20 tools including search_filings, company_event
  name: Capital Signal MCP Server
  slug: capital-signal-mcp
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/capitalsignal-io/plans/capitalsignal-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/capitalsignal-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/capitalsignal-io/conventions/capitalsignal-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/capitalsignal-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/capitalsignal-io/authentication/capitalsignal-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/capitalsignal-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/capitalsignal-io/scopes/capitalsignal-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/capitalsignal-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/capitalsignal-io/conformance/capitalsignal-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/capitalsignal-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/capitalsignal-io/llms/capitalsignal-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/capitalsignal-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/capitalsignal-io/mcp/capitalsignal-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/capitalsignal-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/capitalsignal-io/well-known/capitalsignal-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/capitalsignal-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/capitalsignal-io/hosts/capitalsignal-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/capitalsignal-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/capitalsignal-io/integrations/capitalsignal-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/capitalsignal-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/capitalsignal-io/vendors/capitalsignal-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/capitalsignal-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/capitalsignal-io/packages/capitalsignal-io-packages.yml
  title: ''
  type: SDKs
  url: packages/capitalsignal-io-packages.yml
- group: build
  href: https://artifacts.apis.io/capitalsignal-io/packages/capitalsignal-io-packages.yml
  title: ''
  type: Packages
  url: packages/capitalsignal-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://capitalsignal.io/
- group: auth
  href: https://artifacts.apis.io/capitalsignal-io/security/capitalsignal-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/capitalsignal-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://capitalsignal.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://capitalsignal.io/connect
- group: agent
  title: ''
  type: LLMsTxt
  url: https://capitalsignal.io/llms.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://capitalsignal.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/damonphilipross
- group: other
  title: ''
  type: X
  url: https://x.com/damindestress
created: '2026-12-24'
description: 'Capital Signal (capitalsignal.io) turns Australian Securities Exchange (ASX) company announcements since 2018 into structured, filing-linked data: capital raisings, guidance changes, director and insider trades, substantial holders, cash and runway from quarterly reports, M&A and takeover activity, and mining projects and drilling results, with every figure linked to its source filing. It publishes a daily ASX front page and research, and exposes the filings database through a remote MCP server (Streamable HTTP, OAuth or API key) for Claude, ChatGPT, Cursor and VS Code. Built by Damon Ross in Christchurch, New Zealand.'
image: https://capitalsignal.io/icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at capitalsignal.io over streamable HTTP requiring OAuth; 20 tools listed.
  name: Capital Signal MCP Server
  slug: capital-signal-mcp-server
modified: '2026-12-24'
name: Capital Signal
nav: Providers
network: true
overview: 'Capital Signal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Data, ASX, Stock Market, and Company Announcements.


  Capital Signal''s developer surface includes authentication, documentation, getting-started guide, and 18 more developer resources.'
plans:
- name: Capital Signal Plans Pricing
  plan_count: 1
  slug: capitalsignal-io-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Capital Signal Rate Limits
  slug: capitalsignal-io-rate-limits
scopes:
- name: Capital Signal Scopes
  scope_count: 2
  slug: capitalsignal-io-scopes
  summary_line: 2 scopes
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 23.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.85
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Capital Signal Authentication
  slug: capitalsignal-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Capital Signal Domain Security
  slug: capitalsignal-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: capitalsignal-io
tags:
- Company
- Financial Data
- ASX
- Stock Market
- Company Announcements
- Investment Research
- MCP
- Australia
website: https://capitalsignal.io/
---
