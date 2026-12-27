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
  href: https://artifacts.apis.io/brandywine-realty-trust/security/brandywine-realty-trust-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brandywine-realty-trust-domain-security.yml
- group: company
  title: Brandywine Realty Trust Website
  type: Website
  url: https://www.brandywinerealty.com/
- group: company
  title: Leadership
  type: About
  url: https://www.brandywinerealty.com/about-us/leadership
- group: other
  title: Property Portfolio
  type: Portfolio
  url: https://www.brandywinerealty.com/our-properties
- group: other
  title: Development
  type: Portfolio
  url: https://www.brandywinerealty.com/development
- group: other
  title: Responsibility
  type: ESG
  url: https://www.brandywinerealty.com/responsibility
- group: company
  title: News & Views Blog
  type: Blog
  url: https://blog.brandywinerealty.com/en
- group: other
  title: News & Views RSS
  type: RSS
  url: https://blog.brandywinerealty.com/en/rss.xml
- group: other
  title: SEC EDGAR Filings
  type: DataFeed
  url: https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0000790816&type=&dateb=&owner=include&count=40
- group: other
  title: Yahoo Finance - BDN
  type: MarketData
  url: https://finance.yahoo.com/quote/BDN/
- group: other
  title: Schuylkill Yards
  type: Project
  url: https://schuylkillyards.com
- group: company
  title: LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/brandywine-realty-trust
- group: company
  title: Twitter / X
  type: Twitter
  url: https://twitter.com/BrandywineRT
- group: company
  title: Instagram
  type: Instagram
  url: https://www.instagram.com/brandywinert/
created: '2026-05-03'
description: 'Brandywine Realty Trust (NYSE: BDN) is a publicly traded, fully integrated real estate investment trust (REIT) headquartered at Cira Centre in Philadelphia. The company owns, develops, leases, and manages a roughly 22 million square foot portfolio of office, life science, mixed-use, multifamily, retail, and education properties concentrated in the Greater Philadelphia, Austin, and Washington, D.C. markets. Brandywine is the developer behind Schuylkill Yards, uCity Square, Uptown ATX, Broadmoor, and Discovery Point, and has delivered roughly $2.6 billion and 12.1 million square feet of ground-up developments, master-planned communities, and adaptive reuse projects over a 30+ year operating history.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brandywine-realty-trust.png
json_schemas:
- name: Brandywine Property
  property_count: 14
  slug: brandywine-property
jsonld:
- class_count: 0
  name: Brandywine Realty Trust Context
  property_count: 9
  slug: brandywine-realty-trust-context
layout: provider
modified: '2026-05-23'
name: Brandywine Realty Trust
nav: Providers
network: true
overview: 'Brandywine Realty Trust is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Commercial Real Estate, Life Science Real Estate, Mixed-Use Development, Office, and Philadelphia.


  The Brandywine Realty Trust catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Brandywine Realty Trust''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Brandywine Realty Trust — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: brandywine-realty-trust-jsonschema-spectral-rules
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 8.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.37
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.3
    catalog_earned_first_party: 0.0
    catalog_gap: 79.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 9.8
    contract_quality: 7.9
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brandywine-realty-trust/brandywine-realty-trust-2026-06-20T173638.png
security:
- kind: domain-security
  name: Brandywine Realty Trust Domain Security
  slug: brandywine-realty-trust-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brandywine-realty-trust
tags:
- Commercial Real Estate
- Life Science Real Estate
- Mixed-Use Development
- Office
- Philadelphia
- REIT
- Real Estate
website: https://www.brandywinerealty.com/
---
