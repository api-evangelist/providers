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
- description: Contains live datasets including information about petitions, bills, MP votes, attendance and more
  name: Data.parliament.uk
  slug: dataparliamentuk
artifact_total: 3
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.parliament.uk/site-information/privacy/
- group: auth
  href: https://artifacts.apis.io/data-parliament-uk/security/data-parliament-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/data-parliament-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/data-parliament-uk/security/data-parliament-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/data-parliament-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://explore.data.parliament.uk/?learnmore=Members
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2026-05-28'
description: Contains live datasets including information about petitions, bills, MP votes, attendance and more
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/data-parliament-uk.png
layout: provider
modified: '2026-05-28'
name: Data.parliament.uk
nav: Providers
network: true
overview: Data.parliament.uk is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Government and Public APIs.
random_paper: 33
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 13.3
      score: 18.1
      weight: 0.15
    base: 8.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.45
  coverage:
    artifact_dirs: 4
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 39.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 9.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/data-parliament-uk/data-parliament-uk-2026-06-20T175607.png
security:
- kind: domain-security
  name: Data.parliament.uk Domain Security
  slug: data-parliament-uk-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Data.parliament.uk Vulnerability Disclosure
  slug: data-parliament-uk-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: data-parliament-uk
tags:
- Government
- Public APIs
website: https://explore.data.parliament.uk/?learnmore=Members
---
