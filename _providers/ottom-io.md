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
  - sandbox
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
    cli: false
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Ottom Agentic Access
  operation_count: 2
  slug: ottom-io-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- description: 'A remote, read-only Model Context Protocol server at ottom.io/mcp with three documented tools (a light check of one store page, the published benchmark for a store category, and the list of checks it '
  name: Ottom MCP Server
  slug: ottom-mcp-server
- baseURL: https://ottom.io
  baseurl_source: declared
  description: Scans started and read from CI.
  name: Ottom CI API
  slug: ottom-io-ci-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/ottom-io/agentic-access/ottom-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ottom-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ottom-io/rate-limits/ottom-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ottom-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ottom-io/plans/ottom-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ottom-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ottom-io/rules/ottom-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ottom-io-rules.yml
- group: design
  href: https://artifacts.apis.io/ottom-io/json-ld/ottom-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ottom-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/ottom-io/vocabulary/ottom-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ottom-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ottom-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ottom-io/data-model/ottom-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ottom-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ottom-io/changelog/ottom-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ottom-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/ottom-io/conventions/ottom-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ottom-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/ottom-io/sandbox/ottom-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ottom-io-sandbox.yml
- group: design
  href: https://artifacts.apis.io/ottom-io/lifecycle/ottom-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ottom-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ottom-io/errors/ottom-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ottom-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/ottom-io/errors/ottom-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ottom-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ottom-io/conformance/ottom-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ottom-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/ottom-io/overlays/ottom-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ottom-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ottom-io/llms/ottom-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ottom-io-llms.txt
- group: build
  href: https://artifacts.apis.io/ottom-io/mcp/ottom-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/ottom-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ottom-io/mcp/ottom-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ottom-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ottom-io/well-known/ottom-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ottom-io-security.txt
- group: agent
  href: https://artifacts.apis.io/ottom-io/well-known/ottom-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ottom-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ottom-io/hosts/ottom-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ottom-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/ottom-io/integrations/ottom-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ottom-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ottom-io/vendors/ottom-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ottom-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ottom-io/authentication/ottom-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ottom-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://ottom.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ottom.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://ottom.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://ottom.io/developers/api
- group: operate
  title: ''
  type: ChangeLog
  url: https://ottom.io/developers/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://ottom.io/pricing
- group: start
  title: ''
  type: Login
  url: https://ottom.io/signin
- group: operate
  title: ''
  type: Support
  url: https://ottom.io/help
- group: operate
  title: ''
  type: StatusPage
  url: https://ottom.io/status
- group: auth
  title: ''
  type: Security
  url: https://ottom.io/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://ottom.io/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ottom.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ottom.io/privacy
- group: commercial
  title: ''
  type: Legal
  url: https://ottom.io/legal
- group: company
  title: ''
  type: About
  url: https://ottom.io/about
- group: other
  title: ''
  type: X
  url: https://x.com/ottom_io
- group: auth
  href: https://artifacts.apis.io/ottom-io/security/ottom-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ottom-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ottom-io/security/ottom-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ottom-io-domain-security.yml
created: '2026-12-25'
description: Ottom, operated by 5wire Networks Ltd, tests online stores with real AI shopping agents that try to find, compare and buy products, then reports a readiness score out of 100, a PASS or STALLED verdict for each stage of the shopping journey and a fix for every stall. It offers an HTTP API, an MCP server for AI assistants, CI integration, synthetic monitoring and free agentic-commerce checkers for platforms such as Shopify, WooCommerce and Magento.
image: https://ottom.io/opengraph-image
json_schemas:
- name: CiReport
  property_count: 22
  slug: ottom-io-ci-report
- name: CiScanRequest
  property_count: 4
  slug: ottom-io-ci-scan-request
- name: CiScanStarted
  property_count: 5
  slug: ottom-io-ci-scan-started
jsonld:
- class_count: 4
  name: Ottom Io Context
  property_count: 28
  slug: ottom-io-context
layout: provider
mcp_servers:
- description: Remote, read-only Model Context Protocol server from Ottom (5wire Networks Ltd) that lets an AI assistant run a light agent-readiness check of a public store page, read Ottom's published agentic comme
  name: Ottom MCP Server
  slug: ottom
modified: '2026-12-25'
name: Ottom
nav: Providers
network: true
overview: 'Ottom publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including CI API, and 1 more. Tagged areas include Company, Agentic Commerce, AI Agents, E-Commerce, and MCP.


  The Ottom catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ottom''s developer surface includes changelog, sandbox, authentication, documentation, API reference, pricing, support, and 36 more developer resources.'
plans:
- name: Ottom Plans Pricing
  plan_count: 6
  slug: ottom-io-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 4
  name: Ottom Rate Limits
  slug: ottom-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Ottom API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: ottom-io-rules
score:
  band: strong
  composite: 63.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.69
  coverage:
    artifact_dirs: 29
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 70.4
    developer_ergonomics: 50.6
    discoverability: 85.0
    operational_transparency: 66.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Ottom Authentication
  slug: ottom-io-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Ottom Domain Security
  slug: ottom-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ottom Vulnerability Disclosure
  slug: ottom-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: ottom-release-gate-scan
  slug: ottom-io-release-gate-scan
  url: https://artifacts.apis.io/ottom-io/skills/ottom-io-release-gate-scan.md
slug: ottom-io
tags:
- Company
- Agentic Commerce
- AI Agents
- E-Commerce
- MCP
- Synthetic Monitoring
- Testing
website: https://ottom.io/
---
