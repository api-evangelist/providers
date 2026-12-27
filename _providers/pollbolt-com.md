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
  score: 21.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/pollbolt-com/mcp/pollbolt-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pollbolt-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pollbolt-com/well-known/pollbolt-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pollbolt-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pollbolt-com/hosts/pollbolt-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pollbolt-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pollbolt-com/vendors/pollbolt-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pollbolt-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pollbolt-com/security/pollbolt-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pollbolt-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pollbolt.com/
- group: company
  title: ''
  type: Blog
  url: https://pollbolt.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pollbolt.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pollbolt.com/terms-of-service
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://api.pollbolt.com/mcp
  - status: 200
    url: https://pollbolt.com/
  reason: no-developer-program
  state: none
created: '2026-11-21'
description: PollBolt provides AI‑driven survey and feedback solutions that turn responses into actionable insights. Their platform lets users build smart forms, collect data across web, ads, and social channels, and automatically generate summaries, sentiment analysis, and patterns. PollBolt integrates with popular tools for seamless workflow automation, offering a free tier and paid plans for teams seeking deeper analytics and customization.
image: https://framerusercontent.com/images/0w4gDDvnUkqaO3Q1TZiSi0uG4g.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at api.pollbolt.com.
  name: PollBolt MCP Server
  slug: pollbolt-com-mcp-yml
modified: '2026-11-21'
name: PollBolt
nav: Providers
network: true
overview: 'PollBolt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Forms, AI Insights, Surveys, Data Analytics, and Growth Tools.


  PollBolt''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 9.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.21
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PollBolt Domain Security
  slug: pollbolt-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pollbolt-com
tags:
- Forms
- AI Insights
- Surveys
- Data Analytics
- Growth Tools
website: https://pollbolt.com/
---
