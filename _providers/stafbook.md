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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/stafbook/integrations/stafbook-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/stafbook-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/stafbook/hosts/stafbook-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stafbook-hosts.yml
- group: other
  href: https://artifacts.apis.io/stafbook/vendors/stafbook-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stafbook-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.stafbook.com/
- group: auth
  href: https://artifacts.apis.io/stafbook/security/stafbook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stafbook-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stafbook.com
- group: start
  title: ''
  type: Login
  url: https://app.stafbook.com/
- group: operate
  title: ''
  type: Contact
  url: https://stafbook.com/hello
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stafbook.com/tnc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stafbook.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://id.linkedin.com/company/stafbook-com
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/stafbook
created: '2026-12-23'
description: StafBook ("People First HR Partner") is an Indonesian, Y Combinator-backed all-in-one HR, expense and task management platform. It covers shift scheduling and attendance with lateness and overtime tracking, leave and permission policies through employee self-service (ESS), reimbursement review, SOP task assignment and issue tracking, configurable approval lines and HR policies, and automated payroll with Indonesian PPh 21 and BPJS calculations, delivered through a web dashboard and iOS/Android employee apps, plus a managed HR Services offering. No public developer API or documentation is published.
image: https://stafbook.com/favicon.ico
layout: provider
modified: '2026-12-23'
name: StafBook
nav: Providers
network: true
overview: 'StafBook is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, HRIS, Payroll, and Attendance.


  StafBook''s developer surface includes documentation and 11 more developer resources.'
plans:
- name: StafBook Plans Pricing
  plan_count: 0
  slug: stafbook-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: StafBook Rate Limits
  slug: stafbook-rate-limits
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 18.8
      score: 7.4
      weight: 0.15
    base: 12.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.51
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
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
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: StafBook Domain Security
  slug: stafbook-domain-security
  summary_line: TLSv1.3 · DMARC
slug: stafbook
tags:
- Company
- Human Resources
- HRIS
- Payroll
- Attendance
- Expense Management
- Indonesia
- Y Combinator
website: https://stafbook.com
---
