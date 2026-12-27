---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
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
  score: 11.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (streamable HTTP) for the Guest Logic hotel PMS. Tools set up a new property from its existing reports and read and change stays, availability, folios, payments, o
  name: Guest Logic MCP Server
  slug: guest-logic-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/guestlogic-ai/rate-limits/guestlogic-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/guestlogic-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/guestlogic-ai/plans/guestlogic-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/guestlogic-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/guestlogic-ai/conventions/guestlogic-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/guestlogic-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/guestlogic-ai/sandbox/guestlogic-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/guestlogic-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/guestlogic-ai/authentication/guestlogic-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/guestlogic-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/guestlogic-ai/scopes/guestlogic-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/guestlogic-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/guestlogic-ai/conformance/guestlogic-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/guestlogic-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/guestlogic-ai/llms/guestlogic-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/guestlogic-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/guestlogic-ai/well-known/guestlogic-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/guestlogic-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/guestlogic-ai/hosts/guestlogic-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/guestlogic-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/guestlogic-ai/integrations/guestlogic-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/guestlogic-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/guestlogic-ai/vendors/guestlogic-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/guestlogic-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/guestlogic-ai/security/guestlogic-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guestlogic-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://guestlogic.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://guestlogic.ai/connect
- group: start
  title: ''
  type: GettingStarted
  url: https://guestlogic.ai/connect
- group: commercial
  title: ''
  type: Pricing
  url: https://guestlogic.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://guestlogic.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://guestlogic.ai/terms
- group: company
  title: ''
  type: Blog
  url: https://guestlogic.ai/news
- group: company
  title: ''
  type: About
  url: https://guestlogic.ai/about
- group: start
  title: ''
  type: SignUp
  url: https://guestlogic.ai/#/signup
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://guestlogic.ai/privacy
created: '2026-12-24'
description: 'Guest Logic (Guest Logic LLC, Sarasota, Florida) is a cloud property management system (PMS) for independent hotels, motels and event spaces, covering front desk check-in and check-out, group blocks, rate calendars, housekeeping, the automatic night audit, reports, a sales CRM and hiring and HR. It is built to be set up and run by AI assistants: a remote MCP server at guestlogic.ai/mcp lets Claude, ChatGPT, Gemini and Grok read stays, availability, folios, occupancy and rates and make reservation, housekeeping and group changes, signing in with OAuth or an owner-made API key. Payments run through Stripe and Expedia and Booking.com through Channex.'
image: https://guestlogic.ai/og/guestlogic-og.png
layout: provider
mcp_servers:
- description: Remote MCP server at guestlogic.ai over streamable HTTP requiring OAuth; 84 tools listed.
  name: Guest Logic MCP Server
  slug: guest-logic
modified: '2026-12-24'
name: Guest Logic
nav: Providers
network: true
overview: 'Guest Logic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hospitality, Hotels, Property Management System, and MCP.


  Guest Logic''s developer surface includes sandbox, authentication, documentation, getting-started guide, pricing, engineering blog, signup flow, and 16 more developer resources.'
plans:
- name: Guest Logic Plans Pricing
  plan_count: 1
  slug: guestlogic-ai-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 12
  name: Guest Logic Rate Limits
  slug: guestlogic-ai-rate-limits
scopes:
- name: Guest Logic Scopes
  scope_count: 3
  slug: guestlogic-ai-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 15.1
      score: 33.9
      weight: 0.15
    base: 32.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.24
  coverage:
    artifact_dirs: 15
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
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
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Guest Logic Authentication
  slug: guestlogic-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Guest Logic Domain Security
  slug: guestlogic-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: guestlogic-ai
tags:
- Company
- Hospitality
- Hotels
- Property Management System
- MCP
- Travel
- Reservations
- AI Agents
website: https://guestlogic.ai/
---
