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
    agent_skills: partial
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Cosmik live satellite tracker API (MCP endpoint)
  name: Cosmik API
  slug: cosmik-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/gocosmik-com/llms/gocosmik-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gocosmik-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/gocosmik-com/well-known/gocosmik-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gocosmik-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gocosmik-com/hosts/gocosmik-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gocosmik-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gocosmik-com/vendors/gocosmik-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gocosmik-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gocosmik.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gocosmik.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://gocosmik.com/news
- group: auth
  href: https://artifacts.apis.io/gocosmik-com/security/gocosmik-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gocosmik-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gocosmik.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://gocosmik.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec found on the provider's API host.
  evidence:
  - status: not-found
    url: https://api.gocosmik.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Cosmik provides a live satellite tracker and rocket launch alerts platform. Users can view the International Space Station, Starlink satellites, and over 20,000 satellites in a 3D map, receive free alerts for upcoming launches, and explore satellite reentry predictions. The service offers no login requirement and includes multilingual support.
image: https://gocosmik.com/opengraph-image
layout: provider
modified: '2026-11-10'
name: Cosmik
nav: Providers
network: true
overview: Cosmik is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Satellite, Tracker, Space, Alerts, and Free.
random_paper: 24
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.41
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 85.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cosmik Domain Security
  slug: gocosmik-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: gocosmik-com
tags:
- Satellite
- Tracker
- Space
- Alerts
- Free
website: https://gocosmik.com/
---
