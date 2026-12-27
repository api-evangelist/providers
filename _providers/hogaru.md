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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/hogaru/plans/hogaru-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hogaru-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/hogaru/hosts/hogaru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hogaru-hosts.yml
- group: other
  href: https://artifacts.apis.io/hogaru/vendors/hogaru-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hogaru-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hogaru/security/hogaru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hogaru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hogaru.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.hogaru.com/
- group: operate
  title: ''
  type: Support
  url: https://www.hogaru.com/ayuda
- group: operate
  title: ''
  type: Contact
  url: https://www.hogaru.com/contactenos
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hogaru.com/legal/terminos-de-uso
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hogaru.com/legal/politica-de-datos-personales
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hogarucol/
created: '2026-12-16'
description: Hogarú (hogaru.com) is a Colombian cleaning-services company, backed by Y Combinator, that provides vetted domestic and commercial cleaning professionals by the day for homes and businesses in cities such as Bogotá and Medellín. Customers book through its website and iOS/Android apps. It also offers office and commercial cleaning with no payroll burden for the client, and a service called Apporta that handles social-security affiliation and payroll for household employees. Hogarú publishes no public developer API, documentation or developer portal.
image: https://s3-us-west-2.amazonaws.com/fleet-production/images/static/logo_hogaru_white_over_blue_600x400.png
layout: provider
modified: '2026-12-16'
name: Hogarú
nav: Providers
network: true
overview: 'Hogarú is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cleaning Services, Home Services, Domestic Workers, and Commercial Cleaning.


  Hogarú''s developer surface includes engineering blog, support, and 9 more developer resources.'
plans:
- name: Hogarú Plans Pricing
  plan_count: 3
  slug: hogaru-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 18.8
      score: 7.4
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.03
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - colombia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hogarú Domain Security
  slug: hogaru-domain-security
  summary_line: TLSv1.3
slug: hogaru
tags:
- Company
- Cleaning Services
- Home Services
- Domestic Workers
- Commercial Cleaning
- Payroll
- Colombia
- Marketplace
website: https://www.hogaru.com/
---
