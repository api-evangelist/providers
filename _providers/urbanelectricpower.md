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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/urbanelectricpower/llms/urbanelectricpower-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/urbanelectricpower-llms.txt
- group: agent
  href: https://artifacts.apis.io/urbanelectricpower/mcp/urbanelectricpower-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/urbanelectricpower-mcp.yml
- group: agent
  href: https://artifacts.apis.io/urbanelectricpower/well-known/urbanelectricpower-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/urbanelectricpower-well-known.yml
- group: other
  href: https://artifacts.apis.io/urbanelectricpower/hosts/urbanelectricpower-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/urbanelectricpower-hosts.yml
- group: other
  href: https://artifacts.apis.io/urbanelectricpower/vendors/urbanelectricpower-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/urbanelectricpower-vendors.yml
- group: auth
  href: https://artifacts.apis.io/urbanelectricpower/security/urbanelectricpower-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/urbanelectricpower-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.urbanelectricpower.com
- group: company
  title: ''
  type: About
  url: https://www.urbanelectricpower.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.urbanelectricpower.com/articles
- group: other
  title: ''
  type: RSSFeed
  url: https://www.urbanelectricpower.com/blog-feed.xml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/urban-electric-power/
- group: other
  title: ''
  type: X
  url: https://x.com/urbanelecpower
- group: other
  title: ''
  type: Email
  url: mailto:info@urbanelectricpower.com
created: '2026-12-24'
description: Urban Electric Power (UEP) develops and manufactures rechargeable zinc alkaline battery technology and modular, zinc-based battery energy storage systems from its factory and R&D center in Pearl River, New York. Its 4D battery module stacks into cabinets built on aqueous alkaline chemistry with no flammable electrolyte or thermal runaway, serving off-grid, urban indoor, public sector, data center, food processing and commercial real estate applications. The company publishes no public developer API or documentation.
image: https://static.wixstatic.com/media/c422fc_ea4a789ab3004acfaad4eb49747f9349%7Emv2.png/v1/fit/w_2500,h_1330,al_c/c422fc_ea4a789ab3004acfaad4eb49747f9349%7Emv2.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.urbanelectricpower.com; 10 tools listed.
  name: Urban Electric Power Site MCP (Wix)
  slug: urban-electric-power-site-mcp-wix
modified: '2026-12-24'
name: Urban Electric Power
nav: Providers
network: true
overview: 'Urban Electric Power is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy Storage, Batteries, Zinc Alkaline, and Clean Energy.


  Urban Electric Power''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 13.2
      score: 6.6
      weight: 0.15
    base: 7.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.3
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Urban Electric Power Domain Security
  slug: urbanelectricpower-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: urbanelectricpower
tags:
- Company
- Energy Storage
- Batteries
- Zinc Alkaline
- Clean Energy
- Hardware
- Manufacturing
website: https://www.urbanelectricpower.com
---
