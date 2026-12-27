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
  type: Blog
  url: https://www.persistent.com/insights/
- group: company
  title: ''
  type: Website
  url: https://www.persistent.com
- group: other
  title: ''
  type: Services
  url: https://www.persistent.com/services/
- group: other
  title: ''
  type: Marketplace
  url: https://marketplace.persistentproducts.com
- group: company
  title: ''
  type: Careers
  url: https://careers.persistent.com
- group: auth
  href: https://artifacts.apis.io/persistent/security/persistent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/persistent-domain-security.yml
created: '2026-07-17'
description: Persistent Systems Limited is a global digital engineering and enterprise modernization company with 35+ years of experience, ~27,500 employees across 21 countries, and roughly $1.65B in annual revenue. It provides consulting, software product engineering, cloud and infrastructure, data and analytics, and applied-AI services to enterprises across banking and financial services, insurance, healthcare and life sciences, industrial, software and hi-tech, and telecom and media. Publicly listed in India, Persistent operates an AI Hub (GenAI Hub, iAURA, SASVA) and a products marketplace, but does not publish a public developer portal, OpenAPI/Swagger specifications, SDKs, or API reference documentation as of this enrichment pass; this profile therefore captures company identity and probed domain-security posture rather than an API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/persistent.png
layout: provider
modified: '2026-10-06'
name: Persistent
nav: Providers
network: true
overview: 'Persistent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Engineering, Enterprise Modernization, IT Services, and Consulting.


  Persistent''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 15.1
      score: 4.1
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.35
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 4.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/persistent/persistent-2026-09-02T151105.png
security:
- kind: domain-security
  name: Persistent Domain Security
  slug: persistent-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: persistent
tags:
- Company
- Digital Engineering
- Enterprise Modernization
- IT Services
- Consulting
- Cloud
- Artificial Intelligence
- Software Product Engineering
website: https://www.persistent.com
---
