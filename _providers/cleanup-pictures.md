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
    error_semantics: derived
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
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.7
  scored_at: '2026-12-26'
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
- group: design
  href: https://artifacts.apis.io/cleanup-pictures/rules/cleanup-pictures-rules.yml
  title: ''
  type: Spectral
  url: rules/cleanup-pictures-rules.yml
- group: design
  href: https://artifacts.apis.io/cleanup-pictures/vocabulary/cleanup-pictures-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cleanup-pictures-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cleanup-pictures/errors/cleanup-pictures-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cleanup-pictures-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cleanup-pictures/conformance/cleanup-pictures-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cleanup-pictures-conformance.yml
- group: other
  href: https://artifacts.apis.io/cleanup-pictures/hosts/cleanup-pictures-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cleanup-pictures-hosts.yml
- group: other
  href: https://artifacts.apis.io/cleanup-pictures/vendors/cleanup-pictures-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cleanup-pictures-vendors.yml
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
- group: build
  title: ''
  type: Integrations
  url: https://cleanup.pictures/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://cleanup.pictures/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cleanup.pictures/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cleanup.pictures/privacy
coverage:
  checked: '2026-12-19'
  detail: Documentation pages exist but no OpenAPI or other machine-readable contract was found.
  evidence:
  - status: 200
    url: https://clipdrop.co/apis/docs/cleanup
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-08'
description: Cleanup.pictures offers an AI-driven image editing service that removes unwanted objects, people, text, watermarks, and defects from photos. Users can upload an image and optionally a mask, then the platform performs inpainting to produce a clean result. The service is accessible via a public REST API hosted on the ClipDrop (Jasper.ai) platform at https://clipdrop-api.co/cleanup/v1, where each successful call consumes one credit. It supports both free and freemium plans, providing developers with a simple endpoint for integrating high‑quality background removal and object erasure into applications such as e‑commerce, real‑estate listings, and creative workflows.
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


  Cleanup.pictures'' developer surface includes engineering blog, authentication, documentation, and 17 more developer resources.'
plans:
- name: Cleanup.pictures Plans Pricing
  plan_count: 3
  slug: cleanup-pictures-plans-pricing
random_paper: 28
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
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.98
  coverage:
    artifact_dirs: 26
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 58.0
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 39.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
