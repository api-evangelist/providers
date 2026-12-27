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
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CyberJobs.cc Agentic Access
  operation_count: 4
  slug: cyberjobs-cc-agentic-access
  summary_line: 4 operations
api_count: 2
apis:
- baseURL: https://cyberjobs.cc
  baseurl_source: declared
  description: The Pay.json API from CyberJobs.cc — 1 operation(s) for pay.json.
  name: CyberJobs.cc Pay.json API
  slug: cyberjobs-cc-pay-json-api
- baseURL: https://cyberjobs.cc
  baseurl_source: declared
  description: The Jobs API from CyberJobs.cc, for jobs.
  name: CyberJobs.cc Jobs API
  slug: cyberjobs-cc-jobs-api
- baseURL: https://cyberjobs.cc
  baseurl_source: declared
  description: The Pay.csv API from CyberJobs.cc, for pay.csv.
  name: CyberJobs.cc Pay.csv API
  slug: cyberjobs-cc-pay-csv-api
- baseURL: https://cyberjobs.cc
  baseurl_source: declared
  description: The Roles.json API from CyberJobs.cc, for roles.json.
  name: CyberJobs.cc Roles.json API
  slug: cyberjobs-cc-roles-json-api
artifact_total: 13
common:
- group: other
  title: ''
  type: APICatalog
  url: https://cyberjobs.cc/.well-known/api-catalog
- group: other
  title: ''
  type: AICatalog
  url: https://cyberjobs.cc/.well-known/ai-catalog.json
- group: other
  title: ''
  type: AgentCard
  url: https://cyberjobs.cc/.well-known/agent.json
- group: other
  title: ''
  type: A2AEndpoint
  url: https://cyberjobs.cc/api/a2a
- group: agent
  title: ''
  type: MCPServer
  url: https://cyberjobs.cc/api/mcp
- group: agent
  title: ''
  type: LLMsTxt
  url: https://cyberjobs.cc/llms.txt
- group: auth
  title: ''
  type: SecurityTxt
  url: https://cyberjobs.cc/.well-known/security.txt
- group: agent
  href: https://artifacts.apis.io/cyberjobs-cc/mcp/cyberjobs-cc-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cyberjobs-cc-mcp.yml
- group: other
  href: https://artifacts.apis.io/cyberjobs-cc/a2a/cyberjobs-cc-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/cyberjobs-cc-a2a.yml
- group: build
  href: https://artifacts.apis.io/cyberjobs-cc/integrations/cyberjobs-cc-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cyberjobs-cc-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/cyberjobs-cc/packages/cyberjobs-cc-packages.yml
  title: ''
  type: SDKs
  url: packages/cyberjobs-cc-packages.yml
- group: build
  href: https://artifacts.apis.io/cyberjobs-cc/packages/cyberjobs-cc-packages.yml
  title: ''
  type: Packages
  url: packages/cyberjobs-cc-packages.yml
- group: other
  href: https://artifacts.apis.io/cyberjobs-cc/capabilities/cyberjobs-cc-capability-edges.yml
  title: CyberJobs.cc Business Capability Map
  type: X-CapabilityMap
  url: capabilities/cyberjobs-cc-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cyberjobs-cc/agentic-access/cyberjobs-cc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cyberjobs-cc-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/cyberjobs-cc/rules/cyberjobs-cc-rules.yml
  title: ''
  type: Spectral
  url: rules/cyberjobs-cc-rules.yml
- group: design
  href: https://artifacts.apis.io/cyberjobs-cc/json-ld/cyberjobs-cc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cyberjobs-cc-context.jsonld
- group: design
  href: https://artifacts.apis.io/cyberjobs-cc/vocabulary/cyberjobs-cc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cyberjobs-cc-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cyberjobs-cc/data-model/cyberjobs-cc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cyberjobs-cc-data-model.yml
- group: auth
  href: https://artifacts.apis.io/cyberjobs-cc/security/cyberjobs-cc-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cyberjobs-cc-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/cyberjobs-cc/errors/cyberjobs-cc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cyberjobs-cc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cyberjobs-cc/conformance/cyberjobs-cc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cyberjobs-cc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cyberjobs-cc/llms/cyberjobs-cc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cyberjobs-cc-llms.txt
- group: auth
  href: https://artifacts.apis.io/cyberjobs-cc/well-known/cyberjobs-cc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cyberjobs-cc-security.txt
- group: agent
  href: https://artifacts.apis.io/cyberjobs-cc/well-known/cyberjobs-cc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cyberjobs-cc-well-known.yml
- group: other
  href: https://artifacts.apis.io/cyberjobs-cc/hosts/cyberjobs-cc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cyberjobs-cc-hosts.yml
- group: other
  href: https://artifacts.apis.io/cyberjobs-cc/vendors/cyberjobs-cc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cyberjobs-cc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cyberjobs.cc/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cyberjobs.cc/legal/privacy
- group: auth
  href: https://artifacts.apis.io/cyberjobs-cc/security/cyberjobs-cc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cyberjobs-cc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cyberjobs-cc/security/cyberjobs-cc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cyberjobs-cc-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://cyberjobs.cc/data
- group: docs
  title: ''
  type: APIReference
  url: https://cyberjobs.cc/openapi.json
- group: company
  title: ''
  type: Website
  url: https://cyberjobs.cc
- group: docs
  title: ''
  type: Documentation
  url: https://cyberjobs.cc/data
created: '2026-11-14'
description: CyberJobs.cc is a platform that continuously aggregates cybersecurity job postings from hundreds of employers, delivering up-to-date role details, salary information, and remote‑work options. It pulls data directly from applicant‑tracking systems like Greenhouse, Lever, and Ashby, ensuring listings stay current. Users can explore positions by specialty, location, and compensation, and gain insights into companies and market trends, supporting both job seekers and analysts interested in the security hiring landscape.
image: https://cyberjobs.cc/opengraph-image
json_schemas:
- name: JobsResult
  property_count: 3
  slug: cyberjobs-cc-jobs-result
- name: PayDocument
  property_count: 8
  slug: cyberjobs-cc-pay-document
- name: RolesDocument
  property_count: 11
  slug: cyberjobs-cc-roles-document
jsonld:
- class_count: 5
  name: Cyberjobs Cc Context
  property_count: 30
  slug: cyberjobs-cc-context
layout: provider
mcp_servers:
- description: ''
  name: CyberJobs.cc MCP Server
  slug: mcp
modified: '2026-11-14'
name: CyberJobs.cc
nav: Providers
network: true
overview: 'CyberJobs.cc publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Pay.json API, Jobs API, Pay.csv API, and 1 more. Tagged areas include Cybersecurity Jobs, Job Board, Salary Data, Remote Work, and Security Hiring.


  The CyberJobs.cc catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CyberJobs.cc''s developer surface includes documentation, API reference, and 32 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: CyberJobs.cc API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: cyberjobs-cc-rules
score:
  band: developing
  composite: 43.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 42.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.89
  coverage:
    artifact_dirs: 21
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 40.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.3
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 70.7
    developer_ergonomics: 23.3
    discoverability: 91.7
    operational_transparency: 9.5
  previous_composite: 39.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: CyberJobs.cc Domain Security
  slug: cyberjobs-cc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CyberJobs.cc Vulnerability Disclosure
  slug: cyberjobs-cc-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cyberjobs-cc
tags:
- Cybersecurity Jobs
- Job Board
- Salary Data
- Remote Work
- Security Hiring
- Employer Listings
website: https://cyberjobs.cc
---
