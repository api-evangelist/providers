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
  href: https://artifacts.apis.io/partyslate/security/partyslate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/partyslate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.partyslate.com/
- group: company
  title: ''
  type: About
  url: https://www.partyslate.com/about
- group: start
  title: ''
  type: SignUp
  url: https://www.partyslate.com/users/sign_up
- group: start
  title: ''
  type: Login
  url: https://www.partyslate.com/users/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.partyslate.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.partyslate.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:contact@partyslate.com
- group: start
  title: ''
  type: Portal
  url: https://pro.partyslate.com/
- group: commercial
  href: https://artifacts.apis.io/partyslate/terms/partyslate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/partyslate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/partyslate/privacy/partyslate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/partyslate-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/partyslate/ai-preferences/partyslate-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/partyslate-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/partyslate/data-license/partyslate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/partyslate-data-license.yml
created: '2026-07-17'
description: PartySlate is a Chicago-based dual marketplace and SaaS platform for the events industry, connecting people planning weddings, galas, corporate events, birthdays, and holiday parties with the leading venues, event professionals, and vendors across the country. The photo-rich platform lets vendors showcase their work through millions of real event photos, build networks of industry partners, and connect directly with prospective clients, while PartySlate Pro provides venues, planners, and vendors an AI-powered SaaS suite to organize, search, and share their photo portfolios with Canva integration and content-management tools built for events. No public developer API or documentation surface was found during enrichment.
image: https://www.partyslate.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: PartySlate
nav: Providers
network: true
overview: 'PartySlate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Event, Event Planning, Marketplace, and Venues.


  PartySlate''s developer surface includes signup flow, support, developer portal, and 10 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.88
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/partyslate/partyslate-2026-08-07T191517.png
security:
- kind: domain-security
  name: PartySlate Domain Security
  slug: partyslate-domain-security
  summary_line: TLSv1.3 · DMARC
slug: partyslate
tags:
- Company
- Event
- Event Planning
- Marketplace
- Venues
- Weddings
- Software-as-a-Service
- Vendors
website: https://www.partyslate.com/
---
