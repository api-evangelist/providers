---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: false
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Machine-readable API exposing product release data via MCP JSON-RPC.
  name: Endurance Wire MCP API
  slug: endurance-wire-mcp-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/endurancewire-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/endurancewire-com/llms/endurancewire-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/endurancewire-com-llms.txt
- group: build
  href: https://artifacts.apis.io/endurancewire-com/mcp/endurancewire-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/endurancewire-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/endurancewire-com/mcp/endurancewire-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/endurancewire-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/endurancewire-com/hosts/endurancewire-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/endurancewire-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/endurancewire-com/vendors/endurancewire-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/endurancewire-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://endurancewire.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://endurancewire.com/news
- group: auth
  href: https://artifacts.apis.io/endurancewire-com/security/endurancewire-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/endurancewire-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://endurancewire.com/
- group: docs
  title: ''
  type: Documentation
  url: https://endurancewire.com/about
- group: operate
  title: ''
  type: Support
  url: https://endurancewire.com/contact
- group: company
  title: ''
  type: Blog
  url: https://endurancewire.com/feed.xml
- group: other
  href: https://artifacts.apis.io/endurancewire-com/privacy/endurancewire-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/endurancewire-com-privacy-policy.yml
created: '2026-11-06'
description: 'Independent tracker of endurance gear: launch news, dates, prices, rumors, launch windows, and generation-to-generation comparisons across Garmin, COROS, Suunto, Apple, Amazfit, Wahoo, Polar, Whoop, and Oura.'
image: https://endurancewire.com/icon-512.png
layout: provider
mcp_servers:
- description: Remote MCP server at endurancewire.com.
  name: Endurance Wire MCP Server
  slug: endurancewire-com-mcp-yml
modified: '2026-11-06'
name: Endurance Wire
nav: Providers
network: true
overview: 'Endurance Wire is listed with 1 API on the [APIs.io](https://apis.io/) network: MCP API. Tagged areas include Endurance, Gear, Tracking, Launches, and Reviews.


  Endurance Wire''s developer surface includes documentation, support, engineering blog, and 11 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 21.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.35
  coverage:
    artifact_dirs: 23
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 22.6
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.4
  provenance:
    conformance: unknown
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Endurance Wire Authentication
  slug: endurancewire-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Endurance Wire Domain Security
  slug: endurancewire-com-domain-security
  summary_line: TLSv1.3
slug: endurancewire-com
tags:
- Endurance
- Gear
- Tracking
- Launches
- Reviews
website: https://endurancewire.com/
---
