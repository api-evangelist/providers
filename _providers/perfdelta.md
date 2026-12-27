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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: PerfDelta Agentic Access
  operation_count: 25
  slug: perfdelta-agentic-access
  summary_line: 25 operations · 11 acting
api_count: 1
apis:
- baseURL: https://perfdelta.com/api/v1
  baseurl_source: declared
  description: Plan, budget and quota.
  name: PerfDelta Account API
  slug: perfdelta-account-api
- baseURL: https://perfdelta.com/api/v1
  baseurl_source: declared
  description: Performance budgets and CI checks.
  name: PerfDelta Budgets API
  slug: perfdelta-budgets-api
- baseURL: https://perfdelta.com/api/v1
  baseurl_source: declared
  description: Notes on scans, for example fix status reported by coding agents.
  name: PerfDelta Notes API
  slug: perfdelta-notes-api
- baseURL: https://perfdelta.com/api/v1
  baseurl_source: declared
  description: Projects, URLs and competitors.
  name: PerfDelta Projects API
  slug: perfdelta-projects-api
- baseURL: https://perfdelta.com/api/v1
  baseurl_source: declared
  description: Results, fixes, changes, full reports and history.
  name: PerfDelta Reports API
  slug: perfdelta-reports-api
- baseURL: https://perfdelta.com/api/v1
  baseurl_source: declared
  description: Start scans and poll their status.
  name: PerfDelta Scans API
  slug: perfdelta-scans-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/perfdelta/capabilities/perfdelta-capability-edges.yml
  title: PerfDelta Business Capability Map
  type: CapabilityMap
  url: capabilities/perfdelta-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/perfdelta/agentic-access/perfdelta-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/perfdelta-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/perfdelta/plans/perfdelta-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/perfdelta-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/perfdelta/rules/perfdelta-rules.yml
  title: ''
  type: Spectral
  url: rules/perfdelta-rules.yml
- group: design
  href: https://artifacts.apis.io/perfdelta/json-ld/perfdelta-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/perfdelta-context.jsonld
- group: design
  href: https://artifacts.apis.io/perfdelta/vocabulary/perfdelta-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/perfdelta-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/perfdelta/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/perfdelta/data-model/perfdelta-data-model.yml
  title: ''
  type: DataModel
  url: data-model/perfdelta-data-model.yml
- group: design
  href: https://artifacts.apis.io/perfdelta/errors/perfdelta-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/perfdelta-problem-types.yml
- group: design
  href: https://artifacts.apis.io/perfdelta/conformance/perfdelta-conformance.yml
  title: ''
  type: Conformance
  url: conformance/perfdelta-conformance.yml
- group: agent
  href: https://artifacts.apis.io/perfdelta/llms/perfdelta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/perfdelta-llms.txt
- group: agent
  href: https://artifacts.apis.io/perfdelta/mcp/perfdelta-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/perfdelta-mcp.yml
- group: agent
  href: https://artifacts.apis.io/perfdelta/well-known/perfdelta-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/perfdelta-well-known.yml
- group: other
  href: https://artifacts.apis.io/perfdelta/hosts/perfdelta-hosts.yml
  title: ''
  type: Hosts
  url: hosts/perfdelta-hosts.yml
- group: other
  href: https://artifacts.apis.io/perfdelta/vendors/perfdelta-vendors.yml
  title: ''
  type: Vendors
  url: vendors/perfdelta-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://perfdelta.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://perfdelta.com/press
- group: company
  title: ''
  type: Blog
  url: https://perfdelta.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PerfDelta
- group: auth
  href: https://artifacts.apis.io/perfdelta/authentication/perfdelta-authentication.yml
  title: ''
  type: Authentication
  url: authentication/perfdelta-authentication.yml
- group: auth
  href: https://artifacts.apis.io/perfdelta/security/perfdelta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perfdelta-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://perfdelta.com/
- group: docs
  title: ''
  type: Documentation
  url: https://perfdelta.com/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://perfdelta.com/api/v1/openapi.json
created: '2026-12-04'
description: PerfDelta provides a REST API for measuring website performance, focusing on PageSpeed and Core Web Vitals. Their service offers free speed tests for up to three pages, delivering real‑user metrics, lab measurements, competitor benchmarks, and AI‑generated recommendations to help improve load times and user experience.
json_schemas:
- name: Changes
  property_count: 10
  slug: perfdelta-changes
- name: Fixes
  property_count: 6
  slug: perfdelta-fixes
- name: ReportDetails
  property_count: 18
  slug: perfdelta-report-details
- name: Report
  property_count: 15
  slug: perfdelta-report
- name: ScanStarted
  property_count: 16
  slug: perfdelta-scan-started
- name: Usage
  property_count: 15
  slug: perfdelta-usage
jsonld:
- class_count: 22
  name: Perfdelta Context
  property_count: 110
  slug: perfdelta-context
layout: provider
mcp_servers:
- description: Remote MCP server at perfdelta.com requiring an API key.
  name: PerfDelta MCP Server
  slug: perfdelta-mcp-yml
modified: '2026-12-04'
name: PerfDelta
nav: Providers
network: true
overview: 'PerfDelta publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Budgets API, Notes API, and 3 more. Tagged areas include Performance, Web Vitals, Page Speed, and Monitoring.


  The PerfDelta catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PerfDelta''s developer surface includes pricing, engineering blog, authentication, documentation, API reference, and 19 more developer resources.'
plans:
- name: PerfDelta Plans Pricing
  plan_count: 5
  slug: perfdelta-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: PerfDelta API Rules
  rule_count: 64
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 3
  slug: perfdelta-rules
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.02
  coverage:
    artifact_dirs: 25
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 74.0
    developer_ergonomics: 32.0
    discoverability: 71.7
    operational_transparency: 4.8
  previous_composite: 41.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PerfDelta Authentication
  slug: perfdelta-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PerfDelta Domain Security
  slug: perfdelta-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: perfdelta-create-project-and-add-urls
  slug: perfdelta-create-project-and-add-urls
  url: https://artifacts.apis.io/perfdelta/skills/perfdelta-create-project-and-add-urls.md
- name: perfdelta-manage-notes
  slug: perfdelta-manage-notes
  url: https://artifacts.apis.io/perfdelta/skills/perfdelta-manage-notes.md
- name: perfdelta-scan-skill
  slug: perfdelta-scan-skill
  url: https://artifacts.apis.io/perfdelta/skills/perfdelta-scan-skill.md
- name: perfdelta-start-scan-and-get-status
  slug: perfdelta-start-scan-and-get-status
  url: https://artifacts.apis.io/perfdelta/skills/perfdelta-start-scan-and-get-status.md
slug: perfdelta
tags:
- Performance
- Web Vitals
- Page Speed
- Monitoring
website: https://perfdelta.com/
---
