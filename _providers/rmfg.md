---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - plans
  - authentication
  - scopes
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 2
  name: RMFG Agentic Access
  operation_count: 85
  slug: rmfg-agentic-access
  summary_line: 85 operations · 33 acting · 2 human-in-the-loop
api_count: 2
apis:
- description: 'Hosted remote MCP server (streamable HTTP) for quoting custom metal parts: begin a no-signup project, upload a STEP file, inspect and preview designs, run DFM and pricing, price delivery, and create a'
  name: RMFG MCP Server
  slug: rmfg-mcp-server
- baseURL: https://api.rmfg.com
  baseurl_source: declared
  description: The agent-auth API from RMFG, for agent-auth.
  name: RMFG Agent Auth API
  slug: rmfg-agent-auth-api
- baseURL: https://api.rmfg.com
  baseurl_source: declared
  description: The Agent projects API from RMFG, for agent projects.
  name: RMFG Agent projects API
  slug: rmfg-agent-projects-api
- baseURL: https://api.rmfg.com
  baseurl_source: declared
  description: The checkout API from RMFG, for checkout.
  name: RMFG Checkout API
  slug: rmfg-checkout-api
- baseURL: https://api.rmfg.com
  baseurl_source: declared
  description: The Design uploads API from RMFG, for design uploads.
  name: RMFG Design uploads API
  slug: rmfg-design-uploads-api
- baseURL: https://api.rmfg.com
  baseurl_source: declared
  description: The designs API from RMFG, for designs.
  name: RMFG Designs API
  slug: rmfg-designs-api
- baseURL: https://api.rmfg.com
  baseurl_source: declared
  description: The Feedback API from RMFG, for feedback.
  name: RMFG Feedback API
  slug: rmfg-feedback-api
- baseURL: https://api.rmfg.com
  baseurl_source: declared
  description: The images API from RMFG, for images.
  name: RMFG Images API
  slug: rmfg-images-api
- baseURL: https://api.rmfg.com
  baseurl_source: declared
  description: The manufacturing-v1 API from RMFG, for manufacturing-v1.
  name: RMFG Manufacturing V1 API
  slug: rmfg-manufacturing-v1-api
- baseURL: https://api.rmfg.com
  baseurl_source: declared
  description: The materials API from RMFG, for materials.
  name: RMFG Materials API
  slug: rmfg-materials-api
- baseURL: https://api.rmfg.com
  baseurl_source: declared
  description: The quotes API from RMFG, for quotes.
  name: RMFG Quotes API
  slug: rmfg-quotes-api
artifact_total: 29
common:
- group: agent
  href: https://artifacts.apis.io/rmfg/agentic-access/rmfg-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rmfg-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/rmfg/rate-limits/rmfg-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rmfg-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rmfg/plans/rmfg-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rmfg-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rmfg/rules/rmfg-rules.yml
  title: ''
  type: Spectral
  url: rules/rmfg-rules.yml
- group: design
  href: https://artifacts.apis.io/rmfg/json-ld/rmfg-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rmfg-context.jsonld
- group: design
  href: https://artifacts.apis.io/rmfg/vocabulary/rmfg-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rmfg-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rmfg/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rmfg/data-model/rmfg-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rmfg-data-model.yml
- group: design
  href: https://artifacts.apis.io/rmfg/conventions/rmfg-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/rmfg-conventions.yml
- group: design
  href: https://artifacts.apis.io/rmfg/conventions/rmfg-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rmfg-conventions.yml
- group: auth
  href: https://artifacts.apis.io/rmfg/scopes/rmfg-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/rmfg-scopes.yml
- group: design
  href: https://artifacts.apis.io/rmfg/lifecycle/rmfg-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rmfg-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rmfg/errors/rmfg-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rmfg-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rmfg/conformance/rmfg-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rmfg-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rmfg/llms/rmfg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rmfg-llms.txt
- group: build
  href: https://artifacts.apis.io/rmfg/mcp/rmfg-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/rmfg-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/rmfg/mcp/rmfg-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rmfg-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rmfg/well-known/rmfg-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rmfg-well-known.yml
- group: other
  href: https://artifacts.apis.io/rmfg/hosts/rmfg-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rmfg-hosts.yml
- group: build
  href: https://artifacts.apis.io/rmfg/integrations/rmfg-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/rmfg-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rmfg/vendors/rmfg-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rmfg-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.rmfg.com
- group: auth
  href: https://artifacts.apis.io/rmfg/authentication/rmfg-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rmfg-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rmfg/security/rmfg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rmfg-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.rmfg.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.rmfg.com/docs/api/reference
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.rmfg.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.rmfg.com/docs/api/agent-projects
- group: operate
  title: ''
  type: Support
  url: https://www.rmfg.com/docs/support
- group: company
  title: ''
  type: Blog
  url: https://www.rmfg.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rmfg.com/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rmfg.com/quote
created: '2026-12-23'
description: 'RMFG is a Fort Worth, Texas custom metal fabrication factory (Y Combinator-backed) that makes laser-cut, tube-laser-cut, bent, tapped, hardware-inserted, welded and powder-coated sheet-metal and tube parts from uploaded STEP files and ships them across the continental US. Its developer surface is built for AI agents: a public REST Manufacturing API and a hosted remote MCP server let an agent upload CAD, run design-for-manufacturing checks, quote, and prepare a cart with no signup, with OAuth (device or PKCE) only needed to pay and read orders.'
image: https://www.rmfg.com/opengraph-image.jpg?opengraph-image.2tufdkzo-1wvh.jpg
json_schemas:
- name: V1Cart
  property_count: 23
  slug: rmfg-v1-cart
- name: V1Design
  property_count: 21
  slug: rmfg-v1-design
- name: V1Order
  property_count: 18
  slug: rmfg-v1-order
- name: V1Quote
  property_count: 20
  slug: rmfg-v1-quote
- name: V1QuotedDesign
  property_count: 15
  slug: rmfg-v1-quoted-design
- name: V1SavedBendProgram
  property_count: 17
  slug: rmfg-v1-saved-bend-program
jsonld:
- class_count: 120
  name: Rmfg Context
  property_count: 402
  slug: rmfg-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.rmfg.com over streamable HTTP; 21 tools listed.
  name: RMFG MCP Server
  slug: rmfg
modified: '2026-12-23'
name: RMFG
nav: Providers
network: true
overview: 'RMFG publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Agent Auth API, Agent projects API, Checkout API, and 8 more. Tagged areas include Company, Manufacturing, Sheet Metal, Laser Cutting, and CAD.


  The RMFG catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RMFG''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 25 more developer resources.'
plans:
- name: RMFG Plans Pricing
  plan_count: 5
  slug: rmfg-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 1
  name: RMFG Rate Limits
  slug: rmfg-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: RMFG API Rules
  rule_count: 53
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 14
  slug: rmfg-rules
scopes:
- name: RMFG Scopes
  scope_count: 7
  slug: rmfg-scopes
  summary_line: 7 scopes
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.27
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 70.0
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: RMFG Authentication
  slug: rmfg-authentication
  summary_line: http/oauth2/apiKey · 4 schemes
- kind: domain-security
  name: RMFG Domain Security
  slug: rmfg-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: rmfg-pay-approved-cart
  slug: rmfg-pay-approved-cart
  url: https://artifacts.apis.io/rmfg/skills/rmfg-pay-approved-cart.md
- name: rmfg-quote-before-signup
  slug: rmfg-quote-before-signup
  url: https://artifacts.apis.io/rmfg/skills/rmfg-quote-before-signup.md
- name: rmfg-webhook-events
  slug: rmfg-webhook-events
  url: https://artifacts.apis.io/rmfg/skills/rmfg-webhook-events.md
slug: rmfg
tags:
- Company
- Manufacturing
- Sheet Metal
- Laser Cutting
- CAD
- Quoting
- MCP
- AI Agents
- Fabrication
website: https://www.rmfg.com
---
