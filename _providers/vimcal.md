---
access_model:
  confidence: medium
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
- description: Remote Model Context Protocol server that connects Vimcal to AI assistants (Claude, ChatGPT, or any client via custom URL) to find available times across calendars and time zones, create meetings with
  name: Vimcal MCP Server
  slug: vimcal-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/vimcal/plans/vimcal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vimcal-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.vimcal.com/security
- group: auth
  href: https://artifacts.apis.io/vimcal/authentication/vimcal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vimcal-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vimcal/scopes/vimcal-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vimcal-scopes.yml
- group: design
  href: https://artifacts.apis.io/vimcal/lifecycle/vimcal-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vimcal-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vimcal/conformance/vimcal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vimcal-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vimcal/llms/vimcal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vimcal-llms.txt
- group: agent
  href: https://artifacts.apis.io/vimcal/well-known/vimcal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vimcal-well-known.yml
- group: other
  href: https://artifacts.apis.io/vimcal/hosts/vimcal-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vimcal-hosts.yml
- group: build
  href: https://artifacts.apis.io/vimcal/integrations/vimcal-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vimcal-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vimcal/vendors/vimcal-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vimcal-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vimcal.com/health
- group: auth
  href: https://artifacts.apis.io/vimcal/security/vimcal-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vimcal-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vimcal/security/vimcal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vimcal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vimcal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vimcal.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.vimcal.com/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.vimcal.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vimcal.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://calendar.vimcal.com/signup
- group: operate
  title: ''
  type: Support
  url: https://www.vimcal.com/contact
- group: auth
  title: ''
  type: Security
  url: https://www.vimcal.com/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vimcal.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vimcal.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vimcal/
- group: other
  title: ''
  type: X
  url: https://x.com/vimcal
coverage:
  checked: '2026-12-24'
  detail: Vimcal's help center (docs.vimcal.com) documents no REST API and publishes no OpenAPI, AsyncAPI or GraphQL contract; its only programmatic surface is the remote MCP server at mcp.vimcal.com/mcp, whose tools/list is behind OAuth (anonymous initialize returns 401 invalid_token) and whose tool names are not listed on the docs page.
  evidence:
  - status: 200
    url: https://docs.vimcal.com/advanced-features/mcp
  - status: 401
    url: https://mcp.vimcal.com/mcp
  - status: 200
    url: https://mcp.vimcal.com/.well-known/oauth-protected-resource/mcp
  - status: 404
    url: https://docs.vimcal.com/llms.txt
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Vimcal is a keyboard-first, AI-assisted calendar application built for people with many meetings. It shows Google and Outlook calendars in one view, lets users drag to share availability, schedule across time zones, set buffers and travel time, block time across calendars, and schedule in plain English. Vimcal EA is a version for executive assistants. The help center documents integrations with Zoom, Teams, Meet, Slack and HubSpot, plus an MCP integration.
image: https://cdn.prod.website-files.com/68ddc518de8f1caa952ead65/68eae7af1f88386c78759bdf_vimcal-opengraph.jpg
layout: provider
modified: '2026-12-24'
name: Vimcal
nav: Providers
network: true
overview: 'Vimcal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Calendar, Scheduling, Productivity, and Meetings.


  Vimcal''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, signup flow, support, and 19 more developer resources.'
plans:
- name: Vimcal Plans Pricing
  plan_count: 8
  slug: vimcal-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Vimcal Rate Limits
  slug: vimcal-rate-limits
scopes:
- name: Vimcal Scopes
  scope_count: 1
  slug: vimcal-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.53
      facet: regulatory
      mean: 15.1
      score: 38.6
      weight: 0.15
    base: 35.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.1
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 23.8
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
    score: 38.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Vimcal Authentication
  slug: vimcal-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Vimcal Domain Security
  slug: vimcal-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Vimcal Trust Center
  slug: vimcal-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: vimcal
tags:
- Company
- Calendar
- Scheduling
- Productivity
- Meetings
- Artificial Intelligence
- Executive Assistants
website: https://www.vimcal.com/
---
