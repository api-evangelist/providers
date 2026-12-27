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
- group: auth
  href: https://artifacts.apis.io/nucom-group/well-known/nucom-group-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nucom-group-security.txt
- group: auth
  href: https://artifacts.apis.io/nucom-group/well-known/nucom-group-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nucom-group-www-security.txt
- group: agent
  href: https://artifacts.apis.io/nucom-group/well-known/nucom-group-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nucom-group-well-known.yml
- group: other
  href: https://artifacts.apis.io/nucom-group/hosts/nucom-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nucom-group-hosts.yml
- group: other
  href: https://artifacts.apis.io/nucom-group/vendors/nucom-group-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nucom-group-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.sevenventures.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.sevenventures.com/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/nucom-group/security/nucom-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nucom-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sevenventures.com/home
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.sevenventures.com/home
  - status: null
    url: https://forgeglobal.com/nucom-group_stock/
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: NuCom Group, founded in 2016 and headquartered in Unterfohring, Germany, is a strategic growth partner providing content, commerce, and operational expertise for digital consumer internet companies. It focuses on creating category leaders and accelerating growth of portfolio companies across various growth phases, emphasizing consumer internet business models. The firm offers a combination of strategic guidance, operational support, and market insight to help its partners scale and succeed in the competitive digital landscape.
image: https://mim.p7s1.io/pis/ld/6d9fzChLCVyZ-c1vEwXZAanB-DJ78rnq2V2gRWTHzVV6NywNWMSJCEGmZ4YSENP-WRL0b9lo2z78G9GAMZz3QRIIUrH7C_VDY_mHbF9etq5oVWGL73o-0lOvUs22cy7Ky2W20ewxkA/profile:original
layout: provider
modified: '2026-12-17'
name: NuCom Group
nav: Providers
network: true
overview: NuCom Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 28
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 7.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.99
  coverage:
    artifact_dirs: 6
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.0
  provenance:
    mcp: unknown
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
  name: NuCom Group Domain Security
  slug: nucom-group-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nucom-group
tags:
- Company
website: https://www.sevenventures.com/home
---
