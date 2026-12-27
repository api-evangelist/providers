---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for controlling MARS robots, providing motion, sensor, and skill endpoints as documented.
  name: Innate API
  slug: innate-api
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/innate/changelog/innate-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/innate-changelog.yml
- group: start
  href: https://artifacts.apis.io/innate/sandbox/innate-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/innate-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/innate/llms/innate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/innate-llms.txt
- group: other
  href: https://artifacts.apis.io/innate/a2a/innate-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/innate-a2a.yml
- group: agent
  href: https://artifacts.apis.io/innate/mcp/innate-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/innate-mcp.yml
- group: agent
  href: https://artifacts.apis.io/innate/well-known/innate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/innate-well-known.yml
- group: other
  href: https://artifacts.apis.io/innate/hosts/innate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/innate-hosts.yml
- group: other
  href: https://artifacts.apis.io/innate/vendors/innate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/innate-vendors.yml
- group: auth
  href: https://artifacts.apis.io/innate/security/innate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/innate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://innate.bot
- group: docs
  title: ''
  type: Documentation
  url: https://docs.innate.bot/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.innate.bot/get-started/mars-quick-start
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.innate.bot/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.innate.bot/terms-of-service
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.innate.bot/changelog
coverage:
  checked: '2026-12-17'
  detail: Documentation is available but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://docs.innate.bot/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Innate develops the MARS (Mobile Autonomous Robot System) platform, a modular robot kit that can be controlled via cloud‑based agents and custom skills. The company provides hardware, firmware, and a developer portal where users can download SDKs, view documentation, and access a searchable knowledge base. Innate’s ecosystem includes a mobile app for robot setup, over‑the‑air updates, and APIs for motion control, sensor data, and skill execution, enabling developers to build autonomous applications for education, research, and hobbyist robotics.
image: https://www.innate.bot/images/home/innate-social.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.innate.bot.
  name: Innate MCP Server
  slug: innate-mcp-yml
modified: '2026-12-17'
name: Innate
nav: Providers
network: true
overview: 'Innate is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Autonomous, Developer Platform, and Hardware.


  Innate''s developer surface includes changelog, sandbox, documentation, getting-started guide, and 11 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 17.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.98
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.7
    operational_transparency: 14.3
  previous_composite: 17.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Innate Domain Security
  slug: innate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: innate
tags:
- Company
- Robotics
- Autonomous
- Developer Platform
- Hardware
website: https://innate.bot
---
