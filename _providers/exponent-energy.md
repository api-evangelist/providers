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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/exponent-energy/hosts/exponent-energy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/exponent-energy-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://www.exponent.energy/
- group: auth
  href: https://artifacts.apis.io/exponent-energy/security/exponent-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exponent-energy-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.exponent.energy/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.exponent.energy/legal#terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.exponent.energy/legal#privacy
- group: operate
  title: ''
  type: Contact
  url: https://www.exponent.energy/vehicles/contact-us
- group: company
  title: ''
  type: Careers
  url: https://www.exponent.energy/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://in.linkedin.com/company/exponent-energy
- group: company
  title: ''
  type: Twitter
  url: https://x.com/exponentenergy
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Exponent_Energy
created: '2026-12-16'
description: Exponent Energy is a Bengaluru, India based electric-vehicle energy company that builds a full energy stack of batteries, chargers and everything in between, engineered to work together so that commercial EVs can be fully rapid-charged in about 15 minutes using regular LFP cells with a 3000-cycle warranty. It offers battery retrofits for vehicles, its own vehicle program, and high-power charging technology aimed at buses. Its website publishes no public developer API or documentation. It is backed by Lightspeed Venture Partners.
image: https://framerusercontent.com/images/92yvcABa9wRJgozV9ZTEbiDy0og.png
layout: provider
modified: '2026-12-16'
name: Exponent Energy
nav: Providers
network: true
overview: 'Exponent Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electric Vehicles, EV Charging, Batteries, and Energy.


  Exponent Energy''s developer surface includes engineering blog, YouTube channel, and 9 more developer resources.'
plans:
- name: Exponent Energy Plans Pricing
  plan_count: 0
  slug: exponent-energy-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Exponent Energy Rate Limits
  slug: exponent-energy-rate-limits
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 13.2
      score: 8.6
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.99
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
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
  previous_composite: 7.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Exponent Energy Domain Security
  slug: exponent-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: exponent-energy
tags:
- Company
- Electric Vehicles
- EV Charging
- Batteries
- Energy
- Clean Technology
- India
website: https://www.exponent.energy/
---
