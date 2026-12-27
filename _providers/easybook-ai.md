---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    consent_identity: signal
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Remote MCP connector for anyone booking: search businesses, services and free times without an account, and sign in with an EasyBook Account (OAuth) to see, book, reschedule or cancel bookings.'
  name: EasyBook MCP Server
  slug: easybook-mcp
- description: 'Remote MCP connector for business owners and staff, sign-in required: schedules, appointments, clients, services, venues, team, business reports, opening hours and closures, as far as the user role al'
  name: EasyBook for Business MCP Server
  slug: easybook-business-mcp
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/easybook-ai/changelog/easybook-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/easybook-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/easybook-ai/authentication/easybook-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/easybook-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/easybook-ai/scopes/easybook-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/easybook-ai-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.easybook.ai/
- group: design
  href: https://artifacts.apis.io/easybook-ai/lifecycle/easybook-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/easybook-ai-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/easybook-ai/llms/easybook-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/easybook-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/easybook-ai/well-known/easybook-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/easybook-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/easybook-ai/hosts/easybook-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/easybook-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/easybook-ai/integrations/easybook-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/easybook-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/easybook-ai/vendors/easybook-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/easybook-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://explore.easybook.ai/security
- group: docs
  title: ''
  type: APIReference
  url: https://docs.easybook.ai/partner/reference
- group: auth
  href: https://artifacts.apis.io/easybook-ai/security/easybook-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/easybook-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://easybook.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.easybook.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.easybook.ai/partner/getting-started
- group: company
  title: ''
  type: Blog
  url: https://blog.easybook.ai/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.easybook.ai/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://explore.easybook.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://easybook.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://easybook.ai/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://docs.easybook.ai/partner/reference/contact-support
- group: start
  title: ''
  type: SignUp
  url: https://partner.easybook.ai/auth/sign-up
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://docs.easybook.ai/account/privacy-data/download-data
created: '2026-12-24'
description: 'EasyBook AI is an appointment booking platform based in Albania: customers find local businesses (salons, barbers, clinics, fitness, wellness and more), compare reviews and book online, while businesses run their calendar, staff, classes, memberships and payments in EasyBook Partner. The suite also includes Bleta for events, EasyCalendar and a shared EasyBook Account. Developers and AI assistants reach it through two remote Model Context Protocol connectors secured with OAuth: one for searching and booking, one for business owners and staff.'
image: https://easybook.ai/api/og/card?locale=en
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.easybook.ai over streamable HTTP requiring OAuth.
  name: EasyBook MCP servers
  slug: easybook
modified: '2026-12-24'
name: EasyBook AI
nav: Providers
network: true
overview: 'EasyBook AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Appointment Booking, Scheduling, Beauty and Wellness, and MCP.


  EasyBook AI''s developer surface includes changelog, authentication, API reference, documentation, getting-started guide, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: EasyBook AI Plans Pricing
  plan_count: 0
  slug: easybook-ai-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: EasyBook AI Rate Limits
  slug: easybook-ai-rate-limits
scopes:
- name: EasyBook AI Scopes
  scope_count: 13
  slug: easybook-ai-scopes
  summary_line: 13 scopes
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    base: 28.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.78
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 38.1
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
  name: EasyBook AI Authentication
  slug: easybook-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: EasyBook AI Domain Security
  slug: easybook-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: easybook-ai
tags:
- Company
- Appointment Booking
- Scheduling
- Beauty and Wellness
- MCP
- OAuth
- Albania
website: https://easybook.ai/
---
