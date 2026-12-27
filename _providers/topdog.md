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
  href: https://artifacts.apis.io/topdog/hosts/topdog-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/topdog-hosts.yml
- group: other
  href: https://artifacts.apis.io/topdog/vendors/topdog-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/topdog-vendors.yml
- group: auth
  href: https://artifacts.apis.io/topdog/security/topdog-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/topdog-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://topdog.games/
- group: operate
  title: ''
  type: Support
  url: https://topdog.games/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://topdog.games/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://topdog.games/privacy-policy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://topdog.games/support/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://topdog.games/privacy-policy/
coverage:
  checked: '2026-12-24'
  detail: Topdog (Toast Studios, Inc.) is a consumer iPhone skill-gaming app whose site links only legal, support and responsible-gaming pages; api.topdog.games does not resolve and no docs, spec, llms.txt or GitHub org exists.
  evidence:
  - status: 200
    url: https://topdog.games/
  - status: 404
    url: https://topdog.games/developers
  - status: 404
    url: https://topdog.games/openapi.json
  - status: 404
    url: https://topdog.games/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Topdog is a real-money skill-gaming app for iPhone, operated by Toast Studios, Inc. of New York, offering real-time head-to-head and tournament games such as 21 Hustle (speed blackjack), Basketball Hustle, Pinfall and Tilt, with deposits via Apple Pay and cards and fast cash-outs. Backed by Boston Seed Capital, The Raine Group and Bullpen Capital. Topdog publishes no public developer API, SDK or machine-readable contract; it is a consumer app.
image: https://topdog.games/og.png
layout: provider
modified: '2026-12-24'
name: Topdog
nav: Providers
network: true
overview: 'Topdog is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Skill Games, Mobile App, and Consumer.


  Topdog''s developer surface includes support and 8 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.28
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Topdog Domain Security
  slug: topdog-domain-security
  summary_line: TLSv1.3 · DMARC
slug: topdog
tags:
- Company
- Gaming
- Skill Games
- Mobile App
- Consumer
- Real Money Gaming
website: https://topdog.games/
---
