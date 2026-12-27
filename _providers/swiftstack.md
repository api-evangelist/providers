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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/swiftstack/security/swiftstack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swiftstack-domain-security.yml
- group: other
  title: Nvidia
  type: ParentCompany
  url: https://apis.io/providers/nvidia/
- group: company
  title: ''
  type: Website
  url: https://www.nvidia.com/en-us/data-center/swiftstack/
- group: operate
  title: ''
  type: Support
  url: https://swiftstack.zendesk.com
created: '2026-07-17'
description: SwiftStack was a software-defined object and cloud storage company whose data platform managed unstructured data at scale across private data centers and public clouds using a distributed, shared-nothing architecture built on OpenStack Swift, targeting AI, deep learning, and large-dataset workloads. NVIDIA acquired SwiftStack in 2020; the data platform is no longer available for sale and only existing-customer support and portal resources remain. This profile was surfaced as a portfolio company of Mayfield and enriched by the API Evangelist pipeline, which confirmed there is no active public API, developer portal, or SDK surface for the discontinued product.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/swiftstack.png
layout: provider
modified: '2026-08-21'
name: SwiftStack
nav: Providers
network: true
overview: 'SwiftStack is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Object Storage, Cloud Storage, Data Platform, and Infrastructure.


  SwiftStack''s developer surface includes support and 3 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.61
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
  previous_composite: 3.6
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
screenshot: https://apis.io/screenshots/swiftstack/swiftstack-2026-09-02T161359.png
security:
- kind: domain-security
  name: SwiftStack Domain Security
  slug: swiftstack-domain-security
  summary_line: TLSv1.3 · DMARC
slug: swiftstack
tags:
- Company
- Object Storage
- Cloud Storage
- Data Platform
- Infrastructure
- Acquired
- NVIDIA
- OpenStack
website: https://www.nvidia.com/en-us/data-center/swiftstack/
---
