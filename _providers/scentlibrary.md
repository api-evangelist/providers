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
    mcp_server: documented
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
  score: 7.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/scentlibrary/llms/scentlibrary-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scentlibrary-llms.txt
- group: agent
  href: https://artifacts.apis.io/scentlibrary/mcp/scentlibrary-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/scentlibrary-mcp.yml
- group: agent
  href: https://artifacts.apis.io/scentlibrary/well-known/scentlibrary-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scentlibrary-well-known.yml
- group: other
  href: https://artifacts.apis.io/scentlibrary/hosts/scentlibrary-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/scentlibrary-hosts.yml
- group: other
  href: https://artifacts.apis.io/scentlibrary/vendors/scentlibrary-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/scentlibrary-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scentlibrary.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scentlibrary.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://scentlibrary.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/scentlibrary/security/scentlibrary-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scentlibrary-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scentlibrary.com
created: '2026-12-21'
description: Scentlibrary is an online retailer specializing in hand‑poured scented candles and fragrance accessories. Based in Laurel, Mississippi, the company curates collections inspired by adventures, architecture, travel, and seasonal themes. Their catalog includes a wide range of candle scents, wax melts, and related gifts, each crafted with a focus on quality ingredients and distinctive aromas. The brand emphasizes artisanal craftsmanship and offers a shopping experience through their e‑commerce website, providing detailed product stories and a commitment to sustainable sourcing.
image: http://scentlibrary.com/cdn/shop/files/ScentLibrary_logo_01_8fb52f8b-c3f3-4d95-8f57-46c88df6917a.png?v=1696880575
layout: provider
mcp_servers:
- description: Remote MCP server at scentlibrary.com.
  name: Scentlibrary MCP Server
  slug: scentlibrary-mcp-yml
modified: '2026-12-21'
name: Scentlibrary
nav: Providers
network: true
overview: Scentlibrary is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Candles, Fragrance, and Retail.
random_paper: 18
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.74
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Scentlibrary Domain Security
  slug: scentlibrary-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scentlibrary
tags:
- Company
- E-Commerce
- Candles
- Fragrance
- Retail
website: https://scentlibrary.com
---
