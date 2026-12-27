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
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/rs-legacy/security/rs-legacy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rs-legacy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rs-legacy/security/rs-legacy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rs-legacy-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/radioshack
- group: company
  title: ''
  type: Website
  url: https://www.radioshack.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.radioshack.com/help-center
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/rs-legacy/refs/heads/main/vocabulary/rs-legacy-vocabulary.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/rs-legacy/refs/heads/main/json-ld/rs-legacy-context.jsonld
- group: company
  title: ''
  type: Blog
  url: https://www.radioshack.com/blog
created: '2025-01-01'
description: RS Legacy Corporation is the post-bankruptcy successor entity of RadioShack Corporation, the iconic American consumer electronics retailer founded in 1921. RadioShack filed for Chapter 11 bankruptcy in 2015, with RS Legacy Corp assuming the remaining obligations. The RadioShack brand was subsequently acquired by Unicomer Group (El Salvador-based) in 2023, which now operates the brand globally in approximately 70 countries including the United States, Canada, Europe, and Latin America. RadioShack continues to sell consumer electronics, components, batteries, cables, and accessories online at radioshack.com and through franchise locations. No public developer API is currently documented.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rs-legacy.png
json_schemas:
- name: RS Legacy Electronics Product
  property_count: 13
  slug: rs-legacy-product
jsonld:
- class_count: 0
  name: Rs Legacy Context
  property_count: 16
  slug: rs-legacy-context
layout: provider
modified: '2026-05-02'
name: RS Legacy
nav: Providers
network: true
overview: 'RS Legacy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Consumer Electronics, Retail, Electronics Components, and Radio Shack.


  The RS Legacy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RS Legacy''s developer surface includes documentation, engineering blog, and 6 more developer resources.'
press:
- date: ''
  title: 'RS Legacy Corp. (fka RSHCQ) : Pulled the Trigger Bought 100K ...'
  url: https://investorshub.advfn.com/boards/read_msg.aspx?message_id=97600751
- date: ''
  title: RadioShack Trading Is Halted After News of Dispute Emerges
  url: https://www.nytimes.com/2014/12/03/business/radioshack-trading-is-halted-after-news-of-dispute-emerges.html
- date: ''
  title: Press Kit New Škoda Enyaq
  url: https://cdn.skoda-storyboard.com/2025/05/Press_Kit_New_Skoda_Enyaq_492b58d1.pdf
- date: ''
  title: Claire H Babrowski Net Worth (2026)
  url: https://www.gurufocus.com/insider/21372/claire-h-babrowski
- date: ''
  title: State AGs Keep Eye On RadioShack Customers' Personal Data
  url: https://www.law360.com/articles/636062/state-ags-keep-eye-on-radioshack-customers-personal-data
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: RS Legacy — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: rs-legacy-jsonschema-spectral-rules
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 15.1
      score: 18.0
      weight: 0.15
    base: 9.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.95
  coverage:
    artifact_dirs: 11
    catalog_earned: 33.3
    catalog_earned_first_party: 0.0
    catalog_gap: 81.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 9.8
    contract_quality: 12.7
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 9.5
  previous_composite: 10.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rs-legacy/rs-legacy-2026-06-20T193241.png
security:
- kind: domain-security
  name: RS Legacy Domain Security
  slug: rs-legacy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RS Legacy Vulnerability Disclosure
  slug: rs-legacy-vulnerability-disclosure
  summary_line: no policy recorded
slug: rs-legacy
tags:
- Consumer Electronics
- Retail
- Electronics Components
- Radio Shack
website: https://www.radioshack.com
---
