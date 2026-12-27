---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 2
  name: InternetData Agentic Access
  operation_count: 22
  slug: internetdata-io-agentic-access
  summary_line: 22 operations · 8 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.internetdata.io
  baseurl_source: declared
  description: Look up what every InternetData database says about one IPv4 or IPv6 address, an AS number or a domain, or a batch of them. A free API key answers core fields on its monthly quota; a paid Data key ret
  name: InternetData Lookup API
  slug: internetdata-io-lookup-api
- baseURL: https://api.internetdata.io
  baseurl_source: declared
  description: Answers what the presented key is, what plan is behind it, and what has been spent against that plan's allowance in the current window.
  name: InternetData Entitlement API
  slug: internetdata-io-entitlement-api
- baseURL: https://internetdata.io
  baseurl_source: declared
  description: Who the credential belongs to, and what it may do.
  name: InternetData Account API
  slug: internetdata-io-account-api
- baseURL: https://internetdata.io
  baseurl_source: declared
  description: Creating, listing and rotating credentials.
  name: InternetData API keys API
  slug: internetdata-io-api-keys-api
- baseURL: https://internetdata.io
  baseurl_source: declared
  description: Obtaining and revoking tokens.
  name: InternetData Authorization API
  slug: internetdata-io-authorization-api
- baseURL: https://internetdata.io
  baseurl_source: declared
  description: Download IP database files and fetch their checksums.
  name: InternetData Database API
  slug: internetdata-io-database-api
- baseURL: https://internetdata.io
  baseurl_source: declared
  description: 'The current database API. Authenticate with an API key carrying the `db.download` scope, presented any of three ways: `Authorization: Bearer <key>`, `X-Api-Key: <key>`, or `?apikey=<key>`. They are th'
  name: InternetData Database v2 API
  slug: internetdata-io-database-v2-api
- baseURL: https://internetdata.io
  baseurl_source: declared
  description: The organization it is scoped to.
  name: InternetData Organization API
  slug: internetdata-io-organization-api
artifact_total: 32
asyncapis:
- description: ''
  name: Internetdata Io Webhooks
  slug: internetdata-io-webhooks
common:
- group: other
  title: ''
  type: Leadership
  url: https://internetdata.io/carriers/am/team
- group: other
  href: https://artifacts.apis.io/internetdata-io/capabilities/internetdata-io-capability-edges.yml
  title: InternetData Business Capability Map
  type: CapabilityMap
  url: capabilities/internetdata-io-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/internetdata-io/well-known/internetdata-io-s3-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/internetdata-io-s3-security.txt
- group: build
  href: https://artifacts.apis.io/internetdata-io/integrations/internetdata-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/internetdata-io-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/internetdata-io/rate-limits/internetdata-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/internetdata-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/internetdata-io/plans/internetdata-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/internetdata-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/internetdata-io/mcp/internetdata-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/internetdata-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/internetdata-io/mcp/internetdata-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/internetdata-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/internetdata-io/well-known/internetdata-io-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/internetdata-io-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/internetdata-io/well-known/internetdata-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/internetdata-io-api-security.txt
- group: build
  href: https://artifacts.apis.io/internetdata-io/packages/internetdata-io-packages.yml
  title: ''
  type: SDKs
  url: packages/internetdata-io-packages.yml
- group: build
  href: https://artifacts.apis.io/internetdata-io/packages/internetdata-io-packages.yml
  title: ''
  type: Packages
  url: packages/internetdata-io-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/internetdata/cli/releases
- group: agent
  href: https://artifacts.apis.io/internetdata-io/agentic-access/internetdata-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/internetdata-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/internetdata-io/rules/internetdata-io-rules.yml
  title: ''
  type: Spectral
  url: rules/internetdata-io-rules.yml
- group: design
  href: https://artifacts.apis.io/internetdata-io/json-ld/internetdata-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/internetdata-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/internetdata-io/vocabulary/internetdata-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/internetdata-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/internetdata-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/internetdata-io/asyncapi/internetdata-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/internetdata-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/internetdata-io/data-model/internetdata-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/internetdata-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/internetdata-io/cli/internetdata-io-cli.yml
  title: ''
  type: CLI
  url: cli/internetdata-io-cli.yml
- group: auth
  title: ''
  type: Security
  url: https://internetdata.io/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/internetdata-io/authentication/internetdata-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/internetdata-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/internetdata-io/errors/internetdata-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/internetdata-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/internetdata-io/conformance/internetdata-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/internetdata-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/internetdata-io/llms/internetdata-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/internetdata-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/internetdata-io/well-known/internetdata-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/internetdata-io-security.txt
- group: auth
  href: https://artifacts.apis.io/internetdata-io/well-known/internetdata-io-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/internetdata-io-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/internetdata-io/well-known/internetdata-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/internetdata-io-app-security.txt
- group: agent
  href: https://artifacts.apis.io/internetdata-io/well-known/internetdata-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/internetdata-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/internetdata-io/hosts/internetdata-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/internetdata-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://internetdata.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://internetdata.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://internetdata.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.internetdata.io/auth/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/internetdata
- group: company
  title: ''
  type: Blog
  url: https://internetdata.io/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.internetdata.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.internetdata.io/api
- group: auth
  href: https://artifacts.apis.io/internetdata-io/security/internetdata-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/internetdata-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/internetdata-io/security/internetdata-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/internetdata-io-domain-security.yml
- group: company
  title: ''
  type: About
  url: https://internetdata.io/about
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://internetdata.io/dpa
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.internetdata.io
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.internetdata.io/api
- group: start
  title: ''
  type: SignUp
  url: https://app.internetdata.io/auth/signup
- group: operate
  title: ''
  type: Support
  url: https://internetdata.io/contact
- group: other
  title: ''
  type: APIsJSON
  url: https://internetdata.io/.well-known/apis.json
- group: other
  title: ''
  type: APICatalog
  url: https://internetdata.io/.well-known/api-catalog
- group: build
  title: ''
  type: PostmanCollection
  url: https://s3.internetdata.io/internetdata-public/openapi/postman.json
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.internetdata.io/api/rate-limits
- group: other
  title: ''
  type: Playground
  url: https://docs.internetdata.io/api/lookup/lookupIp
- group: company
  title: ''
  type: Website
  url: https://internetdata.io/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/internetdata/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/internetdata/openai-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/internetdata/claude-plugin
created: '2026-11-12'
description: InternetData provides IP intelligence databases covering geolocation, anonymity, ownership, network and service data for IP addresses, AS numbers, and domain names. Their licensed datasets include VPN, proxy, CDN, and carrier IP information, serving large vendors and security teams. The platform offers daily updates, multiple data formats, and a developer portal with API documentation.
image: https://internetdata.io/opengraph-image.jpg
json_schemas:
- name: AsnLookupResponse
  property_count: 26
  slug: internetdata-io-asn-lookup-response
- name: BatchLookupRequest
  property_count: 3
  slug: internetdata-io-batch-lookup-request
- name: BatchLookupResponse
  property_count: 2
  slug: internetdata-io-batch-lookup-response
- name: DatabaseMetadata
  property_count: 9
  slug: internetdata-io-database-metadata
- name: Database
  property_count: 11
  slug: internetdata-io-database
- name: DomainLookupResponse
  property_count: 13
  slug: internetdata-io-domain-lookup-response
- name: Download
  property_count: 11
  slug: internetdata-io-download
- name: Entitlement
  property_count: 4
  slug: internetdata-io-entitlement
- name: LookupResponse
  property_count: 45
  slug: internetdata-io-lookup-response
- name: OauthMetadata
  property_count: 14
  slug: internetdata-io-oauth-metadata
- name: TokenRequest
  property_count: 8
  slug: internetdata-io-token-request
- name: TokenResponse
  property_count: 7
  slug: internetdata-io-token-response
jsonld:
- class_count: 37
  name: Internetdata Io Context
  property_count: 91
  slug: internetdata-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.internetdata.io requiring OAuth; 9 tools listed.
  name: InternetData MCP Server
  slug: internetdata-mcp-server
modified: '2026-12-06'
name: InternetData
nav: Providers
network: true
overview: 'InternetData publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Lookup API, Entitlement API, Account API, and 5 more. Tagged areas include Company, IP Intelligence, Data Licensing, Geolocation, and Network Security.


  The InternetData catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  InternetData''s developer surface includes changelog, CLI, authentication, pricing, engineering blog, documentation, API reference, and 49 more developer resources.'
plans:
- name: InternetData Plans Pricing
  plan_count: 3
  slug: internetdata-io-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 6
  name: InternetData Rate Limits
  slug: internetdata-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: InternetData API Rules
  rule_count: 67
  severity_counts:
    error: 54
    hint: 0
    info: 3
    warn: 10
  slug: internetdata-io-rules
score:
  band: exemplar
  composite: 70.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.56
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 76.5
    developer_ergonomics: 85.5
    discoverability: 93.3
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 70.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/internetdata-io/internetdata-io-2026-12-08T220952.png
security:
- kind: authentication
  name: InternetData Authentication
  slug: internetdata-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: InternetData Domain Security
  slug: internetdata-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: InternetData Vulnerability Disclosure
  slug: internetdata-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: internetdata-io-authorization-flow
  slug: internetdata-io-authorization-flow
  url: https://artifacts.apis.io/internetdata-io/skills/internetdata-io-authorization-flow.md
- name: internetdata-io-manage-api-keys
  slug: internetdata-io-manage-api-keys
  url: https://artifacts.apis.io/internetdata-io/skills/internetdata-io-manage-api-keys.md
slug: internetdata-io
tags:
- Company
- IP Intelligence
- Data Licensing
- Geolocation
- Network Security
website: https://internetdata.io/
---
