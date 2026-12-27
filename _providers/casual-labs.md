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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/casual-labs/hosts/casual-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/casual-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/casual-labs/vendors/casual-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/casual-labs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/casual-labs/security/casual-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/casual-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasdaqprivatemarket.com/
coverage:
  checked: '2026-10-07'
  detail: Casual Labs website provides only game information and no developer API program.
  evidence:
  - status: 200
    url: https://casuallabs.com/wp/
  reason: no-developer-program
  state: none
created: '2026-10-07'
description: Casual Labs is an independent game studio based in University City, Missouri, founded in 2012 by Edward Brown. The studio creates casual puzzle games such as Paint it Back, available on Android, iOS, Steam, and Amazon devices. Their website hosts a press page, game listings, and contact information. The company focuses on physics‑based, humor‑driven games and engages with the indie gaming community.
layout: provider
modified: '2026-10-07'
name: Casual Labs
nav: Providers
network: true
overview: Casual Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Indie Games, Game Development, Missouri, and Puzzle Games.
random_paper: 16
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.69
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 2.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/casual-labs/casual-labs-2026-11-03T123502.png
security:
- kind: domain-security
  name: Casual Labs Domain Security
  slug: casual-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: casual-labs
tags:
- Company
- Indie Games
- Game Development
- Missouri
- Puzzle Games
- Indie Studio
website: https://www.nasdaqprivatemarket.com/
---
