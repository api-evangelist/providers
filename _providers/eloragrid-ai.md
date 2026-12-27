---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    agent_card: false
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
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Elora Grid Agentic Access
  operation_count: 21
  slug: eloragrid-ai-agentic-access
  summary_line: 21 operations · 2 acting
api_count: 4
apis:
- baseURL: https://mcp.eloragrid.ai/mcp
  baseurl_source: declared
  description: Remote MCP server (Streamable HTTP) combining public Equipment Library tools (search equipment, read CAD files, datasheets and manuals, plan downloads, create a free agent key) with OAuth-protected wo
  name: Elora MCP
  slug: elora-mcp
- baseURL: https://eloragrid.ai/api/cad/v1
  baseurl_source: declared
  description: The Agent Keys API from Elora Grid, for agent keys.
  name: Elora Grid Agent Keys API
  slug: eloragrid-ai-agent-keys-api
- baseURL: https://eloragrid.ai/api/cad/v1
  baseurl_source: declared
  description: The Allowance API from Elora Grid, for allowance.
  name: Elora Grid Allowance API
  slug: eloragrid-ai-allowance-api
- baseURL: https://eloragrid.ai/api/cad/v1
  baseurl_source: declared
  description: The Artifacts API from Elora Grid, for artifacts.
  name: Elora Grid Artifacts API
  slug: eloragrid-ai-artifacts-api
- baseURL: https://eloragrid.ai/api/technical/v1
  baseurl_source: declared
  description: The Cables API from Elora Grid, for cables.
  name: Elora Grid Cables API
  slug: eloragrid-ai-cables-api
- baseURL: https://eloragrid.ai/api/cad/v1
  baseurl_source: declared
  description: The Capabilities API from Elora Grid, for capabilities.
  name: Elora Grid Capabilities API
  slug: eloragrid-ai-capabilities-api
- baseURL: https://eloragrid.ai/api/cad/v1
  baseurl_source: declared
  description: The Deliveries API from Elora Grid, for deliveries.
  name: Elora Grid Deliveries API
  slug: eloragrid-ai-deliveries-api
- baseURL: https://eloragrid.ai/api/cad/v1
  baseurl_source: declared
  description: The Documents API from Elora Grid, for documents.
  name: Elora Grid Documents API
  slug: eloragrid-ai-documents-api
- baseURL: https://eloragrid.ai/api/cad/v1
  baseurl_source: declared
  description: The Items API from Elora Grid, for items.
  name: Elora Grid Items API
  slug: eloragrid-ai-items-api
- baseURL: https://eloragrid.ai
  baseurl_source: declared
  description: The Tools API from Elora Grid, for tools.
  name: Elora Grid Tools API
  slug: eloragrid-ai-tools-api
artifact_total: 36
common:
- group: agent
  href: https://artifacts.apis.io/eloragrid-ai/llms/eloragrid-ai-mcp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eloragrid-ai-mcp-llms.txt
- group: agent
  href: https://artifacts.apis.io/eloragrid-ai/agentic-access/eloragrid-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eloragrid-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/eloragrid-ai/rate-limits/eloragrid-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eloragrid-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/eloragrid-ai/plans/eloragrid-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eloragrid-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/eloragrid-ai/rules/eloragrid-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/eloragrid-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/eloragrid-ai/json-ld/eloragrid-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eloragrid-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/eloragrid-ai/vocabulary/eloragrid-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eloragrid-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/eloragrid-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/eloragrid-ai/data-model/eloragrid-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eloragrid-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/eloragrid-ai/conventions/eloragrid-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/eloragrid-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/eloragrid-ai/conventions/eloragrid-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eloragrid-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/eloragrid-ai/errors/eloragrid-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eloragrid-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eloragrid-ai/conformance/eloragrid-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eloragrid-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eloragrid-ai/llms/eloragrid-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eloragrid-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/eloragrid-ai/mcp/eloragrid-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/eloragrid-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/eloragrid-ai/mcp/eloragrid-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/eloragrid-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/eloragrid-ai/well-known/eloragrid-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eloragrid-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/eloragrid-ai/hosts/eloragrid-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/eloragrid-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/eloragrid-ai/integrations/eloragrid-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/eloragrid-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/eloragrid-ai/vendors/eloragrid-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/eloragrid-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/eloragrid-ai/packages/eloragrid-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/eloragrid-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/eloragrid-ai/packages/eloragrid-ai-packages.yml
  title: ''
  type: Packages
  url: packages/eloragrid-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/eloragrid-ai/scopes/eloragrid-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/eloragrid-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/eloragrid-ai/authentication/eloragrid-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eloragrid-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/eloragrid-ai/security/eloragrid-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eloragrid-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eloragrid.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://eloragrid.ai/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mcp.eloragrid.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://mcp.eloragrid.ai/docs/agents.md
- group: company
  title: ''
  type: Blog
  url: https://eloragrid.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://eloragrid.ai/support
- group: operate
  title: ''
  type: Contact
  url: https://eloragrid.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eloragrid.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eloragrid.ai/privacy
- group: start
  title: ''
  type: SignUp
  url: https://app.eloragrid.ai/signup
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/elora-grid
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://eloragrid.ai/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://eloragrid.ai/privacy
created: '2026-12-24'
description: 'Elora Grid (Elora Grid Pty Ltd, ABN 57 699 016 727) is Australian AI drafting software for energy projects, from switchgear and switchrooms to microgrids: engineers generate and edit 3D models, 2D general arrangements, schematics and single-line diagrams that stay in sync, and a separate bid management product reads tenders, prepares supplier enquiries and levels bids. For developers and agents it runs a remote MCP server at mcp.eloragrid.ai (public equipment tools plus OAuth-scoped workspace drawing tools), a public Equipment Library HTTP API for manufacturer CAD files, datasheets and manuals, a CAD discovery API on its website, and a Power cable data API with cited manufacturer cable parameters, each published with an OpenAPI contract, an llms.txt index and agent skills.'
image: https://eloragrid.ai/opengraph-image?v=electrical-design-20261204
json_schemas:
- name: ArtifactPage
  property_count: 9
  slug: eloragrid-ai-artifact-page
- name: Cable
  property_count: 25
  slug: eloragrid-ai-cable
- name: Capabilities
  property_count: 26
  slug: eloragrid-ai-capabilities
- name: continue_elora_drawingArguments
  property_count: 5
  slug: eloragrid-ai-continue-elora-drawing-input
- name: Delivery
  property_count: 15
  slug: eloragrid-ai-delivery
- name: DownloadNote
  property_count: 14
  slug: eloragrid-ai-download-note
- name: export_elora_drawingArguments
  property_count: 4
  slug: eloragrid-ai-export-elora-drawing-input
- name: generate_elora_drawingArguments
  property_count: 6
  slug: eloragrid-ai-generate-elora-drawing-input
- name: ItemDetail
  property_count: 28
  slug: eloragrid-ai-item-detail
- name: open_elora_drawingArguments
  property_count: 5
  slug: eloragrid-ai-open-elora-drawing-input
- name: place_elora_drawingArguments
  property_count: 4
  slug: eloragrid-ai-place-elora-drawing-input
- name: RelatedPage
  property_count: 8
  slug: eloragrid-ai-related-page
- name: search_cadArguments
  property_count: 9
  slug: eloragrid-ai-search-cad-input
jsonld:
- class_count: 112
  name: Eloragrid Ai Context
  property_count: 240
  slug: eloragrid-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.eloragrid.ai over streamable HTTP requiring OAuth; 23 tools listed.
  name: Elora
  slug: elora
modified: '2026-12-24'
name: Elora Grid
nav: Providers
network: true
overview: 'Elora Grid publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Elora MCP, Agent Keys API, Allowance API, and 7 more. Tagged areas include Company, Electrical Engineering, CAD, Engineering Drawings, and Energy.


  The Elora Grid catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Elora Grid''s developer surface includes authentication, documentation, getting-started guide, engineering blog, support, signup flow, and 32 more developer resources.'
plans:
- name: Elora Grid Plans Pricing
  plan_count: 2
  slug: eloragrid-ai-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 7
  name: Elora Grid Rate Limits
  slug: eloragrid-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Elora Grid API Rules
  rule_count: 47
  severity_counts:
    error: 32
    hint: 0
    info: 4
    warn: 11
  slug: eloragrid-ai-rules
scopes:
- name: Elora Grid Scopes
  scope_count: 6
  slug: eloragrid-ai-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: strong
  composite: 54.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.64
      facet: regulatory
      mean: 13.2
      score: 30.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.87
  coverage:
    artifact_dirs: 25
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 68.3
    developer_ergonomics: 62.8
    discoverability: 80.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 90.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 30.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Elora Grid Authentication
  slug: eloragrid-ai-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Elora Grid Domain Security
  slug: eloragrid-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: download-prepared-cad
  slug: eloragrid-ai-download-prepared-cad
  url: https://artifacts.apis.io/eloragrid-ai/skills/eloragrid-ai-download-prepared-cad.md
- name: electrical-layout-workflow
  slug: eloragrid-ai-electrical-layout-workflow
  url: https://artifacts.apis.io/eloragrid-ai/skills/eloragrid-ai-electrical-layout-workflow.md
- name: find-manufacturer-cad
  slug: eloragrid-ai-find-manufacturer-cad
  url: https://artifacts.apis.io/eloragrid-ai/skills/eloragrid-ai-find-manufacturer-cad.md
- name: look-up-power-cable-parameters
  slug: eloragrid-ai-look-up-power-cable-parameters
  url: https://artifacts.apis.io/eloragrid-ai/skills/eloragrid-ai-look-up-power-cable-parameters.md
slug: eloragrid-ai
tags:
- Company
- Electrical Engineering
- CAD
- Engineering Drawings
- Energy
- AI Drafting
- Equipment Data
- MCP
- Agent-Native
website: https://eloragrid.ai/
---
