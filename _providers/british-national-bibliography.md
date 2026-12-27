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
- description: Books
  name: British National Bibliography
  slug: british-national-bibliography
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/british-national-bibliography/security/british-national-bibliography-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/british-national-bibliography-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/british-national-bibliography/security/british-national-bibliography-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/british-national-bibliography-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://bnb.data.bl.uk/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2026-05-28'
description: Books
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/british-national-bibliography.png
layout: provider
modified: '2026-05-28'
name: British National Bibliography
nav: Providers
network: true
overview: British National Bibliography is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Books and Public APIs.
random_paper: 17
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 15.1
      score: 13.9
      weight: 0.15
    base: 6.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.93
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
    developer_ergonomics: 4.7
    discoverability: 39.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 5.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/british-national-bibliography/british-national-bibliography-2026-07-25T203931.png
security:
- kind: domain-security
  name: British National Bibliography Domain Security
  slug: british-national-bibliography-domain-security
  summary_line: DMARC
- kind: vulnerability-disclosure
  name: British National Bibliography Vulnerability Disclosure
  slug: british-national-bibliography-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: british-national-bibliography
tags:
- Books
- Public APIs
website: http://bnb.data.bl.uk/
---
