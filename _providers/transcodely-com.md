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
  band: agent-aware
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Transcoding API provides endpoints for video encoding, captioning, AI tools, and DRM management.
  name: Transcoding API
  slug: transcoding-api
- baseURL: https://api.transcodely.com
  baseurl_source: declared
  description: Transcodely API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: Transcodely API
  slug: transcodely-com-api
artifact_total: 13
asyncapis:
- description: ''
  name: Transcodely Com Webhooks
  slug: transcodely-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/transcodely-com/capabilities/transcodely-com-capability-edges.yml
  title: Transcodely Business Capability Map
  type: CapabilityMap
  url: capabilities/transcodely-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/transcodely-com/rules/transcodely-com-rules.yml
  title: ''
  type: Spectral
  url: rules/transcodely-com-rules.yml
- group: design
  href: https://artifacts.apis.io/transcodely-com/json-ld/transcodely-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/transcodely-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/transcodely-com/vocabulary/transcodely-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/transcodely-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/transcodely-com/asyncapi/transcodely-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/transcodely-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/transcodely-com/data-model/transcodely-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/transcodely-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/transcodely-com/changelog/transcodely-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/transcodely-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/transcodely-com/conventions/transcodely-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/transcodely-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/transcodely-com/authentication/transcodely-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/transcodely-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/transcodely-com/lifecycle/transcodely-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/transcodely-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/transcodely-com/conformance/transcodely-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/transcodely-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/transcodely-com/llms/transcodely-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transcodely-com-llms.txt
- group: other
  href: https://artifacts.apis.io/transcodely-com/hosts/transcodely-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/transcodely-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/transcodely-com/vendors/transcodely-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/transcodely-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/transcodely
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.transcodely.com/docs/resources/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://www.transcodely.com/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.transcodely.com/docs/getting-started/quickstart
- group: auth
  href: https://artifacts.apis.io/transcodely-com/security/transcodely-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transcodely-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://transcodely.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.transcodely.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.transcodely.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.transcodely.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.transcodely.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.transcodely.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://www.transcodely.com/status
- group: operate
  title: ''
  type: Support
  url: https://www.transcodely.com/contact
coverage:
  checked: '2026-11-27'
  detail: Docs are served as a JavaScript SPA with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.transcodely.com/docs/api-reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: Transcodely is a developer video platform offering a transcoding API that encodes video into HLS, DASH, and MP4 formats, storing output in your own storage. It provides captioning, AI tools, and DRM support, with a free tier for testing and pay‑per‑output‑minute pricing. The service targets developers needing scalable video infrastructure without managing their own encoding pipelines.
image: https://www.transcodely.com/images/og-default.png
json_schemas:
- name: PostTranscodelyV1AppserviceGetpricingResponse
  property_count: 3
  slug: transcodely-com-post-transcodely-v1-appservice-getpricing-response
- name: PostTranscodelyV1AppserviceGetspendResponse
  property_count: 7
  slug: transcodely-com-post-transcodely-v1-appservice-getspend-response
- name: PostTranscodelyV1AppserviceListRequest
  property_count: 3
  slug: transcodely-com-post-transcodely-v1-appservice-list-request
- name: PostTranscodelyV1AppserviceListResponse
  property_count: 2
  slug: transcodely-com-post-transcodely-v1-appservice-list-response
- name: PostTranscodelyV1AppserviceUpdateRequest
  property_count: 5
  slug: transcodely-com-post-transcodely-v1-appservice-update-request
- name: PostTranscodelyV1JobserviceListResponse
  property_count: 2
  slug: transcodely-com-post-transcodely-v1-jobservice-list-response
jsonld:
- class_count: 30
  name: Transcodely Com Context
  property_count: 25
  slug: transcodely-com-context
layout: provider
modified: '2026-11-26'
name: Transcodely
nav: Providers
network: true
overview: 'Transcodely is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Video, Transcoding, Developer Tools, and Cloud.


  The Transcodely catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Transcodely''s developer surface includes changelog, authentication, API reference, getting-started guide, documentation, pricing, engineering blog, and 20 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Transcodely API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: transcodely-com-rules
score:
  band: thin
  composite: 36.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 36.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.94
  coverage:
    artifact_dirs: 24
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 46.5
    discoverability: 55.4
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Transcodely Authentication
  slug: transcodely-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Transcodely Domain Security
  slug: transcodely-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: transcodely-com
tags:
- Video
- Transcoding
- Developer Tools
- Cloud
website: https://transcodely.com/
---
