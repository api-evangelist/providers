---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server that lets an AI client read and write a game master''s Dunjn campaigns: wiki entities and relations, sessions and section-level session notes, encounters and diffic'
  name: Dunjn MCP Server
  slug: dunjn-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/dunjn-io/plans/dunjn-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dunjn-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dunjn-io/conventions/dunjn-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dunjn-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dunjn-io/authentication/dunjn-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dunjn-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dunjn-io/scopes/dunjn-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dunjn-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/dunjn-io/conformance/dunjn-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dunjn-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dunjn-io/llms/dunjn-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dunjn-io-llms.txt
- group: build
  href: https://artifacts.apis.io/dunjn-io/mcp/dunjn-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/dunjn-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dunjn-io/mcp/dunjn-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dunjn-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dunjn-io/well-known/dunjn-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dunjn-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/dunjn-io/hosts/dunjn-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dunjn-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/dunjn-io/integrations/dunjn-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/dunjn-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dunjn-io/vendors/dunjn-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dunjn-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/dunjn-io/packages/dunjn-io-packages.yml
  title: ''
  type: SDKs
  url: packages/dunjn-io-packages.yml
- group: build
  href: https://artifacts.apis.io/dunjn-io/packages/dunjn-io-packages.yml
  title: ''
  type: Packages
  url: packages/dunjn-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://dunjn.io/
- group: docs
  title: ''
  type: Documentation
  url: https://dunjn.io/en/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://dunjn.io/en/docs/connect-an-ai/
- group: docs
  title: ''
  type: APIReference
  url: https://dunjn.io/en/docs/mcp-tools-and-prompts/
- group: operate
  title: ''
  type: HelpCenter
  url: https://dunjn.io/en/docs/faq/
- group: commercial
  title: ''
  type: Pricing
  url: https://dunjn.io/en/docs/about-dunjn/
- group: start
  title: ''
  type: Login
  url: https://app.dunjn.io/sign-in
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dunjn.io/en/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dunjn.io/en/legal/
- group: auth
  href: https://artifacts.apis.io/dunjn-io/security/dunjn-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dunjn-io-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://dunjn.io/en/privacy/
- group: other
  title: ''
  type: DataResidency
  url: https://dunjn.io/en/docs/faq/
created: '2026-12-24'
description: 'Dunjn is a French web application for tabletop RPG game masters: a campaign wiki, session notebook, combat tracker and player portal designed to be filled by the AI assistant the GM already uses. It exposes each campaign through a remote MCP server (Streamable HTTP, OAuth 2.1 with PKCE or personal API keys) with read and write tools for entities, relations, sessions, encounters, world notes, tags, roll tables and images, plus ready-made GM prompts; an npm stdio bridge serves clients that only launch local servers. Character sheets support 5E (SRD 5.2.1) and Daggerheart; data is hosted in Europe.'
image: https://dunjn.io/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.dunjn.io over streamable HTTP requiring OAuth; 47 tools listed.
  name: Dunjn MCP Server
  slug: io-dunjn-dunjn
modified: '2026-12-25'
name: Dunjn
nav: Providers
network: true
overview: 'Dunjn is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Tabletop RPG, Games, Wiki, and MCP.


  Dunjn''s developer surface includes authentication, documentation, getting-started guide, API reference, pricing, and 21 more developer resources.'
plans:
- name: Dunjn Plans Pricing
  plan_count: 3
  slug: dunjn-io-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Dunjn Rate Limits
  slug: dunjn-io-rate-limits
scopes:
- name: Dunjn Scopes
  scope_count: 3
  slug: dunjn-io-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    base: 32.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.14
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Dunjn Authentication
  slug: dunjn-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Dunjn Domain Security
  slug: dunjn-io-domain-security
  summary_line: TLSv1.3
slug: dunjn-io
tags:
- Company
- Tabletop RPG
- Games
- Wiki
- MCP
- AI Agents
- OAuth
- Game Master Tools
website: https://dunjn.io/
---
