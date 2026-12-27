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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/skyscrape/llms/skyscrape-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skyscrape-llms.txt
- group: agent
  href: https://artifacts.apis.io/skyscrape/mcp/skyscrape-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/skyscrape-mcp.yml
- group: agent
  href: https://artifacts.apis.io/skyscrape/well-known/skyscrape-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skyscrape-well-known.yml
- group: other
  href: https://artifacts.apis.io/skyscrape/hosts/skyscrape-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/skyscrape-hosts.yml
- group: other
  href: https://artifacts.apis.io/skyscrape/vendors/skyscrape-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/skyscrape-vendors.yml
- group: auth
  href: https://artifacts.apis.io/skyscrape/security/skyscrape-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skyscrape-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.skyscrape.clothing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.skyscrape.clothing/media
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/skyscrape.clothing/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://www.skyscrape.clothing/mcp
  - status: 200
    url: https://www.skyscrape.clothing/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Skyscrape is a materials and apparel technology company (Y Combinator Summer 2017, listed by YC as inactive) that makes temperature-responsive insulation. Its shape-shifting textile changes thickness as temperature changes, with yarns that expand and contract so the fabric lofts and insulates more in the cold and thins out in the warmth, without wires or sensors. Skyscrape works with apparel brands to build this environmentally responsive fabric into jackets and other clothing. It publishes no public API.
image: https://static.wixstatic.com/media/340162_a7311d934b974671b973604d2889ae32~mv2.png/v1/fill/w_653,h_653,al_c/340162_a7311d934b974671b973604d2889ae32~mv2.png
layout: provider
mcp_servers:
- description: Skyscrape's website (www.skyscrape.clothing) runs on Wix, and Wix serves a site-level "Site Visitor Assistant" MCP server for it. The site's own llms.txt advertises this endpoint ("Site MCP Endpoint")
  name: Skyscrape Site MCP Server (Wix-hosted)
  slug: skyscrape-site-mcp-server-wix-hosted
modified: '2026-12-23'
name: Skyscrape
nav: Providers
network: true
overview: Skyscrape is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Apparel, Textiles, Smart Clothing, and Sustainable Fashion.
plans:
- name: Skyscrape Plans Pricing
  plan_count: 0
  slug: skyscrape-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Skyscrape Rate Limits
  slug: skyscrape-rate-limits
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 7.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.74
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 70.0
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
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Skyscrape Domain Security
  slug: skyscrape-domain-security
  summary_line: TLSv1.3 · HSTS
slug: skyscrape
tags:
- Company
- Apparel
- Textiles
- Smart Clothing
- Sustainable Fashion
- Materials Science
- Y Combinator
website: https://www.skyscrape.clothing/
---
