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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MISMO provides data standards and XML schemas for mortgage industry; documentation is available as PDF but no machine-readable API contract was found.
  name: MISMO API
  slug: mismo-api
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/mortgage-industry-standards-maintenance-organization-mismo/changelog/mortgage-industry-standards-maintenance-organization-mismo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mortgage-industry-standards-maintenance-organization-mismo-changelog.yml
- group: agent
  href: https://artifacts.apis.io/mortgage-industry-standards-maintenance-organization-mismo/well-known/mortgage-industry-standards-maintenance-organization-mismo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mortgage-industry-standards-maintenance-organization-mismo-well-known.yml
- group: other
  href: https://artifacts.apis.io/mortgage-industry-standards-maintenance-organization-mismo/hosts/mortgage-industry-standards-maintenance-organization-mismo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mortgage-industry-standards-maintenance-organization-mismo-hosts.yml
- group: other
  href: https://artifacts.apis.io/mortgage-industry-standards-maintenance-organization-mismo/vendors/mortgage-industry-standards-maintenance-organization-mismo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mortgage-industry-standards-maintenance-organization-mismo-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mismo.org/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.mismo.org/register-for-a-summit
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mismo.org/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://www.mismo.org/docs/mismolibraries/active-(documents/getting-started-with-the-mismo-api-toolkit.pdf?sfvrsn=15289242_3
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.mismo.org/standards-resources/life-of-loan/release-notes
- group: auth
  href: https://artifacts.apis.io/mortgage-industry-standards-maintenance-organization-mismo/security/mortgage-industry-standards-maintenance-organization-mismo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mortgage-industry-standards-maintenance-organization-mismo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mismo.org
- group: commercial
  href: https://artifacts.apis.io/mortgage-industry-standards-maintenance-organization-mismo/terms/mortgage-industry-standards-maintenance-organization-mismo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mortgage-industry-standards-maintenance-organization-mismo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mortgage-industry-standards-maintenance-organization-mismo/privacy/mortgage-industry-standards-maintenance-organization-mismo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mortgage-industry-standards-maintenance-organization-mismo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mortgage-industry-standards-maintenance-organization-mismo/eligibility/mortgage-industry-standards-maintenance-organization-mismo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mortgage-industry-standards-maintenance-organization-mismo-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mortgage-industry-standards-maintenance-organization-mismo/data-license/mortgage-industry-standards-maintenance-organization-mismo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mortgage-industry-standards-maintenance-organization-mismo-data-license.yml
coverage:
  checked: '2026-10-26'
  detail: Documentation is provided as PDF files with no machine‑readable OpenAPI/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://www.mismo.org/docs/mismolibraries/active-(documents/getting-started-with-the-mismo-api-toolkit.pdf?sfvrsn=15289242_3
  reason: pdf-only-docs
  state: unreadable
created: '2026-10-26'
description: Mortgage Industry Standards Maintenance Organization (MISMO) is a nonprofit association that develops and maintains data standards for the mortgage finance industry. It provides a comprehensive reference model, logical data models, XML schemas, and implementation guides that enable consistent data exchange among lenders, servicers, investors, and technology providers. MISMO’s resources support regulatory compliance, improve operational efficiency, and foster innovation across the mortgage ecosystem.
image: https://www.mismo.org/images/mismolibraries/active/mismo-logo-high-res_50percent.png?sfvrsn=97977f5f_1
layout: provider
modified: '2026-10-26'
name: Mortgage Industry Standards Maintenance Organization (MISMO)
nav: Providers
network: true
overview: 'Mortgage Industry Standards Maintenance Organization (MISMO) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mortgage, Standards, Data, and Finance.


  Mortgage Industry Standards Maintenance Organization (MISMO)''s developer surface includes changelog, signup flow, documentation, and 12 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 8.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.51
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 7.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mortgage-industry-standards-maintenance-organization-mismo/mortgage-industry-standards-maintenance-organization-mismo-2026-11-03T135846.png
security:
- kind: domain-security
  name: Mortgage Industry Standards Maintenance Organization (MISMO) Domain Security
  slug: mortgage-industry-standards-maintenance-organization-mismo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mortgage-industry-standards-maintenance-organization-mismo
tags:
- Company
- Mortgage
- Standards
- Data
- Finance
website: https://www.mismo.org
---
