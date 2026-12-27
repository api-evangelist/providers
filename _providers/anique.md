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
api_count: 1
apis:
- description: GraphQL API for Anique services
  name: Anique GraphQL API
  slug: anique-graphql-api
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://anique.jp/feed/
- group: agent
  href: https://artifacts.apis.io/anique/llms/anique-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anique-llms.txt
- group: agent
  href: https://artifacts.apis.io/anique/well-known/anique-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anique-well-known.yml
- group: other
  href: https://artifacts.apis.io/anique/hosts/anique-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anique-hosts.yml
- group: other
  href: https://artifacts.apis.io/anique/vendors/anique-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anique-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://anique.jp/releases
- group: auth
  href: https://artifacts.apis.io/anique/security/anique-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anique-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anique.jp
- group: docs
  title: ''
  type: Documentation
  url: https://anique.jp/en/about/
- group: other
  title: ''
  type: Services
  url: https://anique.jp/en/services/
- group: other
  title: ''
  type: Shop
  url: https://shop.anique.jp
created: '2026-09-24'
description: Anique Inc. is a Japan‑based company that maximizes the value of intellectual property and brands through both real‑world and digital experiences. It operates Anique Shop, Anique Museum, AR and digital collection services, creating limited‑edition merchandise and virtual exhibitions that connect creators with global fans. The company emphasizes creative content, IP‑driven experiences, and supports creators in both physical and digital realms.
image: https://anique.jp/wp-content/uploads/2024/08/IMG_20240809_1922477112.jpg
layout: provider
modified: '2026-10-06'
name: Anique
nav: Providers
network: true
overview: 'Anique is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IP, Digital, Merchandise, and Japan.


  Anique''s developer surface includes changelog, documentation, and 9 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 11.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.1
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 73.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 9.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anique/anique-2026-10-11T094108.png
security:
- kind: domain-security
  name: Anique Domain Security
  slug: anique-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: anique
tags:
- Company
- IP
- Digital
- Merchandise
- Japan
website: https://anique.jp
---
