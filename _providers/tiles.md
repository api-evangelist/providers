---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/tiles/mcp/tiles-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tiles-mcp.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.tiles.ai/
- group: auth
  title: ''
  type: Security
  url: https://docs.tiles.ai/security
- group: auth
  href: https://artifacts.apis.io/tiles/security/tiles-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tiles-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tiles/authentication/tiles-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tiles-authentication.yml
- group: design
  href: https://artifacts.apis.io/tiles/conformance/tiles-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tiles-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tiles/llms/tiles-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tiles-llms.txt
- group: other
  href: https://artifacts.apis.io/tiles/a2a/tiles-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tiles-a2a.yml
- group: agent
  href: https://artifacts.apis.io/tiles/well-known/tiles-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tiles-well-known.yml
- group: other
  href: https://artifacts.apis.io/tiles/hosts/tiles-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tiles-hosts.yml
- group: build
  href: https://artifacts.apis.io/tiles/integrations/tiles-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tiles-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tiles/vendors/tiles-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tiles-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.tiles.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tiles.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tiles.ai/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.tiles.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.tiles.ai/support
- group: start
  title: ''
  type: Login
  url: https://app.tiles.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tiles.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tiles.ai/privacy
- group: company
  title: ''
  type: About
  url: https://www.tiles.ai/about
- group: auth
  href: https://artifacts.apis.io/tiles/security/tiles-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tiles-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tiles/security/tiles-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tiles-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.tiles.ai/privacy
created: '2026-12-24'
description: 'Tiles (Tiles AI, Inc.) is an invite-only workplace AI platform for organizations: a shared home for the agents, apps and skills a company builds with AI, powered by any model and governed by the company''s own approval policy. Tiles acts as each signed-in user through their own connected accounts in tools such as Google Workspace, Microsoft 365, Notion, Salesforce, GitHub, Linear and Zendesk, runs scheduled and event-triggered agents, connects custom remote MCP servers, and gives admins SSO/SCIM, an audit log with SIEM streaming, and an optional Tiles MCP server for external MCP clients. It publishes no public REST API.'
image: https://www.tiles.ai/og-image.png
layout: provider
mcp_servers:
- description: 'Remote MCP server advertised by the Tiles documentation host (server card at docs.tiles.ai/.well-known/mcp/server-card.json, hosted by Mintlify). It searches and reads the public Tiles documentation; '
  name: Tiles Docs MCP
  slug: tiles-docs-mcp
modified: '2026-12-24'
name: Tiles
nav: Providers
network: true
overview: 'Tiles is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Enterprise, and Productivity.


  Tiles'' developer surface includes authentication, documentation, getting-started guide, engineering blog, support, and 19 more developer resources.'
plans:
- name: Tiles Plans Pricing
  plan_count: 0
  slug: tiles-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Tiles Rate Limits
  slug: tiles-rate-limits
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.69
      facet: regulatory
      mean: 15.1
      score: 39.7
      weight: 0.15
    base: 25.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.92
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 58.3
    operational_transparency: 9.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Tiles Authentication
  slug: tiles-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Tiles Domain Security
  slug: tiles-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Tiles Vulnerability Disclosure
  slug: tiles-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Tiles Trust Center
  slug: tiles-trust-center
  summary_line: SOC 2
slug: tiles
tags:
- Company
- Artificial Intelligence
- AI Agents
- Enterprise
- Productivity
- MCP
- Workflow Automation
website: https://www.tiles.ai
---
