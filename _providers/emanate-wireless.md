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
  href: https://artifacts.apis.io/emanate-wireless/hosts/emanate-wireless-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emanate-wireless-hosts.yml
- group: other
  href: https://artifacts.apis.io/emanate-wireless/vendors/emanate-wireless-vendors.yml
  title: ''
  type: Vendors
  url: vendors/emanate-wireless-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.emanatewireless.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EmanateWireless
- group: auth
  href: https://artifacts.apis.io/emanate-wireless/security/emanate-wireless-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emanate-wireless-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://emanatewireless.com
coverage:
  checked: '2026-12-01'
  detail: Developer portal pages return rendered errors and no machine‑readable specs.
  evidence:
  - status: 200
    url: https://dev.emanatewireless.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: Emanate Wireless provides real‑time location, temperature monitoring, and AI‑based asset management solutions for healthcare facilities. Their RadioVision™ BLE RTLS delivers 99.9% room‑level accuracy, PowerPath™ Temp ensures precise cold‑storage monitoring, and UCLS offers next‑generation AI clinical asset monitoring. The company emphasizes workflow automation, patient outcome improvements, and cost reductions in clinical environments.
layout: provider
modified: '2026-12-01'
name: Emanate Wireless
nav: Providers
network: true
overview: 'Emanate Wireless is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include RTLS, BLE, Clinical Asset Monitoring, and Cold Storage.


  Emanate Wireless'' developer surface includes documentation and 5 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 6.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.37
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 35.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Emanate Wireless Domain Security
  slug: emanate-wireless-domain-security
  summary_line: TLSv1.3
slug: emanate-wireless
tags:
- RTLS
- BLE
- Clinical Asset Monitoring
- Cold Storage
website: https://emanatewireless.com
---
