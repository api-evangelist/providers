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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server (Streamable HTTP) exposing Intripp flight fares, price history, cheapest destinations, fare drops, city guides, researched venues and day-by-day walking routes as '
  name: Intripp MCP Server
  slug: intripp-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/intripp-io/plans/intripp-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/intripp-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/intripp-io/conventions/intripp-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/intripp-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/intripp-io/security/intripp-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/intripp-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/intripp-io/authentication/intripp-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/intripp-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/intripp-io/llms/intripp-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/intripp-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/intripp-io/well-known/intripp-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/intripp-io-security.txt
- group: agent
  href: https://artifacts.apis.io/intripp-io/well-known/intripp-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/intripp-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/intripp-io/hosts/intripp-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/intripp-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/intripp-io/security/intripp-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/intripp-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/intripp-io/security/intripp-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intripp-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://intripp.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://intripp.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://intripp.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://intripp.io/terms
- group: docs
  title: ''
  type: Documentation
  url: https://intripp.io/mcp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/intripp/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://intripp.io/privacy
created: '2026-12-25'
description: 'Intripp is a European travel product built by JustAero that combines flight price alerts for city breaks with ready day-by-day city plans for independent travelers: fare history and cheapest-month views per route, email alerts when a fare drops below a target, researched cafés and walking routes per city, a group trip cost splitter, and a free remote MCP server that lets AI agents query flight prices, fare drops and city guides.'
image: https://intripp.io/en/opengraph-image?e603ecae24591bc4
layout: provider
mcp_servers:
- description: Remote MCP server at intripp.io over streamable HTTP; 14 tools listed.
  name: Intripp MCP server
  slug: intripp
modified: '2026-12-25'
name: Intripp
nav: Providers
network: true
overview: 'Intripp is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Flights, Price Alerts, and City Guides.


  Intripp''s developer surface includes authentication, pricing, documentation, and 14 more developer resources.'
plans:
- name: Intripp Plans Pricing
  plan_count: 3
  slug: intripp-io-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Intripp Rate Limits
  slug: intripp-io-rate-limits
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 15.1
      score: 32.2
      weight: 0.15
    base: 27.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.66
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 85.0
    operational_transparency: 14.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Intripp Authentication
  slug: intripp-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Intripp Domain Security
  slug: intripp-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Intripp Vulnerability Disclosure
  slug: intripp-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: intripp-io
tags:
- Company
- Travel
- Flights
- Price Alerts
- City Guides
- MCP
- Trip Planning
website: https://intripp.io/
---
