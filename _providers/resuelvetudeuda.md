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
api_count: 1
apis:
- description: Developer portal for Resuelve Tu Deuda offering information on debt negotiation services.
  name: Resuelve Tu Deuda API
  slug: resuelve-tu-deuda-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/resuelvetudeuda/hosts/resuelvetudeuda-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/resuelvetudeuda-hosts.yml
- group: other
  href: https://artifacts.apis.io/resuelvetudeuda/vendors/resuelvetudeuda-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/resuelvetudeuda-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://resuelvetudeuda.com/terminos-y-condiciones/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://resuelvetudeuda.com/blog/administracion-financiera/proteccion-de-datos-personales/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.resuelvetudeuda.com
- group: company
  title: ''
  type: Blog
  url: https://resuelvetudeuda.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.resuelvetudeuda.com/
- group: auth
  href: https://artifacts.apis.io/resuelvetudeuda/security/resuelvetudeuda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resuelvetudeuda-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://resuelvetudeuda.com/
coverage:
  checked: '2026-12-20'
  detail: Documentation is public but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 0
    url: https://dev.resuelvetudeuda.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Resuelve Tu Deuda is a financial services platform based in Spain that helps consumers negotiate and settle outstanding debts with the assistance of credit repair specialists. The service offers personalized debt repayment plans, credit counseling, and tools to improve credit scores, aiming to provide a transparent and supportive experience for users seeking to resolve their financial obligations.
layout: provider
modified: '2026-12-20'
name: Resuelve Tu Deuda
nav: Providers
network: true
overview: 'Resuelve Tu Deuda is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Debt, Credit Repair, Spain, and Consumer Finance.


  Resuelve Tu Deuda''s developer surface includes engineering blog, documentation, and 7 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.12
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Resuelve Tu Deuda Domain Security
  slug: resuelvetudeuda-domain-security
  summary_line: TLSv1.3 · DMARC
slug: resuelvetudeuda
tags:
- Finance
- Debt
- Credit Repair
- Spain
- Consumer Finance
website: https://resuelvetudeuda.com/
---
