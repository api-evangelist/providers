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
  href: https://artifacts.apis.io/sage-geosystems/security/sage-geosystems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sage-geosystems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sagegeosystems.com/
- group: company
  title: ''
  type: About
  url: https://www.sagegeosystems.com/company
- group: company
  title: Newsroom
  type: Blog
  url: https://www.sagegeosystems.com/newsroom
- group: operate
  title: Contact
  type: Support
  url: https://www.sagegeosystems.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sagegeosystems.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sagegeosystems.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sage-geosystems
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@sagegeosystems
- group: agent
  href: https://artifacts.apis.io/sage-geosystems/llms/sage-geosystems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sage-geosystems-llms.txt
- group: commercial
  href: https://artifacts.apis.io/sage-geosystems/terms/sage-geosystems-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sage-geosystems-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sage-geosystems/privacy/sage-geosystems-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sage-geosystems-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sage-geosystems/eligibility/sage-geosystems-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sage-geosystems-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sage-geosystems/data-license/sage-geosystems-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sage-geosystems-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: Sage Geosystems builds geothermal power generation and energy storage plants; its entire web presence is a seven-page Webflow marketing site (home, technology, projects, company, newsroom, contact, careers) with no developer, docs, or API path — /developers, /api, /docs, /openapi.json and every /.well-known/* probe returned 404, and no GitHub organization exists under the name.
  evidence:
  - status: 200
    url: https://www.sagegeosystems.com/
  - status: 404
    url: https://www.sagegeosystems.com/developers
  - status: 404
    url: https://www.sagegeosystems.com/api
  - status: 404
    url: https://www.sagegeosystems.com/openapi.json
  - status: 404
    url: https://www.sagegeosystems.com/.well-known/agent-card.json
  - status: 404
    url: https://www.sagegeosystems.com/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: 'Sage Geosystems is a Houston, Texas energy company developing "Pressure Geothermal" — an evolution of traditional geothermal that applies subsurface breakthroughs from the oil and gas industry to hot dry rock. Its two-well Power Generation system circulates water through engineered "lung" fractures and extracts heat at surface through a heat exchanger driving an sCO2 turbine, while its single-well EarthStore energy storage system charges and discharges over 8-hour to multi-day timescales for long-duration storage. The company markets to utilities, data centers and government partners rather than to developers: as of this profile it operates a seven-page marketing site with no developer portal, public API, SDK, or machine-readable specification of any kind.'
image: https://cdn.prod.website-files.com/67c84ff5859691041733b20c/67e6ff023d9f135d5a3f4b12_Sage-OG.png
layout: provider
modified: '2026-08-26'
name: Sage Geosystems
nav: Providers
network: true
overview: 'Sage Geosystems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Geothermal, Energy Storage, and Power Generation.


  Sage Geosystems'' developer surface includes engineering blog, support, YouTube channel, and 11 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.42
  coverage:
    artifact_dirs: 10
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
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sage-geosystems/sage-geosystems-2026-09-02T154256.png
security:
- kind: domain-security
  name: Sage Geosystems Domain Security
  slug: sage-geosystems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sage-geosystems
tags:
- Company
- Energy
- Geothermal
- Energy Storage
- Power Generation
- Renewable Energy
- Cleantech
website: https://www.sagegeosystems.com/
---
