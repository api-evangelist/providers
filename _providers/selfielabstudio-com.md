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
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for SelfieLab platform providing image and video generation endpoints.
  name: SelfieLab API
  slug: selfielab-api
- description: 'Selfie Lab API as documented publicly: 25 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: Selfie Lab API
  slug: selfielabstudio-com-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/selfielabstudio-com/capabilities/selfielabstudio-com-capability-edges.yml
  title: Selfie Lab Business Capability Map
  type: CapabilityMap
  url: capabilities/selfielabstudio-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/selfielabstudio-com/rules/selfielabstudio-com-rules.yml
  title: ''
  type: Spectral
  url: rules/selfielabstudio-com-rules.yml
- group: design
  href: https://artifacts.apis.io/selfielabstudio-com/json-ld/selfielabstudio-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/selfielabstudio-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/selfielabstudio-com/vocabulary/selfielabstudio-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/selfielabstudio-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/selfielabstudio-com/data-model/selfielabstudio-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/selfielabstudio-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/selfielabstudio-com/cli/selfielabstudio-com-cli.yml
  title: ''
  type: CLI
  url: cli/selfielabstudio-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/selfielabstudio-com/authentication/selfielabstudio-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/selfielabstudio-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/selfielabstudio-com/conformance/selfielabstudio-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/selfielabstudio-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/selfielabstudio-com/llms/selfielabstudio-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/selfielabstudio-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/selfielabstudio-com/mcp/selfielabstudio-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/selfielabstudio-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/selfielabstudio-com/well-known/selfielabstudio-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/selfielabstudio-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/selfielabstudio-com/hosts/selfielabstudio-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/selfielabstudio-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/selfielabstudio-com/vendors/selfielabstudio-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/selfielabstudio-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/selfielabstudio-com/packages/selfielabstudio-com-packages.yml
  title: ''
  type: SDKs
  url: packages/selfielabstudio-com-packages.yml
- group: build
  href: https://artifacts.apis.io/selfielabstudio-com/packages/selfielabstudio-com-packages.yml
  title: ''
  type: Packages
  url: packages/selfielabstudio-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://selfielabstudio.com/terms
- group: operate
  title: ''
  type: Support
  url: https://selfielabstudio.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://selfielabstudio.com/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://selfielabstudio.com/developers
- group: company
  title: ''
  type: Blog
  url: https://selfielabstudio.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://selfielabstudio.com/tutorials/getting-started-with-the-canvas
- group: auth
  href: https://artifacts.apis.io/selfielabstudio-com/security/selfielabstudio-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/selfielabstudio-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://selfielabstudio.com/
coverage:
  checked: '2026-11-24'
  detail: The provider's documentation pages (API reference) contain only HTML examples and no downloadable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://selfielabstudio.com/api-docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Selfie Lab provides an AI-powered platform that lets users create and edit images and videos using text prompts. Users can generate new content, modify existing media, and apply styles such as vintage film or noir. The service offers tiered subscription plans with varying generation limits and assets. It includes a CLI, REST API, and MCP integration for agents, enabling automation and integration into workflows. The platform targets creators, developers, and AI agents seeking on‑the‑fly visual content generation.
image: https://selfielabstudio.com/opengraph-image?97b8ad83d691d70f
json_schemas:
- name: PatchApiCharactersIdRequest
  property_count: 7
  slug: selfielabstudio-com-patch-api-characters-id-request
- name: PostApiCharactersResponse
  property_count: 4
  slug: selfielabstudio-com-post-api-characters-response
- name: PostApiGenerateProviderRequest
  property_count: 5
  slug: selfielabstudio-com-post-api-generate-provider-request
- name: PostApiSlideshowsGenerateRequest
  property_count: 9
  slug: selfielabstudio-com-post-api-slideshows-generate-request
- name: PostApiUserCreditsResponse
  property_count: 2
  slug: selfielabstudio-com-post-api-user-credits-response
- name: PostApiVideosAddMusicRequest
  property_count: 2
  slug: selfielabstudio-com-post-api-videos-add-music-request
jsonld:
- class_count: 38
  name: Selfielabstudio Com Context
  property_count: 62
  slug: selfielabstudio-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at selfielabstudio.com requiring OAuth.
  name: Selfie Lab MCP Server
  slug: selfielabstudio-com-mcp-yml
modified: '2026-11-24'
name: Selfie Lab
nav: Providers
network: true
overview: 'Selfie Lab is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Image Generation, Video Generation, Creative Tools, and Platform.


  The Selfie Lab catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Selfie Lab''s developer surface includes CLI, authentication, support, engineering blog, getting-started guide, and 18 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Selfie Lab API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: selfielabstudio-com-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 17.9
      score: 18.4
      weight: 0.15
    base: 30.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.8
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 55.8
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Selfie Lab Authentication
  slug: selfielabstudio-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Selfie Lab Domain Security
  slug: selfielabstudio-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: selfielabstudio-com
tags:
- Artificial Intelligence
- Image Generation
- Video Generation
- Creative Tools
- Platform
website: https://selfielabstudio.com/
---
