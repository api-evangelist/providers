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
- description: Remote Model Context Protocol server (streamable HTTP) that lets AI tools read a site's visitors, pageviews, breakdowns, live visitors, goals and funnels, and create or delete goals and funnels with a
  name: NOCRUMBS MCP Server
  slug: nocrumbs-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/nocrumbs-io/rate-limits/nocrumbs-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nocrumbs-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nocrumbs-io/plans/nocrumbs-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nocrumbs-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nocrumbs-io/conventions/nocrumbs-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nocrumbs-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nocrumbs-io/authentication/nocrumbs-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nocrumbs-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nocrumbs-io/scopes/nocrumbs-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nocrumbs-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/nocrumbs-io/conformance/nocrumbs-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nocrumbs-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nocrumbs-io/llms/nocrumbs-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nocrumbs-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/nocrumbs-io/mcp/nocrumbs-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nocrumbs-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nocrumbs-io/well-known/nocrumbs-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nocrumbs-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/nocrumbs-io/hosts/nocrumbs-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nocrumbs-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/nocrumbs-io/integrations/nocrumbs-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nocrumbs-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nocrumbs-io/vendors/nocrumbs-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nocrumbs-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nocrumbs-io/security/nocrumbs-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nocrumbs-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nocrumbs.io/
- group: docs
  title: ''
  type: Documentation
  url: https://nocrumbs.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://nocrumbs.io/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://nocrumbs.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nocrumbs.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nocrumbs.io/terms/
- group: start
  title: ''
  type: SignUp
  url: https://app.nocrumbs.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.nocrumbs.io/login
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://nocrumbs.io/privacy/
- group: other
  title: ''
  type: Subprocessors
  url: https://nocrumbs.io/dpa/
- group: other
  title: ''
  type: DataResidency
  url: https://nocrumbs.io/privacy/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://nocrumbs.io/dpa/
- group: other
  title: ''
  type: ExitAssistance
  url: https://nocrumbs.io/dpa/
created: '2026-12-25'
description: NOCRUMBS is a cookieless website analytics service from Web Bits (Cabrera-Lalama Enterprises LLC, Union, New Jersey). A small script counts visitors without cookies or stored IP addresses, so many sites can skip the consent banner, and one dashboard shows traffic, sources, goals and funnels. Its developer surface is a remote MCP server that lets AI tools such as Claude, ChatGPT, Cursor and VS Code read site stats and create or delete goals and funnels, authenticated by OAuth sign-in or an organization API key.
image: https://nocrumbs.io/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.nocrumbs.io over streamable HTTP requiring OAuth; 12 tools listed.
  name: NOCRUMBS MCP server
  slug: io-nocrumbs-analytics
modified: '2026-12-25'
name: NOCRUMBS
nav: Providers
network: true
overview: 'NOCRUMBS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Web Analytics, Privacy, Cookieless, and MCP.


  NOCRUMBS''s developer surface includes authentication, documentation, getting-started guide, pricing, signup flow, and 21 more developer resources.'
plans:
- name: NOCRUMBS Plans Pricing
  plan_count: 4
  slug: nocrumbs-io-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 12
  name: NOCRUMBS Rate Limits
  slug: nocrumbs-io-rate-limits
scopes:
- name: NOCRUMBS Scopes
  scope_count: 2
  slug: nocrumbs-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 37.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.88
      facet: regulatory
      mean: 15.1
      score: 47.6
      weight: 0.15
    base: 32.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.14
  coverage:
    artifact_dirs: 15
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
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
    score: 47.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: NOCRUMBS Authentication
  slug: nocrumbs-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: NOCRUMBS Domain Security
  slug: nocrumbs-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nocrumbs-io
tags:
- Analytics
- Web Analytics
- Privacy
- Cookieless
- MCP
- AI Tools
- Company
website: https://nocrumbs.io/
---
