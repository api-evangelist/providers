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
  href: https://artifacts.apis.io/physiohome/security/physiohome-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/physiohome-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ameen.care
- group: company
  title: ''
  type: Blog
  url: https://main.ameen.care/blogs
- group: commercial
  title: ''
  type: Pricing
  url: https://main.ameen.care/#packages
- group: start
  title: ''
  type: SignUp
  url: https://booking.ameen.care/enquire
- group: operate
  title: ''
  type: Support
  url: https://main.ameen.care/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://main.ameen.care/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://main.ameen.care/terms-conditions
created: '2026-07-17'
description: Physiohome, operating as Ameen (رعاية أمين), is a Saudi Arabia-based, tech-enabled provider of home rehabilitation and physical therapy services. Founded in 2021 out of a Ministry of Health sector accelerator, the company delivers physiotherapy, occupational therapy, speech therapy, nutritional therapy, and personal training for adults and seniors in patients' homes and rehabilitation centers. Its platform manages the full care journey from assessment and treatment planning through session tracking, provider equipping, and reporting, with 100+ active service providers operating across nine cities and a wider network of 700+ providers. Ameen offers iOS and Android apps, an online booking flow, and a patient portal, but publishes no public developer API, documentation, or developer portal. It is a portfolio company of Sanabil 500 (500 Global) and Saudi Venture Capital.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/physiohome.png
layout: provider
modified: '2026-07-20'
name: Physiohome
nav: Providers
network: true
overview: 'Physiohome is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Physical Therapy, Rehabilitation, and Home Care.


  Physiohome''s developer surface includes engineering blog, pricing, signup flow, support, and 4 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 7.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.12
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 6.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/physiohome/physiohome-2026-09-02T151207.png
security:
- kind: domain-security
  name: Physiohome Domain Security
  slug: physiohome-domain-security
  summary_line: TLSv1.3 · DMARC
slug: physiohome
tags:
- Company
- Healthcare
- Physical Therapy
- Rehabilitation
- Home Care
- Telehealth
- Saudi Arabia
- Consumer Services
website: https://ameen.care
---
