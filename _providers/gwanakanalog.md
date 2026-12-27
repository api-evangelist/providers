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
  href: https://artifacts.apis.io/gwanakanalog/hosts/gwanakanalog-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gwanakanalog-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gwanakanalog.com/member/terms.php
- group: operate
  title: ''
  type: Support
  url: https://gwanakanalog.com/support/index.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gwanakanalog.com/member/privacy.php
- group: auth
  href: https://artifacts.apis.io/gwanakanalog/security/gwanakanalog-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gwanakanalog-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gwanakanalog.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://gwanakanalog.com
  reason: no-developer-program
  state: none
created: '2026-12-02'
description: Gwanakanalog is a Korean analog semiconductor company specializing in on‑device AI, smart analog, power and digital semiconductor solutions. It offers AI MCU SoCs, multi‑sensor signal‑conditioning chips, and ultrasonic sensor SoCs for automotive, industrial, consumer and robotics applications. The firm distributes its products through multiple channels and provides technical documentation and inquiry support via its website.
image: http://gwanakanalog.com/images/sns_link.png
layout: provider
modified: '2026-12-02'
name: Gwanakanalog
nav: Providers
network: true
overview: 'Gwanakanalog is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Artificial Intelligence, Analog, and Sensors.


  Gwanakanalog''s developer surface includes support and 5 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.08
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gwanakanalog/gwanakanalog-2026-12-08T213646.png
security:
- kind: domain-security
  name: Gwanakanalog Domain Security
  slug: gwanakanalog-domain-security
  summary_line: TLSv1.2
slug: gwanakanalog
tags:
- Company
- Semiconductors
- Artificial Intelligence
- Analog
- Sensors
website: https://gwanakanalog.com
---
