---
access_model:
  confidence: high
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote streamable-HTTP MCP server that lets AI assistants (Claude, Claude Code, ChatGPT) search a signed-in user's saved links by title, note, address, collection or page text, read saved pages, brows
  name: Lenko MCP Server
  slug: lenko-mcp-server
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/lenko-io/mcp/lenko-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lenko-io-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/lenko-io/plans/lenko-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lenko-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lenko-io/conventions/lenko-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lenko-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/lenko-io/conventions/lenko-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lenko-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/lenko-io/authentication/lenko-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lenko-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lenko-io/scopes/lenko-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lenko-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/lenko-io/conformance/lenko-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lenko-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lenko-io/llms/lenko-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lenko-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/lenko-io/well-known/lenko-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lenko-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/lenko-io/hosts/lenko-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lenko-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/lenko-io/integrations/lenko-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/lenko-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/lenko-io/vendors/lenko-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lenko-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lenko-io/security/lenko-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lenko-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lenko.io/
- group: start
  title: ''
  type: SignUp
  url: https://beta.lenko.io/sign-up?ref=nav-home
- group: start
  title: ''
  type: Login
  url: https://beta.lenko.io/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://www.lenko.io/ai
- group: operate
  title: ''
  type: Support
  url: https://www.lenko.io/help
- group: operate
  title: ''
  type: Contact
  url: https://www.lenko.io/contact
- group: operate
  title: ''
  type: Roadmap
  url: https://www.lenko.io/roadmap
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lenko.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lenko.io/privacy
- group: other
  title: ''
  type: X
  url: https://x.com/savewithlenko/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/savewithlenko/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/savewithlenko/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.lenko.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.lenko.io/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://www.lenko.io/content-policy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.lenko.io/mcp
  - status: 200
    url: https://lenko.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Lenko is a free visual bookmark manager for designers, operated from Morocco. One click in the Chrome or Firefox extension saves a web page with a screenshot; saves are organized into visual collections with notes that can stay private, be shared by link, published on a public portfolio page or edited together in a team. Lenko runs a remote MCP server at api.lenko.io/mcp, secured with OAuth through Clerk, that lets Claude, Claude Code and ChatGPT search, read and add to a user's Lenko library. There is no public REST API.
image: https://www.lenko.io/images/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.lenko.io over streamable HTTP requiring OAuth.
  name: Lenko MCP server
  slug: io-lenko-lenko
modified: '2026-12-25'
name: Lenko
nav: Providers
network: true
overview: 'Lenko is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bookmarks, Design, Collection, and MCP.


  Lenko''s developer surface includes authentication, signup flow, documentation, support, and 24 more developer resources.'
plans:
- name: Lenko Plans Pricing
  plan_count: 1
  slug: lenko-io-plans-pricing
random_paper: 38
scopes:
- name: Lenko Scopes
  scope_count: 3
  slug: lenko-io-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 15.1
      score: 39.1
      weight: 0.15
    base: 24.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.97
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Lenko Authentication
  slug: lenko-io-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Lenko Domain Security
  slug: lenko-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lenko-io
tags:
- Company
- Bookmarks
- Design
- Collection
- MCP
- Productivity
- Browser Extension
website: https://lenko.io/
---
