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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.helpling.de/de_en
- group: commercial
  title: ''
  type: Pricing
  url: https://www.helpling.de/de_en/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.helpling.de/de_en/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.helpling.de/datenschutzerklarung/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.helpling.de/de_en/agb/
- group: operate
  title: ''
  type: Support
  url: https://help.helpling.de/en/
- group: start
  title: ''
  type: SignUp
  url: https://app.helpling.de/customer/sign_in?preferred_language=de_en
- group: auth
  href: https://artifacts.apis.io/helpling/security/helpling-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helpling-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/helpling/terms/helpling-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/helpling-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/helpling/privacy/helpling-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/helpling-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/helpling/eligibility/helpling-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/helpling-eligibility.yml
created: '2026-07-17'
description: Helpling is an online marketplace that connects households with vetted, insured independent cleaners for on-demand and recurring home-cleaning services. Founded in Berlin and operating across 200+ cities in Germany and other European markets, the platform lets customers compare cleaner profiles and ratings, book and reschedule appointments, and pay online, with liability insurance covering each booking. Helpling operates as a consumer-facing web and mobile app product (iOS and Android) plus separate provider and agency portals; it does not currently publish a public developer API, SDKs, or API documentation. It was surfaced through the point-nine venture portfolio and added to the API Evangelist network as a company profile.
image: https://www.helpling.de/wp-content/uploads/2026/06/Header-message-EN-1.webp
layout: provider
modified: '2026-07-19'
name: Helpling
nav: Providers
network: true
overview: 'Helpling is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cleaning Services, Home Services, Marketplace, and On-Demand.


  Helpling''s developer surface includes pricing, engineering blog, support, signup flow, and 7 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.76
  coverage:
    artifact_dirs: 8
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
  previous_composite: 14.8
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
screenshot: https://apis.io/screenshots/helpling/helpling-2026-07-25T220947.png
security:
- kind: domain-security
  name: Helpling Domain Security
  slug: helpling-domain-security
  summary_line: TLSv1.2 · DMARC
slug: helpling
tags:
- Company
- Cleaning Services
- Home Services
- Marketplace
- On-Demand
- Gig Economy
- Consumer
- Germany
website: https://www.helpling.de/de_en
---
