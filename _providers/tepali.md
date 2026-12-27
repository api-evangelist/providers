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
  href: https://artifacts.apis.io/tepali/security/tepali-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tepali-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tepali.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.tepali.com
- group: start
  title: ''
  type: Login
  url: https://www.tepali.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tepali.com/privacy
- group: other
  href: https://artifacts.apis.io/tepali/privacy/tepali-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tepali-privacy-policy.yml
created: '2026-07-17'
description: Tepali is an AI-native operating system for medical spas and aesthetic and wellness practices. It replaces fragmented point solutions with a single system of record, combining marketing intelligence, online scheduling, team management, patient CRM, clinical charting, and inventory. AI agents handle front-desk phone calls around the clock, generate real-time patient documentation such as SOAP notes, treatment summaries, and consent forms, and convert inbound leads into booked appointments. Founded in 2026 and backed by Y Combinator (W26), the company is headquartered in New York City. Tepali currently ships a hosted web application at app.tepali.com and does not publish a public developer API, SDKs, or documentation.
image: https://www.tepali.com/tepali-logo-white-on-teal.svg
layout: provider
modified: '2026-07-21'
name: Tepali
nav: Providers
network: true
overview: 'Tepali is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Medical Spa, Aesthetics, and Wellness.


  Tepali''s developer surface includes signup flow and 5 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 12.1
      score: 4.5
      weight: 0.15
    base: 10.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.08
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 9.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tepali/tepali-2026-09-02T163119.png
security:
- kind: domain-security
  name: Tepali Domain Security
  slug: tepali-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tepali
tags:
- Company
- Health
- Medical Spa
- Aesthetics
- Wellness
- Practice Management
- Artificial Intelligence
- Software-as-a-Service
- Scheduling
- Patient CRM
website: https://www.tepali.com/
---
