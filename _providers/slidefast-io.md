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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public API for SlideFast providing usage stats and profile information.
  name: SlideFast API
  slug: slidefast-api
- description: 'SlideFast API as documented publicly: 46 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: SlideFast API
  slug: slidefast-io-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/slidefast-io/rules/slidefast-io-rules.yml
  title: ''
  type: Spectral
  url: rules/slidefast-io-rules.yml
- group: design
  href: https://artifacts.apis.io/slidefast-io/json-ld/slidefast-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/slidefast-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/slidefast-io/vocabulary/slidefast-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/slidefast-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/slidefast-io/data-model/slidefast-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/slidefast-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/slidefast-io/authentication/slidefast-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/slidefast-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/slidefast-io/conformance/slidefast-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/slidefast-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/slidefast-io/llms/slidefast-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slidefast-io-llms.txt
- group: other
  href: https://artifacts.apis.io/slidefast-io/hosts/slidefast-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/slidefast-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/slidefast-io/vendors/slidefast-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/slidefast-io-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://slidefast.io/docs/api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://slidefast.io/docs/quickstart/authentication
- group: auth
  href: https://artifacts.apis.io/slidefast-io/security/slidefast-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slidefast-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://slidefast.io/
- group: docs
  title: ''
  type: Documentation
  url: https://slidefast.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://slidefast.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://slidefast.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://slidefast.io/terms
- group: company
  title: ''
  type: Blog
  url: https://slidefast.io/blog
created: '2026-11-24'
description: SlideFast provides AI‑assisted creation, design, scheduling and publishing of TikTok carousel posts. Users input a brief, and the platform generates themed carousel slides, formats them for TikTok, Instagram and LinkedIn, and can auto‑publish. It supports integration with Claude and ChatGPT, offers a 7‑day free trial, and targets creators running niche accounts to automate content production and growth.
image: https://slidefast.io/og-image.png
json_schemas:
- name: GetApiV1PublicBrandKitResponse
  property_count: 9
  slug: slidefast-io-get-api-v1-public-brand-kit-response
- name: GetApiV1PublicPresentationsIdResponse
  property_count: 9
  slug: slidefast-io-get-api-v1-public-presentations-id-response
- name: PatchApiV1PublicPresentationsIdResponse
  property_count: 9
  slug: slidefast-io-patch-api-v1-public-presentations-id-response
- name: PostApiV1PublicLibraryImagesResponse
  property_count: 9
  slug: slidefast-io-post-api-v1-public-library-images-response
- name: PostApiV1PublicPresentationsIdChatRequest
  property_count: 11
  slug: slidefast-io-post-api-v1-public-presentations-id-chat-request
- name: PostApiV1PublicPresentationsIdDuplicateResponse
  property_count: 9
  slug: slidefast-io-post-api-v1-public-presentations-id-duplicate-response
jsonld:
- class_count: 53
  name: Slidefast Io Context
  property_count: 88
  slug: slidefast-io-context
layout: provider
modified: '2026-11-24'
name: SlideFast
nav: Providers
network: true
overview: 'SlideFast is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Marketing, TikTok, and Automation.


  The SlideFast catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SlideFast''s developer surface includes authentication, API reference, getting-started guide, documentation, pricing, engineering blog, and 12 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: SlideFast API Rules
  rule_count: 44
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 5
  slug: slidefast-io-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 29.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.44
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 41.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SlideFast Authentication
  slug: slidefast-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SlideFast Domain Security
  slug: slidefast-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: slidefast-io
tags:
- Company
- Artificial Intelligence
- Marketing
- TikTok
- Automation
website: https://slidefast.io/
---
