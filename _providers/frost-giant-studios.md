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
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://frostgiant.com/privacy-policy/
- group: other
  href: https://artifacts.apis.io/frost-giant-studios/hosts/frost-giant-studios-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/frost-giant-studios-hosts.yml
- group: auth
  href: https://artifacts.apis.io/frost-giant-studios/security/frost-giant-studios-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frost-giant-studios-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.frostgiant.com
coverage:
  checked: '2026-12-18'
  detail: No machine-readable API specification was found on the provider's API host.
  evidence:
  - status: error
    url: https://api.frostgiant.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Frost Giant Studios is an independent game development studio based in Orange County, California. Their mission is to bring real-time strategy (RTS) games to a broader audience, exemplified by projects like Stormgate. The team includes veterans from StarCraft II, Warcraft III, and Blizzard Esports, focusing on cooperative gameplay, esports, and narrative-driven RTS experiences. They aim to innovate in the genre while engaging the community through feedback and transparent development processes.
image: https://frostgiant.com/wp-content/uploads/2021/03/VerticalLogo-350.png
layout: provider
modified: '2026-12-02'
name: Frost Giant Studios
nav: Providers
network: true
overview: Frost Giant Studios is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Game Development, Real-Time Strategy, PC Games, and Esports.
random_paper: 38
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 5.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.09
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 4.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/frost-giant-studios/frost-giant-studios-2026-12-08T210931.png
security:
- kind: domain-security
  name: Frost Giant Studios Domain Security
  slug: frost-giant-studios-domain-security
  summary_line: TLSv1.3 · DMARC
slug: frost-giant-studios
tags:
- Game Development
- Real-Time Strategy
- PC Games
- Esports
website: https://www.frostgiant.com
---
