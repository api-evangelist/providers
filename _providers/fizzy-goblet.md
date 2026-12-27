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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/fizzy-goblet/llms/fizzy-goblet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fizzy-goblet-llms.txt
- group: agent
  href: https://artifacts.apis.io/fizzy-goblet/well-known/fizzy-goblet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fizzy-goblet-well-known.yml
- group: other
  href: https://artifacts.apis.io/fizzy-goblet/hosts/fizzy-goblet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fizzy-goblet-hosts.yml
- group: other
  href: https://artifacts.apis.io/fizzy-goblet/vendors/fizzy-goblet-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fizzy-goblet-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://global.fizzygoblet.com/blogs/news
- group: company
  title: ''
  type: Blog
  url: https://global.fizzygoblet.com/blogs/blog
- group: auth
  href: https://artifacts.apis.io/fizzy-goblet/security/fizzy-goblet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fizzy-goblet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://global.fizzygoblet.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://global.fizzygoblet.com/
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: Fizzy Goblet designs and sells handcrafted Indian footwear and bags for women. The product range includes juttis, heels, loafers, sandals, sneakers, and a variety of bags such as potlis, sling bags, tote bags, and wallets. The brand targets a modern, global audience seeking Indian‑inspired accessories.
image: http://global.fizzygoblet.com/cdn/shop/files/Flip_Flop_global_desktop_banner_a485efa2-a099-401a-9d99-de065f0d158f.jpg?crop=center&height=1200&v=1750326869&width=1200
layout: provider
modified: '2026-12-16'
name: Fizzy Goblet
nav: Providers
network: true
overview: 'Fizzy Goblet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Footwear, Bags, Handcrafted, Indian, and Women.


  Fizzy Goblet''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 6.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.33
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
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 4.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fizzy Goblet Domain Security
  slug: fizzy-goblet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fizzy-goblet
tags:
- Footwear
- Bags
- Handcrafted
- Indian
- Women
website: https://global.fizzygoblet.com/
---
