---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A remote Model Context Protocol server (Streamable HTTP) served on the PARES AI website host and advertised by its OAuth protected-resource metadata. It requires OAuth 2.0 tokens issued by the PARES C
  name: PARES AI MCP Server
  slug: pares-ai-mcp-server
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/pares-ai/conformance/pares-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pares-ai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/pares-ai/authentication/pares-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pares-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pares-ai/scopes/pares-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pares-ai-scopes.yml
- group: agent
  href: https://artifacts.apis.io/pares-ai/mcp/pares-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pares-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pares-ai/well-known/pares-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pares-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/pares-ai/hosts/pares-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pares-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/pares-ai/integrations/pares-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pares-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pares-ai/vendors/pares-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pares-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pares-ai/security/pares-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pares-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pares.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pares.ai/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.pares.ai/sign-in
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.pares.ai/privacy-policy
created: '2026-12-23'
description: PARES AI (PARES Inc., Pasadena, California; Y Combinator-backed) builds a real estate operating system for commercial real estate brokers, investors and property managers, covering acquisitions and underwriting (rent roll parsing, T12 coding, rent and sale comparables), marketing material generation (OMs, BOVs, decks), a deal distribution portal, and property management with a tenant portal, leasing, accounting and reporting. It integrates with Gmail to sync conversations into its CRM.
image: https://www.pares.ai/opengraph-image-1ys0aj?a2592e2cb1f23449
layout: provider
mcp_servers:
- description: Remote MCP server at www.pares.ai over streamable HTTP requiring OAuth.
  name: PARES AI MCP endpoint
  slug: pares-ai-mcp-endpoint
modified: '2026-12-23'
name: PARES AI
nav: Providers
network: true
overview: 'PARES AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commercial Real Estate, Property Management, Underwriting, and Real Estate.


  PARES AI''s developer surface includes authentication and 12 more developer resources.'
plans:
- name: PARES AI Plans Pricing
  plan_count: 0
  slug: pares-ai-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: PARES AI Rate Limits
  slug: pares-ai-rate-limits
scopes:
- name: PARES AI Scopes
  scope_count: 7
  slug: pares-ai-scopes
  summary_line: 7 scopes
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.18
      facet: regulatory
      mean: 16.6
      score: 24.5
      weight: 0.15
    base: 15.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.34
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 68.3
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PARES AI Authentication
  slug: pares-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PARES AI Domain Security
  slug: pares-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: pares-ai
tags:
- Company
- Commercial Real Estate
- Property Management
- Underwriting
- Real Estate
- PropTech
- Artificial Intelligence
- MCP
website: https://www.pares.ai/
---
