---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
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
    pagination_ratio: na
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
  score: 53.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 2
  name: Sinter Agentic Access
  operation_count: 28
  slug: sinter-agentic-access
  summary_line: 28 operations · 18 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: 'Hosted remote MCP server (Streamable HTTP) exposing Sinter quoting and ordering as tools for agents in Claude Code, Claude.ai and ChatGPT. Clients sign in with OAuth 2.1 (dynamic client registration, '
  name: Sinter MCP Server
  slug: sinter-mcp-server
- baseURL: https://sinter.systems
  baseurl_source: declared
  description: The customer API from Sinter, for customer.
  name: Sinter Customer API
  slug: sinter-customer-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/sinter/agentic-access/sinter-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sinter-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sinter/rate-limits/sinter-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sinter-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/sinter/rules/sinter-rules.yml
  title: ''
  type: Spectral
  url: rules/sinter-rules.yml
- group: design
  href: https://artifacts.apis.io/sinter/json-ld/sinter-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sinter-context.jsonld
- group: design
  href: https://artifacts.apis.io/sinter/vocabulary/sinter-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sinter-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sinter/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sinter/data-model/sinter-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sinter-data-model.yml
- group: design
  href: https://artifacts.apis.io/sinter/conventions/sinter-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sinter-conventions.yml
- group: design
  href: https://artifacts.apis.io/sinter/conventions/sinter-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sinter-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sinter/authentication/sinter-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sinter-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sinter/scopes/sinter-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sinter-scopes.yml
- group: design
  href: https://artifacts.apis.io/sinter/lifecycle/sinter-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sinter-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sinter/errors/sinter-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sinter-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sinter/conformance/sinter-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sinter-conformance.yml
- group: other
  href: https://artifacts.apis.io/sinter/overlays/sinter-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sinter-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sinter/llms/sinter-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sinter-llms.txt
- group: build
  href: https://artifacts.apis.io/sinter/mcp/sinter-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/sinter-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sinter/mcp/sinter-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sinter-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sinter/well-known/sinter-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sinter-well-known.yml
- group: other
  href: https://artifacts.apis.io/sinter/hosts/sinter-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sinter-hosts.yml
- group: build
  href: https://artifacts.apis.io/sinter/integrations/sinter-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sinter-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sinter/vendors/sinter-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sinter-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.sinter.systems/
- group: auth
  href: https://artifacts.apis.io/sinter/security/sinter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sinter-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.sinter.systems/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.sinter.systems/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.sinter.systems/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.sinter.systems/contact
- group: start
  title: ''
  type: Login
  url: https://www.sinter.systems/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sinter.systems/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sinter.systems/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.sinter.systems/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.sinter.systems/privacy
created: '2026-12-23'
description: Sinter (Sinter System Inc., backed by Y Combinator) is a San Francisco plastics manufacturer building an expedited domestic pipeline from CAD to production parts. Its REST API lets AI agents and scripts upload STEP, STL, OBJ or 3MF models, receive manufacturability findings and binding quotes for FDM 3D-printed parts with two lead times, price delivery, accept a quote through a card checkout link, and track the resulting order. The same surface is exposed as a hosted MCP server with OAuth 2.1.
image: https://www.sinter.systems/og-homepage-v2.png
json_schemas:
- name: Accept
  property_count: 2
  slug: sinter-accept
- name: Body_create_quote_v1_quotes_post
  property_count: 7
  slug: sinter-body-create-quote-v1-quotes-post
- name: DeliveryRequest
  property_count: 10
  slug: sinter-delivery-request
- name: DeviceStart
  property_count: 2
  slug: sinter-device-start
- name: Requote
  property_count: 7
  slug: sinter-fabricator-customer-api-requote
- name: NewKey
  property_count: 2
  slug: sinter-new-key
jsonld:
- class_count: 12
  name: Sinter Context
  property_count: 29
  slug: sinter-context
layout: provider
mcp_servers:
- description: Remote MCP server at quote.sinter.systems over streamable HTTP requiring OAuth; 11 tools listed.
  name: Sinter MCP Server
  slug: sinter-mcp-server
modified: '2026-12-23'
name: Sinter
nav: Providers
network: true
overview: 'Sinter publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Customer API, and 1 more. Tagged areas include Company, 3D Printing, Manufacturing, Quoting, and Order.


  The Sinter catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sinter''s developer surface includes authentication, documentation, API reference, getting-started guide, support, and 28 more developer resources.'
plans:
- name: Sinter Plans Pricing
  plan_count: 0
  slug: sinter-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 6
  name: Sinter Rate Limits
  slug: sinter-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Sinter API Rules
  rule_count: 36
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 2
  slug: sinter-rules
scopes:
- name: Sinter Scopes
  scope_count: 3
  slug: sinter-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 48.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.47
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 68.9
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 28.6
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
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Sinter Authentication
  slug: sinter-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Sinter Domain Security
  slug: sinter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: sinter-accept-and-pay
  slug: sinter-accept-and-pay
  url: https://artifacts.apis.io/sinter/skills/sinter-accept-and-pay.md
- name: sinter-quote-a-part
  slug: sinter-quote-a-part
  url: https://artifacts.apis.io/sinter/skills/sinter-quote-a-part.md
- name: sinter-track-order
  slug: sinter-track-order
  url: https://artifacts.apis.io/sinter/skills/sinter-track-order.md
slug: sinter
tags:
- Company
- 3D Printing
- Manufacturing
- Quoting
- Order
- MCP
- AI Agents
website: https://www.sinter.systems/
---
