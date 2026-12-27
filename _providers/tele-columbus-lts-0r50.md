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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/tele-columbus-lts-0r50/well-known/tele-columbus-lts-0r50-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tele-columbus-lts-0r50-well-known.yml
- group: other
  href: https://artifacts.apis.io/tele-columbus-lts-0r50/hosts/tele-columbus-lts-0r50-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tele-columbus-lts-0r50-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.telecolumbus.com/datenschutz/
- group: company
  title: ''
  type: Newsroom
  url: https://www.telecolumbus.com/en/press/
- group: auth
  href: https://artifacts.apis.io/tele-columbus-lts-0r50/security/tele-columbus-lts-0r50-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tele-columbus-lts-0r50-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.telecolumbus.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://telecolumbus.com
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: Tele Columbus AG is a German telecommunications provider offering cable TV, broadband internet, and phone services. The company’s website provides corporate information, press releases, investor relations, sustainability initiatives, and career opportunities. It serves residential and business customers across Germany, delivering high‑speed connectivity and media services.
image: https://www.telecolumbus.com/wp-content/uploads/2021/10/telecolumbus_001_web.jpeg
layout: provider
modified: '2026-12-14'
name: Tele Columbus AG
nav: Providers
network: true
overview: Tele Columbus AG is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Telecommunications, Germany, Cable, Broadband, and Consumer.
random_paper: 37
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 20.4
      score: 11.5
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.37
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tele Columbus AG Domain Security
  slug: tele-columbus-lts-0r50-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tele-columbus-lts-0r50
tags:
- Telecommunications
- Germany
- Cable
- Broadband
- Consumer
website: https://www.telecolumbus.com
---
