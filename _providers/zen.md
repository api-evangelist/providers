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
  href: https://artifacts.apis.io/zen/hosts/zen-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zen-hosts.yml
- group: other
  href: https://artifacts.apis.io/zen/vendors/zen-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zen-vendors.yml
- group: auth
  href: https://artifacts.apis.io/zen/security/zen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lnkd.in/dgH2xxBJ
coverage:
  checked: '2026-12-24'
  detail: Zen's only listed web presence (its YC profile's website field) is a LinkedIn short link to the Zen Posture iOS App Store listing, which now returns 404 in every store checked, and no developer docs, API, SDK or owned company domain exists.
  evidence:
  - status: 200
    url: https://lnkd.in/dgH2xxBJ
  - status: 404
    url: https://apps.apple.com/us/app/zen-posture-sitting-standing/id1640808820
  - status: 200
    url: https://itunes.apple.com/lookup?id=1640808820
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Zen (Y Combinator Summer 2021, New York City) builds posture correction software. Its products were a desktop app that used the computer webcam to mirror a user's posture and alert on slouching, and an iOS app, Zen Posture, that used AirPods motion sensors to track posture in the background and send slouch alerts, sold as a consumer subscription and to employers. Zen publishes no developer program, public API, SDK or webhook surface; its only linked web presence is a LinkedIn short link to the App Store listing, which Apple no longer serves.
image: https://static.licdn.com/scds/common/u/images/logos/favicons/v1/favicon.ico
layout: provider
modified: '2026-12-24'
name: Zen
nav: Providers
network: true
overview: Zen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Posture, Digital Health, Consumer Health, and Ergonomics.
random_paper: 13
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 12.1
      score: 3.6
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.55
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zen Domain Security
  slug: zen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zen
tags:
- Company
- Posture
- Digital Health
- Consumer Health
- Ergonomics
- Mobile App
- Y Combinator
website: https://lnkd.in/dgH2xxBJ
---
