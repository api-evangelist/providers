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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Pexels Agentic Access
  operation_count: 9
  slug: pexels-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- baseURL: https://api.pexels.com/v1
  baseurl_source: declared
  description: Browse featured and user-owned collections.
  name: Pexels Collections API
  phrasing_intents:
  - id: getFeaturedCollections
    intent: List curated public collections
    question: What are the most popular curated collections on Pexels?
  - id: getMyCollections
    intent: List my collections
    question: Which collections have I saved?
  - id: getCollectionMedia
    intent: List photos and videos in a collection
    question: What photos and videos are in a particular collection?
  phrasing_ops: 3
  slug: pexels-collections-api
- baseURL: https://api.pexels.com/v1
  baseurl_source: declared
  description: Search, browse, and retrieve photos.
  name: Pexels Photos API
  phrasing_intents:
  - id: searchPhotos
    intent: Search the Pexels photo library
    question: How do I find photos of a given keyword?
  - id: getCuratedPhotos
    intent: Get Pexels curated photos
    question: What photos are curated by Pexels right now?
  - id: getPhoto
    intent: Get a single photo
    question: How do I fetch one photo by its ID?
  phrasing_ops: 3
  slug: pexels-photos-api
- baseURL: https://api.pexels.com/v1
  baseurl_source: declared
  description: Search, browse, and retrieve videos.
  name: Pexels Videos API
  phrasing_intents:
  - id: searchVideos
    intent: Search the video library
    question: How do I find trending videos on Pexels?
  - id: getPopularVideos
    intent: List trending videos
    question: What videos are trending today?
  - id: getVideo
    intent: Get a video by ID
    question: How do I fetch one video by its ID?
  phrasing_ops: 3
  slug: pexels-videos-api
artifact_total: 14
collections:
- collection_type: open
  name: Pexels Collections API
  slug: open-pexels-collections-api
- collection_type: open
  name: Pexels Collections Photos API
  slug: open-pexels-photos-api
- collection_type: open
  name: Pexels Collections Videos API
  slug: open-pexels-videos-api
- collection_type: open
  name: Pexels API
  slug: open-pexels
common:
- group: design
  href: https://artifacts.apis.io/pexels/rules/pexels-rules.yml
  title: ''
  type: Spectral
  url: rules/pexels-rules.yml
- group: design
  href: https://artifacts.apis.io/pexels/vocabulary/pexels-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pexels-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pexels/conformance/pexels-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pexels-conformance.yml
- group: other
  href: https://artifacts.apis.io/pexels/overlays/pexels-collections-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pexels-collections-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/pexels/hosts/pexels-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pexels-hosts.yml
- group: build
  href: https://artifacts.apis.io/pexels/integrations/pexels-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/pexels-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pexels/vendors/pexels-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pexels-vendors.yml
- group: build
  href: https://artifacts.apis.io/pexels/packages/pexels-packages.yml
  title: ''
  type: SDKs
  url: packages/pexels-packages.yml
- group: build
  href: https://artifacts.apis.io/pexels/packages/pexels-packages.yml
  title: ''
  type: Packages
  url: packages/pexels-packages.yml
- group: other
  href: https://artifacts.apis.io/pexels/capabilities/pexels-capability-edges.yml
  title: Pexels Business Capability Map
  type: CapabilityMap
  url: capabilities/pexels-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/pexels/plans/pexels-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pexels-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pexels/rate-limits/pexels-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pexels-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pexels/finops/pexels-finops.yml
  title: ''
  type: FinOps
  url: finops/pexels-finops.yml
- group: agent
  href: https://artifacts.apis.io/pexels/agentic-access/pexels-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pexels-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pexels/security/pexels-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pexels-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pexels/authentication/pexels-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pexels-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pexels
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pexels
- group: start
  title: ''
  type: Portal
  url: https://www.pexels.com/api/
- group: docs
  title: ''
  type: Documentation
  url: https://www.pexels.com/api/documentation/
- group: start
  title: ''
  type: Signup
  url: https://www.pexels.com/api/
- group: company
  title: ''
  type: Website
  url: https://www.pexels.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pexels.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pexels.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/pexels/terms/pexels-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pexels-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pexels/privacy/pexels-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pexels-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pexels/eligibility/pexels-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pexels-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pexels/ai-preferences/pexels-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pexels-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pexels/data-license/pexels-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pexels-data-license.yml
created: '2026-03-16'
description: Give your users access to the entire Pexels photo and video library without leaving your app or website. The Pexels API is free and seamlessly integrates with just a few lines of code.
finops:
- has_sources: false
  method: generated
  name: Pexels Finops
  primary_unit: request
  service_category: API
  slug: pexels-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pexels.png
layout: provider
modified: '2026-05-19'
name: Pexels
nav: Providers
network: true
overview: 'Pexels publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Collections API, Photos API, and Videos API. Tagged areas include Photos, Stock Media, and Video.


  The Pexels catalog on APIs.io includes 1 Spectral governance ruleset.


  Pexels'' developer surface includes authentication, developer portal, documentation, signup flow, and 25 more developer resources.'
plans:
- name: Pexels Plans Pricing
  plan_count: 3
  slug: pexels-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: Pexels Rate Limits
  slug: pexels-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Pexels API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: pexels-rules
score:
  band: developing
  composite: 43.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 42.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.08
  coverage:
    artifact_dirs: 30
    catalog_earned: 38.8
    catalog_earned_first_party: 0.0
    catalog_gap: 76.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 55.3
    developer_ergonomics: 48.8
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 43.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/pexels/pexels-2026-06-20T191627.png
security:
- kind: authentication
  name: Pexels Authentication
  slug: pexels-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Pexels Domain Security
  slug: pexels-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pexels
tags:
- Photos
- Stock Media
- Video
website: https://www.pexels.com/
---
