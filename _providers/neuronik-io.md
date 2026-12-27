---
access_model:
  confidence: medium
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
    cli: full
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (streamable HTTP, OAuth) that lets an AI assistant publish, update, list, fetch and delete HTML pages in a drop workspace and returns a shareable link for each page.
  name: drop MCP Server
  slug: drop-mcp-server
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/neuronik-io/plans/neuronik-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/neuronik-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/neuronik-io/cli/neuronik-io-cli.yml
  title: ''
  type: CLI
  url: cli/neuronik-io-cli.yml
- group: auth
  href: https://artifacts.apis.io/neuronik-io/authentication/neuronik-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/neuronik-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/neuronik-io/well-known/neuronik-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/neuronik-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/neuronik-io/hosts/neuronik-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/neuronik-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/neuronik-io/integrations/neuronik-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/neuronik-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/neuronik-io/vendors/neuronik-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/neuronik-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/neuronik-io/packages/neuronik-io-packages.yml
  title: ''
  type: SDKs
  url: packages/neuronik-io-packages.yml
- group: build
  href: https://artifacts.apis.io/neuronik-io/packages/neuronik-io-packages.yml
  title: ''
  type: Packages
  url: packages/neuronik-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/neuronik-io/security/neuronik-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neuronik-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neuronik.io/
- group: start
  title: ''
  type: Portal
  url: https://drop.neuronik.io/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/neuronik-io/drop
- group: start
  title: ''
  type: GettingStarted
  url: https://drop.neuronik.io/start
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/neuronik-io
- group: operate
  title: ''
  type: Support
  url: https://github.com/neuronik-io/drop/issues
- group: commercial
  title: ''
  type: Pricing
  url: https://drop.neuronik.io/pricing
- group: start
  title: ''
  type: Login
  url: https://drop.neuronik.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://drop.neuronik.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://drop.neuronik.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://drop.neuronik.io/dpa
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://drop.neuronik.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://drop.neuronik.io/dpa
created: '2026-12-25'
description: Neuronik is an independent software studio that builds small, focused tools. Its developer-facing product is drop, a remote MCP server that lets AI assistants such as Claude, Cursor, ChatGPT and Codex publish HTML pages and share them with a link, with public or private per-page visibility, team workspaces and file hosting; it also ships the open-source drop-upload CLI on npm, the vuek8 Kubernetes desktop dashboard and the Diffboard Mac app.
image: https://drop.neuronik.io/og.png
layout: provider
mcp_servers:
- description: Remote MCP server for publishing HTML pages from an AI assistant and sharing them with a link.
  name: Neuronik MCP Server
  slug: drop
modified: '2026-12-25'
name: Neuronik
nav: Providers
network: true
overview: 'Neuronik is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, Web Publishing, and HTML.


  Neuronik''s developer surface includes CLI, authentication, developer portal, documentation, getting-started guide, support, pricing, and 16 more developer resources.'
plans:
- name: Neuronik Plans Pricing
  plan_count: 1
  slug: neuronik-io-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Neuronik Rate Limits
  slug: neuronik-io-rate-limits
score:
  band: thin
  composite: 32.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 30.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.33
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 68.3
    operational_transparency: 4.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Neuronik Authentication
  slug: neuronik-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Neuronik Domain Security
  slug: neuronik-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: neuronik-io
tags:
- Company
- MCP
- AI Agents
- Web Publishing
- HTML
- Developer Tools
- Hosting
website: https://neuronik.io/
---
