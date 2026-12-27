---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server at https://mcp.firmops.io/mcp exposing scoped tools over a law firm's Clio matters, Clio Grow leads, Gmail, Outlook, OneDrive, OneNote, Google Drive, Dropbox, Quic
  name: FirmOps MCP (Firm Brain)
  slug: firmops-mcp
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/firmops-io/rate-limits/firmops-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/firmops-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/firmops-io/plans/firmops-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/firmops-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/firmops-io/conventions/firmops-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/firmops-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/firmops-io/conventions/firmops-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/firmops-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/firmops-io/sandbox/firmops-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/firmops-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/firmops-io/authentication/firmops-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/firmops-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/firmops-io/scopes/firmops-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/firmops-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/firmops-io/conformance/firmops-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/firmops-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/firmops-io/llms/firmops-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/firmops-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/firmops-io/mcp/firmops-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/firmops-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/firmops-io/well-known/firmops-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/firmops-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/firmops-io/hosts/firmops-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/firmops-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/firmops-io/integrations/firmops-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/firmops-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/firmops-io/vendors/firmops-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/firmops-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://firmops.io/security
- group: auth
  href: https://artifacts.apis.io/firmops-io/security/firmops-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/firmops-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/firmops-io/security/firmops-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firmops-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://firmops.io/
- group: docs
  title: ''
  type: Documentation
  url: https://firmops.io/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://firmops.io/law-firm-ai-integrations
- group: company
  title: ''
  type: Blog
  url: https://firmops.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://firmops.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://firmops.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://firmops.io/terms
- group: start
  title: ''
  type: Login
  url: https://app.firmops.io/
- group: company
  title: ''
  type: About
  url: https://firmops.io/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://firmops.io/privacy
created: '2026-12-25'
description: 'FirmOps, a Vertana brand operated by Cadence Management and Consulting LLC (Denver, Colorado), builds and runs a Managed Firm Brain for owner-led US law firms: a remote MCP server that connects the firm''s case system (Clio, Filevine, SmartAdvocate and others), Gmail or Microsoft 365, documents, billing and phones to the Claude or ChatGPT the firm already uses, plus JB, a business agent on iMessage. Writes are preview-then-confirm and released by a person at the firm. A public fictional sample of the MCP server answers anonymously.'
image: https://firmops.io/social-og-card-1200x630.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.firmops.io requiring OAuth; 106 tools listed.
  name: FirmOps MCP (Firm Brain)
  slug: public-demo
modified: '2026-12-25'
name: FirmOps
nav: Providers
network: true
overview: 'FirmOps is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Law Firms, MCP, and AI Agents.


  FirmOps'' developer surface includes sandbox, authentication, documentation, getting-started guide, engineering blog, pricing, and 21 more developer resources.'
plans:
- name: FirmOps Plans Pricing
  plan_count: 1
  slug: firmops-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: FirmOps Rate Limits
  slug: firmops-io-rate-limits
scopes:
- name: FirmOps Scopes
  scope_count: 4
  slug: firmops-io-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.35
      facet: regulatory
      mean: 15.1
      score: 44.1
      weight: 0.15
    base: 33.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.05
  coverage:
    artifact_dirs: 15
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: FirmOps Authentication
  slug: firmops-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FirmOps Domain Security
  slug: firmops-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: FirmOps Trust Center
  slug: firmops-io-trust-center
  summary_line: trust center published
slug: firmops-io
tags:
- Company
- Legal
- Law Firms
- MCP
- AI Agents
- Practice Management
- Personal Injury
- Automation
website: https://firmops.io/
---
