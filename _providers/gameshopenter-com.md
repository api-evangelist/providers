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
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 8.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference discovered at the provider's site.
  name: Gameshop Enter API
  slug: gameshop-enter-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Security
  url: https://gameshopenter.com/privacybeleid
- group: agent
  href: https://artifacts.apis.io/gameshopenter-com/llms/gameshopenter-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gameshopenter-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/gameshopenter-com/mcp/gameshopenter-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gameshopenter-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/gameshopenter-com/well-known/gameshopenter-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gameshopenter-com-security.txt
- group: agent
  href: https://artifacts.apis.io/gameshopenter-com/well-known/gameshopenter-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gameshopenter-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gameshopenter-com/hosts/gameshopenter-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gameshopenter-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gameshopenter-com/vendors/gameshopenter-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gameshopenter-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gameshopenter-com/security/gameshopenter-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gameshopenter-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gameshopenter-com/security/gameshopenter-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gameshopenter-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gameshopenter.com/
coverage:
  checked: '2026-11-09'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found despite API reference page.
  evidence:
  - status: 0
    url: https://api.gameshopenter.com/openapi.json
  - status: 0
    url: https://api.gameshopenter.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Gameshop Enter is a Dutch retailer specializing in retro video games, consoles, and related collectibles. Established in 2019 in Overijssel, the shop offers a wide range of Nintendo, PlayStation, and Pokémon products, both new and used. Customers can browse an extensive catalog online, benefit from a 5% discount on all items, and engage with the community through auctions and trade-ins. The business emphasizes authenticity, with each item inspected and photographed before sale, and maintains a strong reputation reflected in over 1,400 positive reviews and a 4.8/5 rating.
layout: provider
mcp_servers:
- description: Remote MCP server at gameshopenter.com.
  name: Gameshop Enter MCP Server
  slug: gameshopenter-com-mcp-yml
modified: '2026-11-09'
name: Gameshop Enter
nav: Providers
network: true
overview: Gameshop Enter is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Retail, Video Games, Retro Gaming, Dutch Business, and E-Commerce.
random_paper: 38
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 9.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.13
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 80.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gameshopenter-com/gameshopenter-com-2026-12-08T211350.png
security:
- kind: domain-security
  name: Gameshop Enter Domain Security
  slug: gameshopenter-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Gameshop Enter Vulnerability Disclosure
  slug: gameshopenter-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gameshopenter-com
tags:
- Retail
- Video Games
- Retro Gaming
- Dutch Business
- E-Commerce
website: https://gameshopenter.com/
---
