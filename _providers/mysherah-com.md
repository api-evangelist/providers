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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
  score: 9.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/mysherah-com/llms/mysherah-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mysherah-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mysherah-com/mcp/mysherah-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mysherah-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mysherah-com/well-known/mysherah-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mysherah-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mysherah-com/hosts/mysherah-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mysherah-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mysherah-com/vendors/mysherah-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mysherah-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mysherah.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mysherah.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mysherah.com/plans-pricing
- group: company
  title: ''
  type: Blog
  url: https://www.mysherah.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.mysherah.com/
- group: auth
  href: https://artifacts.apis.io/mysherah-com/security/mysherah-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mysherah-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mysherah.com/
coverage:
  checked: '2026-11-18'
  detail: OpenAPI endpoint returned HTML shell instead of a machine‑readable spec.
  evidence:
  - status: 200
    url: https://api.mysherah.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: Sherah provides an on-demand personal assistant service for busy women, parents, and families, offering virtual assistance across the U.S. and in‑person help in key markets. The platform aims to simplify modern life, reduce stress, and increase productivity through affordable, flexible support.
image: https://static.wixstatic.com/media/b682ca_31a354d8b09d4f3588c9bf79d6038cb5~mv2.png/v1/fill/w_1000,h_1000,al_c/b682ca_31a354d8b09d4f3588c9bf79d6038cb5~mv2.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.mysherah.com.
  name: Sherah MCP Server
  slug: mysherah-com-mcp-yml
modified: '2026-11-18'
name: Sherah
nav: Providers
network: true
overview: 'Sherah is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Personal Assistant, On-Demand, Families, and Women.


  Sherah''s developer surface includes pricing, engineering blog, documentation, and 9 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.57
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sherah Domain Security
  slug: mysherah-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mysherah-com
tags:
- Company
- Personal Assistant
- On-Demand
- Families
- Women
- US
website: https://mysherah.com/
---
