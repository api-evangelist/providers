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
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/gimo/llms/gimo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gimo-llms.txt
- group: other
  href: https://artifacts.apis.io/gimo/hosts/gimo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gimo-hosts.yml
- group: other
  href: https://artifacts.apis.io/gimo/vendors/gimo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gimo-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.gimo.vn/
- group: auth
  href: https://artifacts.apis.io/gimo/security/gimo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gimo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gimo.vn/en/
- group: company
  title: ''
  type: About
  url: https://gimo.vn/en/about-us/
- group: company
  title: ''
  type: Blog
  url: https://gimo.vn/en/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://gimo.vn/en/newsroom/
- group: operate
  title: ''
  type: Contact
  url: https://gimo.vn/en/contact-us/
- group: company
  title: ''
  type: Careers
  url: https://gimo.vn/en/career-opportunities/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gimo.vn/privacy/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gimo.vn/privacy/
created: '2026-12-16'
description: GIMO (Công Ty Cổ Phần GIMO / GIMO Joint Stock Company) is a Y Combinator-backed Vietnamese fintech startup offering a comprehensive employee platform for businesses and workers across Vietnam. Starting from flexible payroll and earned wage access, it extends into welfare benefits such as financial education, healthcare and exclusive shopping utilities, aimed at blue-collar, middle- and low-income workers. Employers adopt it as a benefits program; employees use the GIMO mobile app. No public developer API or documentation is published on its site.
image: https://gimo.vn/wp-content/uploads/2025/04/20250410-141201-1-1024x513.jpg
layout: provider
modified: '2026-12-16'
name: GIMO
nav: Providers
network: true
overview: 'GIMO is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Earned Wage Access, Payroll, and Employee Benefits.


  GIMO''s developer surface includes support, engineering blog, and 11 more developer resources.'
plans:
- name: GIMO Plans Pricing
  plan_count: 0
  slug: gimo-plans-pricing
random_paper: 28
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 18.8
      score: 8.8
      weight: 0.15
    base: 10.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.01
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.8
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - vietnam
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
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
  name: GIMO Domain Security
  slug: gimo-domain-security
  summary_line: TLSv1.2 · DNSSEC
slug: gimo
tags:
- Company
- Fintech
- Earned Wage Access
- Payroll
- Employee Benefits
- Financial Wellness
- Vietnam
website: https://gimo.vn/en/
---
