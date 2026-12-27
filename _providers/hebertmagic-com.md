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
- description: API discovered via MCP endpoint, but no OpenAPI spec available.
  name: Hebert Magic API
  slug: hebert-magic-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/hebertmagic-com/mcp/hebertmagic-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hebertmagic-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/hebertmagic-com/hosts/hebertmagic-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hebertmagic-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hebertmagic-com/vendors/hebertmagic-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hebertmagic-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hebertmagic-com/security/hebertmagic-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hebertmagic-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hebertmagic.com/
created: '2026-11-11'
description: Rick Hebert provides close‑up magic, mentalism, and comedy performances for events in Greater Houston. He offers strolling close‑up routines, seated stand‑up shows, and mind‑reading finales for corporate galas, weddings, and private parties. Bookings are custom‑quoted and can be requested via phone, email, or an online form.
image: https://hebertmagic.com/assets/img/Rick-Hebert-Magic-Castle.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at hebertmagic.com.
  name: hebertmagic-com MCP Server
  slug: hebertmagic-com-mcp-yml
modified: '2026-11-11'
name: hebertmagic-com
nav: Providers
network: true
overview: hebertmagic-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Magic, Mentalism, Entertainment, and Weddings.
random_paper: 31
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.24
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 51.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.2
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
screenshot: https://apis.io/screenshots/hebertmagic-com/hebertmagic-com-2026-12-08T214129.png
security:
- kind: domain-security
  name: hebertmagic-com Domain Security
  slug: hebertmagic-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: hebertmagic-com
tags:
- Magic
- Mentalism
- Entertainment
- Weddings
website: https://hebertmagic.com/
---
