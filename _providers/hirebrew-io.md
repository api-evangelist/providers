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
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://hirebrew.io/v1
  baseurl_source: declared
  description: Public read-only JSON REST API for searching active digital jobs in Europe, the CIS and remote, reading one job, computing market statistics for a search (active jobs, weekly trend, pay, top companies
  name: HireBrew Jobs API
  slug: hirebrew-jobs-api
- description: 'Remote Streamable HTTP MCP server (Pro) for AI agents: search and match jobs, read job details and open original postings, manage a job-application Tracker with events and funnel statistics, store con'
  name: HireBrew MCP Server
  slug: hirebrew-mcp-server
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/hirebrew-io/plans/hirebrew-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hirebrew-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hirebrew-io/rules/hirebrew-io-rules.yml
  title: ''
  type: Spectral
  url: rules/hirebrew-io-rules.yml
- group: design
  href: https://artifacts.apis.io/hirebrew-io/vocabulary/hirebrew-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hirebrew-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hirebrew-io/conventions/hirebrew-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hirebrew-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/hirebrew-io/conventions/hirebrew-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hirebrew-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/hirebrew-io/authentication/hirebrew-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hirebrew-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hirebrew-io/scopes/hirebrew-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hirebrew-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/hirebrew-io/conformance/hirebrew-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hirebrew-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hirebrew-io/llms/hirebrew-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hirebrew-io-llms.txt
- group: build
  href: https://artifacts.apis.io/hirebrew-io/mcp/hirebrew-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/hirebrew-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hirebrew-io/mcp/hirebrew-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hirebrew-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hirebrew-io/well-known/hirebrew-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hirebrew-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/hirebrew-io/hosts/hirebrew-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hirebrew-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/hirebrew-io/vendors/hirebrew-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hirebrew-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hirebrew-io/security/hirebrew-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hirebrew-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hirebrew.io/
- group: docs
  title: ''
  type: Documentation
  url: https://hirebrew.io/llms.txt
created: '2026-12-25'
description: 'HireBrew is a job search site for digital jobs (development, data, design, product and more) in Europe, the CIS and remote. It collects postings from company career pages and job boards, merges duplicates, links every job to its original posting and shows live market figures for each search: open jobs, new this week, advertised pay and the companies hiring most. It publishes a public read-only REST API for job search, job details, search statistics and place lookup, and an OAuth-protected remote MCP server (Pro) that lets AI agents search and match jobs, manage a job-application Tracker and tailor CVs.'
layout: provider
mcp_servers:
- description: Remote MCP server at hirebrew.io over streamable HTTP requiring OAuth; 18 tools listed.
  name: HireBrew MCP Server
  slug: hirebrew-mcp-server
modified: '2026-12-25'
name: HireBrew
nav: Providers
network: true
overview: 'HireBrew is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Jobs API, and 1 more. Tagged areas include Company, Job, Job Search, Recruiting, and Careers.


  The HireBrew catalog on APIs.io includes 1 Spectral governance ruleset.


  HireBrew''s developer surface includes authentication, documentation, and 15 more developer resources.'
plans:
- name: HireBrew Plans Pricing
  plan_count: 1
  slug: hirebrew-io-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: HireBrew Rate Limits
  slug: hirebrew-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: HireBrew API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: hirebrew-io-rules
scopes:
- name: HireBrew Scopes
  scope_count: 10
  slug: hirebrew-io-scopes
  summary_line: 10 scopes
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 15.1
      score: 20.6
      weight: 0.15
    base: 21.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.29
  coverage:
    artifact_dirs: 20
    catalog_earned: 48.8
    catalog_earned_first_party: 8.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 27.9
    discoverability: 71.7
    operational_transparency: 0.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: HireBrew Authentication
  slug: hirebrew-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: HireBrew Domain Security
  slug: hirebrew-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: hirebrew
  slug: hirebrew-io-hirebrew
  url: https://artifacts.apis.io/hirebrew-io/skills/hirebrew-io-hirebrew.md
slug: hirebrew-io
tags:
- Company
- Job
- Job Search
- Recruiting
- Careers
- MCP
- Labor Market
website: https://hirebrew.io/
---
