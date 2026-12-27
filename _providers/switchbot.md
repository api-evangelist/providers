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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/switchbot/well-known/switchbot-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/switchbot-status-security.txt
- group: agent
  href: https://artifacts.apis.io/switchbot/llms/switchbot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/switchbot-llms.txt
- group: agent
  href: https://artifacts.apis.io/switchbot/mcp/switchbot-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/switchbot-mcp.yml
- group: agent
  href: https://artifacts.apis.io/switchbot/well-known/switchbot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/switchbot-well-known.yml
- group: other
  href: https://artifacts.apis.io/switchbot/hosts/switchbot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/switchbot-hosts.yml
- group: other
  href: https://artifacts.apis.io/switchbot/vendors/switchbot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/switchbot-vendors.yml
- group: build
  href: https://artifacts.apis.io/switchbot/packages/switchbot-packages.yml
  title: ''
  type: SDKs
  url: packages/switchbot-packages.yml
- group: build
  href: https://artifacts.apis.io/switchbot/packages/switchbot-packages.yml
  title: ''
  type: Packages
  url: packages/switchbot-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.switch-bot.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.switch-bot.com/
- group: auth
  href: https://artifacts.apis.io/switchbot/security/switchbot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/switchbot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://switch-bot.com/
created: '2026-10-28'
description: SwitchBot provides smart home automation products, including robotic switches, curtains, bots, and sensors, enabling users to control devices via Bluetooth, Wi‑Fi, and cloud APIs. Their platform offers a developer portal with RESTful APIs for device management, status monitoring, and integration with third‑party services, supporting OAuth2 and API keys for secure access.
image: https://cdn.shopify.com/s/files/1/0335/7333/9269/files/SwitchBot.png?v=1787307605
layout: provider
mcp_servers:
- description: Remote MCP server at www.switch-bot.com.
  name: SwitchBot MCP Server
  slug: switchbot-mcp-yml
modified: '2026-10-28'
name: SwitchBot
nav: Providers
network: true
overview: 'SwitchBot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Smart Home, IoT, Automation, Robotics, and Consumer Electronics.


  SwitchBot''s developer surface includes support and 11 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 12.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.15
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 11.6
    discoverability: 68.3
    operational_transparency: 23.8
  previous_composite: 11.1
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/switchbot/switchbot-2026-11-03T144209.png
security:
- kind: domain-security
  name: SwitchBot Domain Security
  slug: switchbot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: switchbot
tags:
- Smart Home
- IoT
- Automation
- Robotics
- Consumer Electronics
website: https://switch-bot.com/
---
