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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/koferuveikals-lv/llms/koferuveikals-lv-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/koferuveikals-lv-llms.txt
- group: agent
  href: https://artifacts.apis.io/koferuveikals-lv/mcp/koferuveikals-lv-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/koferuveikals-lv-mcp.yml
- group: other
  href: https://artifacts.apis.io/koferuveikals-lv/hosts/koferuveikals-lv-hosts.yml
  title: ''
  type: Hosts
  url: hosts/koferuveikals-lv-hosts.yml
- group: other
  href: https://artifacts.apis.io/koferuveikals-lv/vendors/koferuveikals-lv-vendors.yml
  title: ''
  type: Vendors
  url: vendors/koferuveikals-lv-vendors.yml
- group: auth
  href: https://artifacts.apis.io/koferuveikals-lv/security/koferuveikals-lv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koferuveikals-lv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://koferuveikals.lv/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://koferuveikals.lv/mcp
  - status: 200
    url: https://koferuveikals.lv/
  reason: no-developer-program
  state: none
created: '2026-11-13'
description: Koferuveikals is a Latvian online retailer specializing in suitcases, travel bags, and accessories. The site offers a wide range of brands such as Samsonite, American Tourister, Travelite, Voyo, and more, with free delivery across Latvia for orders over €65, a 14‑day return policy, and a two‑year guarantee on products. It provides detailed size guides for airline hand luggage and supports multiple payment methods including Visa, Mastercard, and Apple Pay. The company is based in Tartu, Estonia, and serves customers throughout Latvia.
image: https://koferuveikals.lv/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at koferuveikals.lv.
  name: Koferuveikals MCP Server
  slug: koferuveikals-lv-mcp-yml
modified: '2026-11-13'
name: Koferuveikals
nav: Providers
network: true
overview: Koferuveikals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 34
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.07
  coverage:
    artifact_dirs: 9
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
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - estonia
    - latvia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.1
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/koferuveikals-lv/koferuveikals-lv-2026-12-08T223231.png
security:
- kind: domain-security
  name: Koferuveikals Domain Security
  slug: koferuveikals-lv-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: koferuveikals-lv
tags:
- Company
website: https://koferuveikals.lv/
---
