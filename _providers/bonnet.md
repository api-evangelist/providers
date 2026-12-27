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
  title: OVO Energy
  type: ParentCompany
  url: https://apis.io/providers/ovo-energy/
- group: auth
  href: https://artifacts.apis.io/bonnet/security/bonnet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bonnet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.joinbonnet.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.joinbonnet.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.joinbonnet.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.joinbonnet.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.joinbonnet.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://bonnet.upvoty.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bonnet/
created: '2026-07-17'
description: Bonnet is a UK-based electric vehicle (EV) charging app that aggregates multiple charging networks into a single platform, letting drivers find, access, and pay for chargers across Europe through one membership. Headquartered in Bristol and acquired by OVO Energy, it gives consumers real-time charger status, route planning, membership plans with per-charge savings, and weekly charging-credit rewards, while offering charge point operator (CPO) and fleet solutions with white-label integration for businesses. Surfaced as a portfolio company of gv and lightspeed-venture-partners and added to the API Evangelist network. Bonnet publishes a consumer mobile app but no public developer API at this time.
image: https://cdn.prod.website-files.com/62502f3a74f84b70fe446876/64662fb9729c225408215165_logo-bonnet-black.svg
layout: provider
modified: '2026-07-18'
name: Bonnet
nav: Providers
network: true
overview: 'Bonnet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Electric Vehicles, EV Charging, and Energy.


  Bonnet''s developer surface includes pricing, engineering blog, support, and 6 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 13.2
      score: 0.9
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.92
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bonnet/bonnet-2026-07-25T203556.png
security:
- kind: domain-security
  name: Bonnet Domain Security
  slug: bonnet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bonnet
tags:
- Company
- Consumer
- Electric Vehicles
- EV Charging
- Energy
- Mobility
- Transportation
- Sustainability
website: https://www.joinbonnet.com
---
