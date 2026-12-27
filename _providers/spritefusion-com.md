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
    error_semantics: documented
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
  score: 37.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'spritefusion-com API as documented publicly: 19 operations. Contract generated from the documentation by API Evangelist (2026-10-31); not the provider''s own document.'
  name: spritefusion-com API
  slug: spritefusion-com-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/spritefusion-com/rules/spritefusion-com-rules.yml
  title: ''
  type: Spectral
  url: rules/spritefusion-com-rules.yml
- group: design
  href: https://artifacts.apis.io/spritefusion-com/json-ld/spritefusion-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spritefusion-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/spritefusion-com/vocabulary/spritefusion-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spritefusion-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/spritefusion-com/data-model/spritefusion-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spritefusion-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/spritefusion-com/components/spritefusion-com-components.yml
  title: ''
  type: Components
  url: components/spritefusion-com-components.yml
- group: auth
  href: https://artifacts.apis.io/spritefusion-com/authentication/spritefusion-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spritefusion-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/spritefusion-com/errors/spritefusion-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spritefusion-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spritefusion-com/conformance/spritefusion-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spritefusion-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/spritefusion-com/llms/spritefusion-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spritefusion-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/spritefusion-com/well-known/spritefusion-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spritefusion-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/spritefusion-com/hosts/spritefusion-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spritefusion-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/spritefusion-com/vendors/spritefusion-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spritefusion-com-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://www.spritefusion.com/docs/pixel-art-generator/api/api-reference
- group: auth
  href: https://artifacts.apis.io/spritefusion-com/security/spritefusion-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spritefusion-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spritefusion.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.spritefusion.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.spritefusion.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.spritefusion.com/docs/pixel-art-generator/quick-start
- group: company
  title: ''
  type: Blog
  url: https://www.spritefusion.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spritefusion.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spritefusion.com/
- group: commercial
  href: https://artifacts.apis.io/spritefusion-com/terms/spritefusion-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spritefusion-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spritefusion-com/eligibility/spritefusion-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spritefusion-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/spritefusion-com/ai-preferences/spritefusion-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/spritefusion-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/spritefusion-com/data-license/spritefusion-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spritefusion-com-data-license.yml
coverage:
  checked: '2026-10-31'
  detail: Documentation provides API reference but no machine‑readable OpenAPI, GraphQL, AsyncAPI, or other contract.
  evidence:
  - status: 200
    url: https://www.spritefusion.com/docs/pixel-art-generator/api/api-reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: Sprite Fusion is an online tool that lets game developers create tilemaps, generate pixel art sprites, and animate them for 2D games. It offers a web‑based editor with real‑time preview, supports exporting maps up to 4.5 MB, and provides both free forever usage and paid desktop editions. The platform is used by universities, studios, and indie creators, and requires no login to start creating.
image: https://www.spritefusion.com/images/logoWhite.svg
json_schemas:
- name: GetApiV1TagsResponse
  property_count: 1
  slug: spritefusion-com-get-api-v1-tags-response
- name: GetApiV1VfxLibraryIceResponse
  property_count: 5
  slug: spritefusion-com-get-api-v1-vfx-library-ice-response
- name: PatchApiV1AssetsAssetResponse
  property_count: 1
  slug: spritefusion-com-patch-api-v1-assets-asset-response
- name: PostApiV1GenerateRequest
  property_count: 3
  slug: spritefusion-com-post-api-v1-generate-request
- name: PostApiV1NormalMapsRequest
  property_count: 1
  slug: spritefusion-com-post-api-v1-normal-maps-request
- name: PostApiV1NormalMapsResponse
  property_count: 4
  slug: spritefusion-com-post-api-v1-normal-maps-response
jsonld:
- class_count: 11
  name: Spritefusion Com Context
  property_count: 13
  slug: spritefusion-com-context
layout: provider
modified: '2026-10-31'
name: spritefusion-com
nav: Providers
network: true
overview: 'spritefusion-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Game Development, Pixel Art, Tilemap Editor, 2D Games, and Open Source.


  The spritefusion-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  spritefusion-com''s developer surface includes authentication, API reference, documentation, getting-started guide, engineering blog, and 20 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: spritefusion-com API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: spritefusion-com-rules
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 31.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.57
  coverage:
    artifact_dirs: 29
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 51.2
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.6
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
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spritefusion-com/spritefusion-com-2026-11-03T143657.png
security:
- kind: authentication
  name: spritefusion-com Authentication
  slug: spritefusion-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: spritefusion-com Domain Security
  slug: spritefusion-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: spritefusion-com
tags:
- Game Development
- Pixel Art
- Tilemap Editor
- 2D Games
- Open Source
website: https://spritefusion.com/
---
