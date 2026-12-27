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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/loannow/hosts/loannow-hosts.yml
  title: ''
  type: Hosts
  url: hosts/loannow-hosts.yml
- group: other
  href: https://artifacts.apis.io/loannow/vendors/loannow-vendors.yml
  title: ''
  type: Vendors
  url: vendors/loannow-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.loannow.com/terms-of-site/
- group: operate
  title: ''
  type: Support
  url: http://support.loannow.com/support/home
- group: auth
  title: ''
  type: Security
  url: https://www.loannow.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.loannow.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.loannow.com/blog/
- group: auth
  href: https://artifacts.apis.io/loannow/security/loannow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loannow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.loannow.com
coverage:
  checked: '2026-12-06'
  detail: OpenAPI spec endpoint returned HTTP 500 with HTML, no machine‑readable contract found.
  evidence:
  - status: 500
    url: https://www.loannow.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Loannow provides a platform for loan management and financing solutions, enabling businesses and individuals to access tailored credit products through a digital interface. The service focuses on streamlining loan applications, approvals, and servicing, offering APIs that integrate loan data, payment schedules, and borrower information into third‑party applications. By leveraging modern fintech infrastructure, Loannow aims to improve financial inclusion and operational efficiency for lenders and borrowers alike.
layout: provider
modified: '2026-12-06'
name: LoanNow
nav: Providers
network: true
overview: 'LoanNow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Fintech, Loans, and Lending.


  LoanNow''s developer surface includes support, engineering blog, and 7 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 9.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.46
  coverage:
    artifact_dirs: 9
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 35.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/loannow/loannow-2026-12-08T225100.png
security:
- kind: domain-security
  name: LoanNow Domain Security
  slug: loannow-domain-security
  summary_line: TLSv1.3 · DMARC
slug: loannow
tags:
- Finance
- Fintech
- Loans
- Lending
website: https://www.loannow.com
---
