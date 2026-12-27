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
  href: https://artifacts.apis.io/elvnelvn/llms/elvnelvn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elvnelvn-llms.txt
- group: other
  href: https://artifacts.apis.io/elvnelvn/hosts/elvnelvn-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elvnelvn-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://elvnelvn.in/press/
- group: auth
  href: https://artifacts.apis.io/elvnelvn/security/elvnelvn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elvnelvn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://elvnelvn.in
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://elvnelvn.in/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://elvnelvn.in/contact
- group: other
  title: ''
  type: Image
  url: https://elvnelvn.in/wp-content/uploads/2025/12/logo-Text-PNG.png
coverage:
  checked: '2026-12-13'
  detail: Elvnelvn is a consumer ice‑cream brand with no public developer program or API surface.
  evidence:
  - status: 200
    url: https://elvnelvn.in
  reason: tenant-only
  state: none
created: '2026-12-13'
description: Elvnelvn is a Bangalore‑based company producing clean‑label dairy and millet ice cream. Their products contain no added refined sugar, synthetic sweeteners, industrial stabilisers or emulsifiers, and are marketed as healthier alternatives with natural flavours and monk fruit sweetening. The brand emphasizes transparency, sustainability, and the use of real ingredients, positioning itself as the first Indian ice‑cream offering such clean‑label standards.
image: https://elvnelvn.in/wp-content/uploads/2025/12/logo-Text-PNG.png
layout: provider
modified: '2026-12-13'
name: Elvnelvn
nav: Providers
network: true
overview: Elvnelvn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ice Cream, Clean Label, Bangalore, and Dairy.
random_paper: 34
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 15.1
      score: 6.5
      weight: 0.15
    base: 7.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.12
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Elvnelvn Domain Security
  slug: elvnelvn-domain-security
  summary_line: TLSv1.3 · DMARC
slug: elvnelvn
tags:
- Company
- Ice Cream
- Clean Label
- Bangalore
- Dairy
website: https://elvnelvn.in
---
