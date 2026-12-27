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
- description: Cartpanda provides e‑commerce checkout and payment APIs as described in their developer portal.
  name: Cartpanda API
  slug: cartpanda-api
artifact_total: 3
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.cartpanda.com
- group: docs
  title: ''
  type: Documentation
  url: https://dev.cartpanda.com/
- group: commercial
  href: https://artifacts.apis.io/cartpanda/plans/cartpanda-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cartpanda-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/cartpanda/well-known/cartpanda-accounts-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cartpanda-accounts-security.txt
- group: agent
  href: https://artifacts.apis.io/cartpanda/well-known/cartpanda-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cartpanda-well-known.yml
- group: other
  href: https://artifacts.apis.io/cartpanda/hosts/cartpanda-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cartpanda-hosts.yml
- group: other
  href: https://artifacts.apis.io/cartpanda/vendors/cartpanda-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cartpanda-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://accounts.cartpanda.com/register?ref=homepage
- group: auth
  href: https://artifacts.apis.io/cartpanda/security/cartpanda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cartpanda-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cartpanda.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://cartpanda.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://help.cartpanda.com/hc/cartpanda/en
- group: commercial
  title: ''
  type: Pricing
  url: https://cartpanda.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cartpanda.com/buyers-seller-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cartpanda.com/privacy-policy
coverage:
  checked: '2026-12-13'
  detail: Developer portal pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 404
    url: https://dev.cartpanda.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: Cartpanda provides a cloud-based e‑commerce platform that enables merchants to create customizable, high‑converting checkout experiences, manage orders, payments, analytics, and multi‑currency sales across more than 135 countries. The solution includes tools for one‑page or multi‑step checkout, upsell funnels, order bumps, and integrated fraud protection, aiming to boost conversion rates and simplify global selling for businesses of any size.
image: https://cartpanda.com/assets/7RO5tiyCWlVoTzGJ55ldvUstr0_b4B1QAMpE22_D7b6QkR7E.jpg
layout: provider
modified: '2026-12-13'
name: Cartpanda
nav: Providers
network: true
overview: 'Cartpanda is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Checkout, Payments, Software-as-a-Service, and Global.


  Cartpanda''s developer surface includes documentation, signup flow, getting-started guide, support, pricing, and 10 more developer resources.'
plans:
- name: Cartpanda Plans Pricing
  plan_count: 5
  slug: cartpanda-plans-pricing
random_paper: 22
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 19.5
      score: 13.1
      weight: 0.15
    base: 27.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.39
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 67.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  previous_composite: 26.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cartpanda Domain Security
  slug: cartpanda-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cartpanda
tags:
- E-Commerce
- Checkout
- Payments
- Software-as-a-Service
- Global
website: https://cartpanda.com/
---
