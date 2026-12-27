---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Coconut Agentic Access
  operation_count: 4
  slug: coconut-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.coconut.co/v2
  baseurl_source: declared
  description: Create and retrieve encoding jobs.
  name: Coconut Jobs API
  slug: coconut-jobs-api
- baseURL: https://api.coconut.co/v2
  baseurl_source: declared
  description: Retrieve technical metadata for input and output files.
  name: Coconut Metadata API
  slug: coconut-metadata-api
artifact_total: 12
collections:
- collection_type: open
  name: Coconut Jobs API
  slug: open-coconut-jobs-api
- collection_type: open
  name: Coconut Jobs Metadata API
  slug: open-coconut-metadata-api
- collection_type: open
  name: Coconut API
  slug: open-coconut
common:
- group: other
  href: https://artifacts.apis.io/coconut/capabilities/coconut-capability-edges.yml
  title: Coconut Business Capability Map
  type: CapabilityMap
  url: capabilities/coconut-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/coconut/agentic-access/coconut-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coconut-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/coconut/security/coconut-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coconut-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/coconut/authentication/coconut-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coconut-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opencoconut
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/coconut-co
- group: company
  title: ''
  type: Website
  url: https://www.coconut.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.coconut.co
- group: commercial
  href: https://artifacts.apis.io/coconut/plans/coconut-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coconut-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/coconut/rate-limits/coconut-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coconut-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coconut/finops/coconut-finops.yml
  title: ''
  type: FinOps
  url: finops/coconut-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.coconut.co/articles
created: '2026-06-20'
description: Coconut is a cloud video and audio encoding/transcoding service. The Coconut API v2 lets developers submit a single asynchronous job that transcodes source media into multiple formats, packages adaptive HLS/MPEG-DASH streams, and generates thumbnails and GIF animations, delivering results to cloud storage and reporting progress through webhooks.
finops:
- has_sources: true
  method: generated
  name: Coconut Finops
  primary_unit: ''
  service_category: Media and Content
  slug: coconut-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coconut.png
layout: provider
modified: '2026-06-20'
name: Coconut
nav: Providers
network: true
overview: 'Coconut publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Jobs API and Metadata API. Tagged areas include Video, Audio, Encoding, Transcoding, and Media.


  The Coconut catalog on APIs.io includes 1 Spectral governance ruleset.


  Coconut''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Coconut Plans Pricing
  plan_count: 2
  slug: coconut-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 3
  name: Coconut Rate Limits
  slug: coconut-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Coconut API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: coconut-rules
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.21
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 57.0
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 29.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/coconut/coconut-2026-06-20T174648.png
security:
- kind: authentication
  name: Coconut Authentication
  slug: coconut-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Coconut Domain Security
  slug: coconut-domain-security
  summary_line: TLSv1.3 · HSTS
slug: coconut
tags:
- Video
- Audio
- Encoding
- Transcoding
- Media
website: https://www.coconut.co
---
