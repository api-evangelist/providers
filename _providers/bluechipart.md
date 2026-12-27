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
  href: https://artifacts.apis.io/bluechipart/hosts/bluechipart-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bluechipart-hosts.yml
- group: auth
  href: https://artifacts.apis.io/bluechipart/security/bluechipart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluechipart-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bluechipart.co
- group: docs
  title: ''
  type: Documentation
  url: https://bluechipart.co/about/
coverage:
  checked: '2026-09-29'
  detail: The site provides only HTML pages with no machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://bluechipart.co
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-29'
description: Bluechipart is an art dealer specializing in sourcing and selling high-value blue-chip artworks for collectors and dealers. They provide discreet, cost-effective transactions, expert consultation, and access to masterpieces by artists such as Picasso, Warhol, and Rothko, operating in the secondary art market.
image: https://bluechipart.co/wp-content/uploads/elementor/thumbs/Amadeo-r1cv9apndzuwjxg3aqin1ovbtt9b5wqjnvzstm26q0.png
layout: provider
modified: '2026-09-29'
name: Bluechipart
nav: Providers
network: true
overview: 'Bluechipart is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Art, Art Dealer, BlueChipArt, Secondary Market, and Collectors.


  Bluechipart''s developer surface includes documentation and 3 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 6.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.08
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bluechipart/bluechipart-2026-11-03T122039.png
security:
- kind: domain-security
  name: Bluechipart Domain Security
  slug: bluechipart-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bluechipart
tags:
- Art
- Art Dealer
- BlueChipArt
- Secondary Market
- Collectors
website: https://bluechipart.co
---
