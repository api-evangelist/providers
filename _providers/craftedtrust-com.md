---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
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
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: CraftedTrust Agentic Access
  operation_count: 8
  slug: craftedtrust-com-agentic-access
  summary_line: 8 operations · 1 acting
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP JSON-RPC) documented at craftedtrust.com/api-docs as the MCP endpoint; anonymous initialize returns serverInfo CraftedTrust 1.0.0 and tools/list returns four tools (
  name: CraftedTrust MCP Server
  slug: craftedtrust-mcp-server
- baseURL: https://mcp.craftedtrust.com
  baseurl_source: declared
  conformant_ops: 1
  description: MCP discovery and MCP trust checks
  name: CraftedTrust MCP API
  slug: craftedtrust-com-mcp-api
- baseURL: https://mcp.craftedtrust.com
  baseurl_source: declared
  conformant_ops: 0
  description: Public registry and trust data
  name: CraftedTrust Public API
  slug: craftedtrust-com-public-api
- baseURL: https://mcp.craftedtrust.com
  baseurl_source: declared
  description: The Publisher API from CraftedTrust — 1 operation(s) for publisher.
  name: CraftedTrust Publisher API
  slug: craftedtrust-com-publisher-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/craftedtrust-com/agentic-access/craftedtrust-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/craftedtrust-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/craftedtrust-com/rules/craftedtrust-com-rules.yml
  title: ''
  type: Spectral
  url: rules/craftedtrust-com-rules.yml
- group: design
  href: https://artifacts.apis.io/craftedtrust-com/json-ld/craftedtrust-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/craftedtrust-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/craftedtrust-com/vocabulary/craftedtrust-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/craftedtrust-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/craftedtrust-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/craftedtrust-com/data-model/craftedtrust-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/craftedtrust-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/craftedtrust-com/errors/craftedtrust-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/craftedtrust-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/craftedtrust-com/conformance/craftedtrust-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/craftedtrust-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/craftedtrust-com/overlays/craftedtrust-com-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/craftedtrust-com-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/craftedtrust-com/mcp/craftedtrust-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/craftedtrust-com-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/craftedtrust-com/well-known/craftedtrust-com-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/craftedtrust-com-mcp-security.txt
- group: operate
  href: https://artifacts.apis.io/craftedtrust-com/rate-limits/craftedtrust-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/craftedtrust-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/craftedtrust-com/plans/craftedtrust-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/craftedtrust-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/craftedtrust-com/conventions/craftedtrust-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/craftedtrust-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://craftedtrust.com/vulnerability-disclosure/
- group: design
  href: https://artifacts.apis.io/craftedtrust-com/lifecycle/craftedtrust-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/craftedtrust-com-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/craftedtrust-com/a2a/craftedtrust-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/craftedtrust-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/craftedtrust-com/mcp/craftedtrust-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/craftedtrust-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/craftedtrust-com/well-known/craftedtrust-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/craftedtrust-com-security.txt
- group: agent
  href: https://artifacts.apis.io/craftedtrust-com/well-known/craftedtrust-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/craftedtrust-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/craftedtrust-com/hosts/craftedtrust-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/craftedtrust-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/craftedtrust-com/vendors/craftedtrust-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/craftedtrust-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/craftedtrust-com/packages/craftedtrust-com-packages.yml
  title: ''
  type: SDKs
  url: packages/craftedtrust-com-packages.yml
- group: build
  href: https://artifacts.apis.io/craftedtrust-com/packages/craftedtrust-com-packages.yml
  title: ''
  type: Packages
  url: packages/craftedtrust-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/craftedtrust-com/security/craftedtrust-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/craftedtrust-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/craftedtrust-com/security/craftedtrust-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/craftedtrust-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://craftedtrust.com/
- group: docs
  title: ''
  type: APIReference
  url: https://craftedtrust.com/api-docs/
- group: operate
  title: ''
  type: StatusPage
  url: https://craftedtrust.com/status/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://craftedtrust.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://craftedtrust.com/privacy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://craftedtrust.com/trust-center/
- group: company
  title: ''
  type: About
  url: https://craftedtrust.com/about/
- group: commercial
  href: https://artifacts.apis.io/craftedtrust-com/terms/craftedtrust-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/craftedtrust-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/craftedtrust-com/privacy/craftedtrust-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/craftedtrust-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/craftedtrust-com/eligibility/craftedtrust-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/craftedtrust-com-eligibility.yml
created: '2026-11-04'
description: CraftedTrust is a free public MCP (Model Context Protocol) server trust registry operated by Cyber Craft Solutions LLC. It lets users search more than 10,000 indexed public MCP servers by URL, package, name or publisher, run a lightweight public scan, and review point-in-time trust signals (endpoint reachability, metadata, transport behavior, auth signals, tool-risk hints and evidence age) before connecting an AI agent. It also publishes a small public REST API for search, server profiles and scans, plus a security checklist and status page.
examples:
- key_count: 3
  name: CraftedTrust Mcp Tools List
  slug: craftedtrust-com-mcp-tools-list
- key_count: 17
  name: CraftedTrust Search Example
  slug: craftedtrust-com-search-example
image: https://craftedtrust.com/images/thumbnail.png
json_schemas:
- name: ScanRequest
  property_count: 1
  slug: craftedtrust-com-scan-request
- name: ScanResponse
  property_count: 7
  slug: craftedtrust-com-scan-response
- name: SearchResponse
  property_count: 7
  slug: craftedtrust-com-search-response
- name: ServerDetail
  property_count: 16
  slug: craftedtrust-com-server-detail
- name: StatsResponse
  property_count: 4
  slug: craftedtrust-com-stats-response
jsonld:
- class_count: 6
  name: Craftedtrust Com Context
  property_count: 25
  slug: craftedtrust-com-context
layout: provider
mcp_servers:
- description: Official remote MCP server operated by CraftedTrust (Cyber Craft Solutions LLC), documented on craftedtrust.com/api-docs as "GET /api/v1/mcp — MCP endpoint". An anonymous JSON-RPC initialize on 2026-1
  name: CraftedTrust MCP Server
  slug: craftedtrust-mcp-server
modified: '2026-11-04'
name: CraftedTrust
nav: Providers
network: true
overview: 'CraftedTrust publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including MCP API, Public API, Publisher API, and 1 more. Tagged areas include Company, MCP, AI Agents, Security, and Trust Registry.


  The CraftedTrust catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CraftedTrust''s developer surface includes API reference and 35 more developer resources.'
plans:
- name: CraftedTrust Plans Pricing
  plan_count: 1
  slug: craftedtrust-com-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 1
  name: CraftedTrust Rate Limits
  slug: craftedtrust-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: CraftedTrust API Rules
  rule_count: 50
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 1
  slug: craftedtrust-com-rules
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.64
  coverage:
    artifact_dirs: 31
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 64.2
    developer_ergonomics: 25.0
    discoverability: 68.3
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.6
  provenance:
    agentic_access: derived
    conformance: first-party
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
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CraftedTrust Authentication
  slug: craftedtrust-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CraftedTrust Domain Security
  slug: craftedtrust-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CraftedTrust Vulnerability Disclosure
  slug: craftedtrust-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: browse-the-trust-registry
  slug: craftedtrust-com-browse-the-trust-registry
  url: https://artifacts.apis.io/craftedtrust-com/skills/craftedtrust-com-browse-the-trust-registry.md
- name: vet-an-mcp-server
  slug: craftedtrust-com-vet-an-mcp-server
  url: https://artifacts.apis.io/craftedtrust-com/skills/craftedtrust-com-vet-an-mcp-server.md
slug: craftedtrust-com
tags:
- Company
- MCP
- AI Agents
- Security
- Trust Registry
- Security Scanning
website: https://craftedtrust.com/
---
