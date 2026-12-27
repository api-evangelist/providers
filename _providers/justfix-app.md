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
- description: API for JustFix home services platform
  name: JustFix API
  slug: api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/justfix-app/hosts/justfix-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/justfix-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/justfix-app/vendors/justfix-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/justfix-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/justfix-app/security/justfix-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/justfix-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.justfix.co.uk/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.justfix.co.uk/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.justfix.co.uk/terms-and-conditions
coverage:
  detail: Documentation pages exist but no machine‑readable OpenAPI, AsyncAPI, GraphQL or gRPC contracts were found.
  evidence:
  - status: 404
    url: https://api.justfix.app/openapi.json
  - status: 404
    url: https://api.justfix.app/openapi.yaml
  - status: 404
    url: https://api.justfix.app/swagger.json
  - status: 404
    url: https://api.justfix.app/v1/openapi.json
  - status: 404
    url: https://api.justfix.app/api-docs
  - status: 404
    url: https://api.justfix.app/docs
  - status: 404
    url: https://api.justfix.app/redoc
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: JustFix provides home upgrade services across the United Kingdom, offering boiler installation, heating, plumbing, leak detection, air‑conditioning and smart‑home device setup. Customers receive a clear upfront price, a 12‑month workmanship guarantee and a single point of contact from quote to completion. The company emphasizes transparent pricing, expert installation and ongoing support, positioning itself as a trusted partner for residential renovations and maintenance.
layout: provider
modified: '2026-11-13'
name: JustFix
nav: Providers
network: true
overview: JustFix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Home Services, Renovation, Plumbing, Heating, and Smart Home.
random_paper: 27
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 8.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.94
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.9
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/justfix-app/justfix-app-2026-12-08T222223.png
security:
- kind: domain-security
  name: JustFix Domain Security
  slug: justfix-app-domain-security
  summary_line: TLSv1.3 · HSTS
slug: justfix-app
tags:
- Home Services
- Renovation
- Plumbing
- Heating
- Smart Home
website: https://www.justfix.co.uk/
---
