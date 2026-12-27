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
  href: https://artifacts.apis.io/testmart/hosts/testmart-hosts.yml
  title: ''
  type: Hosts
  url: hosts/testmart-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.testmart.com/terms-of-use.cfm
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.testmart.com/privacy.cfm
- group: auth
  href: https://artifacts.apis.io/testmart/security/testmart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/testmart-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.testmart.com
- group: commercial
  href: https://artifacts.apis.io/testmart/terms/testmart-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/testmart-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/testmart/privacy/testmart-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/testmart-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/testmart/eligibility/testmart-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/testmart-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/testmart/data-license/testmart-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/testmart-data-license.yml
coverage:
  checked: '2026-10-23'
  detail: The provider's website offers product listings but no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://www.testmart.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-22'
description: TestMart is a leading government procurement platform specializing in test and measurement equipment. It connects agencies with a wide range of products such as cable and antenna analyzers, digital multimeters, oscilloscopes, and signal generators. The site offers detailed product listings, pricing, and support contacts, serving as a comprehensive resource for public sector buyers seeking reliable testing tools.
layout: provider
modified: '2026-10-22'
name: TestMart
nav: Providers
network: true
overview: TestMart is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government, Procurement, Test Equipment, and Marketplace.
random_paper: 4
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.56
      facet: regulatory
      mean: 13.3
      score: 9.6
      weight: 0.15
    base: 10.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.87
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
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
  previous_composite: 9.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TestMart Domain Security
  slug: testmart-domain-security
  summary_line: TLSv1.2 · DMARC
slug: testmart
tags:
- Company
- Government
- Procurement
- Test Equipment
- Marketplace
website: https://www.testmart.com
---
