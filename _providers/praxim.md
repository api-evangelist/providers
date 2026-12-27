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
- description: Remote Model Context Protocol server for Praxim, protected by OAuth 2.0 authorization code with PKCE and dynamic client registration. It is advertised by the provider's OAuth protected-resource metada
  name: Praxim MCP Server
  slug: praxim-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/praxim/plans/praxim-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/praxim-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/praxim/authentication/praxim-authentication.yml
  title: ''
  type: Authentication
  url: authentication/praxim-authentication.yml
- group: auth
  href: https://artifacts.apis.io/praxim/scopes/praxim-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/praxim-scopes.yml
- group: agent
  href: https://artifacts.apis.io/praxim/well-known/praxim-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/praxim-well-known.yml
- group: other
  href: https://artifacts.apis.io/praxim/hosts/praxim-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/praxim-hosts.yml
- group: build
  href: https://artifacts.apis.io/praxim/integrations/praxim-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/praxim-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/praxim/vendors/praxim-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/praxim-vendors.yml
- group: auth
  href: https://artifacts.apis.io/praxim/security/praxim-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/praxim-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://praxim.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://praxim.ai/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://praxim.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://praxim.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://praxim.ai/support
- group: start
  title: ''
  type: GettingStarted
  url: https://praxim.ai/download
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://praxim.ai/privacy-policy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.praxim.ai/mcp
  - status: 200
    url: https://www.praxim.ai/
  reason: partner-login
  state: gated
created: '2026-12-23'
description: Praxim (Praxim AI, Inc.) builds Praxim for Word, an agentic AI editor that runs as a Microsoft Word add-in for redlining contracts, editing with formatting control, cited answers about documents, automatic comment implementation, form filling from files and the web, and document generation. A Y Combinator-backed company, it also exposes an OAuth-protected remote MCP server at app.praxim.ai advertised through its OAuth protected-resource metadata.
layout: provider
mcp_servers:
- description: Remote MCP server at app.praxim.ai over streamable HTTP requiring OAuth.
  name: Praxim MCP Server
  slug: praxim-mcp-server
modified: '2026-12-23'
name: Praxim
nav: Providers
network: true
overview: 'Praxim is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Document Editing, Legal Tech, and Microsoft Word.


  Praxim''s developer surface includes authentication, pricing, support, getting-started guide, and 11 more developer resources.'
plans:
- name: Praxim Plans Pricing
  plan_count: 4
  slug: praxim-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Praxim Rate Limits
  slug: praxim-rate-limits
scopes:
- name: Praxim Scopes
  scope_count: 1
  slug: praxim-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    base: 22.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.12
  coverage:
    artifact_dirs: 11
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 65.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Praxim Authentication
  slug: praxim-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Praxim Domain Security
  slug: praxim-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: praxim
tags:
- Company
- Artificial Intelligence
- Document Editing
- Legal Tech
- Microsoft Word
- MCP
- Productivity
website: https://praxim.ai/
---
