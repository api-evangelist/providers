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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/fortescue/hosts/fortescue-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fortescue-hosts.yml
- group: other
  href: https://artifacts.apis.io/fortescue/vendors/fortescue-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fortescue-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fortescue/security/fortescue-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fortescue-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fortescue.com/
- group: company
  title: ''
  type: Newsroom
  url: https://fortescue.com/en/articles
- group: operate
  title: ''
  type: Support
  url: https://fortescue.com/en/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fortescue.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fortescue.com/en/privacy
- group: company
  title: ''
  type: Careers
  url: https://careers.fortescue.com/en/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.fortescue.com/en/
- group: company
  title: ''
  type: LinkedIn
  url: https://au.linkedin.com/company/fortescue
- group: other
  title: ''
  type: X
  url: https://x.com/FortescueGlobal
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/FortescueMetalsGroup
- group: commercial
  href: https://artifacts.apis.io/fortescue/terms/fortescue-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fortescue-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fortescue/eligibility/fortescue-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fortescue-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/fortescue/data-license/fortescue-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fortescue-data-license.yml
created: '2026-10-21'
description: 'Fortescue (Fortescue Ltd, ASX: FMG) describes itself as the technology, energy and metals group accelerating commercial decarbonisation of industry, rapidly, profitably and globally. Headquartered in Western Australia, it operates iron ore mining, rail and port operations in the Pilbara, alongside green energy, green metals and Fortescue Zero technology businesses. Its public web estate (fortescue.com, investors, careers, suppliers, capital and zero subdomains) publishes no developer portal, API documentation or public API. Surfaced via the API Evangelist harvest backlog (australia-apidays-2026).'
image: https://www.fortescue.com/apple-touch-icon.png
layout: provider
modified: '2026-10-21'
name: Fortescue
nav: Providers
network: true
overview: 'Fortescue is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mining, Iron Ore, Metals, and Energy.


  Fortescue''s developer surface includes support, YouTube channel, and 14 more developer resources.'
plans:
- name: Fortescue Plans Pricing
  plan_count: 0
  slug: fortescue-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Fortescue Rate Limits
  slug: fortescue-rate-limits
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 13.2
      score: 10.0
      weight: 0.15
    base: 11.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.56
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fortescue/fortescue-2026-11-03T132255.png
security:
- kind: domain-security
  name: Fortescue Domain Security
  slug: fortescue-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: fortescue
tags:
- Company
- Mining
- Iron Ore
- Metals
- Energy
- Decarbonisation
- Green Hydrogen
- Australia
website: https://fortescue.com/
---
