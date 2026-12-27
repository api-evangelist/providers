---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public, read-only remote MCP server (Streamable HTTP) for finding nearby Colorado ski and bike tunes on GearFix. Its find_nearby_tunes tool takes a supported city or customer-permitted coordinates and
  name: GearFix MCP Server
  slug: gearfix-mcp
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/gearfix-io/conventions/gearfix-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gearfix-io-conventions.yml
- group: other
  href: https://artifacts.apis.io/gearfix-io/hosts/gearfix-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gearfix-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/gearfix-io/vendors/gearfix-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/gearfix-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gearfix-io/security/gearfix-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gearfix-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gearfix.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gearfix.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gearfix.io/terms
- group: start
  title: ''
  type: SignUp
  url: https://gearfix.io/sign-up
- group: docs
  title: ''
  type: Documentation
  url: https://gearfix.io/mcp
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://gearfix.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://gearfix.io/privacy
created: '2026-12-25'
description: GearFix (GearFix LLC) is a booking marketplace for bike, ski and snowboard service on Colorado's Front Range, serving Denver, Broomfield, Boulder, Wheat Ridge, Brighton and Littleton. Customers request service for each piece of gear, a local mechanic confirms the scope, timing and final price before work starts, and payment happens when the work is complete. GearFix publishes a public remote MCP server, listed in the official MCP registry as io.gearfix/tunes, that lets AI assistants find nearby ski or bike tunes with listed prices, live drop-off availability and booking links, without authentication.
layout: provider
mcp_servers:
- description: Remote MCP server at gearfix.io; 1 tool listed.
  name: GearFix MCP Server
  slug: gearfix-discovery
modified: '2026-12-25'
name: GearFix
nav: Providers
network: true
overview: 'GearFix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Bike Repair, Ski Tuning, and Outdoor Recreation.


  GearFix''s developer surface includes signup flow, documentation, and 9 more developer resources.'
plans:
- name: GearFix Plans Pricing
  plan_count: 0
  slug: gearfix-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: GearFix Rate Limits
  slug: gearfix-io-rate-limits
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 13.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.02
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 65.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: GearFix Domain Security
  slug: gearfix-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gearfix-io
tags:
- Company
- Marketplace
- Bike Repair
- Ski Tuning
- Outdoor Recreation
- Local Services
- Booking
- MCP
- Colorado
website: https://gearfix.io/
---
