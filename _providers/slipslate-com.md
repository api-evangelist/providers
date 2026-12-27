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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/slipslate-com/plans/slipslate-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/slipslate-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/slipslate-com/llms/slipslate-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slipslate-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/slipslate-com/well-known/slipslate-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/slipslate-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/slipslate-com/hosts/slipslate-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/slipslate-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/slipslate-com/vendors/slipslate-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/slipslate-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.slipslate.com/security
- group: commercial
  title: ''
  type: Pricing
  url: https://www.slipslate.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.slipslate.com/sign-in
- group: auth
  href: https://artifacts.apis.io/slipslate-com/security/slipslate-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slipslate-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://slipslate.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.slipslate.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.slipslate.com/legal/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.slipslate.com/api/mcp
  - status: 200
    url: https://slipslate.com/
  reason: partner-login
  state: gated
created: '2026-11-24'
description: SlipSlate provides an operating record platform for independent marinas, enabling them to manage slip allocations, lease agreements, renewals, meter readings, invoicing, payments, and accounting exports. The SaaS solution replaces spreadsheet‑based processes with a centralized system that tracks which boat occupies each slip, contract dates, and required actions, while offering reporting, pricing plans, and integration options for marina operators in the United States and Canada.
image: https://www.slipslate.com/images/maps.webp
layout: provider
modified: '2026-11-24'
name: SlipSlate
nav: Providers
network: true
overview: 'SlipSlate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Marina, Software-as-a-Service, Leasing, Slip Management, and United States.


  SlipSlate''s developer surface includes pricing and 11 more developer resources.'
plans:
- name: SlipSlate Plans Pricing
  plan_count: 4
  slug: slipslate-com-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 19.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.3
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SlipSlate Domain Security
  slug: slipslate-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: slipslate-com
tags:
- Marina
- Software-as-a-Service
- Leasing
- Slip Management
- United States
- Canada
website: https://slipslate.com/
---
