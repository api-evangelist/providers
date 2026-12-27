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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documented via Swagger UI but no machine‑readable OpenAPI spec discovered.
  name: MedRecPro API
  slug: medrecpro-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/medrecpro-com/well-known/medrecpro-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/medrecpro-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/medrecpro-com/hosts/medrecpro-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/medrecpro-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/medrecpro-com/vendors/medrecpro-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/medrecpro-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://medrecpro.com/api/auth/login/Google?returnUrl=https%3A%2F%2Fmedrecpro.com%2FHome%2FChat
- group: auth
  href: https://artifacts.apis.io/medrecpro-com/security/medrecpro-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medrecpro-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://medrecpro.com/
- group: docs
  title: ''
  type: Documentation
  url: https://medrecpro.com/docs/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://medrecpro.com/api/swagger/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://medrecpro.com/docs/mcp-getting-started
- group: commercial
  title: ''
  type: TermsOfService
  url: https://medrecpro.com/Home/Terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://medrecpro.com/Home/Privacy
coverage:
  checked: '2026-11-18'
  detail: Swagger UI page returns HTML shell without a downloadable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.medrecpro.com/api/swagger/index.html
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: MedRecPro provides an open-source platform for managing FDA pharmaceutical labeling data (SPL). It offers a REST API with 40+ endpoints for CRUD, search, import of SPL ZIP files, AI‑powered natural language queries via Claude, and Model Context Protocol integration. The service includes comprehensive documentation, OAuth 2.1 security, and open‑source licensing under Apache 2.0.
layout: provider
modified: '2026-11-18'
name: MedRecPro
nav: Providers
network: true
overview: 'MedRecPro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Pharmaceuticals, Data Management, and Open Source.


  MedRecPro''s developer surface includes documentation, API reference, getting-started guide, and 8 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 12.1
      score: 11.3
      weight: 0.15
    base: 15.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.46
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/medrecpro-com/medrecpro-com-2026-12-08T230611.png
security:
- kind: domain-security
  name: MedRecPro Domain Security
  slug: medrecpro-com-domain-security
  summary_line: TLSv1.3
slug: medrecpro-com
tags:
- Healthcare
- Pharmaceuticals
- Data Management
- Open Source
website: https://medrecpro.com/
---
