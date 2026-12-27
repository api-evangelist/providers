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
  href: https://artifacts.apis.io/mirmiles-com/hosts/mirmiles-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mirmiles-com-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: http://en.mirmiles.com/news/18.html
- group: auth
  href: https://artifacts.apis.io/mirmiles-com/security/mirmiles-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mirmiles-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://en.mirmiles.com/
coverage:
  checked: '2026-12-22'
  detail: No machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract was found despite probing known API hosts.
  evidence:
  - status: 0
    url: http://api.mirmiles.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: 'Miracle Miles is a globally leading technology-driven footwear brand group with over 900 employees worldwide. Recognized for three consecutive years as a "Hurun Global Gazelle Company," the company generated over RMB 6 billion in revenue in 2025. It owns proprietary brands including Dream Pairs, Dream Pairs Kids, Bruno Marc, Nortiv-8, and ALLSWIFIT, covering women’s, men’s, children’s, outdoor, and athletic footwear. Dream Pairs is the #1 fashion women’s shoe brand on Amazon, and Bruno Marc ranks among the top three sellers on Amazon US. Nortiv-8 achieved sales growth exceeding 200% for two consecutive years. The company serves over 40 million overseas customers across North America, Europe, Asia, and other regions.'
layout: provider
modified: '2026-12-21'
name: Miracle Miles
nav: Providers
network: true
overview: Miracle Miles is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Footwear, Brands, and Supply Chain.
random_paper: 30
score:
  band: minimal
  composite: 1.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 3.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.65
  coverage:
    artifact_dirs: 6
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 37.5
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Miracle Miles Domain Security
  slug: mirmiles-com-domain-security
  summary_line: TLSv1.2 · DMARC
slug: mirmiles-com
tags:
- Footwear
- Brands
- Supply Chain
website: http://en.mirmiles.com/
---
