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
  href: https://artifacts.apis.io/qianxun-si/hosts/qianxun-si-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/qianxun-si-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://help.qxwz.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.qxwz.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.qxwz.com/
- group: auth
  href: https://artifacts.apis.io/qianxun-si/security/qianxun-si-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qianxun-si-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.qxwz.com
coverage:
  checked: '2026-12-24'
  detail: Developer portal pages render via JavaScript shell, preventing automated spec extraction.
  evidence:
  - status: 200
    url: https://qxwz.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-20'
description: Qianxun SI provides high‑precision spatial positioning services, delivering dynamic centimeter‑level and static millimeter‑level location data for IoT, autonomous driving, precision agriculture, and engineering surveying. Leveraging the BeiDou satellite system alongside GPS, GLONASS, and Galileo, the company operates over 4,500 ground‑based augmentation stations across China, offering real‑time positioning via internet‑based big‑data processing.
layout: provider
modified: '2026-12-20'
name: Qianxun SI
nav: Providers
network: true
overview: 'Qianxun SI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Location, IoT, Geolocation, and Mapping.


  Qianxun SI''s developer surface includes support, documentation, and 4 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 9.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.02
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Qianxun SI Domain Security
  slug: qianxun-si-domain-security
  summary_line: TLSv1.3
slug: qianxun-si
tags:
- Company
- Location
- IoT
- Geolocation
- Mapping
- Positioning
website: https://www.qxwz.com
---
