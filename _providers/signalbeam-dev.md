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
    agent_skills: false
    agentic_access: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.8
  scored_at: '2026-12-20'
api_count: 1
apis:
- description: Search current jobs and employer hiring activity on covered Greenhouse, Ashby and Lever boards. Free, read‑only JSON API.
  name: Hiring API
  slug: hiring-api
- description: Check a public website for technology evidence, mail DNS, discovery files and company links.
  name: Website Audit API
  slug: website-audit-api
- baseURL: https://hiring.signalbeam.dev
  baseurl_source: declared
  description: Search current jobs and employer hiring activity on covered Greenhouse, Ashby and Lever boards. Free, read-only JSON API with source links. No API key required.
  name: SignalBeam Hiring API API
  slug: signalbeam-hiring-api-api
artifact_total: 13
common:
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
  type: ToolCrosswalk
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
  type: Hosts
  url: hosts/signalbeam-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/signalbeam-dev/vendors/signalbeam-dev-vendors.yml
  title: ''
  type: Vendors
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
overview: 'SignalBeam publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Hiring API API, and 2 more. Tagged areas include Company, Hiring, Website Audit, Free, and JSON.


  The SignalBeam catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SignalBeam''s developer surface includes API reference, documentation, and 16 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: SignalBeam API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: signalbeam-dev-rules
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 15.1
      score: 11.1
      weight: 0.15
    base: 31.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.99
  coverage:
    artifact_dirs: 16
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 56.8
    developer_ergonomics: 16.3
    discoverability: 91.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.1
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: SignalBeam Domain Security
  slug: signalbeam-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: signalbeam-dev
tags:
- Company
- Hiring
- Website Audit
- Free
- JSON
website: https://signalbeam.dev
---
