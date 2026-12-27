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
  score: 24.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server for Throxy Calendar, which books qualified meetings onto Google or Microsoft calendars against real availability and tracks reschedules, declines and no-shows. It '
  name: Throxy Calendar MCP Server
  slug: throxy-calendar-mcp
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/throxy/authentication/throxy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/throxy-authentication.yml
- group: auth
  href: https://artifacts.apis.io/throxy/scopes/throxy-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/throxy-scopes.yml
- group: agent
  href: https://artifacts.apis.io/throxy/well-known/throxy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/throxy-well-known.yml
- group: other
  href: https://artifacts.apis.io/throxy/hosts/throxy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/throxy-hosts.yml
- group: other
  href: https://artifacts.apis.io/throxy/vendors/throxy-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/throxy-vendors.yml
- group: auth
  href: https://artifacts.apis.io/throxy/security/throxy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/throxy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://throxy.com/
- group: company
  title: ''
  type: Blog
  url: https://throxy.com/resources/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://throxy.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://throxy.com/terms
- group: start
  title: ''
  type: Login
  url: https://calendar.throxy.com/login
- group: company
  title: ''
  type: Careers
  url: https://careers.throxy.com/
- group: company
  title: ''
  type: Partners
  url: https://partners.throxy.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/throxy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://throxy.com/privacy-policy
created: '2026-12-24'
description: 'Throxy is a Y Combinator-backed, London-based outbound sales company that books qualified meetings with hard-to-reach buyers in traditional industries: its tech team builds lead lists of decision-makers that conventional databases miss, and specialist SDRs cold call and email them, with clients paying when meetings happen. Its Throxy Calendar product puts booked meetings onto a customer''s Google or Microsoft calendar and exposes an OAuth-protected remote MCP server for bookings, booking types, availability, hosts and organizations.'
image: https://framerusercontent.com/assets/kpU7etHYjd2qMlpApqsP9wEYnY.png
layout: provider
mcp_servers:
- description: Remote MCP server at calendar.throxy.com over streamable HTTP requiring OAuth.
  name: Throxy Calendar MCP server
  slug: throxy-calendar
modified: '2026-12-24'
name: Throxy
nav: Providers
network: true
overview: 'Throxy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales, Outbound Sales, Lead Generation, and Meeting Booking.


  Throxy''s developer surface includes authentication, engineering blog, and 13 more developer resources.'
plans:
- name: Throxy Plans Pricing
  plan_count: 0
  slug: throxy-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Throxy Rate Limits
  slug: throxy-rate-limits
scopes:
- name: Throxy Scopes
  scope_count: 10
  slug: throxy-scopes
  summary_line: 10 scopes
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    base: 15.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.47
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 68.3
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Throxy Authentication
  slug: throxy-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Throxy Domain Security
  slug: throxy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: throxy
tags:
- Company
- Sales
- Outbound Sales
- Lead Generation
- Meeting Booking
- Calendar
- MCP
website: https://throxy.com/
---
