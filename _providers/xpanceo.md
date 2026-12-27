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
  href: https://artifacts.apis.io/xpanceo/hosts/xpanceo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xpanceo-hosts.yml
- group: other
  href: https://artifacts.apis.io/xpanceo/vendors/xpanceo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xpanceo-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xpanceo.com/legal/privacy.pdf
- group: company
  title: ''
  type: Newsroom
  url: https://xpanceo.com/newsroom
- group: auth
  href: https://artifacts.apis.io/xpanceo/security/xpanceo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xpanceo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xpanceo.com
coverage:
  checked: '2026-12-18'
  detail: No API documentation or machine‑readable contract was found on the provider's site or API host.
  evidence:
  - status: 0
    url: https://api.xpanceo.com/openapi.json
  - status: 200
    url: https://xpanceo.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Xpanceo is developing a smart contact lens as the ultimate computing platform for the AI era. The company focuses on integrating advanced AI-driven vision capabilities into wearable contact lens technology, aiming to provide seamless augmented reality experiences, health monitoring, and real-time data processing directly through the eye. Their platform combines cutting-edge optics, microelectronics, and cloud AI services to enable developers to create innovative applications that leverage on‑lens computing for both consumer and enterprise use cases.
image: https://assets.xpanceo.com/images/meta-preview-image.jpg
layout: provider
modified: '2026-12-17'
name: Xpanceo
nav: Providers
network: true
overview: Xpanceo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Smart Contact Lens, Artificial Intelligence, Wearable Tech, Augmented Reality, and Health Monitoring.
random_paper: 30
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 12.1
      score: 3.7
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.44
  coverage:
    artifact_dirs: 7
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
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Xpanceo Domain Security
  slug: xpanceo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: xpanceo
tags:
- Smart Contact Lens
- Artificial Intelligence
- Wearable Tech
- Augmented Reality
- Health Monitoring
website: https://xpanceo.com
---
