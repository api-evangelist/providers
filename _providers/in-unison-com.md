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
  href: https://artifacts.apis.io/in-unison-com/hosts/in-unison-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/in-unison-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/in-unison-com/vendors/in-unison-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/in-unison-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unison.co/privacy
- group: auth
  href: https://artifacts.apis.io/in-unison-com/security/in-unison-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/in-unison-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.in-unison.com/
coverage:
  checked: '2026-12-17'
  detail: No public API documentation or machine-readable contract was found on the provider's sites.
  evidence:
  - status: 404
    url: https://api.in-unison.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: UNISON is a series‑A stage company based in Mountain View, California that develops hardware and software tools for engineers, designers, researchers and scientists. The team works on complex problems in hardware design, artificial intelligence, graphics, audio, and software operation, creating technology that is useful rather than pervasive.
image: https://unison.co/og.jpg
layout: provider
modified: '2026-12-17'
name: UNISON
nav: Providers
network: true
overview: UNISON is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Virtual Reality, Metaverse, Startups, and Y Combinator.
random_paper: 12
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.44
  coverage:
    artifact_dirs: 7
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: UNISON Domain Security
  slug: in-unison-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: in-unison-com
tags:
- Company
- Virtual Reality
- Metaverse
- Startups
- Y Combinator
website: https://www.in-unison.com/
---
