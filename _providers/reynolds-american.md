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
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/reynolds-american/security/reynolds-american-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reynolds-american-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/reynoldsamericaninc
- group: company
  title: ''
  type: Website
  url: https://www.reynolds-american.com
created: '2026-03-24'
description: Reynolds American Inc. is the second-largest tobacco company in the United States and a subsidiary of British American Tobacco (BAT). Its subsidiaries include R.J. Reynolds Tobacco Company (Camel, Newport, Pall Mall), American Snuff Company (Grizzly, Kodiak), Santa Fe Natural Tobacco Company (Natural American Spirit), and R.J. Reynolds Vapor Company. Reynolds American does not offer a public developer API or data services.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reynolds-american.png
json_schemas:
- name: Reynolds American Tobacco Product
  property_count: 7
  slug: reynolds-american-product
jsonld:
- class_count: 9
  name: Reynolds American Context
  property_count: 0
  slug: reynolds-american-context
layout: provider
modified: '2026-05-02'
name: Reynolds American
nav: Providers
network: true
overview: 'Reynolds American is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Tobacco, Consumer Goods, Fortune 500, and British American Tobacco.


  The Reynolds American catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
press:
- date: ''
  title: Reynolds American To Acquire Lorillard In Transaction ...
  url: https://www.prnewswire.com/news-releases/reynolds-american-to-acquire-lorillard-in-transaction-valued-at-274-billion-267143881.html
- date: ''
  title: Reynolds American companies plan to invest more than $3.2 ...
  url: https://www.instagram.com/reel/DVg18tRiX_r/
- date: ''
  title: British American Tobacco to Take Over Reynolds ...
  url: https://www.nytimes.com/2017/01/17/business/dealbook/british-american-tobacco-reynolds-cigarettes-merger.html
- date: ''
  title: Reynolds American companies plan to invest more than $3.2 ...
  url: https://www.facebook.com/ReynoldsAmericanInc/posts/reynolds-american-companies-plan-to-invest-more-than-32-billion-in-us-operations/1480126300788555/
- date: ''
  title: Reynolds American CEO David Waterfield on Growing ...
  url: https://www.linkedin.com/posts/reynoldsamericaninc_yesterday-reynolds-american-inc-president-activity-7430296497134399488-6ZU7
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: Reynolds American — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: reynolds-american-jsonschema-spectral-rules
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 15.1
      score: 6.0
      weight: 0.15
    base: 8.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.92
  coverage:
    artifact_dirs: 10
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
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Reynolds American Domain Security
  slug: reynolds-american-domain-security
  summary_line: DMARC
slug: reynolds-american
tags:
- Tobacco
- Consumer Goods
- Fortune 500
- British American Tobacco
website: https://www.reynolds-american.com
---
