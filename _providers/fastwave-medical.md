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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for FastWave Medical platform, providing access to imaging data and analytics. Documentation is hosted at docs.fastwavemedical.com, but no machine‑readable contract was found.
  name: FastWave Medical API
  slug: fastwave-medical-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/fastwave-medical/well-known/fastwave-medical-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fastwave-medical-well-known.yml
- group: other
  href: https://artifacts.apis.io/fastwave-medical/hosts/fastwave-medical-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fastwave-medical-hosts.yml
- group: other
  href: https://artifacts.apis.io/fastwave-medical/vendors/fastwave-medical-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fastwave-medical-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fastwave-medical/security/fastwave-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fastwave-medical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasdaqprivatemarket.com/
created: '2026-12-01'
description: FastWave Medical is a healthcare technology company that develops advanced medical imaging and diagnostic solutions. The company focuses on integrating AI-driven analytics with portable ultrasound devices to improve point-of-care diagnostics. Their platform offers secure data handling, compliance with health regulations, and APIs for third‑party integration, enabling developers to build custom workflows and analytics tools around medical imaging data.
layout: provider
modified: '2026-12-01'
name: FastWave Medical
nav: Providers
network: true
overview: FastWave Medical is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 29
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.53
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  previous_composite: 3.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FastWave Medical Domain Security
  slug: fastwave-medical-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fastwave-medical
tags:
- Company
website: https://www.nasdaqprivatemarket.com/
---
