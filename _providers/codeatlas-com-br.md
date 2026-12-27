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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 67.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: CodeAtlas Agentic Access
  operation_count: 14
  slug: codeatlas-com-br-agentic-access
  summary_line: 14 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://codeatlas.com.br/api/v1
  baseurl_source: declared
  description: Submit a first-conversation request to CodeAtlas. Requires a Bearer token.
  name: CodeAtlas Contact API
  slug: codeatlas-com-br-contact-api
- baseURL: https://codeatlas.com.br/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: Service and API discovery endpoints.
  name: CodeAtlas Discovery API
  slug: codeatlas-com-br-discovery-api
- baseURL: https://codeatlas.com.br/api/v1
  baseurl_source: declared
  description: Asynchronous catalog exports. Requires a Bearer token.
  name: CodeAtlas Exports API
  slug: codeatlas-com-br-exports-api
- baseURL: https://codeatlas.com.br/api/v1
  baseurl_source: declared
  description: Agent self-registration and token issuance.
  name: CodeAtlas OAuth API
  slug: codeatlas-com-br-oauth-api
- baseURL: https://codeatlas.com.br/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Operational status endpoints.
  name: CodeAtlas System API
  slug: codeatlas-com-br-system-api
artifact_total: 33
common:
- group: agent
  href: https://artifacts.apis.io/codeatlas-com-br/agentic-access/codeatlas-com-br-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/codeatlas-com-br-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/codeatlas-com-br/rate-limits/codeatlas-com-br-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/codeatlas-com-br-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/codeatlas-com-br/rules/codeatlas-com-br-rules.yml
  title: ''
  type: Spectral
  url: rules/codeatlas-com-br-rules.yml
- group: design
  href: https://artifacts.apis.io/codeatlas-com-br/json-ld/codeatlas-com-br-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/codeatlas-com-br-context.jsonld
- group: design
  href: https://artifacts.apis.io/codeatlas-com-br/vocabulary/codeatlas-com-br-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/codeatlas-com-br-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/codeatlas-com-br/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/codeatlas-com-br/data-model/codeatlas-com-br-data-model.yml
  title: ''
  type: DataModel
  url: data-model/codeatlas-com-br-data-model.yml
- group: build
  href: https://artifacts.apis.io/codeatlas-com-br/cli/codeatlas-com-br-cli.yml
  title: ''
  type: CLI
  url: cli/codeatlas-com-br-cli.yml
- group: design
  href: https://artifacts.apis.io/codeatlas-com-br/conventions/codeatlas-com-br-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/codeatlas-com-br-conventions.yml
- group: design
  href: https://artifacts.apis.io/codeatlas-com-br/conventions/codeatlas-com-br-conventions.yml
  title: ''
  type: Conventions
  url: conventions/codeatlas-com-br-conventions.yml
- group: start
  href: https://artifacts.apis.io/codeatlas-com-br/sandbox/codeatlas-com-br-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/codeatlas-com-br-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/codeatlas-com-br/lifecycle/codeatlas-com-br-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/codeatlas-com-br-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/codeatlas-com-br/lifecycle/codeatlas-com-br-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/codeatlas-com-br-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/codeatlas-com-br/errors/codeatlas-com-br-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/codeatlas-com-br-problem-types.yml
- group: design
  href: https://artifacts.apis.io/codeatlas-com-br/conformance/codeatlas-com-br-conformance.yml
  title: ''
  type: Conformance
  url: conformance/codeatlas-com-br-conformance.yml
- group: other
  href: https://artifacts.apis.io/codeatlas-com-br/overlays/codeatlas-com-br-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/codeatlas-com-br-public-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/codeatlas-com-br/llms/codeatlas-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codeatlas-com-br-llms.txt
- group: other
  href: https://artifacts.apis.io/codeatlas-com-br/a2a/codeatlas-com-br-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/codeatlas-com-br-a2a.yml
- group: build
  href: https://artifacts.apis.io/codeatlas-com-br/mcp/codeatlas-com-br-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/codeatlas-com-br-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/codeatlas-com-br/mcp/codeatlas-com-br-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/codeatlas-com-br-mcp.yml
- group: auth
  href: https://artifacts.apis.io/codeatlas-com-br/well-known/codeatlas-com-br-analisaai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codeatlas-com-br-analisaai-security.txt
- group: agent
  href: https://artifacts.apis.io/codeatlas-com-br/well-known/codeatlas-com-br-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/codeatlas-com-br-well-known.yml
- group: other
  href: https://artifacts.apis.io/codeatlas-com-br/hosts/codeatlas-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codeatlas-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/codeatlas-com-br/vendors/codeatlas-com-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/codeatlas-com-br-vendors.yml
- group: build
  href: https://artifacts.apis.io/codeatlas-com-br/packages/codeatlas-com-br-packages.yml
  title: ''
  type: SDKs
  url: packages/codeatlas-com-br-packages.yml
- group: build
  href: https://artifacts.apis.io/codeatlas-com-br/packages/codeatlas-com-br-packages.yml
  title: ''
  type: Packages
  url: packages/codeatlas-com-br-packages.yml
- group: auth
  href: https://artifacts.apis.io/codeatlas-com-br/scopes/codeatlas-com-br-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/codeatlas-com-br-scopes.yml
- group: auth
  href: https://artifacts.apis.io/codeatlas-com-br/authentication/codeatlas-com-br-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codeatlas-com-br-authentication.yml
- group: auth
  href: https://artifacts.apis.io/codeatlas-com-br/security/codeatlas-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codeatlas-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://codeatlas.com.br/
- group: docs
  title: ''
  type: Documentation
  url: https://codeatlas.com.br/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://atlas.codeatlas.com.br/docs/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://codeatlas.com.br/en/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/codeatlasdev
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://codeatlas.com.br/en/privacy
- group: company
  title: ''
  type: About
  url: https://codeatlas.com.br/en/about
- group: company
  title: ''
  type: Careers
  url: https://codeatlas.com.br/en/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/codeatlasdev
- group: start
  title: ''
  type: Sandbox
  url: https://codeatlas.com.br/api/sandbox/v1
- group: other
  href: https://artifacts.apis.io/codeatlas-com-br/privacy/codeatlas-com-br-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/codeatlas-com-br-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/codeatlasdev/agents
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/codeatlasdev/ui
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/codeatlasdev/atlas
created: '2026-11-04'
description: 'CodeAtlas is a Brazilian software startup based in Curitiba, PR that builds a portfolio of products from one idea (context before code): Atlas, an open-source developer platform with a crew of AI coding agents; Koatla, a business operating system; Zelvo, a map-based CRM for field sales; Analisa AI behavioral profile tests; atla.bio link-in-bio and QR codes; and Promptin. It also delivers custom software projects starting from a diagnosis, and publishes a public read-only services API, an OpenAPI contract, MCP and A2A servers, and TypeScript, Python and Go SDKs.'
image: https://codeatlas.com.br/og/pt/home.png
json_schemas:
- name: AgentIdentity
  property_count: 9
  slug: codeatlas-com-br-agent-identity
- name: BatchRequest
  property_count: 1
  slug: codeatlas-com-br-batch-request
- name: BatchResponse
  property_count: 2
  slug: codeatlas-com-br-batch-response
- name: ClientRegistrationResponse
  property_count: 8
  slug: codeatlas-com-br-client-registration-response
- name: ContactRequestInput
  property_count: 6
  slug: codeatlas-com-br-contact-request-input
- name: ExportResponse
  property_count: 1
  slug: codeatlas-com-br-export-response
- name: HealthResponse
  property_count: 3
  slug: codeatlas-com-br-health-response
- name: ServiceAuthResponse
  property_count: 7
  slug: codeatlas-com-br-service-auth-response
- name: ServiceListResponse
  property_count: 3
  slug: codeatlas-com-br-service-list-response
- name: ServiceResponse
  property_count: 1
  slug: codeatlas-com-br-service-response
- name: TokenRequest
  property_count: 6
  slug: codeatlas-com-br-token-request
jsonld:
- class_count: 20
  name: Codeatlas Com Br Context
  property_count: 51
  slug: codeatlas-com-br-context
layout: provider
mcp_servers:
- description: Remote MCP server at codeatlas.com.br over streamable HTTP; 6 tools listed.
  name: CodeAtlas MCP servers
  slug: br-com-codeatlas-mcp
modified: '2026-11-04'
name: CodeAtlas
nav: Providers
network: true
overview: 'CodeAtlas publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Contact API, Discovery API, Exports API, and 2 more. Tagged areas include Company, Software Development, Developer Tools, AI Agents, and MCP.


  The CodeAtlas catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CodeAtlas'' developer surface includes CLI, sandbox, authentication, documentation, getting-started guide, support, and 37 more developer resources.'
plans:
- name: CodeAtlas Plans Pricing
  plan_count: 0
  slug: codeatlas-com-br-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 6
  name: CodeAtlas Rate Limits
  slug: codeatlas-com-br-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: CodeAtlas API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 2
    warn: 4
  slug: codeatlas-com-br-rules
scopes:
- name: CodeAtlas Scopes
  scope_count: 1
  slug: codeatlas-com-br-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 56.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.18
  coverage:
    artifact_dirs: 33
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 35.6
    contract_quality: 75.5
    developer_ergonomics: 67.4
    discoverability: 85.0
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CodeAtlas Authentication
  slug: codeatlas-com-br-authentication
  summary_line: none/oauth2 · 2 schemes
- kind: domain-security
  name: CodeAtlas Domain Security
  slug: codeatlas-com-br-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 8
skills:
- name: codeatlas-agent-auth
  slug: codeatlas-com-br-agent-auth
  url: https://artifacts.apis.io/codeatlas-com-br/skills/codeatlas-com-br-agent-auth.md
- name: codeatlas-agent-integration
  slug: codeatlas-com-br-agent-integration
  url: https://artifacts.apis.io/codeatlas-com-br/skills/codeatlas-com-br-agent-integration.md
- name: codeatlas-catalog-export
  slug: codeatlas-com-br-catalog-export
  url: https://artifacts.apis.io/codeatlas-com-br/skills/codeatlas-com-br-catalog-export.md
- name: codeatlas-cli-sdk
  slug: codeatlas-com-br-cli-sdk
  url: https://artifacts.apis.io/codeatlas-com-br/skills/codeatlas-com-br-cli-sdk.md
- name: codeatlas-contact-request
  slug: codeatlas-com-br-contact-request
  url: https://artifacts.apis.io/codeatlas-com-br/skills/codeatlas-com-br-contact-request.md
- name: codeatlas-mcp
  slug: codeatlas-com-br-mcp
  url: https://artifacts.apis.io/codeatlas-com-br/skills/codeatlas-com-br-mcp.md
- name: codeatlas-sandbox-testing
  slug: codeatlas-com-br-sandbox-testing
  url: https://artifacts.apis.io/codeatlas-com-br/skills/codeatlas-com-br-sandbox-testing.md
- name: codeatlas-service-discovery
  slug: codeatlas-com-br-service-discovery
  url: https://artifacts.apis.io/codeatlas-com-br/skills/codeatlas-com-br-service-discovery.md
slug: codeatlas-com-br
tags:
- Company
- Software Development
- Developer Tools
- AI Agents
- MCP
- Custom Software
- Brazil
website: https://codeatlas.com.br/
---
