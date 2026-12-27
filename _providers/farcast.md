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
- group: other
  href: https://artifacts.apis.io/farcast/hosts/farcast-hosts.yml
  title: ''
  type: Hosts
  url: hosts/farcast-hosts.yml
- group: other
  href: https://artifacts.apis.io/farcast/vendors/farcast-vendors.yml
  title: ''
  type: Vendors
  url: vendors/farcast-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.lever.co/
- group: auth
  href: https://artifacts.apis.io/farcast/security/farcast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/farcast-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.farcast.com/
- group: company
  title: ''
  type: Careers
  url: https://jobs.lever.co/Farcast
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/farcast-utvate/
created: '2026-12-16'
description: Farcast Corporation (formerly UTVate) builds advanced SATCOM user terminals with the stated mission of enabling global access to satellite internet. Its proprietary Flat Panel Antennas use phased-array, electronically beam-scanned (AESA) technology to compensate for satellite and user motion, reducing size, weight, power and cost for GEO and LEO terminals used on cars, aircraft and fixed sites. Backed by Y Combinator, with investments from Telesat, Lockheed Martin and Gogo. The company publishes no public API, developer portal or documentation on its site.
image: https://images.squarespace-cdn.com/content/v1/668ed05c0899c21dde61b97e/c4ecab5c-31c4-4efe-9997-4c8fdab8d5df/favicon.ico?format=100w
layout: provider
modified: '2026-12-16'
name: Farcast
nav: Providers
network: true
overview: 'Farcast is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Satellite Communications, SATCOM, Phased Array Antennas, and Aerospace.


  Farcast''s developer surface includes documentation and 6 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.7
      facet: regulatory
      mean: 20.4
      score: 2.4
      weight: 0.15
    base: 6.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.98
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 2.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Farcast Domain Security
  slug: farcast-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: farcast
tags:
- Company
- Satellite Communications
- SATCOM
- Phased Array Antennas
- Aerospace
- Hardware
- Telecommunications
website: https://www.farcast.com/
---
