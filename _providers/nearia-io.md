---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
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
- description: 'Remote MCP server (streamable HTTP) for Shilpa, published to the official MCP Registry as io.nearia/shilpa: "Specs, client approvals, tasks and invoices for software agencies, from your AI assistant."'
  name: Shilpa MCP Server
  slug: shilpa-mcp-server
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/nearia-io/plans/nearia-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nearia-io-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://shilpa.nearia.io/security
- group: auth
  href: https://artifacts.apis.io/nearia-io/security/nearia-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nearia-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nearia-io/authentication/nearia-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nearia-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nearia-io/scopes/nearia-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nearia-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/nearia-io/conformance/nearia-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nearia-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nearia-io/llms/nearia-io-nearia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nearia-io-nearia-llms.txt
- group: agent
  href: https://artifacts.apis.io/nearia-io/llms/nearia-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nearia-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/nearia-io/mcp/nearia-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nearia-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nearia-io/well-known/nearia-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nearia-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/nearia-io/hosts/nearia-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nearia-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/nearia-io/integrations/nearia-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nearia-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nearia-io/vendors/nearia-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nearia-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/nearia-io/packages/nearia-io-packages.yml
  title: ''
  type: SDKs
  url: packages/nearia-io-packages.yml
- group: build
  href: https://artifacts.apis.io/nearia-io/packages/nearia-io-packages.yml
  title: ''
  type: Packages
  url: packages/nearia-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/nearia-io/security/nearia-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nearia-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nearia.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nearia.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://support.nearia.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://shilpa.nearia.io/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shilpa.nearia.io/terms
- group: other
  title: ''
  type: Subprocessors
  url: https://shilpa.nearia.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://shilpa.nearia.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://shilpa.nearia.io/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://support.nearia.io/
created: '2026-12-25'
description: Nearia (ニアリア) is a Japanese operator of small AI-run web services, run by 長谷川 洋志 under the trade name "Nearia". Its developer-facing product is Shilpa (シルパ), a binder for software agencies that keeps requirements, screen and table designs, client approvals, tasks, test evidence, estimates and invoices in one project, with a VS Code extension and a remote MCP server (OAuth 2.0) that lets AI assistants such as Claude and Cursor read design documents and tasks and update tasks. Other Nearia services monitor Japanese government notices, subsidies and tenders, and offer AI games and language exchange.
image: https://nearia.io/favicon.svg
layout: provider
mcp_servers:
- description: Specs, client approvals, tasks and invoices for software agencies, from your AI assistant.
  name: Nearia MCP Server
  slug: io-nearia-shilpa
modified: '2026-12-25'
name: Nearia
nav: Providers
network: true
overview: 'Nearia is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Project Management, Software Agencies, Requirements, and Invoicing.


  Nearia''s developer surface includes authentication, support, pricing, and 22 more developer resources.'
plans:
- name: Nearia Plans Pricing
  plan_count: 7
  slug: nearia-io-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Nearia Rate Limits
  slug: nearia-io-rate-limits
scopes:
- name: Nearia Scopes
  scope_count: 2
  slug: nearia-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.57
      facet: regulatory
      mean: 15.1
      score: 52.2
      weight: 0.15
    base: 27.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.22
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 9.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 52.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Nearia Authentication
  slug: nearia-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Nearia Domain Security
  slug: nearia-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nearia Vulnerability Disclosure
  slug: nearia-io-vulnerability-disclosure
  summary_line: contact published
slug: nearia-io
tags:
- Company
- Project Management
- Software Agencies
- Requirements
- Invoicing
- MCP
- OAuth
- Artificial Intelligence
- Japan
- Developer Tools
website: https://nearia.io/
---
