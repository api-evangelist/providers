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
  href: https://artifacts.apis.io/paisatrade-in/plans/paisatrade-in-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paisatrade-in-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/paisatrade-in/llms/paisatrade-in-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paisatrade-in-llms.txt
- group: agent
  href: https://artifacts.apis.io/paisatrade-in/well-known/paisatrade-in-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paisatrade-in-well-known.yml
- group: other
  href: https://artifacts.apis.io/paisatrade-in/hosts/paisatrade-in-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paisatrade-in-hosts.yml
- group: other
  href: https://artifacts.apis.io/paisatrade-in/vendors/paisatrade-in-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paisatrade-in-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paisatrade.in/terms
- group: operate
  title: ''
  type: Support
  url: https://www.paisatrade.in/help
- group: start
  title: ''
  type: SignUp
  url: https://www.paisatrade.in/signup
- group: operate
  title: ''
  type: Roadmap
  url: https://www.paisatrade.in/feedback/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paisatrade.in/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.paisatrade.in/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.paisatrade.in/blog
- group: auth
  href: https://artifacts.apis.io/paisatrade-in/security/paisatrade-in-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paisatrade-in-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paisatrade.in/
coverage:
  checked: '2026-11-20'
  detail: No public API contracts or documentation were found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.paisatrade.in/openapi.json
  - status: 200
    url: https://www.paisatrade.in/
  reason: not-a-software-company
  state: none
created: '2026-11-20'
description: PaisaTrade.in is a free Indian stock market learning platform offering courses, quizzes, paper trading with virtual money, and an AI mentor. It provides tools like calculators, risk manager, and market data without tipping or brokerage requirements, aiming to educate traders through interactive content and community features.
image: https://www.paisatrade.in/opengraph.jpg
layout: provider
modified: '2026-11-20'
name: PaisaTrade
nav: Providers
network: true
overview: 'PaisaTrade is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Finance, Stock Market, Learning Platform, and India.


  PaisaTrade''s developer surface includes support, signup flow, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: PaisaTrade Plans Pricing
  plan_count: 4
  slug: paisatrade-in-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 18.4
      score: 14.1
      weight: 0.15
    base: 19.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.26
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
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
  name: PaisaTrade Domain Security
  slug: paisatrade-in-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: paisatrade-in
tags:
- Education
- Finance
- Stock Market
- Learning Platform
- India
website: https://paisatrade.in/
---
