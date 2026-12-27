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
    markdown_negotiation: true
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
  score: 18.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public REST Booking API for searching interpreters.
  name: Booking API
  slug: booking-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/tolk2go-com/plans/tolk2go-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tolk2go-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tolk2go-com/llms/tolk2go-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tolk2go-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tolk2go-com/well-known/tolk2go-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tolk2go-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tolk2go-com/hosts/tolk2go-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tolk2go-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tolk2go-com/vendors/tolk2go-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tolk2go-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tolk2go.com/en/page/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.tolk2go.com/en/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tolk2go.com/en/page/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tolk2go.com/en/page/pricing
- group: auth
  href: https://artifacts.apis.io/tolk2go-com/security/tolk2go-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tolk2go-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tolk2go.com/
coverage:
  checked: '2026-11-26'
  detail: OpenAPI and API reference URLs return 401 Unauthorized, indicating authentication is required.
  evidence:
  - status: 401
    url: https://api.tolk2go.com/openapi.json
  - status: 401
    url: https://api.tolk2go.com/api
  reason: auth-required
  state: gated
created: '2026-11-26'
description: Tolk2Go is an interpreter agency and online booking platform for sworn and certified interpreters across the Netherlands, Belgium, Luxembourg, Germany and France. It offers 24/7 booking with transparent pricing, no quotes, and instant confirmation for over 2600 interpreters speaking 190+ languages. The public REST Booking API enables searching for interpreters without authentication.
image: https://www.tolk2go.com/uploads/images/others/1568130151905.png
layout: provider
modified: '2026-11-26'
name: Tolk2Go
nav: Providers
network: true
overview: 'Tolk2Go is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Interpreter, Booking, Europe, and Language.


  Tolk2Go''s developer surface includes support, pricing, and 9 more developer resources.'
plans:
- name: Tolk2Go Plans Pricing
  plan_count: 1
  slug: tolk2go-com-plans-pricing
random_paper: 30
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 15.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.18
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tolk2Go Domain Security
  slug: tolk2go-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tolk2go-com
tags:
- Interpreter
- Booking
- Europe
- Language
website: https://tolk2go.com/
---
