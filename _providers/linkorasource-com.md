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
api_count: 1
apis:
- description: API documentation for Linkora Source, providing sourcing insights and services.
  name: Linkora Source API
  slug: linkora-source-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/linkorasource-com/plans/linkorasource-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linkorasource-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/linkorasource-com/llms/linkorasource-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linkorasource-com-llms.txt
- group: other
  href: https://artifacts.apis.io/linkorasource-com/hosts/linkorasource-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linkorasource-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/linkorasource-com/vendors/linkorasource-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/linkorasource-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://linkorasource.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://linkorasource.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://linkorasource.com/guide/retail-vendor-onboarding-checklist
- group: auth
  href: https://artifacts.apis.io/linkorasource-com/security/linkorasource-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linkorasource-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://linkorasource.com/
coverage:
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://linkorasource.com/insights
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: Linkora Source is a China‑based sourcing and quality‑inspection service that helps global B2B teams verify suppliers, conduct factory audits, and manage inspections. Founded by Kevin Lee, the company leverages years of e‑commerce experience to provide evidence‑led reports, pricing transparency, and end‑to‑end sourcing support across multiple product categories.
image: https://linkorasource.com/og-default.png
layout: provider
modified: '2026-11-17'
name: Linkora Source
nav: Providers
network: true
overview: 'Linkora Source is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include China, Sourcing, Quality Inspection, B2B, and Supplier Verification.


  Linkora Source''s developer surface includes pricing, getting-started guide, and 7 more developer resources.'
plans:
- name: Linkora Source Plans Pricing
  plan_count: 5
  slug: linkorasource-com-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 17.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.89
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linkorasource-com/linkorasource-com-2026-12-08T224843.png
security:
- kind: domain-security
  name: Linkora Source Domain Security
  slug: linkorasource-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: linkorasource-com
tags:
- China
- Sourcing
- Quality Inspection
- B2B
- Supplier Verification
website: https://linkorasource.com/
---
