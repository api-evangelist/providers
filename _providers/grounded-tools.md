---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Grounded.tools Agentic Access
  operation_count: 3
  slug: grounded-tools-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: http://localhost:6280
  baseurl_source: spec
  description: Model Context Protocol transport endpoints for connecting AI assistants. Supports SSE and streamable HTTP transports.
  name: Grounded.tools MCP Transport API
  slug: grounded-tools-mcp-transport-api
- baseURL: http://localhost:6280
  baseurl_source: spec
  description: Web-based management interface for documentation sources, library browsing, job monitoring, and search.
  name: Grounded.tools Web UI API
  slug: grounded-tools-web-ui-api
artifact_total: 16
collections:
- collection_type: open
  name: grounded.tools Docs MCP Server API
  slug: open-grounded-tools-docs-mcp-server
- collection_type: open
  name: grounded.tools Docs MCP Server MCP Transport API
  slug: open-grounded-tools-mcp-transport-api
- collection_type: open
  name: grounded.tools Docs MCP Server MCP Transport Web UI API
  slug: open-grounded-tools-web-ui-api
common:
- group: commercial
  href: https://artifacts.apis.io/grounded-tools/plans/grounded-tools-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/grounded-tools-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/grounded-tools/rate-limits/grounded-tools-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/grounded-tools-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/grounded-tools/finops/grounded-tools-finops.yml
  title: ''
  type: FinOps
  url: finops/grounded-tools-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/arabold/docs-mcp-server/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/arabold/docs-mcp-server/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/arabold/docs-mcp-server/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/arabold/docs-mcp-server/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/grounded-tools/agentic-access/grounded-tools-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/grounded-tools-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/grounded-tools/security/grounded-tools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grounded-tools-domain-security.yml
- group: company
  title: Docs MCP Server | grounded.tools
  type: Website
  url: https://grounded.tools/
- group: other
  title: Docs MCP Server | grounded.tools
  type: Features
  url: https://grounded.tools/#features
created: '2026-01-02'
description: Grounded.tools (Grounded Docs MCP Server) is an open-source, privacy-first documentation indexing tool that keeps AI assistants informed with up-to-date, version-specific documentation from multiple sources.
finops:
- has_sources: false
  method: generated
  name: Grounded.tools Finops
  primary_unit: request
  service_category: API
  slug: grounded-tools-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/grounded-tools.png
json_schemas:
- name: grounded.tools Job
  property_count: 9
  slug: job
- name: grounded.tools Library
  property_count: 2
  slug: library
- name: grounded.tools Search Result
  property_count: 2
  slug: search-result
- name: grounded.tools Version
  property_count: 6
  slug: version
jsonld:
- class_count: 0
  name: Grounded Tools Context
  property_count: 4
  slug: grounded-tools-context
layout: provider
modified: '2026-05-19'
name: Grounded.tools
nav: Providers
network: true
overview: 'Grounded.tools publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: MCP Transport API and Web UI API. Tagged areas include Developer Tools, Developers, Documentation, and Experience.


  The Grounded.tools catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
plans:
- name: Grounded.tools Plans Pricing
  plan_count: 3
  slug: grounded-tools-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: Grounded.tools Rate Limits
  slug: grounded-tools-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Grounded.tools — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: grounded-tools-jsonschema-spectral-rules
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    - against: base
      contribution: 2.52
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.53
  coverage:
    artifact_dirs: 13
    catalog_earned: 50.3
    catalog_earned_first_party: 0.0
    catalog_gap: 64.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 56.4
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 50.0
  previous_composite: 25.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/grounded-tools/grounded-tools-2026-06-20T182414.png
security:
- kind: domain-security
  name: Grounded.tools Domain Security
  slug: grounded-tools-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: grounded-tools
tags:
- Developer Tools
- Developers
- Documentation
- Experience
website: https://grounded.tools/
---
