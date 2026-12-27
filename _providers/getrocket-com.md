---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- group: other
  href: https://artifacts.apis.io/getrocket-com/hosts/getrocket-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getrocket-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getrocket-com/vendors/getrocket-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getrocket-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/getrocket-com/security/getrocket-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getrocket-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getrocket.com/
- group: company
  title: ''
  type: About
  url: https://www.getrocket.com/about/
- group: operate
  title: ''
  type: Contact
  url: https://calendly.com/d/3nk-9br-xvd
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getrocket.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getrocket.com/terms-of-service/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getrocket/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/getrocket
created: '2026-12-16'
description: Rocket (Rocket Recruiting, operated by Neatly Technologies, Inc.) is an AI-native recruiting firm for high-growth technology startups, founded in 2017. It places engineering, product, go-to-market, finance, HR, operations and executive roles for companies from Series A to IPO, with recruiters in San Francisco, Toronto, New York and remote across the USA and Canada. Rocket does not publish a public API or developer documentation on its website.
image: https://www.getrocket.com/og/og-image-1200x630@2x.png
layout: provider
modified: '2026-12-16'
name: Rocket
nav: Providers
network: true
overview: Rocket is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Hiring, Talent Acquisition, and Startups.
plans:
- name: Rocket Plans Pricing
  plan_count: 0
  slug: getrocket-com-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Rocket Rate Limits
  slug: getrocket-com-rate-limits
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 18.8
      score: 10.2
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.93
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 17.0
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
  previous_composite: 6.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rocket Domain Security
  slug: getrocket-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: getrocket-com
tags:
- Company
- Recruiting
- Hiring
- Talent Acquisition
- Startups
- Staffing
- Human Resources
website: https://www.getrocket.com/
---
