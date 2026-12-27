---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- description: Pricing and reference information for FitMyCall's comparison platform, as listed on the Pricing page.
  name: FitMyCall API
  slug: fitmycall-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/fitmysoft-com/plans/fitmysoft-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fitmysoft-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/fitmysoft-com/llms/fitmysoft-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fitmysoft-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/fitmysoft-com/well-known/fitmysoft-com-fitmycall-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fitmysoft-com-fitmycall-security.txt
- group: agent
  href: https://artifacts.apis.io/fitmysoft-com/well-known/fitmysoft-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fitmysoft-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fitmysoft-com/hosts/fitmysoft-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fitmysoft-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fitmysoft-com/vendors/fitmysoft-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fitmysoft-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fitmycall.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fitmycall.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://fitmycall.com/pricing/
- group: auth
  href: https://artifacts.apis.io/fitmysoft-com/security/fitmysoft-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fitmysoft-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fitmysoft.com/
coverage:
  detail: No OpenAPI or other machine‑readable contract was found despite probing known API hosts.
  evidence:
  - status: 404
    url: https://fitmycall.com/openapi.json
  - status: 404
    url: https://fitmysoft.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: FitMyCall provides a comparison platform for field service software, listing pricing, features, and suitability for home‑service businesses. The site aggregates data on Jobber, Housecall Pro, Workiz, ZenMaid, ServiceTitan and more, helping users evaluate options based on trade and cost. It offers detailed articles, pricing tables, and industry insights to aid decision‑making for service professionals.
image: https://fitmycall.com/og.png
layout: provider
modified: '2026-11-08'
name: FitMyCall
nav: Providers
network: true
overview: 'FitMyCall is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Field Service Management, Software Comparison, Pricing, and Home Service.


  FitMyCall''s developer surface includes pricing and 10 more developer resources.'
plans:
- name: FitMyCall Plans Pricing
  plan_count: 18
  slug: fitmysoft-com-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 18.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.81
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FitMyCall Domain Security
  slug: fitmysoft-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: fitmysoft-com
tags:
- Company
- Field Service Management
- Software Comparison
- Pricing
- Home Service
website: https://fitmysoft.com/
---
