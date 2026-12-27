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
  href: https://artifacts.apis.io/crazyduck/hosts/crazyduck-hosts.yml
  title: ''
  type: Hosts
  url: hosts/crazyduck-hosts.yml
- group: other
  href: https://artifacts.apis.io/crazyduck/vendors/crazyduck-vendors.yml
  title: ''
  type: Vendors
  url: vendors/crazyduck-vendors.yml
- group: other
  title: ''
  type: x-coverage
  url: https://www.crazyduck.net
- group: auth
  href: https://artifacts.apis.io/crazyduck/security/crazyduck-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crazyduck-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.crazyduck.net
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.crazyduck.net
  - status: 403
    url: https://equityzen.com/company/crazyduck
  reason: no-developer-program
  state: none
created: '2026-10-11'
description: CrazyDuck is an adult-oriented social networking platform based in Poland, offering a space for real conversations and connections among adults over 18. The service emphasizes privacy, profile verification, and a censorship-free environment where users can meet new people locally or globally. With over 350,000 active members, CrazyDuck provides features such as secure messaging, profile safety tools, and community guidelines to foster authentic interactions. The platform is accessible via web and mobile apps, focusing on user-driven experiences and safe, genuine connections.
image: https://www.crazyduck.net/opengraph-image?f746ec0e1652d52a
layout: provider
modified: '2026-10-11'
name: Crazyduck
nav: Providers
network: true
overview: Crazyduck is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Social, Dating, Adult, Community, and Poland.
random_paper: 16
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.05
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - poland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 3.1
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/crazyduck/crazyduck-2026-11-03T125532.png
security:
- kind: domain-security
  name: Crazyduck Domain Security
  slug: crazyduck-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: crazyduck
tags:
- Social
- Dating
- Adult
- Community
- Poland
website: https://www.crazyduck.net
---
