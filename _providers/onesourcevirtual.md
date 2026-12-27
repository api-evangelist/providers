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
- group: agent
  href: https://artifacts.apis.io/onesourcevirtual/well-known/onesourcevirtual-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onesourcevirtual-well-known.yml
- group: other
  href: https://artifacts.apis.io/onesourcevirtual/hosts/onesourcevirtual-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onesourcevirtual-hosts.yml
- group: other
  href: https://artifacts.apis.io/onesourcevirtual/vendors/onesourcevirtual-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onesourcevirtual-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.onesourcevirtual.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onesourcevirtual.com/privacy
- group: other
  title: ''
  type: Leadership
  url: https://www.onesourcevirtual.com/company/leadership
- group: company
  title: ''
  type: Blog
  url: https://blog.onesourcevirtual.com/resources/blog?hsLang=en
- group: auth
  href: https://artifacts.apis.io/onesourcevirtual/security/onesourcevirtual-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onesourcevirtual-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.onesourcevirtual.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://www.onesourcevirtual.com/mcp
  - status: 403
    url: https://blog.onesourcevirtual.com/mcp
  - status: 403
    url: https://lp.onesourcevirtual.com/mcp
  - status: 401
    url: https://support.onesourcevirtual.com/mcp/v1
  - status: 200
    url: https://www.onesourcevirtual.com
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: OneSource Virtual is the only Workday-exclusive partner combining in-tenant technology with expert-managed payroll, benefits, finance, and earned wage access. It operates Workday payroll, benefits, and finance solutions, offering confidence and compliance for enterprises.
image: https://www.onesourcevirtual.com/hubfs/home_page_featured_image_2.png
layout: provider
modified: '2026-12-17'
name: OneSource Virtual
nav: Providers
network: true
overview: 'OneSource Virtual is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payroll, Benefits, Finance, and Workday.


  OneSource Virtual''s developer surface includes support, engineering blog, and 7 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 18.8
      score: 12.6
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.17
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OneSource Virtual Domain Security
  slug: onesourcevirtual-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: onesourcevirtual
tags:
- Company
- Payroll
- Benefits
- Finance
- Workday
website: https://www.onesourcevirtual.com
---
