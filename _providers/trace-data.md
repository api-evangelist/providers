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
  url: http://www.tracedata.io
- group: company
  title: ''
  type: WebsiteArchive
  url: https://web.archive.org/web/20210421101044/https://www.tracedata.io/
- group: auth
  href: https://artifacts.apis.io/trace-data/security/trace-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trace-data-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/trace-data/llms/trace-data-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trace-data-llms.txt
created: '2026-07-17'
description: 'Trace Data (tracedata.io) was a data-security startup founded by James Donelan that built a platform integrating data observability, privacy, and security to track when and where company data is accessed as it moves across APIs, SaaS, and cloud, backed by venture investors including Accel. The company appears defunct: its website has been offline since after April 2021, and the tracedata.io DNS zone is now served by Netskope nameservers. No public API, developer portal, documentation, SDKs, or GitHub surface remains.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trace-data.png
layout: provider
modified: '2026-07-21'
name: Trace Data
nav: Providers
network: true
overview: Trace Data is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Big Data, Data Security, Data Observability, and Privacy.
random_paper: 22
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.49
  coverage:
    artifact_dirs: 3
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 3.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trace Data Domain Security
  slug: trace-data-domain-security
  summary_line: DMARC
slug: trace-data
tags:
- Company
- Big Data
- Data Security
- Data Observability
- Privacy
- Security
website: http://www.tracedata.io
---
