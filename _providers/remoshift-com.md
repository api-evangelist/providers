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
  band: agent-ready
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
  name: RemoShift Agentic Access
  operation_count: 2
  slug: remoshift-com-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://remoshift.com
  baseurl_source: declared
  description: The Gated API from RemoShift — 1 operation(s) for gated.
  name: RemoShift Gated API
  slug: remoshift-com-gated-api
- baseURL: https://remoshift.com
  baseurl_source: declared
  description: The Open API from RemoShift — 1 operation(s) for open.
  name: RemoShift Open API
  slug: remoshift-com-open-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/remoshift-com/capabilities/remoshift-com-capability-edges.yml
  title: RemoShift Business Capability Map
  type: CapabilityMap
  url: capabilities/remoshift-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/remoshift-com/agentic-access/remoshift-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/remoshift-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/remoshift-com/rules/remoshift-com-rules.yml
  title: ''
  type: Spectral
  url: rules/remoshift-com-rules.yml
- group: design
  href: https://artifacts.apis.io/remoshift-com/vocabulary/remoshift-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/remoshift-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/remoshift-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/remoshift-com/conformance/remoshift-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/remoshift-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/remoshift-com/llms/remoshift-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/remoshift-com-llms.txt
- group: build
  href: https://artifacts.apis.io/remoshift-com/mcp/remoshift-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/remoshift-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/remoshift-com/mcp/remoshift-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/remoshift-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/remoshift-com/hosts/remoshift-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/remoshift-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/remoshift-com/vendors/remoshift-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/remoshift-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://remoshift.com/category/support/us
- group: other
  title: ''
  type: Leadership
  url: https://remoshift.com/category/management/de
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RemoShift
- group: auth
  href: https://artifacts.apis.io/remoshift-com/authentication/remoshift-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/remoshift-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/remoshift-com/security/remoshift-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remoshift-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://remoshift.com/
- group: docs
  title: ''
  type: Documentation
  url: https://remoshift.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://remoshift.com/openapi.json
- group: agent
  title: ''
  type: WellKnown
  url: https://remoshift.com/.well-known/mcp.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://remoshift.com/privacy
created: '2026-11-22'
description: RemoShift is a remote‑job aggregator that pulls listings hourly from company career pages and curated remote job boards. It provides a free Jobs API and MCP server for developers and AI agents, offering open endpoints without authentication. The service displays aggregated remote job listings with direct links to original postings, ensuring users apply on the employer’s site. It also offers guides, salary data, and a weekly newsletter.
image: https://remoshift.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at remoshift.com.
  name: RemoShift MCP Server
  slug: remoshift-com-mcp-yml
modified: '2026-11-22'
name: RemoShift
nav: Providers
network: true
overview: 'RemoShift publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Gated API and Open API. Tagged areas include Remote Jobs, Job Aggregator, Open Data, and MCP.


  The RemoShift catalog on APIs.io includes 1 Spectral governance ruleset.


  RemoShift''s developer surface includes support, authentication, documentation, API reference, and 17 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: RemoShift API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: remoshift-com-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.25
      facet: regulatory
      mean: 13.3
      score: 15.0
      weight: 0.15
    base: 35.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.02
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 35.6
    contract_quality: 54.3
    developer_ergonomics: 38.8
    discoverability: 78.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: RemoShift Authentication
  slug: remoshift-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: RemoShift Domain Security
  slug: remoshift-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: remoshift-com
tags:
- Remote Jobs
- Job Aggregator
- Open Data
- MCP
website: https://remoshift.com/
---
