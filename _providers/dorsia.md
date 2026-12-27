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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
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
  score: 11.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Dorsia offers members access to impossible reservations, tables, and invite‑only cultural moments via its platform.
  name: Dorsia API
  slug: dorsia-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/dorsia/well-known/dorsia-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dorsia-security.txt
- group: agent
  href: https://artifacts.apis.io/dorsia/well-known/dorsia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dorsia-well-known.yml
- group: other
  href: https://artifacts.apis.io/dorsia/hosts/dorsia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dorsia-hosts.yml
- group: other
  href: https://artifacts.apis.io/dorsia/vendors/dorsia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dorsia-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dorsia.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.dorsia.com/restaurants/help
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dorsia.com/
- group: auth
  title: ''
  type: Security
  url: https://www.dorsia.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dorsia.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.dorsia.com/press
- group: auth
  href: https://artifacts.apis.io/dorsia/security/dorsia-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dorsia-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dorsia/security/dorsia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dorsia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dorsia.com/
coverage:
  checked: '2026-11-30'
  detail: API host https://api.dorsia.com returned 404 for common OpenAPI paths, and no documentation host was discovered.
  evidence:
  - status: 404
    url: https://api.dorsia.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Dorsia offers members access to impossible reservations, tables, and invite‑only cultural moments around the globe. In an age where spontaneity and access are the ultimate luxuries, Dorsia members can touch down in any destination, from global hubs to seasonal islands, and immediately tap in. The platform curates exclusive dining experiences, events, and travel opportunities, providing a seamless booking experience for high‑net‑worth individuals seeking unparalleled access.
image: https://www.dorsia.com/og.jpg
layout: provider
modified: '2026-11-30'
name: Dorsia
nav: Providers
network: true
overview: 'Dorsia is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Membership, Reservations, Luxury, Hospitality, and Event.


  Dorsia''s developer surface includes support and 12 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.01
      facet: regulatory
      mean: 15.1
      score: 28.5
      weight: 0.15
    base: 14.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.4
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 69.6
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dorsia Domain Security
  slug: dorsia-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Dorsia Vulnerability Disclosure
  slug: dorsia-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dorsia
tags:
- Membership
- Reservations
- Luxury
- Hospitality
- Event
website: https://www.dorsia.com/
---
