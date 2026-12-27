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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote Model Context Protocol server (JSON-RPC over streamable HTTP) for reading and changing a Swedish company's share register. Read tools return the register, cap table, history, holders, instrumen
  name: aktiebok.io MCP Server
  slug: aktiebok-io-mcp
- baseURL: https://api.aktiebok.io
  baseurl_source: declared
  description: 'Read a company''s share register from a program: one GET address that returns the share register (ledger), cap table, history, holders or notes as CSV, for today or any date, with a register_version he'
  name: aktiebok.io Register Export API
  slug: aktiebok-io-export
artifact_total: 12
common:
- group: operate
  href: https://artifacts.apis.io/aktiebok-io/rate-limits/aktiebok-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aktiebok-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aktiebok-io/plans/aktiebok-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aktiebok-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aktiebok-io/rules/aktiebok-io-rules.yml
  title: ''
  type: Spectral
  url: rules/aktiebok-io-rules.yml
- group: design
  href: https://artifacts.apis.io/aktiebok-io/json-ld/aktiebok-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aktiebok-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/aktiebok-io/vocabulary/aktiebok-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aktiebok-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aktiebok-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aktiebok-io/data-model/aktiebok-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aktiebok-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/aktiebok-io/conventions/aktiebok-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/aktiebok-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/aktiebok-io/conventions/aktiebok-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aktiebok-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/aktiebok-io/sandbox/aktiebok-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/aktiebok-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/aktiebok-io/authentication/aktiebok-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aktiebok-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/aktiebok-io/lifecycle/aktiebok-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/aktiebok-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aktiebok-io/lifecycle/aktiebok-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aktiebok-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aktiebok-io/conformance/aktiebok-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aktiebok-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aktiebok-io/llms/aktiebok-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aktiebok-io-llms.txt
- group: build
  href: https://artifacts.apis.io/aktiebok-io/mcp/aktiebok-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/aktiebok-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/aktiebok-io/mcp/aktiebok-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aktiebok-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/aktiebok-io/hosts/aktiebok-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aktiebok-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/aktiebok-io/integrations/aktiebok-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/aktiebok-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aktiebok-io/vendors/aktiebok-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aktiebok-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://aktiebok.io/
- group: docs
  title: ''
  type: Documentation
  url: https://aktiebok.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://aktiebok.io/docs/api
- group: operate
  title: ''
  type: Support
  url: https://aktiebok.io/feedback
- group: start
  title: ''
  type: SignUp
  url: https://aktiebok.io/auth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aktiebok.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aktiebok.io/privacy
- group: auth
  href: https://artifacts.apis.io/aktiebok-io/security/aktiebok-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aktiebok-io-domain-security.yml
- group: other
  title: ''
  type: Subprocessors
  url: https://aktiebok.io/privacy#5-service-providers
- group: other
  title: ''
  type: DataResidency
  url: https://aktiebok.io/privacy#5-service-providers
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://aktiebok.io/privacy#7-your-rights
- group: operate
  title: ''
  type: IncidentNotification
  url: https://aktiebok.io/terms
- group: other
  title: ''
  type: ExitAssistance
  url: https://aktiebok.io/terms
created: '2026-12-24'
description: aktiebok.io is a free digital share register (aktiebok) and cap table for Swedish limited companies, provided by Stockholm Innovation & Growth AB (Sting), Stockholm's startup accelerator. Companies record share issues, transfers, splits, cancellations, capital changes, warrants and options as numbered, dated register entries that are never edited, only reversed. Every change is prepared as a draft that a person reviews and confirms, either in the browser or through the company's own AI app over a remote MCP connector at api.aktiebok.io, which also serves a token-authenticated CSV export of the register, cap table, history, holders and notes.
image: https://aktiebok.io/aktiebok-icon-256.png
json_schemas:
- name: PostFunctionsV1McpRequest
  property_count: 4
  slug: aktiebok-io-post-functions-v1-mcp-request
jsonld:
- class_count: 1
  name: Aktiebok Io Context
  property_count: 4
  slug: aktiebok-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.aktiebok.io over streamable HTTP requiring OAuth; 35 tools listed.
  name: aktiebok.io MCP Server
  slug: aktiebok
modified: '2026-12-24'
name: aktiebok.io
nav: Providers
network: true
overview: 'aktiebok.io is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Register Export API, and 1 more. Tagged areas include Company, Cap Table, Share Register, Equity Management, and MCP.


  The aktiebok.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  aktiebok.io''s developer surface includes sandbox, authentication, documentation, API reference, support, signup flow, and 27 more developer resources.'
plans:
- name: aktiebok.io Plans Pricing
  plan_count: 1
  slug: aktiebok-io-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 1
  name: aktiebok.io Rate Limits
  slug: aktiebok-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: aktiebok.io API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: aktiebok-io-rules
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.48
      facet: regulatory
      mean: 15.1
      score: 38.3
      weight: 0.15
    base: 36.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.53
  coverage:
    artifact_dirs: 24
    catalog_earned: 69.2
    catalog_earned_first_party: 16.0
    catalog_gap: 45.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 26.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: aktiebok.io Authentication
  slug: aktiebok-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: aktiebok.io Domain Security
  slug: aktiebok-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: aktiebok-io-draft-and-confirm-entry
  slug: aktiebok-io-draft-and-confirm-entry
  url: https://artifacts.apis.io/aktiebok-io/skills/aktiebok-io-draft-and-confirm-entry.md
- name: aktiebok-io-read-cap-table
  slug: aktiebok-io-read-cap-table
  url: https://artifacts.apis.io/aktiebok-io/skills/aktiebok-io-read-cap-table.md
slug: aktiebok-io
tags:
- Company
- Cap Table
- Share Register
- Equity Management
- MCP
- Sweden
- Corporate Governance
- Legal
website: https://aktiebok.io/
---
