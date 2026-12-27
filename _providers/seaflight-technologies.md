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
  href: https://artifacts.apis.io/seaflight-technologies/llms/seaflight-technologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seaflight-technologies-llms.txt
- group: agent
  href: https://artifacts.apis.io/seaflight-technologies/mcp/seaflight-technologies-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/seaflight-technologies-mcp.yml
- group: agent
  href: https://artifacts.apis.io/seaflight-technologies/well-known/seaflight-technologies-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seaflight-technologies-well-known.yml
- group: other
  href: https://artifacts.apis.io/seaflight-technologies/hosts/seaflight-technologies-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/seaflight-technologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/seaflight-technologies/vendors/seaflight-technologies-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/seaflight-technologies-vendors.yml
- group: auth
  href: https://artifacts.apis.io/seaflight-technologies/security/seaflight-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seaflight-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.seaflight.tech
- group: company
  title: ''
  type: Newsroom
  url: https://www.seaflight.tech/news
- group: company
  title: ''
  type: About
  url: https://www.seaflight.tech/about
coverage:
  checked: '2026-12-23'
  detail: Seaflight is a drone hardware maker whose only machine-readable surfaces (llms.txt, the /_api/mcp Site Visitor Assistant and the oauth-protected-resource document naming a "shopping" scope) are Wix platform defaults served on its Wix-hosted site, with no Seaflight-built API, docs or developer program.
  evidence:
  - status: 200
    url: https://www.seaflight.tech
  - status: 200
    url: https://www.seaflight.tech/llms.txt
  - status: 200
    url: https://www.seaflight.tech/_api/mcp
  - status: 200
    url: https://www.seaflight.tech/.well-known/oauth-protected-resource
  reason: tenant-only
  state: none
created: '2026-12-23'
description: 'Seaflight Technologies (Seaflight Technologies Inc. and Seaflight Technologies Australia Pty Ltd, Los Angeles and Sydney) builds large, electrified uncrewed aircraft: long-range cargo drones such as the Outbacker 150 that take off from very short runways, and smaller ground-effect maritime drones for ISR and light logistics, using its own autonomy stack and active aerodynamic flow control. Founded in the Y Combinator Summer 2022 batch. The company publishes no developer API; its site is hosted on Wix.'
image: https://static.wixstatic.com/media/d960a7_ad2f5c64637845f3b8ee9d5f327aa956~mv2.jpg/v1/fill/w_2500,h_1724,al_c/d960a7_ad2f5c64637845f3b8ee9d5f327aa956~mv2.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.seaflight.tech; 10 tools listed.
  name: Site Visitor Assistant for site "Seaflight" (https://www.seaflight.tech/_api/mcp)
  slug: site-visitor-assistant-for-site-seaflight-https-www-seaflight-tech-api-mcp
modified: '2026-12-23'
name: Seaflight Technologies
nav: Providers
network: true
overview: Seaflight Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Drones, Cargo Drones, Aviation, and Autonomy.
random_paper: 0
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 7.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.91
  coverage:
    artifact_dirs: 7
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
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Seaflight Technologies Domain Security
  slug: seaflight-technologies-domain-security
  summary_line: TLSv1.3 · HSTS
slug: seaflight-technologies
tags:
- Company
- Drones
- Cargo Drones
- Aviation
- Autonomy
- Maritime
- Logistics
- Hardware
website: https://www.seaflight.tech
---
