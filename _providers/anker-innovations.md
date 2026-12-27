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
  url: https://anker.com/
- group: start
  title: Anker Open Platform
  type: DeveloperPortal
  url: https://developer.anker.com/
- group: company
  title: ''
  type: Blog
  url: https://www.anker.com/blogs
- group: operate
  title: ''
  type: Support
  url: https://service.anker.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.anker.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.anker.com/policies/terms-of-service
- group: auth
  href: https://artifacts.apis.io/anker-innovations/security/anker-innovations-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anker-innovations-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/anker-innovations/terms/anker-innovations-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anker-innovations-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anker-innovations/privacy/anker-innovations-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anker-innovations-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anker-innovations/eligibility/anker-innovations-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anker-innovations-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/anker-innovations/ai-preferences/anker-innovations-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/anker-innovations-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/anker-innovations/data-license/anker-innovations-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/anker-innovations-data-license.yml
created: '2026-07-17'
description: Anker Innovations is a global consumer-electronics company headquartered in Shenzhen, China, known for its Anker charging and power products, Soundcore audio, eufy smart-home and security devices, Nebula projectors, and Anker SOLIX portable power and solar storage. Through the Anker Open Platform (developer.anker.com) the company exposes a developer surface that lets partners integrate and control Anker devices from their own applications via API and SDK, gated behind an Open Platform login. This profile was surfaced as a portfolio company of IDG Capital and is being enriched with the API Evangelist pipeline.
image: https://developer.anker.com/anker.logo.png
layout: provider
modified: '2026-07-17'
name: Anker Innovations
nav: Providers
network: true
overview: 'Anker Innovations is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Technology, Consumer Electronics, Smart Home, and IoT.


  Anker Innovations'' developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 15.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.57
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 14.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anker-innovations/anker-innovations-2026-07-25T200253.png
security:
- kind: domain-security
  name: Anker Innovations Domain Security
  slug: anker-innovations-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: anker-innovations
tags:
- Company
- Consumer Technology
- Consumer Electronics
- Smart Home
- IoT
- Audio
- Charging
- Device Management
- Energy Storage
website: https://anker.com/
---
