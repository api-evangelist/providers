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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    pagination_ratio: partial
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
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Shutterstock Agentic Access
  operation_count: 95
  slug: shutterstock-agentic-access
  summary_line: 95 operations · 27 acting
api_count: 1
apis:
- baseURL: https://api.shutterstock.com
  baseurl_source: declared
  description: The audio API from Shutterstock — 11 operation(s) for audio.
  name: Shutterstock Audio API
  slug: shutterstock-audio-api
- baseURL: https://api.shutterstock.com
  baseurl_source: declared
  description: The computer_vision API from Shutterstock — 5 operation(s) for computer_vision.
  name: Shutterstock Computer Vision API
  slug: shutterstock-computer-vision-api
- baseURL: https://api.shutterstock.com
  baseurl_source: declared
  description: The contributors API from Shutterstock — 5 operation(s) for contributors.
  name: Shutterstock Contributors API
  slug: shutterstock-contributors-api
- baseURL: https://api.shutterstock.com
  baseurl_source: declared
  description: The editorial_images API from Shutterstock — 15 operation(s) for editorial_images.
  name: Shutterstock Editorial Images API
  slug: shutterstock-editorial-images-api
- baseURL: https://api.shutterstock.com
  baseurl_source: declared
  description: The editorial_video API from Shutterstock — 4 operation(s) for editorial_video.
  name: Shutterstock Editorial Video API
  slug: shutterstock-editorial-video-api
- baseURL: https://api.shutterstock.com
  baseurl_source: declared
  description: The images API from Shutterstock — 16 operation(s) for images.
  name: Shutterstock Images API
  slug: shutterstock-images-api
- baseURL: https://api.shutterstock.com
  baseurl_source: declared
  conformant_ops: 2
  description: The test API from Shutterstock — 2 operation(s) for test.
  name: Shutterstock Test API
  slug: shutterstock-test-api
- baseURL: https://api.shutterstock.com
  baseurl_source: declared
  description: The users API from Shutterstock — 3 operation(s) for users.
  name: Shutterstock Users API
  slug: shutterstock-users-api
- baseURL: https://api.shutterstock.com
  baseurl_source: declared
  description: The videos API from Shutterstock — 12 operation(s) for videos.
  name: Shutterstock Videos API
  slug: shutterstock-videos-api
- baseURL: https://api.shutterstock.com
  baseurl_source: declared
  description: The oauth API from Shutterstock — 2 operation(s) for oauth.
  name: Shutterstock OAUTH API
  slug: shutterstock-oauth-api
artifact_total: 37
collections:
- collection_type: open
  name: Shutterstock API Reference audio API
  slug: open-shutterstock-audio-api
- collection_type: open
  name: Shutterstock API Reference audio computer_vision API
  slug: open-shutterstock-computer-vision-api
- collection_type: open
  name: Shutterstock API Reference audio contributors API
  slug: open-shutterstock-contributors-api
- collection_type: open
  name: Shutterstock API Reference audio editorial_images API
  slug: open-shutterstock-editorial-images-api
- collection_type: open
  name: Shutterstock API Reference audio editorial_video API
  slug: open-shutterstock-editorial-video-api
- collection_type: open
  name: Shutterstock API Reference audio images API
  slug: open-shutterstock-images-api
- collection_type: open
  name: Shutterstock API Reference audio oauth API
  slug: open-shutterstock-oauth-api
- collection_type: open
  name: Shutterstock API Reference audio test API
  slug: open-shutterstock-test-api
- collection_type: open
  name: Shutterstock API Reference audio users API
  slug: open-shutterstock-users-api
- collection_type: open
  name: Shutterstock API Reference audio videos API
  slug: open-shutterstock-videos-api
- collection_type: open
  name: Shutterstock API Reference
  slug: open-shutterstock
common:
- group: commercial
  href: https://artifacts.apis.io/shutterstock/plans/shutterstock-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shutterstock-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shutterstock/rate-limits/shutterstock-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shutterstock-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shutterstock/finops/shutterstock-finops.yml
  title: ''
  type: FinOps
  url: finops/shutterstock-finops.yml
- group: company
  title: ''
  type: Website
  url: https://shutterstock.com
- group: other
  href: https://artifacts.apis.io/shutterstock/capabilities/shutterstock-capability-edges.yml
  title: Shutterstock Business Capability Map
  type: CapabilityMap
  url: capabilities/shutterstock-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/shutterstock/agentic-access/shutterstock-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shutterstock-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/shutterstock/security/shutterstock-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/shutterstock-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/shutterstock/security/shutterstock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shutterstock-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/shutterstock/authentication/shutterstock-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shutterstock-authentication.yml
- group: auth
  href: https://artifacts.apis.io/shutterstock/scopes/shutterstock-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/shutterstock-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shutterstock
created: '2026-05-02'
description: Shutterstock is a leading global technology company providing high-quality images, videos, audio tracks, sound effects, and editorial content to businesses, individuals, and organizations worldwide. With a library of over 350 million assets, Shutterstock offers royalty-free creative content for marketing campaigns, website designs, social media, and more. The Shutterstock API provides programmatic access to search, browse, license, and download media assets, manage collections, access computer vision features, and handle OAuth 2.0 authentication. It also includes contributor profile management and user account operations.
examples:
- key_count: 4
  name: Shutterstock License Image Example
  slug: shutterstock-license-image-example
- key_count: 4
  name: Shutterstock Search Images Example
  slug: shutterstock-search-images-example
finops:
- has_sources: false
  method: generated
  name: Shutterstock Finops
  primary_unit: request
  service_category: API
  slug: shutterstock-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shutterstock.png
json_schemas:
- name: Shutterstock Image
  property_count: 13
  slug: shutterstock-image
- name: Shutterstock Video
  property_count: 15
  slug: shutterstock-video
json_structures:
- name: Shutterstock Image Structure
  property_count: 0
  slug: shutterstock-image-structure
jsonld:
- class_count: 14
  name: Shutterstock Context
  property_count: 20
  slug: shutterstock-context
layout: provider
modified: '2026-09-16'
name: Shutterstock
nav: Providers
network: true
overview: 'Shutterstock publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Audio API, Computer Vision API, Contributors API, and 7 more. Tagged areas include Image, Media, Photos, Stock Images, and Video.


  The Shutterstock catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Shutterstock''s developer surface includes authentication and 10 more developer resources.'
plans:
- name: Shutterstock Plans Pricing
  plan_count: 3
  slug: shutterstock-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 5
  name: Shutterstock Rate Limits
  slug: shutterstock-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Shutterstock — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: shutterstock-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Shutterstock API Rules
  rule_count: 10
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 3
  slug: shutterstock-rules
scopes:
- name: Shutterstock Scopes
  scope_count: 6
  slug: shutterstock-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.97
  coverage:
    artifact_dirs: 25
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 75.1
    developer_ergonomics: 46.5
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 44.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shutterstock/shutterstock-2026-06-20T193851.png
security:
- kind: authentication
  name: Shutterstock Authentication
  slug: shutterstock-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Shutterstock Domain Security
  slug: shutterstock-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Shutterstock Vulnerability Disclosure
  slug: shutterstock-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: shutterstock
tags:
- Image
- Media
- Photos
- Stock Images
- Video
- Audio
- Licensing
- Creative Content
website: https://shutterstock.com
---
