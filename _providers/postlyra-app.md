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
  score: 21.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Postlyra platform, documented in the guides section.
  name: Postlyra API
  slug: postlyra-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/postlyra-app/mcp/postlyra-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/postlyra-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/postlyra-app/well-known/postlyra-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postlyra-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/postlyra-app/hosts/postlyra-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/postlyra-app-hosts.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://postlyra.app/ru/changelog
- group: auth
  href: https://artifacts.apis.io/postlyra-app/security/postlyra-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postlyra-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postlyra.app/
- group: other
  title: ''
  type: Description
  url: https://postlyra.app/
- group: docs
  title: ''
  type: Documentation
  url: https://postlyra.app/ru/guides
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postlyra.app/ru/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postlyra.app/ru/terms
- group: operate
  title: ''
  type: Support
  url: https://postlyra.app/ru/support
coverage:
  checked: '2026-11-21'
  detail: Documentation pages are HTML only and no OpenAPI, AsyncAPI, GraphQL schema or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://postlyra.app/ru/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: 'postlyra-app is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://postlyra.app/brand/postlyra-social-1200x630.png
layout: provider
mcp_servers:
- description: Remote MCP server at postlyra.app.
  name: Postlyra MCP Server
  slug: postlyra-app-mcp-yml
modified: '2026-11-21'
name: Postlyra
nav: Providers
network: true
overview: 'Postlyra is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Telegram and Bot.


  Postlyra''s developer surface includes changelog, documentation, support, and 8 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 12.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.24
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 43.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Postlyra Domain Security
  slug: postlyra-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: postlyra-app
tags:
- Telegram
- Bot
website: https://postlyra.app/
---
