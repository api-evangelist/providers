---
access_model:
  confidence: medium
  label: Free public reads; paid Console per operation
  onboarding: self-serve
  pricing: freemium
  public: true
  source:
  - https://altss.com/.well-known/api-onboarding
  - https://docs.altss.com/console/billing
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 72.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 2
  name: Altss Agentic Access
  operation_count: 47
  slug: altss-com-agentic-access
  summary_line: 47 operations · 21 acting · 2 human-in-the-loop
api_count: 3
apis:
- baseURL: https://altss.com/api/v1
  baseurl_source: declared
  description: The Commercial Catalog.json API from Altss, for commercial catalog.json.
  name: Altss Commercial Catalog.json API
  slug: altss-com-commercial-catalog-json-api
- baseURL: https://console.altss.com
  baseurl_source: declared
  description: The Console authorization API from Altss, for console authorization.
  name: Altss Console authorization API
  slug: altss-com-console-authorization-api
- baseURL: https://console.altss.com
  baseurl_source: declared
  description: The Console MCP API from Altss, for console mcp.
  name: Altss Console MCP API
  slug: altss-com-console-mcp-api
- baseURL: https://console.altss.com
  baseurl_source: declared
  description: The Console REST API from Altss, for console rest.
  name: Altss Console REST API
  slug: altss-com-console-rest-api
- baseURL: https://altss.com/api/v1
  baseurl_source: declared
  description: The Data Catalog.json API from Altss, for data catalog.json.
  name: Altss Data Catalog.json API
  slug: altss-com-data-catalog-json-api
- baseURL: https://altss.com/api/v1
  baseurl_source: declared
  description: The Public API from Altss, for public.
  name: Altss Public API
  slug: altss-com-public-api
- baseURL: https://altss.com/api/v1
  baseurl_source: declared
  description: The Public profile batch reads API from Altss, for public profile batch reads. The batch POST is a read-only lookup of public profiles; it changes no data.
  name: Altss Public profile batch reads API
  slug: altss-com-public-profile-batch-reads-api
- baseURL: https://altss.com/api/v1
  baseurl_source: declared
  description: The Sandbox API from Altss, for sandbox.
  name: Altss Sandbox API
  slug: altss-com-sandbox-api
- baseURL: https://altss.com/api/v1
  baseurl_source: declared
  description: The Schemas API from Altss, for schemas.
  name: Altss Schemas API
  slug: altss-com-schemas-api
- baseURL: https://altss.com/api/v1
  baseurl_source: declared
  description: The Task Catalog.json API from Altss, for task catalog.json.
  name: Altss Task Catalog.json API
  slug: altss-com-task-catalog-json-api
artifact_total: 39
common:
- group: start
  href: https://artifacts.apis.io/altss-com/sandbox/altss-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/altss-com-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/altss-com/mcp/altss-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/altss-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/altss-com/agentic-access/altss-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/altss-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/altss-com/plans/altss-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/altss-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/altss-com/rules/altss-com-rules.yml
  title: ''
  type: Spectral
  url: rules/altss-com-rules.yml
- group: design
  href: https://artifacts.apis.io/altss-com/json-ld/altss-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/altss-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/altss-com/vocabulary/altss-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/altss-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/altss-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/altss-com/data-model/altss-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/altss-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/altss-com/conventions/altss-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/altss-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/altss-com/conventions/altss-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/altss-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://altss.com/trust
- group: design
  href: https://artifacts.apis.io/altss-com/errors/altss-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/altss-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/altss-com/conformance/altss-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/altss-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/altss-com/llms/altss-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/altss-com-llms.txt
- group: other
  href: https://artifacts.apis.io/altss-com/a2a/altss-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/altss-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/altss-com/well-known/altss-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/altss-com-security.txt
- group: agent
  href: https://artifacts.apis.io/altss-com/well-known/altss-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/altss-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/altss-com/hosts/altss-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/altss-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/altss-com/vendors/altss-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/altss-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://altss.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://altss.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://altss.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://altss.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://altss.com/press
- group: start
  title: ''
  type: Login
  url: https://altss.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Altssdata
- group: start
  title: ''
  type: DeveloperPortal
  url: https://altss.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/Altssdata/public-client/releases/tag/v0.2.0
- group: company
  title: ''
  type: Blog
  url: https://altss.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.altss.com/getting-started/console
- group: docs
  title: ''
  type: APIReference
  url: https://docs.altss.com/reference/openapi
- group: auth
  href: https://artifacts.apis.io/altss-com/scopes/altss-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/altss-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/altss-com/authentication/altss-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/altss-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/altss-com/security/altss-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/altss-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/altss-com/security/altss-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/altss-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://altss.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.altss.com/
- group: other
  title: ''
  type: APIsJSON
  url: https://altss.com/.well-known/apis.json
- group: start
  title: ''
  type: APIOnboarding
  url: https://altss.com/.well-known/api-onboarding
- group: other
  title: ''
  type: APICatalog
  url: https://altss.com/.well-known/api-catalog
- group: auth
  title: ''
  type: Authentication
  url: https://altss.com/auth.md
- group: commercial
  title: ''
  type: Pricing
  url: https://console.altss.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://altss.com/developers/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.altss.com/console/billing
- group: docs
  title: ''
  type: OpenAPI
  url: https://altss.com/openapi.json
- group: start
  title: ''
  type: Sandbox
  url: https://altss.com/api/v1/sandbox
created: '2026-12-15'
description: 'Altss provides private markets intelligence on family offices, institutional investors and companies for investor research and fundraising. Developers get two API services: free, anonymous public profile search and reads over REST or the Public Profiles MCP server at altss.com/mcp, with a fictional-data sandbox, and Altss Console on console.altss.com, which charges per successful operation over authenticated REST or MCP after the caller checks availability and reviews a quote. Console needs no Intelligence subscription; Intelligence and Altss Data are separately licensed products.'
image: https://altss.com/og/altss-default.png
json_schemas:
- name: AssertionTokenRequest
  property_count: 4
  slug: altss-com-assertion-token-request
- name: AuthorizationCode
  property_count: 6
  slug: altss-com-authorization-code
- name: ClaimTokenRequest
  property_count: 4
  slug: altss-com-claim-token-request
- name: CommercialCatalog
  property_count: 7
  slug: altss-com-commercial-catalog
- name: DataCatalog
  property_count: 8
  slug: altss-com-data-catalog
- name: OAuthTokenResponse
  property_count: 4
  slug: altss-com-oauth-token-response
- name: PublicProfileBatch
  property_count: 2
  slug: altss-com-public-profile-batch
- name: PublicProfileRead
  property_count: 3
  slug: altss-com-public-profile-read
- name: PublicProfileSearch
  property_count: 5
  slug: altss-com-public-profile-search
- name: PublicSchemaDocument
  property_count: 3
  slug: altss-com-public-schema-document
- name: QuoteRequest
  property_count: 2
  slug: altss-com-quote-request
- name: Registration
  property_count: 10
  slug: altss-com-registration
- name: RunRequest
  property_count: 5
  slug: altss-com-run-request
- name: RunResult
  property_count: 15
  slug: altss-com-run-result
- name: SandboxDirectory
  property_count: 14
  slug: altss-com-sandbox-directory
- name: TaskCatalog
  property_count: 7
  slug: altss-com-task-catalog
- name: TokenResponse
  property_count: 5
  slug: altss-com-token-response
jsonld:
- class_count: 120
  name: Altss Com Context
  property_count: 339
  slug: altss-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at altss.com.
  name: Altss MCP servers
  slug: altss-mcp-servers
modified: '2026-12-21'
name: Altss
nav: Providers
network: true
overview: 'Altss publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Commercial Catalog.json API, Console authorization API, Console MCP API, and 7 more. Tagged areas include Company, Private-Market, Data Intelligence, Investor, and Private Markets.


  The Altss catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Altss'' developer surface includes sandbox, pricing, changelog, engineering blog, getting-started guide, API reference, authentication, and 40 more developer resources.'
plans:
- name: Altss Plans Pricing
  plan_count: 2
  slug: altss-com-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Altss API Rules
  rule_count: 61
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 14
  slug: altss-com-rules
scopes:
- name: Altss Scopes
  scope_count: 1
  slug: altss-com-scopes
  summary_line: 1 scope · authorizationCode/x-altss-claim/x-jwt-bearer
score:
  band: strong
  composite: 63.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.78
      facet: regulatory
      mean: 15.1
      score: 47.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.37
  coverage:
    artifact_dirs: 25
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.9
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 76.8
    developer_ergonomics: 59.9
    discoverability: 98.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Altss Authentication
  slug: altss-com-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Altss Domain Security
  slug: altss-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Altss Vulnerability Disclosure
  slug: altss-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: altss-com-console-authorization
  slug: altss-com-console-authorization
  url: https://artifacts.apis.io/altss-com/skills/altss-com-console-authorization.md
- name: altss-com-create-sandbox-key
  slug: altss-com-create-sandbox-key
  url: https://artifacts.apis.io/altss-com/skills/altss-com-create-sandbox-key.md
- name: altss-com-run-intelligence-table
  slug: altss-com-run-intelligence-table
  url: https://artifacts.apis.io/altss-com/skills/altss-com-run-intelligence-table.md
slug: altss-com
tags:
- Company
- Private-Market
- Data Intelligence
- Investor
- Private Markets
- Family Offices
- Institutional Investors
- Investor Research
- MCP
website: https://altss.com
---
