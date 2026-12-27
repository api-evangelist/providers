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
- group: auth
  href: https://artifacts.apis.io/slate-auto/security/slate-auto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slate-auto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.slate.auto/
- group: company
  title: ''
  type: About
  url: https://www.slate.auto/about
- group: start
  title: ''
  type: SignUp
  url: https://www.slate.auto/reserve
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.slate.auto/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.slate.auto/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.slate.auto/contact
- group: company
  title: ''
  type: Blog
  url: https://www.slate.auto/news
- group: company
  title: ''
  type: Press
  url: https://www.slate.auto/press
- group: other
  title: ''
  type: Fleet
  url: https://www.slate.auto/fleet
- group: company
  title: ''
  type: Careers
  url: https://www.slate.auto/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/slateauto/
- group: commercial
  href: https://artifacts.apis.io/slate-auto/terms/slate-auto-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/slate-auto-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/slate-auto/privacy/slate-auto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/slate-auto-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/slate-auto/eligibility/slate-auto-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/slate-auto-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/slate-auto/ai-preferences/slate-auto-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/slate-auto-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/slate-auto/data-license/slate-auto-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/slate-auto-data-license.yml
created: '2026-07-17'
description: Slate Auto is an American electric-vehicle manufacturer building a radically simple, affordable, and customizable electric pickup truck. Designed in California and Michigan, engineered in Michigan, and assembled in the Midwest, the "Blank Slate" starts around $24,950 and offers roughly 205 miles of range, with interchangeable body panels and 200+ accessories that let owners reconfigure the vehicle over its life (including SUV and Fastback body styles). Slate sells direct through a preorder/reservation model, rejects mandatory feature packages and large touchscreens in favor of durability and owner control, and offers fleet solutions. Backed by General Catalyst. As a consumer automaker, Slate Auto publishes no public developer API, SDKs, or developer portal at this time; this profile captures company identity for the API Evangelist network.
image: https://images.ctfassets.net/20dhmw20vttc/3ExGHgsfJNJ8d4yh0w5ocN/d2c0ed3e1738d6eed1d24e97d39a899d/Studio_60_Front_Three_Quarter_Truck__Driver_Side-HK-Fix.jpg
layout: provider
modified: '2026-07-21'
name: Slate Auto
nav: Providers
network: true
overview: 'Slate Auto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electric Vehicles, Automotive, Electric Truck, and Manufacturing.


  Slate Auto''s developer surface includes signup flow, support, engineering blog, and 14 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.26
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 14.3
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
screenshot: https://apis.io/screenshots/slate-auto/slate-auto-2026-09-02T155833.png
security:
- kind: domain-security
  name: Slate Auto Domain Security
  slug: slate-auto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: slate-auto
tags:
- Company
- Electric Vehicles
- Automotive
- Electric Truck
- Manufacturing
- Mobility
- Fleet Management
- Customization
- Consumer
website: https://www.slate.auto/
---
