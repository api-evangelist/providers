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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/fjordgull-com/llms/fjordgull-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fjordgull-com-llms.txt
- group: other
  href: https://artifacts.apis.io/fjordgull-com/hosts/fjordgull-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fjordgull-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fjordgull-com/vendors/fjordgull-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fjordgull-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fjordgull-com/security/fjordgull-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fjordgull-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fjordgull.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://fjordgull.com/bestill
- group: operate
  title: ''
  type: Support
  url: https://fjordgull.com/#faq
- group: company
  title: ''
  type: Blog
  url: https://fjordgull.com/blogg
- group: commercial
  title: ''
  type: Pricing
  url: https://fjordgull.com/
coverage:
  checked: '2026-11-08'
  detail: The provider's website offers no machine‑readable API specification or documentation.
  evidence:
  - status: 200
    url: https://fjordgull.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Fjordgull offers premium omega‑3 supplements produced in Norway under GMP standards, delivered to customers on a subscription basis every two months. The service includes SAS EuroBonus points per transaction and no binding contracts. Customers can manage their subscription via the online portal. The company, legally Nordkrone AS, focuses on high‑quality, high‑concentration fish oil to support health.
image: https://fjordgull.com/opengraph-image?ca52e0fadd4f2abd
layout: provider
modified: '2026-11-08'
name: Fjordgull
nav: Providers
network: true
overview: 'Fjordgull is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Supplements, Omega-3, Subscription, and Norway.


  Fjordgull''s developer surface includes getting-started guide, support, engineering blog, pricing, and 5 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 10.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.96
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fjordgull Domain Security
  slug: fjordgull-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fjordgull-com
tags:
- Health
- Supplements
- Omega-3
- Subscription
- Norway
website: https://fjordgull.com/
---
