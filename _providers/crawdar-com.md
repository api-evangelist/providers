---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 3
  name: Crawdar Agentic Access
  operation_count: 59
  slug: crawdar-com-agentic-access
  summary_line: 59 operations · 32 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://crawdar.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Account API from Crawdar — 2 operation(s) for account.
  name: Crawdar Account API
  slug: crawdar-com-account-api
- baseURL: https://crawdar.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Graph API from Crawdar — 3 operation(s) for graph.
  name: Crawdar Graph API
  slug: crawdar-com-graph-api
- baseURL: https://crawdar.com
  baseurl_source: declared
  description: The Keys API from Crawdar — 1 operation(s) for keys.
  name: Crawdar Keys API
  slug: crawdar-com-keys-api
- baseURL: https://crawdar.com
  baseurl_source: declared
  description: The Learning API from Crawdar — 2 operation(s) for learning.
  name: Crawdar Learning API
  slug: crawdar-com-learning-api
- baseURL: https://crawdar.com
  baseurl_source: declared
  description: The Lists API from Crawdar — 4 operation(s) for lists.
  name: Crawdar Lists API
  slug: crawdar-com-lists-api
- baseURL: https://crawdar.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Network API from Crawdar — 12 operation(s) for network.
  name: Crawdar Network API
  slug: crawdar-com-network-api
- baseURL: https://crawdar.com
  baseurl_source: declared
  description: The Pain Points API from Crawdar — 1 operation(s) for pain points.
  name: Crawdar Pain Points API
  slug: crawdar-com-pain-points-api
- baseURL: https://crawdar.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Quality Benchmark API from Crawdar — 1 operation(s) for quality benchmark.
  name: Crawdar Quality Benchmark API
  slug: crawdar-com-quality-benchmark-api
- baseURL: https://crawdar.com
  baseurl_source: declared
  description: The Sandbox API from Crawdar — 1 operation(s) for sandbox.
  name: Crawdar Sandbox API
  slug: crawdar-com-sandbox-api
- baseURL: https://crawdar.com
  baseurl_source: declared
  description: The Search API from Crawdar — 1 operation(s) for search.
  name: Crawdar Search API
  slug: crawdar-com-search-api
- baseURL: https://crawdar.com
  baseurl_source: declared
  description: The Searches API from Crawdar — 6 operation(s) for searches.
  name: Crawdar Searches API
  slug: crawdar-com-searches-api
- baseURL: https://crawdar.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Status API from Crawdar — 1 operation(s) for status.
  name: Crawdar Status API
  slug: crawdar-com-status-api
- baseURL: https://crawdar.com
  baseurl_source: declared
  description: The Workspaces API from Crawdar — 4 operation(s) for workspaces.
  name: Crawdar Workspaces API
  slug: crawdar-com-workspaces-api
artifact_total: 33
common:
- group: other
  href: https://artifacts.apis.io/crawdar-com/capabilities/crawdar-com-capability-edges.yml
  title: Crawdar Business Capability Map
  type: CapabilityMap
  url: capabilities/crawdar-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/crawdar-com/agentic-access/crawdar-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/crawdar-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/crawdar-com/rate-limits/crawdar-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crawdar-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/crawdar-com/plans/crawdar-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crawdar-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/crawdar-com/rules/crawdar-com-rules.yml
  title: ''
  type: Spectral
  url: rules/crawdar-com-rules.yml
- group: design
  href: https://artifacts.apis.io/crawdar-com/json-ld/crawdar-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/crawdar-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/crawdar-com/vocabulary/crawdar-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/crawdar-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/crawdar-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/crawdar-com/data-model/crawdar-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/crawdar-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/crawdar-com/conventions/crawdar-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/crawdar-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/crawdar-com/conventions/crawdar-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crawdar-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/crawdar-com/sandbox/crawdar-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/crawdar-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/crawdar-com/authentication/crawdar-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crawdar-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/crawdar-com/lifecycle/crawdar-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/crawdar-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/crawdar-com/lifecycle/crawdar-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/crawdar-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/crawdar-com/errors/crawdar-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/crawdar-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/crawdar-com/conformance/crawdar-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crawdar-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/crawdar-com/overlays/crawdar-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crawdar-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/crawdar-com/llms/crawdar-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crawdar-com-llms.txt
- group: build
  href: https://artifacts.apis.io/crawdar-com/mcp/crawdar-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/crawdar-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/crawdar-com/mcp/crawdar-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/crawdar-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/crawdar-com/well-known/crawdar-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/crawdar-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/crawdar-com/hosts/crawdar-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/crawdar-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/crawdar-com/vendors/crawdar-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/crawdar-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/crawdar-com/security/crawdar-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crawdar-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://crawdar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://crawdar.com/agents
- group: agent
  title: ''
  type: LlmsTxt
  url: https://crawdar.com/llms.txt
- group: operate
  title: ''
  type: StatusPage
  url: https://crawdar.com/status
- group: start
  title: ''
  type: SignUp
  url: https://crawdar.com/beta
- group: operate
  title: ''
  type: Support
  url: mailto:hello@crawdar.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://crawdar.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://crawdar.com/privacy
- group: commercial
  href: https://artifacts.apis.io/crawdar-com/terms/crawdar-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crawdar-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crawdar-com/privacy/crawdar-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crawdar-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crawdar-com/eligibility/crawdar-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crawdar-com-eligibility.yml
created: '2026-11-04'
description: Crawdar (crawdar.com) is a public-web business research tool for AI builders. Its Customer Pain Point Finder surfaces recurring customer complaints in sampled business reviews, searchable by problem category, industry and location, and its Lead List Builder researches companies against an ideal-customer brief with evidence-backed qualified and possible results. Crawdar exposes this to agents through a remote MCP server published in the official MCP Registry as com.crawdar/business-research (https://crawdar.com/api/mcp), a REST API described by an OpenAPI 3.1 contract, an agent skill and an llms.txt guide.
image: https://crawdar.com/og-discovery-2026-09.png
json_schemas:
- name: AgentKeyResponse
  property_count: 4
  slug: crawdar-com-agent-key-response
- name: SearchJobEnvelope
  property_count: 11
  slug: crawdar-com-search-job-envelope
- name: SearchJobPage
  property_count: 13
  slug: crawdar-com-search-job-page
- name: SearchJobRequest
  property_count: 7
  slug: crawdar-com-search-job-request
- name: SearchRequest
  property_count: 5
  slug: crawdar-com-search-request
- name: SearchResponse
  property_count: 9
  slug: crawdar-com-search-response
- name: WorkspaceCommand
  property_count: 0
  slug: crawdar-com-workspace-command
jsonld:
- class_count: 19
  name: Crawdar Com Context
  property_count: 99
  slug: crawdar-com-context
layout: provider
mcp_servers:
- description: Remote Streamable HTTP MCP server published in the official MCP Registry as com.crawdar/business-research.
  name: Crawdar Business Research MCP Server
  slug: crawdar
modified: '2026-11-04'
name: Crawdar
nav: Providers
network: true
overview: 'Crawdar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Graph API, Keys API, and 10 more. Tagged areas include Company, Business Research, Lead Generation, Customer Reviews, and Sales Prospecting.


  The Crawdar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Crawdar''s developer surface includes sandbox, authentication, documentation, signup flow, support, and 31 more developer resources.'
plans:
- name: Crawdar Plans Pricing
  plan_count: 3
  slug: crawdar-com-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 8
  name: Crawdar Rate Limits
  slug: crawdar-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Crawdar API Rules
  rule_count: 50
  severity_counts:
    error: 36
    hint: 0
    info: 5
    warn: 9
  slug: crawdar-com-rules
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.97
  coverage:
    artifact_dirs: 32
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 67.5
    developer_ergonomics: 34.3
    discoverability: 75.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Crawdar Authentication
  slug: crawdar-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Crawdar Domain Security
  slug: crawdar-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: crawdar-com-build-prospect-list
  slug: crawdar-com-build-prospect-list
  url: https://artifacts.apis.io/crawdar-com/skills/crawdar-com-build-prospect-list.md
- name: crawdar-com-lead-search-workflow
  slug: crawdar-com-lead-search-workflow
  url: https://artifacts.apis.io/crawdar-com/skills/crawdar-com-lead-search-workflow.md
- name: crawdar-com-opportunity-workspace
  slug: crawdar-com-opportunity-workspace
  url: https://artifacts.apis.io/crawdar-com/skills/crawdar-com-opportunity-workspace.md
- name: crawdar-com-quick-business-search
  slug: crawdar-com-quick-business-search
  url: https://artifacts.apis.io/crawdar-com/skills/crawdar-com-quick-business-search.md
- name: crawdar-com-scan-customer-pain-points
  slug: crawdar-com-scan-customer-pain-points
  url: https://artifacts.apis.io/crawdar-com/skills/crawdar-com-scan-customer-pain-points.md
slug: crawdar-com
tags:
- Company
- Business Research
- Lead Generation
- Customer Reviews
- Sales Prospecting
- MCP
- AI Agents
website: https://crawdar.com/
---
