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
  href: https://artifacts.apis.io/bep-co/hosts/bep-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bep-co-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sandbox.co.kr:443/terms/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sandbox.co.kr:443/terms/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://sandbox.co.kr:443/newsroom
- group: company
  title: ''
  type: Blog
  url: https://bep.co.kr:443/BLog/now
- group: auth
  href: https://artifacts.apis.io/bep-co/security/bep-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bep-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bep.co.kr:443
coverage:
  checked: '2026-12-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on the provider's hosts.
  evidence:
  - status: 404
    url: https://bep.co.kr/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-10'
description: BEP Co (bep.co.kr) is a Korean energy solutions company that aims to make the power market cleaner, cheaper and safer. The company develops and operates battery energy storage systems (BESS), solar projects, and other renewable energy assets across Korea. BEP Co provides services for power generation, storage, and distribution, targeting both corporate and utility customers. Their platform integrates advanced monitoring and management tools to optimize energy performance and support the transition to sustainable energy sources. The website highlights their projects, technology partners, and commitment to innovative clean‑energy solutions, positioning BEP Co as a key player in Korea’s growing renewable energy sector.
image: https://www.bep.co.kr/resources/images/sns.jpg
layout: provider
modified: '2026-12-10'
name: Bep Co
nav: Providers
network: true
overview: 'Bep Co is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Bep Co''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 7.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.15
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 41.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 7.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bep Co Domain Security
  slug: bep-co-domain-security
  summary_line: TLSv1.3 · HSTS
slug: bep-co
tags:
- Company
website: https://bep.co.kr:443
---
