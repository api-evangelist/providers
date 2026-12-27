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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/pacelabintervals-com/llms/pacelabintervals-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pacelabintervals-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pacelabintervals-com/mcp/pacelabintervals-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pacelabintervals-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pacelabintervals-com/well-known/pacelabintervals-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pacelabintervals-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pacelabintervals-com/hosts/pacelabintervals-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pacelabintervals-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/pacelabintervals-com/security/pacelabintervals-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pacelabintervals-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pacelabintervals.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pacelabintervals.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pacelabintervals.com/terms
- group: operate
  title: ''
  type: Support
  url: https://pacelabintervals.com/support
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the website or API host.
  evidence:
  - status: 404
    url: https://pacelabintervals.com/openapi.json
  - status: 0
    url: https://api.pacelabintervals.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Pacelab provides a free interval workout app that lets athletes and trainers design custom Tabata, AMRAP, EMOM, and circuit workouts. Users can mix block types, use AI assistants like ChatGPT or Claude to generate routines, and share workouts via links. The app works offline on iOS and Android without requiring an account.
image: https://pacelabintervals.com/assets/icons/pacelab-share-preview.png
layout: provider
mcp_servers:
- description: Remote MCP server at pacelabintervals.com.
  name: Pacelab MCP Server
  slug: pacelabintervals-com-mcp-yml
modified: '2026-11-20'
name: Pacelab
nav: Providers
network: true
overview: 'Pacelab is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include interval workout, AI Integration, and HIIT timer.


  Pacelab''s developer surface includes support and 8 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 9.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.19
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    mcp: derived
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
  name: Pacelab Domain Security
  slug: pacelabintervals-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pacelabintervals-com
tags:
- interval workout
- AI Integration
- HIIT timer
website: https://pacelabintervals.com/
---
