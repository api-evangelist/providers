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
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-20'
api_count: 1
apis:
- description: Covid 19 statistics state and district wise about cases, vaccinations, recovery within India
  name: Covid-19 India
  slug: covid-19-india
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.covid19india.org/feed/
- group: auth
  href: https://artifacts.apis.io/covid-19-india/security/covid-19-india-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/covid-19-india-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://data.covid19india.org/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
coverage:
  checked: '2026-12-19'
  detail: Documentation page exists but provides no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://api.covid19india.org/documentation
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-28'
description: Covid 19 statistics state and district wise about cases, vaccinations, recovery within India
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/covid-19-india.png
layout: provider
modified: '2026-10-06'
name: Covid-19 India
nav: Providers
network: true
overview: Covid-19 India is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health and Public APIs.
random_paper: 6
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.11
  coverage:
    artifact_dirs: 5
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 39.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 4.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/covid-19-india/covid-19-india-2026-06-20T175132.png
security:
- kind: domain-security
  name: Covid-19 India Domain Security
  slug: covid-19-india-domain-security
  summary_line: TLSv1.3 · DMARC
slug: covid-19-india
tags:
- Health
- Public APIs
website: https://data.covid19india.org/
---
