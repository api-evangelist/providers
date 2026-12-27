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
- group: other
  href: https://artifacts.apis.io/blackbird-health/hosts/blackbird-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blackbird-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/blackbird-health/vendors/blackbird-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blackbird-health-vendors.yml
- group: auth
  href: https://artifacts.apis.io/blackbird-health/security/blackbird-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blackbird-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasdaqprivatemarket.com/
coverage:
  checked: '2026-09-29'
  detail: Blackbird Health website provides no developer program or API documentation.
  evidence:
  - status: 200
    url: https://blackbirdhealth.com
  reason: no-developer-program
  state: none
created: '2026-09-29'
description: Blackbird Health is a health‑technology company focused on providing digital tools and data services to improve patient outcomes and streamline clinical workflows. The company aggregates health data, offers analytics platforms, and supports integration with electronic health record (EHR) systems via APIs. Although detailed public documentation is limited, Blackbird Health aims to enable healthcare providers, insurers, and developers to build applications that enhance care coordination, data interoperability, and population health management. This description reflects publicly available information and the company’s stated mission.
layout: provider
modified: '2026-09-29'
name: Blackbird Health
nav: Providers
network: true
overview: Blackbird Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Data, Analytics, and Integration.
random_paper: 1
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.16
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
      reason: venue_as_website
  previous_composite: 2.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blackbird-health/blackbird-health-2026-11-03T121832.png
security:
- kind: domain-security
  name: Blackbird Health Domain Security
  slug: blackbird-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blackbird-health
tags:
- Health
- Data
- Analytics
- Integration
website: https://www.nasdaqprivatemarket.com/
---
