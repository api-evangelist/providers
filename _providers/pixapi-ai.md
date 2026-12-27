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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 34.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Pixapi provides image and video generation endpoints. Base URL https://api.pixapi.ai/v1.
  name: Pixapi API
  slug: pixapi-api
- baseURL: https://api.pixapi.ai
  baseurl_source: declared
  description: 'pixapi-ai API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-10-30); not the provider''s own document.'
  name: pixapi-ai API
  slug: pixapi-ai-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/pixapi-ai/capabilities/pixapi-ai-capability-edges.yml
  title: pixapi-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/pixapi-ai-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/pixapi-ai/rules/pixapi-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/pixapi-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/pixapi-ai/json-ld/pixapi-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pixapi-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/pixapi-ai/vocabulary/pixapi-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pixapi-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pixapi-ai/data-model/pixapi-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pixapi-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/pixapi-ai/authentication/pixapi-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pixapi-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/pixapi-ai/conformance/pixapi-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pixapi-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pixapi-ai/llms/pixapi-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pixapi-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/pixapi-ai/mcp/pixapi-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pixapi-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pixapi-ai/well-known/pixapi-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pixapi-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/pixapi-ai/hosts/pixapi-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pixapi-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/pixapi-ai/vendors/pixapi-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pixapi-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/pixapi-ai/packages/pixapi-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/pixapi-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/pixapi-ai/packages/pixapi-ai-packages.yml
  title: ''
  type: Packages
  url: packages/pixapi-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pixapi.ai/terms-of-service
- group: start
  title: ''
  type: Sandbox
  url: https://pixapi.ai/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pixapi.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/pixapi-ai/security/pixapi-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pixapi-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pixapi.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://pixapi.ai/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://pixapi.ai/docs/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://pixapi.ai/docs/develop/
- group: company
  title: ''
  type: Blog
  url: https://pixapi.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://pixapi.ai/pricing
- group: commercial
  href: https://artifacts.apis.io/pixapi-ai/terms/pixapi-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pixapi-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pixapi-ai/privacy/pixapi-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pixapi-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pixapi-ai/eligibility/pixapi-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pixapi-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pixapi-ai/ai-preferences/pixapi-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pixapi-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pixapi-ai/data-license/pixapi-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pixapi-ai-data-license.yml
coverage:
  checked: '2026-10-31'
  detail: No OpenAPI/AsyncAPI/GraphQL spec found on the provider's documentation or API host.
  evidence:
  - status: 200
    url: https://pixapi.ai/docs/api-reference/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: Pixapi AI provides a unified visual AI platform that offers image and video generation through a single API key. It aggregates multiple models such as Nano Banana, GPT Image, Seedance, and Kling, delivering consistent request formats, credit‑based billing (1 credit = $0.01), and a developer console for monitoring usage. The service abstracts upstream provider authentication, enabling developers to integrate diverse generative models without managing separate accounts.
image: https://pixapi.ai/logo.png
json_schemas:
- name: PostV1AsyncImagesEditsRequest
  property_count: 5
  slug: pixapi-ai-post-v1-async-images-edits-request
- name: PostV1AsyncImagesEditsResponse
  property_count: 2
  slug: pixapi-ai-post-v1-async-images-edits-response
- name: PostV1AsyncImagesGenerationsRequest
  property_count: 2
  slug: pixapi-ai-post-v1-async-images-generations-request
- name: PostV1AsyncVideosGenerationsRequest
  property_count: 4
  slug: pixapi-ai-post-v1-async-videos-generations-request
- name: PostV1ImagesEditsRequest
  property_count: 5
  slug: pixapi-ai-post-v1-images-edits-request
- name: PostV1ImagesGenerationsRequest
  property_count: 4
  slug: pixapi-ai-post-v1-images-generations-request
jsonld:
- class_count: 9
  name: Pixapi Ai Context
  property_count: 12
  slug: pixapi-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.pixapi.ai requiring OAuth.
  name: pixapi-ai MCP Server
  slug: pixapi-ai-mcp-yml
modified: '2026-10-30'
name: pixapi-ai
nav: Providers
network: true
overview: 'pixapi-ai is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Image Generation, Video Generation, and Machine Learning.


  The pixapi-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  pixapi-ai''s developer surface includes authentication, sandbox, documentation, API reference, getting-started guide, engineering blog, pricing, and 22 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: pixapi-ai API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: pixapi-ai-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 17.9
      score: 19.5
      weight: 0.15
    base: 35.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.02
  coverage:
    artifact_dirs: 33
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 55.8
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pixapi-ai/pixapi-ai-2026-11-03T141244.png
security:
- kind: authentication
  name: pixapi-ai Authentication
  slug: pixapi-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: pixapi-ai Domain Security
  slug: pixapi-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pixapi-ai
tags:
- Artificial Intelligence
- Image Generation
- Video Generation
- Machine Learning
website: https://pixapi.ai/
---
