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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: PlayOn provides a platform for high school sports ticketing, streaming, fundraising, concessions, merchandise sales, and website management.
  name: PlayOn Sports API
  slug: playon-sports-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/playon-sports/hosts/playon-sports-hosts.yml
  title: ''
  type: Hosts
  url: hosts/playon-sports-hosts.yml
- group: other
  href: https://artifacts.apis.io/playon-sports/vendors/playon-sports-vendors.yml
  title: ''
  type: Vendors
  url: vendors/playon-sports-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://playonsports.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://playonsports.com/general/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://playonsports.com/media
- group: company
  title: ''
  type: Blog
  url: https://blog.playonsports.com
- group: auth
  href: https://artifacts.apis.io/playon-sports/security/playon-sports-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/playon-sports-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.playonsports.com
coverage:
  checked: '2026-12-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found despite probing documented hosts.
  evidence:
  - status: 404
    url: https://api.playonsports.com/openapi.json
  - status: 404
    url: https://api.playonsports.com/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: PlayOn is a platform that unites high school sports ticketing, streaming, fundraising, concessions, merchandise sales, and website management into a single solution. It helps schools engage their communities, simplify administrative tasks, and provide fans with live events and highlights. The company combines brands like GoFan, MaxPreps, and NFHS Network to deliver comprehensive tools for athletic departments, offering ticketing, streaming, coaching tools, analytics, and fundraising services.
layout: provider
modified: '2026-12-17'
name: PlayOn
nav: Providers
network: true
overview: 'PlayOn is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Ticketing, Streaming, and Analytics.


  PlayOn''s developer surface includes support, engineering blog, and 6 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.87
      facet: regulatory
      mean: 18.4
      score: 5.9
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.77
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PlayOn Domain Security
  slug: playon-sports-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: playon-sports
tags:
- Company
- Sports
- Ticketing
- Streaming
- Analytics
- Education
website: https://www.playonsports.com
---
