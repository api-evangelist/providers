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
    event_surface_described: verified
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
    pagination_ratio: paginated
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
  score: 52.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Drint Agentic Access
  operation_count: 7
  slug: drint-io-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 1
apis:
- description: Remote MCP server (streamable HTTP) that lets Claude, ChatGPT, Meta Muse, Cursor, VS Code and Claude Code search Drint mockups, open them in an interactive 3D viewer, list dieline structures and FEFCO
  name: Drint MCP Server
  slug: drint-mcp
- description: 'Remote MCP server for Drict, Drint''s label-law checker: list the countries it covers, check the printed text of a product label against the labelling law of the country of sale, and list what a countr'
  name: Drict MCP Server
  slug: drict-mcp
- description: 'Remote MCP server for Drisp, Drint''s device-screen mockup tool: list the phones, tablets and laptops it supports with the exact screenshot size for each, and put a screenshot on a device mockup to get'
  name: Drisp MCP Server
  slug: drisp-mcp
- description: 'Remote MCP server for Dripod, Drint''s print-on-demand mockup tool: list the products it can put a design on (T-shirts, hoodies, mugs, totes, phone cases and more) and render a design on a product in o'
  name: Dripod MCP Server
  slug: dripod-mcp
- baseURL: https://drint.io/api/v1
  baseurl_source: declared
  description: The key's plan and what is left this month
  name: Drint Account API
  slug: drint-io-account-api
- baseURL: https://drint.io/api/v1
  baseurl_source: declared
  description: FEFCO / ECMA and Drint die structures at any size, as SVG, PDF, DXF or CF2
  name: Drint Dielines API
  slug: drint-io-dielines-api
- baseURL: https://drint.io/api/v1
  baseurl_source: declared
  description: '3D packaging and print mockups: search them and render them with your artwork'
  name: Drint Mockups API
  slug: drint-io-mockups-api
artifact_total: 24
asyncapis:
- description: ''
  name: Drint Io Webhooks
  slug: drint-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/drint-io/agentic-access/drint-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/drint-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/drint-io/rate-limits/drint-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/drint-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/drint-io/plans/drint-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/drint-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/drint-io/rules/drint-io-rules.yml
  title: ''
  type: Spectral
  url: rules/drint-io-rules.yml
- group: design
  href: https://artifacts.apis.io/drint-io/json-ld/drint-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/drint-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/drint-io/vocabulary/drint-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/drint-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/drint-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/drint-io/asyncapi/drint-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/drint-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/drint-io/data-model/drint-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/drint-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/drint-io/components/drint-io-components.yml
  title: ''
  type: Components
  url: components/drint-io-components.yml
- group: design
  href: https://artifacts.apis.io/drint-io/conventions/drint-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/drint-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/drint-io/scopes/drint-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/drint-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/drint-io/lifecycle/drint-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/drint-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/drint-io/errors/drint-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/drint-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/drint-io/errors/drint-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/drint-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/drint-io/conformance/drint-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/drint-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/drint-io/overlays/drint-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/drint-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/drint-io/llms/drint-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/drint-io-llms.txt
- group: build
  href: https://artifacts.apis.io/drint-io/mcp/drint-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/drint-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/drint-io/mcp/drint-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/drint-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/drint-io/well-known/drint-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/drint-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/drint-io/hosts/drint-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/drint-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/drint-io/integrations/drint-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/drint-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/drint-io/vendors/drint-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/drint-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/drint-io/packages/drint-io-packages.yml
  title: ''
  type: SDKs
  url: packages/drint-io-packages.yml
- group: build
  href: https://artifacts.apis.io/drint-io/packages/drint-io-packages.yml
  title: ''
  type: Packages
  url: packages/drint-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/drint-io/authentication/drint-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/drint-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/drint-io/security/drint-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/drint-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://drint.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://drint.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://drint.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://drint.io/developers
- group: operate
  title: ''
  type: Support
  url: https://drint.io/help
- group: company
  title: ''
  type: Blog
  url: https://drint.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://drint.io/en-us/pricing
- group: start
  title: ''
  type: SignUp
  url: https://drint.io/signup?next=/app
- group: start
  title: ''
  type: Login
  url: https://drint.io/login?next=/app
- group: commercial
  title: ''
  type: TermsOfService
  url: https://drint.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://drint.io/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/drintio/drint-api/collection/60486181-a14c064e-70b3-42f0-9cfc-e9c381719f5d
- group: company
  title: ''
  type: Partners
  url: https://drint.io/partners
- group: other
  title: ''
  type: X
  url: https://x.com/drint_io
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@drint_io
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://drint.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://drint.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://drint.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://drint.io/privacy
created: '2026-12-24'
description: 'Drint is browser-based packaging and print design software made in Vietnam: designers draw on the real FEFCO / ECMA dieline at the real size, see it fold in 3D, send clients review links and export print-ready CMYK PDF/X-4 files. Its developer surface is a public REST API (search 3D mockups, render them with your artwork, generate dielines as SVG, PDF, DXF or CF2), an embeddable 3D packaging editor with a signed design.completed webhook, and a family of remote MCP servers that plug Drint into Claude, ChatGPT and Meta Muse: Drint itself, Drict (label-law checks for products sold across many countries), Drisp (device-screen mockups) and Dripod (print-on-demand mockups). This record was harvested from the MCP registry under the Drict product name.'
image: https://drint.io/home/share-us.jpg
json_schemas:
- name: Allowance
  property_count: 4
  slug: drint-io-allowance
- name: Dieline
  property_count: 7
  slug: drint-io-dieline
- name: Mockup
  property_count: 7
  slug: drint-io-mockup
- name: Render
  property_count: 10
  slug: drint-io-render
- name: Size
  property_count: 3
  slug: drint-io-size
jsonld:
- class_count: 6
  name: Drint Io Context
  property_count: 26
  slug: drint-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at drint.io over streamable HTTP requiring OAuth; 10 tools listed.
  name: Drint MCP Server
  slug: drint
modified: '2026-12-24'
name: Drint
nav: Providers
network: true
overview: 'Drint publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Dielines API, Mockups API, and 4 more. Tagged areas include Company, Packaging Design, Mockups, Dielines, and Print.


  The Drint catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Drint''s developer surface includes authentication, documentation, API reference, support, engineering blog, pricing, signup flow, and 40 more developer resources.'
plans:
- name: Drint Plans Pricing
  plan_count: 6
  slug: drint-io-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: Drint Rate Limits
  slug: drint-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Drint API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: drint-io-rules
scopes:
- name: Drint Scopes
  scope_count: 3
  slug: drint-io-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 58.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.32
      facet: regulatory
      mean: 15.1
      score: 43.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.62
  coverage:
    artifact_dirs: 29
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 70.4
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 26.2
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
    score: 43.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Drint Authentication
  slug: drint-io-authentication
  summary_line: http/oauth2/apiKey · 3 schemes
- kind: domain-security
  name: Drint Domain Security
  slug: drint-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: generate-dieline
  slug: drint-io-generate-dieline
  url: https://artifacts.apis.io/drint-io/skills/drint-io-generate-dieline.md
- name: render-mockup
  slug: drint-io-render-mockup
  url: https://artifacts.apis.io/drint-io/skills/drint-io-render-mockup.md
slug: drint-io
tags:
- Company
- Packaging Design
- Mockups
- Dielines
- Print
- 3D
- Design Tools
- MCP
- Labeling Compliance
- Print on Demand
website: https://drint.io/
---
