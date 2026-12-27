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
- group: build
  href: https://artifacts.apis.io/dili/integrations/dili-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dili-integration-edges.yml
- group: design
  href: https://artifacts.apis.io/dili/conformance/dili-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dili-conformance.yml
- group: other
  href: https://artifacts.apis.io/dili/hosts/dili-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dili-hosts.yml
- group: other
  href: https://artifacts.apis.io/dili/vendors/dili-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dili-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dili/security/dili-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dili-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dili.com/
- group: company
  title: ''
  type: About
  url: https://www.dili.com/about/
- group: company
  title: ''
  type: Careers
  url: https://www.dili.com/careers/
- group: other
  title: ''
  type: CaseStudies
  url: https://www.dili.com/case-studies/
- group: start
  title: ''
  type: Login
  url: https://pwa.dili.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dili.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dili.com/privacy/
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/dili
coverage:
  checked: '2026-12-15'
  detail: dili.com's sitemap lists only marketing pages (about, careers, case studies, landing, terms, privacy) and pwa.dili.ai is a customer sign-in app; no API reference, developer docs, llms.txt or OpenAPI/GraphQL/MCP contract was found on www.dili.com, pwa.dili.ai, api.dili.ai or api.dili.com.
  evidence:
  - status: 200
    url: https://www.dili.com/
  - status: 200
    url: https://www.dili.com/sitemap.xml
  - status: 404
    url: https://www.dili.com/llms.txt
  - status: 200
    url: https://pwa.dili.ai/
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: Dili is a Y Combinator-backed company building compliance software and expert services for regulated industries, describing itself as the operating system for compliance in the built world. Its platform covers prevailing wage tracking, apprenticeship monitoring, certified payroll review and project closeout for EPCs, developers and federally funded projects, including solar and other infrastructure work. Customers sign in to its web application at pwa.dili.ai. No public developer API or API documentation is published on its site.
image: https://www.dili.com/favicon.ico
layout: provider
modified: '2026-12-15'
name: Dili
nav: Providers
network: true
overview: Dili is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compliance, Prevailing Wage, Certified Payroll, and Construction.
plans:
- name: Dili Plans Pricing
  plan_count: 0
  slug: dili-plans-pricing
random_paper: 18
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 18.8
      score: 13.4
      weight: 0.15
    base: 10.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.55
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 27.7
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
  previous_composite: 9.4
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dili Domain Security
  slug: dili-domain-security
  summary_line: TLSv1.3 · HSTS
slug: dili
tags:
- Company
- Compliance
- Prevailing Wage
- Certified Payroll
- Construction
- Apprenticeship
- RegTech
website: https://www.dili.com/
---
