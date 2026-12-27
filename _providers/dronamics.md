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
    mcp_server: platform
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
  score: 6.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/dronamics/security/dronamics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dronamics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dronamics.com/
- group: company
  title: ''
  type: Blog
  url: https://www.dronamics.com/newsroom
- group: operate
  title: ''
  type: Support
  url: https://www.dronamics.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dronamics.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/dronamics/llms/dronamics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dronamics-llms.txt
- group: agent
  href: https://artifacts.apis.io/dronamics/mcp/dronamics-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dronamics-mcp.yml
- group: other
  href: https://artifacts.apis.io/dronamics/privacy/dronamics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dronamics-privacy-policy.yml
created: '2026-07-17'
description: Dronamics is a European deep-tech company that designs, builds, and operates autonomous long-range cargo drones for middle-mile logistics. Its flagship aircraft, The Black Swan, is a remotely piloted UAV that carries up to 350 kg (770 lb) of cargo over distances up to 2,500 km (1,550 mi), enabling same-day, cross-border, point-to-point deliveries that are faster, cheaper, and lower in CO2 emissions than traditional air freight. Founded in 2014 in Sofia, Bulgaria by brothers Svilen and Konstantin Rangelov and operating as Dronamics Group Limited, the company is building the world's first cargo drone airline, operating a proprietary drone fleet from a network of low-cost droneports. The public dronamics.com marketing site is built on Wix and exposes a Wix Site MCP endpoint for agentic access; Dronamics does not publish a developer-facing logistics API, OpenAPI, or SDKs at this time.
image: https://static.wixstatic.com/media/ffb852_9b241796c89941089c6ff49b87cdfc3d~mv2.jpg/v1/fill/w_2500,h_1406,al_c/ffb852_9b241796c89941089c6ff49b87cdfc3d~mv2.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.dronamics.com over HTTP; 7 tools listed.
  name: Dronamics MCP Server
  slug: dronamics-site
modified: '2026-07-18'
name: Dronamics
nav: Providers
network: true
overview: 'Dronamics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Drones, UAV, Cargo, and Logistics.


  Dronamics'' developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 9.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.58
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 8.6
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dronamics/dronamics-2026-07-25T212420.png
security:
- kind: domain-security
  name: Dronamics Domain Security
  slug: dronamics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dronamics
tags:
- Company
- Drones
- UAV
- Cargo
- Logistics
- Air Freight
- Middle Mile
- Delivery
- Aerospace
- Deep Tech
website: https://www.dronamics.com/
---
