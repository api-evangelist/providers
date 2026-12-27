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
- group: commercial
  href: https://artifacts.apis.io/formations/plans/formations-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/formations-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/formations/hosts/formations-hosts.yml
  title: ''
  type: Hosts
  url: hosts/formations-hosts.yml
- group: other
  href: https://artifacts.apis.io/formations/vendors/formations-vendors.yml
  title: ''
  type: Vendors
  url: vendors/formations-vendors.yml
- group: auth
  href: https://artifacts.apis.io/formations/security/formations-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formations-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://formationscorp.com
- group: company
  title: ''
  type: Blog
  url: https://formationscorp.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://formationscorp.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://formationscorp.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://formationscorp.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://formationscorp.com/contact-us
coverage:
  checked: '2026-12-16'
  detail: Provider documentation pages exist but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://formationscorp.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Formations Corp provides financial management tools for self‑employed professionals, offering services such as tax planning, S‑Corp formation, bookkeeping, and payroll. Their platform includes a savings calculator, case studies, and resources to help independent workers across industries manage taxes and finances efficiently. The company emphasizes expert support, transparent pricing, and a suite of online tools tailored for freelancers, consultants, and real‑estate professionals.
image: https://formationscorp.com/hubfs/Formations.png
layout: provider
modified: '2026-12-16'
name: Formations Corp
nav: Providers
network: true
overview: 'Formations Corp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Tax Management, Business Formation, Payroll, Bookkeeping, and Self-Employed.


  Formations Corp''s developer surface includes engineering blog, pricing, support, and 7 more developer resources.'
plans:
- name: Formations Corp Plans Pricing
  plan_count: 5
  slug: formations-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 18.8
      score: 10.2
      weight: 0.15
    base: 16.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.15
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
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
  name: Formations Corp Domain Security
  slug: formations-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: formations
tags:
- Tax Management
- Business Formation
- Payroll
- Bookkeeping
- Self-Employed
- Financial Dashboard
- Retirement Benefits
website: https://formationscorp.com
---
