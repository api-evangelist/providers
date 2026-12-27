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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://heycater.com
- group: company
  title: ''
  type: Blog
  url: https://www.heycater.com/de/hub
- group: commercial
  title: ''
  type: Pricing
  url: https://heycater.com/de/preise
- group: commercial
  title: ''
  type: TermsOfService
  url: https://heycater.com/de/agb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heycater.com/de/datenschutz
- group: start
  title: ''
  type: Login
  url: https://heycater.com/de/account/login
- group: operate
  title: ''
  type: Support
  url: https://heycater.com/de/kontakt
- group: auth
  href: https://artifacts.apis.io/hey/security/hey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hey-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/hey/terms/hey-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hey-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hey/privacy/hey-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hey-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hey/eligibility/hey-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hey-eligibility.yml
created: '2026-07-17'
description: heycater! is a B2B catering marketplace that connects companies with vetted catering partners across Germany and the United Kingdom, letting businesses request, compare, and book corporate food services through a single platform. Its service lines span heykantine! (daily office meals for teams of 50+), Meetings & Catering (event catering from 10 people drawing on 700+ vetted caterers), hey! Events (full-service event planning for ~100+ guests), and a Pantry Service for office beverages and snacks. The platform serves 2,500+ companies, including Spotify, Airbnb, Meta, and Salesforce, and has fulfilled more than 250,000 catering orders, returning comparable quotes within 48 hours at no cost. heycater! does not currently publish a public API or developer program; this profile captures its public web presence and domain-security posture.
image: https://cdn.prod.website-files.com/695d1541ec43c87eadb514f7/695d354b75b9f603e14c9d77_WIP%20heycater!%20Presentation%202025%20DE%202.jpg
layout: provider
modified: '2026-07-19'
name: Hey
nav: Providers
network: true
overview: 'Hey is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Catering, Marketplace, Food, and Event.


  Hey''s developer surface includes engineering blog, pricing, support, and 8 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.92
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 14.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hey/hey-2026-07-25T221115.png
security:
- kind: domain-security
  name: Hey Domain Security
  slug: hey-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hey
tags:
- Company
- Catering
- Marketplace
- Food
- Event
- Corporate Catering
- B2B
- Germany
website: https://heycater.com
---
