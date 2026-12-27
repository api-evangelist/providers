---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: PicPurify Agentic Access
  operation_count: 2
  slug: picpurify-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- baseURL: https://www.picpurify.com
  baseurl_source: spec
  description: Submit an image (file upload or URL) for one or more moderation/detection tasks.
  name: PicPurify Image Analysis API
  slug: picpurify-image-analysis-api
- baseURL: https://www.picpurify.com
  baseurl_source: spec
  description: Submit a video (file upload or URL) for moderation/detection tasks frame by frame.
  name: PicPurify Video Analysis API
  slug: picpurify-video-analysis-api
artifact_total: 10
collections:
- collection_type: open
  name: PicPurify Image and Video Moderation Image Analysis API
  slug: open-picpurify-image-analysis-api
- collection_type: open
  name: PicPurify Image and Video Moderation Image Analysis Video Analysis API
  slug: open-picpurify-video-analysis-api
common:
- group: commercial
  href: https://artifacts.apis.io/picpurify/plans/picpurify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/picpurify-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/picpurify/rate-limits/picpurify-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/picpurify-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/picpurify/finops/picpurify-finops.yml
  title: ''
  type: FinOps
  url: finops/picpurify-finops.yml
- group: agent
  href: https://artifacts.apis.io/picpurify/agentic-access/picpurify-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/picpurify-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/picpurify/security/picpurify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/picpurify-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.picpurify.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.picpurify.com/api-services.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.picpurify.com/buying.html
- group: start
  title: ''
  type: Signup
  url: https://www.picpurify.com/inscription.html
- group: build
  title: ''
  type: SDKs
  url: https://github.com/Picpurify
created: '2025-02-17'
description: PicPurify provides image and video moderation services including gun and knife weapon detection, nudity, drug, gore, hate sign, age, gender, and other content moderation tasks. Pictures showing someone posing with a firearm or holding a knife can offend visitors, shock young minds and displease advertisers - PicPurify detects these images so they can be filtered before publication.
finops:
- has_sources: false
  method: generated
  name: PicPurify Finops
  primary_unit: request
  service_category: API
  slug: picpurify-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/picpurify.png
layout: provider
modified: '2026-05-19'
name: PicPurify
nav: Providers
network: true
overview: 'PicPurify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Image Analysis API and Video Analysis API. Tagged areas include Image Moderation, Content Moderation, Computer Vision, and Weapon Detection.


  The PicPurify catalog on APIs.io includes 1 Spectral governance ruleset.


  PicPurify''s developer surface includes documentation, pricing, signup flow, and 7 more developer resources.'
plans:
- name: PicPurify Plans Pricing
  plan_count: 3
  slug: picpurify-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: PicPurify Rate Limits
  slug: picpurify-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: PicPurify API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: picpurify-rules
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.2
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 47.3
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 7.1
  previous_composite: 23.2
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
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/picpurify/picpurify-2026-06-20T191702.png
security:
- kind: domain-security
  name: PicPurify Domain Security
  slug: picpurify-domain-security
  summary_line: TLSv1.3 · DMARC
slug: picpurify
tags:
- Image Moderation
- Content Moderation
- Computer Vision
- Weapon Detection
website: https://www.picpurify.com/
---
