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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/goedvps-com/plans/goedvps-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/goedvps-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/goedvps-com/llms/goedvps-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goedvps-com-llms.txt
- group: other
  href: https://artifacts.apis.io/goedvps-com/hosts/goedvps-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goedvps-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/goedvps-com/vendors/goedvps-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/goedvps-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/goedvps-com/security/goedvps-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goedvps-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goedvps.com/
- group: docs
  title: ''
  type: Documentation
  url: https://goedvps.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://goedvps.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dash.goedvps.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dash.goedvps.com/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dash.goedvps.com
coverage:
  checked: '2026-11-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on the API host.
  evidence:
  - status: 0
    url: https://api.goedvps.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: GoedVPS is a small Dutch team building a European place to host apps built with AI. They emphasize data residency in the Netherlands to avoid US legal reach, offer GDPR‑friendly hosting, and provide transparent billing via iDEAL or credit card. Their platform runs on Dutch servers, gives each workspace dedicated resources, and promises that code remains the customer’s property. The service targets developers who want AI‑enhanced applications with fast European latency and compliance simplicity.
image: https://goedvps.com/static/images/demo-poster.png
layout: provider
modified: '2026-11-10'
name: GoedVPS
nav: Providers
network: true
overview: 'GoedVPS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud, Hosting, Artificial Intelligence, and GDPR.


  GoedVPS''s developer surface includes documentation, pricing, and 9 more developer resources.'
plans:
- name: GoedVPS Plans Pricing
  plan_count: 5
  slug: goedvps-com-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 19.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.57
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goedvps-com/goedvps-com-2026-12-08T212709.png
security:
- kind: domain-security
  name: GoedVPS Domain Security
  slug: goedvps-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: goedvps-com
tags:
- Company
- Cloud
- Hosting
- Artificial Intelligence
- GDPR
- Netherlands
website: https://goedvps.com/
---
