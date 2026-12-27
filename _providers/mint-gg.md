---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Generate static 3D models from text, reference images, or both, and retrieve GLB files. Includes asset packs, worlds, materials, images, audio, video, and animation operations.
  name: Mint Public API
  slug: mint-public-api
- baseURL: https://api.mint.gg
  baseurl_source: declared
  description: Generate static 3D Models from text, reference images, or both, then poll the operation and retrieve the delivered GLB. The Mint REST API also creates and manages account-owned Asset Packs, Worlds, Ma
  name: Mint Public API API
  slug: mint-public-api-api
artifact_total: 14
common:
- group: design
  href: https://artifacts.apis.io/mint-gg/rules/mint-gg-rules.yml
  title: ''
  type: Spectral
  url: rules/mint-gg-rules.yml
- group: design
  href: https://artifacts.apis.io/mint-gg/json-ld/mint-gg-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mint-gg-context.jsonld
- group: design
  href: https://artifacts.apis.io/mint-gg/vocabulary/mint-gg-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mint-gg-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mint-gg/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mint-gg/data-model/mint-gg-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mint-gg-data-model.yml
- group: design
  href: https://artifacts.apis.io/mint-gg/conventions/mint-gg-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mint-gg-conventions.yml
- group: design
  href: https://artifacts.apis.io/mint-gg/conventions/mint-gg-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mint-gg-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mint-gg/authentication/mint-gg-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mint-gg-authentication.yml
- group: design
  href: https://artifacts.apis.io/mint-gg/errors/mint-gg-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mint-gg-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mint-gg/conformance/mint-gg-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mint-gg-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mint-gg/llms/mint-gg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mint-gg-llms.txt
- group: other
  href: https://artifacts.apis.io/mint-gg/a2a/mint-gg-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mint-gg-a2a.yml
- group: agent
  href: https://artifacts.apis.io/mint-gg/mcp/mint-gg-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mint-gg-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mint-gg/well-known/mint-gg-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mint-gg-well-known.yml
- group: other
  href: https://artifacts.apis.io/mint-gg/hosts/mint-gg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mint-gg-hosts.yml
- group: other
  href: https://artifacts.apis.io/mint-gg/vendors/mint-gg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mint-gg-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: http://api.mint.localhost
- group: auth
  href: https://artifacts.apis.io/mint-gg/security/mint-gg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mint-gg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mint.gg
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mint.gg/developers/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mint.gg/api-reference
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.mint.gg/developers/credits-and-usage
created: '2026-12-04'
description: Mint provides a REST API that generates textured 3D models from text prompts or reference images. Users submit a prompt, select quality tiers and credit limits, and receive a GLB file with embedded textures. The service supports robotics, simulation, product visualization, automotive accessories, and AI agent integration. Mint also offers an MCP OAuth server for client authentication and credit management.
image: https://mint.gg/social/modeler-card.png
json_schemas:
- name: AssetPackGenerationOperation
  property_count: 15
  slug: mint-gg-asset-pack-generation-operation
- name: MaterialPackGenerationOperation
  property_count: 15
  slug: mint-gg-material-pack-generation-operation
- name: ModelGenerationOperation
  property_count: 16
  slug: mint-gg-model-generation-operation
- name: Operation
  property_count: 19
  slug: mint-gg-operation
- name: PricingEstimateRequest
  property_count: 0
  slug: mint-gg-pricing-estimate-request
- name: WorldGenerationOperation
  property_count: 16
  slug: mint-gg-world-generation-operation
jsonld:
- class_count: 71
  name: Mint Gg Context
  property_count: 141
  slug: mint-gg-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.mint.gg.
  name: Mint MCP Server
  slug: mint-gg-mcp-yml
modified: '2026-12-04'
name: Mint
nav: Providers
network: true
overview: 'Mint publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Public API API, and 1 more. Tagged areas include Company, 3D, Generation, MCP, and Text-to-3D.


  The Mint catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mint''s developer surface includes authentication, documentation, API reference, pricing, and 18 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: Mint API Rules
  rule_count: 75
  severity_counts:
    error: 57
    hint: 0
    info: 2
    warn: 16
  slug: mint-gg-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.66
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 34.3
    discoverability: 85.0
    operational_transparency: 0.0
  previous_composite: 33.7
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Mint Authentication
  slug: mint-gg-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Mint Domain Security
  slug: mint-gg-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: getting-started
  slug: mint-gg-getting-started
  url: https://artifacts.apis.io/mint-gg/skills/mint-gg-getting-started.md
slug: mint-gg
tags:
- Company
- 3D
- Generation
- MCP
- Text-to-3D
website: https://mint.gg
---
