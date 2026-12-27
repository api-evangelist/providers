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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://frigolog.fr/api/mcp
  baseurl_source: declared
  description: Frigolog HACCP Model Context Protocol (MCP) exposing French HACCP regulatory data, food recall alerts, and software comparison.
  name: Frigolog MCP
  slug: frigolog-mcp
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/frigolog-fr/llms/frigolog-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/frigolog-fr-llms.txt
- group: agent
  href: https://artifacts.apis.io/frigolog-fr/mcp/frigolog-fr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/frigolog-fr-mcp.yml
- group: agent
  href: https://artifacts.apis.io/frigolog-fr/well-known/frigolog-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/frigolog-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/frigolog-fr/hosts/frigolog-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/frigolog-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/frigolog-fr/vendors/frigolog-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/frigolog-fr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/frigolog-fr/security/frigolog-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frigolog-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://frigolog.fr/
- group: company
  title: ''
  type: Blog
  url: https://frigolog.fr/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://frigolog.fr/tarifs
created: '2026-11-08'
description: Frigolog provides an AI‑powered HACCP software solution for restaurants and food‑service businesses. It offers automatic temperature logging, AI‑assisted label scanning, compliance scoring, cleaning plans, traceability, and Bluetooth DLC tags. Pricing starts at 59 € HT/month, with annual discounts. The platform is available via web, iOS and Android, targeting French food‑service operators seeking digital hygiene management.
image: https://frigolog.fr/frigolog1.png
layout: provider
mcp_servers:
- description: Remote MCP server at frigolog.fr.
  name: Frigolog MCP Server
  slug: frigolog-fr-mcp-yml
modified: '2026-11-08'
name: Frigolog
nav: Providers
network: true
overview: 'Frigolog is listed with 1 API on the [APIs.io](https://apis.io/) network: MCP. Tagged areas include Food Tech, HACCP, Restaurant Software, Artificial Intelligence, and French.


  Frigolog''s developer surface includes engineering blog, pricing, and 7 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 15.1
      score: 9.3
      weight: 0.15
    base: 16.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.94
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/frigolog-fr/frigolog-fr-2026-12-08T210848.png
security:
- kind: domain-security
  name: Frigolog Domain Security
  slug: frigolog-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: frigolog-fr
tags:
- Food Tech
- HACCP
- Restaurant Software
- Artificial Intelligence
- French
website: https://frigolog.fr/
---
