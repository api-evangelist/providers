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
- group: other
  title: IBM
  type: ParentCompany
  url: https://apis.io/providers/ibm/
- group: auth
  href: https://artifacts.apis.io/ahana/security/ahana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ahana-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ahana.io
created: '2026-07-17'
description: 'Ahana was a venture-backed SaaS company founded in 2020 and headquartered in San Mateo, California, that provided a managed, cloud-native offering of PrestoDB — the open source distributed SQL query engine originally created at Facebook — positioned as the query and analytics layer of the open data lakehouse. Ahana raised roughly $32M in seed and Series A funding from investors including GV (Google Ventures), Lux Capital, Third Point Ventures, Leslie Ventures, and Liberty Global Ventures, and was a leading contributor and steward of the Presto Foundation. In April 2023 Ahana was acquired by IBM, which joined the Presto Foundation and folded Ahana''s SaaS Presto capabilities into IBM watsonx.data. The independent Ahana product and developer surface no longer exist: the ahana.io domain now 301-redirects to https://www.ibm.com/products/watsonx-data. This profile is retained as a historical network record for the acquired company; there is no live first-party API to enrich.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ahana.png
layout: provider
modified: '2026-07-17'
name: Ahana
nav: Providers
network: true
overview: Ahana is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Presto, PrestoDB, and Data Lakehouse.
random_paper: 25
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.72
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
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ahana/ahana-2026-07-25T195334.png
security:
- kind: domain-security
  name: Ahana Domain Security
  slug: ahana-domain-security
  summary_line: DMARC
slug: ahana
tags:
- Company
- Enterprise
- Presto
- PrestoDB
- Data Lakehouse
- Analytics
- SQL Query Engine
- Open Source
- Data
- Acquired
website: https://ahana.io
---
