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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Parallel AI Agentic Access
  operation_count: 4
  slug: withparallel-ai-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- description: Hosted, stateless, read-only Streamable HTTP Model Context Protocol server (ai.withparallel/google-ads-tools) with no authentication, exposing the same deterministic Google Ads tools as the REST API p
  name: Parallel AI for Google Ads MCP Server
  slug: google-ads-tools-mcp
- description: MIT-licensed local stdio MCP server published on PyPI as withparallel-google-ads-audit (Official MCP Registry ai.withparallel/google-ads-audit-local) for offline Google Ads CSV audits and pacing math,
  name: Parallel AI Google Ads Audit (Local) MCP Server
  slug: google-ads-audit-local-mcp
- baseURL: https://www.withparallel.ai
  baseurl_source: declared
  description: Query verified 2026 Google Ads platform and Google Ads API v23 to v26.2 changes with official Google source citations.
  name: Parallel AI Platform Changes API
  slug: withparallel-ai-platform-changes-api
- baseURL: https://www.withparallel.ai
  baseurl_source: declared
  description: List, inspect, and execute Parallel AI's nine deterministic read-only Google Ads tools without authentication.
  name: Parallel AI Tools API
  slug: withparallel-ai-tools-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/withparallel-ai/agentic-access/withparallel-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/withparallel-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/withparallel-ai/rate-limits/withparallel-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/withparallel-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/withparallel-ai/plans/withparallel-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/withparallel-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/withparallel-ai/rules/withparallel-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/withparallel-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/withparallel-ai/json-ld/withparallel-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/withparallel-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/withparallel-ai/vocabulary/withparallel-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/withparallel-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/withparallel-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/withparallel-ai/data-model/withparallel-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/withparallel-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/withparallel-ai/cli/withparallel-ai-cli.yml
  title: ''
  type: CLI
  url: cli/withparallel-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/withparallel-ai/conventions/withparallel-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/withparallel-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/withparallel-ai/authentication/withparallel-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/withparallel-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/withparallel-ai/lifecycle/withparallel-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/withparallel-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/withparallel-ai/errors/withparallel-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/withparallel-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/withparallel-ai/conformance/withparallel-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/withparallel-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/withparallel-ai/llms/withparallel-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/withparallel-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/withparallel-ai/mcp/withparallel-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/withparallel-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/withparallel-ai/mcp/withparallel-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/withparallel-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/withparallel-ai/well-known/withparallel-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/withparallel-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/withparallel-ai/hosts/withparallel-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/withparallel-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/withparallel-ai/integrations/withparallel-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/withparallel-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/withparallel-ai/vendors/withparallel-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/withparallel-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/withparallel-ai/packages/withparallel-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/withparallel-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/withparallel-ai/packages/withparallel-ai-packages.yml
  title: ''
  type: Packages
  url: packages/withparallel-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/withparallel-ai/security/withparallel-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/withparallel-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.withparallel.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.withparallel.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.withparallel.ai/developers
- group: company
  title: ''
  type: Blog
  url: https://www.withparallel.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/parallel-ai-inc
- group: commercial
  title: ''
  type: Pricing
  url: https://www.withparallel.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.withparallel.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.withparallel.ai/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://www.withparallel.ai/security
- group: start
  title: ''
  type: SignUp
  url: https://www.withparallel.ai/signup
- group: operate
  title: ''
  type: Support
  url: https://www.withparallel.ai/contact
- group: other
  title: ''
  type: APICatalog
  url: https://www.withparallel.ai/.well-known/api-catalog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.withparallel.ai/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.withparallel.ai/privacy-policy
created: '2026-12-24'
description: Parallel AI (withparallel.ai) is an AI agent platform for Google Ads work, used by agencies, in-house teams and independent specialists to audit accounts, plan budgets and bidding, prepare and apply approved campaign changes, and deliver Docs, Sheets and client reports from live Google Ads data connected through Google's OAuth flow. Alongside the paid agent product it publishes a free, read-only, zero-authentication public REST API v1 (OpenAPI 3.1, RFC 9727 API catalog, RFC 9457 errors) and a hosted Streamable HTTP MCP server exposing deterministic Google Ads calculators, CSV auditors, a GAQL validator, a read-only Google Ads Script generator and a verified 2026 Google Ads platform changes feed, plus a local stdio MCP server on PyPI (Google Ads Audit, Local) and an npm Agent Skills installer.
image: https://www.withparallel.ai/favicon.ico
json_schemas:
- name: Google Ads Search Terms CSV Waste & N-Gram Auditor Input
  property_count: 7
  slug: withparallel-ai-audit-google-ads-search-terms-csv-input
- name: Google Ads 30.4x Budget Pacing Calculator Input
  property_count: 7
  slug: withparallel-ai-calculate-google-ads-budget-pacing-input
- name: Google Ads Negative Keyword Collision Checker Input
  property_count: 4
  slug: withparallel-ai-check-google-ads-negative-collisions-input
- name: GA4 vs Google Ads Conversion Discrepancy Debugger Input
  property_count: 4
  slug: withparallel-ai-debug-ga4-vs-google-ads-conversions-input
- name: Performance Max Waste & Lead Quality Estimator Input
  property_count: 5
  slug: withparallel-ai-estimate-pmax-waste-and-lead-quality-input
- name: Google Ads API v26 GAQL Query Builder & Validator Input
  property_count: 6
  slug: withparallel-ai-validate-google-ads-gaql-query-input
jsonld:
- class_count: 18
  name: Withparallel Ai Context
  property_count: 82
  slug: withparallel-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.withparallel.ai; 9 tools listed.
  name: Parallel AI for Google Ads MCP Server
  slug: parallel-ai-for-google-ads-mcp-server
modified: '2026-12-24'
name: Parallel AI
nav: Providers
network: true
overview: 'Parallel AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Platform Changes API, Tools API, and 2 more. Tagged areas include Company, Google Ads, Advertising, Marketing, and AI Agents.


  The Parallel AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Parallel AI''s developer surface includes CLI, authentication, documentation, engineering blog, pricing, signup flow, support, and 31 more developer resources.'
plans:
- name: Parallel AI Plans Pricing
  plan_count: 7
  slug: withparallel-ai-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: Parallel AI Rate Limits
  slug: withparallel-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Parallel AI API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: withparallel-ai-rules
score:
  band: strong
  composite: 60.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.99
      facet: regulatory
      mean: 15.1
      score: 35.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.55
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.7
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Parallel AI Authentication
  slug: withparallel-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Parallel AI Domain Security
  slug: withparallel-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: withparallel-ai-audit-search-terms
  slug: withparallel-ai-audit-search-terms
  url: https://artifacts.apis.io/withparallel-ai/skills/withparallel-ai-audit-search-terms.md
- name: withparallel-ai-check-platform-changes
  slug: withparallel-ai-check-platform-changes
  url: https://artifacts.apis.io/withparallel-ai/skills/withparallel-ai-check-platform-changes.md
slug: withparallel-ai
tags:
- Company
- Google Ads
- Advertising
- Marketing
- AI Agents
- MCP
- PPC
- Analytics
website: https://www.withparallel.ai/
---
