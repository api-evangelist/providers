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
    openapi_examples: false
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
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Camtasia Agentic Access
  operation_count: 38
  slug: camtasia-agentic-access
  summary_line: 38 operations · 15 acting
api_count: 2
apis:
- description: 'Public oEmbed API for TechSmith Screencast (app.screencast.com), the cloud destination where Camtasia videos and images are shared. The oEmbed endpoint returns embed HTML, thumbnail, and metadata for '
  name: TechSmith Screencast oEmbed API
  slug: screencast-oembed-api
- baseURL: https://api.techsmith.com/camtasia/v1
  baseurl_source: declared
  description: Browse and manage media assets
  name: Camtasia Assets API
  slug: camtasia-assets-api
- baseURL: https://api.techsmith.com/camtasia/v1
  baseurl_source: declared
  description: Browse asset categories
  name: Camtasia Categories API
  slug: camtasia-categories-api
- baseURL: https://api.techsmith.com/camtasia/v1
  baseurl_source: declared
  description: Download asset files
  name: Camtasia Downloads API
  slug: camtasia-downloads-api
- baseURL: https://api.techsmith.com/camtasia/v1
  baseurl_source: declared
  description: Manage asset libraries and collections
  name: Camtasia Libraries API
  slug: camtasia-libraries-api
- baseURL: https://api.techsmith.com/camtasia/v1
  baseurl_source: declared
  description: Manage media items on project tracks
  name: Camtasia Media API
  slug: camtasia-media-api
- baseURL: https://api.techsmith.com/camtasia/v1
  baseurl_source: declared
  description: Produce and export finished videos
  name: Camtasia Productions API
  slug: camtasia-productions-api
- baseURL: https://api.techsmith.com/camtasia/v1
  baseurl_source: declared
  description: Create and manage Camtasia projects
  name: Camtasia Projects API
  slug: camtasia-projects-api
- baseURL: https://api.techsmith.com/camtasia/v1
  baseurl_source: declared
  description: Manage screen recordings
  name: Camtasia Recordings API
  slug: camtasia-recordings-api
- baseURL: https://api.techsmith.com/camtasia/v1
  baseurl_source: declared
  description: Manage video project templates
  name: Camtasia Templates API
  slug: camtasia-templates-api
- baseURL: https://api.techsmith.com/camtasia/v1
  baseurl_source: declared
  description: Manage timeline tracks within a project
  name: Camtasia Tracks API
  slug: camtasia-tracks-api
artifact_total: 34
collections:
- collection_type: open
  name: Camtasia Asset Library API
  slug: open-camtasia-asset-library
- collection_type: open
  name: Camtasia Asset Library Assets API
  slug: open-camtasia-assets-api
- collection_type: open
  name: Camtasia Asset Library Assets Categories API
  slug: open-camtasia-categories-api
- collection_type: open
  name: Camtasia Asset Library Assets Downloads API
  slug: open-camtasia-downloads-api
- collection_type: open
  name: Camtasia Asset Library Assets Libraries API
  slug: open-camtasia-libraries-api
- collection_type: open
  name: Camtasia Asset Library Assets Media API
  slug: open-camtasia-media-api
- collection_type: open
  name: Camtasia Asset Library Assets Productions API
  slug: open-camtasia-productions-api
- collection_type: open
  name: Camtasia Project Management API
  slug: open-camtasia-project-management
- collection_type: open
  name: Camtasia Asset Library Assets Projects API
  slug: open-camtasia-projects-api
- collection_type: open
  name: Camtasia Asset Library Assets Recordings API
  slug: open-camtasia-recordings-api
- collection_type: open
  name: Camtasia Asset Library Assets Templates API
  slug: open-camtasia-templates-api
- collection_type: open
  name: Camtasia Asset Library Assets Tracks API
  slug: open-camtasia-tracks-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/camtasia/overview
- group: commercial
  href: https://artifacts.apis.io/camtasia/plans/camtasia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/camtasia-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/camtasia/rate-limits/camtasia-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/camtasia-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/camtasia/finops/camtasia-finops.yml
  title: ''
  type: FinOps
  url: finops/camtasia-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/TechSmith/screencast-public-api-docs/issues
- group: agent
  href: https://artifacts.apis.io/camtasia/agentic-access/camtasia-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/camtasia-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/camtasia/security/camtasia-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/camtasia-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/camtasia/security/camtasia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/camtasia-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/camtasia/authentication/camtasia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/camtasia-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/techsmith-corporation
- group: company
  title: ''
  type: Website
  url: https://www.techsmith.com/camtasia.html
- group: other
  title: ''
  type: Screencast
  url: https://www.techsmith.com/screencast/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.techsmith.com/learn/camtasia/
- group: company
  title: ''
  type: Blog
  url: https://www.techsmith.com/blog/category/camtasia/
- group: operate
  title: ''
  type: Support
  url: https://support.techsmith.com
- group: other
  title: ''
  type: PublicAPIRepository
  url: https://github.com/TechSmith/screencast-public-api-docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.techsmith.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.techsmith.com/privacy.html
- group: design
  href: https://artifacts.apis.io/camtasia/json-ld/camtasia-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/camtasia-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://www.techsmith.com/integrations/
- group: other
  href: https://artifacts.apis.io/camtasia/privacy/camtasia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/camtasia-privacy-policy.yml
created: '2024-01-15'
description: Camtasia is a screen recording and video editing software by TechSmith that allows users to create professional videos, tutorials, and presentations with built-in editing tools, effects, and media assets. Camtasia itself does not publish a public REST API, but it integrates tightly with TechSmith Screencast for sharing, and TechSmith publishes a public Screencast oEmbed API plus the Camtasia Screen Recorder SDK for embedding recording capabilities into third-party applications.
finops:
- has_sources: false
  method: generated
  name: Camtasia Finops
  primary_unit: request
  service_category: API
  slug: camtasia-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/camtasia.png
json_schemas:
- name: Camtasia Asset
  property_count: 16
  slug: camtasia-asset
- name: Camtasia Project
  property_count: 11
  slug: camtasia-project
jsonld:
- class_count: 0
  name: Camtasia Context
  property_count: 7
  slug: camtasia-context
layout: provider
modified: '2026-07-25'
name: Camtasia
nav: Providers
network: true
overview: 'Camtasia publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Assets API, Categories API, Downloads API, and 8 more. Tagged areas include Screen Recording, Video Editing, Tutorial Creation, E-Learning, and Screencast.


  The Camtasia catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Camtasia''s developer surface includes authentication, getting-started guide, engineering blog, support, and 17 more developer resources.'
plans:
- name: Camtasia Plans Pricing
  plan_count: 3
  slug: camtasia-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 5
  name: Camtasia Rate Limits
  slug: camtasia-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Camtasia — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: camtasia-jsonschema-spectral-rules
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.58
  coverage:
    artifact_dirs: 17
    catalog_earned: 51.3
    catalog_earned_first_party: 0.0
    catalog_gap: 63.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 9.8
    contract_quality: 65.6
    developer_ergonomics: 38.4
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 39.6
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
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/camtasia/camtasia-2026-06-20T173915.png
security:
- kind: authentication
  name: Camtasia Authentication
  slug: camtasia-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Camtasia Domain Security
  slug: camtasia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Camtasia Vulnerability Disclosure
  slug: camtasia-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: camtasia
tags:
- Screen Recording
- Video Editing
- Tutorial Creation
- E-Learning
- Screencast
- oEmbed
- SDK
website: https://www.techsmith.com/camtasia.html
---
