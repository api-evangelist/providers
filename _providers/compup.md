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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/compup/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/compup/hosts/compup-hosts.yml
  title: ''
  type: Hosts
  url: hosts/compup-hosts.yml
- group: other
  href: https://artifacts.apis.io/compup/vendors/compup-vendors.yml
  title: ''
  type: Vendors
  url: vendors/compup-vendors.yml
- group: auth
  href: https://artifacts.apis.io/compup/security/compup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/compup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.compup.io
- group: company
  title: ''
  type: AboutUs
  url: https://www.compup.io/about-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.compup.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.compup.io/privacy
coverage:
  checked: '2026-12-14'
  detail: CompUp provides a compensation management SaaS product but offers no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://www.compup.io
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: CompUp provides a cloud‑based compensation management platform that helps enterprises design, administer, and analyze employee pay structures. The solution offers tools for salary planning, rewards statements, candidate offer workflows, and people analytics, aiming to eliminate pay disparities and improve talent retention. Backed by Y‑Combinator and 3S Capital, CompUp serves over 100 clients across more than 140 countries, supporting multi‑currency compensation in 80+ currencies.
layout: provider
modified: '2026-12-14'
name: CompUp
nav: Providers
network: true
overview: CompUp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compensation, Human Resources, Software-as-a-Service, and Startups.
random_paper: 20
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 18.8
      score: 11.6
      weight: 0.15
    base: 9.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.04
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 6.3
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 8.0
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CompUp Domain Security
  slug: compup-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: compup
tags:
- Company
- Compensation
- Human Resources
- Software-as-a-Service
- Startups
website: https://www.compup.io
---
