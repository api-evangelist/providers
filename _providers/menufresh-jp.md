---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for MenuFresh platform, documented on the pricing page.
  name: MenuFresh API
  slug: menufresh-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/menufresh-jp/plans/menufresh-jp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/menufresh-jp-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/menufresh-jp/llms/menufresh-jp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/menufresh-jp-llms.txt
- group: agent
  href: https://artifacts.apis.io/menufresh-jp/well-known/menufresh-jp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/menufresh-jp-well-known.yml
- group: other
  href: https://artifacts.apis.io/menufresh-jp/hosts/menufresh-jp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/menufresh-jp-hosts.yml
- group: other
  href: https://artifacts.apis.io/menufresh-jp/vendors/menufresh-jp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/menufresh-jp-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://menufresh.jp/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://menufresh.jp/privacy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://menufresh.jp/pricing.html
- group: auth
  href: https://artifacts.apis.io/menufresh-jp/security/menufresh-jp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/menufresh-jp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://menufresh.jp/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://admin.menufresh.jp/api/mcp
  - status: 200
    url: https://menufresh.jp/
  reason: partner-login
  state: gated
created: '2026-11-18'
description: MenuFresh (株式会社ビバラボ) provides AI‑powered cost, profit and menu management for restaurants. It offers digital and paper menus, multi‑language support, AI chat integration (ChatGPT, Claude) for business consulting, POS integration, inventory, staff control, and a “growing official site”. Free 14‑day trial, with Standard and Pro plans ranging ¥1,720‑¥3,980 per month. The platform aims to be the “brain” of a restaurant, consolidating recipes, ingredients, and pricing into a single data source.
image: https://menufresh.jp/assets/ogp.png
layout: provider
modified: '2026-11-18'
name: MenuFresh
nav: Providers
network: true
overview: 'MenuFresh is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Food Tech, Artificial Intelligence, Restaurant Management, Software-as-a-Service, and Japan.


  MenuFresh''s developer surface includes pricing and 9 more developer resources.'
plans:
- name: MenuFresh Plans Pricing
  plan_count: 3
  slug: menufresh-jp-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 16.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.88
  coverage:
    artifact_dirs: 10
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
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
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
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/menufresh-jp/menufresh-jp-2026-12-08T230751.png
security:
- kind: domain-security
  name: MenuFresh Domain Security
  slug: menufresh-jp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: menufresh-jp
tags:
- Food Tech
- Artificial Intelligence
- Restaurant Management
- Software-as-a-Service
- Japan
website: https://menufresh.jp/
---
