---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: Read-only Model Context Protocol connection that supplies live Happl employee benefits data to Microsoft Copilot, ChatGPT, Claude and Gemini. Per happl.com/mcp, customers add Happl from their assistan
  name: Happl MCP
  slug: happl-mcp
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/happl/plans/happl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/happl-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/happl/conventions/happl-conventions.yml
  title: ''
  type: Conventions
  url: conventions/happl-conventions.yml
- group: design
  href: https://artifacts.apis.io/happl/conformance/happl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/happl-conformance.yml
- group: agent
  href: https://artifacts.apis.io/happl/llms/happl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/happl-llms.txt
- group: other
  href: https://artifacts.apis.io/happl/hosts/happl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/happl-hosts.yml
- group: build
  href: https://artifacts.apis.io/happl/integrations/happl-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/happl-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/happl/vendors/happl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/happl-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://happl.com/resources/guides
- group: company
  title: ''
  type: Website
  url: https://happl.com/
- group: company
  title: ''
  type: About
  url: https://happl.com/about
- group: company
  title: ''
  type: Blog
  url: https://happl.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://happl.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.happl.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://happl.com/legal/employer-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://happl.com/legal/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://happl.com/legal/security
- group: agent
  title: ''
  type: LLMsTxt
  url: https://happl.com/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/happl/
- group: auth
  href: https://artifacts.apis.io/happl/security/happl-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/happl-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/happl/security/happl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/happl-domain-security.yml
created: '2026-12-16'
description: Happl (Happl Ltd, registered in England and Wales, formerly Tahora; Y Combinator backed) is a global employee benefits platform that HR, reward and finance teams use to run benefits, insurance, flex spend allowances and reward and recognition for employees across many countries from one system. It connects to HR systems, payroll and benefit providers so that eligibility, enrolment and payroll deductions update automatically when an employee record changes, and it publishes a Happl MCP server for connecting AI tools. Headquartered in London with an office in New York.
image: https://cdn.prod.website-files.com/62f3ec776d43f24bab1af55a/6aaae470b8118b0af6395f16_open%20graph%20dark.png
layout: provider
modified: '2026-12-16'
name: Happl
nav: Providers
network: true
overview: 'Happl is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Employee Benefits, Human Resources, Insurance, and Payroll.


  Happl''s developer surface includes documentation, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: Happl Plans Pricing
  plan_count: 3
  slug: happl-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Happl Rate Limits
  slug: happl-rate-limits
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.08
      facet: regulatory
      mean: 16.6
      score: 23.8
      weight: 0.15
    base: 21.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.99
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.8
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Happl Domain Security
  slug: happl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Happl Trust Center
  slug: happl-trust-center
  summary_line: trust center published
slug: happl
tags:
- Company
- Employee Benefits
- Human Resources
- Insurance
- Payroll
- Reward and Recognition
- Benefits Administration
website: https://happl.com/
---
