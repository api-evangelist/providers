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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/jays/security/jays-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jays-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jaysheadphones.com
- group: company
  title: ''
  type: Blog
  url: https://jaysheadphones.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://jaysheadphones.com/pages/customer-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jaysheadphones.com/pages/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jaysheadphones.com/pages/terms-of-use
- group: agent
  href: https://artifacts.apis.io/jays/well-known/jays-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jays-well-known.yml
- group: agent
  href: https://artifacts.apis.io/jays/mcp/jays-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jays-mcp.yml
- group: agent
  href: https://artifacts.apis.io/jays/llms/jays-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jays-llms.txt
created: '2026-07-17'
description: 'JAYS is a Swedish consumer audio brand founded in 2006 by Jens and Johan, headquartered in Sweden and owned by the Northbaze Group AB. It designs and sells wireless and wired headphones, true-wireless earbuds, Bluetooth and multiroom speakers, and audio accessories, sold direct-to-consumer through a Shopify storefront at jaysheadphones.com. JAYS publishes no first-party developer API; its only machine-accessible surface is the Shopify-provided agent-commerce layer: a Universal Commerce Protocol (UCP) merchant profile with a hosted MCP shopping endpoint, Customer Account OpenID Connect / OAuth discovery documents, and an llms.txt. This profile was surfaced as a Creandum portfolio/commitment lead and enriched by the API Evangelist pipeline.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jays.png
layout: provider
mcp_servers:
- description: Remote MCP server at jays-swe.myshopify.com over HTTP.
  name: Jays MCP Server
  slug: jays-ucp-shopping
modified: '2026-07-20'
name: Jays
nav: Providers
network: true
overview: 'Jays is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Audio, Headphones, and Consumer Electronics.


  Jays'' developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 15.1
      score: 10.4
      weight: 0.15
    base: 8.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.53
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 3.5
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 7.5
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jays/jays-2026-08-07T170955.png
security:
- kind: domain-security
  name: Jays Domain Security
  slug: jays-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jays
tags:
- Company
- Consumer
- Audio
- Headphones
- Consumer Electronics
- E-Commerce
- Agentic Commerce
website: https://jaysheadphones.com
---
