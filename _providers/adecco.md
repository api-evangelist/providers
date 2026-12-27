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
  href: https://artifacts.apis.io/adecco/hosts/adecco-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adecco-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://www.adecco.com/bg-bg/blog
- group: auth
  href: https://artifacts.apis.io/adecco/security/adecco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adecco-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adecco.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.adecco.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.adecco.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.adecco.com/contact-us
coverage:
  checked: '2026-11-24'
  detail: Adecco runs a jobs and staffing website with no developer portal; api.adecco.com root returns 404, www.adecco.com/llms.txt is empty, and developer.adecco.com does not resolve.
  evidence:
  - status: 404
    url: https://api.adecco.com/
  - status: 200
    url: https://adecco.com/
  - status: 403
    url: https://www.adecco.com/mcp
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: Adecco is a global staffing and workforce solutions brand of The Adecco Group, connecting job seekers with temporary, permanent and contract work and offering recruitment, outsourcing and talent services to employers worldwide. It publishes no public developer program, API documentation or machine-readable API contract.
layout: provider
modified: '2026-11-24'
name: Adecco
nav: Providers
network: true
overview: 'Adecco is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Staffing, Recruiting, Human Resources, and Job.


  Adecco''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.22
      facet: regulatory
      mean: 18.8
      score: 10.7
      weight: 0.15
    base: 9.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.05
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.0
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adecco/adecco-2026-12-08T091112.png
security:
- kind: domain-security
  name: Adecco Domain Security
  slug: adecco-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: adecco
tags:
- Company
- Staffing
- Recruiting
- Human Resources
- Job
- Workforce Solutions
website: https://adecco.com/
---
