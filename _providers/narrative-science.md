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
  href: https://artifacts.apis.io/narrative-science/security/narrative-science-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/narrative-science-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.narrativescience.com/
created: '2026-07-17'
description: 'Narrative Science was a Chicago-based artificial-intelligence company known for its Quill natural-language-generation (NLG) platform, which automatically turned structured data into written narratives and data stories. It was surfaced as a portfolio company of Battery Ventures and Sapphire Ventures and added to the API Evangelist network as a stub for enrichment. As of this enrichment pass the company no longer operates independently: Salesforce acquired Narrative Science in December 2021 and folded its technology into Tableau. The former corporate domain (www.narrativescience.com) now 301-redirects to Tableau''s AI/augmented-analytics pages, and no developer, api, or docs subdomains resolve. There is no independent public API, developer portal, OpenAPI, or documentation surface remaining to enrich; this profile is retained as a historical/acquisition record.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/narrative-science.png
layout: provider
modified: '2026-07-20'
name: Narrative Science
nav: Providers
network: true
overview: Narrative Science is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Natural Language Generation, Data Storytelling, and Analytics.
random_paper: 27
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.71
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/narrative-science/narrative-science-2026-08-07T184634.png
security:
- kind: domain-security
  name: Narrative Science Domain Security
  slug: narrative-science-domain-security
  summary_line: TLSv1.3
slug: narrative-science
tags:
- Company
- Artificial Intelligence
- Natural Language Generation
- Data Storytelling
- Analytics
- Business Intelligence
- Acquired
website: https://www.narrativescience.com/
---
