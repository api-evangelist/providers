---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://imagedetector.online/v1
  baseurl_source: declared
  description: Analyze an image and report whether it is AI-generated.
  name: AnyImageDetector Detection API
  slug: anyimagedetector-detection-api
artifact_total: 9
collections:
- collection_type: open
  name: AI Image Detector API
  slug: open-anyimagedetector-ai-image-detector
common:
- group: company
  title: ''
  type: Website
  url: https://www.imagedetector.online/
- group: agent
  href: https://artifacts.apis.io/anyimagedetector/mcp/anyimagedetector-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/anyimagedetector-mcp.yml
- group: auth
  href: https://artifacts.apis.io/anyimagedetector/security/anyimagedetector-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anyimagedetector-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://imagedetector.online/api
- group: docs
  title: ''
  type: Documentation
  url: https://imagedetector.online/docs
- group: docs
  title: ''
  type: APIReference
  url: https://imagedetector.online/docs
- group: operate
  title: ''
  type: Support
  url: mailto:support@imagedetector.online
- group: company
  title: ''
  type: Blog
  url: https://imagedetector.online/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://imagedetector.online/pricing
- group: start
  title: ''
  type: SignUp
  url: https://imagedetector.online/sign-up
- group: start
  title: ''
  type: Login
  url: https://imagedetector.online/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imagedetector.online/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imagedetector.online/privacy-policy
- group: other
  title: ''
  type: Methodology
  url: https://imagedetector.online/methodology
- group: other
  title: ''
  type: Limitations
  url: https://imagedetector.online/accuracy-and-limitations
- group: company
  title: ''
  type: About
  url: https://imagedetector.online/about
- group: agent
  href: https://artifacts.apis.io/anyimagedetector/llms/anyimagedetector-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anyimagedetector-llms.txt
- group: auth
  href: https://artifacts.apis.io/anyimagedetector/authentication/anyimagedetector-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anyimagedetector-authentication.yml
- group: design
  href: https://artifacts.apis.io/anyimagedetector/errors/anyimagedetector-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/anyimagedetector-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/anyimagedetector/rate-limits/anyimagedetector-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/anyimagedetector-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/anyimagedetector/plans/anyimagedetector-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anyimagedetector-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/anyimagedetector/conventions/anyimagedetector-conventions.yml
  title: ''
  type: Conventions
  url: conventions/anyimagedetector-conventions.yml
- group: design
  href: https://artifacts.apis.io/anyimagedetector/lifecycle/anyimagedetector-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/anyimagedetector-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/anyimagedetector/conformance/anyimagedetector-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anyimagedetector-conformance.yml
- group: design
  href: https://artifacts.apis.io/anyimagedetector/data-model/anyimagedetector-data-model.yml
  title: ''
  type: DataModel
  url: data-model/anyimagedetector-data-model.yml
- group: agent
  href: https://artifacts.apis.io/anyimagedetector/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/anyimagedetector/terms/anyimagedetector-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anyimagedetector-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anyimagedetector/privacy/anyimagedetector-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anyimagedetector-privacy-policy.yml
created: '2026-08-11'
description: AnyImageDetector (imagedetector.online) is a single-purpose AI-image-detection service for individuals, trust-and-safety reviewers, journalists and developers. Its AI Image Detector API exposes one REST endpoint, POST /v1/image/detect, that accepts a JPG/PNG/WebP file up to 8 MB or a public image URL and returns a verdict (likely_ai, likely_human or uncertain), an ai_score from 0 to 1, a confidence label, and a source_breakdown array reserved for future per-generator scores. The provider publishes the exact score bands that map ai_score to verdict and confidence, and deliberately declines to publish a single accuracy percentage, stating that one number would hide differences between generators, image styles, resolutions and editing conditions. Authentication is a static sk_ API key sent as a Bearer token or an x-api-key header; API access requires a paid plan and each successful detection consumes one credit from the same balance as the web tool. Requests are limited to one
  per second per key, with Retry-After returned on 429.
finops:
- has_sources: true
  method: derived
  name: AnyImageDetector Finops
  primary_unit: ''
  service_category: ''
  slug: anyimagedetector-finops
  template: true
image: https://imagedetector.online/og-image.png
layout: provider
modified: '2026-08-11'
name: AnyImageDetector
nav: Providers
network: true
overview: 'AnyImageDetector publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Detection API. Tagged areas include AI image detection, Image Analysis, Computer Vision, Content Moderation, and Trust and Safety.


  The AnyImageDetector catalog on APIs.io includes 1 Spectral governance ruleset.


  AnyImageDetector''s developer surface includes documentation, API reference, support, engineering blog, pricing, signup flow, authentication, and 21 more developer resources.'
plans:
- name: AnyImageDetector Plans Pricing
  plan_count: 5
  slug: anyimagedetector-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: AnyImageDetector Rate Limits
  slug: anyimagedetector-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: AnyImageDetector API Rules
  rule_count: 67
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 1
  slug: anyimagedetector-rules
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 17.9
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.64
  coverage:
    artifact_dirs: 30
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 18.2
    contract_quality: 16.9
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 38.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/anyimagedetector/anyimagedetector-2026-08-17T080553.png
security:
- kind: authentication
  name: AnyImageDetector Authentication
  slug: anyimagedetector-authentication
  summary_line: http-bearer/apiKey · 2 schemes
- kind: domain-security
  name: AnyImageDetector Domain Security
  slug: anyimagedetector-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: anyimagedetector-detect-ai-image
  slug: anyimagedetector-detect-ai-image
  url: https://artifacts.apis.io/anyimagedetector/skills/anyimagedetector-detect-ai-image.md
slug: anyimagedetector
tags:
- AI image detection
- Image Analysis
- Computer Vision
- Content Moderation
- Trust and Safety
- Fact Checking
- media verification
- Developer Tools
- Synthetic Media
- Fraud Prevention
website: https://www.imagedetector.online/
---
