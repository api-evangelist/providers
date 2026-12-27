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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: PCBEditor Agentic Access
  operation_count: 18
  slug: pcbeditor-com-agentic-access
  summary_line: 18 operations · 12 acting
api_count: 1
apis:
- baseURL: https://mcp.pcbeditor.com
  baseurl_source: declared
  description: The Agent Api API from PCBEditor, for agent api.
  name: PCBEditor Agent API
  slug: pcbeditor-com-agent-api-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/pcbeditor-com/mcp/pcbeditor-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pcbeditor-com-mcp.yml
- group: build
  href: https://artifacts.apis.io/pcbeditor-com/integrations/pcbeditor-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pcbeditor-com-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/pcbeditor-com/agentic-access/pcbeditor-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pcbeditor-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pcbeditor-com/rate-limits/pcbeditor-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pcbeditor-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pcbeditor-com/plans/pcbeditor-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pcbeditor-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pcbeditor-com/rules/pcbeditor-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pcbeditor-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pcbeditor-com/json-ld/pcbeditor-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pcbeditor-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pcbeditor-com/vocabulary/pcbeditor-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pcbeditor-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pcbeditor-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pcbeditor-com/data-model/pcbeditor-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pcbeditor-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/pcbeditor-com/conventions/pcbeditor-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pcbeditor-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/pcbeditor-com/errors/pcbeditor-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pcbeditor-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pcbeditor-com/conformance/pcbeditor-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pcbeditor-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pcbeditor-com/llms/pcbeditor-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pcbeditor-com-llms.txt
- group: other
  href: https://artifacts.apis.io/pcbeditor-com/a2a/pcbeditor-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/pcbeditor-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/pcbeditor-com/mcp/pcbeditor-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pcbeditor-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pcbeditor-com/well-known/pcbeditor-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pcbeditor-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pcbeditor-com/hosts/pcbeditor-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pcbeditor-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pcbeditor-com/vendors/pcbeditor-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pcbeditor-com-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.pcbeditor.com/agent-api/openapi.json
- group: auth
  href: https://artifacts.apis.io/pcbeditor-com/scopes/pcbeditor-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pcbeditor-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/pcbeditor-com/authentication/pcbeditor-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pcbeditor-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://pcbeditor.com/
- group: auth
  href: https://artifacts.apis.io/pcbeditor-com/security/pcbeditor-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pcbeditor-com-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://pcbeditor.com/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://pcbeditor.com/mcp/guide
- group: company
  title: ''
  type: Blog
  url: https://pcbeditor.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://pcbeditor.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://pcbeditor.com/register
- group: start
  title: ''
  type: Login
  url: https://pcbeditor.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pcbeditor.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pcbeditor.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://pcbeditor.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PCBEditor
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pcbeditor.com/privacy
created: '2026-12-23'
description: PCBEditor is an AI-native PCB and schematic design tool operated by RoboDIB (Bangalore, India). From a plain-language description it chooses real parts with verified pinouts, draws the schematic, places and routes copper with its own router, runs design-rule checks and exports Gerber, drill, BOM, pick-and-place, IPC-2581, ODB++, STEP and KiCad files. It exposes the same design tools to AI agents through a hosted remote MCP server, an OpenAPI 3.1 Agent API over REST, and an A2A agent card, all authenticated with OAuth 2.1 or a personal access token.
image: https://pcbeditor.com/favicon.ico
json_schemas:
- name: ToolResult
  property_count: 3
  slug: pcbeditor-com-tool-result
jsonld:
- class_count: 1
  name: Pcbeditor Com Context
  property_count: 3
  slug: pcbeditor-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.pcbeditor.com over streamable HTTP requiring OAuth; 18 tools listed.
  name: PCBEditor MCP server
  slug: pcbeditor
modified: '2026-12-23'
name: PCBEditor
nav: Providers
network: true
overview: 'PCBEditor publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Agent API. Tagged areas include Company, PCB Design, Electronics, EDA, and Hardware.


  The PCBEditor catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PCBEditor''s developer surface includes API reference, authentication, documentation, getting-started guide, engineering blog, pricing, signup flow, and 28 more developer resources.'
plans:
- name: PCBEditor Plans Pricing
  plan_count: 5
  slug: pcbeditor-com-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: PCBEditor Rate Limits
  slug: pcbeditor-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: PCBEditor API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: pcbeditor-com-rules
scopes:
- name: PCBEditor Scopes
  scope_count: 1
  slug: pcbeditor-com-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 55.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 15.1
      score: 31.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.55
  coverage:
    artifact_dirs: 26
    catalog_earned: 77.2
    catalog_earned_first_party: 24.0
    catalog_gap: 37.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 69.2
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PCBEditor Authentication
  slug: pcbeditor-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: PCBEditor Domain Security
  slug: pcbeditor-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: pcbeditor-design-a-board
  slug: pcbeditor-com-design-a-board
  url: https://artifacts.apis.io/pcbeditor-com/skills/pcbeditor-com-design-a-board.md
- name: pcbeditor-find-parts
  slug: pcbeditor-com-find-parts
  url: https://artifacts.apis.io/pcbeditor-com/skills/pcbeditor-com-find-parts.md
- name: pcbeditor-import-kicad-and-route
  slug: pcbeditor-com-import-kicad-and-route
  url: https://artifacts.apis.io/pcbeditor-com/skills/pcbeditor-com-import-kicad-and-route.md
slug: pcbeditor-com
tags:
- Company
- PCB Design
- Electronics
- EDA
- Hardware
- MCP
- AI Agents
- KI Cad
website: https://pcbeditor.com/
---
