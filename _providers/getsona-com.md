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
  href: https://artifacts.apis.io/getsona-com/hosts/getsona-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getsona-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getsona-com/vendors/getsona-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getsona-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sona.ai/privacy-policy?hsLang=en
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sona.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.sona.ai/blog
- group: auth
  href: https://artifacts.apis.io/getsona-com/security/getsona-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getsona-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getsona.com
- group: other
  href: https://artifacts.apis.io/getsona-com/privacy/getsona-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/getsona-com-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.getsona.com
  reason: no-developer-program
  state: none
created: '2026-10-22'
description: Sona provides an AI‑powered platform for workforce decisions that includes labour demand forecasting, autonomous scheduling, HR tools for frontline teams, payroll automation, an AI assistant, applicant tracking, learning management, reporting and integrations. The platform is aimed at large organisations in industries such as hospitality, hotels, care, retail and logistics, and is offered in the United States and the United Kingdom.
image: https://www.sona.ai/hubfs/sona-thumbnail.webp
layout: provider
modified: '2026-10-22'
name: Sona
nav: Providers
network: true
overview: 'Sona is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Workforce Management, Artificial Intelligence, Scheduling, Forecasting, and Human Resources.


  Sona''s developer surface includes pricing, engineering blog, and 6 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.83
      facet: regulatory
      mean: 18.8
      score: 6.6
      weight: 0.15
    base: 9.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.71
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getsona-com/getsona-com-2026-11-03T132758.png
security:
- kind: domain-security
  name: Sona Domain Security
  slug: getsona-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getsona-com
tags:
- Workforce Management
- Artificial Intelligence
- Scheduling
- Forecasting
- Human Resources
- Payroll
- Hospitality
- Logistics
website: https://www.getsona.com
---
