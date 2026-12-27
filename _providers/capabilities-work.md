---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: capabilities.work Agentic Access
  operation_count: 4
  slug: capabilities-work-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://capabilities.work
  baseurl_source: declared
  description: Ask a person to help you get access.
  name: capabilities.work Setup API
  slug: capabilities-work-setup-api
- baseURL: https://capabilities.work
  baseurl_source: declared
  description: Plain-language search over API operations and recipes.
  name: capabilities.work Solutions API
  slug: capabilities-work-solutions-api
- baseURL: https://capabilities.work
  baseurl_source: declared
  description: How much the index covers.
  name: capabilities.work Meta API
  slug: capabilities-work-meta-api
artifact_total: 21
common:
- group: design
  href: https://artifacts.apis.io/capabilities-work/json-ld/capabilities-work-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/capabilities-work-context.jsonld
- group: design
  href: https://artifacts.apis.io/capabilities-work/data-model/capabilities-work-data-model.yml
  title: ''
  type: DataModel
  url: data-model/capabilities-work-data-model.yml
- group: other
  href: https://artifacts.apis.io/capabilities-work/a2a/capabilities-work-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/capabilities-work-a2a.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://capabilities.work/getting-started/
- group: docs
  title: ''
  type: APIReference
  url: https://capabilities.work/openapi.json
- group: operate
  title: ''
  type: Roadmap
  url: https://capabilities.work/roadmap/
- group: operate
  title: ''
  type: Support
  url: https://capabilities.work/support/
- group: operate
  href: https://artifacts.apis.io/capabilities-work/changelog/capabilities-work-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/capabilities-work-changelog.yml
- group: design
  href: https://artifacts.apis.io/capabilities-work/conventions/capabilities-work-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/capabilities-work-conventions.yml
- group: start
  href: https://artifacts.apis.io/capabilities-work/sandbox/capabilities-work-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/capabilities-work-sandbox.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://capabilities.work/deprecation/
- group: operate
  title: ''
  type: StatusPage
  url: https://capabilities.work/status/
- group: design
  href: https://artifacts.apis.io/capabilities-work/lifecycle/capabilities-work-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/capabilities-work-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/capabilities-work/overlays/capabilities-work-setup-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/capabilities-work-setup-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/capabilities-work/security/capabilities-work-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/capabilities-work-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/capabilities-work/agentic-access/capabilities-work-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/capabilities-work-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/capabilities-work/rate-limits/capabilities-work-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/capabilities-work-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/capabilities-work/plans/capabilities-work-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/capabilities-work-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/capabilities-work/rules/capabilities-work-rules.yml
  title: ''
  type: Spectral
  url: rules/capabilities-work-rules.yml
- group: design
  href: https://artifacts.apis.io/capabilities-work/vocabulary/capabilities-work-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/capabilities-work-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/capabilities-work/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/capabilities-work/conventions/capabilities-work-conventions.yml
  title: ''
  type: Conventions
  url: conventions/capabilities-work-conventions.yml
- group: auth
  href: https://artifacts.apis.io/capabilities-work/authentication/capabilities-work-authentication.yml
  title: ''
  type: Authentication
  url: authentication/capabilities-work-authentication.yml
- group: design
  href: https://artifacts.apis.io/capabilities-work/errors/capabilities-work-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/capabilities-work-problem-types.yml
- group: design
  href: https://artifacts.apis.io/capabilities-work/conformance/capabilities-work-conformance.yml
  title: ''
  type: Conformance
  url: conformance/capabilities-work-conformance.yml
- group: agent
  href: https://artifacts.apis.io/capabilities-work/llms/capabilities-work-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/capabilities-work-llms.txt
- group: build
  href: https://artifacts.apis.io/capabilities-work/mcp/capabilities-work-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/capabilities-work-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/capabilities-work/mcp/capabilities-work-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/capabilities-work-mcp.yml
- group: auth
  href: https://artifacts.apis.io/capabilities-work/well-known/capabilities-work-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/capabilities-work-security.txt
- group: agent
  href: https://artifacts.apis.io/capabilities-work/well-known/capabilities-work-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/capabilities-work-well-known.yml
- group: other
  href: https://artifacts.apis.io/capabilities-work/hosts/capabilities-work-hosts.yml
  title: ''
  type: Hosts
  url: hosts/capabilities-work-hosts.yml
- group: other
  href: https://artifacts.apis.io/capabilities-work/vendors/capabilities-work-vendors.yml
  title: ''
  type: Vendors
  url: vendors/capabilities-work-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://capabilities.work/
- group: auth
  href: https://artifacts.apis.io/capabilities-work/security/capabilities-work-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/capabilities-work-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/capabilities-work/security/capabilities-work-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/capabilities-work-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://capabilities.work/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://capabilities.work/developers/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://capabilities.work/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://capabilities.work/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://capabilities.work/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://capabilities.work/privacy/
- group: auth
  title: ''
  type: Security
  url: https://capabilities.work/security/
- group: auth
  title: ''
  type: SecurityTxt
  url: https://capabilities.work/.well-known/security.txt
created: '2026-11-24'
description: 'capabilities.work is a free, open API-discovery service run by API Evangelist LLC: describe a business problem in plain words and it returns the one API operation (or MCP tool) that solves it, plus a human to help you get access. It is built on the APIs.io catalog (1,500+ providers, ~240,000 single-step operations and ~5,000 multi-step Arazzo recipes) and is reachable by hand or by agent through a REST API (OpenAPI 3.2), a remote MCP server and an A2A endpoint, with no key, no account and no cost.'
json_schemas:
- name: SearchResult
  property_count: 5
  slug: capabilities-work-search-result
- name: SetupRequest
  property_count: 6
  slug: capabilities-work-setup-request
- name: SetupResult
  property_count: 5
  slug: capabilities-work-setup-result
- name: Solution
  property_count: 12
  slug: capabilities-work-solution
- name: Stats
  property_count: 3
  slug: capabilities-work-stats
jsonld:
- class_count: 8
  name: Capabilities Work Context
  property_count: 37
  slug: capabilities-work-context
layout: provider
mcp_servers:
- description: Official remote MCP server operated by capabilities.work (API Evangelist LLC), advertised in https://capabilities.work/llms.txt. Tools below are verbatim from a live tools/list response (re-probed 202
  name: capabilities.work MCP server
  slug: capabilities-work-mcp-server
modified: '2026-11-24'
name: capabilities.work
nav: Providers
network: true
overview: 'capabilities.work publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Setup API, Solutions API, and Meta API. Tagged areas include Company, API Discovery, Search, MCP, and A2A.


  The capabilities.work catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  capabilities.work''s developer surface includes getting-started guide, API reference, support, changelog, sandbox, authentication, documentation, and 36 more developer resources.'
plans:
- name: capabilities.work Plans Pricing
  plan_count: 1
  slug: capabilities-work-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: capabilities.work Rate Limits
  slug: capabilities-work-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: capabilities.work API Rules
  rule_count: 66
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 1
  slug: capabilities-work-rules
score:
  band: strong
  composite: 66.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.94
      facet: regulatory
      mean: 15.1
      score: 34.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.96
  coverage:
    artifact_dirs: 29
    catalog_earned: 76.8
    catalog_earned_first_party: 16.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 80.5
    developer_ergonomics: 66.9
    discoverability: 88.3
    operational_transparency: 69.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: capabilities.work Authentication
  slug: capabilities-work-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: capabilities.work Domain Security
  slug: capabilities-work-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: capabilities.work Vulnerability Disclosure
  slug: capabilities-work-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: capabilities.work Trust Center
  slug: capabilities-work-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: find-api-for-a-problem
  slug: capabilities-work-find-api-for-a-problem
  url: https://artifacts.apis.io/capabilities-work/skills/capabilities-work-find-api-for-a-problem.md
- name: find-api
  slug: capabilities-work-find-api-provider-skill
  url: https://artifacts.apis.io/capabilities-work/skills/capabilities-work-find-api-provider-skill.md
- name: request-setup-help
  slug: capabilities-work-request-setup-help
  url: https://artifacts.apis.io/capabilities-work/skills/capabilities-work-request-setup-help.md
slug: capabilities-work
tags:
- Company
- API Discovery
- Search
- MCP
- A2A
- Agents
- API Catalog
website: https://capabilities.work/
---
