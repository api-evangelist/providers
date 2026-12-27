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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/cococart/llms/cococart-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cococart-llms.txt
- group: other
  href: https://artifacts.apis.io/cococart/vendors/cococart-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cococart-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/cococart/plans/cococart-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cococart-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/cococart/well-known/cococart-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cococart-support-security.txt
- group: agent
  href: https://artifacts.apis.io/cococart/well-known/cococart-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cococart-well-known.yml
- group: other
  href: https://artifacts.apis.io/cococart/hosts/cococart-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cococart-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.cococart.co/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cococart.co/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://support.cococart.co/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cococart.co/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cococart.co/pricing
- group: start
  title: ''
  type: Login
  url: https://cococart.co/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.cococart.co/
- group: docs
  title: ''
  type: Documentation
  url: https://doc.cococart.co/
- group: auth
  href: https://artifacts.apis.io/cococart/security/cococart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cococart-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cococart.co
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.cococart.co
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: Cococart is an all‑in‑one business platform that helps merchants manage orders, payments, marketing, and more from a single dashboard. Serving over 50,000 businesses, it offers tools for e‑commerce, inventory, analytics, and customer engagement, aiming to simplify operations for small and medium enterprises.
image: https://framerusercontent.com/assets/yffQ2eE1EqLJyQSoWKJhoYisp9M.jpg
layout: provider
modified: '2026-12-14'
name: Cococart
nav: Providers
network: true
overview: 'Cococart is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Software-as-a-Service, Payments, and Inventory.


  Cococart''s developer surface includes support, pricing, documentation, and 13 more developer resources.'
plans:
- name: Cococart Plans Pricing
  plan_count: 49
  slug: cococart-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.13
      facet: regulatory
      mean: 19.5
      score: 18.6
      weight: 0.15
    base: 26.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.99
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 26.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cococart Domain Security
  slug: cococart-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cococart
tags:
- Company
- E-Commerce
- Software-as-a-Service
- Payments
- Inventory
website: https://www.cococart.co
---
