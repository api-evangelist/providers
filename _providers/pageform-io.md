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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 13.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote, OAuth-protected Model Context Protocol server (streamable HTTP) that lets Claude and ChatGPT store files in a Pageform workspace, build and review AI-structured data rooms, edit room sections,
  name: Pageform MCP Server
  slug: pageform-mcp-server
artifact_total: 7
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://pageform.io/blog/spv-investor-onboarding-checklist
- group: commercial
  href: https://artifacts.apis.io/pageform-io/plans/pageform-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pageform-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pageform-io/conventions/pageform-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pageform-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pageform-io/authentication/pageform-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pageform-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pageform-io/scopes/pageform-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pageform-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/pageform-io/mcp/pageform-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pageform-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pageform-io/well-known/pageform-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pageform-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/pageform-io/hosts/pageform-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pageform-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/pageform-io/integrations/pageform-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pageform-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pageform-io/vendors/pageform-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pageform-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://pageform.io/security
- group: auth
  href: https://artifacts.apis.io/pageform-io/security/pageform-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pageform-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pageform.io/
- group: docs
  title: ''
  type: Documentation
  url: https://pageform.io/docs/integrations/claude
- group: company
  title: ''
  type: Blog
  url: https://pageform.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://pageform.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://pageform.io/support
- group: start
  title: ''
  type: Login
  url: https://app.pageform.io/
- group: start
  title: ''
  type: SignUp
  url: https://app.pageform.io/free-trial-signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pageform.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pageform.io/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pageform.io/privacy-policy
created: '2026-12-25'
description: Pageform is an AI data room and secure document sharing platform used by founders, fund managers, real-estate sponsors and deal teams to store documents, generate typed data rooms (fundraising, LP reporting, SPV, M&A, real estate, sales), share them through tracked and gated links, collect e-signatures and read page-level viewer analytics. Its programmatic surface is a remote Model Context Protocol connector at mcp.pageform.io, listed in the official MCP registry and the Claude and ChatGPT app directories, that lets an AI assistant act as the signed-in user over OAuth; no public REST API is published.
image: https://framerusercontent.com/assets/rqzO5he50PzGsnSSRbu3WxkY7og.png
layout: provider
mcp_servers:
- description: Build, review and share AI-structured data rooms from your Pageform workspace.
  name: Pageform
  slug: pageform
modified: '2026-12-25'
name: Pageform
nav: Providers
network: true
overview: 'Pageform is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Rooms, Document Sharing, Due Diligence, and Fundraising.


  Pageform''s developer surface includes getting-started guide, authentication, documentation, engineering blog, pricing, support, signup flow, and 15 more developer resources.'
plans:
- name: Pageform Plans Pricing
  plan_count: 4
  slug: pageform-io-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Pageform Rate Limits
  slug: pageform-io-rate-limits
scopes:
- name: Pageform Scopes
  scope_count: 9
  slug: pageform-io-scopes
  summary_line: 9 scopes
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    base: 28.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.1
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 68.3
    operational_transparency: 9.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Pageform Authentication
  slug: pageform-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Pageform Domain Security
  slug: pageform-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pageform-io
tags:
- Company
- Data Rooms
- Document Sharing
- Due Diligence
- Fundraising
- MCP
- AI Agents
- E-Signature
website: https://pageform.io/
---
