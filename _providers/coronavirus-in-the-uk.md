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
api_count: 1
apis:
- description: UK Government coronavirus data, including deaths and cases by region
  name: Coronavirus in the UK
  slug: coronavirus-in-the-uk
artifact_total: 3
common:
- group: operate
  title: ''
  type: ChangeLog
  url: https://ukhsa-dashboard.data.gov.uk/whats-new
- group: auth
  href: https://artifacts.apis.io/coronavirus-in-the-uk/security/coronavirus-in-the-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/coronavirus-in-the-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/coronavirus-in-the-uk/security/coronavirus-in-the-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coronavirus-in-the-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coronavirus.data.gov.uk/details/developers-guide
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2026-05-28'
description: UK Government coronavirus data, including deaths and cases by region
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coronavirus-in-the-uk.png
layout: provider
modified: '2026-05-28'
name: Coronavirus in the UK
nav: Providers
network: true
overview: 'Coronavirus in the UK is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health and Public APIs.


  Coronavirus in the UK''s developer surface includes changelog and 4 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 12.1
      score: 10.7
      weight: 0.15
    base: 7.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.81
  coverage:
    artifact_dirs: 3
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coronavirus-in-the-uk/coronavirus-in-the-uk-2026-06-20T175037.png
security:
- kind: domain-security
  name: Coronavirus in the UK Domain Security
  slug: coronavirus-in-the-uk-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Coronavirus in the UK Vulnerability Disclosure
  slug: coronavirus-in-the-uk-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: coronavirus-in-the-uk
tags:
- Health
- Public APIs
website: https://coronavirus.data.gov.uk/details/developers-guide
---
