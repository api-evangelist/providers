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
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/plantio/mcp/plantio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/plantio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/plantio/well-known/plantio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plantio-well-known.yml
- group: other
  href: https://artifacts.apis.io/plantio/hosts/plantio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/plantio-hosts.yml
- group: other
  href: https://artifacts.apis.io/plantio/vendors/plantio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/plantio-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://plantio.co.jp/
- group: company
  title: ''
  type: About
  url: https://plantio.co.jp/about/
- group: other
  title: ''
  type: Leadership
  url: https://plantio.co.jp/team/
- group: company
  title: ''
  type: Newsroom
  url: https://plantio.co.jp/news/
- group: operate
  title: ''
  type: Support
  url: https://plantio.co.jp/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plantio.co.jp/privacy/
- group: other
  title: ''
  type: Product
  url: https://grow-agritainment.com/
- group: other
  title: ''
  type: Store
  url: https://store.grow-agritainment.com/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/PlantioI
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UC3x7LFcLNn2eZA4r0d-jpbw
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/grow_by_plantio
- group: auth
  href: https://artifacts.apis.io/plantio/security/plantio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plantio-domain-security.yml
created: '2026-12-19'
description: PLANTIO, Inc. (プランティオ株式会社) is a Tokyo-based agritech company, founded in June 2015 and headquartered in Shibuya, that develops "grow", an IoT- and AI-powered vegetable cultivation guidance system with agri-sensors and a companion app. It plans, installs and operates grow-equipped urban smart community farms for real-estate developers, retailers and municipalities, offers home urban-farming services, food and farming education programs, and GX and TNFD reporting support under its "agritainment" concept.
image: https://plantio.co.jp/wp-content/uploads/2022/10/ogp_plantio.png
layout: provider
mcp_servers:
- description: Universal Commerce Protocol (UCP) MCP server for PLANTIO's grow ONLINE STORE, a Shopify storefront. Exposes catalog search, product lookup, store Q&A, cart, checkout and order tools. The server is pla
  name: grow ONLINE STORE UCP MCP (Shopify)
  slug: grow-online-store-ucp-mcp-shopify
modified: '2026-12-23'
name: PLANTIO
nav: Providers
network: true
overview: 'PLANTIO is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, AgTech, IoT, and Urban Farming.


  PLANTIO''s developer surface includes support, YouTube channel, and 14 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 8.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.6
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PLANTIO Domain Security
  slug: plantio-domain-security
  summary_line: TLSv1.3
slug: plantio
tags:
- Company
- Agriculture
- AgTech
- IoT
- Urban Farming
- Sustainability
- Japan
website: https://plantio.co.jp/
---
