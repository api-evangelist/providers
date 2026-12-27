---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: true
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: LivaGlow Agentic Access
  operation_count: 23
  slug: livaglow-de-agentic-access
  summary_line: 23 operations
api_count: 1
apis:
- baseURL: https://livaglow.de
  baseurl_source: declared
  description: Public pages, also available as Markdown
  name: LivaGlow Content API
  slug: livaglow-de-content-api
- baseURL: https://livaglow.de
  baseurl_source: declared
  description: Machine-readable site descriptions
  name: LivaGlow Discovery API
  slug: livaglow-de-discovery-api
- baseURL: https://livaglow.de
  baseurl_source: declared
  description: Product data for Google Merchant Center and OpenAI/ChatGPT Shopping
  name: LivaGlow Feeds API
  slug: livaglow-de-feeds-api
- baseURL: https://livaglow.de/api/mcp
  baseurl_source: declared
  description: Read-only remote Model Context Protocol server (Streamable HTTP, JSON-RPC 2.0, no authentication) at https://livaglow.de/api/mcp, registered in the MCP Registry as de.livaglow/livaglow-shop
  name: LivaGlow MCP API
  slug: livaglow-de-mcp-api
- baseURL: https://livaglow.de
  baseurl_source: declared
  description: Health
  name: LivaGlow Status API
  slug: livaglow-de-status-api
artifact_total: 17
common:
- group: operate
  href: https://artifacts.apis.io/livaglow-de/rate-limits/livaglow-de-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/livaglow-de-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/livaglow-de/json-ld/livaglow-de-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/livaglow-de-context.jsonld
- group: design
  href: https://artifacts.apis.io/livaglow-de/data-model/livaglow-de-data-model.yml
  title: ''
  type: DataModel
  url: data-model/livaglow-de-data-model.yml
- group: operate
  href: https://artifacts.apis.io/livaglow-de/changelog/livaglow-de-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/livaglow-de-changelog.yml
- group: design
  href: https://artifacts.apis.io/livaglow-de/conventions/livaglow-de-conventions.yml
  title: ''
  type: Conventions
  url: conventions/livaglow-de-conventions.yml
- group: auth
  href: https://artifacts.apis.io/livaglow-de/authentication/livaglow-de-authentication.yml
  title: ''
  type: Authentication
  url: authentication/livaglow-de-authentication.yml
- group: design
  href: https://artifacts.apis.io/livaglow-de/lifecycle/livaglow-de-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/livaglow-de-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/livaglow-de/errors/livaglow-de-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/livaglow-de-error-codes.yml
- group: design
  href: https://artifacts.apis.io/livaglow-de/errors/livaglow-de-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/livaglow-de-problem-types.yml
- group: build
  href: https://artifacts.apis.io/livaglow-de/mcp/livaglow-de-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/livaglow-de-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/livaglow-de/mcp/livaglow-de-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/livaglow-de-mcp.yml
- group: build
  href: https://artifacts.apis.io/livaglow-de/integrations/livaglow-de-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/livaglow-de-integration-edges.yml
- group: docs
  title: ''
  type: APIReference
  url: https://livaglow.de/llms.txt
- group: other
  href: https://artifacts.apis.io/livaglow-de/capabilities/livaglow-de-capability-edges.yml
  title: LivaGlow Business Capability Map
  type: X-CapabilityMap
  url: capabilities/livaglow-de-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/livaglow-de/agentic-access/livaglow-de-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/livaglow-de-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/livaglow-de/rules/livaglow-de-rules.yml
  title: ''
  type: Spectral
  url: rules/livaglow-de-rules.yml
- group: design
  href: https://artifacts.apis.io/livaglow-de/vocabulary/livaglow-de-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/livaglow-de-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/livaglow-de/security/livaglow-de-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/livaglow-de-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/livaglow-de/conformance/livaglow-de-conformance.yml
  title: ''
  type: Conformance
  url: conformance/livaglow-de-conformance.yml
- group: agent
  href: https://artifacts.apis.io/livaglow-de/llms/livaglow-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/livaglow-de-llms.txt
- group: auth
  href: https://artifacts.apis.io/livaglow-de/well-known/livaglow-de-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/livaglow-de-security.txt
- group: agent
  href: https://artifacts.apis.io/livaglow-de/well-known/livaglow-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/livaglow-de-well-known.yml
- group: other
  href: https://artifacts.apis.io/livaglow-de/hosts/livaglow-de-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/livaglow-de-hosts.yml
- group: other
  href: https://artifacts.apis.io/livaglow-de/vendors/livaglow-de-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/livaglow-de-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://livaglow.de/datenschutz
- group: auth
  href: https://artifacts.apis.io/livaglow-de/security/livaglow-de-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/livaglow-de-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/livaglow-de/security/livaglow-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/livaglow-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://livaglow.de/
- group: docs
  title: ''
  type: Documentation
  url: https://livaglow.de/docs/api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://livaglow.de/agb
- group: other
  title: ''
  type: APIsJSON
  url: https://livaglow.de/apis.json
- group: operate
  title: ''
  type: StatusPage
  url: https://livaglow.de/status
- group: operate
  title: ''
  type: Support
  url: https://livaglow.de/faq
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://livaglow.de/.well-known/agent-skills/index.json
created: '2026-11-17'
description: LivaGlow is a German shop for personalised ceramic mugs (with T-shirts and hoodies designed on the website), offering a 3D web designer with templates and AI-assisted design. For agents it publishes a public, read-only, unauthenticated surface - product feeds, Markdown versions of every page, discovery files and a remote MCP server at https://livaglow.de/api/mcp that prices mugs, estimates delivery, searches the FAQ and builds design links. There is no order API; purchases are completed by the customer in the browser.
image: https://livaglow.de/opengraph-image?824d7bc75bc20adf
json_schemas:
- name: HealthStatus
  property_count: 2
  slug: livaglow-de-health-status
- name: JsonRpcErrorResponse
  property_count: 3
  slug: livaglow-de-json-rpc-error-response
- name: JsonRpcRequest
  property_count: 4
  slug: livaglow-de-json-rpc-request
- name: JsonRpcResult
  property_count: 3
  slug: livaglow-de-json-rpc-result
jsonld:
- class_count: 5
  name: Livaglow De Context
  property_count: 11
  slug: livaglow-de-context
layout: provider
mcp_servers:
- description: Remote MCP server at livaglow.de; 11 tools listed.
  name: LivaGlow MCP server
  slug: livaglow-mcp-server
modified: '2026-12-21'
name: LivaGlow
nav: Providers
network: true
overview: 'LivaGlow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Content API, Discovery API, Feeds API, and 2 more. Tagged areas include E-Commerce, Custom Print, German, Small Business, and Mug Design.


  The LivaGlow catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LivaGlow''s developer surface includes changelog, authentication, API reference, documentation, support, and 29 more developer resources.'
random_paper: 35
rate_limits:
- limit_count: 2
  name: LivaGlow Rate Limits
  slug: livaglow-de-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: LivaGlow API Rules
  rule_count: 60
  severity_counts:
    error: 50
    hint: 0
    info: 4
    warn: 6
  slug: livaglow-de-rules
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 37.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.92
  coverage:
    artifact_dirs: 25
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.7
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 30.0
    developer_ergonomics: 38.8
    discoverability: 85.0
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.2
  provenance:
    agentic_access: first-party
    conformance: derived
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/livaglow-de/livaglow-de-2026-12-08T224947.png
security:
- kind: authentication
  name: LivaGlow Authentication
  slug: livaglow-de-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: LivaGlow Domain Security
  slug: livaglow-de-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: LivaGlow Vulnerability Disclosure
  slug: livaglow-de-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: livaglow-de
tags:
- E-Commerce
- Custom Print
- German
- Small Business
- Mug Design
website: https://livaglow.de/
---
