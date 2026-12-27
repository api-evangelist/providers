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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: PitchTime.app provides AI‑driven lineup generation and fair‑playing time management for youth soccer coaches and clubs.
  name: PitchTime API
  slug: pitchtime-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/pitchtime-app/llms/pitchtime-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pitchtime-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/pitchtime-app/mcp/pitchtime-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pitchtime-app-mcp.yml
- group: other
  href: https://artifacts.apis.io/pitchtime-app/hosts/pitchtime-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pitchtime-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/pitchtime-app/vendors/pitchtime-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pitchtime-app-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://pitchtime.app/security
- group: auth
  href: https://artifacts.apis.io/pitchtime-app/security/pitchtime-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pitchtime-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pitchtime-app/security/pitchtime-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pitchtime-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pitchtime.app/
- group: operate
  title: ''
  type: Support
  url: https://pitchtime.app/support
- group: company
  title: ''
  type: Blog
  url: https://pitchtime.app/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pitchtime.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pitchtime.app/privacy
coverage:
  checked: '2026-11-21'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was discovered despite public documentation pages.
  evidence:
  - status: 200
    url: https://pitchtime.app/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: PitchTime.app provides AI‑driven lineup generation and fair‑playing time management for youth soccer coaches and clubs. Founded by coaches to eliminate spreadsheet hassles, it offers a web app with real‑time balancing, substitution planning, analytics, and mobile apps for iOS and Android. The platform automates lineup creation, tracks minutes, and streamlines communication with families, letting coaches focus on player development rather than paperwork.
image: https://pitchtime.app/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at pitchtime.app.
  name: PitchTime MCP Server
  slug: pitchtime-app-mcp-yml
modified: '2026-11-21'
name: PitchTime
nav: Providers
network: true
overview: 'PitchTime is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Youth Soccer, Artificial Intelligence, Lineup Generation, Fair Play, and Coaching.


  PitchTime''s developer surface includes support, engineering blog, and 10 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 12.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.34
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 66.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PitchTime Domain Security
  slug: pitchtime-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PitchTime Vulnerability Disclosure
  slug: pitchtime-app-vulnerability-disclosure
  summary_line: no policy recorded
slug: pitchtime-app
tags:
- Youth Soccer
- Artificial Intelligence
- Lineup Generation
- Fair Play
- Coaching
website: https://pitchtime.app/
---
