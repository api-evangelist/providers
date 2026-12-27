---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 67.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Taan.ai Agentic Access
  operation_count: 12
  slug: taanai-agentic-access
  summary_line: 12 operations · 5 acting
api_count: 1
apis:
- description: Taan's hosted remote MCP server (Streamable HTTP) that lets AI assistants such as Claude Code, Codex, Cursor and VS Code create music from a prompt, script or video, check progress, refine a saved ver
  name: Taan MCP Server
  slug: taanai-mcp-server
- baseURL: https://api.taan.ai
  baseurl_source: declared
  description: Reusable owner-scoped source bytes with private storage and expiry.
  name: Taan.ai Files API
  slug: taanai-files-api
- baseURL: https://api.taan.ai
  baseurl_source: declared
  description: Asynchronous prompt-to-WAV jobs with durable polling status.
  name: Taan.ai Generations API
  slug: taanai-generations-api
- baseURL: https://api.taan.ai
  baseurl_source: declared
  description: Resolve an API key to its owning Studio user.
  name: Taan.ai Identity API
  slug: taanai-identity-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/taanai/agentic-access/taanai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/taanai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/taanai/rate-limits/taanai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/taanai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/taanai/plans/taanai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/taanai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/taanai/rules/taanai-rules.yml
  title: ''
  type: Spectral
  url: rules/taanai-rules.yml
- group: design
  href: https://artifacts.apis.io/taanai/json-ld/taanai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/taanai-context.jsonld
- group: design
  href: https://artifacts.apis.io/taanai/vocabulary/taanai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/taanai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/taanai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/taanai/data-model/taanai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/taanai-data-model.yml
- group: design
  href: https://artifacts.apis.io/taanai/conventions/taanai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/taanai-conventions.yml
- group: design
  href: https://artifacts.apis.io/taanai/conventions/taanai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/taanai-conventions.yml
- group: design
  href: https://artifacts.apis.io/taanai/lifecycle/taanai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/taanai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/taanai/errors/taanai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/taanai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/taanai/conformance/taanai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/taanai-conformance.yml
- group: build
  href: https://artifacts.apis.io/taanai/mcp/taanai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/taanai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/taanai/mcp/taanai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/taanai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/taanai/well-known/taanai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/taanai-well-known.yml
- group: other
  href: https://artifacts.apis.io/taanai/hosts/taanai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/taanai-hosts.yml
- group: other
  href: https://artifacts.apis.io/taanai/vendors/taanai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/taanai-vendors.yml
- group: build
  href: https://artifacts.apis.io/taanai/packages/taanai-packages.yml
  title: ''
  type: SDKs
  url: packages/taanai-packages.yml
- group: build
  href: https://artifacts.apis.io/taanai/packages/taanai-packages.yml
  title: ''
  type: Packages
  url: packages/taanai-packages.yml
- group: auth
  href: https://artifacts.apis.io/taanai/authentication/taanai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/taanai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/taanai/security/taanai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taanai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taan.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://taan.ai/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://taan.ai/docs/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://app.taan.ai/pricing
- group: start
  title: ''
  type: Portal
  url: https://app.taan.ai/
- group: operate
  title: ''
  type: Support
  url: mailto:team@taan.ai
created: '2026-12-23'
description: Taan.ai builds foundation music models that generate original music from any input -- a text prompt, a hummed melody, MIDI, audio, images or video -- with precise control over what plays, when it plays and how it changes. Backed by Y Combinator, Taan offers Taan Studio, a remote MCP server for AI assistants, and a public Music API for uploading source files, running asynchronous WAV generations, refining completed compositions and downloading audio, all billed against a shared credit balance.
image: https://taan.ai/og-image.png
json_schemas:
- name: Capabilities
  property_count: 16
  slug: taanai-capabilities
- name: FileGeneration
  property_count: 3
  slug: taanai-file-generation
- name: Generation
  property_count: 13
  slug: taanai-generation
- name: MultipartGeneration
  property_count: 7
  slug: taanai-multipart-generation
- name: PublicFile
  property_count: 9
  slug: taanai-public-file
- name: RefineGeneration
  property_count: 2
  slug: taanai-refine-generation
jsonld:
- class_count: 21
  name: Taanai Context
  property_count: 73
  slug: taanai-context
layout: provider
mcp_servers:
- description: Taan's hosted remote MCP server for AI assistants. Create music from a prompt, script, or video, check progress and download links, refine a saved version, and check the account credit balance. Creati
  name: Taan MCP Server
  slug: taan-mcp-server
modified: '2026-12-24'
name: Taan.ai
nav: Providers
network: true
overview: 'Taan.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Files API, Generations API, Identity API, and 1 more. Tagged areas include Company, Artificial Intelligence, Music, Audio, and Generative AI.


  The Taan.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Taan.ai''s developer surface includes authentication, documentation, API reference, pricing, developer portal, support, and 22 more developer resources.'
plans:
- name: Taan.ai Plans Pricing
  plan_count: 3
  slug: taanai-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 3
  name: Taan.ai Rate Limits
  slug: taanai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Taan.ai API Rules
  rule_count: 60
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 3
  slug: taanai-rules
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.11
      facet: regulatory
      mean: 17.9
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.67
  coverage:
    artifact_dirs: 24
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 73.5
    developer_ergonomics: 50.6
    discoverability: 68.3
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Taan.ai Authentication
  slug: taanai-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Taan.ai Domain Security
  slug: taanai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: taanai-generate-music
  slug: taanai-generate-music
  url: https://artifacts.apis.io/taanai/skills/taanai-generate-music.md
- name: taanai-refine-or-cancel
  slug: taanai-refine-or-cancel
  url: https://artifacts.apis.io/taanai/skills/taanai-refine-or-cancel.md
- name: taanai-score-from-source
  slug: taanai-score-from-source
  url: https://artifacts.apis.io/taanai/skills/taanai-score-from-source.md
slug: taanai
tags:
- Company
- Artificial Intelligence
- Music
- Audio
- Generative AI
- MCP
website: https://taan.ai/
---
