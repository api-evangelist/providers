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
  band: human-only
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
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/ticketglide-com/llms/ticketglide-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ticketglide-com-llms.txt
- group: other
  href: https://artifacts.apis.io/ticketglide-com/hosts/ticketglide-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ticketglide-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ticketglide-com/vendors/ticketglide-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ticketglide-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ticketglide.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ticketglide.com/privacy
- group: auth
  href: https://artifacts.apis.io/ticketglide-com/security/ticketglide-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ticketglide-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ticketglide.com/
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was discovered despite probing known hosts.
  evidence:
  - status: 404
    url: https://api.ticketglide.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: TicketGlide is a global travel platform offering tickets for tours, attractions, food tours, day trips, cruises, and shows worldwide. It provides free cancellation on most experiences, a pay‑later option, and a comprehensive search across 400,000+ activities, helping travelers plan and book memorable trips with ease.
image: https://ticketglide.com/brand/ticketglide-share-1200x630.jpg
layout: provider
modified: '2026-11-26'
name: TicketGlide
nav: Providers
network: true
overview: TicketGlide is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Ticketing, Tours, Activities, and Booking.
random_paper: 5
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.95
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TicketGlide Domain Security
  slug: ticketglide-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ticketglide-com
tags:
- Travel
- Ticketing
- Tours
- Activities
- Booking
website: https://ticketglide.com/
---
