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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 1
  name: Imagen AI Agentic Access
  operation_count: 48
  slug: imagenai-agentic-access
  summary_line: 48 operations · 21 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api-docs.imagen-ai.com
  baseurl_source: declared
  description: The AI Tools API from Imagen AI, for ai tools.
  name: Imagen AI AI Tools API
  slug: imagenai-ai-tools-api
- baseURL: https://api-docs.imagen-ai.com
  baseurl_source: declared
  description: The i2i API from Imagen AI, for i2i.
  name: Imagen AI I2i API
  slug: imagenai-i2i-api
- baseURL: https://api-docs.imagen-ai.com
  baseurl_source: declared
  description: The profiles API from Imagen AI, for profiles.
  name: Imagen AI Profiles API
  slug: imagenai-profiles-api
- baseURL: https://api-docs.imagen-ai.com
  baseurl_source: declared
  description: The projects API from Imagen AI, for projects.
  name: Imagen AI Projects API
  slug: imagenai-projects-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/imagenai/capabilities/imagenai-capability-edges.yml
  title: Imagen AI Business Capability Map
  type: CapabilityMap
  url: capabilities/imagenai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/imagenai/agentic-access/imagenai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/imagenai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/imagenai/rules/imagenai-rules.yml
  title: ''
  type: Spectral
  url: rules/imagenai-rules.yml
- group: design
  href: https://artifacts.apis.io/imagenai/json-ld/imagenai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/imagenai-context.jsonld
- group: design
  href: https://artifacts.apis.io/imagenai/vocabulary/imagenai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/imagenai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/imagenai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/imagenai/data-model/imagenai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/imagenai-data-model.yml
- group: build
  href: https://artifacts.apis.io/imagenai/cli/imagenai-cli.yml
  title: ''
  type: CLI
  url: cli/imagenai-cli.yml
- group: auth
  href: https://artifacts.apis.io/imagenai/security/imagenai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/imagenai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/imagenai/authentication/imagenai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/imagenai-authentication.yml
- group: operate
  href: https://artifacts.apis.io/imagenai/lifecycle/imagenai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/imagenai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/imagenai/lifecycle/imagenai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/imagenai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/imagenai/errors/imagenai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/imagenai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/imagenai/conformance/imagenai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/imagenai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/imagenai/llms/imagenai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/imagenai-llms.txt
- group: build
  href: https://artifacts.apis.io/imagenai/mcp/imagenai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/imagenai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/imagenai/mcp/imagenai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/imagenai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/imagenai/well-known/imagenai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/imagenai-security.txt
- group: agent
  href: https://artifacts.apis.io/imagenai/well-known/imagenai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/imagenai-well-known.yml
- group: other
  href: https://artifacts.apis.io/imagenai/hosts/imagenai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/imagenai-hosts.yml
- group: other
  href: https://artifacts.apis.io/imagenai/vendors/imagenai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/imagenai-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://api-docs.imagen-ai.com/docs/onboarding/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.imagen-ai.com/
- group: auth
  href: https://artifacts.apis.io/imagenai/security/imagenai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/imagenai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/imagenai/security/imagenai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imagenai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imagen-ai.com
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://api-docs.imagen-ai.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://imagen-ai.com/.well-known/agent-skills/index.json
created: '2026-12-03'
description: Imagen AI provides an AI‑powered photo editing platform for professional photographers and creatives. The service automates tedious tasks such as culling, color correction, retouching and batch delivery, allowing users to focus on artistic decisions. It integrates with Lightroom and other workflows, offering customizable AI profiles, free trial edits, and a suite of tools for editing, retouching and asset management. Imagen AI is marketed to studios, wedding photographers, and commercial creators seeking to accelerate post‑production while maintaining high visual quality.
json_schemas:
- name: CopilotRequest
  property_count: 3
  slug: imagenai-copilot-request
- name: EditingProjectClientRequest
  property_count: 17
  slug: imagenai-editing-project-client-request
- name: I2IEditProjectClientRequest
  property_count: 17
  slug: imagenai-i2-iedit-project-client-request
- name: ProjectListItem
  property_count: 13
  slug: imagenai-project-list-item
- name: UserProfileClientResponse
  property_count: 4
  slug: imagenai-user-profile-client-response
- name: VirtualStagingRequest
  property_count: 4
  slug: imagenai-virtual-staging-request
jsonld:
- class_count: 68
  name: Imagenai Context
  property_count: 108
  slug: imagenai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api-docs.imagen-ai.com.
  name: Imagen AI MCP Server
  slug: imagenai-mcp-yml
modified: '2026-12-03'
name: Imagen AI
nav: Providers
network: true
overview: 'Imagen AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including AI Tools API, I2i API, Profiles API, and 1 more. Tagged areas include Photography, Artificial Intelligence, Photo Editing, Creative Tools, and Professional.


  The Imagen AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Imagen AI''s developer surface includes CLI, authentication, getting-started guide, API reference, and 24 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Imagen AI API Rules
  rule_count: 49
  severity_counts:
    error: 39
    hint: 0
    info: 4
    warn: 6
  slug: imagenai-rules
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.56
  coverage:
    artifact_dirs: 25
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 64.6
    developer_ergonomics: 41.3
    discoverability: 81.7
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/imagenai/imagenai-2026-12-08T220043.png
security:
- kind: authentication
  name: Imagen AI Authentication
  slug: imagenai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Imagen AI Domain Security
  slug: imagenai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Imagen AI Vulnerability Disclosure
  slug: imagenai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: imagenai-create-and-export-project
  slug: imagenai-create-and-export-project
  url: https://artifacts.apis.io/imagenai/skills/imagenai-create-and-export-project.md
- name: imagenai-enhance-and-finalize
  slug: imagenai-enhance-and-finalize
  url: https://artifacts.apis.io/imagenai/skills/imagenai-enhance-and-finalize.md
slug: imagenai
tags:
- Photography
- Artificial Intelligence
- Photo Editing
- Creative Tools
- Professional
website: https://imagen-ai.com
---
