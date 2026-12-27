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
  type: BlogRSS
  url: https://blog.kakehashi.life/rss
- group: company
  title: ''
  type: Website
  url: https://kakehashi.life
- group: company
  title: ''
  type: Blog
  url: https://blog.kakehashi.life/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kakehashi.life/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kakehashi-inc
- group: auth
  href: https://artifacts.apis.io/kakehashi/security/kakehashi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kakehashi-domain-security.yml
- group: other
  href: https://artifacts.apis.io/kakehashi/privacy/kakehashi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kakehashi-privacy-policy.yml
created: '2026-07-17'
description: Kakehashi is a Japanese healthcare technology company digitally transforming the country's roughly 60,000 community pharmacies, a traditionally paper-based sector. Its flagship cloud platform Musubi provides electronic medication history, automated dispensing records, and personalized patient guidance, and is used by more than 14,000 pharmacies across Japan. The product suite extends to Musubi Insight (pharmacy management analytics), Pocket Musubi (patient follow-up app), Musubi AI Stock Management (machine-learning demand forecasting and inventory optimization), and Pharmarket. Kakehashi is backed by investors including 500 Global and Goldman Sachs. No public developer API or platform is currently published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kakehashi.png
layout: provider
modified: '2026-10-06'
name: Kakehashi
nav: Providers
network: true
overview: 'Kakehashi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Pharmacy, Software-as-a-Service, and Japan.


  Kakehashi''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 8.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.37
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 7.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kakehashi/kakehashi-2026-07-25T223425.png
security:
- kind: domain-security
  name: Kakehashi Domain Security
  slug: kakehashi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kakehashi
tags:
- Company
- Healthcare
- Pharmacy
- Software-as-a-Service
- Japan
- Medication
- Digital Health
- Inventory
website: https://kakehashi.life
---
