---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    idempotency: derived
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
    pagination_ratio: false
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
api_count: 1
apis:
- description: 'GripForge API as documented publicly: 34 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: GripForge API
  slug: gripforge-ai-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/gripforge-ai/capabilities/gripforge-ai-capability-edges.yml
  title: GripForge Business Capability Map
  type: CapabilityMap
  url: capabilities/gripforge-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/gripforge-ai/plans/gripforge-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gripforge-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gripforge-ai/rules/gripforge-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/gripforge-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/gripforge-ai/json-ld/gripforge-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gripforge-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/gripforge-ai/vocabulary/gripforge-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gripforge-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gripforge-ai/data-model/gripforge-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gripforge-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/gripforge-ai/conventions/gripforge-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gripforge-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/gripforge-ai/conventions/gripforge-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gripforge-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/gripforge-ai/conformance/gripforge-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gripforge-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gripforge-ai/llms/gripforge-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gripforge-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/gripforge-ai/hosts/gripforge-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gripforge-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/gripforge-ai/vendors/gripforge-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gripforge-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gripforge.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gripforge.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://gripforge.ai/login
- group: company
  title: ''
  type: Blog
  url: https://gripforge.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://gripforge.ai/blog/gripforge-cli-setup-workspace-jobs
- group: auth
  href: https://artifacts.apis.io/gripforge-ai/security/gripforge-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gripforge-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gripforge.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://gripforge.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://gripforge.ai/pricing
coverage:
  checked: '2026-11-10'
  detail: Docs are rendered via Next.js and provide no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://gripforge.ai/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: GripForge provides AI‑enhanced tools for game creation, offering a marketplace of 3D assets and an MCP that lets Claude Code agents attach weapons, textures, terrain and maps to Unity, Godot, Unreal and the GripForge player. Developers can explore game kits, community assets, and integrate AI agents via the MCP to accelerate game production.
image: https://gripforge.ai/opengraph-image?c5d925bc610de7c7
json_schemas:
- name: PostApiV1AbilitiesRequest
  property_count: 4
  slug: gripforge-ai-post-api-v1-abilities-request
- name: PostApiV1ArchitectureRequest
  property_count: 3
  slug: gripforge-ai-post-api-v1-architecture-request
- name: PostApiV1CreatureRigsRequest
  property_count: 5
  slug: gripforge-ai-post-api-v1-creature-rigs-request
- name: PostApiV1MapsImportUnrealAssetsRequest
  property_count: 2
  slug: gripforge-ai-post-api-v1-maps-import-unreal-assets-request
- name: PostApiV1MapsImportUnrealRequest
  property_count: 4
  slug: gripforge-ai-post-api-v1-maps-import-unreal-request
- name: PostApiV1VehiclesPrepareRequest
  property_count: 5
  slug: gripforge-ai-post-api-v1-vehicles-prepare-request
jsonld:
- class_count: 29
  name: Gripforge Ai Context
  property_count: 41
  slug: gripforge-ai-context
layout: provider
modified: '2026-11-10'
name: GripForge
nav: Providers
network: true
overview: 'GripForge is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Gaming, 3D Assets, MCP, and Game Development.


  The GripForge catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GripForge''s developer surface includes engineering blog, getting-started guide, documentation, pricing, and 17 more developer resources.'
plans:
- name: GripForge Plans Pricing
  plan_count: 4
  slug: gripforge-ai-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: GripForge API Rules
  rule_count: 44
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 2
  slug: gripforge-ai-rules
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 34.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.12
  coverage:
    artifact_dirs: 22
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 27.4
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.1
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gripforge-ai/gripforge-ai-2026-12-08T213333.png
security:
- kind: domain-security
  name: GripForge Domain Security
  slug: gripforge-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gripforge-ai
tags:
- Artificial Intelligence
- Gaming
- 3D Assets
- MCP
- Game Development
website: https://gripforge.ai/
---
