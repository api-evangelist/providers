---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://uniko.co/blog?format=rss
- group: company
  title: ''
  type: Website
  url: https://uniko.co
- group: company
  title: ''
  type: Blog
  url: https://uniko.co/blog
- group: operate
  title: ''
  type: Support
  url: https://uniko.co/contacto
- group: commercial
  title: ''
  type: Pricing
  url: https://uniko.co/planes
- group: start
  title: ''
  type: SignUp
  url: https://evento.uniko.co/onboarding/boda/register
- group: start
  title: ''
  type: Login
  url: https://evento.uniko.co/onboarding/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://evento.uniko.co/politica-de-privacidad
- group: agent
  href: https://artifacts.apis.io/uniko/well-known/uniko-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uniko-well-known.yml
- group: agent
  href: https://artifacts.apis.io/uniko/llms/uniko-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uniko-llms.txt
- group: auth
  href: https://artifacts.apis.io/uniko/security/uniko-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uniko-domain-security.yml
created: '2026-07-17'
description: Uniko is a Mexican gift registry (mesa de regalos) SaaS platform for weddings, events, and baby showers, letting couples convert gifts into cash deposited directly to their bank account. The platform bundles a personalized wedding website, save-the-date digital invitations, WhatsApp-based guest confirmation, and planning tools, and also offers store-credit gift registries for ecommerce shops. Uniko is a 500 Global portfolio company; it is consumer-facing and publishes no public API or developer documentation.
image: https://static1.squarespace.com/static/60d9350398f4bb6a7b5acfca/t/60e340ecdd420a02fe39e6a6/1625506028883/logo_uniko+%281%29.png
layout: provider
modified: '2026-10-06'
name: Uniko
nav: Providers
network: true
overview: 'Uniko is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gift Registry, Weddings, Event, and E-Commerce.


  Uniko''s developer surface includes engineering blog, support, pricing, signup flow, and 7 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 19.5
      score: 2.0
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.02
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 6.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/uniko/uniko-2026-10-11T194947.png
security:
- kind: domain-security
  name: Uniko Domain Security
  slug: uniko-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: uniko
tags:
- Company
- Gift Registry
- Weddings
- Event
- E-Commerce
- Payments
- Mexico
website: https://uniko.co
---
