---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: true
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
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote streamable-HTTP Model Context Protocol connector for BoardBrief AI, letting an MCP client such as Claude create and manage portfolio company profiles, input quarterly data and generate PE board
  name: BoardBrief AI MCP Server
  slug: boardbrief-ai-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/boardbriefai-io/plans/boardbriefai-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/boardbriefai-io-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://boardbriefai.io/security
- group: auth
  href: https://artifacts.apis.io/boardbriefai-io/security/boardbriefai-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/boardbriefai-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/boardbriefai-io/authentication/boardbriefai-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/boardbriefai-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/boardbriefai-io/scopes/boardbriefai-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/boardbriefai-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/boardbriefai-io/mcp/boardbriefai-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/boardbriefai-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/boardbriefai-io/well-known/boardbriefai-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/boardbriefai-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/boardbriefai-io/hosts/boardbriefai-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/boardbriefai-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/boardbriefai-io/integrations/boardbriefai-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/boardbriefai-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/boardbriefai-io/vendors/boardbriefai-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/boardbriefai-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/boardbriefai-io/security/boardbriefai-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boardbriefai-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://boardbriefai.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://boardbriefai.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://boardbriefai.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://boardbriefai.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://boardbriefai.io/security
- group: other
  title: ''
  type: DataResidency
  url: https://boardbriefai.io/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://boardbriefai.io/privacy
created: '2026-12-24'
description: 'BoardBrief AI, operated by Gallan Holdings LLC d/b/a WingettCo, is a SaaS application that generates private-equity-format board decks for PE-backed portfolio companies: users enter quarterly operating data (KPIs, financials, risks, capital projects) and Claude-written narrative, RAG status and variance logic are assembled into a downloadable PPTX. Beyond the web app it offers a remote MCP connector, listed in the official MCP Registry, that MCP clients such as Claude reach through the provider''s own OAuth 2.0 authorization server with PKCE and read/write scopes.'
layout: provider
mcp_servers:
- description: AI-powered board deck generation and governance reporting for private equity firms.
  name: BoardBrief AI MCP Server
  slug: io-boardbriefai-boardbrief-ai
modified: '2026-12-24'
name: BoardBrief AI
nav: Providers
network: true
overview: 'BoardBrief AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Private Equity, Board Reporting, Presentations, and Artificial Intelligence.


  BoardBrief AI''s developer surface includes authentication, pricing, and 16 more developer resources.'
plans:
- name: BoardBrief AI Plans Pricing
  plan_count: 3
  slug: boardbriefai-io-plans-pricing
random_paper: 23
scopes:
- name: BoardBrief AI Scopes
  scope_count: 2
  slug: boardbriefai-io-scopes
  summary_line: 2 scopes
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.24
      facet: regulatory
      mean: 15.1
      score: 43.4
      weight: 0.15
    base: 20.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.52
  coverage:
    artifact_dirs: 10
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 65.0
    operational_transparency: 9.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BoardBrief AI Authentication
  slug: boardbriefai-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: BoardBrief AI Domain Security
  slug: boardbriefai-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: BoardBrief AI Vulnerability Disclosure
  slug: boardbriefai-io-vulnerability-disclosure
  summary_line: contact published
slug: boardbriefai-io
tags:
- Company
- Private Equity
- Board Reporting
- Presentations
- Artificial Intelligence
- MCP
- Governance
website: https://boardbriefai.io/
---
