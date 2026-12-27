---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP, Bearer API key) giving read-only access to a hotel's collected competitor rates, rate calendar, alerts and market summary, plus tools to add, pause, resume or remov
  name: SightPrice MCP Server
  slug: sightprice-mcp-server
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/sightprice-com/rate-limits/sightprice-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sightprice-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sightprice-com/plans/sightprice-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sightprice-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/sightprice-com/authentication/sightprice-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sightprice-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/sightprice-com/llms/sightprice-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sightprice-com-llms.txt
- group: build
  href: https://artifacts.apis.io/sightprice-com/mcp/sightprice-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/sightprice-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sightprice-com/mcp/sightprice-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sightprice-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/sightprice-com/hosts/sightprice-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sightprice-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/sightprice-com/security/sightprice-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sightprice-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sightprice.com
- group: docs
  title: ''
  type: Documentation
  url: https://sightprice.com/docs/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://sightprice.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://sightprice.com/blog
- group: start
  title: ''
  type: Login
  url: https://sightprice.com/login?return=/dashboard
- group: start
  title: ''
  type: SignUp
  url: https://sightprice.com/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sightprice.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sightprice.com/legal/privacy
- group: operate
  title: ''
  type: Support
  url: https://sightprice.com/faq
created: '2026-12-16'
description: SightPrice, published by Neticop (France), is hotel rate shopping software for independent hotels. It collects competitors' public rates every day from Google Hotels and the platforms it lists (Booking.com, Expedia and others) and delivers a daily PDF report, a dashboard, a forward rate calendar, sold-out detection, rate history and price alerts. A remote MCP server lets Claude Desktop, Cursor or any MCP client query rates, the calendar and alerts and manage the competitor list with an API key.
image: https://sightprice.com/og/eyJ0IjoiSG90ZWwgUmF0ZSBTaG9wcGluZyBTb2Z0d2FyZSBmb3IgSW5kZXBlbmRlbnQgSG90ZWxzIiwicyI6IkhvdGVsIHJhdGUgc2hvcHBpbmcgc29mdHdhcmU6IHlvdXIgY29tcGV0aXRvcnPigJkgcHVibGljIHJhdGVzIGNoZWNrZWQgZXZlcnkgbW9ybmluZyBvbiBHb29nbGUgSG90ZWxzLCBhbGVydHMgYW5kIGEgUERGIHJlcG9ydC4gRmlyc3QgcHJpY2UgY2hlY2sgZnJlZSwgbm8gY2FyZC4iLCJ2Ijo1LCJoIjoiNDgxYTZjYzUxMmQ4In0.vdlYPDGMSXf6Op-8k3yJSw.png
layout: provider
mcp_servers:
- description: Remote MCP server at sightprice.com requiring an API key; 11 tools listed.
  name: SightPrice MCP Server
  slug: sightprice-mcp-server
modified: '2026-12-16'
name: SightPrice
nav: Providers
network: true
overview: 'SightPrice is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hotels, Hospitality, Rate Shopping, and Revenue Management.


  SightPrice''s developer surface includes authentication, documentation, pricing, engineering blog, signup flow, support, and 11 more developer resources.'
plans:
- name: SightPrice Plans Pricing
  plan_count: 3
  slug: sightprice-com-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 3
  name: SightPrice Rate Limits
  slug: sightprice-com-rate-limits
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    base: 29.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.23
  coverage:
    artifact_dirs: 11
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SightPrice Authentication
  slug: sightprice-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SightPrice Domain Security
  slug: sightprice-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sightprice-com
tags:
- Company
- Hotels
- Hospitality
- Rate Shopping
- Revenue Management
- Pricing
- MCP
- Travel
website: https://sightprice.com
---
