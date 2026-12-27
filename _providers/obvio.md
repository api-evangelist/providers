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
  href: https://artifacts.apis.io/obvio/security/obvio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/obvio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.obvio.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.obvio.ai/blog
- group: operate
  title: ''
  type: Support
  url: mailto:info@obvio.ai
created: '2026-07-17'
description: Obvio is an AI-powered traffic-safety platform that helps cities and police departments detect and enforce reckless driving. Its context-aware computer-vision cameras identify stop-sign violations, crosswalk failures, school-zone speeding, and distracted driving, then support law enforcement in reducing infractions and improving road safety. Obvio is a physical-AI company deployed with police departments in Maryland and expanding into new states; it is backed by Bain Capital Ventures, Homebrew, and Khosla Ventures. Added to the API Evangelist network from a VC portfolio lead; no public API or developer surface is currently published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/obvio.png
layout: provider
modified: '2026-07-20'
name: Obvio
nav: Providers
network: true
overview: 'Obvio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Physical AI, Traffic Safety, Public Safety, and Computer Vision.


  Obvio''s developer surface includes engineering blog, support, and 2 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 15.1
      score: 4.1
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.57
  coverage:
    artifact_dirs: 5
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
  previous_composite: 4.6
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
screenshot: https://apis.io/screenshots/obvio/obvio-2026-08-07T185916.png
security:
- kind: domain-security
  name: Obvio Domain Security
  slug: obvio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: obvio
tags:
- Company
- Physical AI
- Traffic Safety
- Public Safety
- Computer Vision
- Road Safety
- Law Enforcement
- Artificial Intelligence
website: https://www.obvio.ai/
---
