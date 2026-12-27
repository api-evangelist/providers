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
  score: 2.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/iberaexperience-com/llms/iberaexperience-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iberaexperience-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/iberaexperience-com/mcp/iberaexperience-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/iberaexperience-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/iberaexperience-com/hosts/iberaexperience-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iberaexperience-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/iberaexperience-com/vendors/iberaexperience-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iberaexperience-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/iberaexperience-com/security/iberaexperience-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iberaexperience-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iberaexperience.com/
- group: company
  title: ''
  type: Blog
  url: https://iberaexperience.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://iberaexperience.com/en/
- group: operate
  title: ''
  type: Support
  url: https://iberaexperience.com/acerca/
coverage:
  checked: '2026-11-12'
  detail: No public API documentation or machine-readable contract was found on the provider's site.
  evidence:
  - status: 200
    url: https://iberaexperience.com/
  reason: no-developer-program
  state: none
created: '2026-11-11'
description: Iberá Experience is a mobile application that showcases the Esteros del Iberá, a vast wetland region in Argentina. The app provides users with information on over 10 portals, more than 290 wildlife species, and 500+ accommodation providers, excursions, and gastronomy options. It aims to promote eco‑tourism and help visitors discover natural attractions, local services, and cultural experiences, all for free.
image: https://iberaexperience.com/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.iberaexperience.com.
  name: Iberá Experience MCP Server
  slug: iberaexperience-com-mcp-yml
modified: '2026-11-11'
name: Iberá Experience
nav: Providers
network: true
overview: 'Iberá Experience is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Tourism, Argentina, Nature, and Mobile App.


  Iberá Experience''s developer surface includes engineering blog, documentation, support, and 6 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 9.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.32
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - argentina
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iberaexperience-com/iberaexperience-com-2026-12-08T215738.png
security:
- kind: domain-security
  name: Iberá Experience Domain Security
  slug: iberaexperience-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: iberaexperience-com
tags:
- Travel
- Tourism
- Argentina
- Nature
- Mobile App
website: https://iberaexperience.com/
---
