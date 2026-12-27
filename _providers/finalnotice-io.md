---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 22.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Final Notice Agentic Access
  operation_count: 3
  slug: finalnotice-io-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- description: Hosted Streamable HTTP MCP server with no authentication exposing list_jurisdictions, preview_demand_letter and generate_demand_letter, mirroring the REST API for AI agents.
  name: Final Notice MCP Server
  slug: final-notice-mcp
- baseURL: https://api.finalnotice.io
  baseurl_source: declared
  description: The Generate API from Final Notice, for generate.
  name: Final Notice Generate API
  slug: finalnotice-io-generate-api
- baseURL: https://api.finalnotice.io
  baseurl_source: declared
  description: The Meta API from Final Notice, for meta.
  name: Final Notice Meta API
  slug: finalnotice-io-meta-api
- baseURL: https://api.finalnotice.io
  baseurl_source: declared
  description: The Preview API from Final Notice, for preview.
  name: Final Notice Preview API
  slug: finalnotice-io-preview-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/finalnotice-io/agentic-access/finalnotice-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/finalnotice-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/finalnotice-io/plans/finalnotice-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/finalnotice-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/finalnotice-io/rules/finalnotice-io-rules.yml
  title: ''
  type: Spectral
  url: rules/finalnotice-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/finalnotice-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/finalnotice-io/conventions/finalnotice-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/finalnotice-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/finalnotice-io/errors/finalnotice-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/finalnotice-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/finalnotice-io/conformance/finalnotice-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finalnotice-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/finalnotice-io/llms/finalnotice-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finalnotice-io-llms.txt
- group: build
  href: https://artifacts.apis.io/finalnotice-io/mcp/finalnotice-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/finalnotice-io-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/finalnotice-io/hosts/finalnotice-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/finalnotice-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/finalnotice-io/vendors/finalnotice-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/finalnotice-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/finalnotice-io/packages/finalnotice-io-packages.yml
  title: ''
  type: SDKs
  url: packages/finalnotice-io-packages.yml
- group: build
  href: https://artifacts.apis.io/finalnotice-io/packages/finalnotice-io-packages.yml
  title: ''
  type: Packages
  url: packages/finalnotice-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/finalnotice-io/security/finalnotice-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finalnotice-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://finalnotice.io/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ptrinh/finalnotice-mcp
created: '2026-12-25'
description: Final Notice (finalnotice.io) is a free, no-registration generator for professional debt-collection demand letters, built and maintained by independent developer Phil Trinh. It produces a print-ready PDF of a formal letter plus a matching envelope, localized and legally formatted per jurisdiction and language, with escalation tones from reminder to pre-litigation. The same engine is exposed as an unauthenticated REST API with a published OpenAPI and as a hosted Streamable HTTP MCP server for AI agents.
layout: provider
mcp_servers:
- description: Remote MCP server at finalnotice.io over streamable HTTP; 3 tools listed.
  name: Final Notice MCP Server
  slug: final-notice
modified: '2026-12-25'
name: Final Notice
nav: Providers
network: true
overview: 'Final Notice publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Generate API, Meta API, Preview API, and 1 more. Tagged areas include Debt Collection, Demand Letters, Document Generation, PDF, and Invoices.


  The Final Notice catalog on APIs.io includes 1 Spectral governance ruleset.'
plans:
- name: Final Notice Plans Pricing
  plan_count: 1
  slug: finalnotice-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Final Notice Rate Limits
  slug: finalnotice-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Final Notice API Rules
  rule_count: 24
  severity_counts:
    error: 22
    hint: 0
    info: 1
    warn: 1
  slug: finalnotice-io-rules
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.56
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.5
    catalog_earned_first_party: 8.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 50.9
    developer_ergonomics: 8.7
    discoverability: 71.7
    operational_transparency: 4.8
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
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Final Notice Domain Security
  slug: finalnotice-io-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: generate-demand-letter
  slug: finalnotice-io-generate-demand-letter
  url: https://artifacts.apis.io/finalnotice-io/skills/finalnotice-io-generate-demand-letter.md
slug: finalnotice-io
tags:
- Debt Collection
- Demand Letters
- Document Generation
- PDF
- Invoices
- Legal
- MCP
- Free
website: https://finalnotice.io/
---
