---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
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
  score: 28.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP connector (Streamable HTTP, MCP 2025-06-18) for LinkLane freight brokerage. Anonymous tools give instant LTL and full-truckload quotes, quote lookup, company facts and callback requests; OA
  name: LinkLane MCP Server
  slug: linklane-mcp
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/linklane/conventions/linklane-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/linklane-conventions.yml
- group: design
  href: https://artifacts.apis.io/linklane/conventions/linklane-conventions.yml
  title: ''
  type: Conventions
  url: conventions/linklane-conventions.yml
- group: auth
  href: https://artifacts.apis.io/linklane/authentication/linklane-authentication.yml
  title: ''
  type: Authentication
  url: authentication/linklane-authentication.yml
- group: auth
  href: https://artifacts.apis.io/linklane/scopes/linklane-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/linklane-scopes.yml
- group: design
  href: https://artifacts.apis.io/linklane/conformance/linklane-conformance.yml
  title: ''
  type: Conformance
  url: conformance/linklane-conformance.yml
- group: agent
  href: https://artifacts.apis.io/linklane/llms/linklane-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linklane-llms.txt
- group: agent
  href: https://artifacts.apis.io/linklane/mcp/linklane-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/linklane-mcp.yml
- group: agent
  href: https://artifacts.apis.io/linklane/well-known/linklane-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/linklane-well-known.yml
- group: other
  href: https://artifacts.apis.io/linklane/hosts/linklane-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/linklane-hosts.yml
- group: build
  href: https://artifacts.apis.io/linklane/integrations/linklane-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/linklane-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/linklane/vendors/linklane-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/linklane-vendors.yml
- group: auth
  href: https://artifacts.apis.io/linklane/security/linklane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linklane-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://linklane.ai/
- group: company
  title: ''
  type: About
  url: https://linklane.ai/about
- group: docs
  title: Use LinkLane in Claude, ChatGPT and other AI apps
  type: Documentation
  url: https://linklane.ai/ai
- group: start
  title: ''
  type: Login
  url: https://app.linklane.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://linklane.ai/terms-of-service
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://linklane.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://linklane.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/linklaneinc/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/LinkLaneInc
created: '2026-12-23'
description: LinkLane (LinkLane Inc., also LinkLane Logistics) is a San Francisco-based, FMCSA-licensed, AI-powered freight brokerage backed by Y Combinator. Shippers quote, book and track freight in seconds across LTL, full truckload, partial truckload, reefer, flatbed, expedited and intermodal modes, with quotes benchmarked against real-time market rates for the lane, and carriers can join its network. LinkLane also documents a remote MCP connector so quoting, booking and tracking can be used from AI assistants such as Claude, ChatGPT, Cursor and VS Code.
image: https://linklane.ai/og.png
json_schemas:
- name: Linklane Mcp Tools List
  property_count: 0
  slug: linklane-mcp-tools-list
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.linklane.ai requiring OAuth; 21 tools listed.
  name: LinkLane MCP Server
  slug: linklane
modified: '2026-12-23'
name: LinkLane
nav: Providers
network: true
overview: 'LinkLane is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Freight, Freight Brokerage, Logistics, and Shipping.


  LinkLane''s developer surface includes authentication, documentation, and 19 more developer resources.'
plans:
- name: LinkLane Plans Pricing
  plan_count: 0
  slug: linklane-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: LinkLane Rate Limits
  slug: linklane-rate-limits
scopes:
- name: LinkLane Scopes
  scope_count: 5
  slug: linklane-scopes
  summary_line: 5 scopes
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    base: 21.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.5
  coverage:
    artifact_dirs: 16
    catalog_earned: 42.4
    catalog_earned_first_party: 0.0
    catalog_gap: 72.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 8.6
    developer_ergonomics: 20.9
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
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: LinkLane Authentication
  slug: linklane-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: LinkLane Domain Security
  slug: linklane-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: linklane
tags:
- Company
- Freight
- Freight Brokerage
- Logistics
- Shipping
- Trucking
- Artificial Intelligence
- MCP
website: https://linklane.ai/
---
