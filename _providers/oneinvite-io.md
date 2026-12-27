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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: near-conformant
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
  score: 27.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The official hosted MCP server for OneInvite over Streamable HTTP. Its tools read and manage events, digital invitations, guests and RSVPs, seating plans, photos and face clusters, CMYK print suites, '
  name: OneInvite MCP Server
  slug: oneinvite-mcp
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/oneinvite-io/rate-limits/oneinvite-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oneinvite-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oneinvite-io/plans/oneinvite-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oneinvite-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/oneinvite-io/conventions/oneinvite-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oneinvite-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/oneinvite-io/security/oneinvite-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/oneinvite-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/oneinvite-io/authentication/oneinvite-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oneinvite-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/oneinvite-io/scopes/oneinvite-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/oneinvite-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/oneinvite-io/llms/oneinvite-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oneinvite-io-llms.txt
- group: other
  href: https://artifacts.apis.io/oneinvite-io/a2a/oneinvite-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/oneinvite-io-a2a.yml
- group: auth
  href: https://artifacts.apis.io/oneinvite-io/well-known/oneinvite-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oneinvite-io-security.txt
- group: agent
  href: https://artifacts.apis.io/oneinvite-io/well-known/oneinvite-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oneinvite-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/oneinvite-io/hosts/oneinvite-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/oneinvite-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/oneinvite-io/vendors/oneinvite-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/oneinvite-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://oneinvite.io/
- group: auth
  href: https://artifacts.apis.io/oneinvite-io/security/oneinvite-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/oneinvite-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/oneinvite-io/security/oneinvite-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oneinvite-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://oneinvite.io/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://oneinvite.io/pricing/
- group: start
  title: ''
  type: Login
  url: https://oneinvite.io/dashboard/
- group: start
  title: ''
  type: SignUp
  url: https://oneinvite.io/dashboard/?start=1
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oneinvite.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oneinvite.io/privacy/
- group: operate
  title: ''
  type: Support
  url: https://oneinvite.io/contact/
- group: company
  title: ''
  type: About
  url: https://oneinvite.io/about/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://oneinvite.io/privacy/
- group: other
  title: ''
  type: Subprocessors
  url: https://oneinvite.io/privacy/
created: '2026-12-25'
description: OneInvite is an event platform operated from Switzerland that covers the whole life of an event, from printed and digital invitations through RSVPs, seating plans and seat finding to face-matched photo delivery after the event, behind one link and QR code per event. It serves weddings, children's birthdays, christenings, company events and holidays in eight languages, and offers an official hosted Model Context Protocol server at oneinvite.io/mcp, secured with OAuth 2.1, that gives AI assistants the same capabilities as the host dashboard.
image: https://oneinvite.io/site/img/home/og-card-1200x630.webp
layout: provider
mcp_servers:
- description: Remote MCP server at oneinvite.io over streamable HTTP requiring OAuth; 14 tools listed.
  name: OneInvite MCP
  slug: oneinvite
modified: '2026-12-25'
name: OneInvite
nav: Providers
network: true
overview: 'OneInvite is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Event, Invitations, RSVP, and Seating.


  OneInvite''s developer surface includes authentication, documentation, pricing, signup flow, support, and 20 more developer resources.'
plans:
- name: OneInvite Plans Pricing
  plan_count: 5
  slug: oneinvite-io-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: OneInvite Rate Limits
  slug: oneinvite-io-rate-limits
scopes:
- name: OneInvite Scopes
  scope_count: 3
  slug: oneinvite-io-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.52
      facet: regulatory
      mean: 15.1
      score: 45.2
      weight: 0.15
    base: 29.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.19
  coverage:
    artifact_dirs: 15
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: OneInvite Authentication
  slug: oneinvite-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: OneInvite Domain Security
  slug: oneinvite-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: OneInvite Vulnerability Disclosure
  slug: oneinvite-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: oneinvite-io
tags:
- Company
- Event
- Invitations
- RSVP
- Seating
- Photos
- Weddings
- MCP
website: https://oneinvite.io/
---
