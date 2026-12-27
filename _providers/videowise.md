---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Authenticate, import products, upload media, and read live shopping analytics.
  name: Product API
  slug: product-api
- baseURL: https://api.videowise.com
  baseurl_source: declared
  description: VideoWise API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: VideoWise API
  slug: videowise-api
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/videowise/rules/videowise-rules.yml
  title: ''
  type: Spectral
  url: rules/videowise-rules.yml
- group: design
  href: https://artifacts.apis.io/videowise/json-ld/videowise-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/videowise-context.jsonld
- group: design
  href: https://artifacts.apis.io/videowise/vocabulary/videowise-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/videowise-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/videowise/data-model/videowise-data-model.yml
  title: ''
  type: DataModel
  url: data-model/videowise-data-model.yml
- group: auth
  href: https://artifacts.apis.io/videowise/authentication/videowise-authentication.yml
  title: ''
  type: Authentication
  url: authentication/videowise-authentication.yml
- group: design
  href: https://artifacts.apis.io/videowise/conformance/videowise-conformance.yml
  title: ''
  type: Conformance
  url: conformance/videowise-conformance.yml
- group: agent
  href: https://artifacts.apis.io/videowise/llms/videowise-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/videowise-llms.txt
- group: other
  href: https://artifacts.apis.io/videowise/a2a/videowise-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/videowise-a2a.yml
- group: agent
  href: https://artifacts.apis.io/videowise/well-known/videowise-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/videowise-well-known.yml
- group: other
  href: https://artifacts.apis.io/videowise/hosts/videowise-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/videowise-hosts.yml
- group: other
  href: https://artifacts.apis.io/videowise/vendors/videowise-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/videowise-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://videowise.com/about-us/terms
- group: operate
  title: ''
  type: Support
  url: https://help.videowise.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://videowise.com/about-us/privacy
- group: company
  title: ''
  type: Blog
  url: https://videowise.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.videowise.com/
- group: auth
  href: https://artifacts.apis.io/videowise/security/videowise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/videowise-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://videowise.com
coverage:
  checked: '2026-12-25'
  detail: Documentation pages are markdown without any OpenAPI, GraphQL, or AsyncAPI specifications.
  evidence:
  - status: 200
    url: https://docs.videowise.com/product-api/overview.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: VideoWise provides a video commerce platform enabling ecommerce brands and retailers to import, organize, clip, and reuse videos and user‑generated content across ads, product pages, social, and campaigns. It offers detailed analytics on engagement, clicks, conversions, revenue, and attribution, along with advanced permissions, multi‑store support, and collaboration tools for enterprise teams. The platform integrates with Shopify, Instagram, TikTok, and other channels, helping businesses drive sales through shoppable video experiences.
image: https://cdn.prod.website-files.com/6906555deb3ff099aa8780aa/69772767599c7cf450dd17c6_final%20website%20main%20cover%20(1).webp
json_schemas:
- name: DeleteExternalProductV1V1IdResponse
  property_count: 1
  slug: videowise-delete-external-product-v1-v1-id-response
- name: GetExternalAnalyticsV1LiveStreamsLsidResponse
  property_count: 7
  slug: videowise-get-external-analytics-v1-live-streams-lsid-response
- name: GetExternalProductV1V1IdResponse
  property_count: 5
  slug: videowise-get-external-product-v1-v1-id-response
jsonld:
- class_count: 3
  name: Videowise Context
  property_count: 12
  slug: videowise-context
layout: provider
modified: '2026-12-25'
name: VideoWise
nav: Providers
network: true
overview: 'VideoWise is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Video Commerce, E-Commerce, Shoppable Video, Analytics, and Enterprise.


  The VideoWise catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  VideoWise''s developer surface includes authentication, support, engineering blog, documentation, and 14 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: VideoWise API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: videowise-rules
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 24.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.28
  coverage:
    artifact_dirs: 18
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: VideoWise Authentication
  slug: videowise-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: VideoWise Domain Security
  slug: videowise-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: videowise
tags:
- Video Commerce
- E-Commerce
- Shoppable Video
- Analytics
- Enterprise
website: https://videowise.com
---
