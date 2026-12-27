---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: SignalBeam Agentic Access
  operation_count: 6
  slug: signalbeam-dev-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 2
apis:
- description: Provides hiring signals via free keyless JSON API.
  name: Hiring API
  slug: hiring-api
- description: Free keyless GET maps company domains to careers pages; returns boardUrl and hiringCountsAvailable false.
  name: SignalBeam Hiring Careers Link Directory
  slug: signalbeam-hiring-careers-link-directory
- baseURL: https://signalbeam.dev
  baseurl_source: declared
  description: The Audit API from SignalBeam, for audit.
  name: SignalBeam Audit API
  slug: signalbeam-dev-audit-api
- baseURL: https://hiring.signalbeam.dev
  baseurl_source: declared
  description: The Company API from SignalBeam, for company.
  name: SignalBeam Company API
  slug: signalbeam-dev-company-api
- baseURL: https://signalbeam.dev
  baseurl_source: declared
  description: The Company Profile API from SignalBeam, for company profile.
  name: SignalBeam Company Profile API
  slug: signalbeam-dev-company-profile-api
- baseURL: https://hiring.signalbeam.dev
  baseurl_source: declared
  description: The Coverage API from SignalBeam, for coverage.
  name: SignalBeam Coverage API
  slug: signalbeam-dev-coverage-api
- baseURL: https://hiring.signalbeam.dev
  baseurl_source: declared
  description: The Health API from SignalBeam, for health.
  name: SignalBeam Health API
  slug: signalbeam-dev-health-api
- baseURL: https://hiring.signalbeam.dev
  baseurl_source: declared
  description: The Jobs API from SignalBeam, for jobs.
  name: SignalBeam Jobs API
  slug: signalbeam-dev-jobs-api
- baseURL: https://hiring.signalbeam.dev
  baseurl_source: declared
  description: The Recruitment Leads API from SignalBeam, for recruitment leads.
  name: SignalBeam Recruitment Leads API
  slug: signalbeam-dev-recruitment-leads-api
- baseURL: https://hiring.signalbeam.dev
  baseurl_source: declared
  description: The Signals API from SignalBeam, for signals.
  name: SignalBeam Signals API
  slug: signalbeam-dev-signals-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/signalbeam-dev/agentic-access/signalbeam-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/signalbeam-dev-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/signalbeam-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://hiring.signalbeam.dev/status
- group: design
  href: https://artifacts.apis.io/signalbeam-dev/rules/signalbeam-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/signalbeam-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/signalbeam-dev/json-ld/signalbeam-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/signalbeam-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/signalbeam-dev/vocabulary/signalbeam-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/signalbeam-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/signalbeam-dev/data-model/signalbeam-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/signalbeam-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/signalbeam-dev/errors/signalbeam-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/signalbeam-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/signalbeam-dev/conformance/signalbeam-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/signalbeam-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/signalbeam-dev/llms/signalbeam-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signalbeam-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/signalbeam-dev/mcp/signalbeam-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/signalbeam-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/signalbeam-dev/mcp/signalbeam-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/signalbeam-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/signalbeam-dev/well-known/signalbeam-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/signalbeam-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/signalbeam-dev/hosts/signalbeam-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/signalbeam-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/signalbeam-dev/vendors/signalbeam-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/signalbeam-dev-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://signalbeam.dev/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apify
- group: docs
  title: ''
  type: APIReference
  url: https://signalbeam.dev/.well-known/apis.json
- group: auth
  href: https://artifacts.apis.io/signalbeam-dev/security/signalbeam-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signalbeam-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://signalbeam.dev
- group: docs
  title: ''
  type: Documentation
  url: https://signalbeam.dev/docs
created: '2026-12-14'
description: SignalBeam provides free, keyless JSON APIs for hiring signals and website audits. The Hiring API offers read‑only access to current job listings and employer hiring activity sourced from platforms like Greenhouse, Ashby, and Lever. The Website Audit API delivers technology, DNS, and compliance checks for public company websites, including tech‑stack detection, DMARC/SPF records, and other site metrics. Both APIs are openly accessible without authentication, returning structured JSON suitable for integration into analytics, monitoring, or developer tools.
image: https://signalbeam.dev/og-image.svg
json_schemas:
- name: AuditInput
  property_count: 1
  slug: signalbeam-dev-audit-input
- name: AuditReport
  property_count: 13
  slug: signalbeam-dev-audit-report
- name: CompanyProfileInput
  property_count: 1
  slug: signalbeam-dev-company-profile-input
- name: CompanyProfile
  property_count: 13
  slug: signalbeam-dev-company-profile
- name: EmployerDirectory
  property_count: 3
  slug: signalbeam-dev-employer-directory
- name: Health
  property_count: 14
  slug: signalbeam-dev-health
- name: HiringEvidence
  property_count: 13
  slug: signalbeam-dev-hiring-evidence
- name: JobResults
  property_count: 3
  slug: signalbeam-dev-job-results
- name: RecruitmentLeads
  property_count: 5
  slug: signalbeam-dev-recruitment-leads
- name: SignalResults
  property_count: 3
  slug: signalbeam-dev-signal-results
jsonld:
- class_count: 11
  name: Signalbeam Dev Context
  property_count: 69
  slug: signalbeam-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at signalbeam.dev.
  name: SignalBeam MCP Server
  slug: signalbeam-dev-mcp-yml
modified: '2026-12-14'
name: SignalBeam
nav: Providers
network: true
overview: 'SignalBeam publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Audit API, Company API, Company Profile API, and 7 more. Tagged areas include Company, Hiring, Website Audit, Free, and JSON.


  The SignalBeam catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SignalBeam''s developer surface includes API reference, documentation, and 19 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: SignalBeam API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: signalbeam-dev-rules
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.8
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.8
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 62.4
    developer_ergonomics: 18.0
    discoverability: 91.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: SignalBeam Domain Security
  slug: signalbeam-dev-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: signalbeam-dev-audit-company-profile
  slug: signalbeam-dev-audit-company-profile
  url: https://artifacts.apis.io/signalbeam-dev/skills/signalbeam-dev-audit-company-profile.md
slug: signalbeam-dev
tags:
- Company
- Hiring
- Website Audit
- Free
- JSON
website: https://signalbeam.dev
---
