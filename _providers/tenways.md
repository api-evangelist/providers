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
  score: 7.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/tenways/llms/tenways-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tenways-llms.txt
- group: agent
  href: https://artifacts.apis.io/tenways/mcp/tenways-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tenways-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tenways/well-known/tenways-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tenways-well-known.yml
- group: other
  href: https://artifacts.apis.io/tenways/hosts/tenways-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tenways-hosts.yml
- group: other
  href: https://artifacts.apis.io/tenways/vendors/tenways-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tenways-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.tenways.com/blogs/blog
- group: auth
  href: https://artifacts.apis.io/tenways/security/tenways-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tenways-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tenways.com
created: '2026-12-23'
description: Tenways designs and sells electric bicycles, offering a range of e‑bike models for urban and cargo use. Their brand story emphasizes green mobility, high‑quality design, and a community‑first approach, aiming to make e‑bikes accessible and sustainable for everyday journeys. Tenways operates primarily in Europe, providing support, leasing options, and a vibrant online store for customers.
image: http://www.tenways.com/cdn/shop/files/Logomark.png?v=1677150391
layout: provider
mcp_servers:
- description: Remote MCP server at www.tenways.com.
  name: Tenways MCP Server
  slug: tenways-mcp-yml
modified: '2026-12-23'
name: Tenways
nav: Providers
network: true
overview: 'Tenways is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Bikes, Mobility, Sustainability, and Europe.


  Tenways'' developer surface includes engineering blog and 7 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.52
  coverage:
    artifact_dirs: 8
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
    discoverability: 58.3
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tenways Domain Security
  slug: tenways-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tenways
tags:
- Company
- E-Bikes
- Mobility
- Sustainability
- Europe
- Online Store
website: https://www.tenways.com
---
