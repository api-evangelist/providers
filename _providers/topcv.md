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
  href: https://artifacts.apis.io/topcv/hosts/topcv-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/topcv-hosts.yml
- group: other
  href: https://artifacts.apis.io/topcv/vendors/topcv-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/topcv-vendors.yml
- group: auth
  href: https://artifacts.apis.io/topcv/security/topcv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/topcv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.topcv.vn/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/topcv-vietnam
created: '2026-12-23'
description: TopCV (Công ty Cổ phần TopCV Việt Nam, TopCV Vietnam Joint Stock Company) is a Hanoi-based HR technology company that operates TopCV.vn, one of Vietnam's largest online recruitment platforms connecting job seekers with employers, with CV building, job listings and an employer recruitment site at tuyendung.topcv.vn. Its HR ecosystem also includes TestCenter.vn (competency assessment), HappyTime.vn (employee experience) and SHiring.ai (recruitment management), and it publishes annual Vietnam recruitment market reports. No public developer API is documented on its readable pages.
image: https://media.licdn.com/dms/image/v2/D560BAQEUyqN0faHV1A/company-logo_200_200/company-logo_200_200/0/1731393063984/topcv_vietnam_logo?e=2147483647&v=beta&t=R6z86bewYOjfML6w_uo3JsD44iTSFAlwir43_rcD7nk
layout: provider
modified: '2026-12-24'
name: TopCV
nav: Providers
network: true
overview: TopCV is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Job Board, HR Technology, and Human Resources.
random_paper: 36
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.66
      facet: regulatory
      mean: 18.8
      score: 1.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.17
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TopCV Domain Security
  slug: topcv-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: topcv
tags:
- Company
- Recruiting
- Job Board
- HR Technology
- Human Resources
- Vietnam
- Careers
website: https://www.topcv.vn/
---
