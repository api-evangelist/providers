---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/sinovia-technologies/llms/sinovia-technologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sinovia-technologies-llms.txt
- group: agent
  href: https://artifacts.apis.io/sinovia-technologies/mcp/sinovia-technologies-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sinovia-technologies-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sinovia-technologies/well-known/sinovia-technologies-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sinovia-technologies-well-known.yml
- group: other
  href: https://artifacts.apis.io/sinovia-technologies/hosts/sinovia-technologies-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sinovia-technologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/sinovia-technologies/vendors/sinovia-technologies-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sinovia-technologies-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sinovia-technologies/security/sinovia-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sinovia-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sinoviatech.com/
- group: operate
  title: ''
  type: Support
  url: https://www.sinoviatech.com/contact
- group: learn
  title: ''
  type: Videos
  url: https://www.sinoviatech.com/video-gallery
coverage:
  checked: '2026-12-23'
  detail: Sinovia manufactures OLED Printed Light Film, a physical product sold through sample requests; its three-page Wix site (home, contact, video gallery) carries no developer docs or API, and the only agent surface is the Wix-platform site MCP endpoint its llms.txt advertises.
  evidence:
  - status: 200
    url: https://www.sinoviatech.com/
  - status: 200
    url: https://www.sinoviatech.com/sitemap.xml
  - status: 200
    url: https://www.sinoviatech.com/llms.txt
  - status: 200
    url: https://www.sinoviatech.com/_api/mcp
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: Sinovia Technologies is a San Carlos, California hardware company (Y Combinator backed) that manufactures OLED Printed Light Film roll-to-roll, an ultra-thin flexible film under 0.25 mm thick that replaces LEDs, circuit boards and optics in products such as payment cards, packaging and surfaces. It describes itself as the foundry for intelligent surfaces and works with customers through sample requests and its engineering team; it publishes no developer API of its own, and its Wix-hosted website exposes the Wix site MCP endpoint for agents.
layout: provider
mcp_servers:
- description: Remote MCP server at www.sinoviatech.com; 10 tools listed.
  name: Sinovia Technologies site MCP (Wix Site Visitor Assistant)
  slug: site-visitor-assistant-for-site-sinovia-technologies-https-www-sinoviatech-com-api-mcp
modified: '2026-12-23'
name: Sinovia Technologies
nav: Providers
network: true
overview: 'Sinovia Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hardware, Printed Electronics, OLED, and Lighting.


  Sinovia Technologies'' developer surface includes support and 8 more developer resources.'
plans:
- name: Sinovia Technologies Plans Pricing
  plan_count: 0
  slug: sinovia-technologies-plans-pricing
random_paper: 10
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 7.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.35
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 65.0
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
  name: Sinovia Technologies Domain Security
  slug: sinovia-technologies-domain-security
  summary_line: TLSv1.3 · HSTS
slug: sinovia-technologies
tags:
- Company
- Hardware
- Printed Electronics
- OLED
- Lighting
- Manufacturing
website: https://www.sinoviatech.com/
---
