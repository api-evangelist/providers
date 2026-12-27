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
    consent_identity: signal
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/lightberry/security/lightberry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lightberry-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lightberry/mcp/lightberry-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lightberry-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://lightberry.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lightberry.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lightberry.com
- group: operate
  title: ''
  type: Support
  url: mailto:hello@lightberry.com
- group: company
  title: ''
  type: Twitter
  url: https://x.com/lightberry
- group: learn
  title: ''
  type: Youtube
  url: https://youtube.com/@lightberryinc
- group: agent
  href: https://artifacts.apis.io/lightberry/llms/lightberry-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lightberry-llms.txt
- group: auth
  href: https://artifacts.apis.io/lightberry/security/lightberry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lightberry-domain-security.yml
created: '2026-07-17'
description: Lightberry is a San Francisco robotics software company (Y Combinator Fall 2025) that builds conversational AI "personality" software for humanoid and quadruped robots. Its platform lets a robot listen, speak, see its surroundings, and act on natural-language instruction without the owner writing any code, emphasizing emotional intelligence, contextual awareness, and autonomy rather than a simple speech-to-text voice pipeline. Lightberry ships pre-installed on robots sold through its partnership with Unitree, and the company runs a manufacturer-compatibility program with robot makers including Fourier, Booster Robotics, and High Torque. Its published documentation today covers device setup (power-on, WiFi provisioning, starting a conversation) plus an MCP architecture note describing a Model Context Protocol server that routes tool calls to individual Lightberry devices, which each expose a REST endpoint. There is no public developer portal, API reference, SDK, or OpenAPI definition
  at this time.
image: https://lightberry.com/assets/images/share.jpg
layout: provider
mcp_servers:
- description: ''
  name: Lightberry MCP Server
  slug: lightberry
modified: '2026-07-19'
name: Lightberry
nav: Providers
network: true
overview: 'Lightberry is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Artificial Intelligence, Conversational AI, and Voice.


  Lightberry''s developer surface includes documentation, getting-started guide, support, YouTube channel, and 6 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.53
      facet: regulatory
      mean: 17.9
      score: 1.0
      weight: 0.15
    base: 10.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.09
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
    developer_ergonomics: 25.6
    discoverability: 55.0
    operational_transparency: 0.0
  previous_composite: 8.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lightberry/lightberry-2026-07-25T225107.png
security:
- kind: domain-security
  name: Lightberry Domain Security
  slug: lightberry-domain-security
  summary_line: TLSv1.3
slug: lightberry
tags:
- Company
- Robotics
- Artificial Intelligence
- Conversational AI
- Voice
- Hardware
- MCP
- Agents
- Y Combinator
website: https://lightberry.com
---
