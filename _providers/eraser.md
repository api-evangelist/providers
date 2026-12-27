---
access_model:
  confidence: medium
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Eraser Agentic Access
  operation_count: 20
  slug: eraser-agentic-access
  summary_line: 20 operations · 11 acting
api_count: 1
apis:
- baseURL: https://app.eraser.io
  baseurl_source: declared
  description: Retrieve previously generated AI diagram requests
  name: Eraser AI Requests API
  slug: eraser-ai-requests-api
- baseURL: https://app.eraser.io
  baseurl_source: declared
  description: Query audit events for compliance and monitoring
  name: Eraser Audit Logs API
  slug: eraser-audit-logs-api
- baseURL: https://app.eraser.io
  baseurl_source: declared
  description: Manage diagram elements within files
  name: Eraser Diagram Elements API
  slug: eraser-diagram-elements-api
- baseURL: https://app.eraser.io
  baseurl_source: declared
  description: Generate diagrams from natural language prompts or Eraser DSL using AI
  name: Eraser Diagrams (AI) API
  slug: eraser-diagrams-ai-api
- baseURL: https://app.eraser.io
  baseurl_source: declared
  description: Create and manage Eraser files
  name: Eraser Files API
  slug: eraser-files-api
- baseURL: https://app.eraser.io
  baseurl_source: declared
  description: Create and manage folders for organizing files
  name: Eraser Folders API
  slug: eraser-folders-api
- baseURL: https://app.eraser.io
  baseurl_source: declared
  description: Retrieve team usage and activity metrics
  name: Eraser Usage Metrics API
  slug: eraser-usage-metrics-api
artifact_total: 28
collections:
- collection_type: open
  name: Eraser AI Requests API
  slug: open-eraser-ai-requests-api
- collection_type: open
  name: Eraser AI Requests Audit Logs API
  slug: open-eraser-audit-logs-api
- collection_type: open
  name: Eraser AI Requests Diagram Elements API
  slug: open-eraser-diagram-elements-api
- collection_type: open
  name: Eraser AI Requests Diagrams (AI) API
  slug: open-eraser-diagrams-ai-api
- collection_type: open
  name: Eraser AI Requests Files API
  slug: open-eraser-files-api
- collection_type: open
  name: Eraser AI Requests Folders API
  slug: open-eraser-folders-api
- collection_type: open
  name: Eraser AI Requests Usage Metrics API
  slug: open-eraser-usage-metrics-api
common:
- group: agent
  href: https://artifacts.apis.io/eraser/agentic-access/eraser-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eraser-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/eraser/security/eraser-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eraser-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/eraser/authentication/eraser-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eraser-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.eraser.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.eraser.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.eraser.io/reference
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/eraserlabs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/eraser
- group: company
  title: ''
  type: Blog
  url: https://www.eraser.io/decision-node
- group: commercial
  title: ''
  type: Pricing
  url: https://www.eraser.io/pricing
- group: other
  title: ''
  type: X
  url: https://x.com/eraserlabs
- group: commercial
  href: https://artifacts.apis.io/eraser/plans/eraser-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eraser-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/eraser/rate-limits/eraser-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eraser-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/eraser/finops/eraser-finops.yml
  title: ''
  type: FinOps
  url: finops/eraser-finops.yml
created: '2026-06-13'
description: Eraser is an AI-powered diagramming and technical documentation platform designed for engineering teams. It provides a REST API for generating diagrams from natural language prompts or structured DSL, managing files and workspaces, and embedding interactive technical visuals into documentation workflows. The platform supports a wide range of diagram types including flow charts, ERDs, sequence diagrams, cloud architecture diagrams, and BPMN diagrams. Eraser integrates with tools such as GitHub, VS Code, Notion, and Confluence, and provides an MCP server for AI agent-driven diagram automation.
examples:
- key_count: 4
  name: Eraser Create File Example
  slug: eraser-create-file-example
- key_count: 4
  name: Eraser Generate Diagram Example
  slug: eraser-generate-diagram-example
finops:
- has_sources: false
  method: generated
  name: Eraser Finops
  primary_unit: ''
  service_category: ''
  slug: eraser-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/eraser.png
json_schemas:
- name: Eraser Diagram
  property_count: 5
  slug: eraser-diagram
- name: Eraser File
  property_count: 9
  slug: eraser-file
- name: Eraser Folder
  property_count: 8
  slug: eraser-folder
jsonld:
- class_count: 10
  name: Eraser Context
  property_count: 45
  slug: eraser-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.eraser.io over HTTP.
  name: Eraser MCP Server
  slug: eraser
modified: '2026-06-13'
name: Eraser
nav: Providers
network: true
overview: 'Eraser publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including AI Requests API, Audit Logs API, Diagram Elements API, and 4 more. Tagged areas include Diagramming, Documentation, Artificial Intelligence, Technical Documentation, and Architecture.


  The Eraser catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Eraser''s developer surface includes authentication, documentation, API reference, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Eraser Plans Pricing
  plan_count: 4
  slug: eraser-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Eraser Rate Limits
  slug: eraser-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Eraser — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: eraser-jsonschema-spectral-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 15.1
      score: 13.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.03
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 67.9
    developer_ergonomics: 41.9
    discoverability: 68.3
    operational_transparency: 4.8
  previous_composite: 36.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/eraser/eraser-2026-06-20T180810.png
security:
- kind: authentication
  name: Eraser Authentication
  slug: eraser-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Eraser Domain Security
  slug: eraser-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: eraser
tags:
- Diagramming
- Documentation
- Artificial Intelligence
- Technical Documentation
- Architecture
- Developer Tools
website: https://www.eraser.io/
---
