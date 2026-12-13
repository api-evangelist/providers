---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    mcp_server: platform
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.6
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/activeon8016/plans/activeon8016-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/activeon8016-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/activeon8016/rate-limits/activeon8016-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/activeon8016-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/activeon8016/security/activeon8016-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/activeon8016-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.activon-global.com/
- group: company
  title: ''
  type: Website
  url: https://www.activon.kr/
- group: company
  title: ''
  type: Blog
  url: https://www.activon-global.com/blog
- group: agent
  href: https://artifacts.apis.io/activeon8016/llms/activeon8016-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/activeon8016-llms.txt
- group: agent
  href: https://artifacts.apis.io/activeon8016/mcp/activeon8016-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/activeon8016-mcp.yml
- group: design
  href: https://artifacts.apis.io/activeon8016/conformance/activeon8016-conformance.yml
  title: ''
  type: Conformance
  url: conformance/activeon8016-conformance.yml
created: '2026-09-06'
description: 'ACTIVON Co., Ltd. (엑티브온) is a South Korean green-biotechnology materials company founded in 2009 and headquartered in Suwon, Gyeonggi-do, that develops and manufactures cosmetic ingredients and micro-encapsulation technology — skin-safe preservative alternatives, multifunctional actives, emollients, humectants and bio-converted ingredients — alongside functional pigment lines (EnergiON heat-storage, Thermon thermochromic, Photon, Fragron, Memorion, MultiON) sold into textiles, coatings, plastics and cosmetics. It is a specialty-materials manufacturer, not a software vendor: it publishes no developer portal, no API reference and no machine-readable API contract. Its only machine-readable agent surface is the Wix-platform site MCP endpoint and llms.txt served on its corporate site, both probed live by API Evangelist.'
image: https://www.activon.kr/assets/images/common/logo.png
layout: provider
mcp_servers:
- description: ACTIVON's corporate site (www.activon-global.com) is built on Wix, and Wix serves a per-site Model Context Protocol endpoint at /_api/mcp. The endpoint is live, anonymous, and returned a real tools/li
  name: Wix site MCP endpoint (platform-provided, live)
  slug: wix-site-mcp-endpoint-platform-provided-live
modified: '2026-09-06'
name: ACTIVON Co., Ltd.
nav: Providers
network: true
overview: 'ACTIVON Co., Ltd. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cosmetics, Chemicals, Ingredients, and Materials.


  ACTIVON Co., Ltd.''s developer surface includes engineering blog and 8 more developer resources.'
plans:
- name: ACTIVON Co., Ltd. Plans Pricing
  plan_count: 0
  slug: activeon8016-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: ACTIVON Co., Ltd. Rate Limits
  slug: activeon8016-rate-limits
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 15.1
      score: 4.9
      weight: 0.15
    base: 8.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.94
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 7.0
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/activeon8016/activeon8016-2026-10-11T092720.png
security:
- kind: domain-security
  name: ACTIVON Co., Ltd. Domain Security
  slug: activeon8016-domain-security
  summary_line: TLSv1.3 · HSTS
slug: activeon8016
tags:
- Company
- Cosmetics
- Chemicals
- Ingredients
- Materials
- Manufacturing
- Biotechnology
- Micro-Encapsulation
- Pigments
- South Korea
website: https://www.activon-global.com/
---
