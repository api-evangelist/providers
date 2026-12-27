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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/meizu/well-known/meizu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meizu-well-known.yml
- group: other
  href: https://artifacts.apis.io/meizu/hosts/meizu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/meizu-hosts.yml
- group: start
  title: ''
  type: Sandbox
  url: https://app.meizu.com/apps/console/personal
- group: docs
  title: ''
  type: Documentation
  url: https://developer.meizu.com/
- group: auth
  href: https://artifacts.apis.io/meizu/security/meizu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meizu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meizu.com
coverage:
  checked: '2026-12-14'
  detail: No public developer documentation or API specifications are available on Meizu's sites.
  evidence:
  - status: 200
    url: https://developer.meizu.com
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: Meizu is a Chinese consumer electronics company best known for its smartphones, smart accessories, and digital lifestyle products. Founded in 2003, Meizu has grown into a prominent brand offering a range of devices including the Meizu series of Android phones, the Meizu Pro series, and various wearables and IoT products. The company operates an online store and provides services such as product support, community forums, and software updates, positioning itself as an innovative player in the mobile and smart device market.
image: https://fms.res.meizu.com/dms/2022/07/04/359f9dd5-2036-41d5-b6af-7afa0b689584.jpg
layout: provider
modified: '2026-12-14'
name: Meizu
nav: Providers
network: true
overview: 'Meizu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electronics, Smartphones, Consumer Tech, and China.


  Meizu''s developer surface includes sandbox, documentation, and 4 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 8.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.85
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
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Meizu Domain Security
  slug: meizu-domain-security
  summary_line: TLSv1.3
slug: meizu
tags:
- Company
- Electronics
- Smartphones
- Consumer Tech
- China
website: https://meizu.com
---
