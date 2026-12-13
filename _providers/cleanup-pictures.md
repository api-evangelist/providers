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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.5
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Cleanup.pictures Agentic Access
  operation_count: 1
  slug: cleanup-pictures-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: REST API for object/watermark/blemish removal via mask-based inpainting. POST multipart/form-data with image_file, mask_file, and optional mode (fast/quality) to https://clipdrop-api.co/cleanup/v1. De
  name: Cleanup.pictures Inpainting API
  slug: cleanup
- baseURL: https://clipdrop-api.co/cleanup/v1
  baseurl_source: declared
  description: The Cleanup API from Cleanup.pictures — 1 operation(s) for cleanup.
  name: Cleanup.pictures Cleanup API
  slug: cleanup-pictures-cleanup-api
artifact_total: 11
collections:
- collection_type: open
  name: .pictures API (ClipDrop) Cleanup API
  slug: open-cleanup-pictures-cleanup-api
- collection_type: open
  name: Cleanup.pictures API (ClipDrop)
  slug: open-cleanup-pictures
common:
- group: company
  title: ''
  type: Blog
  url: https://cleanup.pictures/blog/
- group: agent
  href: https://artifacts.apis.io/cleanup-pictures/agentic-access/cleanup-pictures-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cleanup-pictures-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cleanup-pictures/security/cleanup-pictures-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cleanup-pictures-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cleanup-pictures/authentication/cleanup-pictures-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cleanup-pictures-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/initml
- group: company
  title: ''
  type: Website
  url: https://cleanup.pictures/
- group: docs
  title: ''
  type: Documentation
  url: https://clipdrop.co/apis/docs/cleanup
- group: commercial
  href: https://artifacts.apis.io/cleanup-pictures/plans/cleanup-pictures-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cleanup-pictures-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cleanup-pictures/rate-limits/cleanup-pictures-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cleanup-pictures-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cleanup-pictures/finops/cleanup-pictures-finops.yml
  title: ''
  type: FinOps
  url: finops/cleanup-pictures-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://cleanup.pictures/llms.txt
created: '2026-05-08'
description: Cleanup.pictures provides AI-powered photo cleanup, object and watermark removal via inpainting. The public API is hosted on the ClipDrop platform (now Jasper.ai) at https://clipdrop-api.co/cleanup/v1, billed at 1 credit per successful call.
finops:
- has_sources: true
  method: generated
  name: Cleanup.pictures Finops
  primary_unit: ''
  service_category: AI
  slug: cleanup-pictures-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cleanup-pictures.png
layout: provider
modified: '2026-10-06'
name: Cleanup.pictures
nav: Providers
network: true
overview: 'Cleanup.pictures publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Cleanup API, and 1 more. Tagged areas include Artificial Intelligence, Image Editing, Object Removal, Inpainting, and Visual.


  The Cleanup.pictures catalog on APIs.io includes 1 Spectral governance ruleset.


  Cleanup.pictures'' developer surface includes engineering blog, authentication, documentation, and 8 more developer resources.'
plans:
- name: Cleanup.pictures Plans Pricing
  plan_count: 3
  slug: cleanup-pictures-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 4
  name: Cleanup.pictures Rate Limits
  slug: cleanup-pictures-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Cleanup.pictures API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: cleanup-pictures-rules
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.61
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 58.0
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 32.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cleanup-pictures/cleanup-pictures-2026-06-20T174452.png
security:
- kind: authentication
  name: Cleanup.pictures Authentication
  slug: cleanup-pictures-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Cleanup.pictures Domain Security
  slug: cleanup-pictures-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cleanup-pictures
tags:
- Artificial Intelligence
- Image Editing
- Object Removal
- Inpainting
- Visual
website: https://cleanup.pictures/
---
