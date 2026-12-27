---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
- group: other
  href: https://artifacts.apis.io/paraquery/hosts/paraquery-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/paraquery-hosts.yml
- group: other
  href: https://artifacts.apis.io/paraquery/vendors/paraquery-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/paraquery-vendors.yml
- group: auth
  href: https://artifacts.apis.io/paraquery/security/paraquery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paraquery-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.paraquery.com/
- group: company
  title: ''
  type: About
  url: https://www.paraquery.com/about
- group: start
  title: ''
  type: SignUp
  url: https://www.paraquery.com/waitlist
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paraquery.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paraquery.com/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paraquery
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.paraquery.com/privacy
coverage:
  checked: '2026-12-23'
  detail: ParaQuery (Hypermorphic, Inc.) is an early-access managed GPU Spark/SQL service sold through a waitlist and white-glove pilots; its six-page site links no docs, API reference or SDKs, api.paraquery.com answers only "Hello World!", and its GitHub org has no public repositories.
  evidence:
  - status: 200
    url: https://www.paraquery.com/
  - status: 200
    url: https://www.paraquery.com/sitemap.xml
  - status: 404
    url: https://www.paraquery.com/docs
  - status: 404
    url: https://docs.paraquery.com/
  - status: 200
    url: https://api.paraquery.com/
  - status: 200
    url: https://api.github.com/orgs/paraquery/repos
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: ParaQuery (operated by Hypermorphic, Inc., a Y Combinator-backed company) offers fully-managed, GPU-accelerated Spark and SQL data processing, positioned as a faster and cheaper alternative to warehouses such as BigQuery, Snowflake and Redshift. It runs ETL and queries over data where it already lives, in open formats on open-source Spark, across GCP, AWS, Azure and on-prem. The product is in early access behind a waitlist and publishes no public API, developer documentation or SDKs.
image: https://www.paraquery.com/favicon.png
layout: provider
modified: '2026-12-23'
name: ParaQuery
nav: Providers
network: true
overview: 'ParaQuery is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Processing, Apache Spark, SQL, and GPU.


  ParaQuery''s developer surface includes signup flow and 9 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 10.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.06
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ParaQuery Domain Security
  slug: paraquery-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: paraquery
tags:
- Company
- Data Processing
- Apache Spark
- SQL
- GPU
- ETL
- Data Warehouse
- Big Data
website: https://www.paraquery.com/
---
