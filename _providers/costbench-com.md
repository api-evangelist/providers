---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: CostBench Agentic Access
  operation_count: 9
  slug: costbench-com-agentic-access
  summary_line: 9 operations · 2 acting
api_count: 1
apis:
- baseURL: https://costbench.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Compare API from CostBench — 1 operation(s) for compare.
  name: CostBench Compare API
  slug: costbench-com-compare-api
- baseURL: https://costbench.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Coverage API from CostBench — 1 operation(s) for coverage.
  name: CostBench Coverage API
  slug: costbench-com-coverage-api
- baseURL: https://costbench.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Discover API from CostBench — 1 operation(s) for discover.
  name: CostBench Discover API
  slug: costbench-com-discover-api
- baseURL: https://costbench.com
  baseurl_source: declared
  conformant_ops: 0
  description: The History API from CostBench — 1 operation(s) for history.
  name: CostBench History API
  slug: costbench-com-history-api
- baseURL: https://costbench.com
  baseurl_source: declared
  description: The Mcp API from CostBench — 1 operation(s) for mcp.
  name: CostBench MCP API
  slug: costbench-com-mcp-api
- baseURL: https://costbench.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Pricing API from CostBench — 2 operation(s) for pricing.
  name: CostBench Pricing API
  slug: costbench-com-pricing-api
- baseURL: https://costbench.com
  baseurl_source: declared
  description: The Tco API from CostBench — 1 operation(s) for tco.
  name: CostBench Tco API
  slug: costbench-com-tco-api
- baseURL: https://costbench.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Usage API from CostBench — 1 operation(s) for usage.
  name: CostBench Usage API
  slug: costbench-com-usage-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/costbench-com/capabilities/costbench-com-capability-edges.yml
  title: CostBench Business Capability Map
  type: CapabilityMap
  url: capabilities/costbench-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/costbench-com/vocabulary/costbench-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/costbench-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/costbench-com/agentic-access/costbench-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/costbench-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/costbench-com/rate-limits/costbench-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/costbench-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/costbench-com/plans/costbench-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/costbench-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/costbench-com/rules/costbench-com-rules.yml
  title: ''
  type: Spectral
  url: rules/costbench-com-rules.yml
- group: design
  href: https://artifacts.apis.io/costbench-com/conventions/costbench-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/costbench-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/costbench-com/authentication/costbench-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/costbench-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/costbench-com/lifecycle/costbench-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/costbench-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/costbench-com/lifecycle/costbench-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/costbench-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/costbench-com/errors/costbench-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/costbench-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/costbench-com/conformance/costbench-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/costbench-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/costbench-com/overlays/costbench-com-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/costbench-com-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/costbench-com/llms/costbench-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/costbench-com-llms.txt
- group: build
  href: https://artifacts.apis.io/costbench-com/mcp/costbench-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/costbench-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/costbench-com/mcp/costbench-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/costbench-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/costbench-com/well-known/costbench-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/costbench-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/costbench-com/hosts/costbench-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/costbench-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/costbench-com/integrations/costbench-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/costbench-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/costbench-com/vendors/costbench-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/costbench-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/costbench-com/security/costbench-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/costbench-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://costbench.com/
- group: docs
  title: ''
  type: Documentation
  url: https://costbench.com/api-docs/
- group: docs
  title: ''
  type: APIReference
  url: https://costbench.com/api-docs/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://costbench.com/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://costbench.com/vendors/pricing/
- group: operate
  title: ''
  type: ChangeLog
  url: https://costbench.com/changelog/
- group: docs
  title: ''
  type: Guides
  url: https://costbench.com/guides/
- group: other
  title: ''
  type: RSSFeed
  url: https://costbench.com/feed.xml
- group: company
  title: ''
  type: About
  url: https://costbench.com/about/
- group: operate
  title: ''
  type: Support
  url: https://costbench.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://costbench.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://costbench.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/costbench-com/terms/costbench-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/costbench-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/costbench-com/privacy/costbench-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/costbench-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/costbench-com/eligibility/costbench-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/costbench-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/costbench-com/ai-preferences/costbench-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/costbench-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/costbench-com/data-license/costbench-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/costbench-com-data-license.yml
created: '2026-11-04'
description: CostBench (costbench.com) is an independent SaaS pricing and negotiation intelligence service that describes itself as "the software buying agent". It tracks list prices, hidden costs (implementation, support, add-ons), negotiation benchmarks, contract terms and total cost of ownership for 3,302+ software products across 255+ categories, refreshed by an agent-driven pipeline on a rolling ~30-day cadence. It publishes a free, keyless Verified Cost-Intelligence REST API (v2, OpenAPI 3.1) and a read-only MCP server at https://costbench.com/mcp, with per-field license status (owned or restricted) and a 100 calls/day fair-use free tier.
image: https://costbench.com/apple-touch-icon.png?v=2
layout: provider
mcp_servers:
- description: Remote MCP server at costbench.com; 9 tools listed.
  name: CostBench MCP Server
  slug: costbench-mcp-server
modified: '2026-11-04'
name: CostBench
nav: Providers
network: true
overview: 'CostBench publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Compare API, Coverage API, Discover API, and 5 more. Tagged areas include Company, Software Pricing, Software-as-a-Service, Procurement, and Cost Intelligence.


  The CostBench catalog on APIs.io includes 1 Spectral governance ruleset.


  CostBench''s developer surface includes authentication, documentation, API reference, pricing, changelog, support, and 32 more developer resources.'
plans:
- name: CostBench Plans Pricing
  plan_count: 2
  slug: costbench-com-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 2
  name: CostBench Rate Limits
  slug: costbench-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: CostBench API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: costbench-com-rules
score:
  band: developing
  composite: 48.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.78
  coverage:
    artifact_dirs: 29
    catalog_earned: 58.8
    catalog_earned_first_party: 16.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 35.6
    contract_quality: 50.3
    developer_ergonomics: 32.6
    discoverability: 85.0
    operational_transparency: 40.5
  previous_composite: 48.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CostBench Authentication
  slug: costbench-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CostBench Domain Security
  slug: costbench-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: costbench-com
tags:
- Company
- Software Pricing
- Software-as-a-Service
- Procurement
- Cost Intelligence
- Price Comparison
- Total Cost of Ownership
- MCP
website: https://costbench.com/
---
