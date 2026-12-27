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
  href: https://artifacts.apis.io/mt-copeland/hosts/mt-copeland-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mt-copeland-hosts.yml
- group: other
  href: https://artifacts.apis.io/mt-copeland/vendors/mt-copeland-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mt-copeland-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mtcopeland.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mtcopeland.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://mtcopeland.com/blog/what-is-grout/
- group: auth
  href: https://artifacts.apis.io/mt-copeland/security/mt-copeland-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mt-copeland-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mtcopeland.com/
- group: other
  title: ''
  type: x-coverage
  url: https://mtcopeland.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://mtcopeland.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: MT Copeland provides training and construction courses through its online platform, focusing on building industry professionals. The company offers a range of educational resources, certifications, and hands‑on workshops designed to improve skills in construction management, safety, and trade techniques. Their services are delivered via a web portal that hosts course materials, schedules, and enrollment tools, aiming to support workforce development in the construction sector.
image: https://mtcopeland.com/wp-content/uploads/2021/02/hero-home.png
layout: provider
modified: '2026-12-16'
name: MT Copeland
nav: Providers
network: true
overview: 'MT Copeland is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Training, Construction, Education, and Online Courses.


  MT Copeland''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 18.4
      score: 8.8
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.24
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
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
  previous_composite: 7.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MT Copeland Domain Security
  slug: mt-copeland-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: mt-copeland
tags:
- Company
- Training
- Construction
- Education
- Online Courses
website: https://mtcopeland.com/
---
