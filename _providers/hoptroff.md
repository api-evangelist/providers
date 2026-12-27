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
  url: https://www.hoptroff.com/
- group: company
  title: ''
  type: About
  url: https://www.hoptroff.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.hoptroff.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.hoptroff.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hoptroff.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hoptroff.com/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://www.hoptroff.com/careers
- group: auth
  href: https://artifacts.apis.io/hoptroff/security/hoptroff-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hoptroff-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/hoptroff/terms/hoptroff-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hoptroff-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hoptroff/privacy/hoptroff-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hoptroff-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hoptroff/eligibility/hoptroff-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hoptroff-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/hoptroff/data-license/hoptroff-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hoptroff-data-license.yml
created: '2026-07-17'
description: Hoptroff is a London-based precision timing company that delivers Traceable Time as a Service (TTaaS), providing enterprise-grade, traceable UTC time with guaranteed SLA accuracy to any data center or cloud environment. Founded in 2015 by Richard Hoptroff, the company operates a global network of atomic timing hubs in London, New York, and Tokyo, delivering microsecond-level precision over IEEE 1588 Precision Time Protocol (PTP) and NTP. Its Certified Time and Terrestrial Time Feed products let organizations timestamp and audit automated events without a satellite dependency, using resilient multi-source feeds (three satellite feeds plus a terrestrial feed from the RISE Institute of Sweden) that are hardened against GPS spoofing and network failure. Hoptroff is certified to ISO 27001 and ISO 9001, and its time synchronization is licensed as an API so a consistent, compliant timescale can be applied across an enterprise for use cases in financial services (MiFID II timestamping
  and high-frequency trading), content streaming, gaming, IoT, and distributed ledger technology.
image: http://static1.squarespace.com/static/5f8466fa605d020d192fb23a/t/6814a73518d93e408b5a0fd9/1766076647920/Hoptroff_Home_Social.png?format=1500w
layout: provider
modified: '2026-07-19'
name: Hoptroff
nav: Providers
network: true
overview: 'Hoptroff is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Precision Timing, Time Synchronization, Time as a Service, and PTP.


  Hoptroff''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 20.6
      score: 14.4
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.25
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hoptroff/hoptroff-2026-07-25T221424.png
security:
- kind: domain-security
  name: Hoptroff Domain Security
  slug: hoptroff-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hoptroff
tags:
- Company
- Precision Timing
- Time Synchronization
- Time as a Service
- PTP
- NTP
- IEEE 1588
- Traceability
- Compliance
- Financial Services
- MiFID II
website: https://www.hoptroff.com/
---
