---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
artifact_total: 0
common:
- group: other
  href: https://artifacts.apis.io/orphomed/hosts/orphomed-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orphomed-hosts.yml
- group: other
  href: https://artifacts.apis.io/orphomed/vendors/orphomed-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orphomed-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.orphomed.com/
- group: company
  title: ''
  type: About
  url: https://www.orphomed.com/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.orphomed.com/privacy-policy/
- group: operate
  title: ''
  type: Contact
  url: https://www.orphomed.com/contact/
coverage:
  checked: '2026-11-30'
  detail: The provider's website offers HTML documentation but no discoverable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://www.orphomed.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: OrphoMed is a health technology company focused on advancing medical research and patient care through innovative digital solutions. It provides platforms for gut-brain axis studies, chronic condition management, and health data analytics, aiming to integrate cutting‑edge science with everyday health practices. The company publishes extensive medical content and supports developers with APIs for health data, clinical trial information, and personalized health insights.
layout: provider
modified: '2026-11-30'
name: OrphoMed
nav: Providers
network: true
overview: OrphoMed is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Digital Health, Medical Research, and Data Analytics.
random_paper: 22
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.35
      facet: regulatory
      mean: 12.1
      score: 3.1
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.81
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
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
  previous_composite: 4.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: orphomed
tags:
- Company
- Health Tech
- Digital Health
- Medical Research
- Data Analytics
- Patient Care
website: https://www.orphomed.com/
---
