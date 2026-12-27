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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/myprize/hosts/myprize-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myprize-hosts.yml
- group: other
  href: https://artifacts.apis.io/myprize/vendors/myprize-vendors.yml
  title: ''
  type: Vendors
  url: vendors/myprize-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://myprize.us/p/tags/news
- group: start
  title: ''
  type: GettingStarted
  url: https://myprize.us/p/tags/getting-started
- group: auth
  href: https://artifacts.apis.io/myprize/security/myprize-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myprize-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myprize.us
coverage:
  checked: '2026-12-16'
  detail: The provider's documentation site renders content via JavaScript, preventing machine-readable extraction of API contracts.
  evidence:
  - status: 200
    url: https://myprize.us
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: MyPrize US is a free-to-play social casino offering thousands of slots, table games, live rooms, and original multiplayer experiences. Players can enjoy casino-style gameplay without real-money wagering, earn virtual prizes, and engage with creators and friends in a vibrant online community. The platform emphasizes entertainment, social interaction, and a wide variety of game genres, positioning itself as a leading social gaming destination.
image: https://opengraph.b-cdn.net/production/images/48953e04-fd38-4d97-bd4e-7dd8cfb888cd.png?token=7iMmEYDI94cCRtWo8CkxrWs7JCt40KShBstYtlsLg2s&height=630&width=1200&expires=33287385725
layout: provider
modified: '2026-12-16'
name: MyPrize
nav: Providers
network: true
overview: 'MyPrize is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Social Casino, Free-to-Play, and Online Gaming.


  MyPrize''s developer surface includes getting-started guide and 5 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 15.1
      score: 4.2
      weight: 0.15
    base: 7.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.69
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MyPrize Domain Security
  slug: myprize-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: myprize
tags:
- Company
- Gaming
- Social Casino
- Free-to-Play
- Online Gaming
website: https://myprize.us
---
