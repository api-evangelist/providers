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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/welltower/security/welltower-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/welltower-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/welltower
- group: company
  title: ''
  type: Website
  url: https://welltower.com
- group: company
  title: ''
  type: InvestorRelations
  url: https://welltower.com/investors/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/welltower
- group: design
  href: https://artifacts.apis.io/welltower/json-ld/welltower-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/welltower-context.jsonld
- group: design
  href: https://artifacts.apis.io/welltower/vocabulary/welltower-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/welltower-vocabulary.yml
description: 'Welltower Inc. (NYSE: WELL) is an S&P 500 healthcare REIT that invests in senior housing, post-acute care, and outpatient medical properties across the United States, United Kingdom, and Canada. The company operates an internal operator portal at portaldev.welltower.com for property operators and partners. Welltower uses the Welltower Business System (WBS) and has integrated AI and data science capabilities including OpenAI. No public developer API has been identified; Welltower primarily uses internal proprietary systems for property management and operator coordination.'
examples:
- key_count: 2
  name: Welltower Property Example
  slug: welltower-property-example
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/welltower.png
jsonld:
- class_count: 6
  name: Welltower Context
  property_count: 15
  slug: welltower-context
layout: provider
modified: '2026-05-03'
name: Welltower
nav: Providers
network: true
overview: 'Welltower is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 1000.


  The Welltower catalog on APIs.io includes 1 JSON-LD context.'
press:
- date: ''
  title: Public Storage and Welltower Announce Strategic Data ...
  url: https://www.prnewswire.com/news-releases/public-storage-and-welltower-announce-strategic-data-science-partnership-to-advance-application-of-ai-in-real-estate-investing-302700397.html
- date: ''
  title: What We Do
  url: https://welltower.com/what-we-do/
- date: ''
  title: Welltower, Public Storage partner to advance use of AI in ...
  url: https://www.mcknightsseniorliving.com/news/welltower-public-storage-partner-to-advance-use-of-ai-in-real-estate-investing/
- date: ''
  title: Welltower Reports Second Quarter 2025 Results
  url: https://welltower.com/investors/press-release-details?id=789
- date: ''
  title: Investors Press Releases Details | ...
  url: https://welltower.com/investors/press-release-details/
random_paper: 37
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 10.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.61
  coverage:
    artifact_dirs: 9
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 17.5
    developer_ergonomics: 0.0
    discoverability: 33.9
    operational_transparency: 4.8
  previous_composite: 8.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/welltower/welltower-2026-06-20T201351.png
security:
- kind: domain-security
  name: Welltower Domain Security
  slug: welltower-domain-security
  summary_line: TLSv1.3 · DMARC
slug: welltower
tags:
- Fortune 1000
website: https://welltower.com
---
