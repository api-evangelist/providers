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
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Hualingniao services
  name: Hualingniao API
  slug: hualingniao-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/hlnapparel-com/llms/hlnapparel-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hlnapparel-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/hlnapparel-com/mcp/hlnapparel-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hlnapparel-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/hlnapparel-com/hosts/hlnapparel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hlnapparel-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hlnapparel-com/vendors/hlnapparel-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hlnapparel-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hlnapparel.com/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://www.hlnapparel.com/team
- group: company
  title: ''
  type: Blog
  url: https://www.hlnapparel.com/blog
- group: auth
  href: https://artifacts.apis.io/hlnapparel-com/security/hlnapparel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hlnapparel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hlnapparel.com/
coverage:
  checked: '2026-11-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found despite API reference page.
  evidence:
  - status: 404
    url: https://www.hlnapparel.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: Full-package clothing manufacturer in China for growing brands. Fabric sourcing, sampling, bulk production and private label, MOQ 50 pcs per style/colour. Established 2006, serving over 10,000 customers across 70 countries with monthly capacity of 100,000 pieces.
image: https://www.hlnapparel.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.hlnapparel.com.
  name: Hualingniao MCP Server
  slug: hlnapparel-com-mcp-yml
modified: '2026-11-11'
name: Hualingniao
nav: Providers
network: true
overview: 'Hualingniao is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Apparel, Manufacturing, Custom Clothing, China, and B2B.


  Hualingniao''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.61
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 68.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hlnapparel-com/hlnapparel-com-2026-12-08T214822.png
security:
- kind: domain-security
  name: Hualingniao Domain Security
  slug: hlnapparel-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hlnapparel-com
tags:
- Apparel
- Manufacturing
- Custom Clothing
- China
- B2B
website: https://hlnapparel.com/
---
