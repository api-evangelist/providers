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
  href: https://artifacts.apis.io/relief-cardiovascular/hosts/relief-cardiovascular-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/relief-cardiovascular-hosts.yml
- group: other
  href: https://artifacts.apis.io/relief-cardiovascular/vendors/relief-cardiovascular-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/relief-cardiovascular-vendors.yml
- group: auth
  href: https://artifacts.apis.io/relief-cardiovascular/security/relief-cardiovascular-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relief-cardiovascular-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reliefcardio.com
coverage:
  checked: '2026-12-24'
  detail: The company website https://reliefcardio.com returns a static HTML page with no API documentation or contracts.
  evidence:
  - status: 200
    url: https://reliefcardio.com
  reason: not-a-software-company
  state: none
created: '2026-12-20'
description: Relief Cardiovascular, founded in 2022 and based in Orange County, California, develops transcatheter smart implant systems to manage volume in congestive heart failure. Their flagship Relief System provides autonomous hemodynamic monitoring and venous return modulation, aiming to improve perfusion and reduce hospitalizations for millions of heart failure patients. The company focuses on innovative, adjustable cardiac therapies beyond traditional pharmaceuticals and legacy devices, targeting clinicians and patients seeking advanced heart failure treatment solutions.
layout: provider
modified: '2026-12-20'
name: Relief Cardiovascular
nav: Providers
network: true
overview: Relief Cardiovascular is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Cardiovascular, Heart Failure, and Transcatheter.
random_paper: 7
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.92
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
    developer_ergonomics: 0.0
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Relief Cardiovascular Domain Security
  slug: relief-cardiovascular-domain-security
  summary_line: TLSv1.3 · HSTS
slug: relief-cardiovascular
tags:
- Company
- Medical Devices
- Cardiovascular
- Heart Failure
- Transcatheter
website: https://reliefcardio.com
---
