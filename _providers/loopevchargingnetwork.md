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
  href: https://artifacts.apis.io/loopevchargingnetwork/hosts/loopevchargingnetwork-hosts.yml
  title: ''
  type: Hosts
  url: hosts/loopevchargingnetwork-hosts.yml
- group: other
  href: https://artifacts.apis.io/loopevchargingnetwork/vendors/loopevchargingnetwork-vendors.yml
  title: ''
  type: Vendors
  url: vendors/loopevchargingnetwork-vendors.yml
- group: auth
  href: https://artifacts.apis.io/loopevchargingnetwork/security/loopevchargingnetwork-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loopevchargingnetwork-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/loopevchargingnetwork
created: '2026-12-06'
description: Loopevchargingnetwork provides electric vehicle charging network services, enabling drivers to locate, access, and pay for charging stations across multiple regions. The platform offers real-time station availability, pricing information, and reservation capabilities through its API, supporting integration with navigation apps, fleet management systems, and third‑party services. By delivering comprehensive data on charger types, power levels, and operational status, Loopevchargingnetwork aims to streamline the EV charging experience for both consumers and businesses.
layout: provider
modified: '2026-12-06'
name: Loopevchargingnetwork
nav: Providers
network: true
overview: Loopevchargingnetwork is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 34
score:
  band: minimal
  composite: 1.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.64
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  previous_composite: 1.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/loopevchargingnetwork/loopevchargingnetwork-2026-12-08T225313.png
security:
- kind: domain-security
  name: Loopevchargingnetwork Domain Security
  slug: loopevchargingnetwork-domain-security
  summary_line: TLSv1.3 · DMARC
slug: loopevchargingnetwork
tags:
- Company
website: https://equityzen.com/company/loopevchargingnetwork
---
