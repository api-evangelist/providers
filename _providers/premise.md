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
- group: company
  title: ''
  type: Website
  url: https://premise.com
- group: company
  title: ''
  type: Blog
  url: https://premise.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://premisesupport.zendesk.com/hc/en-us
- group: start
  title: ''
  type: Login
  url: https://my.premise.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tos.premise.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tos.premise.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/premise/security/premise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/premise-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/premise/llms/premise-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/premise-llms.txt
created: '2026-07-17'
description: 'Premise is a global data-intelligence platform that combines machine learning with a distributed network of on-the-ground human contributors to collect, structure, and analyze local ground-truth data across 140+ countries. The platform reports 6M+ contributors, 25M+ submissions per year, and 2.3M+ unique points of interest, and serves three primary markets: precision mapping and geospatial intelligence, international development, and public-sector organizations. Premise is a portfolio company of a16z, Anthemis, and GV. As of this profile it publishes no public developer API, OpenAPI specification, SDKs, or developer portal; data is delivered through managed engagements and its customer platform.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/premise.png
layout: provider
modified: '2026-07-20'
name: Premise
nav: Providers
network: true
overview: 'Premise is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Geospatial, Location Intelligence, and Mapping.


  Premise''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.65
      facet: regulatory
      mean: 13.3
      score: 9.0
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.84
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/premise/premise-2026-09-02T151931.png
security:
- kind: domain-security
  name: Premise Domain Security
  slug: premise-domain-security
  summary_line: TLSv1.3 · DMARC
slug: premise
tags:
- Company
- Data
- Geospatial
- Location Intelligence
- Mapping
- Data Collection
- International Development
- Public Sector
- Market Research
- Machine Learning
website: https://premise.com
---
