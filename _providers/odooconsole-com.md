---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: OConsole Agentic Access
  operation_count: 2
  slug: odooconsole-com-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://mcp.odooconsole.com
  baseurl_source: declared
  description: What a client reads before it knows where to authenticate.
  name: OConsole Discovery API
  slug: odooconsole-com-discovery-api
- baseURL: https://mcp.odooconsole.com
  baseurl_source: declared
  description: The Model Context Protocol endpoint itself.
  name: OConsole MCP API
  slug: odooconsole-com-mcp-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/odooconsole-com/capabilities/odooconsole-com-capability-edges.yml
  title: OConsole Business Capability Map
  type: CapabilityMap
  url: capabilities/odooconsole-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/odooconsole-com/agentic-access/odooconsole-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/odooconsole-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/odooconsole-com/plans/odooconsole-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/odooconsole-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/odooconsole-com/rules/odooconsole-com-rules.yml
  title: ''
  type: Spectral
  url: rules/odooconsole-com-rules.yml
- group: design
  href: https://artifacts.apis.io/odooconsole-com/json-ld/odooconsole-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/odooconsole-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/odooconsole-com/vocabulary/odooconsole-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/odooconsole-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/odooconsole-com/data-model/odooconsole-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/odooconsole-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/odooconsole-com/errors/odooconsole-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/odooconsole-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/odooconsole-com/conformance/odooconsole-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/odooconsole-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/odooconsole-com/llms/odooconsole-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/odooconsole-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/odooconsole-com/mcp/odooconsole-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/odooconsole-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/odooconsole-com/well-known/odooconsole-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/odooconsole-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/odooconsole-com/hosts/odooconsole-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/odooconsole-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.odooconsole.com/terms
- group: start
  title: ''
  type: Sandbox
  url: https://www.odooconsole.com/console
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.odooconsole.com/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://www.odooconsole.com/docs/mcp
- group: auth
  href: https://artifacts.apis.io/odooconsole-com/scopes/odooconsole-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/odooconsole-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/odooconsole-com/authentication/odooconsole-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/odooconsole-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/odooconsole-com/security/odooconsole-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/odooconsole-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.odooconsole.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.odooconsole.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.odooconsole.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oconsole
created: '2026-11-19'
description: OConsole provides AI‑native managed Odoo hosting, offering one‑click provisioning of isolated Odoo 19 instances that include an MCP endpoint for seamless integration with AI agents like Claude and Cursor. Users can spin up a fully configured ERP in minutes, manage it via a web console, and leverage AI‑driven automation without any server setup or consulting. The platform emphasizes security with TLS, per‑tenant databases, and customizable subdomains, targeting businesses seeking rapid, scalable ERP solutions with modern AI capabilities.
image: https://www.odooconsole.com/og-image.png
json_schemas:
- name: JsonRpcRequest
  property_count: 4
  slug: odooconsole-com-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: odooconsole-com-json-rpc-response
jsonld:
- class_count: 3
  name: Odooconsole Com Context
  property_count: 7
  slug: odooconsole-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.odooconsole.com.
  name: OConsole MCP Server
  slug: odooconsole-com-mcp-yml
modified: '2026-11-19'
name: OConsole
nav: Providers
network: true
overview: 'OConsole publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Discovery API and MCP API. Tagged areas include Company, Artificial Intelligence, ERP, Hosting, and Odoo.


  The OConsole catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OConsole''s developer surface includes sandbox, API reference, authentication, pricing, engineering blog, and 19 more developer resources.'
plans:
- name: OConsole Plans Pricing
  plan_count: 4
  slug: odooconsole-com-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: OConsole API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: odooconsole-com-rules
scopes:
- name: OConsole Scopes
  scope_count: 4
  slug: odooconsole-com-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: developing
  composite: 45.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.08
  coverage:
    artifact_dirs: 25
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 69.7
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.1
  provenance:
    agentic_access: derived
    conformance: derived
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
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: OConsole Authentication
  slug: odooconsole-com-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: OConsole Domain Security
  slug: odooconsole-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: odooconsole-com
tags:
- Company
- Artificial Intelligence
- ERP
- Hosting
- Odoo
website: https://www.odooconsole.com/
---
