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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    idempotency: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: ForgeCAD Agentic Access
  operation_count: 22
  slug: forgecad-io-agentic-access
  summary_line: 22 operations · 14 acting
api_count: 2
apis:
- baseURL: https://forgecad.io
  baseurl_source: declared
  description: The Capabilities API from ForgeCAD, for capabilities.
  name: ForgeCAD Capabilities API
  slug: forgecad-io-capabilities-api
- baseURL: https://forgecad.io
  baseurl_source: declared
  description: The Projects API from ForgeCAD, for projects.
  name: ForgeCAD Projects API
  slug: forgecad-io-projects-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/forgecad-io/agentic-access/forgecad-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/forgecad-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/forgecad-io/plans/forgecad-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/forgecad-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/forgecad-io/rules/forgecad-io-rules.yml
  title: ''
  type: Spectral
  url: rules/forgecad-io-rules.yml
- group: design
  href: https://artifacts.apis.io/forgecad-io/json-ld/forgecad-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/forgecad-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/forgecad-io/vocabulary/forgecad-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/forgecad-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/forgecad-io/data-model/forgecad-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/forgecad-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/forgecad-io/conventions/forgecad-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/forgecad-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/forgecad-io/conventions/forgecad-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/forgecad-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/forgecad-io/lifecycle/forgecad-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/forgecad-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/forgecad-io/errors/forgecad-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/forgecad-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/forgecad-io/errors/forgecad-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/forgecad-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/forgecad-io/conformance/forgecad-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/forgecad-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/forgecad-io/overlays/forgecad-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/forgecad-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/forgecad-io/llms/forgecad-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/forgecad-io-llms.txt
- group: build
  href: https://artifacts.apis.io/forgecad-io/mcp/forgecad-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/forgecad-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/forgecad-io/mcp/forgecad-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/forgecad-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/forgecad-io/well-known/forgecad-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/forgecad-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/forgecad-io/hosts/forgecad-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/forgecad-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/forgecad-io/integrations/forgecad-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/forgecad-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/forgecad-io/vendors/forgecad-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/forgecad-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/forgecad-io/packages/forgecad-io-packages.yml
  title: ''
  type: SDKs
  url: packages/forgecad-io-packages.yml
- group: build
  href: https://artifacts.apis.io/forgecad-io/packages/forgecad-io-packages.yml
  title: ''
  type: Packages
  url: packages/forgecad-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/forgecad-io/authentication/forgecad-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/forgecad-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/forgecad-io/security/forgecad-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forgecad-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://forgecad.io/
- group: docs
  title: ''
  type: Documentation
  url: https://forgecad.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://forgecad.io/docs/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://forgecad.io/docs/core
- group: company
  title: ''
  type: Blog
  url: https://forgecad.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://forgecad.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://forgecad.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://forgecad.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://forgecad.io/privacy
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/htJntFkBAv
- group: other
  title: ''
  type: X
  url: https://x.com/ForgeCAD
created: '2026-12-25'
description: ForgeCAD is an agentic, AI-native parametric CAD platform for physical AI. Its agents build simulation-ready, textured 3D asset families for robotics simulation, check them against NVIDIA SimReady, and export OpenUSD, MJCF, URDF and STEP. Models are readable .forge.js code files that AI agents (Claude, ChatGPT, Cursor, Codex, VS Code, Gemini CLI and other MCP clients) build, validate, inspect and export through a remote MCP server with OAuth, alongside a hosted API for photorealistic capture, video, FEA and batch exports.
image: https://forgecad.io/brand/social-card.png
json_schemas:
- name: OutputRequest
  property_count: 12
  slug: forgecad-io-output-request
- name: OutputRun
  property_count: 15
  slug: forgecad-io-output-run
jsonld:
- class_count: 2
  name: Forgecad Io Context
  property_count: 27
  slug: forgecad-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at forgecad.io over HTTP requiring OAuth; 35 tools listed.
  name: ForgeCAD MCP server
  slug: forgecad
modified: '2026-12-25'
name: ForgeCAD
nav: Providers
network: true
overview: 'ForgeCAD publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: Capabilities API and Projects API. Tagged areas include Company, CAD, Parametric Modeling, 3D Assets, and Robotics Simulation.


  The ForgeCAD catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ForgeCAD''s developer surface includes authentication, documentation, getting-started guide, API reference, engineering blog, pricing, signup flow, and 28 more developer resources.'
plans:
- name: ForgeCAD Plans Pricing
  plan_count: 7
  slug: forgecad-io-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: ForgeCAD Rate Limits
  slug: forgecad-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: ForgeCAD API Rules
  rule_count: 44
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 5
  slug: forgecad-io-rules
score:
  band: developing
  composite: 50.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.62
  coverage:
    artifact_dirs: 26
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 63.9
    developer_ergonomics: 53.5
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ForgeCAD Authentication
  slug: forgecad-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: ForgeCAD Domain Security
  slug: forgecad-io-domain-security
  summary_line: TLSv1.3
slug: forgecad-io
tags:
- Company
- CAD
- Parametric Modeling
- 3D Assets
- Robotics Simulation
- Physical AI
- MCP
- AI Agents
website: https://forgecad.io/
---
