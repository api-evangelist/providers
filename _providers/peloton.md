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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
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
  score: 12.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Conceptual GraphQL schema for the Peloton connected fitness platform, derived from community reverse-engineering of the internal REST API. Covers authentication, users, subscriptions, hardware devices
  name: Peloton API
  slug: peloton-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://www.onepeloton.com/blog
- group: auth
  href: https://artifacts.apis.io/peloton/security/peloton-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/peloton-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/peloton/security/peloton-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peloton-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/peloton
- group: company
  title: ''
  type: Website
  url: https://www.onepeloton.com/
created: '2026-05-05'
description: A connected fitness company offering stationary bikes, treadmills, rowers, and a digital platform for live and on-demand fitness classes. Peloton pioneered the premium at-home fitness category, blending hardware, software, and instructor-led content into an interactive workout experience available across Peloton equipment and a standalone Peloton App on iOS, Android, web, and connected TV. Peloton does not publish a public developer API, partner portal, or third-party integration program; all API surfaces are internal and only reachable through the consumer apps. Reverse-engineered community libraries exist on GitHub but are unsupported by Peloton.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/peloton.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.onepeloton.com over HTTP; 4 tools listed.
  name: Peloton MCP Server
  slug: peloton
modified: '2026-10-06'
name: Peloton
nav: Providers
network: true
overview: 'Peloton is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fitness, Wellness, Connected Fitness, Subscription, and Hardware.


  Peloton''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 8.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.42
  coverage:
    artifact_dirs: 6
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 68.3
    operational_transparency: 9.5
  previous_composite: 8.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/peloton/peloton-2026-06-20T191533.png
security:
- kind: domain-security
  name: Peloton Domain Security
  slug: peloton-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Peloton Vulnerability Disclosure
  slug: peloton-vulnerability-disclosure
  summary_line: Hackerone
slug: peloton
tags:
- Fitness
- Wellness
- Connected Fitness
- Subscription
- Hardware
- Streaming
- Consumer
website: https://www.onepeloton.com/
---
