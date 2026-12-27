---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.leif.org/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/leif_stock/
- group: auth
  href: https://artifacts.apis.io/leif/security/leif-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leif-domain-security.yml
- group: design
  href: https://artifacts.apis.io/leif/lifecycle/leif-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/leif-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/leif/well-known/leif-well-known.yml
  title: ''
  type: WellKnownProbe
  url: well-known/leif-well-known.yml
- group: build
  href: https://artifacts.apis.io/leif/packages/leif-packages.yml
  title: ''
  type: Packages
  url: packages/leif-packages.yml
- group: commercial
  href: https://artifacts.apis.io/leif/plans/leif-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leif-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/leif/rate-limits/leif-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/leif-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/leif/llms/leif-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leif-llms.txt
coverage:
  checked: '2026-08-25'
  detail: Leif's entire public surface is dark — leif.org and www.leif.org terminate the TLS handshake at their Webflow edge, app.leif.org returns 504 on every path, the leiforg.zendesk.com help center is gone, and the api.leif.org / sandbox.leif.org AWS API Gateway hosts answer only the unmatched-route default "Missing Authentication Token", with the last successful Internet Archive capture of the site dated 2025-11-09.
  evidence:
  - status: 0
    url: https://www.leif.org/
  - status: 504
    url: https://app.leif.org/login
  - status: 403
    url: https://api.leif.org/openapi.json
  - status: 404
    url: https://leiforg.zendesk.com/hc/en-us
  - status: 404
    url: https://partners.leif.org/isa/leif
  reason: defunct
  state: none
created: '2026-08-25'
description: 'Leif (Leif Technologies, Inc.) was a New York City education-finance technology company, founded in 2017 by Francis Larson, Jeffrey Groeber and Richard Lee, that built an end-to-end platform for designing, originating, servicing and financing outcomes-aligned tuition products for schools and bootcamps. Its product line covered Income Share Agreements, contingent payment plans, tuition installment plans and upfront payment, alongside career-services and advisory-insights modules, and the platform handled student identity verification, credit evaluation, income verification, disbursement, payment collection and program reporting for its school partners. Leif publicly claimed more than 20,000 originations across 200+ partner schools and over $400 million in arranged financing, and it raised a strategic financing round totalling more than $60 million in 2021. Leif never operated a public developer program: the archived marketing site carries no developer portal, API reference or
  documentation nav, and the only API surface ever visible was the private JSON API behind its own student and school applications (leif.org/api/*). As of the 2026-08-25 probe the company''s entire public surface is dark — leif.org and www.leif.org fail the TLS handshake at their Webflow edge, app.leif.org returns 504 on every path, the Zendesk help center is gone, and the api.leif.org and sandbox.leif.org AWS API Gateway hosts answer only "Missing Authentication Token".'
layout: provider
modified: '2026-08-25'
name: Leif
nav: Providers
network: true
overview: Leif is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Education Finance, Income Share Agreement, and Student Lending.
plans:
- name: Leif Plans Pricing
  plan_count: 0
  slug: leif-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Leif Rate Limits
  slug: leif-rate-limits
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.48
      facet: regulatory
      mean: 18.4
      score: 1.9
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.7
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 2.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Leif Domain Security
  slug: leif-domain-security
  summary_line: DMARC
slug: leif
tags:
- Company
- Education
- Education Finance
- Income Share Agreement
- Student Lending
- Fintech
- Financial Services
- Tuition
- Payments
- Lending
- New York
website: https://www.leif.org/
---
