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
- description: API documentation for Novelda's ultra‑wideband sensor platform, providing endpoints for device data and integration guidance.
  name: Novelda Developer API
  slug: novelda-developer-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/novelda/hosts/novelda-hosts.yml
  title: ''
  type: Hosts
  url: hosts/novelda-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://novelda.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://novelda.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://novelda.com/newsroom
- group: start
  title: ''
  type: DeveloperPortal
  url: https://novelda.com/developer/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.novelda.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/novelda
- group: auth
  href: https://artifacts.apis.io/novelda/security/novelda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/novelda-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://novelda.com/
coverage:
  checked: '2026-12-17'
  detail: Developer portal provides documentation but no machine‑readable OpenAPI or other contract was found.
  evidence:
  - status: 200
    url: https://novelda.com/developer/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Novelda provides ultra‑wideband human presence sensors that detect minute motions such as breath and heartbeat. Their technology enables reliable occupancy detection for smart buildings, security, and health monitoring, offering developers a robust API for integrating presence data into applications.
image: https://s47130.pcdn.co/wp-content/uploads/2021/01/The-Human-Presence-Sensor-1200x628-2.jpg
layout: provider
modified: '2026-12-17'
name: Novelda
nav: Providers
network: true
overview: 'Novelda is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Sensors, Ultra-Wideband, Human Presence Detection, Smart Buildings, and Consumer Electronics.


  Novelda''s developer surface includes documentation and 8 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 13.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.69
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 58.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Novelda Domain Security
  slug: novelda-domain-security
  summary_line: TLSv1.3 · DMARC
slug: novelda
tags:
- Sensors
- Ultra-Wideband
- Human Presence Detection
- Smart Buildings
- Consumer Electronics
- Automotive
website: https://novelda.com/
---
