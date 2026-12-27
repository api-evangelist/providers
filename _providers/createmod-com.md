---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: CreateMod.com Agentic Access
  operation_count: 12
  slug: createmod-com-agentic-access
  summary_line: 12 operations · 2 acting
api_count: 1
apis:
- baseURL: https://createmod.com
  baseurl_source: declared
  description: The Analytics API from CreateMod.com — 2 operation(s) for analytics.
  name: CreateMod.com Analytics API
  slug: createmod-com-analytics-api
- baseURL: https://createmod.com
  baseurl_source: declared
  description: The Mod Integration API from CreateMod.com — 1 operation(s) for mod integration.
  name: CreateMod.com Mod Integration API
  slug: createmod-com-mod-integration-api
- baseURL: https://createmod.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Schematics API from CreateMod.com — 9 operation(s) for schematics.
  name: CreateMod.com Schematics API
  slug: createmod-com-schematics-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/createmod-com/agentic-access/createmod-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/createmod-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/createmod-com/rate-limits/createmod-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/createmod-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/createmod-com/plans/createmod-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/createmod-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/createmod-com/rules/createmod-com-rules.yml
  title: ''
  type: Spectral
  url: rules/createmod-com-rules.yml
- group: design
  href: https://artifacts.apis.io/createmod-com/json-ld/createmod-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/createmod-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/createmod-com/vocabulary/createmod-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/createmod-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/createmod-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/createmod-com/data-model/createmod-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/createmod-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/createmod-com/conventions/createmod-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/createmod-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/createmod-com/security/createmod-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/createmod-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/createmod-com/lifecycle/createmod-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/createmod-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/createmod-com/errors/createmod-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/createmod-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/createmod-com/conformance/createmod-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/createmod-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/createmod-com/overlays/createmod-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/createmod-com-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/createmod-com/mcp/createmod-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/createmod-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/createmod-com/mcp/createmod-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/createmod-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/createmod-com/well-known/createmod-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/createmod-com-security.txt
- group: auth
  href: https://artifacts.apis.io/createmod-com/well-known/createmod-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/createmod-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/createmod-com/well-known/createmod-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/createmod-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/createmod-com/hosts/createmod-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/createmod-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/createmod-com/vendors/createmod-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/createmod-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/createmod-com/authentication/createmod-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/createmod-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/createmod-com/security/createmod-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/createmod-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/createmod-com/security/createmod-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/createmod-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://createmod.com/
- group: docs
  title: ''
  type: APIReference
  url: https://createmod.com/api
- group: docs
  title: ''
  type: Documentation
  url: https://createmod.com/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://createmod.com/premium
- group: operate
  title: ''
  type: Support
  url: https://createmod.com/contact
- group: company
  title: ''
  type: Newsroom
  url: https://createmod.com/news
- group: start
  title: ''
  type: Login
  url: https://createmod.com/login
- group: start
  title: ''
  type: SignUp
  url: https://createmod.com/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://createmod.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://createmod.com/privacy-policy
- group: commercial
  title: ''
  type: LegalNotice
  url: https://createmod.com/impressum
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/NQJuhb6stv
- group: commercial
  href: https://artifacts.apis.io/createmod-com/terms/createmod-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/createmod-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/createmod-com/privacy/createmod-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/createmod-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/createmod-com/eligibility/createmod-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/createmod-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/createmod-com/ai-preferences/createmod-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/createmod-com-ai-preferences.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://createmod.com/.well-known/agent-skills/index.json
created: '2026-11-04'
description: 'CreateMod.com is the Create Mod Schematics Repository: a community site where Minecraft players download and share user-submitted schematics built with the Create mod, alongside generators (propellers, airship balloons, ship hulls) and tools such as a 3D schematic viewer, .nbt/.schem/.litematic converter, safety checker and NBT viewer. It publishes a REST-style JSON API (API key via X-API-Key, rate-limited per key) to search, retrieve and upload schematics, and offers a paid Brass membership. The service is operated by 9M Västerås AB (Västerås, Sweden, org. no. 559595-1608) and is not affiliated with Mojang, Microsoft or the Create mod team.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: FiltersResponse
  property_count: 5
  slug: createmod-com-filters-response
- name: SchematicListResponse
  property_count: 8
  slug: createmod-com-schematic-list-response
- name: Schematic
  property_count: 19
  slug: createmod-com-schematic
- name: SchematicStatsResponse
  property_count: 14
  slug: createmod-com-schematic-stats-response
- name: UploadResponse
  property_count: 9
  slug: createmod-com-upload-response
- name: UserStatsResponse
  property_count: 16
  slug: createmod-com-user-stats-response
jsonld:
- class_count: 14
  name: Createmod Com Context
  property_count: 70
  slug: createmod-com-context
layout: provider
mcp_servers:
- description: Read-only MCP server for discovering Minecraft Create Mod schematics on CreateMod.com. Schematic (.nbt) files are not available to agents; send users to the schematic page instead.
  name: CreateMod.com Schematics MCP Server
  slug: com-createmod-schematics
modified: '2026-11-04'
name: CreateMod.com
nav: Providers
network: true
overview: 'CreateMod.com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Analytics API, Mod Integration API, and Schematics API. Tagged areas include Company, Minecraft, Gaming, Schematics, and Create Mod.


  The CreateMod.com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CreateMod.com''s developer surface includes authentication, API reference, documentation, pricing, support, signup flow, and 35 more developer resources.'
plans:
- name: CreateMod.com Plans Pricing
  plan_count: 3
  slug: createmod-com-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: CreateMod.com Rate Limits
  slug: createmod-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: CreateMod.com API Rules
  rule_count: 60
  severity_counts:
    error: 54
    hint: 0
    info: 3
    warn: 3
  slug: createmod-com-rules
score:
  band: strong
  composite: 55.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.1
  coverage:
    artifact_dirs: 31
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 68.6
    developer_ergonomics: 34.3
    discoverability: 80.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.1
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CreateMod.com Authentication
  slug: createmod-com-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: CreateMod.com Domain Security
  slug: createmod-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: CreateMod.com Vulnerability Disclosure
  slug: createmod-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: find-and-reference-schematics
  slug: createmod-com-find-and-reference-schematics
  url: https://artifacts.apis.io/createmod-com/skills/createmod-com-find-and-reference-schematics.md
- name: sync-schematic-changes
  slug: createmod-com-sync-schematic-changes
  url: https://artifacts.apis.io/createmod-com/skills/createmod-com-sync-schematic-changes.md
- name: upload-and-track-a-schematic
  slug: createmod-com-upload-and-track-a-schematic
  url: https://artifacts.apis.io/createmod-com/skills/createmod-com-upload-and-track-a-schematic.md
slug: createmod-com
tags:
- Company
- Minecraft
- Gaming
- Schematics
- Create Mod
- Community
- User Generated Content
- REST API
website: https://createmod.com/
---
