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
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 19.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation not publicly available; no machine‑readable spec discovered.
  name: Digital Brands Group API
  slug: digital-brands-group-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/dstld/llms/dstld-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dstld-llms.txt
- group: agent
  href: https://artifacts.apis.io/dstld/well-known/dstld-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dstld-well-known.yml
- group: other
  href: https://artifacts.apis.io/dstld/hosts/dstld-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dstld-hosts.yml
- group: other
  href: https://artifacts.apis.io/dstld/vendors/dstld-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dstld-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dstld/security/dstld-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dstld-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dstld.la/
coverage:
  checked: '2026-10-24'
  detail: No public machine‑readable API specification was found despite probing known hosts and documentation pages.
  evidence:
  - status: 0
    url: https://api.digitalbrandsgroup.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-24'
description: Digital Brands Group (DBG) is a modern retail and technology ecosystem reshaping the shopping experience. It combines apparel brands with a suite of technology tools, leveraging operational expertise to solve logistical challenges, expand addressable markets, and protect brand assets through eCommerce and retail platforms. DBG focuses on direct‑to‑consumer sales, brand authenticity, data security, and enhanced consumer engagement across its portfolio, including the premium denim brand DSTLD.
image: http://static1.squarespace.com/static/5aa6ea9cf2e6b1a8c4d739e5/t/5b46798c8a922d14ae9a76cd/1531345297483/dbg_logo.png?format=1500w
layout: provider
modified: '2026-10-24'
name: Digital Brands Group
nav: Providers
network: true
overview: Digital Brands Group is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Fashion, Technology, and E-Commerce.
random_paper: 19
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.33
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 4.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dstld/dstld-2026-11-03T131102.png
security:
- kind: domain-security
  name: Digital Brands Group Domain Security
  slug: dstld-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dstld
tags:
- Company
- Retail
- Fashion
- Technology
- E-Commerce
website: https://www.dstld.la/
---
