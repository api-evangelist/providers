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
    mcp_server: platform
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
  score: 6.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API endpoints for Euphree as referenced on the site. No machine‑readable contract was found.
  name: Euphree API
  slug: euphree-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/euphree/llms/euphree-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/euphree-llms.txt
- group: agent
  href: https://artifacts.apis.io/euphree/mcp/euphree-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/euphree-mcp.yml
- group: agent
  href: https://artifacts.apis.io/euphree/well-known/euphree-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/euphree-well-known.yml
- group: other
  href: https://artifacts.apis.io/euphree/hosts/euphree-hosts.yml
  title: ''
  type: Hosts
  url: hosts/euphree-hosts.yml
- group: other
  href: https://artifacts.apis.io/euphree/vendors/euphree-vendors.yml
  title: ''
  type: Vendors
  url: vendors/euphree-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://euphree.com/pages/privacy-choices
- group: auth
  href: https://artifacts.apis.io/euphree/security/euphree-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/euphree-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://euphree.com/
created: '2026-12-01'
description: Euphree is an American electric bike company based in Houston, Texas, offering a range of premium e‑bikes such as the Cosmic Jay, Solar Sparrow, City Robin, and Stellar Falcon series. The brand emphasizes comfort, SGS certification, and USA‑based support with a five‑year warranty, extensive accessories, and a dealer network across the United States. Customers can browse models, accessories, and apparel online, register their bikes, and access resources like FAQs, warranty information, and shipping details directly through the euphree.com website.
image: http://euphree.com/cdn/shop/files/2_20999708-37ab-46f7-9b32-a9d785c8739f.png?crop=center&height=1200&v=1737941994&width=1200
layout: provider
mcp_servers:
- description: Remote MCP server at euphreee.myshopify.com.
  name: Euphree MCP Server
  slug: euphree-mcp-yml
modified: '2026-12-01'
name: Euphree
nav: Providers
network: true
overview: Euphree is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Electric Bikes, E-Commerce, Consumer Goods, USA, and Houston.
random_paper: 30
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 8.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.16
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.2
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Euphree Domain Security
  slug: euphree-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: euphree
tags:
- Electric Bikes
- E-Commerce
- Consumer Goods
- USA
- Houston
website: https://euphree.com/
---
