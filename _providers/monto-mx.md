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
- description: Monto provides fintech employee benefit APIs, but the API requires authentication and no public OpenAPI spec is available.
  name: Monto API
  slug: monto-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/monto-mx/llms/monto-mx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/monto-mx-llms.txt
- group: other
  href: https://artifacts.apis.io/monto-mx/hosts/monto-mx-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/monto-mx-hosts.yml
- group: other
  href: https://artifacts.apis.io/monto-mx/vendors/monto-mx-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/monto-mx-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.monto.mx/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.monto.mx/privacy-policy
- group: auth
  href: https://artifacts.apis.io/monto-mx/security/monto-mx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monto-mx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.monto.mx/
coverage:
  checked: '2026-12-22'
  detail: API endpoints return 403 Forbidden, indicating authentication is required.
  evidence:
  - status: 403
    url: https://api.monto.mx/openapi.json
  reason: auth-required
  state: gated
created: '2026-12-22'
description: Monto is a fintech platform offering employee benefit solutions in Mexico, providing advances, loans, insurance, medical consultations, discounts and more. It serves companies such as Soriana and Farmacias Benavides, enabling them to improve employee satisfaction and financial wellbeing through a digital benefits marketplace.
image: https://monto.mx/og_monto.png
layout: provider
modified: '2026-12-22'
name: Monto
nav: Providers
network: true
overview: Monto is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Employee Benefits, Mexico, Platform, and Financial Wellbeing.
random_paper: 31
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.01
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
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
  name: Monto Domain Security
  slug: monto-mx-domain-security
  summary_line: TLSv1.3 · HSTS
slug: monto-mx
tags:
- Fintech
- Employee Benefits
- Mexico
- Platform
- Financial Wellbeing
website: https://www.monto.mx/
---
