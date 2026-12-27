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
  score: 15.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (streamable HTTP, POST JSON-RPC) that lets ChatGPT, Claude and other assistants read and write a Formule agency's leads, listings, matches, agents and pipeline und
  name: Formule MCP Server
  slug: formule-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/formule-io/plans/formule-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/formule-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/formule-io/conventions/formule-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/formule-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/formule-io/conventions/formule-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/formule-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/formule-io/authentication/formule-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/formule-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/formule-io/scopes/formule-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/formule-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/formule-io/conformance/formule-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/formule-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/formule-io/llms/formule-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/formule-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/formule-io/mcp/formule-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/formule-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/formule-io/well-known/formule-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/formule-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/formule-io/hosts/formule-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/formule-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/formule-io/integrations/formule-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/formule-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/formule-io/vendors/formule-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/formule-io-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.formule.io/reference/troubleshooting/
- group: auth
  href: https://artifacts.apis.io/formule-io/security/formule-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formule-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.formule.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.formule.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.formule.io/developers/mcp/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.formule.io/start/first-hour/
- group: operate
  title: ''
  type: Support
  url: https://www.formule.io/contact
- group: company
  title: ''
  type: Blog
  url: https://www.formule.io/uk/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.formule.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.formule.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.formule.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.formule.io/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/formule-ai/
created: '2026-12-25'
description: Formule (Formule Labs Limited) is a real estate AI platform and CRM for estate agencies, property developers and builders. It captures and routes leads into one agency pipeline, follows up with buyers on WhatsApp through Really, its AI assistant, runs Meta ad campaigns and generates listing content. Its documentation describes an MCP server that lets ChatGPT, Claude and other assistants read and write agency data under the same permissions a user has in the app.
image: https://www.formule.io/lp-assets/cube.png
layout: provider
mcp_servers:
- description: Formule's own remote Model Context Protocol server. Every tool call runs as the signed-in user, under the same row-level security as the Formule app. The tool names below come from Formule's published
  name: Formule MCP Server
  slug: formule-mcp-server
modified: '2026-12-25'
name: Formule
nav: Providers
network: true
overview: 'Formule is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, CRM, Artificial Intelligence, and Lead Management.


  Formule''s developer surface includes authentication, API reference, documentation, getting-started guide, support, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: Formule Plans Pricing
  plan_count: 5
  slug: formule-io-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Formule Rate Limits
  slug: formule-io-rate-limits
scopes:
- name: Formule Scopes
  scope_count: 1
  slug: formule-io-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    base: 33.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.98
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Formule Authentication
  slug: formule-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Formule Domain Security
  slug: formule-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: formule-io
tags:
- Company
- Real Estate
- CRM
- Artificial Intelligence
- Lead Management
- WhatsApp
- MCP
- PropTech
website: https://www.formule.io/
---
