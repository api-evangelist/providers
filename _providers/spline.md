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
    markdown_negotiation: true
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.4
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Client SDK for embedding and interacting with Spline scenes from JavaScript.
  name: Spline Code API for Web
  slug: code-api-web
- description: iOS client SDK for embedding Spline scenes in SwiftUI apps.
  name: Spline Code API for SwiftUI
  slug: code-api-swiftui
- description: Android client SDK for embedding Spline scenes in Kotlin apps.
  name: Spline Code API for Kotlin
  slug: code-api-kotlin
- description: Real-time API for binding variables and data into live Spline scenes.
  name: Spline Real-time Variables and Data API
  slug: realtime-variables
- description: Webhook events for Spline integrations.
  name: Spline Webhooks
  slug: webhooks
artifact_total: 11
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://spline.design/pricing
- group: auth
  href: https://artifacts.apis.io/spline/security/spline-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/spline-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/spline/security/spline-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/spline-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/spline/security/spline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spline-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/splinetool
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/splinetool
- group: company
  title: ''
  type: Website
  url: https://spline.design/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spline.design/
- group: commercial
  href: https://artifacts.apis.io/spline/plans/spline-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spline-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spline/rate-limits/spline-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spline-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spline/finops/spline-finops.yml
  title: ''
  type: FinOps
  url: finops/spline-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.spline.design/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://blog.spline.design
- group: other
  href: https://artifacts.apis.io/spline/compliance/spline-compliance.yml
  title: ''
  type: Attestations
  url: compliance/spline-compliance.yml
created: '2026-05-08'
description: Spline is a real-time collaborative 3D design tool with AI-driven object generation, web embedding, and animation. Spline does NOT publish a REST API for 3D scene generation as of May 2026; instead it exposes Code APIs (Web, SwiftUI, Kotlin) for embedding scenes, plus a real-time API for variables/data and webhooks for event-driven integrations.
finops:
- has_sources: true
  method: generated
  name: Spline Finops
  primary_unit: ''
  service_category: 3D
  slug: spline-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spline.png
layout: provider
modified: '2026-05-08'
name: Spline
nav: Providers
network: true
overview: 'Spline is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include 3D, Design, Artificial Intelligence, Collaboration, and Web.


  Spline''s developer surface includes pricing, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Spline Plans Pricing
  plan_count: 5
  slug: spline-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 2
  name: Spline Rate Limits
  slug: spline-rate-limits
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.56
      facet: regulatory
      mean: 15.1
      score: 18.8
      weight: 0.15
    base: 21.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.69
  coverage:
    artifact_dirs: 11
    catalog_earned: 54.0
    catalog_earned_first_party: 12.0
    catalog_gap: 61.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 78.6
    operational_transparency: 19.0
  previous_composite: 21.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spline/spline-2026-06-20T194404.png
security:
- kind: domain-security
  name: Spline Domain Security
  slug: spline-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Spline Vulnerability Disclosure
  slug: spline-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Spline Trust Center
  slug: spline-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: spline
tags:
- 3D
- Design
- Artificial Intelligence
- Collaboration
- Web
- SDK
website: https://spline.design/
---
