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
- description: FlexWage provides Earned Wage Access and financial wellness APIs for employers and employees.
  name: FlexWage API
  slug: flexwage-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/flexwage-solutions/hosts/flexwage-solutions-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flexwage-solutions-hosts.yml
- group: other
  href: https://artifacts.apis.io/flexwage-solutions/vendors/flexwage-solutions-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flexwage-solutions-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flexwage.com/terms-of-use
- group: start
  title: ''
  type: SignUp
  url: https://flexwage.com/register/
- group: auth
  title: ''
  type: Security
  url: https://flexwage.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flexwage.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://flexwage.com/category/news/
- group: company
  title: ''
  type: Blog
  url: https://flexwage.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FlexWage
- group: auth
  href: https://artifacts.apis.io/flexwage-solutions/security/flexwage-solutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flexwage-solutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flexwage.com/
coverage:
  checked: '2026-12-02'
  detail: No public API documentation or machine‑readable contract was found on FlexWage's site.
  evidence:
  - status: 200
    url: https://flexwage.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: FlexWage Solutions provides financial wellness and earned wage access solutions for employees. Their OnDemand Pay product lets workers access earned wages early without a loan, and the Sum180 app offers financial guidance and tracking. Founded by industry veterans, FlexWage aims to improve employee financial health through innovative payroll and benefits technology.
layout: provider
modified: '2026-12-01'
name: FlexWage Solutions
nav: Providers
network: true
overview: 'FlexWage Solutions is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Wellness, Earned Wage Access, Payroll Solutions, and Employee Benefits.


  FlexWage Solutions'' developer surface includes signup flow, engineering blog, and 9 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 18.8
      score: 15.2
      weight: 0.15
    base: 13.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.86
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flexwage-solutions/flexwage-solutions-2026-12-08T205911.png
security:
- kind: domain-security
  name: FlexWage Solutions Domain Security
  slug: flexwage-solutions-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flexwage-solutions
tags:
- Company
- Financial Wellness
- Earned Wage Access
- Payroll Solutions
- Employee Benefits
website: https://flexwage.com/
---
