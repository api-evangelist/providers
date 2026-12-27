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
  - rate-limits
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
- description: 'Remote MCP server (JSON-RPC 2.0 over HTTP) exposing account-scoped tools to read a Moonvine account''s Observatory pages (analytics, search, news, competitors, AI visibility, social, advertising, site '
  name: Moonvine MCP
  slug: moonvine-mcp
artifact_total: 7
common:
- group: build
  href: https://artifacts.apis.io/moonvine-io/integrations/moonvine-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/moonvine-io-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/moonvine-io/rate-limits/moonvine-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/moonvine-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/moonvine-io/plans/moonvine-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/moonvine-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/moonvine-io/conventions/moonvine-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/moonvine-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/moonvine-io/authentication/moonvine-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/moonvine-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/moonvine-io/scopes/moonvine-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/moonvine-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/moonvine-io/conformance/moonvine-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moonvine-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/moonvine-io/llms/moonvine-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moonvine-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/moonvine-io/llms/moonvine-io-go-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moonvine-io-go-llms.txt
- group: build
  href: https://artifacts.apis.io/moonvine-io/mcp/moonvine-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/moonvine-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/moonvine-io/well-known/moonvine-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moonvine-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/moonvine-io/hosts/moonvine-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/moonvine-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/moonvine-io/vendors/moonvine-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/moonvine-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://moonvine.io/
- group: auth
  href: https://artifacts.apis.io/moonvine-io/security/moonvine-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moonvine-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://moonvine.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://go.moonvine.io/for-agents.md
- group: start
  title: ''
  type: SignUp
  url: https://go.moonvine.io/?authMode=signup
- group: start
  title: ''
  type: Login
  url: https://go.moonvine.io/?authMode=signin
- group: commercial
  title: ''
  type: Pricing
  url: https://moonvine.io/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moonvine.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moonvine.io/privacy/
- group: company
  title: ''
  type: Blog
  url: https://moonvinetom.substack.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/moonvine/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://moonvine.io/privacy/
created: '2026-12-25'
description: Moonvine (North Street Creative d/b/a Moonvine) is a marketing intelligence service for small and mid-sized businesses and the agencies that serve them. It watches a company's website, search, social accounts, ads and news, plus the companies it chooses to compare against, and explains in plain language what changed, why it matters and what to do next. Developers and AI assistants reach it through a remote, OAuth-protected MCP server at go.moonvine.io that reads Observatory pages, saved reports and exports, and asks Moonvine for its own analysis.
image: https://moonvine.wpenginepowered.com/wp-content/themes/moontheme-block/assets/og/og-home.jpg?v=3731d02c
layout: provider
mcp_servers:
- description: Moonvine's remote MCP server exposes account-scoped tools for reading website analytics, search performance, news, competitor activity, AI visibility, social activity, advertising and site health, ret
  name: Moonvine MCP
  slug: moonvine-mcp
modified: '2026-12-25'
name: Moonvine
nav: Providers
network: true
overview: 'Moonvine is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing Intelligence, Analytics, SEO, and Competitive Intelligence.


  Moonvine''s developer surface includes authentication, documentation, getting-started guide, signup flow, pricing, engineering blog, and 19 more developer resources.'
plans:
- name: Moonvine Plans Pricing
  plan_count: 3
  slug: moonvine-io-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: Moonvine Rate Limits
  slug: moonvine-io-rate-limits
scopes:
- name: Moonvine Scopes
  scope_count: 4
  slug: moonvine-io-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 15.1
      score: 31.7
      weight: 0.15
    base: 31.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.96
  coverage:
    artifact_dirs: 14
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Moonvine Authentication
  slug: moonvine-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Moonvine Domain Security
  slug: moonvine-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: moonvine-io
tags:
- Company
- Marketing Intelligence
- Analytics
- SEO
- Competitive Intelligence
- AI Visibility
- MCP
website: https://moonvine.io/
---
