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
  href: https://artifacts.apis.io/corecare/hosts/corecare-hosts.yml
  title: ''
  type: Hosts
  url: hosts/corecare-hosts.yml
- group: other
  href: https://artifacts.apis.io/corecare/vendors/corecare-vendors.yml
  title: ''
  type: Vendors
  url: vendors/corecare-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://dashboard.corecare.ai/login
- group: auth
  href: https://artifacts.apis.io/corecare/security/corecare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corecare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://corecare.ai
coverage:
  checked: '2026-12-15'
  detail: No public API documentation or machine‑readable contract is available; the only discovered host api.corecare.ai returns no content.
  evidence:
  - status: error
    url: https://api.corecare.ai
  reason: tenant-only
  state: none
created: '2026-12-14'
description: CoreCare provides an AI-powered platform designed to ensure proactive revenue integrity for long‑term care facilities. The solution unifies state forms, census integrity, and eligibility workflows, helping skilled‑nursing operators improve financial performance, reduce Medicaid write‑offs, and maintain compliance with SOC 2 and HIPAA standards. With over $6 billion in annual revenue optimized across more than 1,500 facilities, CoreCare leverages machine learning to automate billing accuracy, case‑study insights, and operational efficiency across multiple states.
image: https://corecare.ai/wp-content/uploads/2026/03/social-share-default.jpg
layout: provider
modified: '2026-12-14'
name: CoreCare
nav: Providers
network: true
overview: CoreCare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Healthcare, Revenue-Integrity, and Long-Term Care.
random_paper: 36
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 12.1
      score: 3.2
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.61
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CoreCare Domain Security
  slug: corecare-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: corecare
tags:
- Company
- Artificial Intelligence
- Healthcare
- Revenue-Integrity
- Long-Term Care
website: https://corecare.ai
---
