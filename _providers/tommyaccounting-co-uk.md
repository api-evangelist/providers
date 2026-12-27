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
- description: API documentation and reference for Tommy Accounting services.
  name: Tommy Accounting API
  slug: tommy-accounting-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/tommyaccounting-co-uk/plans/tommyaccounting-co-uk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tommyaccounting-co-uk-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tommyaccounting-co-uk/llms/tommyaccounting-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tommyaccounting-co-uk-llms.txt
- group: other
  href: https://artifacts.apis.io/tommyaccounting-co-uk/hosts/tommyaccounting-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tommyaccounting-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/tommyaccounting-co-uk/vendors/tommyaccounting-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tommyaccounting-co-uk-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://tommyaccounting.co.uk/register
- group: auth
  href: https://artifacts.apis.io/tommyaccounting-co-uk/security/tommyaccounting-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tommyaccounting-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tommyaccounting.co.uk/
- group: commercial
  title: ''
  type: Pricing
  url: https://tommyaccounting.co.uk/pricing
- group: company
  title: ''
  type: About
  url: https://tommyaccounting.co.uk/about
- group: operate
  title: ''
  type: FAQ
  url: https://tommyaccounting.co.uk/faq
- group: docs
  title: ''
  type: Guides
  url: https://tommyaccounting.co.uk/guides
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tommyaccounting.co.uk/privacy
coverage:
  checked: '2026-11-26'
  detail: Guides page provides API reference but no OpenAPI or other machine‑readable contract is published.
  evidence:
  - status: 200
    url: https://tommyaccounting.co.uk/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Tommy Accounting provides AI‑assisted bookkeeping services tailored for UK sole traders, freelancers and small businesses. The service combines automated transaction categorisation with human‑checked accuracy, offering monthly bookkeeping, catch‑up bookkeeping, expense categorisation, and cloud software setup for Sage. Clients can request a quote via the website, and all work is reviewed by a certified AAT Level 1 accountant to ensure compliance and clarity of financial records.
layout: provider
modified: '2026-11-26'
name: Tommy Accounting
nav: Providers
network: true
overview: 'Tommy Accounting is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Accounting, Bookkeeping, AI-assisted, United Kingdom, and Sole Traders.


  Tommy Accounting''s developer surface includes signup flow, pricing, FAQ, and 9 more developer resources.'
plans:
- name: Tommy Accounting Plans Pricing
  plan_count: 3
  slug: tommyaccounting-co-uk-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 16.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.17
  coverage:
    artifact_dirs: 10
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tommy Accounting Domain Security
  slug: tommyaccounting-co-uk-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tommyaccounting-co-uk
tags:
- Accounting
- Bookkeeping
- AI-assisted
- United Kingdom
- Sole Traders
website: https://tommyaccounting.co.uk/
---
