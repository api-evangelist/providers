---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/twirl/security/twirl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/twirl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://twirldata.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/twirldata
- group: build
  href: https://artifacts.apis.io/twirl/packages/twirl-packages.yml
  title: ''
  type: Packages
  url: packages/twirl-packages.yml
- group: agent
  href: https://artifacts.apis.io/twirl/llms/twirl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/twirl-llms.txt
created: '2026-07-17'
description: Twirl is a data platform and orchestrator that lets teams build data products faster by combining BigQuery, dbt, Python, and Google Cloud services (GCS, Dataflow) in a single git-backed project. Backed by Creandum. As of July 2026 the twirldata.com website and docs.twirldata.com both return 404 (GitHub Pages) and no public API surface is available; the remaining public artifacts are the twirldata GitHub org (twirl-examples) and a placeholder PyPI package (twirldata 0.0.0, "Client SDK for the Twirl data platform").
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/twirl.png
layout: provider
modified: '2026-07-21'
name: Twirl
nav: Providers
network: true
overview: Twirl is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Data, Data Platform, and Data Pipeline.
random_paper: 2
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.23
  coverage:
    artifact_dirs: 8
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
    operational_transparency: 4.8
  previous_composite: 4.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/twirl/twirl-2026-10-11T194017.png
security:
- kind: domain-security
  name: Twirl Domain Security
  slug: twirl-domain-security
  summary_line: TLSv1.3 · DMARC
slug: twirl
tags:
- Company
- Software-as-a-Service
- Data
- Data Platform
- Data Pipeline
- Orchestration
- dbt
- BigQuery
website: https://twirldata.com/
---
