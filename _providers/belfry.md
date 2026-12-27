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
  href: https://artifacts.apis.io/belfry/llms/belfry-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/belfry-llms.txt
- group: auth
  href: https://artifacts.apis.io/belfry/well-known/belfry-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/belfry-status-security.txt
- group: agent
  href: https://artifacts.apis.io/belfry/well-known/belfry-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/belfry-well-known.yml
- group: other
  href: https://artifacts.apis.io/belfry/hosts/belfry-hosts.yml
  title: ''
  type: Hosts
  url: hosts/belfry-hosts.yml
- group: other
  href: https://artifacts.apis.io/belfry/vendors/belfry-vendors.yml
  title: ''
  type: Vendors
  url: vendors/belfry-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.belfrysoftware.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.belfrysoftware.com/tag/news
- group: start
  title: ''
  type: Login
  url: https://www.belfrysoftware.com/login
- group: auth
  href: https://artifacts.apis.io/belfry/security/belfry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/belfry-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.belfrysoftware.com
- group: company
  title: ''
  type: About
  url: https://www.belfrysoftware.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.belfrysoftware.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.belfrysoftware.com/plans
- group: start
  title: ''
  type: Demo
  url: https://www.belfrysoftware.com/demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.belfrysoftware.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.belfrysoftware.com/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/belfry/terms/belfry-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/belfry-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/belfry/privacy/belfry-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/belfry-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/belfry/eligibility/belfry-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/belfry-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/belfry/data-license/belfry-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/belfry-data-license.yml
coverage:
  checked: '2026-09-27'
  detail: Provider's website hosts documentation pages but no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://www.belfrysoftware.com/plans
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-27'
description: Belfry Software provides security guard management software, offering scheduling, timekeeping, operations, payroll, and billing solutions for security companies. Their platform includes AI-driven teammate features, recruiting tools, and on-demand pay for officers, aiming to streamline security operations and improve workforce efficiency.
image: https://cdn.prod.website-files.com/64dd01bc406bf2448a2f2b56/65037007465310f0f8179b6c_Belfry%20Gradient%20Logo%20XXS.png
layout: provider
modified: '2026-09-27'
name: Belfry
nav: Providers
network: true
overview: 'Belfry is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Software, Scheduling, Payroll, and Guard Management.


  Belfry''s developer surface includes engineering blog, pricing, and 18 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 18.8
      score: 16.3
      weight: 0.15
    base: 20.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.75
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 67.9
    operational_transparency: 23.8
  previous_composite: 19.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/belfry/belfry-2026-10-11T101823.png
security:
- kind: domain-security
  name: Belfry Domain Security
  slug: belfry-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: belfry
tags:
- Security
- Software
- Scheduling
- Payroll
- Guard Management
website: https://www.belfrysoftware.com
---
