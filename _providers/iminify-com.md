---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for image compression and optimization
  name: Iminify API
  slug: iminify-api
- description: 'Iminify API as documented publicly: 61 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: Iminify API
  slug: iminify-com-api
artifact_total: 14
asyncapis:
- description: ''
  name: Iminify Com Webhooks
  slug: iminify-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/iminify-com/plans/iminify-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/iminify-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/iminify-com/rules/iminify-com-rules.yml
  title: ''
  type: Spectral
  url: rules/iminify-com-rules.yml
- group: design
  href: https://artifacts.apis.io/iminify-com/json-ld/iminify-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/iminify-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/iminify-com/vocabulary/iminify-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/iminify-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/iminify-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/iminify-com/asyncapi/iminify-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/iminify-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/iminify-com/data-model/iminify-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/iminify-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/iminify-com/authentication/iminify-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/iminify-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/iminify-com/conformance/iminify-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/iminify-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/iminify-com/llms/iminify-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iminify-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/iminify-com/well-known/iminify-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/iminify-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/iminify-com/hosts/iminify-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iminify-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/iminify-com/vendors/iminify-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iminify-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iminify.com/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.iminify.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iminify.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.iminify.com/login
- group: auth
  href: https://artifacts.apis.io/iminify-com/security/iminify-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iminify-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.iminify.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.iminify.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.iminify.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.iminify.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.iminify.com/blog
coverage:
  detail: Documentation pages exist but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://www.iminify.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Iminify provides a free online image compression service that supports JPG, PNG, WebP, and AVIF formats. Users can upload or provide URLs to compress, convert, and resize images up to 16 MB without creating an account. The platform offers a smart mode that automatically selects optimal quality, a lossless option, and API access for automated workflows. It features free tier limits of 10 images per day, with higher limits available via free account or paid plans. The service emphasizes privacy, speed, and ease of use for developers and casual users alike.
image: https://www.iminify.com/image/social/image.png
json_schemas:
- name: GetApiV1MonitorsResponse
  property_count: 10
  slug: iminify-com-get-api-v1-monitors-response
- name: PatchApiV1Images9D3C5B8E6F0A4C1E9B7D2A4E8F1C6B35Response
  property_count: 18
  slug: iminify-com-patch-api-v1-images9-d3-c5-b8-e6-f0-a4-c1-e9-b7-d2-a4-e8-f1-c6-b35-response
- name: PostApiV1GroupsResponse
  property_count: 1
  slug: iminify-com-post-api-v1-groups-response
- name: PostApiV1ImagesIdRecompressRequest
  property_count: 9
  slug: iminify-com-post-api-v1-images-id-recompress-request
- name: PostCrawlsRequest
  property_count: 10
  slug: iminify-com-post-crawls-request
- name: PostCrawlsResponse
  property_count: 10
  slug: iminify-com-post-crawls-response
jsonld:
- class_count: 59
  name: Iminify Com Context
  property_count: 69
  slug: iminify-com-context
layout: provider
modified: '2026-11-12'
name: Iminify
nav: Providers
network: true
overview: 'Iminify is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Image Compression, Free, Online Tool, and Formats.


  The Iminify catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Iminify''s developer surface includes authentication, documentation, API reference, pricing, engineering blog, and 18 more developer resources.'
plans:
- name: Iminify Plans Pricing
  plan_count: 5
  slug: iminify-com-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Iminify API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: iminify-com-rules
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 39.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.4
  coverage:
    artifact_dirs: 24
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 35.7
    developer_ergonomics: 36.5
    discoverability: 55.4
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iminify-com/iminify-com-2026-12-08T220125.png
security:
- kind: authentication
  name: Iminify Authentication
  slug: iminify-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Iminify Domain Security
  slug: iminify-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: iminify-com
tags:
- Image Compression
- Free
- Online Tool
- Formats
website: https://www.iminify.com/
---
