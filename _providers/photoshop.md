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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Adobe Photoshop API for automating image editing workflows, applying Photoshop actions, manipulating layers and smart objects, generating renditions and document manifests, and AI-powered image manipu
  name: Photoshop API
  slug: photoshop-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/photoshop/plans/photoshop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/photoshop-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/photoshop/rate-limits/photoshop-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/photoshop-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/photoshop/finops/photoshop-finops.yml
  title: ''
  type: FinOps
  url: finops/photoshop-finops.yml
- group: auth
  href: https://artifacts.apis.io/photoshop/security/photoshop-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/photoshop-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/photoshop/security/photoshop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/photoshop-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/adobe-creative-cloud
- group: start
  title: ''
  type: Portal
  url: https://developer.adobe.com/firefly-services/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.adobe.com/firefly-services/docs/photoshop/
- group: company
  title: ''
  type: Website
  url: https://www.adobe.com/products/photoshop.html
- group: build
  title: ''
  type: GitHub
  url: https://github.com/AdobeDocs/photoshop-api-docs
created: '2026-03-16'
description: Adobe Photoshop provides API capabilities through Adobe Firefly Services and the Photoshop API, allowing developers to automate photo editing, apply Photoshop actions, manipulate layers and smart objects, generate renditions, and leverage AI-powered image editing at scale.
finops:
- has_sources: false
  method: generated
  name: Photoshop Finops
  primary_unit: request
  service_category: API
  slug: photoshop-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/photoshop.png
layout: provider
modified: '2026-04-28'
name: Photoshop
nav: Providers
network: true
overview: 'Photoshop is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Adobe, Artificial Intelligence, Image Editing, Photoshop, and Firefly Services.


  Photoshop''s developer surface includes developer portal, documentation, GitHub presence, and 7 more developer resources.'
plans:
- name: Photoshop Plans Pricing
  plan_count: 3
  slug: photoshop-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 5
  name: Photoshop Rate Limits
  slug: photoshop-rate-limits
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 21.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.52
  coverage:
    artifact_dirs: 6
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 21.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/photoshop/photoshop-2026-06-20T191653.png
security:
- kind: domain-security
  name: Photoshop Domain Security
  slug: photoshop-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Photoshop Vulnerability Disclosure
  slug: photoshop-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: photoshop
tags:
- Adobe
- Artificial Intelligence
- Image Editing
- Photoshop
- Firefly Services
website: https://www.adobe.com/products/photoshop.html
---
