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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/candoriq/well-known/candoriq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/candoriq-well-known.yml
- group: other
  href: https://artifacts.apis.io/candoriq/hosts/candoriq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/candoriq-hosts.yml
- group: other
  href: https://artifacts.apis.io/candoriq/vendors/candoriq-vendors.yml
  title: ''
  type: Vendors
  url: vendors/candoriq-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.candoriq.com/login
- group: auth
  href: https://artifacts.apis.io/candoriq/security/candoriq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/candoriq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.candoriq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.candoriq.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.candoriq.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.candoriq.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.candoriq.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.candoriq.com/legal/terms-services
- group: start
  title: ''
  type: GettingStarted
  url: https://www.candoriq.com/request-a-demo
coverage:
  checked: '2026-12-13'
  detail: The provider's website offers no developer documentation or API reference, and no machine‑readable contracts were found.
  evidence:
  - status: 200
    url: https://www.candoriq.com/
  reason: no-developer-program
  state: none
created: '2026-12-13'
description: CandorIQ provides an AI‑native workforce planning and compensation platform that helps HR and finance teams model headcount, forecast costs, and automate merit cycles. The solution integrates with HRIS, ATS, payroll and finance systems, offering AI agents for planning, compensation, offers, and workforce trends. Customers report significant reductions in manual effort, faster merit cycles, and improved trust in compensation decisions.
image: https://cdn.prod.website-files.com/6ad5d90dffd5640e370c0e5c/6afbeb008cc4047b5b7b5aeb_OG%20-%20UI%20Image%20A.jpg
layout: provider
modified: '2026-12-13'
name: CandorIQ
nav: Providers
network: true
overview: 'CandorIQ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Workforce Planning, Compensation, and Human Resources.


  CandorIQ''s developer surface includes documentation, engineering blog, pricing, getting-started guide, and 8 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 18.8
      score: 12.1
      weight: 0.15
    base: 16.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.72
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CandorIQ Domain Security
  slug: candoriq-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: candoriq
tags:
- Company
- Artificial Intelligence
- Workforce Planning
- Compensation
- Human Resources
website: https://www.candoriq.com/
---
