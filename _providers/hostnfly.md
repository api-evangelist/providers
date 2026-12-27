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
  url: https://www.hostnfly.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hostnfly.com/tarifs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hostnfly.com/legal/conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hostnfly.com/legal/confidentialite
- group: company
  title: ''
  type: Blog
  url: https://www.hostnfly.com/blog
- group: operate
  title: ''
  type: Support
  url: https://aide.hostnfly.com/
- group: start
  title: ''
  type: Login
  url: https://client.hostnfly.com/sign-in
- group: agent
  href: https://artifacts.apis.io/hostnfly/llms/hostnfly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hostnfly-llms.txt
- group: auth
  href: https://artifacts.apis.io/hostnfly/security/hostnfly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hostnfly-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/hostnfly/well-known/hostnfly-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hostnfly-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/hostnfly/terms/hostnfly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hostnfly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hostnfly/privacy/hostnfly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hostnfly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hostnfly/eligibility/hostnfly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hostnfly-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/hostnfly/data-license/hostnfly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hostnfly-data-license.yml
created: '2026-07-17'
description: 'HostnFly is a French short-term-rental (Airbnb) concierge and property-management company, founded in 2016 and headquartered in Paris. It manages the full lifecycle of short-stay rentals on behalf of property owners: listing creation and optimization, multi-platform distribution (Airbnb, Booking.com, Abritel), guest screening and 24/7 communication, check-in/check-out and key handling, hotel-grade housekeeping and linen, maintenance, short-term-rental insurance, and dynamic revenue optimization. HostnFly operates on a commission-only model (from ~20% of nightly revenue, no fixed fees) and covers 340+ cities across metropolitan France and Corsica. It is a Partech portfolio company. HostnFly publishes an llms.txt agent-discovery file but does not expose a public developer API, SDKs, or OpenAPI at this time.'
image: https://cdn.prod.website-files.com/6931c7f6f6152e274c6c80da/6931c7f6f6152e274c6c8118_HostnFly_logo.svg
layout: provider
modified: '2026-07-19'
name: HostnFly
nav: Providers
network: true
overview: 'HostnFly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Applicative Saas, Property Management, Short-Term Rental, and Vacation Rentals.


  HostnFly''s developer surface includes pricing, engineering blog, support, and 11 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 16.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.24
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 16.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hostnfly/hostnfly-2026-07-25T221450.png
security:
- kind: domain-security
  name: HostnFly Domain Security
  slug: hostnfly-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hostnfly
tags:
- Company
- Applicative Saas
- Property Management
- Short-Term Rental
- Vacation Rentals
- Airbnb
- Hospitality
- Concierge
- Real Estate
- France
website: https://www.hostnfly.com/
---
