---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
  url: https://blog.dclimate.net/rss/
- group: company
  title: ''
  type: Website
  url: https://dclimate.net
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.dclimate.net/docs/intro
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dclimate.net/docs/intro
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dclimate.net/docs/intro
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dClimate
- group: company
  title: ''
  type: Blog
  url: https://blog.dclimate.net/
- group: operate
  title: ''
  type: Support
  url: http://discord.gg/dKC9ADju4y
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dclimate.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dclimate.net/privacy-policy
- group: build
  href: https://artifacts.apis.io/dclimate/packages/dclimate-packages.yml
  title: ''
  type: Packages
  url: packages/dclimate-packages.yml
- group: build
  href: https://artifacts.apis.io/dclimate/packages/dclimate-packages.yml
  title: ''
  type: SDKs
  url: packages/dclimate-packages.yml
- group: operate
  href: https://artifacts.apis.io/dclimate/changelog/dclimate-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dclimate-changelog.yml
- group: design
  href: https://artifacts.apis.io/dclimate/conventions/dclimate-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dclimate-conventions.yml
- group: agent
  href: https://artifacts.apis.io/dclimate/llms/dclimate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dclimate-llms.txt
- group: auth
  href: https://artifacts.apis.io/dclimate/security/dclimate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dclimate-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/dclimate/terms/dclimate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dclimate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dclimate/privacy/dclimate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dclimate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dclimate/eligibility/dclimate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dclimate-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dclimate/ai-preferences/dclimate-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dclimate-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dclimate/data-license/dclimate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dclimate-data-license.yml
created: '2026-07-17'
description: 'dClimate is a chain-agnostic, decentralized climate information ecosystem that makes it easy for businesses, governments, and builders to find, access, and utilize essential data about the planet. Rather than a conventional REST API, dClimate exposes its weather and climate data SDK-first over content-addressed (IPFS/IPLD) storage: official Python and JavaScript clients resolve datasets from a STAC catalog and stream sharded Zarr stores, requiring no API key or OAuth for public data. Offerings span weather/climate reanalysis and forecast sources such as ECMWF ERA5 and AIFS, a Data Marketplace featuring datasets from providers like NASA and ESA, plus the Aegis and CYCLOPS climate-intelligence platforms. Backed by Multicoin Capital.'
image: https://user-images.githubusercontent.com/41392423/173133333-79ef15d0-6671-4be3-ac97-457344e9e958.svg
layout: provider
modified: '2026-10-06'
name: dClimate
nav: Providers
network: true
overview: 'dClimate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Climate Data, Weather Data, and Geospatial.


  dClimate''s developer surface includes documentation, getting-started guide, engineering blog, support, changelog, and 16 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 23.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.41
  coverage:
    artifact_dirs: 16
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
    developer_ergonomics: 44.2
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 22.4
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
screenshot: https://apis.io/screenshots/dclimate/dclimate-2026-07-25T211456.png
security:
- kind: domain-security
  name: dClimate Domain Security
  slug: dclimate-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: dclimate
tags:
- Company
- Web3
- Climate Data
- Weather Data
- Geospatial
- Decentralized
- IPFS
- Data Marketplace
- Zarr
- STAC
website: https://dclimate.net
---
