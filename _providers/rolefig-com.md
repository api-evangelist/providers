---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Rolefig Agentic Access
  operation_count: 37
  slug: rolefig-com-agentic-access
  summary_line: 37 operations · 15 acting
api_count: 1
apis:
- baseURL: https://rolefig.com
  baseurl_source: declared
  description: The Companies API from Rolefig — 12 operation(s) for companies.
  name: Rolefig Companies API
  slug: rolefig-com-companies-api
- baseURL: https://rolefig.com
  baseurl_source: declared
  description: The Employer API from Rolefig — 5 operation(s) for employer.
  name: Rolefig Employer API
  slug: rolefig-com-employer-api
- baseURL: https://rolefig.com
  baseurl_source: declared
  description: The Me API from Rolefig — 12 operation(s) for me.
  name: Rolefig Me API
  slug: rolefig-com-me-api
- baseURL: https://rolefig.com
  baseurl_source: declared
  description: The Openings API from Rolefig — 1 operation(s) for openings.
  name: Rolefig Openings API
  slug: rolefig-com-openings-api
- baseURL: https://rolefig.com
  baseurl_source: declared
  description: The Publisher API from Rolefig — 2 operation(s) for publisher.
  name: Rolefig Publisher API
  slug: rolefig-com-publisher-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/rolefig-com/capabilities/rolefig-com-capability-edges.yml
  title: Rolefig Business Capability Map
  type: CapabilityMap
  url: capabilities/rolefig-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rolefig-com/agentic-access/rolefig-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rolefig-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/rolefig-com/rules/rolefig-com-rules.yml
  title: ''
  type: Spectral
  url: rules/rolefig-com-rules.yml
- group: design
  href: https://artifacts.apis.io/rolefig-com/json-ld/rolefig-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rolefig-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/rolefig-com/vocabulary/rolefig-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rolefig-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rolefig-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rolefig-com/data-model/rolefig-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rolefig-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/rolefig-com/errors/rolefig-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rolefig-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rolefig-com/conformance/rolefig-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rolefig-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rolefig-com/llms/rolefig-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rolefig-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/rolefig-com/mcp/rolefig-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rolefig-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/rolefig-com/hosts/rolefig-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rolefig-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rolefig-com/vendors/rolefig-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rolefig-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rolefig.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rolefig.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://rolefig.com/guides
- group: docs
  title: ''
  type: APIReference
  url: https://rolefig.com/developers
- group: auth
  href: https://artifacts.apis.io/rolefig-com/authentication/rolefig-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rolefig-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rolefig-com/security/rolefig-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rolefig-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rolefig.com/
created: '2026-11-23'
description: Rolefig is a job board operated by Atrium, Inc. dba Rolefig. It helps job seekers find work that fits by offering free tools like salary calculators, resume builders, and pay‑transparency guides. Companies can publish openings, and Rolefig provides a public JSON API and CLI for developers. The platform emphasizes transparency, AI‑assisted resume drafting, and integrates with various hiring tools.
image: https://rolefig.com/opengraph-image.png?opengraph-image.2_cjasdvr4kp4.png
json_schemas:
- name: EmployerCompany
  property_count: 1
  slug: rolefig-com-employer-company
- name: EmployerCompanyUpdateResult
  property_count: 1
  slug: rolefig-com-employer-company-update-result
- name: EmployerJobs
  property_count: 1
  slug: rolefig-com-employer-jobs
- name: JobListV2
  property_count: 4
  slug: rolefig-com-job-list-v2
- name: Openings
  property_count: 10
  slug: rolefig-com-openings
- name: PublicCatalogV2
  property_count: 5
  slug: rolefig-com-public-catalog-v2
jsonld:
- class_count: 30
  name: Rolefig Com Context
  property_count: 46
  slug: rolefig-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at rolefig.com.
  name: Rolefig MCP Server
  slug: rolefig-com-mcp-yml
modified: '2026-11-23'
name: Rolefig
nav: Providers
network: true
overview: 'Rolefig publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Companies API, Employer API, Me API, and 2 more. Tagged areas include Job Board, Hiring, Pay Transparency, Salary Calculator, and API Integrations.


  The Rolefig catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rolefig''s developer surface includes documentation, API reference, authentication, and 17 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Rolefig API Rules
  rule_count: 45
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 2
  slug: rolefig-com-rules
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 36.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.89
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 68.1
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 38.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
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
    score: 22.2
security:
- kind: authentication
  name: Rolefig Authentication
  slug: rolefig-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Rolefig Domain Security
  slug: rolefig-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: rolefig-com-create-and-publish-employer-job
  slug: rolefig-com-create-and-publish-employer-job
  url: https://artifacts.apis.io/rolefig-com/skills/rolefig-com-create-and-publish-employer-job.md
slug: rolefig-com
tags:
- Job Board
- Hiring
- Pay Transparency
- Salary Calculator
- API Integrations
website: https://rolefig.com/
---
