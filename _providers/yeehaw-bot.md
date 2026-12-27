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
    mcp_server: false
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Yeehaw provides a city concierge API for live events, accessible via its MCP server. Documentation is at https://yeehaw.bot/ and a changelog at https://yeehaw.bot/changelog. No machine‑readable contra
  name: Yeehaw Bot API
  slug: yeehaw-bot-api
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/yeehaw-bot/changelog/yeehaw-bot-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/yeehaw-bot-changelog.yml
- group: agent
  href: https://artifacts.apis.io/yeehaw-bot/llms/yeehaw-bot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yeehaw-bot-llms.txt
- group: other
  href: https://artifacts.apis.io/yeehaw-bot/hosts/yeehaw-bot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yeehaw-bot-hosts.yml
- group: other
  href: https://artifacts.apis.io/yeehaw-bot/vendors/yeehaw-bot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yeehaw-bot-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://yeehaw.bot/changelog
- group: auth
  href: https://artifacts.apis.io/yeehaw-bot/security/yeehaw-bot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yeehaw-bot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yeehaw.bot/
- group: start
  title: ''
  type: GettingStarted
  url: https://yeehaw.bot/about
- group: operate
  title: ''
  type: Support
  url: https://yeehaw.bot/about
coverage:
  checked: '2026-11-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be located despite probing documented hosts.
  evidence:
  - status: 0
    url: https://api.yeehaw.bot/openapi.json
  - status: 0
    url: https://api.yeehaw.bot/openapi.yaml
  - status: 0
    url: https://api.yeehaw.bot/swagger.json
  - status: 0
    url: https://api.yeehaw.bot/v1/openapi.json
  - status: 0
    url: https://yeehaw.bot/openapi.json
  - status: 0
    url: https://yeehaw.bot/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Yeehaw is an agent‑first city concierge for Austin, providing a clean, deduplicated, ranked store of live events sourced from dozens of local partners. It serves both human users and AI agents via its MCP server, offering tools like find_events and overview to answer what’s happening in music, food, festivals, film, tech, and community.
image: https://yeehaw.bot/og.png
layout: provider
modified: '2026-11-28'
name: Yeehaw
nav: Providers
network: true
overview: 'Yeehaw is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include City, Event, Concierge, Artificial Intelligence, and Agents.


  Yeehaw''s developer surface includes changelog, getting-started guide, support, and 6 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 11.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.28
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Yeehaw Domain Security
  slug: yeehaw-bot-domain-security
  summary_line: TLSv1.3
slug: yeehaw-bot
tags:
- City
- Event
- Concierge
- Artificial Intelligence
- Agents
website: https://yeehaw.bot/
---
