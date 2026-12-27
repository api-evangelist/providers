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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/glovo/well-known/glovo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/glovo-security.txt
- group: agent
  href: https://artifacts.apis.io/glovo/well-known/glovo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/glovo-well-known.yml
- group: other
  href: https://artifacts.apis.io/glovo/hosts/glovo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/glovo-hosts.yml
- group: other
  href: https://artifacts.apis.io/glovo/vendors/glovo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/glovo-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://glovoapp.com/en/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://glovoapp.com/en/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://glovoapp.com/en/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://about.glovoapp.com/press/
- group: start
  title: ''
  type: Login
  url: https://glovoapp.com/en/login
- group: docs
  title: ''
  type: Documentation
  url: https://docs.glovoapp.com/
- group: auth
  href: https://artifacts.apis.io/glovo/security/glovo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/glovo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/glovo/security/glovo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glovo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://glovoapp.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://about.glovoapp.com/mcp
  - status: 403
    url: https://business.glovoapp.com/mcp
  - status: 200
    url: https://glovoapp.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-02'
description: Glovo is a leading on-demand delivery platform that connects users with a wide range of couriers to deliver food, groceries, pharmaceuticals, and other goods within minutes. Operating in dozens of countries across Europe, Latin America, and Africa, Glovo offers a mobile app and web service that lets customers browse local merchants, place orders, and track deliveries in real time. The company emphasizes rapid fulfillment, a diverse partner network, and a focus on convenience for both consumers and businesses.
image: https://glovoapp.com/opengraph-image.png
layout: provider
modified: '2026-12-02'
name: Glovo
nav: Providers
network: true
overview: 'Glovo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Delivery, On-Demand, Logistics, E-Commerce, and Mobile.


  Glovo''s developer surface includes documentation and 12 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 14.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.89
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 60.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.9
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
screenshot: https://apis.io/screenshots/glovo/glovo-2026-12-08T212545.png
security:
- kind: domain-security
  name: Glovo Domain Security
  slug: glovo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Glovo Vulnerability Disclosure
  slug: glovo-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: glovo
tags:
- Delivery
- On-Demand
- Logistics
- E-Commerce
- Mobile
website: https://glovoapp.com/
---
