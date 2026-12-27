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
- description: Retrieve recent or notable birding observations within a region
  name: eBird
  slug: ebird
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://ebird.org/feed
- group: auth
  href: https://artifacts.apis.io/ebird/security/ebird-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ebird-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ebird/security/ebird-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ebird-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ebird.org
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: company
  title: ''
  type: Blog
  url: https://ebird.org/news
created: '2026-05-28'
description: Retrieve recent or notable birding observations within a region
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ebird.png
layout: provider
modified: '2026-10-06'
name: eBird
nav: Providers
network: true
overview: 'eBird is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Animals and Public APIs.


  eBird''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 15.1
      score: 11.1
      weight: 0.15
    base: 8.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.78
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 7.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ebird/ebird-2026-06-20T180416.png
security:
- kind: domain-security
  name: eBird Domain Security
  slug: ebird-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: eBird Vulnerability Disclosure
  slug: ebird-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: ebird
tags:
- Animals
- Public APIs
website: https://ebird.org
---
