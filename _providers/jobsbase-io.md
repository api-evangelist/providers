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
    operation_distinctiveness: distinct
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
  score: 29.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: JobsBase Agentic Access
  operation_count: 4
  slug: jobsbase-io-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://jobsbase.io
  baseurl_source: declared
  description: Builder job listings
  name: JobsBase Jobs API
  slug: jobsbase-io-jobs-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/jobsbase-io/capabilities/jobsbase-io-capability-edges.yml
  title: JobsBase Business Capability Map
  type: CapabilityMap
  url: capabilities/jobsbase-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/jobsbase-io/agentic-access/jobsbase-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jobsbase-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/jobsbase-io/rules/jobsbase-io-rules.yml
  title: ''
  type: Spectral
  url: rules/jobsbase-io-rules.yml
- group: design
  href: https://artifacts.apis.io/jobsbase-io/vocabulary/jobsbase-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jobsbase-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/jobsbase-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/jobsbase-io/errors/jobsbase-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jobsbase-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jobsbase-io/conformance/jobsbase-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jobsbase-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jobsbase-io/llms/jobsbase-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jobsbase-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/jobsbase-io/mcp/jobsbase-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jobsbase-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/jobsbase-io/well-known/jobsbase-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jobsbase-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/jobsbase-io/hosts/jobsbase-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jobsbase-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/jobsbase-io/vendors/jobsbase-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jobsbase-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/jobsbase-io/security/jobsbase-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jobsbase-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jobsbase.io/
- group: docs
  title: ''
  type: Documentation
  url: https://jobsbase.io/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://jobsbase.io/api-docs
- group: company
  title: ''
  type: Blog
  url: https://jobsbase.io/blog
created: '2026-11-12'
description: JobsBase provides a free API that aggregates builder job listings for founding engineers, AI engineers, and full‑stack developers. The platform offers searchable filters such as role, location, salary range, and visa sponsorship, allowing candidates to discover remote and on‑site opportunities. It also supplies an MCP endpoint for integration, enabling developers to embed job data into their applications. JobsBase aims to connect talent with early‑stage startups and AI‑focused companies, fostering a community of builders and innovators.
image: https://jobsbase.io/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at jobsbase.io.
  name: JobsBase MCP Server
  slug: jobsbase-io-mcp-yml
modified: '2026-11-12'
name: JobsBase
nav: Providers
network: true
overview: 'JobsBase publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Jobs API. Tagged areas include Company, Job, Builder, and Artificial Intelligence.


  The JobsBase catalog on APIs.io includes 1 Spectral governance ruleset.


  JobsBase''s developer surface includes documentation, API reference, engineering blog, and 14 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: JobsBase API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: jobsbase-io-rules
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 15.1
      score: 5.3
      weight: 0.15
    base: 27.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.23
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 53.3
    developer_ergonomics: 20.3
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/jobsbase-io/jobsbase-io-2026-12-08T221921.png
security:
- kind: domain-security
  name: JobsBase Domain Security
  slug: jobsbase-io-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: search-jobs
  slug: jobsbase-io-search-jobs
  url: https://artifacts.apis.io/jobsbase-io/skills/jobsbase-io-search-jobs.md
slug: jobsbase-io
tags:
- Company
- Job
- Builder
- Artificial Intelligence
website: https://jobsbase.io/
---
