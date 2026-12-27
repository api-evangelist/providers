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
  href: https://artifacts.apis.io/akashx/hosts/akashx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/akashx-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://akashx.ai/
- group: company
  title: ''
  type: Blog
  url: https://akashx.ai/blogs
- group: company
  title: ''
  type: About
  url: https://akashx.ai/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/akashx-inc/
- group: operate
  title: ''
  type: Support
  url: mailto:contact@akashx.ai
- group: auth
  href: https://artifacts.apis.io/akashx/security/akashx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/akashx-domain-security.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://akashx.ai/
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: AkashX is a Techstars-backed data and AI company building an Online Cognitive Processing (OLCP) Database and a declarative "Cognitive SQL" engine for reasoning over structured and unstructured data at scale. Its platform runs small language models in-database to deliver low-latency, token-efficient, deterministic inference as an alternative to probabilistic RAG, with semantic operations such as Cognitive Join, Cognitive Classify, and Cognitive Topic Discovery, plus Ontology Views that turn files into queryable tables for agents. It integrates with lakehouse environments like Databricks and targets financial intelligence, sales analysis, healthcare and clinical-trial, and talent-screening use cases. Added to the API Evangelist network as a Techstars portfolio lead and enriched by the pipeline; no public API, SDK, or developer documentation is published yet.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/akashx.png
layout: provider
modified: '2026-07-17'
name: AkashX
nav: Providers
network: true
overview: 'AkashX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Data, Database, and Analytics.


  AkashX''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.96
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/akashx/akashx-2026-07-25T195510.png
security:
- kind: domain-security
  name: AkashX Domain Security
  slug: akashx-domain-security
  summary_line: TLSv1.3 · DMARC
slug: akashx
tags:
- Company
- Artificial Intelligence
- Data
- Database
- Analytics
- SQL
- Lakehouse
- Machine Learning
website: https://akashx.ai/
---
