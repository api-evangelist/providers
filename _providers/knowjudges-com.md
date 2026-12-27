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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: KnowJudges Agentic Access
  operation_count: 12
  slug: knowjudges-com-agentic-access
  summary_line: 12 operations
api_count: 1
apis:
- baseURL: https://api.knowjudges.com
  baseurl_source: declared
  description: The Ai Abuse Cases API from KnowJudges — 1 operation(s) for ai abuse cases.
  name: KnowJudges Ai Abuse Cases API
  slug: knowjudges-com-ai-abuse-cases-api
- baseURL: https://api.knowjudges.com
  baseurl_source: declared
  description: The Changes API from KnowJudges — 1 operation(s) for changes.
  name: KnowJudges Changes API
  slug: knowjudges-com-changes-api
- baseURL: https://api.knowjudges.com
  baseurl_source: declared
  description: The Counts API from KnowJudges — 1 operation(s) for counts.
  name: KnowJudges Counts API
  slug: knowjudges-com-counts-api
- baseURL: https://api.knowjudges.com
  baseurl_source: declared
  description: The Courts API from KnowJudges — 2 operation(s) for courts.
  name: KnowJudges Courts API
  slug: knowjudges-com-courts-api
- baseURL: https://api.knowjudges.com
  baseurl_source: declared
  description: The Health API from KnowJudges — 1 operation(s) for health.
  name: KnowJudges Health API
  slug: knowjudges-com-health-api
- baseURL: https://api.knowjudges.com
  baseurl_source: declared
  description: The Immigration API from KnowJudges — 2 operation(s) for immigration.
  name: KnowJudges Immigration API
  slug: knowjudges-com-immigration-api
- baseURL: https://api.knowjudges.com
  baseurl_source: declared
  description: The Judges API from KnowJudges — 4 operation(s) for judges.
  name: KnowJudges Judges API
  slug: knowjudges-com-judges-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/knowjudges-com/agentic-access/knowjudges-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/knowjudges-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/knowjudges-com/rules/knowjudges-com-rules.yml
  title: ''
  type: Spectral
  url: rules/knowjudges-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/knowjudges-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/knowjudges-com/errors/knowjudges-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/knowjudges-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/knowjudges-com/conformance/knowjudges-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/knowjudges-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/knowjudges-com/llms/knowjudges-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/knowjudges-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/knowjudges-com/mcp/knowjudges-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/knowjudges-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/knowjudges-com/well-known/knowjudges-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/knowjudges-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/knowjudges-com/hosts/knowjudges-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/knowjudges-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/knowjudges-com/vendors/knowjudges-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/knowjudges-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://knowjudges.com/kyj/court/ga/register-municipal-court
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/KnowJudges
- group: auth
  href: https://artifacts.apis.io/knowjudges-com/security/knowjudges-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knowjudges-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://knowjudges.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.knowjudges.com/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://api.knowjudges.com/v1/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://knowjudges.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://knowjudges.com/privacy
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://knowjudges.com/.well-known/agent-skills/index.json
created: '2026-11-13'
description: KnowJudges provides the largest free online directory of United States judges, courts, and courthouses. The platform offers detailed judge profiles, court analytics, AI & court case links, immigration judge analytics, and public docket search tools. Users can explore interactive maps, compare judicial data, and access AI chat integrations. This comprehensive registry supports legal research, benchmarking, and public transparency across over 33,000 judges and 11,000 courts.
image: https://knowjudges.com/kyj-og.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.knowjudges.com.
  name: KnowJudges MCP Server
  slug: knowjudges-com-mcp-yml
modified: '2026-11-13'
name: KnowJudges
nav: Providers
network: true
overview: 'KnowJudges publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Ai Abuse Cases API, Changes API, Counts API, and 4 more. Tagged areas include Judicial, Data, Legal, and Directory.


  The KnowJudges catalog on APIs.io includes 1 Spectral governance ruleset.


  KnowJudges'' developer surface includes signup flow, documentation, API reference, and 16 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: KnowJudges API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: knowjudges-com-rules
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 32.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.84
  coverage:
    artifact_dirs: 17
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 49.7
    developer_ergonomics: 22.6
    discoverability: 76.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/knowjudges-com/knowjudges-com-2026-12-08T223126.png
security:
- kind: domain-security
  name: KnowJudges Domain Security
  slug: knowjudges-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: knowjudges-com
tags:
- Judicial
- Data
- Legal
- Directory
website: https://knowjudges.com/
---
